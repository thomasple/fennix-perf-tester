# FeNNix-Bio1(M) performance tests
This directory contains some input files and scripts to test performance of the FeNNix-Bio1(M) model.
The file `perf.txt` contains some tests I did on a A100 GPU or CPU(s). All performance numbers are in steps/second.

## Requirements
You need to install the `fennol` package:
```bash
pip install fennol
```
or for CUDA support:
```bash
pip install fennol[cuda]
```
You also need to download the FeNNix-Bio1M model file `fennix-bio1M.fnx`. You can get it with:
```bash
wget https://github.com/FeNNol-tools/FeNNol-PMC/raw/refs/heads/main/FENNIX-BIO1/fennix-bio1M.fnx
```

## Device selection
For all the simulations, you can select the device (cpu or gpu) by setting the environment variable `FENNOL_DEVICE`. For example, to run on GPU, use:
```bash
export FENNOL_DEVICE=cuda:0
```
or for CPU:
```bash
export FENNOL_DEVICE=cpu
```

## molecules simulations with ASE
The script `run_md_ase.py` runs a molecular dynamics simulation with ASE of the molecule given as argument. For example:
```bash
python run_md_ase.py 48atoms_19260108.xyz
```
It will report the energy and average performance (steps/second) every 100 steps.

## water simulations with ASE
The script `run_md_ase_watersmall.py` runs a molecular dynamics simulation with ASE of a small water box (648 atoms). You can run it with:
```bash
python run_md_ase_watersmall.py
```
It will report the average performance (steps/second) every 100 steps.

## simulations with fennol_md
You can run molecular dynamics simulations using the `fennol_md` command line tool. 
This should be faster on GPU than ASE because it avoids CPU/GPU synchronizations.
Performance will be reported every 1000 steps.

For the molecules, uncomment the xyz file you want to simulate in `input.fnl` and run:
```bash
fennol_md input.fnl
```

For the water box run:
```bash
fennol_md input_watersmall.fnl
```

