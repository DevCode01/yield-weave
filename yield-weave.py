#!/usr/bin/env python3
# Convert between common units: temperature, length, mass.
import argparse

CONVERTERS = {
    "temp": lambda v: {
        "celsius": v,
        "fahrenheit": v * 9 / 5 + 32,
        "kelvin": v + 273.15,
    },
    "length": lambda v: {
        "meters": v,
        "km": v / 1000,
        "feet": v * 3.28084,
        "miles": v / 1609.344,
    },
    "mass": lambda v: {
        "kg": v,
        "grams": v * 1000,
        "pounds": v * 2.20462,
        "ounces": v * 35.274,
    },
}


def main():
    parser = argparse.ArgumentParser(description="Unit converter")
    parser.add_argument("value", type=float, help="Value to convert")
    parser.add_argument("kind", choices=["temp", "length", "mass"], help="Type of unit")
    args = parser.parse_args()

    for name, val in CONVERTERS[args.kind](args.value).items():
        print(f"  {name:<12} {val:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
