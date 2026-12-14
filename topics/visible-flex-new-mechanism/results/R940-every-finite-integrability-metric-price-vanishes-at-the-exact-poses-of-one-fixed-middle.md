# A simultaneous first-order tube release at every finite integrability price on one fixed metric

**Proved.** Fix the [single polynomial choice excluding contact oscillators](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md). Suppose $Y$ is **any** $C^{1,1}$ isometric embedding of that same $g$, $S=Y(M)$ has reach at least $0<r\le R_1=.2987721$, and no supporting radius-$r$ ball has antipodal feet. The last condition holds, for example, with the [all-chord comparison](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md) against a pose of $X$.

For every $1\le p<\infty$ and $\epsilon>0$ there is a compactly supported smooth ambient field $V$ such that simultaneously
$$
 \|V\|_{L^p(S)}+\|\operatorname{sym}D_{\rm tan}V\|_{L^p(S)}<\epsilon,
 \qquad L(V)>8/r                                                     \tag{1}
$$
on **every** signed focal record and every actual tight ordered chord. Here the tangent block has both indices in the tangent plane; the definition of $L$ is that of the [signed penalty proof](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md), in particular at zero chord it is
$$
 -N\cdot DV N+2u\cdot DV u-\sigma r N\cdot D^2V[u,u].
$$
No claim is made for pointwise prices. Neither the size of $V$ in higher norms nor the admissible step size is controlled by $\epsilon$ here.

## A moment formula supported on the actual multiple feet

More generally let $S$ have the above tube and no antipodes, and $1+r^2K$ bounded below by a positive constant almost everywhere. In the general pressure identity
$$
      \int L(V)\,dF+\int DV:dT+\int V\cdot d\lambda=0
$$
allow arbitrary finite tangent and vector measures. Write $D$ for the union of the two sets of feet whose supporting ball has at least two sites. For any fixed $z\in\mathbb R^3$,
$$
 F(1)=-\int_D (x-z)\cdot N\,dH,\qquad
            |H|\le |T|_*/r+|\lambda|,\qquad |H|(S\setminus D)=0 .     \tag{2}
$$
Here $|\cdot|_*$ uses the nuclear norm for matrices. In particular stresses not charging $D$ cannot fund a nonzero pressure, even if $D$ is dense.

Indeed first use the [short-arc replacement](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md) for every distinct tight pair; this keeps the total mass and both external measures. Apply the [separation into two finite scalar measures](./R940-a-gap-above-the-most-negative-curvature-splits-the-two-focal-pressure-operators-into-finite-measures.md). With $\mu_\sigma$ the positions of the two focal pressures,
$$
 \int (D_N f+\sigma rD^2 f[u,u])\,dF_\sigma=\int f\,dm_\sigma,\quad
 m_++m_-=-\frac{\mu_+-\mu_-}{r}+H .
$$
All $\mu_\sigma,m_\sigma$ are concentrated on the corresponding nonunique feet. In the individual formula use
$$
                f(x;c)=\frac{(x-z)\cdot(c-x)}{\sigma r}
$$
with $c=C_\sigma(x)$ held **fixed in the derivatives**. This is permitted by expanding the polynomial with the allowed bounded Borel center multipliers. Its value is $w=(x-z)\cdot N$, independent of sign. Its normal derivative is $1-\sigma w/r$, and $\sigma rD^2 f[u,u]=-2$. Sum the two identities. The terms $-\int w\,d(\mu_+-\mu_-)/r$ cancel, leaving exactly (2). The formulas use the actual sets rather than their closures; they are Borel since one can impose successive positive minimum chord lengths on compact sets.

## Application at the fixed middle metric

In the isometric case $K=K_g$ a.e. by the weak Gauss identity. Both the strict negative and strict positive curvature gaps hold uniformly by the larger reach of the smooth middle. By the [intrinsic oscillator](./R940-positive-area-of-rolling-contacts-forces-an-intrinsic-harmonic-oscillator-on-a-geodesic.md) and the polynomial choice, $D$ has zero area. Consequently any absolutely continuous pair $T,\lambda$ forces $F=0$.

If (1) fails, separate the linear image of smooth fields given by the continuous record function and the two $L^p$ functions from the indicated open convex region. The record space is compact by adjoining all signed zero-chord directions; continuity follows by subtracting the affine term as in the signed penalty proof. The separating functional has a nonnegative measure component on the records, since the admissible record functions can be increased without limit. That component cannot be zero because the other two open balls contain the origin. The other components are represented by densities in the dual exponent, including $L^\infty$ for $p=1$. Annihilation of the linear image gives exactly the pressure identity with absolutely continuous stresses, a contradiction.

For nearby smooth approximants converging as oriented surfaces with a common positive tube and radii tending to $r$, the same field has the stated price with arbitrarily small added slack by graph convergence. For every sufficiently small positive step $h$ the new reach exceeds the old guaranteed radius plus $2h$ by the uniform chord argument of the signed penalty proof. Integrated displacements and first metric variations are both controlled on the same step. This is a statement about passage through an exact limiting pose. In particular a positive floor at a fixed nonzero metric tolerance has not been excluded by it.
