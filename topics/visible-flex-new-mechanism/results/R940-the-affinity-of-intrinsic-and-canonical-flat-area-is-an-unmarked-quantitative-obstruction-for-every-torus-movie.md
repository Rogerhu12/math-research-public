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

### A finite physical pole interval for one common affinity

Write $\nu$ for the unit-area flat conformal probability in material coordinates, $m=dA/A$ and $f=\sqrt{dm/d\nu}$, so $B=\int f\,d\nu$. Choose a world origin with $|X|\le R$. A special conformal world change with parameter $b$ has length multiplier $c_b(x)=1/w_b(x)$, where $w_b=1-2b\cdot X+|b|^2|X|^2$. Its normalized half-density relative to the same $\nu$ is exactly
$$
 f_b=\frac{f c_b}{\|f c_b\|_{L^2(\nu)}}.
$$
A positive similarity restores the physical area. Both marked periods are unchanged. At $b=0$ the three true world derivatives of the unmarked affinity form the vector
$$
 G=2\left(\int fX\,d\nu-B\int X\,dm\right).
$$
This vector is invariant under a change of world origin.

Here is a uniform, finite radius for using that derivative. Fix $hR=u<1$ and $K=10R^2/(1-u)^2$. For each Euclidean unit direction $e$ and $|s|\le h$, set $a=\partial_s\log c_{se}$ and let expectations be taken under $f_{se}^2\,d\nu$. Factoring $w_b$ as $|X|^2|b-X/|X|^2|^2$ away from $X=0$ gives $|a|\le L=2R/(1-u)$ and $|\partial_sa|\le M=2R^2/(1-u)^2$. At $X=0$ the two derivatives vanish. With $v=\operatorname{Var}(a)$, direct differentiation gives
$$
 \partial_s^2f_{se}
 =f_{se}\left[(a-Ea)^2-2v
                +\partial_sa-E(\partial_sa)\right].
$$
The squared norm under this probability of $(a-Ea)^2-2v$ is $E[(a-Ea)^4]\le4L^2v$. The other centered term has norm at most $M$. Thus $|\partial_s^2 B(se)|\le\|\partial_s^2f_{se}\|_2\le2L^2+M=K$.

If $|G|>Kh$, along $e=G/|G|$ the derivative is strictly positive on $[-h,h]$. Every value in
$$
 [B-h|G|+Kh^2/2,\ B+h|G|-Kh^2/2]
$$
is attained by a unique pole parameter on this segment. For a continuous compact movie with common $R,h$ and strictly positive uniform derivative margin, any constant in the intersection of these intervals has a continuous choice of physical poles. The same assertion holds using the actual endpoints of the monotone segments. It has no inverse-period or marked-coordinate error.

For an original two-sided reach bound $r_0$, the area-restoring similarity $s_b=(\int w_b^{-2}\,dm)^{-1/2}$ satisfies $s_b\ge(1-u)^2$. At each ordered pair write $k=2N_p\cdot(X_q-X_p)/|X_q-X_p|^2$. Under the physical conformal map its signed value, with the transported normal, becomes $[w_b(X_p)k+2N_p\cdot(|b|^2X_p-b)]/s_b$. This follows by expanding the squared chord under inversion. The same equation holds in each diagonal normal-curvature limit. Therefore a global two-sided lower bound for every such movie section is
$$
 r_b\ \ge\ \frac{(1-u)^2}{(1+u)^2/r_0+2h(1+u)} .
$$
The actual new initial diameter and both endpoint motions must be charged for this same field. The period-affinity fitting code above uses the physical quarter torus's changing two periods and the unmarked affinity together. Its direct five-variable derivative uses $J(-1)=2+2B$ for the unnormalized hinge-square $J(\tau)=\int(\sqrt m-\tau\sqrt\nu)_+^2$. Its held tensor and its two-sided normal contacts use the very same Cholesky world map.

### The small-affinity branch has vanishing area-normalized reach

For a compact continuous family of embedded $C^2$ tori with common positive reach, choose a continuous material point $a$ and a continuous unit outward normal there. Assume the densities $g=\sqrt{d\nu/dA}$ are jointly continuous and positive. For an inversion pole $p_d=X(a)+dN(a)$ put $D=|X-p_d|^2$, $U(d)=\int g/D\,dA$, and $V(d)=\int D^{-2}\,dA$. Its unmarked affinity is $U/\sqrt V$. Uniformly over the family as $d\downarrow0$,
$$
 U/\log(1/d)\to2\pi g(a),\qquad
 d U'\to-2\pi g(a),\qquad d^2 V\to\pi,\qquad d^3 V'\to-2\pi .
