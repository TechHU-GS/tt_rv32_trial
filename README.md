# LoRa Edge SoC (Tiny Tapeout IHP 26a)

A small RISC-V system-on-chip for a LoRa sensor node, submitted to the [Tiny Tapeout IHP 26a](https://tinytapeout.com/chips/ttihp26a/tt_um_techhu_rv32_trial) shuttle as `tt_um_techhu_rv32_trial` (IHP SG13G2 130 nm, 4×2 tiles, 25 MHz).

**Status:** this repository is the submission snapshot (commit `757aa14`, February 2026). Tiny Tapeout expects chips in February 2027. Not yet tested in silicon.

## What is upstream and what I added

- **CPU:** [TinyQV](https://github.com/MichaelBell/tinyQV) by Michael Bell — an RV32EC core with a 4-bit serial datapath that runs from external QSPI flash and PSRAM. The core and its UART and SPI blocks are in `src/tinyQV/`.
- **I²C master:** Alex Forencich's open-source I²C core (`src/i2c_master.v`, original MIT notice kept).
- **UART:** by Ben Marshall with changes by Michael Bell (`src/tinyQV/peri/uart/`, MIT).
- **My work:** I adapted Michael Bell's `tt10-tinyQV` top level, revised the memory map (`src/project.v`), and added or integrated these blocks:
  - CRC-16/CCITT engine (`crc16_engine.v`, `crc16_peripheral.v`), shared with the seal block
  - bridge from the CPU bus to the I²C core (`i2c_peripheral.v`)
  - watchdog that cannot be disabled once enabled (`watchdog.v`)
  - RTC seconds counter (`rtc_counter.v`) and a separate 1PPS input counter
  - countdown timer with interrupt
  - seal register: a sequence counter with a CRC-16 integrity check (`seal_register.v`)
  - SYS_INFO register with chip ID, version and soft reset
  - integration of Michael Bell's 32-byte latch RAM (`latch_mem.v`)
  - pin-function select, and integration of TinyQV's SPI master for an SX1268 radio

## Memory map

Peripherals sit at `0x8000000`, one 32-bit slot each:

| Slot | Register | Slot | Register |
|---|---|---|---|
| 0x0 | GPIO out | 0x8 | SPI data |
| 0x1 | GPIO in | 0x9 | SPI config / status |
| 0x2 | CRC16 | 0xA | RTC seconds |
| 0x3 | pin-function select | 0xB | seal data |
| 0x4 | UART data | 0xC | countdown timer |
| 0x5 | UART status | 0xD | watchdog |
| 0x6 | I²C data / command | 0xE | seal control |
| 0x7 | I²C prescale | 0xF | SYS_INFO / soft reset |

Pinout and test setup: [docs/info.md](docs/info.md).

## Verification

This snapshot contains only the Tiny Tapeout cocotb smoke test (reset, UART idle). Most verification was done in a separate development repository: block and bus-level simulation testbenches and formal checks on selected blocks before submission, and, after submission, bring-up on an ECP5 FPGA booting from external QSPI flash.

## License

Apache-2.0. TinyQV, the `tt10-tinyQV` top level and `latch_mem.v` are © Michael Bell (Apache-2.0). The UART TX and RX modules are by Ben Marshall, with changes by Michael Bell, under the MIT license. `src/i2c_master.v` is © Alex Forencich (MIT); its full notice is kept in the file.
