# Whole-circle Codazzi obstruction for the helical pole and short ring

**Proved.** At the final time of the prescribed helical polar disk, neither the original short-wide metric nor any [four-parameter slow-onset metric](R938-a-four-parameter-closed-reference-with-slow-common-curvature-onset.md) admits a $C^2$ embedded completion having both the prescribed planar oval waist with its vertical straight collar and reach at least $.1D$. The obstruction uses the fixed full pole disk, including its marked geodesic family. It allows arbitrary spatial positioning of that disk and imposes no rotational or reflection symmetry on the completing embedding. It uses no numerical cone trace or continued positive-curvature Cauchy solution.

The short ring, inside sphere and short cone referred to here are those of [the proved short-wide reference](R938-a-short-anisotropic-ring-and-a-wide-turning-cap-with-global-initial-tube.md). Let $v$ be outward meridian arclength in its surface-of-revolution material metric $dv^2+p(v)^2d\theta^2$. The polar circle is $v=d=.55$. The start of the outer turning region is $v_0=d_*+S-\epsilon$ with $d_*=.551$, $S<.085033$ and $\epsilon=10^{-5}$. The equatorial seam is $v_1$. One has $p'(v_0)=a=\cos d_*>.852$, $p(v_1)=1$, $p'(v_1)=0$. All initial reference diameters are at least two. A candidate with reach at least $.1D$ has principal curvatures bounded by $B=5$, by the normal focal bound. We use only this common bound.

## A signed average for any embedding

