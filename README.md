# Yield Weave

**Python** · **v0.1.0**

_Unit converter for temperature, length and mass_

---

## Features

- Temperature: Celsius, Fahrenheit, Kelvin
- Length: meters, km, feet, miles
- Mass: kg, grams, pounds, ounces

## Installation

```bash
git clone https://github.com/DevCode01/yield-weave.git
cd yield-weave
```

## Usage

```bash
./yield-weave.py 25 temp
```

## How it works

Converts a numeric value across three unit families: temperature (Celsius/Fahrenheit/Kelvin), length (mm/cm/m/km/in/ft/yd/mi) and mass (mg/g/kg/t/oz/lb). All conversions use exact formulas.

## Options

- `value` - numeric value to convert
- `temp` - convert between celsius, fahrenheit, kelvin
- `length` - convert between metric and imperial units
- `mass` - convert between metric and imperial weights
- `-h, --help` - show usage

## Example

```bash
$ ./yield-weave.py 25 temp
celsius      25.0000
fahrenheit   77.0000
kelvin       298.1500
```

## License

MIT
