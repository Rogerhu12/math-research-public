# One scalar height represents every complete sphere transverse to a fixed positive linear flow

Let $F_0:S^2\to\mathbb R^3$ be a $C^2$ immersion, $A$ a fixed symmetric positive definite matrix, $aI\le A\le bI$ with $a>0$, and $O$ a fixed point. Assume $N_0\cdot A(F_0-O)>0$ everywhere for a continuous choice of normal. Every other complete $C^2$ sphere transverse to this same flow has, after a unique registration to $F_0$ along the flow lines, the representation
$$
 F_u(p)=O+\exp(u(p)A)(F_0(p)-O),\qquad u\in C^2(S^2).
$$
There is no smallness restriction on $u$. Every such $u$ gives an embedded transverse sphere. A prescribed positive material metric in a **fixed** registration determines at most one physical height, including at repeated principal stretches.

## Whole-image registration and the protected open collar

Translate $O$ to zero. For any $x\ne0$, $|\exp(tA)x|$ is strictly increasing from zero to infinity. At the crossing of the unit sphere its squared norm has positive derivative $2\langle A\exp(tA)x,\exp(tA)x\rangle$. The implicit function theorem gives smooth functions $(\pi,\tau)$ with $x=\exp(\tau(x)A)\pi(x)$, $|\pi(x)|=1$. The kernel of $d\pi$ is the line through $Ax$. Consequently $\pi F$ is a local $C^2$ diffeomorphism on any transverse sphere. Its image is open and closed, and compactness makes it a covering. Since $S^2$ is simply connected and the domain is connected, the covering has one sheet. In particular $F$ embeds.

For a second sphere $F_1$, in the original coordinates the unique material correspondence along the flow is $\chi=(\pi F_1)^{-1}\pi F_0$. Then $u=\tau(F_1\chi)-\tau(F_0)$, and $F_u=F_1\chi$. Conversely $\pi F_u=\pi F_0$ proves the assertion for every $C^2$ height. For a continuous family in the $C^2$ topology that stays transverse to the fixed flow, $\chi$ and $u$ vary continuously in $C^2$ by continuity of composition and inversion of diffeomorphisms of a compact manifold. A common physical open patch has identical intersection points on its flow lines, hence $u=0$ on its material preimage. If both original registrations agree there, $\chi$ is the identity there as well. Three commuting coordinate reflections preserve the construction when $A$ is diagonal, $O$ is fixed by them, and the reference is equivariant.

## The unique height at each material point

Write $R=F_0-O$, $\nu=AR$, $E_s=\exp(sA)$, and $V_s=E_s\nu$. For $\xi\in T_pS^2$ set
$$
 c_s=|V_s|^2,\qquad
 \beta_s(\xi)=\frac{\langle E_s dF_0(\xi),V_s\rangle}{c_s},\qquad
 B_s(\xi,\xi)=\min_{h\in\mathbb R}|E_s(dF_0(\xi)+h\nu)|^2.
$$
The minimum is attained at $h=-\beta_s(\xi)$. Transversality makes $B_s$ positive definite. Differentiating the physical graph gives
$$
 G_u=B_{u}+c_{u}(du+\beta_{u})\otimes(du+\beta_{u}).
$$
Fix a target $\lambda m$, with $m$ a positive metric in these coordinates. Put $l_p(s)=\lambda_{\max}(B_s,m)$. For every $h>0$ the minimization formula gives
$$
 e^{2ah} B_s\preceq B_{s+h}\preceq e^{2bh} B_s .
$$
It follows that $l_p$ increases continuously and strictly from zero to infinity. For a prescribed $\lambda(p)>0$ there is exactly one real candidate $s_*(p)$ solving $l_p(s_*)=\lambda(p)$. This candidate is continuous for continuous positive target data, by the displayed exponential bounds and continuity of $l$. It exists even when the two eigenvalues coincide. The bounds give a numerical bracket from $l_p(0),a,b$ before any derivative of a principal frame is taken.

Necessity follows because $\lambda m-B_u$ must be positive semidefinite of rank at most one. In dimension two this forces its larger generalized eigenvalue for $B_u$ to equal $\lambda$. For sufficiency, test that the unique candidate is $C^2$, has the prescribed hard heights, and satisfies throughout the material sphere
$$
 c_{s_*}(ds_*+\beta_{s_*})^{\otimes2}=\lambda m-B_{s_*}.
