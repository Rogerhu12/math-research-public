# A focal arc cannot carry the required second-derivative pressure

**Proved.** Take the joint records, strict observation margins and two-sign separation of the [zero-length theorem](./R940-zero-length-contact-sets-including-distant-double-normals-do-not-hold-the-floor.md). The following new conditions for each individual limiting record suffice for $e_*=0$. They allow whole curves of curvature contacts, including closed ones, and arbitrary spatial curvature oscillations of the approximants.

* The limiting image $S$ is $C^2$ near the contact set $A$.
* The set $J$ of endpoints of **nonzero** tight chords has $\mathcal H^1(J)=0$.
* Apart from a set of zero $\mathcal H^1$ measure, each point of $A$ has an open neighborhood in which $A$ is contained in a regular embedded $C^2$ arc in space. At the point the curvature vector of the unit-speed arc has nonzero component normal to $S$. It suffices that this last condition hold almost everywhere on the part of the arc in $A$.

* There is no open subarc contained in $A$ on which both principal curvatures are simultaneously at opposite bounds, $+1/R$ and $-1/R$. Isolated or even nowhere dense simultaneous saturations are allowed.

There is no requirement that an entire such arc be a subset of $A$, or that the limiting curvatures realize the prices recorded from the individual surfaces. In particular unmarked convergence in $C^2$ is not a hypothesis. If parametrizations have $C^1$ compactness to immersions, the two-sign condition again follows automatically.

## Contact functional and a projection observation

Suppose the ambient strict tests (1) in the zero-length theorem fail for some limiting record. Every nonzero tight chord is antipodal by exactly its short arc argument, since that argument produces a full arc of **nonzero** tight chords. Thus we have (2) there, which we write as
$$
   2\int DV:dT +\int \left[-n\cdot DV n+2u\cdot DV u-Rn\cdot D^2V[u,u]\right]dF
                  +\int V\cdot d\lambda=0.                           \tag{1}
$$
Here $T$ is the symmetric tangential matrix measure obtained by weighting lower tests in $A$ positively and all upper tests negatively by $w\otimes w$, $F$ is a positive measure on the oriented diagonal tight data, and $\lambda$ is the vector measure of double-normal forces supported in $J$. The latter is a finite measure since the price uses chords of length $2R$. The identity extends to compactly supported $C^2$ fields by approximation.

We use a one-dimensional observation twice. If a smooth scalar test $f$ on the line satisfies the identity
$$
       \int f''\,dM_2+\int f'\,dM_1+\int f\,dM_0=0
$$
for all such compactly supported tests, with the $M_i$ locally finite signed measures, then $M_2$ has a locally bounded-variation density. Indeed the distributional derivative of $M_2$ equals $M_1$ minus a primitive of $M_0$ plus a constant. The primitive is a locally integrable cumulative function, so the derivative is a measure. Integrate once more to get the assertion, including the possible constant density. If $M_2=0$, the same conclusion holds for $M_1$ by one integration.

Apply this to $V(x)=\rho(x)v f(e\cdot x)$ for a smooth compactly supported scalar $\rho$, constant vector $v$ and unit $e$. The coefficient measure of $f''$ is the projection onto the line of
$$
                   -R\,\rho(x)(v\cdot n)(e\cdot u)^2\,dF .
$$
All other coefficients are projections of finite measures. On every Borel set $Z$ of zero length in space the vector-valued tensor measure
$$
               \mathcal F=\int n\otimes u\otimes u\,dF
$$
(where the integral denotes pushforward to the position) vanishes. Indeed enclose $e\cdot Z$ in a Borel null set on the line. The projected measure is zero there for **every** $\rho$, so the underlying scalar contraction vanishes as a measure on the inverse image. Restrict to $Z$ and polarize. Likewise once $F=0$, $T$ vanishes on all zero-length sets by applying the first-derivative version to $v\cdot T e$.

## The second-order term sees genuine focal directions

Locally choose a signed distance $\phi$ to $S$, normal $N=\nabla\phi$, and write $\mathrm{II}_n[u,u]$ for the component along $n$ of the acceleration of a surface curve of velocity $u$. For $n=N$ this is $-D^2\phi[u,u]$. The bound is $|\mathrm{II}_n[u,u]|\le 1/R$ by the ball condition. Use the field $V=\rho\phi v$ in (1) in the chart. Its tangential contraction with $T$ vanishes, as does its force term, and the remaining identity is
$$
                \int \rho(v\cdot N)(-1+R\,\mathrm{II}_n[u,u])\,dF=0 .
$$
This works with both signs of $n$ since $n=\pm N$. Choose $\rho\ge0$ and $v\cdot N>0$ locally. It follows that
$$
                        R\,\mathrm{II}_n[u,u]=1\qquad F\text{-a.e.}    \tag{2}
