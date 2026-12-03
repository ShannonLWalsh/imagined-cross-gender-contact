"""Recalculate tails from printed statistics, not original participant data."""
from scipy.stats import f, t
rows = [
 ('Exp1 audience main effect', 'F', 4.54, 2, 122, '.04'),
 ('Exp1 sex by audience', 'F', 2.43, 2, 124, '<.10'),
 ('Exp1 male audience subgroup', 'F', 5.57, 2, 60, '.01'),
 ('Exp2 audience by round', 'F', 2.21, 8, 110, '<.10'),
 ('Exp2 no audience R1 vs R5, one sided', 't', 1.91, 38, None, '<.03'),
 ('Exp2 female audience R1 vs R5, one sided', 't', 1.84, 38, None, '<.02'),
 ('Exp2 volunteering omnibus', 'F', 6.07, 2, 57, '<.001'),
 ('Exp2 volunteering female vs male', 'F', 9.64, 1, 38, '<.001'),
 ('Exp2 volunteering female vs absent', 'F', 3.69, 1, 38, '<.05'),
]
print('Contrast\tStatistic\tDF\tPrinted p\tRecomputed p')
for name, kind, stat, d1, d2, reported in rows:
    p = f.sf(stat,d1,d2) if kind=='F' else t.sf(abs(stat),d1)
    print(f'{name}\t{kind}={stat:.2f}\t{d1 if d2 is None else str(d1)+","+str(d2)}\t{reported}\t{p:.8f}')
