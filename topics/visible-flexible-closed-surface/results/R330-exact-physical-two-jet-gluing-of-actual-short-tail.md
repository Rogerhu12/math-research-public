# R330. Exact two-jet gluing of the W040 finite collar to the full R329 filled tail

**Proved.** Fix the actual W040 R328 6144-angle finite radial-quintic collar named in the companion numerical note, and the R329 harmonic-nine infinite corrected tail with physical scale $1/2$ and mean mouth height $17/20$. The full-annulus XYZ fields of that note admit an explicit right-end correction that makes their maps $C^2$ at *both* actual geometric mouths. This includes the analytically defined infinite packets and the flat disk. The change at every material point of the finite bridge, with columns indicating true Cartesian angular differentiation $b$ and rows true radial differentiation $a$, has the following Euclidean upper bounds:
 
| $a$ | $b=0$ | $b=1$ | $b=2$ |
|---|---:|---:|---:|
| 0 | $2.364\cdot10^{-15}$ | $1.676\cdot10^{-15}$ | $1.676\cdot10^{-15}$ |
| 1 | $1.608\cdot10^{-14}$ | $1.141\cdot10^{-14}$ | $1.141\cdot10^{-14}$ |
| 2 | $8.480\cdot10^{-14}$ | $6.020\cdot10^{-14}$ | $6.020\cdot10^{-14}$ |

Use the exact binary64 number $L=5134103575202365/9007199254740992$ supplied by the solver literal $.57$. At the left mouth its zero-order trace is the true W040 material curve plus the named finite Fourier perturbation and axis height. Its first two meridional derivatives are taken from the same finite field. This theorem uses that finite collar consistently. An exact Gauss–Codazzi collar with the same homogeneous metric need not have these identical terminal data.

## The left and right Hermite operators

Write $t=s/L$. For each incoming Fourier component $v(s)$ included in the damping, the term $\exp(-ct)H(t)$ uses the unique quintic whose left three jets equal those of $\exp(ct)v(Lt)$ at zero and whose right three jets vanish. The product rule gives exactly the prescribed three left jets. Unexpanded incoming terms are lifted by their own compact quintic on $0\le t\le.095$ with all right jets zero, so no truncation of the nonanalytic W040 curve takes place in its traces. Subtracting the compact lifts of the finitely many expanded modes before adding their damped lifts gives the full left trace, independently of quadrature in selecting the mode amplitudes. All free spline controls have three omitted coefficients at each open quintic-knot boundary, hence all three radial jets vanish there. The initial three jets are periodic functions of $u$; differentiating them gives the required mixed and second angular traces.

At the destination the full normalized R329 radial domain ends at the rational $R=27/20$, and the physical radius is $r=R/2$. The final binary64 knot is strictly larger than $27/20$. Evaluate the true retained quintic on its last interval at $27/20$ using exact rational arithmetic, including its first and second derivatives. In particular the vertical mode at $27/20$ uses the quintic there rather than its value at the last binary knot.

For clarity set $k=\sqrt{72}$, $e=8\cdot10^{-11}$, $W_0=.000055$ and $\phi=k\log R$. On the macro one has
$$
 w=W_0R^{-17},\quad F=eR^9\cos\phi,\quad U=-e\frac3{\sqrt8}W_0R^{-8}\sin\phi.
$$
The R329 identities give $U'=-wF'$, $U''=-9w'F/R$ and $F''=-(w'/w)(F'-9F/R)$, with primes in $R$. With $g_0=(32/9)U^2+(9/2)F^2$, $e_0=(5/9)U'^2+F'^2/2$, the mean radius $h$ and the positive mean vertical derivative $v$ satisfy $h^2=R^2-g_0$, $v^2=1+w^2-e_0-h'^2$. Differentiate these two identities to obtain $h',h'',v'$. Insert the three actual nonzero component profiles at order three $(U,-U/3,F)$; add all of the exact quintic evaluations, scale derivative $d$ by $(1/2)^{1-d}$ and register the *full corrected mean height* to $17/20$. Call these exact coefficient jets $C_d$. Let $P_d$ denote the exported binary mouth table, interpreted as exact binary coefficients.

The Cartesian angular derivative of order $b$ of an order-$m$ vertical mode has norm at most $m^b$ times its amplitude. For each horizontal component the product rule with the rotating frame bounds this by $(m+1)^b$. Multiplying coefficientwise errors by these factors and summing over the three components bounds every angle. The exact-rational and interval source below gives, for example, $\sup|C_0-P_0|<6.743\cdot10^{-17}$, $\sup|C_1-P_1|<3.424\cdot10^{-17}$ and $\sup|C_2-P_2|<1.062\cdot10^{-20}$, in physical units.

Let $H_d(t)$ be the ordinary three right cardinal quintic Hermite factors. Replace the printed-port field by adding
$$
 \sum_{d=0}^2 H_d(t)(-L)^d(C_d-P_d)
$$
in the rotating cylindrical basis. The minus sign accounts for $dr/ds=-1$, where $r$ decreases on entry into the tail. All three jets of this addition vanish at the left end. At the right end the field now has the actual tail's value and two derivatives; tangential differentiation supplies all six Cartesian second-order traces. Taking the sum of absolute coefficients of each polynomial $H_d^{(a)}$, multiplying by $L^{d-a}$ and summing the angle-weighted bounds gives the displayed table. This argument allows any free field coefficients in this representation.

The lower half uses reflection and the R319/R321 arms keep their original material framing. The two linked analytic and finite pieces therefore define one $C^2$ map on the closed material surface, with a $C^2$-continuous phase orbit. Immersion, global embedding, fixed-target accuracy and reach for the whole link require separate estimates. No unlimited nonlinear tail convergence follows from the seam calculation.

Reproduce using the coarse generation commands of R329, then
```sh
python scripts/3f95_short_exact_port.py coarse.json coarse.npz port.json
```
The original SHA-256 values in data/coefficient/port order are `a3ba5eb96efa5ab1eb1b2382b50898ecbc7040516a70c3c0e1aaaa3691c698cf`, `fb887d62468a53abd2ef9062a64c9c616afaa5a23e9f0acec5b9d756991a5fe9`, and `baf2101c392038dbeee15188b4935f59e174e3a64089100ba3b227b14b4ec997`. The source evaluates the square root, trigonometric and logarithm expressions with 70-digit interval precision; the binary polynomials and their derivative weights are rational. No recomputable arrays are archived.
