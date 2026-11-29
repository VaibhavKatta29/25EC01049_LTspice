# LTspice 65nm NMOS – EC2L104

This folder contains my LTspice work for the 65nm bulk NMOS exercise. The work starts with the basic device characteristics, then checks how changing model parameters effects the characteristics and compares the LTspice results with TCAD, and finally simulates a CMOS inverter.

The main device model is the 65nm PTM bulk NMOS BSIM4 model. I have kept the original model file unchanged. Whenever a model parameter had to be modified, I used a separate copy so that the original card is preserved.

The reports are:
- `25EC01049 VAIBHAV KATTA LTSPICE REPORT.pdf`
- `Vaibhav_Katta_LTSPICE_Report.docx`

## Folder contents

### Main LTspice files

| File | Purpose |
|---|---|
| `65NM.asc` | S4 physics check schematic; used for the high-VSAT case. |
| `S1_2_3_Parametric.asc` | S1–S3 schematic for the basic device simulations. |
| `S5.asc` | S5 parametric-variation schematic. The saved copy in the folder is set up for the U0 variation. |
| `NFIT.asc` | S6 schematic using the fitted model card for comparison with TCAD. |
| `Draft1.asc`, `Draft2.asc` | Additional S6 working schematics used while adjusting/comparing the model. |
| `S7.asc` | CMOS inverter schematic and DC voltage-transfer simulation. |

LTspice also creates files such as `.raw`, `.log`, `.plt` and `.net` while simulating. These are simulation data, log/error information, plot settings and generated netlists respectively. They are kept where useful for checking or reopening the simulations.

### Model files (`.pm`)

The `.pm` files are SPICE model cards. They define the electrical behaviour of the MOSFET; the transistor instance in the schematic selects a model by its model name.

**Original model**
- `65nm_bulk.pm` – original 65nm PTM bulk NMOS BSIM4 model card. This is kept as the reference copy and should not be edited directly.

**S4 model variations**
- `65nm_bulk_100vsat.pm` – copy with `VSAT` multiplied by 100 for the high-field velocity-saturation physics check.
- `65nm_bulk_no_UA_UB.pm` – copy with `UA = 0` and `UB = 0` for the mobility-degradation check.

**S2 and S3 model copies**
- `65nm_bulk_S2.pm` – model copy used with the S1–S3 schematic for the transfer-characteristic work.
- `65nm_bulk_S3.pm` – separate model copy associated with the S3 output-characteristic work.

**S5 parameter-variation copies**

Each of these is a separate copy of the original model card. The parameter being studied is replaced by a parameter expression and stepped from the schematic. The model name inside each card is given below; the M1 model name in the schematic must match it.

| Model file | Parameter varied | Model name |
|---|---|---|
| `65nm_bulk_S5_VTH.pm` | `VTH0` | `nmos_vth` |
| `65nm_bulk_S5_TOXE.pm` | `TOXE` | `nmos_toxe` |
| `65nm_bulk_S5_L.pm` | Drawn channel length `L` is varied at the transistor instance | `nmos_l` |
| `65nm_bulk_S5_XL.pm` | `XL` | `nmos_xl` |
| `65nm_bulk_S5_LINT.pm` | `LINT` | `nmos_lint` |
| `65nm_bulk_S5_W.pm` | Drawn width `W` is varied at the transistor instance | `nmos_w` |
| `65nm_bulk_S5_WINT.pm` | `WINT` | `nmos_wint` |
| `65nm_bulk_S5_NDEP.pm` | `NDEP` | `nmos_ndep` |
| `65nm_bulk_S5_NSD.pm` | `NSD` | `nmos_nsd` |
| `65nm_bulk_S5_XJ.pm` | `XJ` | `nmos_xj` |
| `65nm_bulk_S5_NGATE.pm` | `NGATE` | `nmos_ngate` |
| `65nm_bulk_S5_U0.pm` | `U0` | `nmos_u0` |
| `65nm_bulk_S5_VSAT.pm` | `VSAT` | `nmos_vsat` |
| `65nm_bulk_S5_RDSW.pm` | `RDSW` | `nmos_rdsw` |

