# Whole time links preserving every label from just the positions on a physical target

**Proved.** Let $Z,X_0,X_1$ be $C^2$ embeddings of one connected closed smooth surface in three-space. All three have reach at least $R$. Use the fixed metric $g=Z^*e$. Suppose
$$
 (1-E)g\le X_i^*e\le(1+E)g,\qquad
 E\le10^{-3},\qquad u=\|X_1-X_0\|_\infty/R\le10^{-6}.
$$
One can join the two **given material maps**, continuously in spatial $C^2$, through embeddings with
$$
 \operatorname{reach}\ge R(1-u/2),\qquad
 \|X_t^*e-g\|_{g,\mathrm{op}}\ \le\ E+20u+152(E+7u)^2.        \tag{1}
$$
No difference of derivatives is in the hypotheses. There are no implicit constants depending on any of the shapes, their topology, the choice of labels or the modulus of continuity of the curvature. The image path consists of the [signed-distance zero sets](./R940-interpolating-the-real-images-by-signed-distance-costs-at-most-half-the-position-gap-in-reach.md) and stationary ends. This uses the physical reference, as for [the 17 controls](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md). In exchange it makes the [image and finite mark recovery](./R940-real-time-linking-with-the-original-knot-images-and-only-quadratic-loss-in-both-reach-and-strain.md) effective and keeps **all** original labels at the controls. It complements the [larger steps allowed with a differential check](./R940-an-entire-thick-time-link-with-quadratic-losses-using-only-jumps-of-positions-and-differentials.md).

At $R=.298732$ this gives the following sufficient budgets.

|Control error in ppm|Allowed position gap in world units|Whole error in ppm|Whole tube at least|
|---:|---:|---:|---:|
|72|$2.98\cdot10^{-7}$|$<93$|$.29873185$|
|.99|$1.19\cdot10^{-10}$|$<.999$|$.2987319999$|

These are existence tests for full intervals. The extremely fine position sampling in the second line is expensive if implemented as uniform stepping. A use that requires no parameter modulus is given below.

## The plane estimate

On the closed unit disk let $G$ be a $C^1$ plane-valued map with
$$
 \left||G(x)-G(y)|^2-|x-y|^2\right|\le\delta |x-y|^2,\qquad
 0<\delta\le .0011 .
$$
Average with the probability density $\phi=3(1-|x|^2)^2/\pi$. There is an orthogonal matrix $Q$ with
$$
                  \int \phi |DG-Q|_F^2\le152\delta^2 .        \tag{2}
$$
To see this put $a_i=(G(e_i)-G(-e_i))/2$, $m_i=(G(e_i)+G(-e_i))/2$, with $e_i$ the two coordinate vectors. The matrix $A$ with columns $a_i$ has Gram entries within $\delta$ of the identity, by the two diameters and the alternating sum of the four squared cross distances. Choose $c$ by $a_i\cdot c=a_i\cdot m_i$. Subtracting the two squared distances from $G(x)$ gives
$$
 |a_i\cdot(G(x)-c)-x_i|\le\tfrac12\delta(1+|x|^2).
$$
Thus $Q$ the polar factor of $A$ satisfies
$$
 \|G-c-Qx\|_\infty
 \le\frac{\sqrt2\delta}{\sqrt{1-2\delta}}+
            \frac1{\sqrt{1-2\delta}}-1 < 2.44\delta .
$$
Here we used the norm of $A^{-T}-Q$ bounded by the largest deviation of its singular factors from one. On the boundary this estimate gives a homotopy relative to omission of $c$ from the image of the boundary to the rigid circle. Interior injectivity and local invertibility then imply that $DG$ and $Q$ have the same orientation.

Put $W=Q^T(G-c)-x$, $B^2=\int\phi|DW|_F^2$. For a plane matrix subtracting the identity leaves its anticonformal part unchanged. Thus
$$
 |DW|_F^2-2\det DW=(\sigma_1(DG)-\sigma_2(DG))^2\le1.01\delta^2
$$
by the singular value bounds. Since twice the Jacobian is the divergence obtained by applying the transpose of the cofactor matrix to $W$, integration by parts gives
$$
 B^2\le 1.01\delta^2+
             2.44\delta\,B \left(\int |\nabla\phi|^2/\phi\right)^{1/2}
       =1.01\delta^2+2.44\sqrt{24}\,\delta B.
$$
The boundary term vanishes. The identity for $C^1$ maps follows by smooth approximation. The positive root gives (2). In particular the variance of the derivative applied to any fixed unit vector has the same upper bound. The estimate is invariant under rescaling the disk and image together.

## Averaging on the physical reference