$$
In particular the two possible signs cannot hide positive mass by cancellation of $\mathcal F$ on a zero-length set. Contract $\mathcal F$ with the vector-valued second fundamental form of $S$ to obtain the base measure of $F$ divided by $R$. Hence $F$ has no mass over the exceptional zero-length set.

On a regular arc patch, let $t$ be the unit tangent of the arc, and choose two $C^2$ defining functions $\psi_1,\psi_2$ with independent gradients annihilating $t$ along it. For example write the arc as a graph over one coordinate. Test with $V=\rho\psi_i\psi_j v$ supported in the patch. Value and first derivatives vanish on the arc but the $T$ term may include upper tests **off** that arc. To eliminate those tests first multiply by a smooth cutoff of $(\psi_1^2+\psi_2^2)/\epsilon^2$, one near zero and zero above one. The first derivatives are now $O(\epsilon)$ uniformly and the second jet on the arc is unchanged. Passing to the limit proves
$$
            \int \rho\,(v\cdot n)(D\psi_i u)(D\psi_j u)\,dF=0 .
$$
To see that the direction itself must be tangent, one must also exclude cancellation between opposite signed curvatures in different directions. At each base point satisfying (2), the possible directions are unit vectors in the eigenspaces of the shape operator for $+1/R$ and $-1/R$ in the frame $N$. In the case of a saddle with **both** eigenspaces present, the preceding transverse condition alone may permit cancellation.

## No surviving interval

First work off the closed simultaneous-saturation set. Near each support point there only one sign can realize (2). Choose $v$ with $v\cdot n>0$ for this sign and use the preceding transverse observations with $i=j$. This proves $u=\pm t$ on the support there. Thus any open subarc of that support would be contained in $S$ with unit tangent a principal direction of signed curvature $1/R$ for a continuous choice of normal $n$. Along this arc the derivative in arclength of $x+Rn$ vanishes by the Weingarten equation. All these sites therefore share one tangent ball, giving a full arc of distinct tight chords in the limiting record by the same approximation argument as in the zero-length theorem. This would contradict the hypothesis on $J$.

Here is why excluding intervals suffices. If there is any mass over an open arc patch, localize in a smaller patch on which $x\mapsto e\cdot x$ on the arc is one-to-one with nonvanishing derivative, for all $e$ in a fixed open set of directions. For some such $e$, some $v$ and some smooth cutoff $\rho$ there, the projection of $\rho(v\cdot n)(e\cdot u)^2\,dF$ is nonzero. Otherwise its integral would vanish for all these choices, so by polynomial dependence on $e$ the entire tensor $\mathcal F$ would vanish in this patch, contradicting (2). This projection has a bounded-variation density by the one-dimensional observation. A nonzero such density on a line interval is bounded away from zero on some smaller interval up to a null set. Indeed take a continuity point of a bounded-variation representative with nonzero value, using the at most countable set of discontinuities. The projection of the compact localized support therefore contains that interval. Its inverse along the arc is a whole subarc of the base support. Since simultaneous saturation contains no whole such subarc, a smaller open subarc avoids simultaneous saturation, which has just been ruled out. This proves $F=0$, using a countable cover of the regular patches and the zero-length conclusion elsewhere.

## Tangential stress and the distant contacts

We have $2\int DV:dT+\int V\cdot d\lambda=0$ and $T$ gives no mass to zero-length sets. In a regular arc patch the restriction of $T$ to the arc must have the form $t\otimes t$ times a signed measure. To see this, use $V=\rho\psi_i v$ with the same shrinking cutoffs. Its derivative is bounded, has the prescribed value on the arc, and vanishes eventually at every fixed point off the arc. The force term tends to zero. Hence the restriction annihilates both transverse covectors. Symmetry proves the asserted form.

In a $C^2$ surface patch now test with $V=\rho N$. The identity only uses first derivatives and extends to $C^1$ fields. This gives an equality of measures between the contraction of $T$ with the second fundamental form (times two up to sign) and the normal force, the latter supported on $J$. The former has no mass on $J$. Thus both measures vanish. Along the arc in $A$ its normal curvature in direction $t$ is nonzero almost everywhere by hypothesis. More explicitly at accumulation points of the intersection of the arc with $S$, the signed distance on the arc has vanishing first and second derivatives by Taylor expansion, so the normal acceleration is the second fundamental form in this direction. Isolated intersection points have zero length. Consequently $T|_A=0$.

The normal force is zero as a vector measure since it is normal, and its test against $x$ gives zero total mass of the positive chord measure. As in the zero-length theorem, separation of the two signs eliminates both original stresses over $A$ from $T|_A=0$, and dilation eliminates the remaining upper one. This contradiction proves existence of the strict fields for each record, hence the claimed zero infimum by the localized decrease theorem. The argument does not establish any of these record hypotheses for near-optimal whole movies.
