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
