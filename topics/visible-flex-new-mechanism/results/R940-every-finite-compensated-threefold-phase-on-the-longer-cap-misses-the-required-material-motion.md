# Every finite threefold phase on the longer cap misses the material threshold

Let a single physical cap $F(r,\theta)$ be installed on a horizontal circle of radius $R=1.49$ whose material points are fixed in one rigid frame. In the phase movie the cap moves as $R_{-\phi}F(r,\theta+\phi)$ and the exterior material stays fixed. Here $R_\phi$ is the ordinary rotation about the installation axis. Assume every material latitude has speed at most $\sqrt C r$, and on the outer portion the metric is bounded above by $C$ times the actual longer-cap radial graph metric, with $C\le(1+10^{-6})/(1-10^{-6})$. This includes the near-isometry case when the comparison data imply this upper bound. An arbitrary unknown radial metric need not have those circle lengths.

## A finite-circle estimate

Suppose $F(r,\theta+L)=R_LF(r,\theta)$ with $L=2\pi/j$, $j\ge2$. For $x\in[0,L]$ use $b=(e^{ix}-1)/(e^{iL}-1)$ on the horizontal complex plane and $b_v=x/L$ on the vertical line. If $B$ is this real linear operator, the displacement $F(\theta+x)-R_xF(\theta)$ equals
$$(I-B)\int_0^x F'(\theta+s)\,ds-B\int_x^L F'(\theta+s)\,ds.$$
Indeed $B(R_L-I)=R_x-I$. The two operator norms are respectively $\sin((L-x)/2)/\sin(L/2)$ and $\sin(x/2)/\sin(L/2)$, using concavity of sine to include the vertical factors. Thus the displacement is at most
$$\sqrt C r\frac{x\sin((L-x)/2)+(L-x)\sin(x/2)}{\sin(L/2)}
\ \leq\ \sqrt C r\,\frac{\pi}{j\cos(\pi/(2j))}.$$
The numerator is symmetric and increases up to $L/2$ since its derivative there is the sum of $\sin((L-x)/2)-\sin(x/2)$ and $((L-x)\cos(x/2)-x\cos((L-x)/2))/2$, both nonnegative on the first half. Equivariance reduces every finite phase to this interval. This pointwise estimate also bounds the material displacement after minimization over ambient rigid motions, as the stationary exterior supplies a single comparison pose. It uses the actual finite world curve and imposes no Fourier truncation.

## The whole longer cap

For $j\ge3$ the last coefficient is at most $\pi/(3\cos(\pi/6))$. Hence at all $r\le q=.8835$ every phase has displacement below $1.068329$. For $r\ge q$ apply the exact [tangent-material-chord inequality](R940-tangent-material-chords-bound-every-finite-tilt-of-a-nearly-flat-annular-collar.md) in this same exterior frame. Let $d=\sqrt{R^2-q^2}$ and $I(q)=\int_q^Rw^2\sqrt{1-q^2/r^2}\,dr$. The full distance from either phase to its aligned flat point is at most $B(q)=\sqrt{(C-1)d^2+CdI(q)}$, also uniformly at every larger radius. Here $w^2=\nu^2/(1-\nu^2)$ and $\nu=2.4(1.2975-r)$ from $q$ through $c=1.285$. The complete installed outer tail has $|w|<.031$. The interval sum on 256 affine-ramp cells uses the left slope and right geometric weight, and the last portion costs at most $(R-c).031^2$. This gives $I(q)<.189246$ and $2B(q)<.953018$. In both phases each outside material point is fixed.

Reach at least $D_0/10$ on a closed cap installation implies $D_0\ge2.5R$ by the two opposite inward balls. Thus $.3D_0\ge1.1175$. For the specified preserved latitude lengths and falling profile no threefold or higher cyclic cap can reach the required material motion, even with all nonlinear harmonics allowed by its symmetry. A twofold cap achieving this motion needs a material point at $r>.503051$ and $r<.8835$; use the $j=2$ formula inside and the same chord bound outside. In particular twofold symmetry is not excluded by this argument.

There is also a lower bound on breaking threefold symmetry. Let $E$ be the supremum of $|F(\theta+L)-R_LF(\theta)|$ on the inner radii, $L=2\pi/3$. For $|x|\le L/2$ the displayed integral formula has one extra term $B(F(\theta+L)-R_LF(\theta))$, or the reversed-direction version. Its norm is at most $E/(2\cos(L/4))$. An arbitrary phase uses at most one further rotation by $\pm L$, which costs another $E$. Consequently the required material threshold needs $E>.0311732$ on the inner region. Altering the outer circle, the quotient metric, or the manner in which the exterior material moves requires a new comparison.

[Directed constants](../scripts/r940_bound_the_entire_compensated_phase_motion_for_a_cyclic_long_cap.py), run 48382556566, job 148584242195, trigger 3a219577f48108e3d8ea1748792bf8a12bd745c7, artifact 16325195824 (492 bytes, SHA-256 2e195be01813881bfa9f1b4a35ea81157ca68f84cabe59d48d3f6ce9521c15c1).