Scale to $R=1$ and identify the material surface with $Z(M)$. Assume $u>0$, else use the constant path. Write $h=\sqrt u$. At $p$ on the reference let $q(p,v)$ be the local lift of $v\in T_p$, $|v|\le s\le h$, with
$$
 q=p+v+b N(p),\qquad |b|\le .501s^2,\qquad \|D_v q\|\le 1+ .51s^2.
$$
These estimates follow by lifting a radial line from zero. Unit normals of a surface of unit reach are 1-Lipschitz for chord distance, by squaring the two opposite-ball inequalities. Also $|b|\le(|v|^2+b^2)/2$ by tangent balls, hence on the branch from zero $|b|\le1-\sqrt{1-|v|^2}$. Consequently the cosine between the two normals is at least $1-(s^2+.501^2s^4)/2$. This gives the inverse projection bound and continuation to the full disk by compactness. The branch is $C^1$ jointly in the base and tangent data.

Let $f_i(v)=X_i(q(p,v))$, $x_i=X_i(p)$, and project $f_i$ orthogonally to the tangent plane of its image at $x_i$, obtaining $G_i$. We check (2) on this disk with $\delta=E+7s^2$. Indeed $\|Df_i\|\le\sqrt{1+E}(1+.51s^2)<1.001$. For the lower bound two values of $f_i$ have chord length $L\le 2.002s$. Their intrinsic distance on the image is at most
$$
                       L/\sqrt{1-L^2/4}.
$$
For this estimate project the segment to the image. At fraction $\lambda$ let its distance to the image be $d<1$. The unit tangent ball at its nearest point on that side gives $(1-d)^2+\lambda(1-\lambda)L^2\ge1$ by averaging the squared center distances of the endpoints. Hence the differential of projection on that segment has norm at most $(1-L^2/4)^{-1/2}$. In the other direction the image distance is at least $\sqrt{1-E}$ times the reference chord length, in turn at least $\sqrt{1-E}|v-v'|$ after including the factor. The component of the image chord along the normal at $x_i$ is at most
$$
                     L^2/2+1.001sL\le2.002s L
$$
by the tangent balls at its first endpoint and the change in normal. The squared lower factor after plane projection is therefore at least $(1-E)(1-1.003s^2)(1-4.009s^2)\ge1-\delta$. The upper bound follows from the bound on $Df_i$. This proves the requisite plane estimates.

For $\langle\cdot\rangle_s$ denoting the probability average with the scaled density, use the raw ambient maps
$$
                  A_{i,s}(p)=\langle f_i(v)\rangle_s .
$$
They start at $X_i$ when $s=0$. To differentiate in a material unit direction $w$ at $p$, move the tangent frame with zero covariant derivative at $p$. The derivative of $q$ has projection onto $T_p$ equal to $w+b\,dN_p(w)$, by differentiating the lift expression. It is tangent at $q$, so
$$
 D A_{i,s}(w)=\langle D f_i(v) (w+b\,dN_p(w))\rangle_s,
 \qquad |D A_{i,s}(w)-\langle D f_i(v)w\rangle_s|\le .502s^2.       \tag{3}
$$
This comparison uses no derivative of curvature. The squared length of $D G_i(v)w$ is at least $1-E-1.01s^2$, since $D f_i(v)w$ has length at least $\sqrt{1-E}$ and its tangent plane changes normal by at most $1.001s$. Applying (2) to its projected variance, using (3) and the raw upper bound on $Df_i$ gives
$$
 1-E-152\delta^2-2.1s^2
       \le |D A_{i,s}(w)|^2\le1+E+2.1s^2.                      \tag{4}
$$
At full scale $h$, subtract (3) for the two maps. Integration by parts against $\phi$ in the $w$ direction costs at most $\sqrt{12}u/h$, by the same integral as in (2) in just one direction. Thus
$$
 \|D A_{1,h}-D A_{0,h}\|\le\sqrt{12}u/h+1.004h^2<3.47h.
$$
The straight combination $Y=(1-t)A_{0,h}+t A_{1,h}$ therefore loses at most $3.02h^2$ more in the squared lower bound by the variance identity. Use this combination between two end stages consisting of $A_{0,s}$ for $s$ from zero to $h$, and $A_{1,s}$ for $s$ from $h$ to zero, with the interpolation parameter $t$ held at zero and one respectively.

## Returning to the actual closed images