$$
Indeed, in a common-size tangent chart $X-X(a)=(y,v(y))$ one has $v=O(|y|^2)$, $\nabla v=O(|y|)$ and $D=|y|^2+(d-v)^2$ comparable to $d^2+|y|^2$. Shrinking the chart gives the logarithmic coefficient by uniform continuity and the planar integral $\int (d^2+|y|^2)^{-1}\,dy$. For $d^2V$ and the leading normal terms in the two derivatives, rescaling $y=d z$ gives the planar integrals of $(1+|z|^2)^{-2}$ and $(1+|z|^2)^{-3}$, which are $\pi$ and $\pi/2$. The terms from $v$ in $dU'$ and $d^3 V'$ are respectively $O(d\log(1/d))$ and $O(d)$. Outside a fixed chart there is uniform separation from the pole by compactness and embedding. In particular,
$$
 B(d)\sim 2\sqrt{\pi}\,g(a)d\log(1/d),\qquad
 B'(d)\sim 2\sqrt{\pi}\,g(a)\log(1/d).
$$
On a sufficiently short normal segment the derivative is positive uniformly. Every sufficiently small fixed positive affinity is attained by a continuous field of poles over the whole movie, with its original marked conformal classes.

For fixed common positive physical area $A_*$ the required length scale is $\sqrt{A_*/V(d)}\sim\sqrt{A_*/\pi}\,d$. Each torus has a nonumbilic point away from its chosen $a$, since a connected totally umbilic closed surface in Euclidean three-space is a sphere. For inversion about $p_d$ the difference between the two transported principal curvatures there, before the similarity, has magnitude $D|\kappa_1-\kappa_2|$. This has a positive lower bound on a neighborhood of each selected time. A finite cover of times gives a uniform bound. After the area-restoring similarity the largest absolute principal curvature grows at least as a positive constant divided by $d$. Meanwhile the distance of the image of $a$ from that of any fixed material point separated from $a$ tends to $\sqrt{A_*/\pi}$. Thus these small-affinity solutions lose relative thickness. The finite pole interval and its actual curvature and chord tests are needed to study thick solutions.

### Upper bounds for a single reference tensor from the full harmonic half-density

In marked flat coordinates $z$ of period one let $f_t=\sqrt{dm_t/dz}$, $B_t=\int f_t\,dz$, and $p_t=f_t-B_t$. Align the charts by any *single* specified translation per time, for instance by assigning the same material point the origin. The conformal metric in those coordinates is exactly $A_t f_t^2 H_t^{-1}$. Thus all nonzero modes of $f_t$, its actual area $A_t$, and its marked matrix $H_t$ yield a positive sufficient test on the original torus, provided the registrations and the resulting material motions are also verified.

Here is an explicit finite tail bound. Use the reference unit-area flat metric $H_0^{-1}$. Assume $\operatorname{Lip}(f_i)\le L_i$ in this metric for $i=0,t$. On the circle use
$$
 J_m(x)=\frac{|\sum_{j=0}^{m-1}e^{2\pi i jx}|^4}{S_m},
 \qquad S_m=\frac{m(2m^2+1)}3,\qquad
 \eta_m=\frac{2m^2-1}{4S_m}.
$$
The nonnegative kernel integrates to one. Its Fourier coefficients vanish outside $|k|\le2(m-1)$. On $|x|\le1/2$ the numerator is at most $\min(m^4,(2|x|)^{-4})$. Splitting its absolute first moment at $1/(2m)$ gives $\int |x|J_m(x)\,dx\le\eta_m$. For $J=J_m\otimes J_m$, define $C_0=\sqrt{(H_0^{-1})_{11}}+\sqrt{(H_0^{-1})_{22}}$. Then
$$
 \|p_t-p_0\|_\infty
 \le E:=\|J*(p_t-p_0)\|_\infty+(L_t+L_0) C_0\eta_m .
$$
The first summand is one finite two-dimensional trigonometric polynomial in the measured modes and the chosen translation. On an $s$ by $s$ square grid its maximum absolute value is at most the grid maximum plus
$$
 \frac{\pi^2}{2s^2}\sum_k (|k_1|+|k_2|)^2 |c_k|,
$$
where $c_k$ are its true complex coefficients. At a global signed extremum the first derivative vanishes. Taylor's formula to the nearest grid point bounds the remaining term by this explicit Hessian sum. Enclosures of each coefficient add their error radii by the triangle inequality.

