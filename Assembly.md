# Assembly of Thermistor Board

<a href=".\assets\pictures\Temp_Top_Open_with_Plugins_2.jpg" target="_blank">
  <img src=".\assets\pictures\Temp_Top_Open_with_Plugins_2.jpg" style="width: 600px;">
</a>

## Board Recommendation

We need 6 ADC channels from ADC unit 1 exposed. Some boards use I2C pins overlaid on ADC unit 1 channels.

The maximum total ADC sampling rate is 83.3 kHz on the ESP32-S3 and ESP32-C5 and 2 MHz on the original ESP32.

Use the original SparkFun Thing Plus or Thing Plus C when you need the higher sampling rate. The SparkFun ESP32-C5 Thing Plus exposes six ADC1 inputs and can read all three thermistors while Qwiic is enabled.

When setting up the Wheatstone bridge the supply voltage is about 3.3V.
If the thermistor is NTC type, resistance will decrease with temperature.
The minimum resistance is at 45C and will be 4k Ohm and the maximum at freezing about 35k.Therefore one Voltage will be constant at about 1.6V and the other between 0.9 .. 2.5V.

Therefore ADC setting for ESP32 should be chosen as following:

| Choice              | Description    | Voltage Range   |
|---------------------|----------------|-----------------|
| ADC_ATTEN_DB_0,     | No attenuation | 0.1  to 0.95 V  |
| ADC_ATTEN_DB_2_5    | 2.5 dB         | 0.1  to 1.25 V  |
| ADC_ATTEN_DB_6      |   6 dB         | 0.15 to 1.175 V |
| **ADC_ATTEN_DB_11** |  11 dB         | 0.15 to 2.45 V  |

The bridge resistors should be at a ratio of 2 to 1 so that R2 and R3 resistor are 20k and R1 is 10k. This would allow more accurate measurement of temperature in physiological range.

## Soldering

Attach color coded wires to the IO pads. E.g. red for power, black or green for ground and blue or white for digital input/output and yellow for analog wires.

You can insert the wires into the through holes (perpendicular) or or you can attach a short piece of the wires on top of the pad (perpendicular).

The tables below show the connections for the SparkFun Thing Plus C (USB-C), Adafruit Feather ESP32-S3, and SparkFun ESP32-C5 Thing Plus.

### Connections

All six bridge outputs must use ADC1 for continuous sampling. On the ESP32-C5, Qwiic uses GPIO23 (SDA) and GPIO24 (SCL), leaving A0 through A5 available for the thermistors.

| Thermistor board pad | Function | Thing Plus C | Feather ESP32-S3 | Thing Plus ESP32-C5 |
|---|---|---|---|---|
| **A5** | Thermistor 1 A | A5, ADC1-CH7 | D9, ADC1-CH8 | A5, GPIO6, ADC1-CH5 |
| **A4** | Thermistor 1 B | A4, ADC1-CH0 | D10, ADC1-CH9 | A4, GPIO5, ADC1-CH4 |
| **A3** | Thermistor 2 A | A3, ADC1-CH3 | D5, ADC1-CH4 | A3, GPIO4, ADC1-CH3 |
| **A2** | Thermistor 2 B | A2, ADC1-CH6 | D6, ADC1-CH5 | A2, GPIO3, ADC1-CH2 |
| **A1** | Thermistor 3 A | 06/32, ADC1-CH4 | A5, GPIO8, ADC1-CH7 (wire separately) | A1, GPIO2, ADC1-CH1 |
| **A0** | Thermistor 3 B | 10/33, ADC1-CH5 | SCL, GPIO4, ADC1-CH3 (wire separately) | A0, GPIO1, ADC1-CH0 |
| **GND** | Ground | GND | GND | GND |
| **3.3V** | Bridge power | 3V3 | 3V3 | 3V3 |

