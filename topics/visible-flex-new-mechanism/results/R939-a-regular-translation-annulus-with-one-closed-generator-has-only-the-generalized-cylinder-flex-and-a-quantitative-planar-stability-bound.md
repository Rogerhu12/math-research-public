# Regular translation annuli with one closed material generator

**Proved.** Let \(X_t(u,s)=a_t(u)+b_t(s)\) be a continuous family in \(C^1\) of regular immersions on \(S^1\times[0,L]\). Each \(a_t\) is a closed regular curve. Suppose the three first-form coefficients are identical at the same \((u,s)\) at every time. If the image of \(b_t\) is ever nonstraight, the whole registered family differs by ambient rigid motions only. If every \(b_t\) is straight, the remaining freedom is exactly the choice of a planar closed profile with prescribed material speed and prescribed material axial height, up to an ambient rigid motion.

The hypotheses require the same two material coordinate families to remain a sum of curves. They allow nonconvex and nonplanar generators and require no bound on reach, curvature or diameter. Both coordinate intervals may have arbitrary fixed finite sizes. This addresses a translation annulus with just one closed generator, including one used between two caps. The volume obstruction to a doubly periodic translation torus alone supplies no such annulus conclusion.

## The full mixed coefficient and the rank alternatives

Write \(p_t(u)=a_t'(u)\), \(w_t(s)=b_t'(s)\). The invariants are their two lengths and the entire pairing kernel \(K(u,s)=p_t(u)\cdot w_t(s)\). These velocities are continuous in time even if the two additive constants in the decomposition of \(X_t\) were chosen differently. A closed regular curve cannot have all its tangents in one open half-space since \(\int p_t\,du=0\).

Work first in any connected time interval where both spans are three-dimensional. Fix a base time with suffix 0. The pairing has rank three, and linear dependencies on either side are exactly its observable dependencies. Consequently \(p_t=A_t p_0,\ w_t=A_t^{-T}w_0\), with continuous invertible \(A_t\). This follows equivalently by choosing three independent tangents on either side and inverting their fixed nonsingular matrix of pairings. Write \(Q_t=A_t^TA_t-I\). Then \(p_0^TQ_t p_0=0\) everywhere.

If one such quadratic form \(Q\) is nonzero, it must be indefinite of rank two. A semidefinite form would confine the tangents to a proper linear space. For a nonsingular indefinite quadratic form in three variables, every connected set of its nonzero null vectors lies in an open half-space: the coordinate of its single-sign eigendirection has constant nonzero sign. Thus that case contradicts closure. A rank-two indefinite null cone is a union of two distinct planes. In each plane the tangent curve attains infinitely many distinct line directions, since it visits points outside the intersection in both planes and reaches the intersection continuously with positive speed. The restriction of every \(Q_t\) to either plane must vanish identically; a nonzero homogeneous binary quadratic has at most two real projective roots. Divisibility by both plane equations now gives \(Q_t=\sigma(t)Q\).

If \(\sigma\) varies, its image contains an interval. For every fixed \(w=w_0(s)\), the equality \(w^T(I+\sigma Q)^{-1}w=|w|^2\) is then an identity of rational functions. At zero its second derivative is \(2|Qw|^2\). Hence the entire second generator is directed along \(\ker Q\), contradicting its assumed rank three. The only remaining \(Q_t\) is zero, since it is zero at the base time. Integration of both tangent fields yields the rigid motion.

Suppose instead that the \(p_t\) span three dimensions on an interval, while \(w_t\) span at least two. The fixed rank of \(K\) forces the dimension of the latter span to be constant there. The three-dimensional case was just covered. In dimension two, the same linear-dependency argument for \(w_t\) alone gives a linear isomorphism from its original plane to its current plane. The second generator is regular and nonstraight, so its tangents attain infinitely many directions. Their fixed lengths force this planar isomorphism to be isometric. After a continuous ambient alignment, all \(w_t=w_0\). The mixed pairing then fixes the planar projection of every \(p_t\). Fixed length determines the magnitude of its remaining component, whose sign cannot change over time when that magnitude is positive. Thus all first derivatives agree.

Finally suppose the closed generator remains planar. Its span is a continuous plane \(P_t\) of dimension two. If \(K\) vanishes identically, all \(w_t\) are perpendicular to this plane, so the other generator is straight. Otherwise choose a single \(s_*\) with \(K(\cdot,s_*)\ne0\). A regular closed planar curve attains every **unoriented** tangent direction: take an extremum of the coordinate perpendicular to the desired direction. Therefore
\[
 d_t=|\operatorname{proj}_{P_t}w_t(s_*)|
     =\max_u |K(u,s_*)|/|p_t(u)|
\]
is fixed and positive. Continuously align both \(P_t\) and the projected direction. Each unit \(p_t\) now has one prescribed planar component; the other has fixed magnitude and continuous sign. Thus \(p_t=p_0\) at all labels. Use the pairing again to get the two fixed planar components of \(w_t\), then its remaining component as before.

