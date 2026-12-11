# Two true hard collars and the complete Codazzi equations on one closed saddle metric

**Status.** Proved on a smooth refinement of the oblique shoulder metric in R1903. The fixed metric has total area below 361 and shoulder $|K|<.92$. Every time-dependent pair of its genuine hard second forms extends to a global smooth symmetric Codazzi tensor on the same material sphere, exactly on open hard collars. A local differential correction of order four gives this extension. The remaining Gauss equation is one scalar equation on actual free fields. Immersion, extrinsic curvature, embedding and reach require solving it and testing the resulting positions.

## The fixed geometry

Use the raised four-turn flat belt and the two radius-$6/5$ saddles of R1903. Keep the common angle change $\beta=-L'$, launch length $9.8\le L(q)\le10.2$, unwrapped arclength $\xi=s-L(q)$ and material rectangle $u=s/L(q)$. Use any one smooth choice of its actual width coefficients and the middle width $m=1.3$. The metric is
$$
 g=d\xi^2+r^2dq^2,\qquad K=-r_{uu}/(L^2r).
$$
Choose the upper shoulder to be invariant under the half-turn $q\mapsto q+\pi$ and use $J$ for the lower shoulder. On the hard belt and disk the metric is the original physical one. Use the relative smoothing of R1903 at each true port, so that an actual open continuation of the hard surface has this exact metric. A sufficiently short continuation of the belt stays within the original nonoverlap of all four physical turns at every phase. The smooth disk extension is explicit.

At $u=1/2$ both pieces have $r=m$, $r_u=r_{uu}=0$. Smooth to exactly $r=m$ for $|u-1/2|<\epsilon$ by cutting off the two residuals of order three. This is a $C^2$-small modification. Now prescribe along the middle circle $\Sigma$
$$
 K=0,\qquad J_1=|dK|_g^2=2+\cos(2q),\qquad J_2=\Delta_gK=\sin(2q).
$$
Here $\Delta_g=\operatorname{div}_g\nabla$ and $J_1,J_2$ are intrinsic scalar invariants, distinct from the lower-disk motion $J$. Set $K_u=\sqrt{(2+\cos2q)/g^{uu}}>0$. On $\Sigma$, $K_q=K_{qq}=0$ and $K_{uq}$ is already known. The coefficient of $K_{uu}$ in $\Delta_gK$ is $g^{uu}>0$. All the other coefficients depend only on the fixed first jet of the metric there. Thus $K_{uu}$ can be chosen smoothly and periodically to give the specified $J_2$. Set
$$
 r_{uuu}=-L^2mK_u,\qquad r_{uuuu}=-L^2mK_{uu}
 \quad\text{on }\Sigma.
$$
Insert the resulting cubic and quartic Taylor terms in $u-1/2$ using a smooth cutoff identically one near the circle and supported inside the constant-width strip. This changes the width by an arbitrarily small amount in $C^2$, since all coefficients are fixed smooth functions of $q$ and the terms begin at order three. Choose the support small enough to retain both strict intrinsic bounds from R1903. The hard geometry stays fixed during this interface modification. This construction defines a new mathematical metric; the numerical budget in R1903 concerns its recorded piecewise-polynomial predecessor.

The covectors $dK,dJ_1,dJ_2$ span the whole cotangent plane at every point of the middle circle. Indeed $dK$ is transverse and the tangential derivatives of the other two invariants are $-2\sin(2q),2\cos(2q)$. Compactness gives a positive-width annulus $U$ on which the span condition holds with a uniform lower singular-value bound.

## A support-preserving correction

Let $D X=\tfrac12\mathcal L_Xg$ and form the three-row linear map $C(X)=(dK(X),dJ_1(X),dJ_2(X))$. On $U$ put $C^\dagger=(C^*C)^{-1}C^*$ with the metric inner product. For any smooth symmetric perturbation $h$ of $g$, let
$$
 \mathcal V(h)=\big(D_gK[h],D_gJ_1[h],D_gJ_2[h]\big).
$$
These differential operators have orders at most two, three and four in $h$. For example $2D_gK[h]=\operatorname{div}\operatorname{div}h-\Delta\operatorname{tr}h-K\operatorname{tr}h$ in dimension two with the stated Laplacian. Metric naturality under the flow of $X$ gives the exact identity $\mathcal V(2D X)=C(X)$. Therefore $M(h)=C^\dagger\mathcal V(2h)$ satisfies $M D=I$ on $U$.

