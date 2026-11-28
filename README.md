# LTspice 65nm NMOS - EC2L104

Vaibhav Katta, 25EC01049 (ECE, IIT Bhubaneswar)
Course: EC2L104 Introduction to EDA Tools, Dr. Akshay K

This repo has my files for the LTspice exercise. We were given a 65nm PTM bulk NMOS model card (BSIM4) and had to simulate it, pull out the usual device numbers (Vth, SS, DIBL, Ion/Ioff), see what happens when model parameters change, and finally compare against TCAD and run a CMOS inverter.

The full report is in `25EC01049 VAIBHAV KATTA LTSPICE REPORT.pdf`. There is also a Word version, `Vaibhav_Katta_LTSPICE_Report_FINAL.docx`.

## What each part is

- **S1** - Worked out Leff, Weff and Cox from the model card for L = 65nm and 70nm. Id at Vgs = Vds = 1.1V came out as 186.154 uA for 65nm and 172.857 uA for 70nm.
- **S2** - Id-Vg at Vds = 0.05V and 1.1V. From these I got Vth(lin) = 0.3733V, SS = 89.98 mV/dec (0.05V) and 96.58 mV/dec (1.1V), DIBL = 130.23 mV/V, Ion = 1.1523 mA and Ioff = 66.93 nA at 1.1V.
- **S3** - Id-Vd for different Vgs, then gds and ro using np.gradient. ro goes from about 60 kOhm at Vgs = 0.3V down to about 3.6 kOhm at 1.5V.
- **S4** - Compared the nominal model against UA = UB = 0 and VSAT x 100.
- **S5** - Swept 14 parameters one at a time (VTH0, TOXE, L, XL, LINT, W, WINT, NDEP, NSD, XJ, NGATE, U0, VSAT, RDSW) and extracted Vth, Ion, Ioff and SS for each. Tables are in the report.
- **S6** - Plotted LTspice against the TCAD data (Id-Vg at Vds = 0.4V and Id-Vd at Vgs = 0.9V). They follow the same trend but don't match exactly.
- **S7** - CMOS inverter (NMOS 1u/65n, PMOS 2u/65n, VDD = 1V) with a DC sweep of Vin for the VTC.

## Folder layout

- `*.asc` - LTspice schematics. `S1_2_3_Parametric.asc` is for S1 to S3, `65NM.asc` for the VSAT case in S4, `S5.asc` for the S5 sweeps, `NFIT.asc`, `Draft1.asc` and `Draft2.asc` for S6, and `S7.asc` for the inverter. `Draft3.asc` and `Draft4.asc` are empty.
- `65nm_bulk*.pm` - model cards. The plain one is the nominal card and the others are copies with one thing changed for each experiment.
- `*.raw`, `*.log`, `*.plt` - LTspice output files.
- `S2/`, `S3/`, `S4/`, `S6/`, `S7/` - exported data, Python scripts and plots for each part.
- `S5/` - exported data, Excel sheets and a Python script for each parameter.
- `S5 LTSPICE IMAGES/` - screenshots of the LTspice plots for S5.
- `S5_Python_Curves/` - the matplotlib plots for S5.

## Running it

You need LTspice (free from Analog Devices; I used version 26.0.2 on Windows) and Python 3 with numpy, pandas and matplotlib:

    pip install numpy pandas matplotlib

To simulate, open a `.asc` file in LTspice and press Run. Keep the matching `.pm` file in the same folder, because the schematic loads it with `.inc`. The schematics also use `.OPTIONS ALLOW_AMBIGUOUS_MODELS`, otherwise the model name clashes with LTspice's built-in ones.

To plot, go into the folder and run the script from there, since the scripts read their data files by relative path. For example:

    cd S6
    python S6.py

## Notes

- Unless stated otherwise the device is W = 1um, L = 65nm.
- Vth is given two ways in the report: linear extrapolation (Vth,lin) and constant current (Vth,cc).
- The model card is from the PTM project (ASU).