$$
At a double eigenvalue this requires $ds_*=-\beta_{s_*}$. The globally defined graph then has precisely the prescribed metric and embeds by the covering argument. The scalar metric equation alone does not guarantee $C^2$ regularity at a crossing or the first-derivative identity even on a simple branch. On a simple eigenvalue, for an $m$-unit maximizing tangent $\xi$, the $s$ derivative of $l_p(s)$ equals $2\langle A w,w\rangle$ with $w=E_s(dF_0(\xi)-\beta_s(\xi)\nu)$. It lies in $[2a l_p,2b l_p]$. Thus an implicit derivative there requires no division by a vanishing scalar slope.

If $(1-\epsilon)\lambda m\preceq G_u\preceq(1+\epsilon)\lambda m$ with $0\le\epsilon<1$, positivity of the rank-one correction gives $l_p(u)\le(1+\epsilon)\lambda$. Along any nonzero tangent annihilating $du+\beta_u$ the correction vanishes, so $l_p(u)\ge(1-\epsilon)\lambda$. The same exponential comparison gives the entire pointwise interval
$$
 \frac{\log(1-\epsilon)}{2a}\le u-s_*\le\frac{\log(1+\epsilon)}{2a}.
$$
This estimate requires neither a slope bound for the unknown $u$ nor simplicity of the maximal eigenvalue.

## A scalar energy coordinate and a finite material-pair test

Define $H(X)=\langle A(X-O),X-O\rangle/2$. Along each flow line its derivative is $c_s>0$. On the physical graph the identity $d(H\circ F_u)=c_u(du+\beta_u)$ follows from symmetry of $A$. Thus after computing the unique zero-order candidate the full differential test is
$
 d(H\circ F_{s_*})^{\otimes2}=c_{s_*}(\lambda m-B_{s_*}).
$
This version never picks a square-root sign. The entire rank-one field must agree, including its zero set.

For the approximate problem let $\delta=-\log(1-\epsilon)/(2a)$ and $X_*=F_{s_*}$. Integrating the ambient flow for $|u-s_*|\le\delta$ gives the pointwise spatial error
$
 |F_u(p)-X_*(p)|\le e_p,\qquad e_p=\delta e^{b\delta}|A(X_*(p)-O)|.
$
In particular any curve from $p$ to $q$ of target length $L$ gives $|X_*(p)-X_*(q)|\le\sqrt{1+\epsilon}\,L+e_p+e_q$. If a putative physical image also has reach at least $r$ and a certified target intrinsic distance lower bound $d_{\lambda m}(p,q)\ge l$, the complementary restriction is
$
 |X_*(p)-X_*(q)|\ \ge\ 2r\sin\left(\frac{\min(\sqrt{1-\epsilon}\,l,\pi r)}{2r}\right)-e_p-e_q .
$
This is the reach chord–intrinsic-distance estimate, followed by the triangle inequality at the two material endpoints. The upper restriction uses any explicit target path, whereas the lower one needs a true lower bound on the shortest distance. Both apply to one specified registration; moving $q$ changes the target and the candidate.

## Use for rotation-invariant material metrics

In the chamber of a fixed transverse reference, let $q:S^2\to S^2$ be a material diffeomorphism onto standard spherical coordinates, $m=q^*g_{\rm round}$ and $\lambda(p)=\lambda_0(z(q(p)))$. The route to an exact member is to choose $q$ and the one-variable positive $\lambda_0$, compute $s_*$, and enforce the global derivative identity, regularity and hard registration above. On the standard material sphere the physical embedding is $F_{s_*}\circ q^{-1}$. A whole movie generally needs changing registrations. If the registered metric is held fixed on the reference sphere itself, the unique height is fixed as well. A new bare sphere satisfying the metric still needs an actual continuous tube and the panel hypotheses for the two motion witnesses.

The [positive linear flow tube theorem](R940-one-positive-linear-ray-field-and-the-focal-bound-can-certify-all-nonlocal-offsets-of-a-closed-sphere.md) already proves the one-sheeted statement for individual offsets, and supplies reach when both focal inequalities and the inward-offset support hold. The [affine line-field theorem](R939-an-anisotropic-spatial-line-field-forces-the-scalar-position-and-its-entire-first-derivative-on-each-regular-metric-branch.md) already gives a largest-singular-value test with possibly multiple affine branches. For comparison the literal affine family $F_0+v A(F_0-O)$ parametrizes a neighbourhood of the reference image: $(p,v)\mapsto F_0(p)+v A(F_0(p)-O)$ is a local diffeomorphism at every $(p,0)$ and is injective in a uniform small collar by compactness and injectivity of $F_0$. Distinct small transverse lines cannot meet by a convergent-pair argument at $v=0$ followed by local injectivity. The global exponential coordinates above supply the single monotone metric root even far outside that collar.
