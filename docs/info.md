## How it works

LoRa Edge SoC is a RISC-V (RV32EC) based system-on-chip designed for LoRa IoT edge nodes. It integrates the TinyQV bit-serial CPU (by Michael Bell) running at 25MHz with these peripherals:

- **CRC16 engine** with hardware acceleration (shared between CPU and Seal)
- **I2C master** (Forencich AXI Stream core) for sensor communication
- **SPI master** (from TinyQV) for SX1268 LoRa transceiver control
- **Watchdog timer** with configurable timeout
- **RTC counter** with 1-second resolution
- **Seal register**: a sequence counter with a CRC-16 integrity check
- **Countdown timer** with microsecond resolution and IRQ
- **Latch-based memory** (32 bytes on-chip SRAM)

The CPU fetches instructions from external QSPI Flash and uses QSPI PSRAM for data storage. All peripherals are memory-mapped at 0x8000000.

## How to test

1. Connect QSPI Flash (with firmware) and PSRAM to the bidirectional pins
2. Connect a USB-UART adapter to UART TX (uo[0]) and RX (ui[7]) at 115200 baud
3. After reset, the CPU boots from flash. Use firmware that prints a startup message to check UART TX
4. Peripherals can be tested via firmware: I2C sensor reads, SPI LoRa transactions, watchdog kicks, RTC time queries

## External hardware

- **QSPI Flash** (e.g., W25Q128) — connected to uio[0:5] for instruction/data storage
- **QSPI PSRAM** (e.g., APS6404L) — shares SCK and SD0–SD3 with the flash on uio[1:5]; use uio[6] as RAM A chip select or uio[7] as RAM B chip select
- **SX1268 LoRa module** — connected to SPI (uo[3:5], ui[2]) and control pins (uo[1], ui[0:1])
- **I2C sensors** — uo[2] (SCL) and uo[6] (SDA) are push-pull outputs, so use external open-drain buffers with pull-ups on both bus lines; connect bus SDA back to ui[3]. Clock stretching is not supported
- **GPS module** (optional) — 1PPS output to ui[4]
