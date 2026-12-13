# All short chord comparisons on the five full registered annuli of the gentle return

**Proved.** In the [gentle return](./R940-a-thick-return-with-a-longer-gentle-bend-and-four-rigid-noncircular-crossings.md), retain a sufficiently small positive width in each of the five exact annuli. With $r=.270$ the following holds for **every pair** of their points $p,q$ and **every two times** $u,v$:
$$
 d_u<2r\quad\Longrightarrow\quad d_v\le 2r\arcsin(d_u/(2r)),
 \qquad d_t=|F_t(p)-F_t(q)| .                                          \tag{1}
$$
The choices are simultaneous, including open neighborhoods of the crossings, the returns on both sides and all seam restorations. Thus $d_*=\max_t d_t$ gives a single metric on all these marks which dominates every chord and satisfies all these upper bounds. On the annuli it gives the common infinitesimal length by uniform differentiability. The triangle inequality follows directly on taking maxima. In particular, chaining upper bounds through other registered points does not give a chord violation. The proof also gives the negative waist version.

This is the comparison from reach and intrinsic length, using the [short chord test](./R940-a-two-mark-test-on-the-round-trip-requires-releasing-one-of-the-two-registered-arcs.md). The metric $d_*$ need not be a surface distance. In particular this result does not settle the additional normal tests such as the [angular cost](./R940-paying-for-both-kinds-of-normal-turning-in-a-chord-section.md), nor the common disk metrics.

## The two different kinds of mark

First use the unadjusted spine data of the [longer plateau](./R940-a-longer-plateau-at-much-lower-curvature-with-a-new-inclination-law.md), the central waist $G$ and the four complete stadium curves before smoothing. Put $R=.272$. We address the important case of a waist point at angular distance $s$ from an axis and an arbitrary point on the stadium at that axis. The two types of axes exchange roles through the circle, so we need estimates independent both of the inclination profile and of which end of the quadrant is used. Work from either axis as origin of the arclength $s$, reversing the frame as necessary. Use $\kappa$ for the spherical curvature in
$$
 G'=T,\quad T'=-G+\kappa N,\quad N'=-\kappa T,\qquad
 \kappa=(\alpha-\cos p)/\sin p,\qquad \alpha=.83 .
$$
Here $p$ denotes inclination within the calculation. In the axis frame put
$$
 U_0=\cos p_0\,G(0)-\sin p_0\,N(0),\qquad n_0=\sin p_0\,G(0)+\cos p_0\,N(0).
$$
These subscripts now denote values at the axis. A stadium mark has position $G(0)+\xi U_0+\eta n_0$ with fixed $\xi,\eta$. Let $V=\xi^2+\eta^2$ (in this proof only). The planar stadium bounds the $.272$ neighborhood of the segment $[-.028,.012]$ at height $.272$. Hence
$$
    0\le V-2R\eta\le .056\sqrt V .                                   \tag{2}
$$
For the upper bound expand the squared distance to the nearest point of that segment. For the lower one use its point at abscissa zero.

Write $\Delta G=G(s)-G(0)$, $C=|\Delta G|^2$, $c=2(1-\cos s)$ and for $0<s\le.65$ set
$$
 P=-2U_0\cdot\Delta G/s^2,\qquad Q=-2n_0\cdot\Delta G/s^2 .
$$
We prove the following uniform bounds:
$$
 \begin{gathered}
 (1-.48s^2)s^2\le C\le c,\qquad \max C-\min C\le .40s^4,\\
 .83-.88s^2\le P\le .83,\qquad .38\le Q\le2.242 .                      \tag{3}
 \end{gathered}
$$
For $C$ use $|T'|\le2.40$. Integrating pairwise tangent products bounds the chord below by $2\sin(2.40s/2)/2.40$, and the upper bound follows from spherical distance. Apply the cosine series for the spread. In this proof sine and cosine bounds at arguments up to two may all be taken through degree 22 with absolute error below $2^{23}/23!$.

For the other two quantities use
$$
 G(s)=G(0)\cos s+T(0)\sin s+\int_0^s\sin(s-u)\kappa(u)N(u)\,du .
$$
Set $W(u)=U_0\cdot N(u)$, $Z=N(0)\cdot G(s)$. Then
$$
 s^2P=\alpha c-2\int_0^s\sin(s-u)(\kappa(u)W(u)-\kappa(0)W(0))\,du ,
 \qquad s^2Q=\sin p_0\, C-2\cos p_0\, Z .                              \tag{4}
$$

### From the long high-curvature plateau

Here $\kappa(0)=-a$, $0\le a<2.172$. Up to $.65$, $\kappa$ stays nonpositive and increases weakly. Indeed $p\le\arccos(.83)$ by substituting the end of this range into the switch formula with $B\le .704$. Throughout this interval $U_0\cdot T<0$ away from zero. To verify it start with derivative $-\alpha$ and continue while the inequality holds. Then $W'=-\kappa U_0\cdot T\le0$, $W<0$ and
$$
 U_0\cdot T\ge-\cos p_0\sin u\ge-u
