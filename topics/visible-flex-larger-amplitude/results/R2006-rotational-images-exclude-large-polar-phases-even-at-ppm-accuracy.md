# R2006. A thick surface of revolution admits no large approximate polar phase, and a marking theorem without mirror planes

**Proved.** Let a $C^2$ embedded material sphere $X$ have diameter $D$ and reach at least $.1D$. Let
$$
        g=ds^2+f(s)^2dq^2,\quad 0\le s\le L,\quad q\bmod 2\pi
$$
be a regular metric with its material polar action $\Phi_t(s,q)=(s,q+t)$, and assume
$$
      (1-\epsilon)g\le X^*e\le(1+\epsilon)g,\qquad
                     0\le\epsilon\le2\cdot10^{-6}.
$$
If the **image** is invariant under all spatial rotations about the normal line at the first pole, a single choice of sign gives
$$
   \sup_{t,p}|X(\Phi_t p)-R_{\pm t} X(p)|<.05D .
$$
Here $R$ is rotation about that line. There is no hypothesis that the two material poles are the two spatial tips or that material rings are horizontal. Even a priori bounds on derivatives of the metric discrepancy are unnecessary.

Consequently any strictly thick numerical polar design with a strict one-fifth material margin, a strict ppm spectral margin and the regularity specified below can be marked to change its image **without any mirror plane** and without losing these three margins. This includes alternating-height designs if they pass the marginal tests. The statement does not assume that one of the new designs already passes.

## Bounding the true meridian

Normalize $D=1$, scaling lengths in $g$ accordingly. A plane containing the rotation axis cuts the surface in the doubled generating arc. Indeed, away from the axis the angular direction gives transversality to a meridian half-plane, and at a fixed point the invariant tangent plane is perpendicular to the axis. In particular fixed points are isolated, and the orbit space is a compact connected one-manifold with nonempty boundary. It is an interval with one end at $X(0)$. The full section is a regular simple closed curve. Write $(\rho(a),z(a))$ for the unit-speed generating arc of length $M$, measured from that end. Surface distance from that tip equals $a$ by projection onto the profile and by the true meridians. Each latitude has diameter $2\rho$, so $\rho\le1/2$.

The plane section has a one-to-one open normal tube of radius $.1$. Its plane normals are also surface normals, including at the tips, so the claim follows from surface reach. Integrating $1-h\kappa$ over the plane normal strip yields area $4(.1)M$. Its two coordinate widths are at most $1.2$. Thus $M\le3.6$. This avoids any assumption on monotonicity of the height or on the number of necks.

The material distance from its first pole is exactly $s$. Comparing the two lengths gives
$$
 \sqrt{1-\epsilon}\,s\le a(X(s,q))\le\sqrt{1+\epsilon}\,s,\qquad
          L<3.61,\qquad |a(X(s,q))-s|<\delta=8\cdot10^{-6}.
$$
In particular $|L-M|<\delta$ by maxima. Continue the profile constantly at its last tip for $s>M$. It is still 1-Lipschitz.

## Uniform phase control from narrow annuli

If $\rho(s)<.022$, all points on this material circle have spatial radius at most $.022+\delta$, with height range at most $2\delta$. Either sign gives discrepancy less than $.045$ for any angle. Otherwise take $h=.0015$ and $J=[s-h,s+h]$. This interval enlarged by $\delta$ on either side lies in both arclength domains, since $\rho$ vanishes at the tips and has Lipschitz constant one.

The area of the material strip in the true surface is at least $(1-\epsilon)2\pi\int_J f$ and at most the area swept by the true profile on the enlarged interval. Hence for some $\sigma\in J$, writing $b=\rho(\sigma)$,
$$
 f(\sigma)\le\frac{1+\delta/h}{1-\epsilon}(b+2h+\delta),\qquad
                      .0205\le b\le .5 .
$$
For example take a minimizer of $f$ in $J$ and compare the profile radius throughout the enlarged interval with that at the minimizer. Every such material circle separates the two tips. The first tip lies on its inner side and the second has material distance at least $M-\delta$. Thus the true azimuth restricted to this circle has degree one up to a single sign common to all the selected circles. Reverse the azimuth coordinate once if necessary. For a lift $\phi$,
$$
 \phi(q+2\pi)=\phi(q)+2\pi,\qquad
 \phi'\le\frac{\sqrt{1+\epsilon} f(\sigma)}{b-\delta}\le
             \frac{1.0054(b+2h+\delta)}{b-\delta}=:U .
