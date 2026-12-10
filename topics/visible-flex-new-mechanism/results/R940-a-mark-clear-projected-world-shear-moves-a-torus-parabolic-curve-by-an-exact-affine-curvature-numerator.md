# A projected world shear moves the signed curvature at a material point by an affine numerator

Take two orthogonal unit world vectors $e,v$ and $u=v\cdot F$. The map $\Phi(x)=x+e h(v\cdot x)$ of $\mathbb R^3$ has a global inverse $x\mapsto x-e h(v\cdot x)$. It is applicable to any chosen regular torus. Here it supplies a physical change of the B11 world that can move a parabolic curve in its fixed material chart.

Write $p=du$, $n_e=n\cdot e$, $m=n-n_e h'(u)v$, $\eta=|m|$, $J=|F_1\times F_2|$ and $\mu=KJ$. Direct differentiation gives $n'=m/\eta$, $J'=\eta J$ and
$$
\eta\,II'=II+n_e h''(u)pp^T,\qquad
\eta^3\mu'=\mu+\frac{n_e}{J}h''(u)p^T\operatorname{adj}(II)p .
$$
The first-derivative terms cancel between the normal and second world derivatives. The determinant identity for a two-dimensional rank-one update gives the second formula, including at a parabolic point. For the chord $d=F(q)-F(p_0)$ the unnormalized normal numerator is
$$
m(p_0)\cdot d'=n(p_0)\cdot d+n_e(p_0)\big[h(u_q)-h(u_{p_0})-h'(u_{p_0})(u_q-u_{p_0})\big].
$$
For a quadratic profile the bracket is $h''(u_q-u_{p_0})^2/2$. These formulas refine the general height variation in [the finite focal calculation](R940-a-monotone-vertical-change-of-a-complete-cap-has-exact-affine-Gram-and-convex-finite-focal-constraints.md).

The source forms disjoint intervals missing outward enclosures of the projections of every true terminal witness. On an interval of width $w$ with affine coordinate $s\in[0,1]$ the profile is $w^2[4s(1-s)]^3[a+b(2s-1)]/24$. Extension by zero is $C^2$. Only the degree-seven Bernstein coefficients with indices 3 and 4 can be nonzero. They are $8w^2(a-b)/105$ and $8w^2(a+b)/105$. These bounds give the full terminal displacement and, by second differences, the complete slope Lipschitz constant $L$. The initial profile is zero. For true mark-free supports the previous two endpoint motion bounds hold at the identical spatial points. If a projected enclosure is unavailable the program deducts the certified terminal displacement from each signed bound. It always deducts this displacement from the image-motion witness. A new full normal-tube proof is still required for any selected world.

At a fixed site write the underlying six spatial jets as $Y(s)=sY_{\rm raw}+Y_{\rm add}$, with the actual area scale in an existing interval about the nominal value 1. The source independently reconstructs the additive position and jets. If the slope at the nominal position is used for an affine trial tangent, the omitted term in direction $\xi$ has norm bounded by $\kappa\,|d\Phi_{\rm trial}(\xi)|$, where $\kappa=L\sup|s-1||v\cdot F_{\rm raw}|$. Indeed its scalar factor is the slope difference times $v\cdot dF(\xi)$, and the shear preserves the $v$ component. Thus the squared form is bounded below and above by $\max(0,1-\kappa)^2$ and $(1+\kappa)^2$ times that trial form. This propagates the old area-scalar spectral intervals to the nonlinear physical change at the evaluated sites.

The implementation compares the signed curvature, recovered normals, ordinary chord and inverse against direct physical six-jet evaluations. A finite difference of a fixed true curvature ray checks the focal gradient. It computes the whole independent metric and four geometry costs for every gain satisfying the working metric, actual harmonic response and two endpoint bounds. This source defines a candidate family and a numerical solver. It does not assert the existence of a qualifying candidate without a returned physical archive.

## Two transverse controls and an exact lower bound for a prescribed projection

For a unit vector $v$, use the physical map $x\mapsto x+b(v\cdot x)$ with $b(z)\in v^\perp$. Its inverse subtracts $b$ at the unchanged projected coordinate. Fix a site, its current world differential $T$, and one positive comparison metric $g$. Set $p=v\cdot X$. If $dp\ne0$, choose $g$-orthonormal material vectors $u,w$ with $dp(u)=0$ and $dp(w)=|dp|_g$. In the new physical differential the first column is $Tu$, perpendicular to $v$. The second column has prescribed $v$-component $|dp|_g$ and arbitrary horizontal part at that one site. The relative spectral error there is at least
$$
\max\{\left|\,|Tu|^2-1\right|,\ |dp|_g^2-1,\ 0\}.
$$
Choose the horizontal part orthogonal to $Tu$, with length $\sqrt{(1-|dp|_g^2)_+}$. The new normalized Gram is diagonal with entries $|Tu|^2,\max(1,|dp|_g^2)$, so the bound is attained. If $dp=0$ the differential at that site stays unchanged.

For a candidate tolerance $e$, let $C$ be the matrix with rows $-X_2^T,X_1^T$, so $Cv=(-v\cdot X_2,v\cdot X_1)^T$. The complete test for this single-site lower bound to be at most $e$ when $Cv\ne0$ consists of
$$
 v^TC^T\big[(1-e)g-TT^T\big]Cv\le0,\qquad
 v^TC^T\big[TT^T-(1+e)g\big]Cv\le0,\qquad
 v^TT^Tg^{-1}Tv\le1+e .
$$
Here the two world tangents are rows of $T$. Each inequality is linear in $vv^T$. Replacing $vv^T$ by a positive semidefinite matrix of trace one gives necessary tests for a single projection to work simultaneously across multiple sites. Solving the three inequalities independently with a different axis at every site would drop this condition. Also, a single physical profile must use the same $b'(z)$ at every site with the same value $p=z$.

The physical implementation chooses a rational quaternion frame from actual material sites and times, checks the single-site attaining formula against both eigenvalues, and varies both transverse spline profiles. For $d=(\nabla^2X)\cdot n$, $J=|X_1\times X_2|$ and $m=n-(n\cdot b')v$, the new signed curvature satisfies
$$
 |m|^4K'=K+(n\cdot b'')\,dp^T\operatorname{adj}(d)\,dp/J^2 .
$$
The two signed ordinary-chord numerators at a foot $x$ use $n\cdot(y-x+b(v\cdot y)-b(v\cdot x)-b'(v\cdot x)\,v\cdot(y-x))$ divided by $|m|$. These formulas use world positions and two spatial derivatives. The chosen finite axis floor is a design diagnostic. Reach, marked periods, initial diameter and both signed motion bounds refer to the entire new physical movie when tested.
