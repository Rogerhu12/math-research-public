# A marked direction is unnecessary for the area affinity of an embedded torus

On a Riemannian torus let $m_g=dA_g/A_g$ be its area probability and let $d_g$ denote the area probability of its flat uniformizing metric. Define
$$B(g)=\int\sqrt{m_g d_g}.$$
The integral uses the geometric mean of the two densities in any common coordinates. It is invariant under every diffeomorphism, either orientation, a rigid motion and uniform spatial scaling. If $\omega$ is any nonzero real harmonic one-form, its pullback to flat coordinates has parallel coefficients. Conformal invariance of the two-dimensional Dirichlet density then gives
$$d_g=\frac{|\omega|_g^2\,dA_g}{\int|\omega|_g^2\,dA_g},\qquad B(g)=\frac{\int|\omega|_g\,dA_g}{\sqrt{A_g\int|\omega|_g^2\,dA_g}}.$$
All choices of nonzero real period direction give the same $B(g)$. The smooth statement extends to positive $C^1$ metrics by smooth uniform approximation. Coercivity and the harmonic variational equations give strong energy convergence of each fixed marked representative, and the displayed numerator and denominator then converge. This covers the first fundamental forms of $C^2$ embedded tori.

Suppose two tori can be registered, with arbitrary choices of their markings, inside $(1-\varepsilon)g_*\preceq g_i\preceq(1+\varepsilon)g_*$ for the same comparison metric. Set $K=(1+\varepsilon)/(1-\varepsilon)$. Then
$$
|B(g_1)-B(g_2)|
\le 2\sqrt{2-4\sqrt K/(1+K)}+\sqrt{2-4K/(1+K^2)}
=\frac{2\sqrt2\varepsilon}{\sqrt{1+\sqrt{1-\varepsilon^2}}}
+\frac{2\varepsilon}{\sqrt{1+\varepsilon^2}} .
$$
In particular one part per million allows a difference below $0.000004000001$.

To prove the estimate, pull both metrics into the common atlas. Their area Jacobians $J_i$ have ratio in $[K^{-1},K]$. Their conductivities $C_i=J_i g_i^{-1}$ obey the same two-sided matrix comparison by taking the ratio of the two principal stretches. In the $C_1$ energy inner product, normalize a harmonic representative $u_1$ of any nonzero class to norm one and write its second representative $u_2=u_1+d$. The correction is exact and $\langle u_1,d\rangle_1=0$. Second-metric harmonicity gives $\langle d,u_2\rangle_2=0$. The positive relative conductivity, multiplied by $2/(K+K^{-1})$, differs from the identity by at most $b=(K-K^{-1})/(K+K^{-1})$ in operator norm. Hence $\|d\|_1^2\le b\|d\|_1\sqrt{1+\|d\|_1^2}$, and $\|d\|_1\le(K-K^{-1})/2$. The distance between the two unit vectors obtained by normalizing $u_1,u_2$ in this same Hilbert space is at most $\sqrt{2-4K/(1+K^2)}$. Taking pointwise lengths in $C_1$ can only decrease this $L^2$ distance.

For the change of conductivity at fixed $u_2$, the pointwise length multiplier belongs to $[K^{-1/2},K^{1/2}]$. If a positive multiplier lies in $[a,b]$, normalizing its action on a unit $L^2$ vector gives affinity at least $2\sqrt{ab}/(a+b)$. Indeed $x^2\le(a+b)x-ab$ and minimization over its mean gives the bound. The resulting $L^2$ distance between the normalized pointwise lengths is at most $\sqrt{2-4\sqrt K/(1+K)}$. The same argument applied to $\sqrt{J_2/J_1}$ bounds the distance between $\sqrt{m_1}$ and $\sqrt{m_2}$. Cauchy–Schwarz for the two unit-density factors now gives the stated estimate. The choice of period direction was made after the registrations, so the argument has no hypothesis on their relative mapping class.