$$
by differentiating the integral representation. Thus $|W-W(0)|\le au^2/2$. In the same formula for the tangent use $\kappa W\le\kappa(0)W(0)+a^2u^2/2$ to obtain $U_0\cdot T\le-\alpha\sin u+a^2u^3/6<0$. This proves continuation and the lower bound $P\ge\alpha c/s^2-a^2s^2/12$.

For the upper bound on $P$ the loss in $\kappa W$ is at most $\sin p_0(\kappa(u)-\kappa(0))$. Since $\kappa_p$ decreases up to $\arccos(.83)$, $\sin p_0\,\kappa_p(p_0)\le2.242$ and the second derivative of inclination has magnitude below $6.34$, the addition above $\alpha c/s^2$ is at most
$$
    \frac{2.242(6.34)(s-.354)_+^4}{12s^2}<.052s^2 .
$$
This is less than $\alpha(1-c/s^2)$.

The normal $N$ turns by at most $2.172s<\pi/2$. Thus $-ac/2\le Z\le0$ and $Q\le\sin p_0+a\cos p_0\le2.242$. Keeping only the first $\min(.354,s)$ in the integral for $-Z$ gives
$$
 -2Z/s^2\ge .93\,a\cos(.354a)\left(1-(1-.354/s)_+^2\right).
$$
For $a\le.85$ this exceeds $.69a$ when $a>0$, so $Q\ge .69\sqrt{1-.83^2}>.38$. For $a>.85$ it exceeds $.52a$, and $\sin p_0+a\cos p_0=\sqrt{1-.83^2+a^2}>1$. These estimates use $C/s^2>.79$.

### From the short plateau at the other end

Here $\kappa$ decreases weakly, with $\kappa(0)\ge0$. By the switch formula using $.15\le B\le.704$ one has $.4000<p<1.302$, $|\kappa|<.70$, $\kappa_p<1.57$ and $|p(u)-p_0|\le4.90u^2/2$. In particular $|T'|<1.23$, $|W-W(0)|\le.70(1.23)u^2/2$ and $W$ stays negative. Up to any point of nonnegative $\kappa$, $U_0\cdot T<0$ by the integral formula since $\kappa W\le0$. Consequently $W$ increases there and $\kappa W\ge\kappa(0)W(0)$. The latter inequality remains true for negative $\kappa$. This proves $P\le\alpha$. The reverse estimate follows from
$$
 |\kappa W-\kappa(0)W(0)|\le (1.57\cdot4.90+.70^2\cdot1.23)u^2/2
$$
in (4). Finally $-.70c/2\le Z\le\kappa(0)c/2$ and $c-C\le .045s^4$ using $1.23$ for the speed of $T$. Hence $Q\ge \sqrt{1-.83^2}\, c/s^2-.045s^2$ and $Q\le1.70$. This completes (3).

## Using both coordinates and all transverse labels

Exactly $d_t^2=C+V+s^2(P\xi+Q\eta)$. Put $y=\sqrt V/s$, and define
$$
 \begin{aligned}
 L&=1-.48s^2+y^2-.83sy+\frac{.38}{.544}\max(0,s^2y^2-.056sy),\\
 D&=.40+.88sy+\frac{1.862}{.544}y^2,\qquad z=s^2 L/.2916 .
 \end{aligned}
$$
By (2) and (3), $d_t^2\ge s^2 L$ and the spread of squared chords is at most $s^4D$. A uniform strict bound is
$$
      D<\frac{L^2}{.2916}
          \left(\frac13+\frac8{45}z+\frac4{35}z^2+.08z^3\right).       \tag{5}
$$
For $y\ge3$, $L>.82y^2$, $D<3.8y^2$ suffice. Otherwise use the second computation of [the verifier](../scripts/r940_waist_to_meridian_comparisons_in_both_directions_of_every_quadrant.js) in binary64 with Node. In each of 325 intervals of $s$ and 1000 intervals of $y$ it evaluates the left at both upper ends and takes each positive monomial of $L$ at lower ends and each subtracted monomial at upper ends, including inside the positive part. Use the lower $s$ for $z$. The ratio is below $.953$ and the lower bound for $L$ exceeds $.66$. The rounding allowance $10^{-7}$ in the ratio suffices by direct evaluation with fewer than 100 operations, all powers in $L,D$ of magnitude at most 10, denominator in the ratio above $.14$ and positive summation in the final parentheses.

For $d_u\le2r$, $\arcsin^2 x$ has all positive nonconstant coefficients, starting with $x^2+x^4/3+8x^6/45+4x^8/35+128x^{10}/1575$. This follows by squaring the integrated binomial series. Since $4r^2=.2916$, multiplying (5) by $s^4$ proves strict (1) even when $d_u=2r$. When $s=0$ the chords agree and (1) is strict for distinct marks.

