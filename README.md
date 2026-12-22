# Basic Amplifier Simulation

A small Python calculator for the midband small-signal voltage gain of a simplified common-emitter stage. It makes assumptions explicit and does not model or verify a physical amplifier.

## Objective

Estimate gain from collector current, collector resistance, load resistance, emitter resistance, and thermal voltage.

## Technologies and requirements

Python 3.9+; Python standard library only.

## Working principle

The model uses `gm = IC / VT`, `Rout = RC || RL`, and `Av = -gm * Rout / (1 + gm * RE)`. The negative sign represents phase inversion. This simplified expression assumes a biased transistor in its small-signal region and ignores transistor output resistance, capacitors, frequency response, bias-network loading, and clipping.

## Implementation and execution

```sh
python3 src/amplifier_gain.py
python3 src/amplifier_gain.py --ic-ma 2 --rc-ohm 4700 --load-ohm 10000 --emitter-ohm 220
python3 -m unittest discover -s tests -v
```

Tests run automatically via GitHub Actions on pushes and pull requests.

## Circuit diagram and results

No physical circuit or measured performance is supplied. The CLI reports a calculated gain and the effective collector load for the input values.

## Applications

A first-pass classroom calculation for discussing transconductance, loading, emitter degeneration, and phase inversion.

## Future improvements

Add frequency-dependent coupling/bypass networks and transistor output resistance, each with documented limits and test cases.

## License

MIT; see [LICENSE](LICENSE).
