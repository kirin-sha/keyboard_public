VIA_ENABLE = yes
VIAL_ENABLE = yes
# Vial のセキュリティモードを使わない（ロック解除の操作なしで、Vial からブートローダーやマクロの編集ができる）
VIAL_INSECURE = yes
ENCODER_MAP_ENABLE = yes
TAP_DANCE_ENABLE = yes

# デバッグ用の機能は使わない（Command は左右 Shift の同時押しなどで意図せず動くことがある）
# 参考: https://zenn.dev/cheena_gb/articles/0b5390c13b09d8
CONSOLE_ENABLE = no
COMMAND_ENABLE = no
