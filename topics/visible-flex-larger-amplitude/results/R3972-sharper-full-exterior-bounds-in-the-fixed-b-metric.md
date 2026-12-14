# R3972. The finer B exterior has disk price below .128

Keep exactly the 58 closed pieces, boxes, actions and report hashes of R3438. In ppb, every disk costs below $.128$, including 61. Every shoulder except 61 costs below $.303$, with the following separate bounds. No motion changes.

From each SURFACE_SLAB take the maximum of zero-based entries $7,11,12,13$ in the summary vector, the four R3227 tests. The extended initial defect (entry 14) is below $.0235,.0433$ on shoulder and disk. The readings and final costs are bounded by

Region | Reading | Cost
---|---:|---:
Shoulders 19,33,34 | .1771 | .303
Shoulder 0 | .1025 | .188
Shoulder 35 | .0813 | .156
Other 52 shoulders apart from 61 | .0642 | .129
Shoulder 42 (among the preceding 52) | .0401 | .092
All 58 disks | .04401 | .128

Use R3459 with $L=5,n=10,b_*=.081$ and
$(a,b,c,m)=(1.90,.008,.0008,4.67),(7.23,.022,.0131,1.56)$
respectively, using R3438 and entries $4,5,6$. In the 166 angular slots per correcting row at most 83 are nonzero by parity, so R3459's length 84 suffices. Thus $D<563,1266$ respectively and $.006$ suffices including R3203 truncation at the nodes.

For a shoulder reading bounded by $A$ apply R3450 twice since $34\pi/76,362\pi/800<57/40$. As each R3227 filter costs at most $5/3$ on errors, take
$$
 1.415\left[\frac{(A+2.779(.006))/.9687^2+.002}{.9765}+.000201\right]+.000201 .
$$
On the disk use R3227 instead with
$$
 \frac3{128}\big[(34\pi/76)^4+1.25(362\pi/800)^4\big]<.212.
$$
Replace $.9765$ by $.9567$ and $1/.9687^2$ by $1.003/(1-.212(1.266))$. Indeed the denominator commutator now costs at most $.15(\pi/76)/3+.15(\pi/76)^2/8<.003$. This gives the table including restoration and R2618's full time test.

For R3446, use the same mass bounds by its entries $4,5,6$. Substituting $.006$ for both arithmetic allowances in its direct secant tests gives below $.077$ on disk 20 and below $.076,.056$ on shoulder and disk 21.
