# Tilted meridian graphs remove the fold on the two retained helical bridges

Five new complete upper annuli join the translated Smyth disk to the helical belt at $H=1.185$, $A=.71$, $c=-.31$, trial normal radius $.29$. Each uses one graph at every physical longitude. The better retained field has minimum sampled material area $.10940$ on its finer read. Its largest sampled absolute principal curvature is $30.242$ on the strong mirror. The fixed reference metric still has relative error $.96286$. Both signs of the normal-ball test find penetrations.

## One spatial graph and one registration

In the meridian plane use $q=(\log R,z)$. At each world longitude $\phi$, choose a unit vector $a(\phi)$ from the directions of the full endpoint displacement and both physical fixed-longitude velocities, then smooth its angle periodically. Put $b=Ja$ and $d=a\cdot(q_1-q_0)$. For $0\le x\le1$ the graph is
$$
q(x,\phi)=q_0+xd a+b\left[d\int_0^x\sinh f(t,\phi)\,dt+W(x)E(\phi)\right].
$$
Here $W$ is a quintic smoothstep, and $E$ closes the transverse displacement at each longitude. Both endpoint derivatives of $W$ through order two vanish. The endpoint values and radial derivatives of $f$ come from the actual fixed-longitude velocity and acceleration. A compact interior mode makes the transverse displacement strictly increasing in its scalar coefficient. The largest finite moment residual before the closure correction was below $1.1\cdot10^{-14}$. Differentiating $a,b,d,E$ and the same angular functions gives the six physical derivatives. The potential and its angular derivatives use split Gauss–Legendre quadrature of order 14.

At 2048 longitudes the projected displacement was at least $.43047$, and the two endpoint velocity projections were at least $.63442$ and $.95973$. Wherever $d>0$ the first projected coordinate increases exactly by $d$, so the upper graph has a unique point at every longitude and projected coordinate. Its physical area per $dx\,d\phi$ is at least $R\min(1,R)d$. This establishes the mechanism of the construction. The receipts give finite angular minima. Collisions with the reflected lower portion and signed normal offsets require separate comparisons.

A positive piecewise Bernstein derivative changes $x$ to a material radial label. Each material latitude then receives its actual normalized arclength. The circumference fixes $P$. On the working latitude grid a two-by-two matrix inequality selects the best scalar radial lapse. The two stored cubic splines through the **same** log $P$ and log lapse values are used unchanged on both held reads for each retained field.

| Field | Held fixed-metric errors | Held peak curvatures | Finer minimum material area | Finer signed ball penetrations among free samples | Finer quarter excess |
| --- | --- | --- | --- | --- | --- |
| Unskewed, edge width $.06$ | $.962934$, $.962859$ | $30.2119$, $30.2418$ | $.109405$ | $.22320$, $.16023$ | $1.08629$ |
| Positive second angular mode, edge width $.08$ | $.962735$, $.962804$ | $35.3478$, $35.3936$ | $.113513$ | $.23194$, $.16659$ | $1.02966$ |

Both finer peaks lie at $t=.924023$, $\phi=\pi$. For the first field the finer sampled diameter was at least $2.78409$. The inward-center diameter plus $2r$ was at least $3.09723$. The other orderings also fail, including $.21655$ from the first field to the hard pieces. A nominal signed ball of radius $.29$ therefore fails on actual sampled pairs.

The positions on both rims agree to $4\cdot10^{-16}$. With jets ordered as $X,X_s,X_u,X_{ss},X_{su},X_{uu}$, the right helical rim discrepancies are below $(4\cdot10^{-16},5.39\cdot10^{-6},1.30\cdot10^{-13},.006029,.007551,1.34\cdot10^{-9})$. The largest left discrepancy is $2.52\cdot10^{-5}$ in the radial second derivative. The finite spline geometry, its equality of positions, and compatibility with the true smooth donor throughout an open collar are distinct claims.

## Reproducibility and scope

The [official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47373496335) completed job 145182358556 on its first attempt. The new kernel is `b7fcf2bab7f42d2170e02997051c8347401ac21c` and the entry is `1deae51e60127b1436bfeaa222f374ce7501115b`. The configuration SHA-256 is `958e92eb35bd0f3f480ac22ca1aa1814d1d4c853506d32bfad104c38a7ca2b8b`. Trigger `ba235b248be2985cddad63c539abcff834ce542c` restored the previously paid 2048-angle donor. The five new full graphs and four held comparisons took 15.688547833 seconds inside the entry. The 20,554-byte summary SHA-256 is `da38e7d8e8804bab171564013a24273cf12a1541164ec3c89d11bcdbcef3413f`. Artifact `15860162228` is 10,797,309 bytes, SHA-256 `c383bc9a6e9d02f4010418868e14f927612c6b48518b2298d4159ef8f22afe0d`; it contains both frozen clocks and all four held position fields.

The earlier 19-variable Cartesian fits were not repeated. This new construction removes their near-fold on the same hard layout. The strong mirror, quarter-shifted short chords, hard jets and common metric still preclude accepting these fields. The suggested physical control for a new object is the signed transverse unit tangent on each meridian plane. Its derivative with respect to projected arclength is the signed plane curvature.
