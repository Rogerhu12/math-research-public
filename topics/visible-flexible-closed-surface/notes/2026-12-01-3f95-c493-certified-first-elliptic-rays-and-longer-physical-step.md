# Locating two first elliptic entries and extending a physical C493 step

At the real 10800-coefficient field `26f9c6ad7665d83630791a07a059f613ee965d6d30c2ca62bed27b38d7f8a937`, the complete Cartesian direction `199b2d9319ccc06c99b679bf2d492a0e1ae240eda44a63321d1f32007cb08186` passed the four-grid search at fraction $1/4$. Fraction $1/2$ preserved the physical search guards and reduced the positive squared mean, but raised the largest branch debt from $0.72723836$ at the parent to $0.77137638$. Two of the four grids attained their new maximum at points which had entered the initial elliptic mask.

For each point use the actual input array of six Cartesian jets and the actual direction jets at phase zero. Interpret these floating-point numbers as their exact binary rationals. Along their affine line write $V=X_x$, $U=X_u$, $A=X_{xx}$, $M=X_{xu}$ and $D=X_{uu}$. With $N=V\times U$ the polynomial
$$
p(a)=(N\cdot A)(N\cdot D)-(N\cdot M)^2-\kappa\,(N\cdot N)^2
$$
has degree at most eight. The cutoff $\kappa$ is the actual binary64 value used for $10^{-10}$. The denominator $(N\cdot N)^2$ is positive on each full examined interval, checked from exact Bernstein coefficient lower bounds for $N\cdot N$. Thus $p$ has the sign of $K-\kappa$. Power-to-Bernstein conversion at $[0,1/2]$ and exact de Casteljau subdivision prove $p\le0$ up to the reported lower endpoints. Exact rational evaluation at each upper endpoint gives $p>0$.

| Original grid and material point | Initial $K$ observed | $K$ observed at $a=1/2$ | Lower endpoint | Upper endpoint |
| --- | ---: | ---: | ---: | ---: |
| Grid 1, chart 1, $x=0.6527777777777799$, $u=0.8035408609719294$ | $-2.1573294433\,10^{-5}$ | $1.3237178606\,10^{-5}$ | $685561408747/2199023255552$ | $171390352187/549755813888$ |
| Grid 3, same chart and $x$, $u=2.8939197470424998$ | $-1.8804156590\,10^{-5}$ | $3.6906424815\,10^{-6}$ | $464816967275/1099511627776$ | $929633934551/2199023255552$ |

The intervals have length $2^{-41}$. The first begins at approximately $0.311757234498$ and the second at $0.422748569031$. These statements concern the literal pointwise affine jets. Independently evaluating the full nonlinear field at the proposed fraction accounts for all other materials, phases and the actual evaluation order.

Rounding the smaller lower endpoint down to the nearest multiple of $1/1024$ gave $319/1024$. The previous fraction $1/4$ was replayed bit for bit from its origin and physical direction before comparing candidates. The full search then evaluated this longer step on 536304 points over all six charts, reconstructed the moving initial Gaussian mask and tested every one of the 2282 retained material principal directions.

| Physical field | Four paired-metric peaks (ppm) | Maximum branch debt | Mean positive squared debt |
| --- | --- | ---: | ---: |
| $a=1/4$, field 4a08 | 164.141801, 190.388824, 183.687109, 192.464739 | 0.724950437080419 | 0.005102444893244242 |
| $a=319/1024$, field 667080ee | 162.728114, 188.885514, 182.178566, 190.762381 | 0.7243878267201753 | 0.005038822225301456 |

The full coefficient SHA-256 is `667080ee7dc9b95b182b05b5a7bf369aedc7b194a1fe4bbef9e032e00523f136` and the position archive SHA-256 is `87c493555b4a77f0a48bf09c78491ed42cfd5c334881ee894a53b86ebcc9d6f3`. The finite curvature maximum was 2.5830476008962595, the material displacement witness 0.1959916927712071 and the smallest retained-ray margin 0.0023578880368569127. The input family, 53d whitening metric, four ordered grids and time interval are those of the earlier 10800-coefficient result. This longer step uses the same physical direction. A newly computed direction from 4a08 would give a separate branch. Positive branch debt, uniform geometry and fixed-metric convergence remain open for these discovery fields.