Take formal adjoints in the $g$ volume form. With positive tensor divergence $(\operatorname{div}T)_j=\nabla^iT_{ij}$ one has $D^*=-\operatorname{div}$ after identifying vector fields with one-forms. It follows that
$$
 \operatorname{div}(M^* f)=-f
$$
for every smooth one-form $f$ compactly supported inside $U$. This is an exact local formula. The support of $M^* f$ lies in the support of $f$. On a fixed compact subannulus, its $C^k$ norm is bounded by a constant times $\|f\|_{C^{k+4}}$. In particular it does not claim control from a small uniform residual alone. For comparison, E. Delay's general smooth localized theorem treats divergence of symmetric two-tensors using the Killing operator and a weighted Korn inequality. Here the three specified curvature jets give the finite differential inverse directly. See E. Delay, *Smooth compactly supported solutions of some underdetermined elliptic PDE, with gluing applications*, Comm. Partial Differential Equations 37 (2012), §5 and §9.3, [author manuscript](https://arxiv.org/abs/1003.0535).

## Exact global Codazzi extension at every phase

Use the frame $T=\partial_\xi$, $V=r^{-1}\partial_q|_\xi$. At each genuine port take its three true entries of $II$ in this frame and keep the full actual second form on a short open continuation. On the rest of each side choose any smooth longitudinal entry $a=B(T,T)$ that extends this collar data. Integrate
$$
 \partial_\xi(r^2b)=r\,\partial_q|_\xi a,\qquad
 \partial_\xi(rc)=\partial_q|_\xi b+r_\xi a
$$
from the outer collar and, independently, from the inner collar, both a little beyond the central region where the transition will be placed. At a longitudinal coordinate with a moving start, these equations are ordinary integrals with their actual starting value and $\partial_q|_\xi=\partial_q|_u-(u-1)L'\partial_u/L$. They define exact smooth Codazzi tensors $B^-,B^+$, respectively, and uniqueness of the integral equations keeps each equal to the entire genuine second form on its own prescribed collar.

In dimension two the linear involution $P(B)=(\operatorname{tr}_g B)g-B$ obeys $\operatorname{div}P(B)=0$ precisely when $B$ is Codazzi. This follows by writing the two Codazzi differences in a normal orthonormal frame. Take a smooth cutoff $\chi$ changing from one to zero inside a compact subannulus of $U$ and put $S=\chi P(B^-)+(1-\chi)P(B^+)$. On its overlap the only divergence is
$$
 f=(P(B^-)-P(B^+))(\nabla\chi,\cdot).
$$
Then $B=P(S+M^* f)$ is Codazzi on the whole shoulder, equals the full hard tensors on open collars, and is smooth. The construction is linear for fixed metric; all coefficients, integrals, adjoints and supports are time independent. Smooth or strongly continuous input families in the requisite spatial smoothness norms give the same time dependence of the output in each applicable lower norm. All fields can be chosen half-turn invariant. Joining the true belt, both extended shoulders and both true saddles gives one global Codazzi tensor on the same closed $S^2$ at every time.

Conversely, any smooth global Codazzi tensor with those hard collars is reproduced by taking its longitudinal entry on each side: the two integrated tensors then coincide and $f=0$. Thus for smooth realizations on this fixed metric, the pointwise quadratic scalar condition $\det_g B=K$ is a complete remaining Gauss--Codazzi condition in the two free functions. A $C^2$ isometric immersion need not have a smooth tensor, so this is a constructive smooth class. The correction may substantially change the determinant and the principal curvatures.

If this scalar equation holds at every point, the fundamental theorem of surfaces on the simply connected sphere gives the actual immersion after one rigid normalization. Each connected hard piece then has the prescribed first and second fundamental forms; its pose is determined relative to the others by development. One may leave the disk poses free for this purpose. If a particular height or yaw is required they must be tested on the developed points. The material lower bound from the full belt and the saddle-center argument for a noncongruent image still apply to their physical hard shapes; the initial diameter, the whole-sphere embedding and the quantitative normal tube must be certified for those same developed positions.
