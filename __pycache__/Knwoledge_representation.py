import itertools
print("P\tQ\tNOT P\tP AND Q\tP OR Q\tP->Q\tP <-> Q")
for P,Q in itertools.product([True, False], repeat=2):
    print(f"{P}\t{Q}\t{not P}\t{P and Q}\t{P or Q}\t{(not P) or Q}\t{P==Q}")