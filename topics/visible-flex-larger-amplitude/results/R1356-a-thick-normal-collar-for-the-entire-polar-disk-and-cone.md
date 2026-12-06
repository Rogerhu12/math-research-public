# R1356 · A thick normal collar for the entire regular polar disk and cone

The actual a3fb disk of R1350, with the terminal-chart switch and the common-circle cone of R1355, has
\[
 \sup |\kappa_i|<.914.
\]
Its full two-sided normal map
\[
 (p,t)\longmapsto X(p)+tN(p),\qquad |t|\le .8,
\]
is an embedding on the entire closed material disk \(0\le r\le R+1\). This includes the Cartesian pole, the central Hermite seam, all 727 annular cells, the change of Cartan chart, the correction at the cone circle, and the outward cone.

This is a normal-bundle assertion for one disk with boundary. It does not assert the reach of a completed closed surface. No shoulder has been attached by this result. The surface and its fixed target metric are exactly those of R1355; they have continuous relative Gram error at most \(5.71925449688\,10^{-7}\).

## Covariant second derivatives of the actual annular chart

Write
\[
 g=E(r)\,dr^2+r^2d\theta^2,\quad
 s=z_r,\quad \tau=z_\theta/r,\quad l=(1-\tau^2)^{1/2},\quad
 V=El^2-s^2,\quad a=-s\tau/l,\quad b=\sqrt V/l .
\]
With \(T=(\cos\phi,\sin\phi)\), \(U=(\sin\phi,-\cos\phi)\), the actual chart obeys
\[
 X_r=(aT+bU,s),\qquad X_\theta=(rlT+D,z_\theta).
\]
Here \(D\) is the horizontal position defect. The ideal unit normal \(n_0\), perpendicular to \(X_r\) and \((rlT,z_\theta)\), has
\(n_{0,z}=\sqrt{V/E}\). The directed gradient bound gives
\[
 |s|,|\tau|<.095,\quad E<1.005,\quad l,\sqrt V>.99,\quad
 n_{0,z}>.98,\quad V^{-3/2}<1.05,\quad \sqrt E<1.003.
\]

