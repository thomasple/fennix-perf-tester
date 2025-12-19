import jax
from fennol.ase import FENNIXCalculator
import sys
import os

def setup_jax(device: str):
    ### Set the device
    if device == "cpu":
        jax.config.update("jax_platforms", "cpu")
        jax.config.update("jax_cuda_visible_devices", "")
    elif device.startswith("cuda") or device.startswith("gpu"):
        if ":" in device:
            num = device.split(":")[-1]
            jax.config.update("jax_cuda_visible_devices", num)
        else:
            jax.config.update("jax_cuda_visible_devices", "0")
        device = "gpu"

    _device = jax.devices(device)[0]
    jax.config.update("jax_default_device", _device)
    jax.config.update("jax_default_matmul_precision", "highest")

device = os.environ.get("FENNOL_DEVICE", "cpu")
setup_jax(device)
model_file="fennix-bio1M.fnx"

calc = FENNIXCalculator(model=model_file, gpu_preprocessing=True)

from ase import Atoms
from ase.md.verlet import VelocityVerlet
from ase.io import read
import time
from ase import units

xyz_file = "watersmall.xyz"
atoms = read(xyz_file)
atoms.set_cell([18.643]*3)
atoms.set_pbc([True]*3)
print(atoms)
atoms.calc = calc

dyn = VelocityVerlet(atoms, 1.0 * units.fs)  # 1 fs time step
nsteps = 100_000
steps_per_print = 100
t0 = time.time()
for step in range(1,nsteps+1):
    dyn.run(1)
    if step % steps_per_print == 0:
        t1 = time.time()
        steps_per_second = steps_per_print / (t1 - t0)
        print(f"Step: {step:10}, Energy: {atoms.get_potential_energy():15.5f} eV, Steps/s: {steps_per_second:.2f}")
        t0 = time.time()
