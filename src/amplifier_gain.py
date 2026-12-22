#!/usr/bin/env python3
"""Estimate midband gain of a simplified common-emitter amplifier."""

import argparse
import math


def estimate_gain(
    collector_current_a: float,
    collector_resistance_ohm: float,
    load_resistance_ohm: float,
    emitter_resistance_ohm: float = 0.0,
    thermal_voltage_v: float = 0.02585,
) -> tuple[float, float]:
    """Return (voltage_gain, parallel_output_load) for the stated model."""
    values = (collector_current_a, collector_resistance_ohm, load_resistance_ohm, emitter_resistance_ohm, thermal_voltage_v)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("all inputs must be finite")
    if collector_current_a <= 0 or collector_resistance_ohm <= 0 or load_resistance_ohm <= 0 or thermal_voltage_v <= 0:
        raise ValueError("current, collector/load resistance, and thermal voltage must be positive")
    if emitter_resistance_ohm < 0:
        raise ValueError("emitter resistance must be nonnegative")

    output_load = collector_resistance_ohm * load_resistance_ohm / (collector_resistance_ohm + load_resistance_ohm)
    transconductance = collector_current_a / thermal_voltage_v
    gain = -transconductance * output_load / (1 + transconductance * emitter_resistance_ohm)
    return gain, output_load


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ic-ma", type=float, default=1.0)
    parser.add_argument("--rc-ohm", type=float, default=4700.0)
    parser.add_argument("--load-ohm", type=float, default=10000.0)
    parser.add_argument("--emitter-ohm", type=float, default=0.0)
    parser.add_argument("--thermal-voltage-v", type=float, default=0.02585)
    args = parser.parse_args()
    try:
        gain, load = estimate_gain(args.ic_ma * 1e-3, args.rc_ohm, args.load_ohm, args.emitter_ohm, args.thermal_voltage_v)
    except ValueError as error:
        parser.error(str(error))
    print(f"Effective collector load: {load:.6g} ohm")
    print(f"Estimated midband voltage gain: {gain:.6g} V/V")


if __name__ == "__main__":
    main()
