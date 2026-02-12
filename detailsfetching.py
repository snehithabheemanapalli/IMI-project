import pymatgen.core as pg
fe = pg.Element("Fe")
print('atomic mass:',fe.atomic_mass)

print('atomic mass:',fe.Z)
print('melting point:',fe.melting_point)
cmps = pg.Composition("NaCl")
print("weight of composition:",cmps.weight)
cmps["Cl"]

