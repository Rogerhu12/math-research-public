# R1719. The normal balls of two aligned saddle caps require more diameter than their eight marks permit

**Status: proved.** Consider the actual $k=a=1$, $R=3/5$ disk of [R1715](R1715-a-finite-reversal-of-the-leading-metric-at-a-fractional-saddle-pole.md). Put its center at height $H$ and a horizontal mirror copy below it at $-H$, both with the same material axes. For a regular closed body containing them as its upper and lower outward sheets, a reach of at least $D/10$ forces its diameter $D>1.80$. This is independent of the intervening shoulder and of the positive separation parameter $H$. The eight marked rims yield the exact symmetric witness $0.36$ along their quarter material turn. Those marks alone therefore cannot certify the target for this aligned pair. A stronger displacement witnessed elsewhere would be a separate possibility.

Let $h=R^2/2=9/50$ and $A=\int_0^R\sqrt{1-2t^2}\,dt$. Since $1-\sqrt{1-2t^2}\le(4/3)t^2$ on this interval, $A\ge R-4R^3/9>1/2$. The top high point is $P=(A,0,H+h)$ and its outward normal is $N=(-s,0,c)$, where $s=3/4$ and $c=\sqrt7/4$. The low point is $(0,A,H-h)$ with normal $(0,s,c)$. The aligned lower disk contains the vertical mirror of the low point and the antipodal counterpart of the high point, with opposite normal at the latter. Embedded disjoint sheets require $H>h$: if $0<H\le h$, the graph and its mirror intersect at a point where the upper graph height is zero.

For a $C^2$ closed embedded boundary of reach $\tau$, the ordered normal-chord inequality on the two low points gives $H-h\ge c\tau$. The closed inward tangent balls of radius $\tau$ at $P$ and $-P$ belong to the enclosed compact body by taking a limit of smaller radii. Its diameter equals its boundary diameter, since a diameter-maximizing pair cannot contain an interior point. The two ball centers are opposite and have horizontal component $A+s\tau$ and vertical component $H+h-c\tau\ge2h$. Consequently
$$
 D/2\ge \tau+\sqrt{(A+s\tau)^2+4h^2}.
$$
Use $\tau=D/10$. After division by $D$, the right side decreases with $D$. Were $D\le1.80$, the inequality at the least restrictive endpoint would require
$$
 (18/25)^2\ge(1/2+27/200)^2+(9/25)^2.
$$
The right side exceeds the left. In particular adjusting the height cannot rescue this specific certificate.

For the eight labels take both signs of the two horizontal axes on each rim and give each the same weight. After the quarter material rotation and its inverse ambient horizontal rotation, the horizontal components agree at $a=1$, and the corrugation changes sign. The two means vanish. The two horizontal cross-covariances are positive and the vertical one is $H^2-h^2>0$. The minimizing full orthogonal Procrustes alignment is the identity. The root mean square displacement equals $2h=0.36$; it is also the maximum displacement of these eight labels in that alignment.

## Changed relative placement

Rotate the lower cap by a quarter turn before reflecting it. At $a=1$, in the same world horizontal coordinates the lower surface is exactly the upper saddle graph translated vertically by $-2H$. For $a>0$ near $1$ the same identity holds if the parameter of the cap used for the lower reflection is $1/a$. This follows by exchanging $x,y$ in the two planar antiderivatives and changing the sign of their quadratic height. The resulting pair has the same given hard metric at every amplitude. The two aligned low points used in the preceding obstruction no longer face each other. Both centered planes still furnish the $0.36$ eight-label witness at the two $a=1$ endpoints.

For $a=1$ write the graph as the difference of its two one-variable functions. At $(x,y)$ in the material disk its squared slope in horizontal world coordinates is
$$
 \frac{x^2}{1-2x^2}+\frac{y^2}{1-2y^2}\le \frac{R^2}{1-2R^2}=9/7.
$$
The projected disk is convex. Indeed the squared inverse horizontal coordinate $x(X)^2$ has positive second derivative $2/(1-2x^2)^2$, and the rim bounds a sublevel of the sum of this function in the two coordinates. Therefore the graph is globally Lipschitz with constant $3/\sqrt7$. For all pairs of points on the translated graphs, the vertical translation $2H$ is at most $|\Delta z|+(3/\sqrt7)|\Delta X_h|$. Their distance is at least $2H\sqrt7/4$. The same estimate with a slightly smaller constant persists for small $|\log a|$ on the whole compact disk. This gives a positive cross-disk separation independently of any proposed shoulder.

## The completed aligned-body computation

The [literal producer](../scripts/r1719/aligned_saddle_shoulders.py) uses actual $C^2$ Cartesian hard jets, an independent horizontal equatorial ring with vertical transverse pose, and mirror reflection. The static amplitude varies from $a=1$ to $e^{0.045}$. Each shoulder is optimized at three successive Fourier resolutions with iteration caps 175, 325 and 380. The final 17-phase, 51-by-192 grid directly compares all three world Gram rows to the initial material map including the actual angular shift. The raw Cartesian degrees of freedom can lose immersion between fitting samples. Every returned word misses the common metric, diameter and positive rolling-support tests. The result is a finite search diagnostic. The analytic obstruction above is independent of all optimization.

| Physical word | Run / job | Final maximum relative Gram defect | Minimum scaled area | JSON SHA-256 | NPZ SHA-256 |
|---|---|---:|---:|---|---|
| broad | 48692736148 / 149672023161 | 15763.60 | 0.0000795860 | `829e97c10bd95d644d23cf9970642f6c994652b51f26b20fb0dfd7eb30bd61d3` | `711c97f842fb7a89516403866897ba4e52232710a108489b9ec551c0a446deb7` |
| low | 48692736148 / 149672023607 | 22463.26 | 0.0000743645 | `13532a5f594808ce20321af0305d98bf63703818931513586a4a89cccf510331` | `d267a94f5c389c5c46b50659bb3001e5fd4a61b62bb4cca4cc7fb27491fc87ea` |
| steep | 48692736148 / 149672023692 | 10741.04 | 0.000123065 | `93285ed36e291f1fe46f9b36c1f17cd073cd6ab80b8771bae71306f23c997559` | `69a885dbf2001f64210e99143888b9df8b5fb38ebd1298e379987c1e38e93653` |

The reproducible scientific trigger is 2ee2c5171ad7aec89a1e3253cda2a32e33c17e99. All stages in all three words reached their stated budgets. The staggered geometry above was not used in that run.
