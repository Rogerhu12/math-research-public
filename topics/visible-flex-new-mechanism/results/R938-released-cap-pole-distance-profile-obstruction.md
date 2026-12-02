# R938: the full polar distance profile excludes the released convex deep caps

**已证明。** The [released three-dimensional cap family](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) matches the initial cap's inradius and its area. It nevertheless cannot have a common metric close to both endpoint tensors. Every intrinsic bilipschitz registration of its initial and terminal closed surfaces that carries the belt to the belt has distortion greater than $27/25$. The labels along each belt seam may be arbitrary, and the two caps may be interchanged. Consequently, if both induced tensors have relative operator error at most $\eta<1$ against one common positive definite material metric, then
$$
\eta>\frac{52}{677}>0.076.
$$
This concerns the actual released convex deep caps, including every inradius-matching choice in the stated interval. It does not exclude other nonconvex caps, a changed initial metric, or the main problem.

## 1. The initial pole prescribes an entire distance function

Use the notation and physical surfaces of the source result. Let $B_0,B_1$ be the initial and terminal upper belt seams, and $P$ the initial upper pole. The meridian length satisfies $1.60<J<1.611$. On the initial rotational cap, meridian arclength measured from the seam is a unit Lipschitz function. Any path from $P$ to any individual $b\in B_0$ must spend length at least $J$ before its first encounter with $B_0$. The meridian from $P$ to that particular $b$ realizes $J$. This remains true on the entire closed surface, since a path cannot leave the cap before reaching its seam. Thus
$$
d_0(P,b)=J\quad\hbox{for every }b\in B_0. \tag{1}
$$
Matching only the minimum over $b$ does not impose (1).

## 2. A short route and a long chord from each terminal point

The terminal oval has major half-width $A_1=r+c>1.34$ and minor half-width $W=r+0.035c<0.282$. Put
$$
m_L=\int_0^L\sqrt{1+b_L'(z)^2}\,dz.
$$
The source gives $d=0.0005$, $l=0.47$, $B=0.018$ and $0.005\le L\le L_{\rm lo}<0.8$, so
$$
m_L-L\le\frac{5\pi^2B^2L^3}{16l^4}<0.011,\qquad d+m_L<0.812. \tag{2}
$$
Every point of the straight collar or ring reaches $B_1$ along a fixed planar normal label at cost less than $0.812$.

For a deep-cap point $y$, let $H=y_z-h$ and $z_e=h+d+L$. The full rounded body defining the cap is $C_{1,t}+RB_3$, translated to equatorial height $z_e$. At fixed long-axis coordinate $x=y_x$, its vertical section is convex and invariant under separate reflections in transverse coordinate and in height relative to $z_e$. Its transverse half-width is at most $W$. In the quadrant containing $y$, follow the outer boundary to its equator. Height decreases and absolute transverse coordinate increases monotonically: a convex set invariant under both reflections is coordinatewise downward closed in its positive quadrant. The actual boundary arc therefore has length at most the total coordinate variations, $(y_z-z_e)+W$.

For nonextreme $x$ the section boundary lies on the boundary of the three-dimensional body. At extreme $x$ its support point is the unique equatorial point: the planar core has a unique support point of gauge one, the core inequality forces height zero, and the ball summand also has a unique support point. The required arc then has length zero. The equatorial endpoint belongs to the actual oval at height $z_e$. Continuing down the ring at its fixed planar normal label costs $m_L+d$. Consequently
$$
d_1(y,B_1)\le H+W+m_L-L<H+0.30. \tag{3}
$$
The seam points $(A_1,0,h)$ and $(-A_1,0,h)$ give another inequality. At least one is horizontally separated from $y$ by at least $A_1$, whatever $y_x,y_y$ are. Since intrinsic distances dominate ambient chords,
$$
\max_{b\in B_1}d_1(y,b)\ge\sqrt{A_1^2+H^2}. \tag{4}
$$
These inequalities do not depend on material labels, the chosen marked pole, or the area-preserving map.

## 3. The incompatibility and tensor bound

Suppose a bilipschitz homeomorphism $\phi$ carrying belt to belt has intrinsic distortion $\lambda\le27/25$. Reflect the target in its horizontal midplane if necessary so the upper seams correspond. The upper cap then maps to the upper cap. Put $y=\phi(P)$. Surjectivity on the seam and (1) imply
$$
J/\lambda\le d_1(y,b)\le\lambda J\quad\hbox{for every }b\in B_1. \tag{5}
$$
In particular $d_1(y,B_1)>1.60/(27/25)>1.48$. Equation (2) excludes the collar and ring, so (3) applies and forces $H>1.18$. Equation (4) gives
$$
\max_{b\in B_1}d_1(y,b)>
\sqrt{1.34^2+1.18^2}>1.78.
$$
Equation (5), however, requires this maximum to be less than
$$
(27/25)1.611=1.73988<1.74,
$$
a contradiction.

If the two induced tensors under a common registration satisfy
$$
(1-\eta)g\le G_i\le(1+\eta)g,\qquad i=0,1,
$$
then comparison of every curve length, followed by infima over curves, gives the preceding distance bounds with
$$
\lambda=\sqrt{\frac{1+\eta}{1-\eta}}.
$$
Therefore
$$
\eta>\frac{(27/25)^2-1}{(27/25)^2+1}=\frac{52}{677}>0.076.
$$
In particular the required $10^{-6}$ full metric accuracy is impossible within this endpoint class. Componentwise $10^{-6}$ accuracy in a $g$-orthonormal frame would imply operator error at most $2\cdot10^{-6}$ and is excluded too.

## Consequence for constructive continuation

The original reach, amplitudes, area and inradius conclusions retain their stated scope. Their conjunction leaves an obstruction in the pole's complete seam-distance function. Changing only labels or the selected maximizer cannot repair it. The actual caps or the initial material metric must change. No previous numerical computation was rerun for this proof.

Source: R938, *Released three-dimensional caps with the exact initial pole-to-seam distance and the original area form*, sections “The physical shape and its signed offsets,” “Initial diameter and all belt distances,” and “Two genuine terminal positions bracket the full intrinsic inradius”; source blob 5f2348b437742eba7e5921a4c48f1e8114d377bc. Session Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-02.
