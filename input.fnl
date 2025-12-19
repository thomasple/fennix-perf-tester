device cuda:0
model_file fennix-bio1M.fnx

traj_format arc
per_atom_energy no
energy_unit ev

xyz_input{
  has_comment_line yes
  
  file 48atoms_19260108.xyz
  #file 73atoms_90371895.xyz
  #file 124atoms_71454852.xyz
}
system_name system

# number of steps to perform
nsteps = 1000000
# timestep of the dynamics
dt[fs] = 1.

#time between each saved frame
tdump[ps] = 10.
# number of steps between each printing of the energy
nprint = 100
nsummary = 1000

## set the thermostat
#thermostat NVE
thermostat LGV 

## Thermostat parameters
temperature = 300.
#friction constant
gamma[THz] = 10.