## Enclosures by trial forms

Write $G=T T^\top$ in local unit-period coordinates and $R$ for rotation by a right angle. If $w=c+du$ is a trial closed representative with energy $E$, then its numerator is simply $L=\int|T^\top Rw|$. If the true minimum energy is at least $e>0$, orthogonal projection onto the true harmonic representative gives
$$\left|B(g)-\frac{L}{\sqrt{A E}}\right|\le \sqrt{2-2\sqrt{e/E}}.$$
Here both normalized energy densities are taken using the same metric. This reduces a directed affinity enclosure to a complementary energy bound and positive integrals of $|T^\top Rw|$ and area. It also separates genuine continuum bounds from values computed by Fourier collocation.

A second-order enclosure is also available. Let $\delta=w-w_*$, $e\le E_*\le E$, $P=T^\top R$, $v=P^\top(Pw/|Pw|)$ and suppose $|Pw|>0$. For any scalar $p$ and divergence-free coordinate flux $s$, put
$t^2=\int(v-C\nabla p-s)^\top C^{-1}(v-C\nabla p-s),\qquad d=\int\nabla p\cdot Cw.$
Since $\delta$ is exact, $\int s\cdot\delta=0$ and $\int\nabla p\cdot C\delta=d$. Convexity and the affine upper tangent to the square root give
$0\le|Pw-P\delta|-|Pw|+v\cdot\delta\le\frac{|P\delta|^2}{2|Pw|}.$
Consequently the true harmonic numerator lies between $L-d-t\sqrt{E-e}$ and $L-d+t\sqrt{E-e}+\tfrac12\|J/|Pw|\|_\infty(E-e)$. Bounds on the scalar adjoint and a divergence-free flux can therefore reduce the effect of the energy gap without knowing the exact harmonic representative.

## Physical variation

Let $w$ now be the true harmonic representative, $u=T^\top Rw/|T^\top Rw|$, and $p$ the zero-mean solution of
$$-\operatorname{div}(C\nabla p)=-\operatorname{div}(R^\top T u/L).$$
The log-affinity variation has a direct coframe term $((Rw)u^\top/L):\delta T$, an area term $-\delta A/(2A)$ and a conductivity term $S:\delta C$ integrated over the material torus, where
$$S=-\operatorname{sym}(\nabla p\,w^\top)-ww^\top/(2E).$$
The adjoint sign follows by differentiating $-\operatorname{div}(Cw)=0$ and integrating by parts twice. The area term is global and the two other terms are integrated against the coordinate measure. Thus all spatial world directions share one scalar adjoint. The expression also applies to a positive definite comparison tensor through an arbitrary matrix square root $T$. Numerical quadrature and its discrete adjoint require their own resolution check.

## The distinction between a Gram parameter and its world map

The signed affine row 134 specifies a positive Gram parameter $P$. Its actual Eulerian row action is $x\mapsto xL$, where $L=\operatorname{chol}(P)$ and $LL^\top=P$; the positive per-time area scale cancels from the normalized invariants. The first integral calculation instead used row action $x\mapsto xP$. Its directed enclosures therefore apply to the auxiliary world with ambient Gram $P^2$. On that auxiliary world the endpoint affinity gap exceeds $.01254679930$, the arbitrary-registration common error exceeds $.00313670561$, and the marked error from phases 0 and 315 exceeds $.05078434514$. Those bounds have been withdrawn for the actual row 134. [Original auxiliary calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48814915650).

The corrected integration takes the interval Cholesky factor of the exact rational $P$ at each station and feeds $L^\top$ to the column-vector integral kernel. The trial potentials use $TL$. Both computations explicitly compare their factors with $P$. The independent older energy-transfer bound uses the square root of the Gershgorin upper bound on the condition number of $P$, which is a valid distortion bound for $L$. The original geometric certificate also explicitly uses the Cholesky factor. The direct spatial integral for row 134 must be read from the corrected physical calculation. [Integral kernel](../scripts/r940_enclose_the_unmarked_area_affinity_and_both_trial_energies_of_a_conformally_and_affinely_changed_spline_torus.py) · [Corrected physical input](../scripts/r940_measure_the_actual_affine_quarter_torus_against_arbitrary_material_registrations_by_its_canonical_flat_area_affinity.py).


