# ESP-01 + MAX7219 8-digit display

PlatformIO / Arduino demo that displays **-23.2°23r** on an 8-digit
seven-segment module driven by MAX7219. The values are placeholders.

## Wiring

| MAX7219 module | ESP-01 |
| --- | --- |
| DIN | GPIO0 |
| CLK | GPIO2 |
| CS / LOAD | GPIO3 / RX |
| GND | GND |
| VCC | Regulated 5 V, per module requirements |

ESP-01 GPIOs are 3.3 V. A MAX7219 module powered from 5 V may require level
shifting on DIN, CLK, and CS for reliable logic levels. Use a common ground.
GPIO3 is UART RX and is repurposed as a GPIO, so serial receive is unavailable.
GPIO0 and GPIO2 are boot-strapping pins; leave them HIGH during reset/boot.
Hold GPIO0 LOW only when entering the bootloader.

## Display format

There are exactly eight digit cells: minus, 2, 3 with its decimal point, 2,
degree mark, 2, 3, and lowercase r. That renders as **-23.2°23r**. Since the
module is seven-segment, the degree mark is approximated with the top and
middle segments; lowercase r uses segments E and G.

## Build and flash

1. Install PlatformIO (VS Code extension or CLI).
2. Open this repository as a PlatformIO project and select esp01_1m.
3. Connect a 3.3 V USB-to-serial adapter and build/upload.
4. Enter bootloader mode if needed, then upload and reboot normally.

Change DEMO_TEMPERATURE_C and DEMO_HUMIDITY_PERCENT in src/main.cpp for
different values. The current readings are static demo data, not sensor
measurements.
