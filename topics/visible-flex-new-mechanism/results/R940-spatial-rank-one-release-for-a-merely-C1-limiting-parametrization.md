# Rank-one release in spatial coordinates for a merely C¹ limiting parametrization

**Proved.** The [rank-one release lemma](./R940-releasing-every-equilibrium-by-rank-one-additions-off-the-mirrors.md) holds for a $C^1$ embedding $X$ with a continuous positive comparison tensor, with or without the coordinate mirrors stated there. Moreover one may use a smooth compactly supported **spatial** vector field $W$ and finite smooth compactly supported spatial amplitudes $b_i$, with linear spatial phases $\phi_i$. On the unit signed peak slots the strict inequality now reads
$$
    \sigma\left[2w\cdot DW(X(p))w+
       \sum_i b_i(X(p))^2\,d\phi_i(w)^2\right]\le-\delta,
              \qquad w=dX_p(v).                                       \tag{1}
$$
The amplitudes may be required to meet the image only on any prescribed open neighborhood of the two-sign set, away from repeated eigenvalues and all fixed mirrors. The corresponding compact support conditions in (1) persist for sufficiently close $C^1$ parametrizations with a common margin. Orbit copies may be taken disjoint within each orbit. This statement needs no bound on derivatives of the metric error.

## Reduction by separation

As in the previous proof, if there is no such finite choice there is a positive measure of mass one on signed extremal slots, invariant under the given group. The displacement part gives the equilibrium equations for arbitrary $C^1$ tests on the material surface. Indeed a $C^1$ vector field along a $C^1$ embedded compact surface extends locally to space by graph projection, then globally by a smooth partition of unity and cutoff. Smooth approximation in $C^1$ gives all these tests. For the squared terms, use small world balls whose intersection with the image lies inside simple patches and whose mirror copies are disjoint. The countable dense family of ambient linear covectors suffices: on the two independent spatial tangent directions at any point we can prescribe both values arbitrarily. Positivity against all squared bumps detects nonnegative measures also on the image, by continuity of the inverse and localization. Thus in a neighborhood of each double contact the negative mass is supported on the fixed circles of the mirrors, as before.

The remaining issue is the equilibrium near the mirrors. We give a proof without any differentiation of the eigenlines or change to their flow coordinates.

## A transverse component cannot charge the wall

Take an exposed farthest support point as in the release lemma. It has both signs available. In a sufficiently small material chart about it take continuous sections $Z,T$ of the two simple lines, normalized by $|dX(Z)|=|dX(T)|=1$. Write $U=dX(Z)$ and $V=dX(T)$. Absorb the positive speed factors in the unsigned measures $\mu,\nu$ to obtain
$$
              \operatorname{div}(UZ\mu)=\operatorname{div}(VT\nu).     \tag{2}
$$
The divergence here is the distribution tested with coordinate derivatives. The negative measure $\nu$ is supported on the mirrors in this chart.

At a mirror $\{y=0\}$ the two lines are tangent and transverse in one of the two orders. Test (2) by $y\chi(y/\epsilon)B(x,y)$, where $\chi$ is a compactly supported smooth cutoff equal to one at zero and $B$ is any compactly supported smooth vector field. The gradients are bounded, vanish eventually at each point off the mirror, and on the mirror the only derivative is the prescribed normal-coordinate derivative. Hence on the mirror as measures
$$
                  U\,dy(Z)\mu=V\,dy(T)\nu .
$$
Orthogonality shows that the transverse slot gives no mass to that mirror. Locally the choice of tangent slot is constant on each fixed circle by simplicity. There are at most two such circles through the chosen point, meeting transversely if there are two, and all others can be avoided by shrinking. Thus either $\nu=0$ locally or it is carried by just one mirror along which $T$ is tangent. The same conclusion without mirrors follows immediately from the reduction.

## No residual force across a mirror carrying the negative slot

In the remaining case let $n$ be a fixed unit normal to the spatial mirror plane, using the material coordinate $y$ above. Along this mirror $V\cdot n=0$ and $U$ is parallel to $n$. Dotting (2) into $n$ gives
$$
                 \operatorname{div}((U\cdot n)Z\mu)=0 .                 \tag{3}
$$
The flux is uniformly transverse in a smaller rectangle: $(U\cdot n)dy(Z)$ has fixed sign and is bounded away from zero. Consequently on any compact subrectangle $B$ we have
$$
                    \mu(B\cap\{|y|<s\})\le C_B s .                    \tag{4}
$$
Indeed multiply the $y$ component of this flux by a nonnegative smooth $x$ cutoff equal to one over the desired interval and project to $y$. Its derivative is a measure by (3), using the derivative of the $x$ cutoff on the other component. Its locally bounded variation density is bounded on smaller intervals, giving (4).

Project (2) into the spatial mirror plane. Off the fixed circle the left flux $U^\parallel Z\mu$ is divergence free. For any smooth test, multiply it by a cutoff which vanishes on $|y|<s$ and equals one for $|y|>2s$. In passing to the limit the derivative on the cutoff costs at most
$$
                  C s^{-1}\mu(B\cap\{|y|\le 2s\})
                         \sup_{B\cap\{|y|\le 2s\}}|U^\parallel|=o(1)
$$
by (4) and continuity. Hence also this planar projection is divergence free throughout the smaller rectangle. Together with (3), both sides of (2) vanish separately. This contradicts the two separate positive radial tests at the farthest point, exactly as in the release lemma.

This proves the spatial cone statement. All strict support and gap assertions for a fixed finite list extend to $C^1$ neighborhoods by compactness, with an arbitrarily small narrowing of the signed test band. This permits uniform spatial constructions at limiting poses even when material second derivatives have no compactness.