Let \(\eta=\phi_\theta-\omega\). The exact Cartan identities are
\[
 \eta_r=c_\theta-\omega_r,\qquad
 D_r=(bT-aU)\eta .
\]
Put \(H=\operatorname{Hess}_g z\). Direct differentiation of the same chart, with the Christoffel symbols of the fixed target metric, gives
\[
\begin{aligned}
 \nabla_{rr}X&=(H_{rr}/n_{0,z})n_0,\\
 \nabla_{r\theta}X&=(H_{r\theta}/n_{0,z})n_0+(bT-aU)\eta-D/r,\\
 \nabla_{\theta\theta}X&=(H_{\theta\theta}/n_{0,z})n_0-rl\eta U+D_\theta.
\end{aligned}
\]
Thus the base normalized Hessian is
\[
 B_0={1\over n_{0,z}}
 \begin{pmatrix}
 (z_{rr}-E'z_r/(2E))/E&
 (z_{r\theta}-z_\theta/r)/(r\sqrt E)\\
 (z_{r\theta}-z_\theta/r)/(r\sqrt E)&
 (z_{\theta\theta}+rz_r/E)/r^2
 \end{pmatrix}.
\]
The remaining mixed and angular entries are bounded by
\[
 {1.003|\eta|+|D|/r\over r},\qquad
 {r|\eta|+|D_\theta|\over r^2}.
\]
These are bounds on the actual vector-valued Hessian. Contracting with the actual normal and using
\(I_X\ge(1-\epsilon)g\) bounds the actual shape operator by the displayed row-sum bound divided by \(1-\epsilon\). No equality \(I_X=g\) is assumed.

### Exact radial bounds and angular transport

For each of the 727 rational radial cells, every Fourier coefficient of \(z\) is its exact quintic Hermite polynomial. Its binary64 words are interpreted as exact dyadic rationals. Power-to-Bernstein conversion is performed with Python Fraction. Before division by \(r^2\), the implementation forms the cancellation-sensitive combinations
\[
 r z_k'-(2k)^2z_k,\qquad rz_k'-z_k.
\]
Their Bernstein hulls bound the angular and mixed entries of \(B_0\) over the whole cell.

The fixed metric uses the original polynomial
\[
 w_0={15W\over8R}r\left(1-\frac23(r/R)^2+\frac15(r/R)^4\right),
 \qquad E=1+w^2,
\]
and its 13 specified compact polynomial windows. All window ends are cell boundaries. Exact polynomial hulls give
\(\sup|E'|\le .023715780038868561\); no sampled derivative replaces this bound.

Let \(F\) be the Darboux residual enclosed by the R1347 continuous rows. The exact connection formula implies
\[
 |c_\theta-\omega_r|=r|F|V^{-3/2}.
\]
At fixed \(r\), \(F\) is a trigonometric polynomial of degree at most 192. The trigonometric Bernstein inequality gives \(|F_\theta|\le192\|F\|_\infty\). Therefore
\[
 |\partial_\theta(c_\theta-\omega_r)|
 \le1.05\,r\|F\|_\infty
 \left(192+\frac{3|V_\theta|}{2V_{\min}}\right),
\quad
 |V_\theta|\le2|s||z_{r\theta}|+2E|\tau||z_{\theta\theta}/r|.
\]
Also
\[
 |(bT-aU)_\theta|
 \le1+\frac{(.095+.095/.99)(|z_{r\theta}|+.095)}{.99}
       +1.003|\eta|.
\]
This follows by using \(L_rT-LcU\) for the ideal horizontal mixed derivative and then adding the \(\eta\) term.

Integrating these bounds over each full radial cell, in both radial directions, encloses \(\eta,\eta_\theta,D,D_\theta\). The inner-circle bounds are the exact weighted Laurent bounds in R1350:
\[
 |\eta(a)|\le24311065050/10^{24},\qquad
 |D(a)|\le1358139800870/10^{24},
 \quad a=9/500.
\]
Their angular derivatives cost at most 128 in the same weighted norm. At the outer circle the actual terminal chart has \(D=D_\theta=0\); its turn defect is constant, has zero angular derivative, and is bounded by \(30578/10^{18}\). Thus both initial conditions belong to the actual charts being joined.

The R1355 switch is the quintic smoothstep on \([.06,.27]\). Its first and second derivatives are bounded by \(15/(8\cdot.21)\) and \(6/.21^2\). The two ideal Hessian vectors differ only by rotation, so convex interpolation preserves their base bound. The covariant product rule adds
\[
 2\chi'\Delta X_r+(\chi''-\Gamma^r_{rr}\chi')\Delta X,\quad
 \chi'\Delta X_\theta,\quad
 (r/E)\chi'\Delta X
\]
to the \(rr,r\theta,\theta\theta\) entries. R1355 bounds the actual phase difference by \(16571901812/10^{18}\) and terminal position difference by \(7974279413/10^{18}\). Radial integration and the two transported \(D\) bounds enclose all three added terms. The actual switched Gram defect used in the denominator is at most \(370745445454/10^{18}\).

## The Cartesian pole and its true seam

For the exact Cartesian polynomial \(P_*\), coefficient absolute sums on
\(|x|,|y|\le .018\) give
\[
 \|D^2P_*\|_{\rm op}\le .545503301905060443.
\]
The three vector components are summed before taking the matrix row bound, so this also bounds contraction with any unit normal.

The R1350 seam is
\[
 C=\sum_{j=0}^2h^jH_j(u)E_j(\theta),\qquad h=.009,
\]
with precisely its published Hermite polynomials and actual jet errors \(E_j\). Let
\[
 d=\sum_j h^{j-1}\|E_j\|_\rho
       \bigl(\|H_j'\|_1+128\|H_j\|_1\bigr),
 \qquad \rho=129/128 .
\]
The original directed seam calculation implies
\(d\le315870155698/(2\cdot10^{20})\), because its Gram upper bound is at least \(2d\).

The weighted coefficient norm gives first angular derivative cost 128 and second derivative cost 66564. For the latter use \(\log(129/128)\ge1/129\) and \(x^2e^{-x}\le4\). The three Hermite coefficient triples
\((\|H_j\|_1,\|H_j'\|_1,\|H_j''\|_1)\) are
\((31,120,360),(14,55,168),(2,8,25)\).
For each triple, both polar Euclidean Hessian row sums are bounded by 600 times
\(\|H_j'\|_1+128\|H_j\|_1\). Since \(r\ge h\) on the seam,
\[
 \|D^2C\|_{\rm op}\le600d/h .
\]
Division by the full R1350 Gram lower bound gives central-disk curvature at most
\(.545608593680374491\).

The exact 727-cell calculation then yields

| Region | Upper bound for both absolute principal curvatures |
|---|---:|
| Cartesian polynomial | .545503301905060443 |
| Entire sewn central disk | .545608593680374491 |
| Full annulus including the actual chart switch | .691631303803762478 |
| Entire switched polar cap | .691631303803762478 |

The maximum annular bound occurs on \([9/500,147/8000]\). These are continuous cell bounds, not maximum values sampled on a mesh.

## The cone correction, including second angular derivatives

Retain the R1355 pure cone \(Y\) and its exact fixed cone metric
\(E\,dr^2+r^2d\theta^2\). The actual join uses
\[
 X=Y+C,\quad C=h\alpha(u)e_1(\theta)+h^2\beta(u)e_2(\theta),
 \quad h=1/8192,\quad u=(r-R)/h,
\]
where
\(\alpha=u(1-10u^3+15u^4-6u^5)\) and \(\beta=u\alpha/2\).
The vectors \(e_1,e_2\) are the actual radial first- and second-jet discrepancies. Outside the correction collar \(C=0\).

The directed kernel uses 240-bit intervals and 257 closed angular cells on a symmetry quarter. It now retains Taylor coefficients through order four in the moving frame. This is necessary because \(e_2\) already contains two angular derivatives of the frame. Differentiating the same physical vectors twice, rather than merely differentiating scalar component norms, gives

| Quantity | Directed upper bound |
|---|---:|
| \(|e_1|\) | \(743365/10^{18}\) |
| \(|e_{1,\theta}|\) | \(519377/10^{18}\) |
| \(|e_{1,\theta\theta}|\) | \(2588084/10^{18}\) |
| \(|e_2|\) | .001208357940147236 |
| \(|e_{2,\theta}|\) | .006743819823764769 |
| \(|e_{2,\theta\theta}|\) | .085669531943599460 |

Absolute coefficient sums of \(\alpha,\alpha',\alpha''\) are \(32,152,600\); for \(\beta,\beta',\beta''\) they are \(16,92,452\). Consequently the normalized covariant correction entries are bounded by
\[
\begin{aligned}
 A&=600|e_1|/h+452|e_2|,\\
 B&=(152|e_{1,\theta}|+92h|e_{2,\theta}|)/R
      +(32h|e_{1,\theta}|+16h^2|e_{2,\theta}|)/R^2,\\
 C_0&=(32h|e_{1,\theta\theta}|+16h^2|e_{2,\theta\theta}|)/R^2
      +(152|e_1|+92h|e_2|)/R .
\end{aligned}
\]
The omitted \(1/E\) and \(1/\sqrt E\) factors only reduce these bounds. Thus the correction operator is at most \(\max(A,C_0)+B\). Adding the pure-cone bound and dividing by the actual Gram lower bound proves
\[
 \sup_{\text{entire cone and correction}}|\kappa_i|
 \le .913011298487849588 .
\]
The extra covariant Hessian bound is .546438194550216583. The whole-disk curvature bound follows, since the six actual spatial jets agree at the common circle.

## A global normal-map lemma on a convex material domain

Let \(X:\Omega\to\mathbb R^3\) be a \(C^2\) immersion on a compact convex planar domain. Suppose
\[
 |X(p)-X(q)|\ge l|p-q|,\quad \|DX\|\le L,\quad \|S_X\|\le K.
\]
If
\[
 t_*KL^2<l^2\quad\hbox{and}\quad t_*K<1,
\]
then \((p,t)\mapsto X(p)+tN(p)\) is an embedding for \(|t|\le t_*\).

Indeed, integrate along the straight material segment. Since
\(DN=-S_XDX\), tangency of \(DX\) and the fundamental theorem of calculus give
\[
 |N(p)\cdot(X(q)-X(p))|
 \le\frac{KL^2}{2}|q-p|^2
 \le\frac{KL^2}{2l^2}|X(q)-X(p)|^2.
\]
The same holds at \(q\). If two normal fibers meet, write
\(x=X(q)-X(p)=tN(p)-uN(q)\). Then
\[
 |x|^2\le t_*KL^2|x|^2/l^2,
\]
so \(x=0\), then \(p=q\), then \(t=u\). The second inequality ensures full rank of the normal map. Compactness gives an embedding, including its boundary.

For our actual disk, R1355 gives
\(\|DP-I\|\le .097563464388647579\). Integration on the material disk gives \(l>.902\). The fixed metric and Gram bounds give \(L^2<1.006\). We may use \(K=1\). With \(t_*=.8\),
\[
 .8(1.006)=.8048<.813604=.902^2,\qquad .8<1 .
\]
This proves the asserted normal collar for the whole joined disk, without replacing a global injectivity argument by separate local curvature bounds.

## Reproduction and identities

The parent disk is public [run47583648821](https://github.com/Rogerhu12/math-research-public/actions/runs/47583648821), artifact15959756718. The actual terminal switch and word packet are public [run47588569638](https://github.com/Rogerhu12/math-research-public/actions/runs/47588569638), artifact15960579724.

| Input | SHA-256 |
|---|---|
| Field | a3fb3ac79a2e08324408ff5904f28e5aa5d34a0e69aa4e91ab097db5bc63d950 |
| Cartesian terms | e2238ce19336165c4a2b4edb4f182d7aa550c344cd098a40ba6725efe0204898 |
| Whole-cap receipt | 5e2fdd7fdcd145336598e0e1adf430804d284c9d9feacf96186196e22a089d7c |
| Terminal switch | 4da678cf1713534a99d09f579ce85982eddf327c7fa09677ac44365c2f08cd82 |
| Cone word packet | ffeb5c9e667dd88d09572d309cb2746eb037a373d81505657582c813a3c82ba1 |
| Raw radial parameters | 9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7 |
| Thirteen metric controls | acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5 |

The new sources are computations/199e704e_cap_second_geometry.py
(SHA79b63b86ba6fedb3e38017a900eec57b21c18efa7dfa35b0ce4c6422ab60cb39)
and computations/199e704e_terminal_cone_second.cjs
(SHAcc8a28e0782bf442b3d15e690ecda69a84440c06d40940551c0c1f75015e45e0).
The Python command takes, in order, field, Cartesian terms, whole-cap receipt, direct annulus receipt, continuous rows, terminal switch, raw parameters and metric controls. The Node command takes the fixed joint_positive_annulus_guard.cjs, cone word packet, 1024, 1 and 1.

Both computations above were actually executed locally. The Python stdout SHA is 9d7fbded5bf889366a14e3d2e2aaefc82a21dc97548f0ec5771fd76f54e9676d. The corrected-cone stdout SHA is 1e63a646100442e2eb122ed9848f5fb31f915467281c4cfabbf2add2df4b3b55. The workflow larger-199e704e-cap-second-geometry.yml reproduces the computations from the two public parents and retains derived outputs only as an Actions artifact. The public execution has now completed successfully in [run47593009310, job145903481189](https://github.com/Rogerhu12/math-research-public/actions/runs/47593009310/job/145903481189), using source commit328a0d5ff08c06000792b53b05bf588dd3fe90f5. Both actual stdout hashes are exactly those above; its logged continuous bounds are the same. Artifact15963965918 has ZIP size1297B and SHA-256 05883284194d7a84faf034a0284e4c576b77c860ab414324619233804fdaf647. All continuous bounds concern this same fixed disk; they are not a completed closed movie.