On the Feather ESP32-S3, turn I2C off (`w0`) before enabling the third thermistor (`c6`). See the [Temperature Firmware guide](https://github.com/MediBrick/Software/blob/main/MediBrick_Temperature/Temperature_Firmware/Temperature_Firmware.md) for configuration.

#### Optional button

Use a normally open momentary pushbutton. Connect one terminal to **GND** and the other to the input below. The firmware enables the internal pull-up and detects a press when the switch connects the input to ground. The switch uses only the input and GND.

| Board | Button input |
|---|---|
| SparkFun Thing Plus C | A10 (GPIO27) |
| Adafruit Feather ESP32-S3 | D12 (GPIO12) |
| SparkFun ESP32-C5 Thing Plus | GPIO0 header pin |

On the ESP32-C5 Thing Plus, solder the button wire to the **GPIO0 header through-hole** and leave the **ALRT solder jumper open**. The jumper is open from the factory and is used to connect the MAX17048 battery gauge's alert output to GPIO0 when bridged. [SparkFun hardware guide](https://docs.sparkfun.com/SparkFun_Thing_Plus_ESP32-C5/hardware/hardware_overview#solder-jumpers)

### Pinouts
- [Thing Plus C Pinout](https://cdn.sparkfun.com/assets/3/9/5/f/e/SparkFun_Thing_Plus_ESP32_WROOM_C_graphical_datasheet2.pdf)

<a href="./assets/ThingPlusC_PinOut.png" target="_blank">
  <img src="./assets/ThingPlusC_PinOut.png" style="width: 500px;">
</a>

- [ESP32 S3 Pinout](https://learn.adafruit.com/assets/110811)

<a href="./assets/adafruit_products_Adafruit_Feather_ESP32-S3_Pinout.png" target="_blank">
  <img src="./assets/adafruit_products_Adafruit_Feather_ESP32-S3_Pinout.png" style="width: 500px;">
</a>

- [Thing Plus ESP32-C5 schematic](https://cdn.sparkfun.com/assets/1/9/7/4/2/SparkFun_Thing_Plus_ESP32_C5.pdf)

<a href="./assets/ThingPlus_C5.png" target="_blank">
  <img src="./assets/ThingPlus_C5.png" style="height: 300px;">
</a>

<a href="./assets/Thing_Plus-ESP32-C5_Board.jpg" target="_blank">
  <img src="./assets/Thing_Plus-ESP32-C5_Board.jpg" style="width: 500px;">
</a>

## Calibration

The resistors are configured the following way:

<img src="./assets/Wheatstone.svg" alt="drawing" height="300"/>

made with https://www.circuit-diagram.org/editor

The Wheatstone bridge resistors should be measured for greater accuracy.

- TP1 - TP3: R1
- TP1 - TP2: R2
- TP2 - TP3: R3

The thermistor resistance is

$R_{Thermistor} = \frac{R_3 (V_{in} R_2 - V_{diff} (R_1+R_2))}{Vin R1 + Vdiff (R_1+R_2)}$

Where $V_{diff} = V_1 - V_2$

$V_1$ and $V_2$ are measured with a microcontroller's ADC converter and they correspond to A0-A1, A2-A3 and A4-A5. ESP ADC is of low quality and linarization and averaging in software is needed.

Example table of 10 boards with 1% accuracy resistors:

Board    | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 |
---|---|---|---|---|---|---|---|---|---|
2026_10 | 9.97 | 19.90 | 19.93 | 19.97 | 9.99 | 19.89 | 19.84 | 9.95 | 19.91 |
2026_9 | 9.94 | 19.89 | 19.95 | 19.92 | 9.95 | 19.92 | 19.91 | 9.95 | 19.92 |
2026_8 | 9.94 | 20.03 | 19.90 | 19.86 | 9.98 | 19.93 | 19.96 | 9.98 | 19.93 |
2026_7 | 9.97 | 19.90 | 19.91 | 19.96 | 9.97 | 19.90 | 19.92 | 9.94 | 19.88 |
2026_6 | 9.94 | 19.89 | 19.91 | 19.90 | 9.97 | 19.91 | 19.91 | 9.94 | 19.89 |
2026_5 | 9.96 | 20.02 | 19.90 | 19.90 | 9.94 | 20.07 | 19.91 | 9.95 | 19.87 |
2026_4 | 9.99 | 19.86 | 20.00 | 19.93 | 9.94 | 19.89 | 19.95 | 9.99 | 19.90 |
2026_3 | 9.96 | 19.95 | 19.89 | 19.89 | 9.94 | 19.96 | 19.91 | 9.96 | 19.99 |
2026_2 | 9.97 | 20.00 | 19.93 | 19.93 | 9.98 | 19.96 | 19.88 | 9.98 | 19.96 |
2026_1 | 9.95 | 19.91 | 19.96 | 19.95 | 9.97 | 19.90 | 19.92 | 9.95 | 19.91 |

After measuring the three resistors of each of the channels we need to close all jumpers in the circuit. There are 11 jumpers.

## Thermistor
Amphenol 10kOhm MA100
https://www.mouser.com/datasheet/2/18/Amphenol_04022020_AAS_920_321E-1826352.pdf


| Temperature | Resistance | R_3/R_T | R_1/R_2 | R_3/R_T | R_1/R_2 |
|---          |---         |---      |---      |---      |---      |
|             |            | 10k/R_T | 10k/10k | 20k/R_T | 20k/10k |
|             |            | V_1     | V_2     | V_1     | V_2     |
| 32C         | 32739 Ohm  | 2.70 | 1.76  | 2.19 | 1.18  |
| 41C         | 25441 Ohm  | 2.53 | 1.76  | 1.97 | 1.18  |
| 50C         | 19925 Ohm  | 2.35 | 1.76  | 1.76 | 1.18  |

Illustrates that ADC_ATTEN_DB_11 and 2/1 ratio is needed between the resistors so that the measurements are in acceptable linear range of the ADC.
