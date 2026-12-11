# An oblique reflection half path can exchange extreme waist radii while retaining central anisotropy

**Proved.** The quarter-turn half path can be replaced by a different involution. In this version a noncircular central waist may have a nonzero first arclength harmonic and the pole can have unequal principal curvatures. One scalar choice of the reflecting direction exchanges the longest and shortest marked radii, even for a waist having no vertical mirror. This statement gives a sufficient construction and an explicit single interior witness conditional on the half family.

## Choice of symmetry

On the double disk let $S_\tau(v,\phi)=(v,2\tau-\phi)$, and let $R_\tau$ reflect space through the vertical plane containing the direction $\tau$. Set $JY=R_\tau YS_\tau$. Then $J^2=I$ without any rotational hypothesis. If $Y_r$, $0\le r\le1$, is continuous in $C^2$ and $JY_0=Y_0$, put $Y_{-r}=JY_r$ and $F_t=Y_{1-2t}$. The map is continuous in $C^2$, every embedding and reach estimate on the positive half holds also on the other half, and every comparison with an $S_\tau$-invariant tensor $g$ extends with the same error by pullback. In particular $Y_0^*e$ is such a tensor. For an already extended family and arbitrary admissible comparison one may average that comparison with its reflected tensor, since both Loewner inequalities are affine in $g$ at fixed error.

Assume central inversion and horizontal reflection, and let $X_r(\phi)$ denote the waist with $X_r(\phi+\pi)=-X_r(\phi)$ and constant speed $C$. For any angles $a,b$ varying the mirror parameter to $\tau=(a+b)/2$ exchanges them. Thus the largest possible signed radius witness from this construction at the two ends, over choices of mirror parameter for a given initial waist, is
$$
 \max_\phi |X_1(\phi)|-\min_\phi |X_1(\phi)|.
$$
Indeed a difference of two radii cannot exceed this range. At a maximizer and a minimizer the indicated reflection attains it. Both halves must still be constructed with the selected reflection as symmetry of the center. A common shift of coordinates puts $\tau$ at $\pi/4$ without changing the difference. The angles need not be principal directions or a quarter-turn apart.

## Angular and polar fields

Use coordinates with $\tau=\pi/4$. At the waist prescribe
$$
 \alpha_r(\phi)=\phi+\sum_{j=1}^n
 \frac{b_j(r)\sin(2j\phi)-d_j(r)\cos(2j\phi)}{2j},\qquad
 X'_r=C(-\sin\alpha_r,\cos\alpha_r),\qquad
 X_r(\phi)=-\tfrac12\int_\phi^{\phi+\pi}X'_r(u)\,du.
$$
Require positive turn. In particular the curve is closed, centered and strictly convex. Reflection acts by $b_j\mapsto(-1)^j b_j$, $d_j\mapsto(-1)^{j+1}d_j$. This follows by differentiating $R_{\pi/4}X_r(\pi/2-\phi)$, whose normal angle is $\pi/2-\alpha_r(\pi/2-\phi)$. Thus the center can have arbitrary odd-indexed sine terms in the turning rate and even-indexed cosine terms, subject to the sign of the turn.

At every radial control write the horizontal frequency $m=2j+1$ in the order
$$
 x=A_j\cos m\phi+B_j\sin m\phi,\qquad
 y=C_j\sin m\phi+D_j\cos m\phi .
$$
The reflection sends $(A_j,B_j,C_j,D_j)$ to $(-1)^j(C_j,D_j,A_j,B_j)$. At vertical frequency $2j$ the cosine and sine coefficients have signs $(-1)^j$ and $(-1)^{j+1}$ respectively. The pole Hessian transforms by orthogonal conjugation in the horizontal plane. In the representation by one eigenvalue, determinant and axis angle $\beta$, reflection sends $\beta$ to $\pi/2-\beta$ and retains the other two data. The center can take $\beta=\pi/4$ even for a nonzero eigenvalue gap. These identities apply to both the free fields and the prescribed waist and pole jets. They follow from the elementary addition formulas with $m$ odd and the reflection exchanging $x$ and $y$. This differs from the [fourfold central condition](./R940-an-involutive-half-path-with-one-center-metric-has-a-strict-interior-witness-for-both-required-motions.md).

## Both motions at one interior time

Suppose the waist is the complete horizontal section and has strictly negative Gaussian curvature throughout. Write $a$ for the chosen first mark and $b=\pi/2-a$. Let $D_+\ge D(F_0)$ and
$$
 G=|X_1(a)|-|X_1(b)|-.3D_+>0.
$$
Suppose on the last positive parameter segment $1-h\le r\le1$ each vector $q_j=(b_j,d_j)$ is affine with velocity $V_j$, with at least one $V_j\ne0$. Put $B=C\pi\sum_j |V_j|/(4j)$. The derivative of the normal angle is bounded in parameter by $\sum_j|V_j|/(2j)$, hence the integral above gives $|X_r(b)-X_1(b)|\le B|1-r|$.

Set $\eta=\min(h/2,G/(2B))$. For each $s=\eta,\eta/2$ take $t=1-s/2$. At either time the labeled antipodal pair at $a$ gives
$$
 \delta_{\rm mat}(t)\ \ge\ |X_1(a)|-|X_{1-s}(b)|
 \ \ge\ .3D_++G/2
$$
for both signs of rigid alignment. At least one of those two times also has $\delta_{\rm E}(t)>0$. For a nonzero $V_j$ the change of the squared harmonic magnitude is
$$
 |q_j(1-s)|^2-|q_j(1)|^2=-2s\,q_j(1)\cdot V_j+s^2|V_j|^2 .
$$
At most one of the two positive values of $s$ can be a zero. Harmonic magnitudes of planar curvature as a function of arclength are unchanged by changing the origin or orientation of arclength, and also by $J$. By [saddle recovery](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) the unmarked image determines this waist up to congruence. The distinct magnitudes exclude congruence of the compact images. Compactness of the orthogonal group and boundedness of translations along any minimizing sequence give strictly positive unmarked discrepancy. This proves the simultaneous interior assertion.

The [actual disk implementation](https://github.com/Rogerhu12/math-research-public/blob/a13f6086f77dbe62a015a52858d3beeeb2086b52/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a13f6086f77dbe62a015a52858d3beeeb2086b52/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48864946732 initializes the positive half from the measured 19-control field and activates the formerly excluded central sine term. Its numerical performance is a separate question.