The corrected right-Cholesky calculation on sections 0, 315 and 332 accepted 7,095, 6,799 and 6,699 spatial leaves. For the actual world, $|B(G_{332})-B(G_0)|>.01255196126225$, so any material registration has common relative error greater than $.00313799610923$. The marked comparison of phases 0 and 315 gives a common-error lower bound above $.05161976814786$. The comparisons use only the actual physical map and do not transfer to a later world-affine displacement. [Direct right-Cholesky calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48839390862).

## The accepted physical correction and its conformal response

On the second closed torus, a 180-coordinate Cartesian field driven by the harmonic-area affinity has a genuine accepted half step from the second coefficient bank. On 387 true times and 5,608 material sites the maximum relative error against the same frozen target falls from $.33194482140$ to $.33019047308$. The lower spectral error changes from $.31707633718$ to $.31743747726$. At 175 geometric times and 6,141 sites the three signed geometric maxima are below $.995435,.978958,.993333$ at the new initial-diameter gauge. Across 102 harmonic times the maximum absolute affinity error falls from $.01325315558$ to $.01325250245$. The marked period distance changes from $.09059572715$ to $.09059751931$. These finite estimates and the separately verified signed-motion tests select the new physical field; the complete common metric remains open. The field and time nodes are the NPZ from [the calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48811729019), artifact 16538013811, SHA-256 `638c857c631387b15c4b426c3ce72f21d169199643e4166df37d64ce347f0fdf`.

For a further physical Möbius map with denominator $w=1-2b\cdot X+|b|^2|X|^2$ and positive similarity $s$, let $m$ be the source probability area measure and $d$ its canonical flat probability measure. The whole marked harmonic matrix and $d$ are invariant under this change. Thus the true new affinity is

$$ B'=\frac{\int w^{-1}\sqrt{md}}{(\int w^{-2}\,dm)^{1/2}}. $$

In these integrals the square root denotes the geometric mean density with respect to any common background measure. The logarithmic derivative in $b$ is the difference of two expectations of $\nabla_b\log w$, taken under the probabilities proportional to $w^{-2}m$ and $w^{-1}\sqrt{md}$ in this order. The two complete relative metric eigenvalues at each material point acquire the same factor $s^2/w^2$. Every signed normal curvature or ordered normal-chord quotient based at $X$ becomes $[w\kappa+2N\cdot(|b|^2X-b)]/s$. These formulas let the solver price the intrinsic invariant, the full metric and both geometric signs for the same physical map.

### A physical conformal half step on the second torus

The first conformal field at half strength keeps the initial surface fixed. On 579 times and 6,908 material sites the two sides of the same fixed tensor changed from $(.316782685,.385357928)$ to $(.316782685,.383581394)$. On 307 times and 6,189 geometric sites its focal and two signed ball maxima were $.999682145,.990064520,.993654995$. These geometric maxima are sampled. Directed endpoint arithmetic gives $D_0<2.589315194$, material witnesses greater than $.3008038132D_0$ and $.5698461950D_0$, and unmarked separation greater than $.1711632448$. The measured affinity range changed from $[.94614563,.96135658]$ to $[.94614563,.96141462]$. The maximum affinity discrepancy from the fixed reference stayed at $.013252503$ to the displayed precision. At 151 harmonic stations direct reevaluation of the material derivatives agrees with the conformal formula to $7.25\,10^{-14}$. All six affine world coefficients in a successor are relative to this specific half step. Its dyadic poles and scales are in native archive 16544174389 (SHA-256 `b18e9a3e0b9f7ba13dd2a3a075afc04f79f51d33f752313d45576ffe63486518`).

