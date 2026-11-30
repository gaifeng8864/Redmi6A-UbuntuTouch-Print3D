# USB 转串口内核模块编译说明 (`4.9.200-Checkmate♛+`)

本目录记录了 `v2.1` 新增的 5 个外置内核驱动模块（`usbserial.ko`、`ch341.ko`、`cp210x.ko`、`ftdi_sio.ko`、`pl2303.ko`）的构建规范与 SHA256 清单。

## 编译关键参数

- 目标内核：`4.9.200-Checkmate♛+ SMP preempt mod_unload modversions aarch64`
- 隔离编译目录：`M=<isolated_build_dir>`，使用 `O=<kernel_obj>` 与 `KBUILD_EXTRA_SYMBOLS=<matched_Module.symvers>`
- 工具链：`ARCH=arm64`、`CC=clang`、`CROSS_COMPILE=aarch64-linux-gnu-`、`CLANG_TRIPLE=aarch64-linux-gnu-`、`LOCALVERSION=+`
- 启用选项：`CONFIG_USB_SERIAL=m`、`CONFIG_USB_SERIAL_GENERIC=y`、`CONFIG_USB_SERIAL_CH341=m`、`CONFIG_USB_SERIAL_CP210X=m`、`CONFIG_USB_SERIAL_FTDI_SIO=m`、`CONFIG_USB_SERIAL_PL2303=m`
