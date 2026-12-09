# An actual parabolic exit and the remaining scalar boundary condition

Continue the [open class of chiral waists and negative intrinsic shoulders](R940-a-new-entire-negative-shoulder-exhausts-the-protected-circular-characteristic-interval-and-retains-strict-normal-geometry.md) from $L=.282$. Impose the additional incoming angle bound $\|v''\|_\infty\le20$. Take the terminal ratio $d/[.7(1-e^{-125\ell})]$ constant in some neighborhood of $L$ and continue that same constant into the new band. This leaves all earlier free waist functions within these bounds, and leaves infinitely many radial choices supported before the terminal neighborhood. Write $d_b$ for this terminal background. Put $w=1/625000$ and $s=(\ell-L)/w$. Let $\chi$ be any smooth nondecreasing step equal to zero for $s\le1/4$ and one for $s\ge3/4$. Prescribe
$$
 K(\ell)=-d_b(\ell)^2[1-\chi(s)+w\chi(s)(1-s)] .
$$
At $\ell_*=L+w$ the curvature is zero, and $K'(\ell_*)=d_b(\ell_*)^2>0$. The terminal expression extends smoothly with positive curvature on the other side. Its derivative is on the scale of the original curvature, despite the small transition width. This specifies a radial metric through the new boundary. The physical continuation proved below ends at that boundary.

## Uniform construction to the parabolic circle

Use the [mass-coordinate exit equations](R940-regularity-of-an-exact-weak-limit-on-positive-disks-noncharacteristic-negative-annuli-and-their-parabolic-seams.md) in their original physical mass coordinate $y$. This frequent change of variables has already been derived there. The new task is to construct the outgoing solution of this *particular whole circle*, and to prove its curvature and position bounds without assuming a pre-existing weak cap on the whole strip.

