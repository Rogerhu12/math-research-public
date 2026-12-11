# A fixed-metric variation of the rotary-reflection geodesic with all four axis jets fixed and different images

The starting point is the [height geodesic and its analytic belt](./R940-a-sinusoidal-closed-geodesic-with-a-thick-analytic-belt-carries-the-full-amplitude-by-height-alone.md). We can move the physical belt while preserving all four axis positions and their two-jets in a fixed angular chart. The same metric works at every time. After a quarter-period shift of the labels the full amplitude test still applies. In addition **every** completion to a sphere with the prescribed common radial metric has different end images. No open sector of revolution or additional modification of a disk is needed for that implication.

## Two scalar controls

Keep $b=.65$, $B=b\sin 2u$, $t=\cos 2u$, $a=\sqrt{1-b^2}$ and $h=\sqrt{1-B^2}$ as before. Put $z=t^2$. Fix an integer $j\ge1$, write $H(z)=[z(1-z)]^j$ and use
$$
 P(z)=c+H(z)(\lambda+\mu z+\tau z^2),\qquad
 A=a-zP,\qquad q=\sqrt{b^2+2aP-zP^2}.
$$
Here $c$ is the original closing constant. Then $h^2=A^2+zq^2$. Keep exactly the same formula for $T,N,V$ in terms of $\phi,A,B,q,h,t$ and define
$$
 w(u)=\phi'(u)=\frac{2bA}{h^2 q},\qquad \phi(0)=0.