For completeness, on any connected component of the open set of times where the second generator is nonstraight, the set where the first span is three-dimensional is open. On each of its components the preceding rank-three proof gives only a rigid orbit. This orbit is closed at any limiting time: fixed material points give bounded translations and the orthogonal group is compact, so the limiting parametrization is still congruent. The first span stays three-dimensional in the limit. Thus either this fills the whole component of nonstraight second generators, or all first generators on that component are planar. Both cases give one rigid orbit. The same closed-orbit argument prevents loss of the nonstraight second generator at an interior boundary. This proves the assertion on the entire time interval.

In the remaining straight case align the second generator with a fixed vertical direction and fix its sign continuously. Its axial derivative is then its fixed speed. The mixed pairing fixes the height derivative of the first closed curve at each material label. The first metric coefficient prescribes the length of its horizontal derivative. Conversely any closed planar horizontal profile with that same pointwise speed, together with the fixed axial height and straight generator, has the required metric. Immersion requires nonzero horizontal profile speed.

## A finite-error bound when the closed generators stay planar

Here the surfaces may all approximate one fixed form with a positive tolerance \(\varepsilon<1\). The same sum representation and planar first generators remain hypotheses. Use time zero as a reference, and set \(k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}\), \(\eta=k^2-1\), \(D_*=k^3-1\). For any \(s_*\) define
\[
 h=\frac{|\operatorname{proj}_{P_0}w_0(s_*)|}{|w_0(s_*)|},\qquad
 m=\min_s\frac{|w_0(s)\cdot n_0|}{|w_0(s)|},
\]
where \(n_0\) is a unit normal to \(P_0\). Regularity on the compact annulus gives \(m>0\): a horizontal second tangent would be parallel to some first tangent. If the second generator is nonstraight one can choose \(s_*\) with \(h>0\). Assume \(D_*<h\) and put
\[
 d=\frac{2D_*}{h-D_*},\quad
 A=\min\{2,\ d+(2+\sqrt2)\sqrt d\},\quad
 H=\sqrt2(D_*+kA),\quad
 W=H+\frac{\eta+(k+1)H}{m}.
\]
Let \(L_a,L_b\) be the two time-zero generator lengths. The material displacement of the entire annulus, after optimizing over a single ambient rigid motion at each time, satisfies
\[
 \delta_{\rm mat}^{\rm ann}\ \leq\
 \frac{L_a}{2}\big[(k-1)+kA\big]+\frac{L_b}{2}W .
\]
This estimate is conditional on the actual sum representation and planar closed generator throughout the path. It compares complete material annuli, not a hypothetical cap or a general deformation of a translation surface.

Indeed \(k^{-2}I_0\le I_t\le k^2I_0\). For \(f_t(u,s)=p_t(u)\cdot w_t(s)/|p_t(u)|\), the mixed bilinear-form bound and the first speed ratio give
\[
 |f_t-f_0|\le [k\eta+(k-1)]|w_0(s)|=D_*|w_0(s)|.
\]
Taking the full maximum over the closed curve at \(s_*\) bounds the change in the projection norm \(d_t\) by \(D_*|w_0(s_*)|\). Align the moving plane and the moving nonzero projection with their initial directions. The first horizontal coordinate of \(\widehat p_t=p_t/|p_t|\), equal to \(f_t/d_t\), changes by at most \(d\). The square of its second coordinate changes by at most \(2d\). Without a sign change this bounds the second-coordinate difference by \(\sqrt{2d}\). If the sign changes, pass through zero at a time \(\tau\). The initial absolute second component is then at most \(\sqrt{2d}\), and the final one at most \(2\sqrt d\). Thus \(|\widehat p_t-\widehat p_0|\le A\).

Choose two fixed labels where the time-zero tangent lines are orthogonal. Pair the two aligned unit tangents against \(w_t\) and use \(|w_t|\le k|w_0|\). It follows that the error in the horizontal projection of \(w_t\) is at most \(H|w_0|\). The vertical components have the same sign, since none can vanish at any time by immersion and planar closure. Subtract their squares using the speed bound and the horizontal projection bound. Division by the initial vertical magnitude gives an error at most \([\eta+(k+1)H]|w_0|/m\) for that component. Integrating from a fixed material base on the closed curve along its shorter original arc costs at most \(L_a/2\). Choose the original arclength midpoint as the base on the second generator, for a cost of at most \(L_b/2\). The two elementwise displacement bounds add after one translation matching the base point.

