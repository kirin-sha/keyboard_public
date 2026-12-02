# 二重マトリクス読み取り（keyboard.json の matrix_pins.custom_lite と組み合わせて使う）
# 処理は barebandlp_promicro.c にある。キーボードフォルダ名と同名の .c は QMK が自動でビルドするので SRC 指定は不要

# keyboard.json の custom_lite が効かない環境向けに明示する（標準の quantum/matrix.c を使わない）
CUSTOM_MATRIX = lite