$$
A neighborhood of zero in all three controls keeps $A,q$ strictly positive. Direct differentiation gives
$$
 k=2b/q,\qquad m=\frac{4\sin(2u)}{q}(P+zP').
$$
Indeed $T'=-kN$, and $V'= -mN$ follows from orthonormality and the derivative of $A$, with the isolated zeros of $N_z$ covered by continuity.

For $d=\pi/4$ require
$$
 \int_0^d w=d,\qquad \int_0^d h(\sin\phi+\cos\phi)=p
$$
with the **same** $p$ as at zero. In the derivative of the second equation the primitive must also change. We have the cancellation
$$
 \delta w=-\frac{2b}{q^3}\delta P,
 \qquad
 \delta p=\int_0^d L(u)\,\delta w(u)\,du,
 \qquad L(u)=\int_u^d h(v)(\cos\phi(v)-\sin\phi(v))\,dv.
$$
In fact $q\,\delta q=A\,\delta P$ and $zq^2+A^2=h^2$. At the reference solution $L$ is strictly decreasing on $(0,d)$, as is $z$. With the positive measure $d\nu=2bH/q^3\,du$ the determinant of the derivative in $\lambda,\mu$ is
$$
 \left(\int d\nu\right)\left(\int z L\,d\nu\right)
 -\left(\int z\,d\nu\right)\left(\int L\,d\nu\right)>0.
$$
To see strict positivity, integrate $(z(u)-z(v))(L(u)-L(v))/2$ against the product measure. The analytic implicit function theorem gives $\lambda(\tau),\mu(\tau)$ for all sufficiently small $|\tau|$.

These two constraints fix the total quarter turn and horizontal axes. They fix the entire vertical position function as well, since it is $-bt/2$ independently of $P$. At $u=0,\pi/2,\pi,3\pi/2$ the positions and both frame directions agree exactly with the reference. Here $P(1)=c$ and $m=0$. Consequently the entire two-jet in $(u,r)$ is fixed for any given initial Gaussian curvature. Higher vanishing orders $j$ are available without losing invertibility.

## Actual common metric and different waist shapes

Use $dr^2+\cos^2(r/2)du^2$, or a single analytic even profile $f$ with $f(0)=1$ and $-f''(0)=1/4$ in $dr^2+f^2du^2$. The solved Codazzi system in the starting construction with the analytic parameter $\tau$ gives one common positive width, after restricting to a sufficiently small compact parameter interval. The frame integration is periodic and the same rotary reflection and two mirrors persist. All strict margins of the starting waist persist. In particular one can use a common nonzero width with actual reach at least $.215$, by the distinct-foot and coalescing-foot arguments there with $\tau$ included in the compactness argument. This gives an exact $C^2$-continuous family of isometric embeddings of a compact annulus.

For $\tau\ne0$ the polynomial $P$ has degree $2j+2$. Hence $q^2$ has degree $4j+5$ in $z$ with nonzero leading coefficient. Since $z=(1+\cos 4u)/2$, the squared reciprocal of the spatial curvature of the unit-speed waist has a nonzero Fourier term of order $4(4j+5)$. Initially $1/k^2$ has degree four as a trigonometric polynomial. A shift or reversal of arclength cannot perform this change. Thus the two closed space curves are incongruent, also allowing reflections.

For the annulus alone the middle circle is identified by maximal intrinsic distance to its boundary. In particular the embedded belts themselves are incongruent.

## Why the waist must be preserved even after closure

Suppose now the two ends are completed using the **same** radial metric on a sphere, regular at its two poles, with latitude coordinate $-L\le r\le L$ and $f>0$ away from the poles. The even case with two congruent reflected caps is of particular interest. Assume $f$ is $C^2$ in the open interval, with regular polar slopes $1,-1$. The waist hypotheses already rule out constant Gaussian curvature everywhere. Indeed constant curvature would be $1/4$ and would force $f=\cos(r/2)$ up to its first zeros, with the wrong slopes there.

A rigid congruence of the two embedded images induces an isometry of the two copies of this metric. It must preserve Gaussian curvature, also seen from the extrinsic Gauss equation. For clarity, in the $C^2$ embedding regularity the intrinsic formula $K=-f''/f$ on the open cylinder follows by local smooth approximation in $C^2$: the Gauss side converges continuously and the metric curvature formula with lowered indices is linear in second derivatives of metric components plus continuous first-derivative terms, hence converges distributionally.

Pick an attained interior curvature value different from the two pole values and from all values constant on some nonempty open radial interval. These exceptions are countable, whereas the range is a nontrivial interval. A latitude of that value is sent to one latitude, since the continuous radial image is connected in a level set containing no interval. It fills that circle by injectivity and compactness. On each of the two sides of any such parallel the farthest point from the entire parallel is precisely the corresponding pole. Indeed distance to it is $|r-r_0|$, by comparison with the radial coordinate and a meridian. Thus the unordered poles are preserved. The set equidistant from the two poles is the waist. This recovers the whole waist from intrinsic data without a prescribed action of the isometry on angles.

By the curvature-frequency test such a congruence is impossible. The minimized Hausdorff discrepancy is strictly positive by compactness, since translations in a sequence with bounded discrepancy stay bounded. This argument uses the exact intrinsic metric. An approximate computation would still need a quantified separation test or a separate exact realization.

## Material motion and what remains

Choose any sufficiently short nonconstant parameter interval from zero to $\tau_1$ and traverse it continuously together with the relabeling $u\mapsto u+\pi t/2$, $0\le t\le1$. The latter preserves the same metric. At the two ends the four material axis labels give exactly the same pairs of points as in the height test. In a reflected completion let both pole separations $H_0,H_1$ be at least $.80$, with directed axes in the common vertical direction. For a rigid test matrix $Q$, $v=1-Q_{33}$, the pole lower bound on squared maximum error now reads
$$
 \tfrac14|H_1 Z-H_0 QZ|^2
 =\tfrac14(H_1-H_0)^2+\tfrac12 H_0H_1 v\ge .32v .
$$
This suffices for the same two-sign conclusion $\delta_{\rm mat}\ge .65$. A cap construction with initial diameter $\le 2.15$ and full radius $.215$ would therefore obtain both motion requirements at the same time. Only the open belt, its exact metric variation and the conditional implication for full disks have been established. To use the reduction, solve for one cap at each value of $\tau$ with a common $f$ and its other cap prescribed by the rotary reflection, including the contact and diameter conditions.