Let $a_i$ be the outward signed distance of $X_i$, $a=(1-t)a_0+t a_1$ and $\Sigma_t=\{a=0\}$. The signed-distance result gives connected surfaces of reach at least $1-u/2$. On $\Sigma_t$ one has $|a_i|\le u$, $|\nabla a_0-\nabla a_1|\le2\sqrt u$ and $|\nabla a|\ge\sqrt{1-u}$ by the two opposite-center tests in the [projection link](./R940-an-entire-thick-time-link-with-quadratic-losses-using-only-jumps-of-positions-and-differentials.md).

For all three stages write $y=Y(p)$ using the appropriate averages. We have $|y-x_i|\le1.001h+u\le1.002h$. In the Taylor expansion of $a_i(y)$ about $x_i$ the contributing average on its own surface has normal component at most $(1.001h)^2/2$ by the tangent balls. The other average differs from it by at most $u$, with weight $t$ for $i=0$ and $1-t$ for $i=1$. The Hessian norm in the expansion is at most $1/(1-1.002h)$. Thus
$$
 |a(y)|\le (1.001h)^2/2+2t(1-t)u+
                  \frac{(1.002h)^2}{2(1-1.002h)} <1.52h^2 .
$$
At $x_0$ the two gradients differ by at most $2\sqrt u$ by the same zero-set bound at $t=0$. They change by less than $.0011$ each by $y$, so $|\nabla a(y)|>.999$. On the segment of radius $1.54h^2$ in its unit gradient direction the derivative along this direction stays above $.99$ by the tube Hessian estimate. Hence the nearest point $P$ on $\Sigma_t$ is within $1.54h^2$, and is unique.

At $P$ the gradient of $a_i$ differs from the normal at each contributing $f_i(v)$ on its own surface by at most
$$
 \frac{1.54h^2+1.002h+1.001h}{1-u} <2.01h .
$$
Here the foot map is $1/(1-u)$-Lipschitz between any two points of that closed tube by taking the scalar product of their difference with the foot difference and using tangent balls. Formula (3) expresses each differentiated average as an average of tangents of length below $1.002$. Changing to the other normal at $P$ costs at most $2h$ with total cross weight $2t(1-t)$. Thus the component of $DY(w)$ in the unit normal to $\Sigma_t$ is bounded by
$$
          1.002(2.01h+4t(1-t)h)/\sqrt{1-u}<3.03h.
$$
Orthogonal projection onto the tangent plane loses less than $9.2h^2$ in squared length. Inverting the parallel differential at distance at most $1.54h^2$ multiplies squared lengths by factors between $(1+1.54h^2/(1-u/2))^{-2}$ and $(1-1.54h^2/(1-u/2))^{-2}$. This costs less than $3.11h^2$ additively on the preceding range. Combining the four allowances $2.1+3.02+9.2+3.11<20$ proves (1) with slack.

These nearest projections are continuous in spatial $C^1$ and have rank two. Each is onto by compactness and openness. They have degree of absolute value one by the homotopy from time zero after identifying the image surfaces by the signed-distance gradient flow. Thus all are one-sheeted. As in the final regularization of the projection link, approximate in continuous spatial $C^1$ by maps continuous in spatial $C^2$, enforcing the exact two ends by affine correction. Project back onto the very same zero sets on lines in a smoothly approximated transverse gradient field. This fixes both endpoints, preserves rank and degree for sufficiently close approximants and uses arbitrarily little of the strict slack. It gives continuity in spatial $C^2$ also across the two changes of stage. There is no smoothing of the physical images. This finishes the proof of (1).

## Connected sets instead of prescribing a time modulus

For fixed $Z,R,E$ consider the space of $C^2$ embeddings with the two stated inequalities for a single control, using the **uniform topology of positions**. Any two in the same connected subset can be connected by such a motion with error below any specified $E+152E^2+\epsilon$ and reach above $R-\epsilon$ for $\epsilon>0$. Indeed for any positive step the set reachable by a finite chain of smaller steps inside that subset is both open and closed relative to it. Take a sufficiently small common step in (1). Every control in the resulting chain is retained with all its labels. A prescribed finite list of controls in the subset can occur in any order and at any prescribed strictly increasing times. Neither path connectedness of the subset nor a time regularity assumption on its elements is required.

In particular the problem on a given physical middle can use the following input in place of a time continuation branch. For each $E$ tending to zero, find **one connected subset** as above containing a prescribed starting embedding and a posture giving both displacement witnesses with a fixed positive margin. A strict common tube margin suffices. Taking $u\le E^2$ produces actual motions on the same metric and the same time range with Gram error $E+O(E^2)$ and with both displacement witnesses intact. For a claim of convergence to a particular exact material motion, one still needs compatibility of these families across refinements, and a reproducible input construction. Nothing here asserts the existence of the needed connected sets for the present physical candidates.
