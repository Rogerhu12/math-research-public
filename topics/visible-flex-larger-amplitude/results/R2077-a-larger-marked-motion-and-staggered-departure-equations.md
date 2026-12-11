# R2077 A larger marked motion on the actual counterturn and staggered departure equations

On the R1997 family the prescribed arms alone give
$$
 \delta_{\rm mat}>.257D_0
$$
for sufficiently small regularizations. This holds with the full Euclidean group including reflections. The initial diameter and all-time reach estimates are the same as there. The improvement opens different geometric choices at the mouth. It does not resolve the incompatible metrics in that particular filling.

## The eight labels

Two configurations exchanging the two upper meridians and their lower rotated reflections have, at one material distance along every arm, radii and heights $(x,z_x),(y,z_y)$ in the first and $(y,z_y),(x,z_x)$ in the second, with the arms on both signs of each axis. The lower copies use the exchanged horizontal axes and negated heights. For $x,y>0$ the full quotient for these eight labels is exactly
$$
 \sqrt{(x-y)^2+(|z_x|-|z_y|)^2}.                                      \tag{1}
$$
Indeed both centroids vanish and the cross moment matrix is diagonal with positive horizontal entries and vertical entry proportional to $z_xz_y$. The best possible mean square follows by the diagonal entry bounds on any orthogonal transformation. Keeping both horizontal axes and choosing the appropriate sign for the vertical attains it with all eight residual magnitudes equal, which proves the maximum-norm assertion.

Use arclength s from the respective belt contacts, at $q=Q=.67$ and its exchange. Put $P=\arccos Q,\ \psi=\pi-P$ and $s=\psi-\pi/2$. The long unit turn includes this distance since $\beta<\pi/2$. So does the reverse unit turn since $j>2.30$ by R2073. The actual limiting meridian coordinates there are
$$
 (x,z_x)=(A+1,C),\qquad (y,z_y)=(Y+2h-1,C_s+2Q).
$$
Both heights are positive. Since $A-Y=2Qw$, the result of (1) is
$$
 \sqrt{\big[2Qw+2(1-h)\big]^2+4Q^2(1-hcS)^2}.
$$
Here $h=\sqrt{1-Q^2}<.743$, $cS<.85$ and $Qw=1.004$, giving a value above $2.569$. The two distances s on either side are genuinely the same arm labels. The limiting bound persists with arbitrarily small loss by uniform convergence of those eight positions. Now $D_0<9.98$ suffices, including all free surfaces. Continuity retains the strict result on a terminal interval and the varying-radius witness of R1997 is still available.

## Separating the initial bends

Consider alternative endpoint arms on a belt of quarter length d, using the notation of R1925. The long arm first turns from $\psi$ down to $\beta$ in length $p=\psi-\beta$. Follow this by a straight b, then a unit turn down to zero and a plateau m. The other arm first runs straight for $a\ge p$, then reverses from P to j in length $j-P$, then has a straight e, a unit turn down to zero and a plateau n. Require $p+b\ge a+j-P$. The intervals of strictly positive and strictly negative meridian curvature are then disjoint even across the exchanged arms.

Imposing one height H and one length L is linear in the straight lengths. Set
$$
 M=Y-qa+2(h-\sin j),\qquad V=C_s+ha+2(q-\cos j) .
$$
Then
$$
\begin{aligned}
 m&=A-b\cos\beta,\qquad n=M-e\cos j,\\
 H&=C+1+b\sin\beta=V+1+e\sin j,\\
 L&=\psi+m+b=a+2j-P+n+e,\\
 b&=\frac{\psi+A-a-2j+P-M-(C-V)\tan(j/2)}
 {\sin\beta\tan(j/2)+\cos\beta-1}.
\end{aligned}
$$
Use the last equation when its denominator is nonzero. The first three equations follow by direct unit circle integration. If $p\ge2\arcsin q$, using that last distance as s gives the radial difference $2qw+2q\arcsin q$ already on the first stages, since $\sin(\psi-s)=\sin P$. This motivates considering smaller w.

## Endpoint search

The [switch.py source](../notes/r2077-144.json) for the R1839 loader was run by R2077's experiment 48818437435, job 150100395497. Run the restored script with Python 3.11, NumPy 2.2.6 and SciPy 1.15.3. The output switch.json has SHA-256 `4440ff3ad17165927a056f5314605a4520e28f31fe5c815e1fba2ea62f7c3a88`.

The floating search takes $2^{20}$ scrambled Sobol rows with seed 2077, including $.325\le q\le.84$, $4.45\le d\le6.68$, $.31\le qw\le1.18$, $.20\le\beta\le1.534$, $P+.01\le j\le\pi-.02$, $0\le a-p\le.65$. It evaluates (1) at $s=\min(a,2\arcsin q)$, requiring a score above two. The preliminary filter also needs positive lengths, $a+j-P<p+b$, positive panel allowances, positive radial room for inward centres along the reverse, and several diameter screens on centre pairs and boxes. These include a provisional bound eight before adding the unit neighborhoods. This is a design filter, not a necessary test over all possible fillings.

None of the 1048576 rows passed, so the conditional sampled pair checks had no inputs. The best minimum margin was $-.07696852$ at $q\simeq.72851$, $w\simeq.51628$, with negative $C_s$ and e. The unused sampled helper `belt` in that source has an extra $sqJ$ inside its first parenthesis for the diagonal position b. Delete that summand before making pair tests. At the end of the circular turn with ruling parameter zero, the horizontal centre must be $(d/2-cJ,d/2-cJ)$. The Sobol computation only calls `choose` and is unaffected. This search supplies no global exclusion and no feasible new shape. It motivates sharing the departure interval in more than two stages.
