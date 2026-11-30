"""Build data/roster.csv from the full SCF 2025 public dataset (data/scf2025s.zip -> p25i6.dta).
Keeps: y1 (implicate id), x5910 (living sons/daughters not in the household),
household roster relationship codes x108..x226 (4 = child) and ages x110..x228.
Usage: python3 extract_roster.py path/to/p25i6.dta data/roster.csv"""
import sys, pandas as pd
rel = ['x108','x114','x120','x126','x132','x202','x208','x214','x220','x226']
age = ['x110','x116','x122','x128','x134','x204','x210','x216','x222','x228']
d = pd.read_stata(sys.argv[1], columns=['y1','yy1','x42001','x5910','x8022']+rel+age, convert_categoricals=False)
d.to_csv(sys.argv[2], index=False)
print(d.shape)
