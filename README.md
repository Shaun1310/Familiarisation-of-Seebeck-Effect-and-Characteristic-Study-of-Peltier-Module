Seebeck Effect and Peltier Module Characterization: Flame, Heated Area and Sunlight Studies
# Seebeck Effect and Peltier Module Characterization

Bachelor of Physics project report, Department of Physics, Christ College
(Autonomous) Irinjalakuda, University of Calicut (March 2024).
Supervisor: Aswathi P V.

The project verifies the Seebeck effect with simple metal junctions and
characterizes a Peltier module as a heat-to-voltage generator.

## Experiments

| # | Experiment | Variable | Setup |
|---|-----------|----------|-------|
| 1 | Seebeck effect | Junction material | Cu–Al (strip), Cu–Al (rod), Fe–Cu heated at the junction, multimeter across free ends |
| 2 | Flame displacement | Position in flame | Module held in innermost, middle and outermost flame zones |
| 3 | Heated area | Opening in cardboard mask | 4, 3, 2 and 1.5 cm openings, and fully covered |
| 4 | Sunlight | Time of day and height | Convex lens focusing sunlight on the module, 10 AM to 4 PM, at 25 m and at ground level |

## Results at a glance

Seebeck verification (last reading, voltage still rising):

| Junction | Voltage (mV) | At time (s) |
|----------|-------------|-------------|
| Cu–Al (strip) | 1.6 | 5 |
| Cu–Al (rod) | 1.0 | 5 |
| Fe–Cu | 30 | 5 |

Peltier module as a generator:

| Condition | Voltage (mV) | At time |
|-----------|-------------|---------|
| Innermost flame zone | 42 | 6 s |
| Middle flame zone | 67 | 6 s |
| Outermost flame zone | 97 | 6 s |
| 4 cm opening | 47 | 6 s |
| 3 cm opening | 32 | 6 s |
| 2 cm opening | 23 | 5 s |
| 1.5 cm opening | 15 | 4 s |
| Fully covered | 6 | 4 s |
| Sunlight, 25 m (peak) | 50.1 | 2 PM |
| Sunlight, ground (peak) | 47.9 | 2 PM |

Main observations:

- Voltage rises as the junction or module heats up in every experiment.
- Fe–Cu gave a far larger voltage than Cu–Al.
- The outer flame zone gave the highest voltage.
- A smaller heated opening gave a lower voltage.
- Sunlight output peaked at 2 PM and fell by 4 PM.

## Background

- Seebeck effect: a temperature difference across a conductor gives an
  emf, V = S·ΔT.
- Peltier effect: current through a junction moves heat from one side
  to the other, so the module can cool or heat.
- Thermoelectric figure of merit: ZT = S²σT / κ.
- Peltier modules use alternating p- and n-type semiconductor pillars
  (usually bismuth telluride), electrically in series and thermally in
  parallel.

## Reproduce the plots

```bash
pip install matplotlib
python scripts/plot_data.py
```

Plots are saved in `plots/`.

## Repository structure

```
├── README.md
├── report/shaun_bsc.pdf
├── scripts/plot_data.py
├── plots/           # generated figures
└── LICENSE
```

## Limitations

- Temperatures were not measured, so Seebeck coefficients could not be
  calculated. Only voltage versus time was recorded.
- Each condition was run once, with no repeats or error estimates.
- Readings were still rising when the runs stopped, so the values above
  are last readings, not steady-state values.
- Heat input (flame distance, lens focus, ambient conditions) was not
  controlled or quantified.

## License

Code: MIT. Report text: CC BY-SA 4.0 (see note in the upload checklist).
