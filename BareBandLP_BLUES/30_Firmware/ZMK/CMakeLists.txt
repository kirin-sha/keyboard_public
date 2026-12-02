# Copyright (c) 2026 Kirin-sha
# SPDX-License-Identifier: MIT

if(CONFIG_ZMK_KSCAN_GPIO_DUPLEX_MATRIX OR CONFIG_BAREBANDLP_STATUS_LED OR CONFIG_BAREBANDLP_ZDKM_AUTO_UNLOCK)
  zephyr_library()
  zephyr_library_sources_ifdef(CONFIG_ZMK_KSCAN_GPIO_DUPLEX_MATRIX drivers/kscan/kscan_gpio_duplex_matrix.c)
  zephyr_library_sources_ifdef(CONFIG_BAREBANDLP_STATUS_LED src/status_led.c)
  zephyr_library_sources_ifdef(CONFIG_BAREBANDLP_ZDKM_AUTO_UNLOCK src/zdkm_auto_unlock.c)
  zephyr_library_include_directories(${APPLICATION_SOURCE_DIR}/include)
endif()