Let $p=1/k$, $q=m/k$, $R=q+dp$, $S=q-dp$, $h=J'/J$, $d=\sqrt{-K}$ on the negative side. The physical parameter $s$ above is unrelated to the second incoming characteristic variable. In the variable $y$ the common drift satisfies $E_y=hRS$. The two diagonal equations are
$$
 (\partial_\ell+(E+d)\partial_y)R
  ={d'\over2d}(R-S)-hS(1+R^2),\qquad
 (\partial_\ell+(E-d)\partial_y)S
  ={d'\over2d}(S-R)-hR(1+S^2).
$$
The positive part of $d'/d$ is below $10^{-10}$ throughout the taper: the bracket defining $d^2/d_b^2$ is nonincreasing and $d_b'/d_b=125/(e^{125\ell}-1)$. The other sign of this exchange is nonexpansive, even after angular differentiation since $d$ is a function of depth alone.

At the original cylinder $|(1/\kappa)_y|=|\kappa'|/\kappa^3$. The old strong transition contributes at most $2.55(30/16)/.04<120$. It is disjoint from the chiral angular correction on $[.05,.35]$, whose second derivative in angle has magnitude below 63. The new fixed complementary bump adds less than $.02$ by twice differentiating its degree-ten polynomial. With the independent perturbation this gives $|\kappa'|<141$. Set
$$
 a=1/3.143,\quad b=1.01810/\sqrt{.241^2-.13424^2},\quad D=.70281 .
$$
The earlier scalar comparison gives $a\le r_0,s_0\le b$ for both incoming characteristic variables, and $p_0=(r_0+s_0)/2$, $q_0=d(L)(r_0-s_0)/2$. Its angular derivative estimate gives an upper bound $G_0$ for both $|(r_0)_y|$ and $|(s_0)_y|$:
$$
 G_0={141\over .241^3}\,
  \exp\{\log(1.01810)(1+4D^2b^2)\}<25658 .
$$
Here differentiation is in physical mass arclength. Equivalently one can normalize the mass period and retain its derivative when transforming back.

Set $Z=Db+.001$. In the exit strip $h<.14$, as follows by comparison for $J''=d^2J$ and the known initial bounds. On the bootstrap $|R|,|S|\le Z$, their maximum increases by at most $w[.14Z(1+Z^2)+10^{-10}Z]<.001$, closing the bound. The differentiated equations and $|E_y|\le hZ^2$ give
$$
 \max(|R_y|,|S_y|)\le DG_0\exp\{w[.14(1+4Z^2)+10^{-10}]\}<18033 .
$$
The same differentiated equations at the next order give a finite second angular derivative on this finite segment: the coefficients of the unknown second derivatives are bounded apart from the same nonexpansive singular exchange; the lower-order sources involve bounded first derivatives and $E_{yy}=h(RS)_y$. This estimate need only be finite for each actual $C^2$ curvature input, and is uniform on subsets with bounded initial second derivatives.

Transport along the common drift $E$ and put $W=dp$. The two regular equations used to recover the unscaled fields are
$$
 (\partial_\ell+E\partial_y)p=-q_y+hp(1+W^2-q^2),\qquad
 (\partial_\ell+E\partial_y)q=-d W_y+hq(W^2-q^2-1).
$$
Comparison with the incoming values at the foot of this drift gives $|p-p_0|<.028883$ and $|q-q_0|<.020299$; the bootstrap $p<b+.05$ and $p>0$ closes strictly. These bounds ensure classical continuation on every interior interval. Applying the regular $p$ equation to one angular derivative, using the second-derivative bound above, bounds $p_y$ up to the endpoint without dividing by $d$. The equations then bound $\ell$ derivatives in a normalized mass angle. The fields have continuous endpoint traces and the mass/material coordinate changes remain regular. The periodic angular frame equations follow as in the original Cauchy construction. They give the endpoint traces of $X_{uu},X_{\ell u},X_{\ell\ell}$ in the original chart. The position therefore attains a genuine $C^2$ terminal curve with its full position two-jet. At this circle $n=q^2/p$ and $k=1/p>0$.

For the focal price the exact shape matrix in the chosen frame is
$$
 S_X={1\over p}(1,q)^T(1,q)-d^2p\,e_2 e_2^T .
$$
Thus its negative eigenvalue magnitude is at most $D^2(b+\Delta p)$ and the positive eigenvalue is at most $(1+q^2)/p$. In the incoming rectangle $|q_0|\le D\min(p_0-a,b-p_0)$. On either side of $(a+b)/2$ the resulting upper quotient
$$
 {1+[D\min(p_0-a,b-p_0)+\Delta q]^2\over p_0-\Delta p}
$$
is convex because the numerator is one plus the square of an affine function and the denominator is positive affine. Its maximum occurs at $a,(a+b)/2$ or $b$. The [directed scalar check and actual terminal reconstruction](../scripts/r940_continue_the_complete_chiral_shoulder_to_a_transverse_parabolic_exit_with_a_certified_two_sided_curvature_reserve.py) gives $\kappa_+<3.458226$, $|\kappa_-|<2.526775$ and $\rho\|S_X\|<.982137$ for $\rho=.284$. The meridian speed is one and the normal speed is at most $\|S_X\|$. Hence throughout the new strip $2|X|<2.827004$, $N\cdot P(X-\rho N)>.0367874$ for $P=\operatorname{diag}(1,1,.01)$, and ordinary Euclidean support $X\cdot N>.0168605$ for the outward normal. The last bound uses the incoming horizontal support $>.32387$ and incoming height at most $.307$. These inequalities apply across the entire family, including the physical cylinder and first negative band with their previously certified bounds. The quarter-phase marked half-chord lower bound $>.85597308$ still belongs to its original waist.

## One whole boundary function for a positive disk

Take a smooth candidate radial metric on the entire complementary disk with the above boundary metric data, a regular pole and the prescribed curvature transition. Use $O=0$ or any fixed origin of positive support. Seek a $C^2$ scalar field $f$ with $H^2=2f-|df|_g^2>0$ on the closed disk. In any coordinates put $A=g-\nabla^2_g f$ and solve
$$
 \det A=K_g\det(g) H^2,\qquad
 f|_{\partial D}=|X_*-O|^2/2 .
$$
Use the actual inward unit meridian $V_*$ and the known correspondence around the complete terminal boundary. There is one additional **function**, 
$$
 f_\ell|_{\partial D}-(X_*-O)\cdot V_*=0 .
$$
For a solution on the full disk these are sufficient for the spatial two-jet match. Both angular and mixed Hessian entries agree by tangential differentiation of the scalar Dirichlet and meridian traces, using the common Christoffel symbols. The coefficient $A_{uu}$ is nonzero, since it is the positive support times the signed nonzero angular second form, up to the normal convention. The determinant equation gives the same $A_{\ell\ell}$ as the hard position. Now apply the [registered squared-distance development](R938-one-registered-squared-distance-and-its-scalar-curvature-defect-develop-a-whole-polar-surface.md) with the true frame at one boundary point. Its angular transport agrees around the entire rim and the pole is regular by hypothesis. All six physical traces agree, yielding the literal $C^2$ join. Conversely a matching physical isometric disk of positive Euclidean support supplies this $f$. This reduction leaves the elliptic interior and its whole Neumann function unsolved. The unprotected waist angle may change together with the radial metric, so neither the realized outgoing position nor its Neumann data need be fixed during construction.

For the nominal numerical terminal, run `48432933528`, job `148764085206`, artifact `16347751414`, SHA-256 `7f964462bfa5420b3fdbb92675ca3021f7470769afb99963a623a4d8fe3b0dc3` also propagated the saved 3,072-angle field through this actual taper. The approximate endpoint has $(J,J')=(1.01793386156245,.133091936108103)$, sampled rank-one eigenvalue at most $2.895521$, and two timestep grids differ by less than $1.34\,10^{-14}$. Its inherited second-angular frame discrepancy is $.12646$. The stored numerical squared-distance Dirichlet and Neumann curves are approximations to the true curves; the independent analytic bounds above do not certify this finite set of angular samples as an exact Cauchy datum.