$$
The last estimate follows by substitution of the displayed constants. It does not require monotonicity. For $0\le t\le2\pi$, integrating the upper estimate over the arc and over its complement yields
$$
             |\phi(q+t)-\phi(q)-t|\le 2\pi(U-1).
$$
At this material radius the position differs by at most $\delta$ from the profile point at $a=\sigma$ with the same azimuth. The spatial phase discrepancy is therefore at most $2\delta+2\pi b(U-1)$. In fact
$$
 b(U-1)=\frac b{b-\delta}\big(.0054b+1.0054(2h+\delta)+\delta\big)<.006 .
$$
Going back to the original $s$ costs at most $2h\sqrt{1+\epsilon}$ by the two material meridians. The sum is less than $.05$. Both estimates are uniform, and the spatial registration is independent of $s,q$.

## Marking a large polar design without reflection or weighted support

Suppose $X$ is $C^{2,1}$ in regular material charts, with a smooth polar action in those charts. Require strict reach $>.1D$, strict uniform spectral error $<10^{-6}$ and an unmarked phase displacement $>.2D$ in the full Euclidean quotient on some compact phase interval starting at zero. The arclength form above can also be obtained by taking radial arclength on the two regular radial charts. A material reparametrization commuting with angular translation does not change the test.

Put $p=X(0)$, let $n$ be the actual unit normal at $p$, and use the axis $p+\mathbb R n$. **For some fixed $\eta>0$ the subgroup of rotations and transverse reflections about this axis preserving the part of $X$ outside the open ball $B(p,\eta)$ is finite.** Otherwise along a sequence $\eta\downarrow0$ these closed subgroups of $O(2)$ are infinite, hence each contains all rotations. Their invariant parts exhaust the punctured sphere, giving full rotational invariance and contradicting the first theorem. The group can only become smaller if we retain additional concentric shells of the original surface.

Apply the two-site construction of [R1994](R1994-positive-image-change-on-the-larger-certified-resonant-sphere.md) in a smooth equivariant Cartesian polar chart about this pole, with axial direction $n$ and transverse projection to $n^\perp$. Place every change and its image strictly inside $B(p,\eta)$. The height is zero to first order there after subtracting its tangent plane. The old principal curvatures are bounded in absolute value by some $k_0<10/D$. Choose $k_0<k<10/D$. The same logarithmic cutoff estimate in the transverse graph, with $k$ in place of 3.64, keeps the entire new curvature strictly below $k$, allowing room for the two sites. The changes can be made arbitrarily small in $C^1$, uniformly in time after unshifting the material. The reference is $g+db\otimes db$ and the only extra error before this reference correction is the unmarked height transition, arbitrarily small in the spectral norm.

For clarity, the global reach step does not require a supplied support matrix. Choose $.1D<R<\min(1/k,\operatorname{reach} X)$. If reach $R$ fails along a sequence of increasingly small edits and some phases, there are distinct surface points $P_i,Q_i$ with
$$
        |Q_i-P_i|^2<2R\,|n_i(P_i)\cdot(Q_i-P_i)|.
$$
Indeed two nearest points at a smaller distance give this directly. The edited maps are embeddings for all sufficiently small edits by compactness and uniform $C^1$ convergence to the embedding after unshifting. If the limiting labels are distinct this contradicts the original reach, which exceeds $R$. Otherwise use graphs over a fixed small disk in the common limiting tangent plane. Such a disk and arbitrarily small uniform slope follow by $C^1$ convergence. A slope bound $\mu$ gives graph Hessian norm at most $k(1+\mu^2)^{3/2}$ by the second form. Choose this less than $1/R$ and use Taylor's inequality on the projected segment. This contradicts the strict chord inequality as well. Thus for small enough edits all phases retain reach at least $R$, more than one tenth of the new initial diameter.

As in R1994 the exponents $2/3,3/4$ distinguish the two sites even under reflections. Any congruence fixes $p$ and its exterior normal, so belongs to the finite subgroup above. The second site moves through infinitely many transverse positions since the transverse chart is injective. Therefore the new image displacement is positive. The change of any material registration error is bounded by twice the uniform position change, even after taking an infimum and a supremum. The same bound applies to the initial diameter. This proves persistence of the strict material margin.

One fixed choice gives the entire numerical movie. This theorem transfers strict finite tolerances and geometric margins. It provides no way to take the size of the edit to zero when claiming refinement of a **fixed** input, and supplies no exact metric solution on the transition annulus.
