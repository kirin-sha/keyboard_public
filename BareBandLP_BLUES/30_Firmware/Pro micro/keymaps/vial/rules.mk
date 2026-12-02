VIA_ENABLE = yes
VIAL_ENABLE = yes
# Vial のセキュリティモードを使わない（ロック解除の操作なしで、Vial からブートローダーやマクロの編集ができる）
VIAL_INSECURE = yes
ENCODER_MAP_ENABLE = yes
TAP_DANCE_ENABLE = yes

# ATmega32U4 は容量がきびしいので、使わない機能を外している（LTO は keyboard.json の build.lto）
# 参考: https://zenn.dev/cheena_gb/articles/0b5390c13b09d8
CONSOLE_ENABLE = no
COMMAND_ENABLE = no
SPACE_CADET_ENABLE = no
GRAVE_ESC_ENABLE = no
MAGIC_ENABLE = no

# Vial の QMK Settings タブ（タッピング時間などの調整）を外す。
# アンダーグローの光り方（単色・ブレス・レインボー）を残すため
QMK_SETTINGS = no
