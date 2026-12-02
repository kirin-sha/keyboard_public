/*
  guide.md → PDF（minitype）学術雑誌風レイアウト
  BBLP_BLUES_guide.html の「PDF をダウンロード」ボタンを動かすスクリプト。
  HTML 側は <script src="guide-pdf.js"></script> で読み込み、
  ・id="pdf-btn" のボタン（中に <span> で文言）を置く
  ・guide.md を表示するたびに window.BBLP_GUIDE_SRC に本文を入れる
  だけで動く。ファイルとして直接開いた場合（file://）でも動くように、
  フォントは fonts/*.js（Base64）を <script> で読み込む。

  minitype（@minitype/minitype）は PolyForm Noncommercial License 1.0.0。
  BIZ UDPGothic は SIL Open Font License 1.1（fonts/OFL.txt）。

  組み方
    ・A4、本文は 2 段組、本文・見出しとも BIZ UDPGothic（見出しは Bold）
    ・==強調== は黄色のマーカ、- [ ] のチェックリストは □ 付きの箇条書き
    ・1 ページ目の上部に表題と仕様（全幅）
    ・全章を 2 段組で続けて組む（章ごとの改ページはしない。幅の広い表は文字を小さくして段に収める）
    ・見出しから次の見出しまでのまとまりは段をまたがない（段に収まらない長さのときだけ分割）
    ・柱（2 ページ目以降）とノンブル
    ・> [!photo] の中の ![説明](パス) は図として入れる
*/
(function(){


var GOTHIC = 'BIZUDPGothic-Regular';
var BODY = GOTHIC;                   // 本文も BIZ UDPGothic（明朝は横線が細く、印刷すると読みにくいため）
var GOTHIC_B = 'BIZUDPGothic-Bold';
var ONE_COLUMN_CHAPTERS = false;     // true にすると、幅の広い表がある章だけ改ページして 1 段で組む（試したが読みやすさは変わらなかったので、今は全章 2 段組で続けて組む）
var WIDE_TABLE_COLUMNS = 6;          // ONE_COLUMN_CHAPTERS が true のとき、この列数以上の表がある章を 1 段組にする

// いちばん大きい見出しを h1 にそろえる（Web 版は h2 にそろえている）
function shiftHeadings(body){
  var heads = body.match(/^#{1,6}(?=\s)/mg) || [];
  if(!heads.length) return body;
  var minLv = Math.min.apply(null, heads.map(function(h){ return h.length; }));
  var shift = 1 - minLv;
  return body.replace(/^#{1,6}(?=\s)/mg, function(h){
    return '#'.repeat(Math.max(1, Math.min(4, h.length + shift)));
  });
}

// Obsidian の記法を、minitype の Markdown が読める形に直す
function inlineFix(s){
  return s
    .replace(/!\[\[[^\]]*\]\]/g, '')                                  // ![[画像]]（PDF では省く）
    .replace(/\[\[#([^\]|]+)(?:\|([^\]]+))?\]\]/g, function(_, t, l){ return '▶' + (l || t).trim(); })   // ページ内リンクは先頭に ▶
    .replace(/(^|[^!])\[([^\]\n]+)\]\(([^)\s]+)\)/g, '$1[$2↗]($3)')                     // 外部・別ページへのリンクは末尾に ↗
    .replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, function(_, t, l){ return (l || t).trim(); })
    .split(/(`[^`]*`)/).map(function(part){
      if(part.charAt(0) === '`') return part;
      // Markdown のエスケープ（\_ \* など）：minitype は解釈しないので、いったん目印の文字に置き換えて最後に戻す
      part = part.replace(/\\([\\`*_{}\[\]()#+\-.!|<>~=])/g, function(_, ch){ return String.fromCharCode(ESC_BASE + ch.charCodeAt(0)); });
      return part.replace(/==([^=\n]+?)==/g, '**' + MARK + '$1**');    // ==強調== → いったん太字にして、あとでマーカに変える
    }).join('');
}

var MARK = '\uE000', TASK_OPEN = '\uE001', TASK_DONE = '\uE002';
var ESC_BASE = 0xE100;                 // \X の X を U+E100＋文字コード に置き換える
function unescapeText(x){
  if(typeof x === 'string') return x.replace(/[\uE100-\uE17F]/g, function(c){ return String.fromCharCode(c.charCodeAt(0) - ESC_BASE); });
  if(Array.isArray(x)){ for(var i=0;i<x.length;i++) x[i] = unescapeText(x[i]); return x; }
  if(x && typeof x === 'object' && Array.isArray(x.body)) unescapeText(x.body);
  return x;
}
function taskLists(s){
  return s.replace(/^(\s*[-*+]\s+)\[([ xX])\]\s+/mg, function(_, head, x){ return head + (x === ' ' ? TASK_OPEN : TASK_DONE); });
}
// 太字のうち MARK で始まるものをマーカ（mark コマンド）にする
function fixInline(arr){
  if(!Array.isArray(arr)) return arr;
  arr.forEach(function(x){
    if(Array.isArray(x)){ fixInline(x); return; }
    if(x && typeof x === 'object' && x.type === 'command'){
      if(x.name === 'b' && Array.isArray(x.body) && typeof x.body[0] === 'string' && x.body[0].charAt(0) === MARK){
        x.name = 'mark'; x.body[0] = x.body[0].slice(1);
      }
      fixInline(x.body);
    }
  });
  return arr;
}
function frontmatter(src){
  var meta = {specs:[]};
  var m = src.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if(!m) return {meta:meta, body:src};
  var cur = null;
  m[1].split(/\r?\n/).forEach(function(line){
    var item = line.match(/^\s*-\s+(.*)$/);
    if(item && cur === 'specs'){ meta.specs.push(item[1].trim().replace(/^["']|["']$/g,'')); return; }
    var kv = line.match(/^([A-Za-z0-9_]+):\s*(.*)$/);
    if(kv){ cur = kv[1]; var v = kv[2].trim().replace(/^["']|["']$/g,''); if(v !== '' && cur !== 'specs') meta[cur] = v; }
  });
  return {meta:meta, body:src.slice(m[0].length)};
}

// 行の中の <br> を改行（lines の区切り）にする
function splitBr(lines){
  var out = [];
  lines.forEach(function(line){
    var cur = [];
    line.forEach(function(x){
      if(typeof x === 'string' && /<br\s*\/?>/i.test(x)){
        x.split(/<br\s*\/?>/i).forEach(function(part, i){
          if(i > 0){ out.push(cur); cur = []; }
          if(part) cur.push(part);
        });
      } else cur.push(x);
    });
    out.push(cur);
  });
  return out.filter(function(l, i){ return l.length || i === 0; });
}
function walk(block){
  if(!block || typeof block !== 'object') return block;
  // 日本語は 1 文ごとに改行して書くので、段落・リスト内の改行は詰める（Web 版と同じ）
  if(Array.isArray(block.lines) && (block.type === 'list' || (block.type === 'text' && block.textType === 'paragraph'))){
    block.lines = [[].concat.apply([], block.lines)];
  }
  if(Array.isArray(block.lines)) block.lines = splitBr(block.lines);
  if(Array.isArray(block.lines)) fixInline(block.lines);
  if(Array.isArray(block.lines)) unescapeText(block.lines);
  // チェックリスト：行頭の目印を外し、マーカを □（済みは ■）にする
  if(block.type === 'list' && block.lines[0] && typeof block.lines[0][0] === 'string'){
    var c0 = block.lines[0][0].charAt(0);
    if(c0 === TASK_OPEN || c0 === TASK_DONE){
      block.lines[0][0] = block.lines[0][0].slice(1);
      var lvl = block.level || 1;
      block.style = Object.assign({}, block.style, {marker: (c0 === TASK_OPEN ? '□' : '■') + '\u00a0',     // □ と本文の間に少し空ける（フォントにある空白）
        indent: {type:'em', value:lvl + 0.34}, firstIndent: {type:'em', value:-1.34}});
    }
  }
  if(block.type === 'table') block.rows.forEach(function(r){ r.forEach(function(c){ walk(c.block); }); });
  if(Array.isArray(block.blocks)) block.blocks.forEach(walk);
  return block;
}

// ブロック内の文字列を取り出す（列幅の見積もり用）
function textOf(x){
  if(x == null) return '';
  if(typeof x === 'string') return x;
  if(Array.isArray(x)) return x.map(textOf).join('');
  if(typeof x === 'object'){
    if(x.rows) return textOf(x.rows);
    if(x.body) return textOf(x.body);          // リンク・太字・コードなどのコマンド
    if(x.lines) return textOf(x.lines);
    if(x.block) return textOf(x.block);
    if(x.inlines) return textOf(x.inlines);
    if(x.content) return textOf(x.content);
    if(x.text) return textOf(x.text);
  }
  return '';
}
// 文字列の幅を全角 1 として見積もる（BIZ UDPGothic の実測：数字・英大文字 0.75、英小文字 0.62、空白 0.3）
function measure(s){
  var w = 0;
  for(var i=0;i<s.length;i++){
    var c = s.charCodeAt(i);
    if(c >= 0x2000) w += 1;
    else if(c === 32) w += 0.3;
    else if((c >= 48 && c <= 57) || (c >= 65 && c <= 90)) w += 0.76;
    else if(c >= 97 && c <= 122) w += 0.63;
    else w += 0.5;
  }
  return w;
}
// PNG / JPEG / GIF の縦横（px）を読む（段に収まるかの見積もり用）
function imageSize(buf){
  try{
    var d = new DataView(buf), u = new Uint8Array(buf);
    if(u[0] === 0x89 && u[1] === 0x50) return {w:d.getUint32(16), h:d.getUint32(20)};
    if(u[0] === 0x47 && u[1] === 0x49) return {w:d.getUint16(6, true), h:d.getUint16(8, true)};
    if(u[0] === 0xFF && u[1] === 0xD8){
      var i = 2;
      while(i < u.length){
        if(u[i] !== 0xFF){ i++; continue; }
        var m = u[i+1], len = d.getUint16(i+2);
        if(m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC) return {w:d.getUint16(i+7), h:d.getUint16(i+5)};
        i += 2 + len;
      }
    }
  }catch(e){}
  return null;
}
function isHeading(b){ return b && b.type === 'text' && /^h[1-4]$/.test(b.textType); }
function columnCount(t){ return t.rows.length ? t.rows[0].length : 0; }

// loadFile(path) は画像を ArrayBuffer で返す関数（ブラウザでは fetch）。省略すると画像は差し込み予定枠になる
async function buildGuidePdf(mt, src, options, loadFile){
  options = Object.assign({}, options || {});
  var black = mt.cmyk(0,0,0,100), gray = mt.cmyk(0,0,0,60), rule = mt.cmyk(0,0,0,30), tint = mt.cmyk(0,0,0,5);
  var accent = mt.cmyk(90,55,0,0);

  // ---- 表：罫線は上下と見出し行の下だけ（学術誌の表の形）、列幅は中身の長さに合わせる ----
  function styleTable(t, narrow){
    var n = columnCount(t);
    var size = narrow ? (n >= 6 ? 2.3 : 2.55) : 2.7;     // 段に入れる 6 列以上の表は少し小さく
    var avail = narrow ? (210 - 34 - 7) / 2 : 210 - 34;
    // 列幅（全角 1 文字 = 1 として計算し、比率で渡す）
    //   need：折り返さずに入る幅（セルの行ごとの最大）、min：英単語が途中で割れない幅
    //   1) need の合計が入るなら need どおり。余りは長い列に配る
    //   2) 入らなければ min を確保し、残りを（need − min）に比例して配る
    //   3) min の合計も入らなければ min に比例（文字を小さくして収める）
    var cols = [];
    for(var c=0;c<n;c++){
      var need = 0, minw = 1.5;
      t.rows.forEach(function(r){
        var cell = r[c], lines = cell && cell.block && Array.isArray(cell.block.lines) ? cell.block.lines : [cell];
        lines.forEach(function(l){
          var str = textOf(l);
          need = Math.max(need, measure(str));
          (str.match(/[!-~]+/g) || []).forEach(function(tok){ minw = Math.max(minw, Math.min(measure(tok), 9)); });
        });
      });
      need = Math.max(need, 1.5);
      cols.push({need:need, min:Math.max(minw, Math.min(need, 4))});   // 日本語だけの列も 4 文字ぶんは確保
    }
    var pad = 3.4 / (size * 1.04);                     // セルの左右の余白（文字数に換算）
    var availEm = avail / (size * 1.04) - n * pad;
    var sumNeed = cols.reduce(function(a, x){ return a + x.need; }, 0);
    var sumMin = cols.reduce(function(a, x){ return a + x.min; }, 0);
    var ems;
    if(sumNeed <= availEm){
      var extra = availEm - sumNeed, longW = cols.reduce(function(a, x){ return a + (x.need > 10 ? x.need : 0); }, 0);
      ems = cols.map(function(x){ return x.need + (longW ? (x.need > 10 ? extra * x.need / longW : 0) : extra / n); });
    } else if(sumMin <= availEm){
      var restEm = availEm - sumMin, gap = cols.reduce(function(a, x){ return a + Math.sqrt(x.need - x.min); }, 0);
      ems = cols.map(function(x){ return x.min + (gap ? restEm * Math.sqrt(x.need - x.min) / gap : restEm / n); });
    } else {
      ems = cols.map(function(x){ return x.min; });
      size = Math.max(2.1, size * availEm / sumMin);
    }
    var widths = ems.map(function(e){ return mt.fr(e + pad); });
    t.style = Object.assign({}, t.style, {
      columnWidths: widths,
      background: undefined,
      verticalBorders: function(){ var b = mt.solid(0.1, rule); b.styles[0].enabled = false; return b; },
      horizontalBorders: function(i, count){
        if(i === 0 || i === count) return mt.solid(0.35, black);
        if(i === 1) return mt.solid(0.2, black);
        return mt.solid(0.08, rule);
      },
      cellPadding: mt.physical(1.1, 1.6, 1.1, 1.6),
      splitable: true,
      textStyle: function(r){
        return {font: r === 0 ? GOTHIC_B : GOTHIC, size: size, lineHeight: mt.em(1.45), firstIndent: 0, align: 'left'};
      }
    });
    return t;
  }

  var fm = frontmatter(src);
  var meta = fm.meta;
  var body = shiftHeadings(fm.body.replace(/%%[\s\S]*?%%/g, ''));

  // コールアウト（> [!type] 見出し）を先に取り出して、あとで囲みにする
  var callouts = [], lines = body.split(/\r?\n/), out = [];
  for(var i=0;i<lines.length;i++){
    var head = lines[i].match(/^>\s*\[!(\w+)\][+-]?\s*(.*)$/);
    if(!head){ out.push(lines[i]); continue; }
    var inner = [];
    while(i+1<lines.length && /^>/.test(lines[i+1])){ i++; inner.push(lines[i].replace(/^>\s?/,'')); }
    var cl = {type:head[1].toLowerCase(), title:head[2], body:inner.join('\n'), images:[], credit:''};
    if(cl.type === 'photo'){
      // 本文の ![説明](パス) を図として使い、残りの行は出典として小さく出す（Web 版と同じ）
      var credit = [];
      inner.forEach(function(l){
        var im = l.trim().match(/^!\[[^\]]*\]\(\s*<?([^)>]+?)>?(?:\s+"[^"]*")?\s*\)$/);
        if(im) cl.images.push(im[1]); else if(l.trim()) credit.push(l.trim());
      });
      cl.credit = credit.join(' ');
    }
    callouts.push(cl);
    out.push('', 'MTCALLOUT' + (callouts.length-1), '');
  }
  body = inlineFix(taskLists(out.join('\n'))).replace(/^>\s?/mg, '');           // 普通の引用は本文として出す

  // 図の画像を読み込む（読み込めなかった画像は省く）
  var imgSize = {};
  if(loadFile){
    var files = [], seen = {};
    for(var ci=0; ci<callouts.length; ci++){
      var ok = [];
      for(var ii=0; ii<callouts[ci].images.length; ii++){
        var path = callouts[ci].images[ii];
        if(!(path in seen)){
          try{ seen[path] = await loadFile(path); files.push({path:path, data:seen[path]}); imgSize[path] = imageSize(seen[path]); }
          catch(e){ seen[path] = null; console.warn('図を読み込めませんでした', path, e); }
        }
        if(seen[path]) ok.push(path);
      }
      callouts[ci].images = ok;
    }
    if(files.length) options.browserFiles = (options.browserFiles || []).concat(files);
  } else {
    callouts.forEach(function(c){ c.images = []; });
  }

  function calloutBox(c){
    var title = unescapeText(fixInline(mt.mdInlineString(inlineFix(c.title.replace(/^図[：:]\s*/, '')))));
    if(c.type === 'photo' && c.images.length){
      // 図：画像を横に並べ、下に見出しと出典
      var pics = c.images.map(function(path){
        return mt.box([mt.image(path, {width:mt.ratio(1), align:'center'})], {inlineSize:mt.ratio(1 / c.images.length)});
      });
      var cap = [mt.p([[mt.color('図　', accent)].concat(title)], {font:GOTHIC, size:2.7, lineHeight:mt.em(1.5), firstIndent:0, align:'left'})];
      if(c.credit) cap.push(mt.p([unescapeText(fixInline(mt.mdInlineString(inlineFix(c.credit))))], {font:GOTHIC, size:2.2, lineHeight:mt.em(1.5), firstIndent:0, align:'left', color:gray}));
      var figBox = mt.box([mt.flexbox(pics, {gap:2, alignItems:'start'})].concat(cap),
        {splitable:false, gapRole:'box', gaps:[['fallback', 'paragraph', 1.5], ['paragraph', 'paragraph', 0.3]]});
      figBox.__est = function(W){
        var n = c.images.length, w = (W - 2 * (n - 1)) / n, h = 0;
        c.images.forEach(function(p){ var z = imgSize[p]; h = Math.max(h, w * (z ? z.h / z.w : 0.75)); });
        return h + 2 + estText(textOf(title), W, 2.7, 1.5) + (c.credit ? estText(c.credit, W, 2.2, 1.5) : 0) + 2.4;
      };
      return figBox;
    }
    if(c.type === 'photo'){
      return withEst(function(W){ return estText(textOf(title), W - 5, 2.5, 1.5) + 4 + 2.4; }, mt.box([mt.p([[mt.color('図　', accent)].concat(title)],
          {font:GOTHIC, size:2.5, lineHeight:mt.em(1.5), firstIndent:0, align:'left'})],
        {padding:mt.physical(2, 2.5), border:mt.all(mt.dashed(0.15, rule)), gapRole:'box'}));
    }
    var inner = mt.mdString(inlineFix(taskLists(c.body))).blocks.map(walk);
    if(title.length) inner.unshift(mt.p([title], {font:GOTHIC_B, size:2.9, firstIndent:0}));
    var noteInner = inner;
    return withEst(function(W){
      return noteInner.reduce(function(a, b){ return a + estBlock(b, W - 6, 2.8); }, 0) + 4.4 + 2.4;
    }, mt.box([{type:'section', blocks:inner, block:{
        paragraph:{font:GOTHIC, size:2.8, lineHeight:mt.em(1.6), firstIndent:0},
        li1:{font:GOTHIC, size:2.8, lineHeight:mt.em(1.6)}, li2:{font:GOTHIC, size:2.8, lineHeight:mt.em(1.6)}
      }}],
      {padding:mt.physical(2.2, 3), background:[mt.fill(tint)], border:mt.left(mt.solid(0.6, accent)), splitable:true, gapRole:'box'}));
  }

  var blocks = [], chapterNo = 0;
  mt.mdString(body).blocks.forEach(function(b){
    var m = b && b.type === 'text' && b.lines && b.lines.length === 1 && b.lines[0].length === 1 &&
            typeof b.lines[0][0] === 'string' && b.lines[0][0].match(/^MTCALLOUT(\d+)$/);
    if(m){ blocks.push(calloutBox(callouts[+m[1]])); return; }
    walk(b);
    if(b.type === 'text' && b.textType === 'h1'){                     // 章番号（1　章名）
      chapterNo++;
      b.lines[0] = [chapterNo + '　'].concat(b.lines[0]);
    }
    if(b.type === 'table' && !textOf(b).trim()) return;               // 画像だけの表（PDF では空）は省く
    blocks.push(b);
  });

  // ---- 章（h1）に分け、幅の広い表を含む章は 1 段組にする ----
  var chapters = [];
  blocks.forEach(function(b){
    if((b.type === 'text' && b.textType === 'h1') || !chapters.length) chapters.push({blocks:[], wide:false});
    var ch = chapters[chapters.length-1];
    ch.blocks.push(b);
    if(ONE_COLUMN_CHAPTERS && b.type === 'table' && columnCount(b) >= WIDE_TABLE_COLUMNS) ch.wide = true;
  });

  // ---- 高さの見積もり（mm、おおよそ）：段に収まるまとまりだけを「段をまたがない箱」にするため ----
  function withEst(fn, box){ box.__est = fn; return box; }
  function estText(text, W, size, lh){
    var perLine = Math.max(4, W / size);
    var lines = String(text).split(/<br\s*\/?>/i).reduce(function(a, t){ return a + Math.max(1, Math.ceil(measure(t) / perLine)); }, 0);
    return lines * size * lh;
  }
  var TEXT = {paragraph:[3.3, 1.7, 1.6], h1:[4.4, 1.4, 9], h2:[3.5, 1.45, 6], h3:[3.15, 1.5, 4.4], h4:[3.15, 1.5, 3.5]};
  function estBlock(b, W, size){
    if(!b) return 0;
    if(b.__est) return b.__est(W) ;
    if(b.type === 'table'){
      var n = columnCount(b) || 1, cw = W / n, fs = 2.6;
      return b.rows.reduce(function(a, r){
        var l = 1;
        r.forEach(function(c){ l = Math.max(l, Math.ceil(estText(textOf(c), cw - 3.2, fs, 1) / fs)); });
        return a + l * fs * 1.45 + 2.2;
      }, 0) + 4.8;
    }
    if(b.type === 'list'){
      var lv = +(String(b.textType || 'li1').slice(2)) || 1, s0 = size || 3.3;
      return estText(textOf(b), W - lv * s0, s0, 1.65) + 0.6;
    }
    if(b.type === 'text'){
      var t = TEXT[b.textType] || TEXT.paragraph, sz = size && b.textType === 'paragraph' ? size : t[0];
      return estText(textOf(b), W - (b.textType === 'paragraph' ? sz : 0), sz, t[1]) + t[2];
    }
    if(Array.isArray(b.blocks)) return b.blocks.reduce(function(a, x){ return a + estBlock(x, W, size); }, 0);
    return 8;
  }
  var COLUMN_H = 297 - 44;                 // 版面の高さ（mm）
  var KEEP_LIMIT = COLUMN_H * 0.7;         // これより高く見積もったまとまりは、箱にせず普通に流す

  // 見出しから次の見出しまでを 1 つのまとまり（段をまたがない箱）にする。
  // 段に収まらない長さのまとまりを箱にすると minitype がはみ出させるので、長いものは普通に流す（見出しは needspace で次の行と離さない）
  function units(list, W){
    var res = [], cur = null;
    list.forEach(function(b, k){
      var prevHeading = k > 0 && isHeading(list[k-1]);
      if(isHeading(b) && !prevHeading){ cur = {role:b.textType, blocks:[]}; res.push(cur); }
      if(!cur){ cur = {role:'fallback', blocks:[]}; res.push(cur); }
      cur.blocks.push(b);
    });
    var out = [];
    res.forEach(function(u){
      var h = u.blocks.reduce(function(a, b){ return a + estBlock(b, W); }, 0);
      if(h <= KEEP_LIMIT) out.push(mt.box(u.blocks, {splitable:false, gapRole:u.role}));
      else out = out.concat(u.blocks);
    });
    return out;
  }

  // 1 段組の章にはさまれた短い章も 1 段組にする（その章だけで 1 ページ使わないように）
  chapters.forEach(function(ch, k){
    if(!ch.wide && k > 0 && k < chapters.length-1 && chapters[k-1].wide && chapters[k+1].wide) ch.sandwiched = true;
  });
  chapters.forEach(function(ch){ if(ch.sandwiched) ch.wide = true; });

  var segments = [];
  chapters.forEach(function(ch){
    ch.blocks.forEach(function(b){ if(b.type === 'table') styleTable(b, !ch.wide); });
    var last = segments[segments.length-1];
    if(last && last.wide === ch.wide) last.blocks = last.blocks.concat(ch.blocks);
    else segments.push({wide:ch.wide, blocks:ch.blocks.slice()});
  });

  // ---- 表題（1 ページ目の上部、全幅） ----
  var title = (meta.heading || meta.title || '').replace(/==([^=]+)==/g, '$1');
  var titleBlock = [];
  var head = [];
  if(meta.eyebrow) head.push(mt.p(meta.eyebrow, {font:GOTHIC, size:2.6, firstIndent:0, color:gray, align:'left'}));
  // 欧文だけの段落に font を指定すると太字にならないことがあるため、番号なしの見出しとして組む
  head.push(Object.assign(mt.text('h1', [[title]], {font:GOTHIC_B, size:7.5, lineHeight:mt.em(1.35), align:'left', needspace:0}), {unnumbered:true}));
  if(meta.heading2) head.push(mt.p([[mt.b(meta.heading2)]], {font:GOTHIC_B, size:4.6, lineHeight:mt.em(1.4), firstIndent:0, align:'left'}));
  if(meta.subtitle) head.push(mt.p(meta.subtitle, {font:BODY, size:3.2, firstIndent:0, align:'left'}));
  titleBlock.push(mt.box(head, {padding:mt.physical(5, 0, 4, 0), border:mt.top(mt.solid(0.6, black)),
    gaps:[['fallback', 'h1', 1.5], ['h1', 'fallback', 0.5]]}));
  if(meta.specs.length){
    var rows = meta.specs.map(function(s){
      var kv = s.match(/^([^:：]+)\s*[:：]\s*(.*)$/);
      return kv ? [kv[1].trim(), kv[2].trim()] : ['', s];
    });
    var specLines = rows.map(function(r){
      return mt.p([r[0] ? [mt.b(r[0]), '　' + r[1]] : [r[1]]], {font:GOTHIC, size:2.8, lineHeight:mt.em(1.6), firstIndent:0, align:'left'});
    });
    titleBlock.push(mt.box([
      mt.p([[mt.b('仕様')]], {font:GOTHIC_B, size:2.9, firstIndent:0, color:accent}),
      mt.box(specLines, {columns:2, columnGap:6, splitable:true})
    ], {padding:mt.physical(3, 4), background:[mt.fill(tint)]}));
  }
  if(meta.footer) titleBlock.push(mt.p(meta.footer, {font:GOTHIC, size:2.4, firstIndent:0, color:gray, align:'right'}));
  titleBlock.push(mt.box([], {padding:mt.physical(0), border:mt.top(mt.solid(0.25, black))}));

  // ---- 柱とノンブル ----
  var pillar = {type:'flow', position:'pillar', blockOffset:-9,
    page:function(index){ return index > 0; },
    blocks:[mt.box([mt.p(title + (meta.heading2 ? '　' + meta.heading2 : ''),
      {font:GOTHIC, size:2.4, firstIndent:0, color:gray, align:'right'})],
      {padding:mt.physical(0, 0, 1, 0), border:mt.bottom(mt.solid(0.15, rule))})]};
  var nombre = {type:'flow', position:'nombre', blockOffset:8,
    blocks:[mt.p([[mt.page]], {font:GOTHIC, size:2.6, firstIndent:0, align:'center'})]};

  // ---- 本文 ----
  var pageBody = [pillar, nombre].concat(titleBlock);
  segments.forEach(function(seg, k){
    if(k > 0) pageBody.push(mt.newpage());
    var u = units(seg.blocks, seg.wide ? 210 - 34 : (210 - 34 - 7) / 2);
    if(seg.wide) pageBody = pageBody.concat(u);
    else pageBody.push(mt.box(u, {columns:2, columnGap:7, splitable:true}));
  });

  var noNum = function(){ return ''; };
  var list = {font:BODY, size:3.3, lineHeight:mt.em(1.65), align:'left'};   // 箇条書きは左寄せ（長い英単語で字間が空かないように）
  var style = {
    size: 'A4',
    padding: mt.physical(22, 17, 22, 17),
    gaps: [
      ['fallback', 'h1', 7], ['fallback', 'h2', 4.5], ['fallback', 'h3', 3.2], ['fallback', 'h4', 2.5],
      ['h1', 'fallback', 2.2], ['h2', 'fallback', 1.6], ['h3', 'fallback', 1.2], ['h4', 'fallback', 1],
      ['h1', 'h2', 3], ['h2', 'h3', 2], ['h3', 'h4', 1.5],
      ['paragraph', 'paragraph', 0.6],
      ['li1', 'li1', 0.2], ['li1', 'li2', 0.2], ['li2', 'li1', 0.2], ['li2', 'li2', 0.2], ['li2', 'li3', 0.2], ['li3', 'li3', 0.2], ['li3', 'li2', 0.2], ['li3', 'li1', 0.2],
      ['fallback', 'li1', 1.2], ['li1', 'fallback', 1.2], ['li2', 'fallback', 1.2], ['li3', 'fallback', 1.2],
      ['fallback', 'table', 2.4], ['table', 'fallback', 2.4],
      ['fallback', 'box', 2.4], ['box', 'fallback', 2.4],
      ['fallback', 'fallback', 1.6]
    ],
    block: {
      paragraph: {font:BODY, size:3.3, lineHeight:mt.em(1.7), firstIndent:mt.em(1)},
      h1: {font:GOTHIC_B, align:'left', size:4.4, lineHeight:mt.em(1.4), headingNumberFormat:noNum, needspace:20},
      h2: {font:GOTHIC_B, align:'left', size:3.5, lineHeight:mt.em(1.45), headingNumberFormat:noNum, needspace:15},
      h3: {font:GOTHIC_B, align:'left', size:3.15, lineHeight:mt.em(1.5), headingNumberFormat:noNum, needspace:12},
      h4: {font:GOTHIC, align:'left', size:3.15, lineHeight:mt.em(1.5), headingNumberFormat:noNum, needspace:10},
      li1: Object.assign({indent:mt.em(1), firstIndent:mt.em(-1)}, list),
      li2: Object.assign({indent:mt.em(2), firstIndent:mt.em(-1)}, list),
      li3: Object.assign({indent:mt.em(3), firstIndent:mt.em(-1)}, list)
    },
    command: {
      b: {font:GOTHIC_B},
      mark: {background:[mt.fill(mt.cmyk(0, 5, 70, 0))]},     // 黄色の蛍光マーカ
      c: {font:GOTHIC, background:[mt.fill(tint)]}
    }
  };
  return await mt.minitype([{body: pageBody}], style, options).toPdf();
}


// ======================================================================
//  ボタンの処理
// ======================================================================
var MINITYPE_URL = 'https://cdn.jsdelivr.net/npm/@minitype/minitype@0.1.7/dist/index.browser.js';
var FONT_KEYS = ['BIZUDPGothic-Regular', 'BIZUDPGothic-Bold'];
// このスクリプトの置き場所（fonts/ はここからの相対パス）
var BASE = (document.currentScript && document.currentScript.src) || location.href;
var IS_FILE = location.protocol === 'file:';

function loadScript(path){
  return new Promise(function(resolve, reject){
    var s = document.createElement('script');
    s.src = new URL(path, BASE).href;
    s.onload = function(){ resolve(); };
    s.onerror = function(){ reject(new Error(path + ' を読み込めませんでした')); };
    document.head.appendChild(s);
  });
}
function base64ToBuffer(b64){
  var bin = atob(b64), u = new Uint8Array(bin.length);
  for(var i=0;i<bin.length;i++) u[i] = bin.charCodeAt(i);
  return u.buffer;
}

var fontCache = null;
async function loadFonts(){
  if(fontCache) return fontCache;
  window.BBLP_FONTS = window.BBLP_FONTS || {};
  await Promise.all(FONT_KEYS.map(function(k){ return window.BBLP_FONTS[k] ? null : loadScript('fonts/' + k + '.js'); }));
  var data = {};
  FONT_KEYS.forEach(function(k){
    if(!window.BBLP_FONTS[k]) throw new Error('fonts/' + k + '.js にフォントが入っていません');
    data[k] = base64ToBuffer(window.BBLP_FONTS[k]);
    delete window.BBLP_FONTS[k];
  });
  var fonts = FONT_KEYS.map(function(k){ return {fontKey:k, data:data[k]}; });
  // minitype の標準フォント名にも割り当てておく（スタイルを指定していない部分の予備）
  fonts.push({fontKey:'SourceHanSerifJP-Regular', data:data['BIZUDPGothic-Regular']});
  fonts.push({fontKey:'SourceHanSerifJP-Bold', data:data['BIZUDPGothic-Bold']});
  fontCache = fonts;
  return fonts;
}

// ---- 図の画像 ----
// Web サーバから開いたときは fetch で読む。
// ファイルとして直接開いたとき（file://）はブラウザが読ませてくれないので、
// フォルダを一度選んでもらい、その中のファイルから読む。
function normPath(p){
  try{ p = decodeURI(p); }catch(e){}
  return p.replace(/\\/g, '/').replace(/^\.\//, '');
}
var pickedFiles = null;            // file:// で選んだフォルダの中身（相対パス → File）
function pickFolder(){
  return new Promise(function(resolve){
    var input = document.createElement('input');
    input.type = 'file'; input.webkitdirectory = true; input.multiple = true; input.style.display = 'none';
    var done = false;
    function finish(files){ if(done) return; done = true; input.remove(); resolve(files); }
    input.addEventListener('change', function(){ finish(Array.prototype.slice.call(input.files || [])); });
    input.addEventListener('cancel', function(){ finish(null); });
    document.body.appendChild(input);
    input.click();
  });
}
function findPicked(path){
  if(!pickedFiles) return null;
  var p = normPath(path), base = p.split('/').pop(), hit = null;
  pickedFiles.forEach(function(f){
    var rel = (f.webkitRelativePath || f.name).replace(/\\/g, '/');
    if(!hit && (rel === p || rel.slice(-(p.length + 1)) === '/' + p)) hit = f;
  });
  if(!hit) pickedFiles.forEach(function(f){ if(!hit && f.name === base) hit = f; });
  return hit;
}
async function loadImage(path){
  if(/^https?:\/\//i.test(path)){            // 外部サイトの画像（相手が許可していれば読める）
    var r = await fetch(path, {mode:'cors'});
    if(!r.ok) throw new Error(r.status);
    return r.arrayBuffer();
  }
  if(IS_FILE){
    var f = findPicked(path);
    if(!f) throw new Error('選んだフォルダに見つかりません');
    return f.arrayBuffer();
  }
  var res = await fetch(new URL(encodeURI(normPath(path)), location.href).href);
  if(!res.ok) throw new Error(res.status);
  return res.arrayBuffer();
}
function hasImages(src){ return /^>\s*!\[[^\]]*\]\((?!\s*<?https?:)/m.test(src); }   // 手元の画像があるか

function setup(){
  var btn = document.getElementById('pdf-btn');
  if(!btn) return;
  var label = btn.querySelector('span') || btn;
  var DEFAULT_LABEL = label.textContent;
  btn.addEventListener('click', async function(){
    var src = window.BBLP_GUIDE_SRC;
    if(!src){ alert('guide.md を表示してから押してください。'); return; }
    btn.disabled = true; btn.dataset.busy = '1';
    try{
      // file:// で図があるときは、最初に一度だけ画像の入ったフォルダを選んでもらう（クリック直後でないと開けない）
      if(IS_FILE && hasImages(src) && !pickedFiles){
        label.textContent = 'フォルダを選択…';
        pickedFiles = await pickFolder();
        if(!pickedFiles) pickedFiles = [];      // キャンセルしたら図は差し込み予定枠のまま作る
      }
      label.textContent = '準備中…';
      var results = await Promise.all([import(MINITYPE_URL), loadFonts()]);
      label.textContent = 'PDF を作成中…';
      var pdf = await buildGuidePdf(results[0], src, {fonts: results[1]}, loadImage);
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([pdf], {type:'application/pdf'}));
      a.download = (document.title || 'guide').replace(/[\\/:*?"<>|]/g, '_') + '.pdf';
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function(){ URL.revokeObjectURL(a.href); }, 60000);
    }catch(e){
      console.error(e);
      var msg = e && e.message ? e.message : String(e);
      if(/dynamically imported module|import/i.test(msg)) msg += '\nminitype をネットから読み込めませんでした。ネットにつながっているか確認してください。';
      alert('PDF を作成できませんでした。\n' + msg);
    }finally{
      label.textContent = DEFAULT_LABEL;
      btn.disabled = false; delete btn.dataset.busy;
    }
  });
  if(window.BBLP_GUIDE_SRC) btn.disabled = false;
}
window.BBLP_buildGuidePdf = buildGuidePdf;
if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup); else setup();
})();