For comparison, Nassar, *Isometric deformations of surfaces of translation*, Mathematics and Mechanics of Complex Systems 12 (2024), gives bending formulas for open and piecewise smooth translation surfaces. The discussion following his Theorem 4 identifies sign choices which create creases and distinguishes preservation of closure from preservation of regularity. His general infinitesimal bending results concern a different condition from a finite path of regular translation surfaces with the original closed parametrization. [Author's preprint, Theorem 4 and discussion](https://arxiv.org/pdf/2310.08505) · [Publication](https://doi.org/10.2140/memocs.2024.12.1).

## Closed horizontal trajectories in a profile-affine T-surface

A different separation has the form \(Y_t(u,v)=(\gamma_t(u)+f(v)\xi_t(u),z_t(v))\), with a **fixed**, nonconstant \(C^1\) profile argument \(f\) and fixed material coordinates. Here both horizontal vectors are periodic in \(u\); for one profile station the trajectory is a simple regular plane curve at every time. Absorb its constant \(f(v_*)\xi_t\) into \(\gamma_t\), so \(\gamma_t\) denotes that curve and \(f(v_*)=0\). Assume the complete three first-form coefficients agree. Then \(|\xi_t(u)|^2\) is fixed at every material \(u\). In particular the additive squared-length parameter of the standard smooth T-surface deformation cannot vary on this complete closed-trajectory annulus. If \(\xi_t\) is nowhere zero at one time, the complete motion in this representation is rigid.

To see this, the three coefficients are
\[
  |\gamma'+f\xi'|^2,\qquad f'(\gamma'\cdot\xi+f\,\xi'\cdot\xi),
   \qquad f'^2|\xi|^2+z'^2 .
\]
On an open interval where \(f'\ne0\) compare polynomials in \(f\). This fixes \(|\gamma'|,|\xi'|,\gamma'\cdot\xi'\), together with \(\gamma'\cdot\xi\) and \(\xi'\cdot\xi\). The third coefficient implies \(|\xi_t(u)|^2=|\xi_*(u)|^2+c(t)\). Choose the base time \(*\) at the minimum of the additive shift, so \(c\ge0\). At any time where \(c>0\), the nonzero vector \(\xi_t\) is transverse to \(\gamma_t'\), since \(|\gamma_t'\cdot\xi_t|\le |\gamma_t'||\xi_*|<|\gamma_t'||\xi_t|\). Thus its angle winds the same nonzero number of times as the tangent of the simple closed curve \(\gamma_t\).

If \(c\) varies, a connected time component of \(c>0\) adjoining the zero set has an interval of positive values in its image (take, for example, the component of a point where the global maximum is attained). For each \(u\) with \(\xi_*'(u)\ne0\), the sign \(\epsilon(u)\) of \(\det(\xi_t,\xi_t')\) is constant on that component because its square is \(\det(\xi_*,\xi_*')^2+c|\xi_*'|^2>0\). Where the derivative is zero the integrand below vanishes. Hence the unwrapped angle change is the same function of \(c\) at all these times,
\[
 W(c)=\int
 \epsilon(u)\frac{\sqrt{\det(\xi_*,\xi_*')^2+c|\xi_*'|^2}}
 {|\xi_*|^2+c}\,du .
\]
It must be \(2\pi\) or \(-2\pi\). On the other hand \(W\) is real analytic on all \(c>0\): near \(c_0>0\), the numerator factors into its value there times a square root of \(1+(c-c_0)|\xi_*'|^2/(\det^2+c_0|\xi_*'|^2)\), with the ratio bounded by \(1/c_0\) wherever the derivative is nonzero. The denominator has the same uniform analytic neighborhood and the integrable majorant is a constant times \(|\xi_*'|\). As \(c\to\infty\), the pointwise absolute integrand is at most \(|\xi_*'|/\sqrt c\). This contradicts constancy of \(W^2=4\pi^2\) on a real interval. Thus \(c\) is identically zero.

If \(|\xi_*|>0\) everywhere, the magnitudes of \(\partial_u\arg\xi_t=\det(\xi_t,\xi_t')/|\xi_t|^2\) are now fixed pointwise. Continuity in time fixes the signs at every nonzero value. One horizontal rotation aligns \(\xi_t\) with \(\xi_*\) everywhere. Fixed \(\gamma_t'\cdot\xi_*\), fixed \(|\gamma_t'|\), and continuity fix the remaining signed component of each \(\gamma_t'\); integration leaves a translation. The remaining metric coefficient fixes \(z_t'^2\) at every profile label, and continuity fixes its sign wherever it is nonzero. A vertical translation suffices. No corresponding assertion of full rigidity is made here for an everywhere-prescribed \(\xi_*\) with zero intervals. A vertical strip is one reason the nonvanishing hypothesis matters.

The older [literature note, §§3.2–3.3](../notes/literature-20261114.md) treats two planar closed translation generators in a specified scalar family and the obstruction in the closed **profile** variable of the standard T-family. The calculation above concerns a simple closed **trajectory** with open profile. The local standard equations are in Izmestiev, Rasoulzadeh and Tervooren, *Isometric deformations of discrete and smooth T-surfaces*, Theorem 5.7. [Authors' full text](https://arxiv.org/html/2302.08925v1#S5.SS4).