The missing constant costs no inverse power of the affinity. Since the two positive half-densities have unit $L^2$ norm,
$$
 (B_t-B_0)\int(f_t+f_0)=-\int(f_t+f_0)(p_t-p_0).
$$
Thus $|B_t-B_0|\le E$ and $\|f_t-f_0\|_\infty\le2E$. If the true minimum of $f_0$ is at least $b>2E$ and the eigenvalues of $H_0^{1/2}H_t^{-1}H_0^{1/2}$ belong to $[\ell,u]$, the full registered relative spectrum against the fixed initial metric belongs to
$$
 \frac{A_t}{A_0}
 \left[\ell(1-2E/b)^2,\ u(1+2E/b)^2\right].
$$
The chart registration is the harmonic lift at time $t$ inverted after the chosen translation of the initial lift. The macro witnesses for this registration require their own true endpoints. If a true spatial Lipschitz bound or a uniform time enclosure is outstanding, the finite Jackson peak remains a measured component of the test.

The numerical load can use the same material anchor for the entire movie without a fitted phase. For an extremal point $z_*$ the test polynomial is the signed product kernel at $U(q)-U(a)-z_*$ minus its mean. Varying the actual harmonic lift produces in each of its two Poisson adjoints an opposite point mass at $a$ of strength equal to the integrated derivative of that component. The new discrete driver contains checks of both this term and the physical area half-density against central world differences.

### The angular form of the unmarked calibration

The angular distance of unit nonnegative square roots is $\arccos\int\sqrt{\mu\nu}$. Keep the three comparisons used in the affinity proof on the unit Hilbert sphere. Both fixed-multiplier steps have cosine at least $2\sqrt K/(1+K)=\sqrt{1-\varepsilon^2}$. The projection of the harmonic form has cosine at least $2K/(1+K^2)=(1-\varepsilon^2)/(1+\varepsilon^2)$. Replacing two unit vector fields by their pointwise lengths can only increase their inner product. The spherical triangle inequality therefore gives
$$
 |\arccos B(g_1)-\arccos B(g_2)|
 \ \le\ 2\arcsin\varepsilon+2\arctan\varepsilon .
$$
This bound applies to arbitrary registrations. In particular it resolves changes of $B$ near one more finely than a uniform bound on $|B(g_1)-B(g_2)|$.

On one measured section let $M$ be the energy matrix of the two projected trial forms and let $L_j$ be the integrated norm of a trial of energy $M_{jj}$. For either trial the true harmonic angle lies within $\arccos(1/\sqrt{\det M})$ of $\arccos(L_j/\sqrt{A M_{jj}})$. Intersecting the two angle intervals, then comparing two sections on the angular scale, only uses their already integrated areas, trial lengths, and energies.

### The complete screening of the four retained mixed proposals

The four saved material and post-affine programs of the physical quarter torus generated 24 dyadic trials. The completed independent screening bound the retained candidates against the same target on a combined set of 2,231 times and 6,484 material points. It stopped rejected trials at an actual violating site. None improved the two-sided maximum while passing the endpoint and geometry tests. The baseline lower and upper errors were 0.3189342039775176 and 0.3189342039776759. The physical input for the next change is still the genuine Cholesky row 134. The archived finite proposals and the screening can be recovered from run 48829433549, job 150139504131, artifact 16555726676, ZIP SHA-256 `6309e53d35babc5702dcac59c017a27b032cfdef68b7f8e202f2aeb2422b94db`.

### Local Cartesian fields on the second torus

Using the actual conformal half step, three finite programs computed Cartesian fields with every terminal material landmark fixed. Their five constant dyadic gains per field were repriced against the same tensor at 551 times and 7,366 material sites, the focal and two signed ordinary-normal tests at 440 times and 8,991 sites, and the intrinsic laws at 133 times. None passed all geometric gates and improved the independent tensor peak. The actual parent has lower and upper sampled relative errors 0.3167826843147872 and 0.38710207557646137 on this grid, focal ratio 1.0008189734429385 and signed ball ratios 0.9875206906604704 and 0.9938159072882558. The marked-period, hinge and one-dimensional transport discrepancies on the registered comparison are respectively 0.09050714635986856, 0.006188529816525454 and 0.0182925797203314. The three nonzero direction banks were retained. Run 48840837630, job 150180035342, artifact 16558847019, ZIP SHA-256 `21fa163ac8e9a1aff7616089454a4ba6f13642de341fcfdc4cc1028e63791e25`.