### Waves of the geometric mean of the two area measures

Let $U_i$ be period-one harmonic coordinates on each of two registered tori, expressed in one common integral marking. For nonzero $k\in\mathbb Z^2$ define
$$
A_i(k)=\int \exp(2\pi\mathrm i\,k\cdot U_i)\sqrt{m_i d_i}.
$$
Changing the coordinate origin multiplies the whole set of waves by a single translation character. Put $H_i$ for the energy matrix of the marked harmonic one-forms, $E_i(k)=k^\top H_i k$, and $s_i=\min_{k\ne0}E_i(k)$. Under the comparison assumed above, let $a=\sqrt{2-4\sqrt K/(1+K)}$, $h=\sqrt{2-4K/(1+K^2)}$, and $\delta=(K-K^{-1})/2$. There is a single $\beta\in\mathbb T^2$ with
$$
|A_2(k)-e^{2\pi\mathrm i k\cdot\beta}A_1(k)|
\le 2a+h+\delta\sqrt{E_1(k)/s_1}
$$
for every $k$ simultaneously. The last term may instead use $E_2(k)/s_2$ if the mean for the reverse comparison is used to select the translation. Taking moduli removes both choices of translation. For a shortest integral wave this gives less than $6.000001$ ppm when the common-metric tolerance is one ppm. The bound holds even for arbitrarily concentrated intrinsic area and arbitrarily thin conformal class.

Indeed, $\|\sqrt{m_2d_2}-\sqrt{m_1d_1}\|_1\le 2a+h$ by the two unit-density bounds above. Choose real periodic lifts of $U_2-U_1$, and let $\beta$ be their mean in $d_1$. The proof for harmonic representatives above gives $\|d(k\cdot(U_2-U_1))\|_{C_1}\le\delta\sqrt{E_1(k)}$. The unit-area flat representative of the first torus has first positive Laplace eigenvalue $4\pi^2s_1$. Its energy agrees with the original conductivity energy. Its Poincaré inequality therefore bounds the flat-probability $L^2$ norm of $k\cdot(U_2-U_1-\beta)$ by $\delta\sqrt{E_1(k)/s_1}/(2\pi)$. In the remaining oscillatory integral, Cauchy–Schwarz against $\sqrt{m_1d_1}$ bounds the integral of the absolute phase error by that same flat $L^2$ norm, since $\int m_1=1$. This is where the geometric mean avoids a bound on the maximum conformal factor.

Under arbitrary registration the same integer lattice isomorphism must match all selected waves. A shortest $k$ on the first side has $E_2(k)\le K^2s_2$, by the two variational energy comparisons. This leaves a finite ellipsoid to search; changing orientation can conjugate or permute its waves. With an isolated shortest pair on both sides and a next energy greater than $K^2s_i$ on the second, its modulus is directly comparable without a marking.

For the scalar modulus shape derivative take $u=k\cdot U$, $w=du$, $e=w^\top Cw$, $E=\int e$, $a_0=\sqrt{J/\int J}$ and $b_0=\sqrt{e/E}$. At a nonzero wave choose the phase of a real trigonometric test $\phi(u)$ so that the corresponding integral gives the modulus. Write $v=\phi(u)a_0b_0$ and $I=\int v$. The direct variations of $\log J$ and $e$ have coefficients $(v-Ia_0^2)/2$ and $\gamma=(v/e-I/E)/2$. The remaining potential variation has source $\phi'(u)a_0b_0$, whose integral vanishes. Thus the one periodic adjoint has right hand side $-\operatorname{div}(2\gamma C w)+\phi'(u)a_0b_0$. The resulting conductivity stress is $\gamma ww^\top-\operatorname{sym}(\nabla p\,w^\top)$. This also treats integer multiples of the same harmonic primitive. A physical implementation evaluates and differentiates the first three multiples of two independent short directions on the actual torus.

