setx={3,4,5,6,7,8,9,10,11,12}
sety={4,5,6,7,8}
print("The two original sets are:")
print(setx)
print(sety)
print("The numbers that are setx and sety but not in both sets are:")
setz=setx.symmetric_difference(sety)
print(setz)