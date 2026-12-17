# GROMACS-RMSD-RMSF-Analysis
Python-based RMSD and RMSF analysis and visualization of GROMACS molecular dynamics simulations.

## RMSD Analysis

### Comparative RMSD of Three Molecular Systems

The following graph illustrates RMSD variations during 500 ns molecular dynamics simulations of three different systems.

![RMSD Comparison](rmsd500all.jpg)

**Systems:**
- Cognate complex
- Homogentisic acid complex
- DHBA complex

**X-axis:** Time (ns)

**Y-axis:** RMSD (nm)



---

## RMSF Analysis

### Comparative Root Mean Square Fluctuation

The following graph compares residue-wise RMSF values across three molecular systems from molecular dynamics simulations.

![RMSF Comparison](rmsfallpython.jpg)

**Systems compared:**
- Cognate
- Homogentisic acid
- DHBA

**X-axis:** Residue Number

**Y-axis:** RMSF (nm)

### Interpretation

RMSF analysis provides information about residue-level flexibility during molecular dynamics simulations. Higher RMSF values indicate greater positional fluctuations, whereas lower values indicate relatively rigid regions.
