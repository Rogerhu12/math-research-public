# A fixed radial sphere metric has a single global mean-curvature equation

Fix a particular positive material metric $g=\lambda(z)g_{\rm round}$, including the modulus, scale and prescribed open cores. A coordinate map used to prepare a physical sphere can still change. Its realization in fixed material coordinates is $X\circ Q^{-1}$. The following existence criterion concerns that one $g$ on the entire sphere. The [506-parameter calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47879359037) reduced the sampled maximum log-metric discrepancy from $0.63224367$ to $0.51119913$ over eight accepted physical steps. It provides a trial shape. Neither it nor a finite family of feasible focal pencils implies the continuum criteria below.

## Exact static realization

Use $B_{ij}=N\cdot F_{;ij}$, $H=\operatorname{tr}_g B/2$ and $T=B-Hg$. Let $D$ be divergence on trace-free symmetric covariant two-tensors. On the sphere the two Codazzi equations are equivalent to $DT=dH$. Its symbol at a unit covector $(1,0)$ reads off the two independent entries of the trace-free matrix. The formal adjoint has kernel the conformal Killing fields. The kernel of $D$ consists of the real parts of holomorphic quadratic differentials. On the sphere a holomorphic coefficient in a stereographic coordinate is entire and decays at infinity as $O(|z|^{-4})$, so this kernel is zero. By elliptic Fredholm theory, for regular data there is exactly one $T_H=D^{-1}dH$ if
$$
\int_{S^2}dH(Y)\,dA_g=0
$$
for every conformal Killing field $Y$. There are six real tests before any dependencies on scalar inputs. In particular every genuine Killing field has zero divergence and gives an automatic test.