A posteriori certification of these spatial waves needs no supremum estimate on the unknown harmonic coordinate map. For a closed trial form $\widehat w=k\cdot dx+d\widehat u$ of energy $E$ with certified minimum energy lower bound $e>0$, write $\widehat d=|\widehat w|^2dA/E$ and use the trial lift $\widehat U$ in the oscillatory integral. Let $\sigma>0$ be any lower bound for the shortest integer energy of the canonical flat torus. Then the true modulus and the computed trial modulus differ by at most
$$
\sqrt{2-2\sqrt{e/E}}+\sqrt{(E-e)/\sigma}.
$$
Orthogonal projection of the trial form onto its harmonic representative bounds the $L^2$ difference of the two unit energy square roots by the first term. The squared energy of $d(\widehat U-U)$ is exactly the excess over the minimum. Subtracting its flat mean and using the flat Poincaré inequality gives the second term after multiplying by $2\pi$ and applying Cauchy–Schwarz with the true half-density. The constant phase removed by the mean has no effect on the modulus. A directed trial matrix $M$ with $M/\det M\preceq H$ gives a usable $\sigma$ by shortest-vector minimization in the lower matrix. In a given atlas the trial numerator is $\int e^{2\pi\mathrm i \widehat U}|T^\top R\widehat w|$. Both real components can therefore be integrated using the same genuine surface and trial lift as the complementary energy enclosure.

### The full spatial probability on the canonical flat torus

Use the harmonic chart $U_i$ so that its pushforward of $d_i$ is Lebesgue probability $dz$ on $\mathbb R^2/\mathbb Z^2$. Write $f_i=\sqrt{(U_i)_*m_i/dz}$, $B_i=\int f_i\,dz$, and define the actual probability
$$
P_i=(f_i+1-B_i)\,dz .
$$
Here $B_i\le1$. All its nonzero Fourier coefficients are the half-density waves. Conversely $B_i=\sqrt{1-\int(P_i/dz-1)^2\,dz}$ because $\int f_i^2=1$. Thus the whole probability, with the marked flat matrix and total area, recovers the original metric up to the harmonic chart. One still has to identify translations and lattice markings.

Use on the common flat-coordinate torus the distance of the first unit-area flat metric $H_1^{-1}$ multiplied by $\sqrt{s_1}$, where $s_1$ is its shortest integral harmonic energy. For the same $a,h,\delta$ as above and one single translation $\beta$,
$$
 W_1\big(P_1,(\cdot-\beta)_*P_2\big)
 \le \frac{\sqrt7}{6}(2a+h)+\frac{\sqrt2}{2\pi}\delta .
$$
This is below $2.213993$ ppm for one-ppm common metric tolerance. The estimate permits every marking after applying its actual lattice identification. It has no conformal-factor, injectivity, or modulus hypothesis.

Indeed choose the mean translation as above. If $V=U_2-U_1-\beta$ is the corresponding periodic vector, the scalar energy estimate for all real $k$ and flat Poincaré give
$$
 \int V^\top H_1^{-1}V\,d_1\le \frac{2\delta^2}{4\pi^2s_1}.
$$
For any one-Lipschitz test $\phi$ in the indicated normalized distance, subtract its flat mean when comparing the two geometric-mean densities: the difference of their masses is exactly offset by $(B_1-B_2)dz$. The absolute difference of the test expectations is bounded by
$$
 \|\phi-\bar\phi\|_\infty\,
 \|\sqrt{m_2d_2}-\sqrt{m_1d_1}\|_1+
 \sqrt{s_1}\left(\int V^\top H_1^{-1} V\,d_1\right)^{1/2}.
$$
For the second term use Cauchy–Schwarz against $\sqrt{m_1d_1}$ and $\int m_1=1$.