## The distant part

Between $.65$ and a full quadrant, use the first computation of the verifier. It takes the same time boxes and midpoint trajectories as the longer plateau proof, in the initial orthonormal frame. At each end let $G_*,T_*,N_*,p_*$ be the four quantities at the axis. Project $G(s)-G_*$ onto $T_*,U_*,n_*$ with coordinates $x,g,z+R$ as in the script. A lower bound for squared distance to the entire stadium is
$$
 x^2+\max\left(0,\sqrt{\operatorname{dist}(g,[-.028,.012])^2+z^2}-R\right)^2 .
$$
The computation tests every axis end and every one of the 257 nodes at separation at least $.646$. The minimum exceeds $.34556$ before allowances. The earlier frame error is below $.00178$ on a full box including arithmetic. Multiplying relative frames thus costs less than $.0036$ per coordinate; the formula with a subtracted one in the radial coordinate is exact by unit length. Changing the angle of the projecting basis costs at most $2(.71 e+.0025)<.0056$ in length for half time width $e$. The resulting distance error is less than $.013$, by the Lipschitz property of distance and positive part, including arithmetic ($10^{-6}$ suffices for dot products and the checked square root). Moving to the nearest node costs at most $\pi/1024<.0031$. The true distance exceeds $.57$.

For every pair of marks whose seam parameters have circular distance at least $1.46$, the corresponding spacer points $Y$ on the spine have shorter spine arclength above $1.67$ since the speed exceeds $1.15$. Thus their chord exceeds $1.183$ by the preceding proof. All waist marks are within $.272$ of those points and all stadium marks within $.300$. This gives distance above $.58$, covering also any two different stadiums. Within a single stadium the chords are fixed.

Finally two waist marks at separation $s\le 1.46$ have chord at least $2\sin(2.40s/2)/2.40$, by projection on the midpoint tangent as $2.40s/2<\pi$. For $.65\le s\le1.46$ this exceeds $.54$. Below $.65$ use the same lower bound with $2.40<1/r$ and upper bound $s$ to obtain strict (1) when $s>0$.

## Retaining the comparisons on actual open sets

First keep the flat version. All strict comparisons away from the diagonal persist under sufficiently small switch smoothing, plateau changes, edge smoothing and restorations by uniform convergence of the marked curves. More precisely this holds on any compact set away from the diagonal by applying compactness also to pairs of times, with the threshold allowed to be an equality. The old checks for two close waist points remain valid directly since the new seam curvature stays below $2.41$. The same stadium stays rigid.

At a crossing, before changing the flat metric, there is a fixed-size common flat chart about the crossing for the plateau changes, even as the reset interval narrows. Indeed choose a rectangle strictly inside the original plateau with transverse width less than $.002$ and longitudinal half width less than $.005$. The developed negative face in the notation of the full ribbon proof has ruling map $G_*+w(U_*+aT_*)$ in its plane, where $G_*'=T_*$, $T_*'=-\alpha U_*$ and $U_*'=\alpha T_*$. Here the subscript denotes developed quantities. On the rapid reset $a=0$ and on the restoration $a$ tends to zero in $C^1$. The rectangle is well inside the available width, with the change to the normal-foot coordinates uniformly nonsingular. Equivalently the ruling maps on the plateau converge in $C^1$ to the planar normal coordinates, independently of the rapidly changing $k$. The core foot stays inside its initial constant-width portion there. The axis section near zero is precisely the straight normal in these coordinates. Thus all sufficiently close mixed pairs at the crossing are connected by a common straight segment in this development after restricting to a smaller disk. Its realization is a geodesic of curvature strictly below $1/r$ with a uniform margin by the ribbon proof. Taking its length below $\pi r$ gives strict (1) by tangent comparison. This handles the diagonal uniformly during all the reductions to the smooth flat-waist version.

Now fix the adjustments. The negative-waist insertion can be arbitrarily small in position and preserves the same seam and rigid neighborhoods, with fixed positive axial widths on a smaller core by uniqueness. At the crossing the mixed pairs sufficiently near the diagonal therefore lie in the **same** rigid open piece. On the compact complement the strict comparisons persist as above. These arguments prove the claim for the five complete central curves.

Finally shrink the widths retained as exact annuli around the curves. If there were violations for widths decreasing to zero, pass to limiting labels and times. A distinct limiting pair is excluded by the strict comparisons. A common limiting label has a neighborhood with a single metric on the entire movie by the exact registration already established. In it very close labels are connected by the same short geodesic, which has spatial curvature below $1/r$ at every time by the strict reach bound. The same length argument excludes the violation. The optional volume perturbation is supported away from the registered sets. All five widths can therefore be chosen positive together, as required.