For the `L` and `W` experiments, the drawn geometry is an instance property of M1, not a model-card parameter. Those values are stepped in the schematic; the corresponding `.pm` copies provide separate model names for the experiments. `XL`, `LINT`, `WINT` and the other listed model parameters are changed in the relevant model-card copy.

**S6 and S7 model files**
- `65nm_bulk_S6_NFIT.pm` – fitted model used for the S6 comparison against TCAD. It contains several tuned parameters, so it is not the untouched nominal model.
- `65nm_bulk_S7.pm` – NMOS model copy used for the CMOS inverter in S7. The PMOS model is defined in the inverter setup/model data.

**Important:** Do not include several alternative copies of the same NMOS model in one schematic unless that is intentional. Include the model file for the experiment being run, and make sure the transistor's model name matches the `.model` name inside that file. Some schematics use `.OPTIONS ALLOW_AMBIGUOUS_MODELS`; this was added during the work to handle model-name conflicts, but using unique model names and the correct include file is still important.

### Work folders

| Folder | Contents |
|---|---|
| `S2/` | S2 exported transfer-characteristic data, Python script, and generated plots. |
| `S3/` | S3 output-characteristic data, Python script, and plots including the `gds` result. |
| `S4/` | S4 exported data and Python scripts for comparing the original model with the `UA = UB = 0` and `VSAT × 100` cases. |
| `S5/` | S5 exported ID–VG and ID–VD data, Excel workbooks, and Python scripts for the parameter variations. |
| `S5 LTSPICE IMAGES/` | Screenshots of the S5 characteristics from LTspice. |
| `S5_Python_Curves/` | Python-generated S5 plots, including the ID–VG and ID–VD curves. |
| `S6/` | TCAD/LTspice comparison data, Python script and comparison plots. |
| `S7/` | S7 inverter-related exported data, Python script and plots. |

### S5 file naming

Inside `S5/`, files are grouped by the parameter name. For example:
- `S5_NDEP_ID_VG.txt` and `S5_NDEP_ID_VD.txt` – exported LTspice data for the NDEP sweep.
- `S5_NDEP.xlsx` – Excel workbook containing the data arranged for plotting.
- `S5_NDEP.py` – Python script used to plot the curves and extract the values.

The same naming pattern is used for the other S5 parameters. The `S5_Python_Curves/` folder contains the corresponding generated figures.

## What each experiment covers

- **S1 – Model card and operating point:** calculated `Leff`, `Weff` and `Cox`, then compared the drain current for two drawn channel lengths.
- **S2 – Transfer characteristics:** simulated ID–VG at two drain voltages and extracted the main device parameters.
- **S3 – Output characteristics:** simulated ID–VD for different gate voltages and calculated `gds` and output resistance.
- **S4 – Physics check:** compared the nominal model with the `UA = UB = 0` and `VSAT × 100` cases.
- **S5 – Parametric variation:** varied one parameter at a time and plotted ID–VG at `VDS = 0.4 V` and ID–VD at `VGS = 1.1 V`. The parameters are `VTH0`, `TOXE`, `L`, `XL`, `LINT`, `W`, `WINT`, `NDEP`, `NSD`, `XJ`, `NGATE`, `U0`, `VSAT` and `RDSW`.
- **S6 – Comparison with TCAD:** compared the LTspice characteristics with the TCAD data and adjusted the model for a closer match.
- **S7 – CMOS inverter:** simulated the inverter voltage-transfer characteristic using a DC sweep of the input voltage.


### Python

Python 3 is used for reading the exported data, plotting the curves and extracting parameters. The scripts use:
- `numpy`
- `pandas`
- `matplotlib`
- `openpyxl` (needed by pandas for Excel `.xlsx` files)