### Compact physical curvature corrections at the measured torus contacts

For a material center $p$, a fixed covector $v$, a radius $0<h<1/2$ on the unit periodic parameter torus and a spatial vector $n$, set $u=q-p$ in the local periodic square and use
$$ \psi(q)=\tfrac12(v\cdot u)^2(1-|u|^2/h^2)_+^4,\qquad Y_t=F_t+a\,\eta(t)\psi(q)n . $$

At the center both position and first derivatives stay fixed; the second derivative changes by $a\eta(t) v\otimes v\,n$. The spatial field is $C^3$ across its support boundary and is identically zero near the coordinate cut. The exact bound $\sup|\psi|\le (128/3125)h^2|v|^2$ follows by maximizing $x(1-x)^4/2$ on $[0,1]$. A continuous time hat $\eta$ permits different actual focal neighborhoods to be corrected throughout their time windows. The measured width of a support enters the endpoint witnesses quadratically. For a finite family let $b_i$ be the sum of these certified displacement bounds at endpoint $i$. An initial diameter bound $D$ becomes $D+2b_0$. Each absolute weighted, signed Procrustes lower bound and the unmarked Hausdorff-motion lower bound lose at most $b_0+b_1$. The local jet does not control the rest of the transition annulus. The physical evaluator places independent curvature and secant sites throughout the three support rings and compares the complete registered Gram to the same fixed tensor.

### A second-order posterior interval for the intrinsic and flat area affinity

All norms and pairings below use the true metric and its area form. Let $\alpha$ be the harmonic representative of a fixed nonzero real cohomology class on a smooth closed torus. Its normalized energy measure is canonical flat area, so
$$B=\frac{\int|\alpha|\,dA}{\sqrt{A\int|\alpha|^2\,dA}}.$$
Take a closed test form $u$ in this same class, a real periodic test potential $b$, and any co-closed test form $j$. Put $E=\int|u|^2\,dA$, $V=\int|u|\,dA$, and choose verified bounds
$$
 \|\alpha-u\|_2\le\delta,\qquad
 \big\|u/|u|-db-j\big\|_2\le\rho,\qquad
 0<m\le\inf |u|.
$$
Then the numerator lies in the interval
$$
 V-\langle db,u\rangle-\rho\delta
 \ \le\ \int|\alpha|\,dA\ \le\
 V-\langle db,u\rangle+\rho\delta+\frac{\delta^2}{2m}.
$$
Indeed $e=u-\alpha$ is exact; both $\alpha$ and $j$ are orthogonal to $e$ and $\alpha$ is orthogonal to $db$. The convex tangent lower bound and the square-root tangent upper bound give
$$0\le |u-e|-|u|+\langle u/|u|,e\rangle \le |e|^2/(2|u|).$$
This proves the interval. Orthogonal energy gives $\int|\alpha|^2=E-\|e\|_2^2$. Use $\sqrt{AE}$ for the lower affinity bound after clipping the numerator at zero, and $\sqrt{A(E-\delta^2)}$ for the upper one when $E>\delta^2$. If a test form approaches zero, set its unit form to zero at zeros and use any threshold $m>0$; adding $2\delta\sqrt{\operatorname{area}\{|u|<m\}}$ to the upper numerator bound restores the conclusion without paying a global pointwise minimum. This follows from the $2|e|$ remainder bound on that set.

In periodic parameters a co-closed test is $j=*\gamma$ for any explicitly closed $\gamma$, including affine periods and a periodic exact part. Write $T_1,T_2$ for the true tangents, $J=|T_1\times T_2|$, $N=(T_1\times T_2)/J$, and $L(f)=f_1T_2-f_2T_1$. Then $L(*\gamma)=N\times L(\gamma)$. The two additional integrands for the correction and its residual square are
$$
 \frac{L(db)\cdot L(u)}{J},\qquad
 \frac{|J L(u)/|L(u)|-L(db)-N\times L(\gamma)|^2}{J}.
$$
For a verified two-class energy matrix upper bound $M$ with the first class represented by $u$, one can take $\delta^2=M_{11}(1-1/\det M)$ when $M$ is the true trial matrix; outward evaluation uses its positive upper bound. The determinant-one identity gives $M/\det M\preceq H\preceq M$. An independently certified upper bound on the squared distance to a co-closed trial also suffices. Together these estimates provide a second-order interval when the primal and adjoint residuals are of the same small order, using only finite test potentials and true spatial integrals.