The remaining equation is a single real identity on the whole sphere:
$$
H^2-\tfrac12|T_H|_g^2=K_g .
$$
It is the Gauss determinant equation. A regular solution gives a global immersion with these two forms, unique up to its registered rigid frame. Indeed the Gauss–Weingarten connection on $TS^2\oplus\mathbb R$ is flat. In a parallel trivialization the tangent inclusion is a closed $\mathbb R^3$-valued one-form, which is globally exact on $S^2$. Matching $B$ on a connected hard seat and registering one frame fixes that seat in space. A specified pose on another, disconnected hard piece is an extra condition on this *same* reconstruction. Verify the diameter, support and focal constraints on the actual immersion. The capsule criterion then gives embedding and the full normal tube. Lawson and Tribuzy explicitly note uniqueness on the sphere for a prescribed metric and mean curvature, using the trace convention for mean curvature. [H. B. Lawson Jr. and R. de A. Tribuzy, *On the mean curvature function for compact surfaces* (1981), Remark 4 and equations (1)–(3)](https://doi.org/10.4310/jdg/1214436095)

The scalar equation is equivariant under intrinsic rotations. Angularly constant $H$ would also give invariant $T_H$ and $B$, which would realize the material rotation by spatial rigid motions. The prescribed varying curvature of the flat waist precludes such a solution. Conversely angular phase is a symmetry of the equation before seat registration.

For a compatible variation $u$ the Gauss derivative is $2Hu-\langle T_H,D^{-1}du\rangle$. At a unit covector $\xi$ the symbol of $D^{-1}d$ equals $2\xi\otimes\xi-g$, giving the principal symbol $2B(\xi^\perp,\xi^\perp)$ of the scalar linearization. On the negative-curvature shoulders it vanishes in asymptotic directions. An ordinary globally elliptic correction estimate cannot be inferred from this reduction.

## What fixed-target physical convergence would give

Suppose actual closed embeddings $F_j:S^2\to\mathbb R^3$ in the common material coordinates have continuum reach at least $r>0$, fixed registered seat and
$$
(1-\epsilon_j)g\preceq F_j^*e\preceq(1+\epsilon_j)g,\qquad \epsilon_j\to0 .
$$
Assume $g$ is $C^2$. The maps are uniformly Lipschitz, with a fixed world anchor. After extraction $F_j\to F$ uniformly and the intrinsic distances of their induced metrics converge uniformly to $d_g$. The chord characterization of reach gives
$$
2r\sin\!\left(\min\!\left\{\frac{d_g(p,q)}{2r},\frac{\pi}{2}\right\}\right)
\le |F(p)-F(q)|\le d_g(p,q).
$$
This implies injectivity. Along a short unit-speed minimizing geodesic centered at $p$, take $A=F(\gamma(h))-F(p)$ and $B=F(p)-F(\gamma(-h))$. Then
$$
|A-B|^2=2|A|^2+2|B|^2-|A+B|^2
\le 4h^2-4r^2\sin^2(h/r)\le4h^4/(3r^2).
$$
Symmetric coordinate line endpoints differ from the corresponding geodesic endpoints by $O(h^2)$. The Lipschitz limit therefore has $O(h^2)$ symmetric second differences along every direction. Mollification and polarization bound its coordinate Hessians. Thus $F\in C^{1,1}$, and the first-order chord squeeze gives $F^*e=g$. Its intrinsic distance is $d_g$, so the converse chord characterization gives reach at least $r$ for the limit. Diameter passes under uniform convergence. The same argument applies if the varying construction targets converge in a common atlas to one positive $C^2$ metric $g_*$. A reproducibly specified frozen target additionally requires identifying that limit. [J.-D. Boissonnat, A. Lieutier and M. Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019), Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

This result gives an exact $C^{1,1}$ embedded limit. Relative smoothing with strict geometric margins can give smooth approximate families converging to its fixed target metric. An exact $C^2$ isometric carrier and its family continuous in $C^2$ remain stronger requirements. The stated numerical steps establish neither a vanishing continuum error sequence nor a continuously differentiable normal derivative for its limit.

### An intrinsic curvature budget upgrades a physical sequence to an exact $C^2$ limit

For the preceding sequence of actual physical embeddings, add a uniform $C^{0,\alpha}$ bound on the oriented material mean curvatures $H_j$, with some $0<\alpha<1$. Then the limiting isometry really is $C^{2,\alpha}$, assuming a smooth fixed $g$. This criterion does not require derivatives of $g_j$ to be close to derivatives of $g$.

Indeed $dF_j$ converges weakly to $dF$ in $L^2(g)$ after extraction. Moreover
$$
\int |dF_j|_g^2\,dA_g=\int\operatorname{tr}_g(g_j)\,dA_g
\longrightarrow 2\operatorname{area}_g(S^2)
=\int |dF|_g^2\,dA_g .
$$
The last equality uses the established exact isometry of the limit. Equality of the limiting norms in this Hilbert space gives strong $L^2$ convergence. The derivatives are uniformly bounded, so oriented cross products in each chart converge strongly in $L^2$ as well. The area densities of $g_j$ converge uniformly to that of $g$. Hence $N_j\to N$ strongly in $L^2$; the common orientation is fixed on the seat. A subsequence of the $H_j$ converges uniformly to some $H\in C^{0,\alpha}$. For smooth material test functions with values in $\mathbb R^3$, pass to the limit in the invariant weak form of $\Delta_{g_j}F_j=2H_jN_j$. The resulting equation is $\Delta_gF=2HN$. The $C^{1,1}$ immersion $F$ has Lipschitz normal and the right side is $C^{0,\alpha}$. Interior Schauder regularity in a finite atlas gives $F\in C^{2,\alpha}$. The registered seat, initial diameter and reach pass as above. A fixed smooth intrinsic action and the original moving rigid panel now give an **exact** family continuous in $C^2$, subject to the strict geometric margins in the separate insertion result.

One completely geometric sufficient bound for this upgrade, independent of the chosen sphere charts, is
$$
\sup_j\int_{F_j(S^2)} (|H_j|^p+|\nabla_{\Sigma_j}H_j|^p)\,dA_{\Sigma_j}<\infty,\qquad p>2.
$$
The metrics and area elements are uniformly comparable to $g$ in material coordinates. The integrals therefore give a uniform $W^{1,p}(S^2,g)$ bound, and the two-dimensional Morrey inequality gives the required positive Hölder exponent $1-2/p$. In particular $p=4$ gives the concrete exponent $1/2$. Bounded total mean-curvature energy alone or a finite angular sample does not establish this estimate. A uniform estimate at every refinement, together with vanishing *continuum* Gram error and the stated tube bound, would separate a real $C^2$ limit from merely $C^{1,1}$ metric compactness.

## A second-form compactness test and its regularity upgrade

At one fixed $g$, suppose symmetric $B_j$ satisfy the uniform focal bounds
$$
-g/(r+\delta)\preceq B_j\preceq g/(r+\delta)
$$
for $\delta>0$, the Codazzi residuals tend to zero in $H^{-1}_{\rm loc}$, and $\det(g^{-1}B_j)-K_g$ tends to zero in distributions. For $B_j=H_jg+T_{H_j}$ the Codazzi residuals vanish. In every coordinate disk the curl of $(b_{11},b_{12})$ and the divergence of $(b_{22},-b_{12})$ equal the Codazzi residuals up to signs and $L^2$-bounded terms linear in $B_j$ with fixed Christoffel coefficients. They are therefore precompact in $H^{-1}_{\rm loc}$. The div–curl lemma gives convergence in distributions of their scalar product $\det B_j$ to the determinant of the weak limit. The weak-star limit $B\in L^\infty$ satisfies Gauss, Codazzi and the same focal bounds. The weak fundamental theorem gives a $W^{2,\infty}=C^{1,1}$ immersion, global by simple connectedness. Fixed open-seat data pass to this limit. The reconstructed world support and diameter must still be verified. [S. Mardare, *On the fundamental theorem of surface theory under weak regularity assumptions* (2004), Theorem 2.1](https://doi.org/10.1016/j.crma.2003.10.027) [G.-Q. Chen, M. Slemrod and D. Wang, *Weak continuity of the Gauss–Codazzi–Ricci system for isometric embedding* (2010), Theorems 3.1–3.3](https://arxiv.org/abs/0904.3583)

A concrete sufficient condition for an **exact $C^2$ carrier** is continuity of this limiting $B$. The distributional Gauss formula $\partial_{ij}F=\Gamma^k_{ij}\partial_kF+B_{ij}N$ then has a continuous right hand side, so $F$ actually is $C^2$. For example, with a fixed smooth metric a uniform $C^{0,\alpha}$ bound on the compatible $H_j$, for any $0<\alpha<1$, gives a uniform $C^{0,\alpha}$ bound on $T_{H_j}$. Indeed $D^{-1}d$ is of order zero. Locally the Hopf coefficient obeys $\partial_{\bar z}Q=\partial_z(aH)-a_zH$, with $a=e^{2\omega}/2$ when $g=e^{2\omega}|dz|^2$. The leading Cauchy inverse is a Beurling transform. Its kernel has zero circular mean, is $O(|z|^{-2})$, and has gradient $O(|z|^{-3})$. After subtraction of the local data value, the near and far difference estimates for points distance $d$ apart are $O(\int_0^{3d}t^{\alpha-1}dt)$ and $O(d\int_{3d}^R t^{\alpha-2}dt)$, both $O(d^\alpha)$. The lower-order term gains a derivative and the sphere kernel vanishes. Equicontinuity and compactness now give a continuous $B$ satisfying Gauss. A direct uniform modulus of continuity for $B_j$ would also suffice. The needed bounds must include unresolved material scales.

For a weak limit alone one can explain precisely what smoothing preserves. On slightly enlarged material charts mollify the $C^{1,1}$ immersion using positive kernels and a smooth partition of unity, retaining a smaller open seat by cutting off inside a larger smooth seat. The maps converge in $C^1$. Contracting their second derivatives with the normal gives positive averages of the original second forms up to uniformly $o(1)$ error: the normal and the metric vary continuously, the old second derivatives are bounded, Christoffel changes are tangent, and derivatives of the fixed partition multiply $C^1$ errors. Hence uniform strict focal inequalities pass with arbitrarily small loss. Strict capsule support and initial diameter bounds pass by $C^1$ convergence. The capsule criterion then gives smooth embedded spheres of the requested radius with metrics tending to the same $g$. The material circle action and the genuinely rigid open panel preserve this tolerance at every phase. This is a family of approximate solutions. The regularity upgrade or a different exact existence proof is required to establish the exact $C^2$ statement.