To bound the first factor, let $L$ be the covolume-one Euclidean lattice of the flat torus. Its dual is a quarter-turn of $L$, so the shortest lattice length is $b=\sqrt{s_1}$. Complete a shortest vector to a basis and reduce the parallel part of the second vector into $[-b/2,b/2]$. The height of the second vector is $1/b$, and minimality gives $b^4\le4/3$. Round first to the nearest row and then to its nearest point on the first lattice axis. The residual rectangular representatives of flat Haar probability have mean squared norm $(b^2+b^{-2})/12$. By translation invariance the mean normalized distance to any point is at most $\sqrt{(b^4+1)/12}\le\sqrt7/6$. The same bounds $\|\phi-\bar\phi\|_\infty$. Taking the dual supremum proves the claim.

There is a full spatial version of the trial enclosure. Let two exact-degree trial lifts have energy matrix $M$ and use one of their columns also to form the normalized energy density $\widehat d$. Write $\widehat B=\int\sqrt{m\widehat d}$ and $\widehat P=\widehat U_*\sqrt{m\widehat d}+(1-\widehat B)dz$. This is a probability even if the trial lift folds. If $H\preceq M$ is the exact harmonic matrix and $\det H=1$, the normalized geometric-mean density changes in $L^1$ by at most $\sqrt{2-2/\sqrt{\det M}}$. Indeed the compulsory dual energy bound gives $H\succeq M/\det M$. Exact projection gives the matrix of the correction energies as $M-H$. Flat Poincaré bounds the normalized vector displacement by $\sqrt{\operatorname{tr}(H^{-1}M)-2}/(2\pi)$. Both eigenvalues of $H^{-1/2}MH^{-1/2}$ are at least one, so their sum minus two is at most their product minus one. Up to one translation,
$$
 W_1(\widehat P,P)\le
 \frac{\sqrt7}{6}\sqrt{2-2/\sqrt{\det M}}+
 \frac{\sqrt{\det M-1}}{2\pi}.
$$
No Jacobian of a numerically inverted harmonic chart is needed for this posterior bound.

For a finite set of integral waves, choose $w_k>0$ and put $N=2\pi\sqrt{\sum w_kE_1(k)/s_1}$. For a fixed translation the weighted complex residual norm divided by $N$ lower-bounds its full spatial transport cost: the corresponding normalized residual trigonometric polynomial has Lipschitz constant at most one by Cauchy–Schwarz. Minimizing over the two coordinates of one translation preserves that lower bound. The current finite Fourier code brackets the minimum using a common translation grid, the analytic gradient and a global Hessian remainder for the **squared** weighted residual; a fitted translation gives the upper side of the finite Fourier minimization, and the grid remainder gives its lower side. Neither side is promoted to an upper bound on full transport. Differentiating a fixed exposed trigonometric test in true world coordinates uses the two periodic harmonic adjoints, one for each component of $U$. The first one also includes the normalized energy density response. All coefficients of the world displacement share these two solves.

### Independent geometry of the conformal half step

The six-direction affine calculation on the physical half step tested thirteen selections against one fixed tensor. None had both a lower complete metric maximum and safe independent geometry. The reference half step had lower and upper errors $.320061656$ and $.328969340$ on 535 times and 7,140 material sites. At 351 independent geometric times and 6,013 sites its focal ratio reached $1.00081897344$, with signed ball ratios $.98195444,.99381591$. The earlier focal maximum $.999682145$ is specific to the earlier grid. This physical half step still needs curvature restoration. At 121 harmonic times its maximum marked-period discrepancy was $.090507147$, its maximum affinity discrepancy $.013252503$, its complete scalar threshold-law discrepancy $.006188530$, and its balanced-law $W_1$ discrepancy $.018292580$. The local Cartesian solve recovers the actual offending spatial sites and times, includes the whole inherited geometric check in its enlarged independent test, and allows a first geometry-restoration step. [Six-direction calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48830907514).