Choose either continuous normal and a consistent sign convention for the second form. Write $l,m,n$ for its coefficients in the orthonormal material frame $(\partial_\theta/p,\partial_v)$ and $\langle\cdot\rangle$ for the uniform angular average. Set
$$
A=p\langle l\rangle,\qquad J=A^2+(p')^2.
$$
With $L=p^2l,\ M=pm,\ N=n$, Codazzi gives $L_v=M_\theta+(p'/p)L+pp'N$. Therefore $(L/p)_v=(M/p)_\theta+p'N$ and
$$
A'=p'\langle n\rangle,\qquad
J'=2p'\big(A\langle n\rangle-pK\big),\qquad K=-p''/p .
$$
When $K>0$, $l$ has one nonzero sign all around the circle. The Gauss equation gives $n=(K+m^2)/l$, so
$$
\langle l\rangle\langle n\rangle
=K\langle l\rangle\langle1/l\rangle+
  \langle l\rangle\langle m^2/l\rangle\ge K .
$$
Indeed the first product of averages is at least one by Cauchy--Schwarz for $|l|$, and the second term is nonnegative for either sign. Hence $J$ is nondecreasing on regions with $K>0$ and $p'\ge0$.

These identities apply to $C^2$ immersions. For a metric $dr^2+j(u,r)^2du^2$ set $E=\partial_u/j$, $V=\partial_r$ and choose the conventional form $\mathrm{II}(Z,W)=-d\mathbf n(Z)\cdot dF(W)$. The continuous one-form $\eta=\mathrm{II}(E,\cdot)$ has components $\eta_u=L/j,\eta_r=M/j$, where now $L,M,N$ are the coordinate second form. Commuting the distributional derivatives of the $C^1$ normal and differentiating the $C^1$ vector $dF(E)$ gives
$$
\partial_r\eta_u-\partial_u\eta_r
=(dF(E))_u\cdot\mathbf n_r-(dF(E))_r\cdot\mathbf n_u=j_r N .
$$
Here $\nabla_u E=-j_r V,\ \nabla_r E=0$. The product identity also follows by smoothing the $C^1$ fields locally before taking the limit. The right side is continuous, so Stokes on a smooth substrip follows by local mollification and the ordinary boundary integral. This proves the averaged formula in the rotational chart and handles the variable far boundary of the waist chart below. A common sign reversal changes $A$ and the second form together.

## The helical disk already carries excess signed normal curvature

At $s=1$ use [the explicit helical disk](R938-a-thick-screw-motion-polar-disk-with-adjustable-geodesic-torsion.md), with diameter curvature $\kappa=2.5$ and torsion magnitude $\tau=1.2$. Write $c_d=\cos d$, $p_d=\sin d$, $y=\arcsin(p_d\sin\theta)$ after centering the material azimuth on the selected diameter. Set $t=\sec^2y=1+b$, $0\le b<.38$. In the disk chart $(X_x/\cos y,X_y)$ the positive diagonal entries of the form are
$$
\ell^2=6.25+3.81b-1.44b^2,\qquad n_1=(1+1.44t^2)/\ell .
$$
It follows by squaring that $2.5+.60b\le\ell\le2.5+.762b$. Also $n_1\ge.976+.84b$, since $(.976+.84b)(2.5+.762b)\le 1+1.44(1+b)^2$.

The polar-circle unit tangent in this chart is $(-c_d\sin\theta,\cos\theta)/\cos y$. The mixed coefficient depends only on $\sin^2\theta$, so its contribution to the circle average is zero. The averages of the two squared tangent components are $c_d/(1+c_d)$ and $1/(1+c_d)$, and $\langle b\rangle=1/c_d-1$. These follow from $\langle(1-p_d^2\sin^2\theta)^{-1}\rangle=1/c_d$, evaluated by a tangent substitution in a quadrant. Since $.852<c_d<.853$,
$$
|\langle l(d)\rangle|\ge
\frac{2.5c_d+.976}{1+c_d}+.60(1/c_d-1)>1.780 .
$$
As $\sin(.55)>.5226$, this gives $|A(d)|>.930$.

The fixed inner material meridian from $d$ to $v_0$ is monotone in radius, with $0\le p'\le \cos d<.853$. Its length is less than $.086033$, so $p(v_0)-p(d)<.0734$. For any proposed thick extension, irrespective of any signs of its second form over the flat cone,
$$
|A(v_0)-A(d)|\le B[p(v_0)-p(d)]<.367 .
$$
Therefore
$$
|A(v_0)|>.563,\qquad J(v_0)>.563^2+.852^2>1.0428 .
$$

## What the true waist ring can absorb

Use the source waist Fermi coordinates $(u,r)$ of the entire short ring and its actual far curve $r_e(u)$. The source estimates give $r_e<.106$, $|j_r|<.029$ through the ring, and $|c_0|=|\sin\alpha_e|<.00019$. The $j_r$ bound at intermediate radii follows from the same positive/negative curvature integrals used at exit. Stokes for the above one-form gives exactly
$$
\int_{\rm far}\eta-\int_{\rm waist}\eta
=\int_0^{2\pi}\int_0^{r_e(u)} j_r N\,dr\,du .
$$
Here the boundary form includes the actual $M r'_e/j$ contribution. The unit tangent to the circle at the far seam differs from $E$ by less than $.000191$: its angle has sine of magnitude $|c_0|$, and the positive orientation is fixed by the source angular hit diffeomorphism. Thus replacing $\eta$ by the normal curvature along that seam changes the integral per unit length by at most $.000191B$. The seam length is $2\pi$. At the waist $E$ is the unit tangent and the total signed normal curvature of the convex planar oval with vertical collar is $\pm2\pi$. At the far circle $p=1$. Consequently
$$
|A(v_1)|\le1+B(.106\cdot.029+.000191)<1.0164,\qquad
J(v_1)<1.0164^2<1.0331.
$$

## The two excluded inputs and the signed-curvature requirement

The original short-wide turn has $K>0,\ p'>0$ on the open interval $(v_0,v_1)$: its nonnegative mollified angle slope is strictly positive there and the tangent is not vertical until the endpoint. Its $J$ cannot drop.

In the four-parameter family put $x=(v-v_0)/H$, $H\in(.866,.868)$, $b_2=5(1-p_c)/H-2a$. In addition to $b_2>.61$, one has $a-b_2=3a-5(1-p_c)/H>3(.852)-5(.407)/.866>.205$. Hence the Hermite radius obeys
$$
\lambda p_H''=-\lambda(12/H)x(1-x)[(a-b_2)(1-x)+b_2x]<-2.04x(1-x)
$$
for $0<x<1$ and $\lambda\ge.72$. The combined perturbation second derivative has magnitude at most
$$
.33[1-(1-x)^6-x^6]\le1.98x(1-x).
$$
Indeed each of the three constituent Bernstein polynomials has degree at most six, zero endpoint coefficients and remaining coefficients bounded by $.11$, including after degree elevation. The last inequality follows from $1-(1-x)^6-x^6=6q-9q^2+2q^3$, $q=x(1-x)$. Since the original radius has $p_0''\le0$, the entire proposed mixture has $p''<0$. Its endpoint slopes are $a,0$, so $p'>0$ inside. This whole family also forces $J(v_1)\ge J(v_0)$, contradicting the strict bounds above. The previously proved initial-tube, slow-onset and exact moment properties remain valid.

For any other rotational turning replacement with these same boundary radii and slopes, short ring and helical pole, a thick completion needs a reduction $J(v_0)-J(v_1)>.009$. On the subset where $p'\ge0,\ K>0$ no reduction is possible. On the remaining subset $\mathcal D=\{p'<0\}\cup\{K\le0\}$, the reach bound gives $|l|,|n|\le B,\ |K|\le B^2$ and $|J'|\le4 B^2p|p'|$. Thus a necessary quantitative budget is
$$
\int_{\mathcal D}p|p'|\,dv > .009/(4B^2)\ge .00009 .
$$
Equality $K=0$ alone is not claimed to produce the required loss. Where $l$ stays positive, the exact integrand is
$$
J'=2pp'\left[K\big(\langle l\rangle\langle1/l\rangle-1\big)
             +\langle l\rangle\langle m^2/l\rangle\right].
$$
This identifies both the anisotropy and the mixed-curvature cost that a genuinely signed design must address. The obstruction concerns this marked helical pole and these short-ring conditions; it does not exclude other flexible poles, longer rings or general nonrotational deep metrics.
