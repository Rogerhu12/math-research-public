# An actual tube increase with exact lengths on any finite list of genuine contact arcs

**Proved.** Take the [single analytic large-motion input without contact cycles](./R940-an-analytic-large-motion-input-has-no-contact-cycle-of-any-length-at-any-radius.md). Work at any one $C^{1,1}$ exact pose with the fixed metric, reach at least $0<r\le R_1$, and no antipodal contacts. List the closed contact arcs $I_i$ of both signs. For every finite selection of these arcs there are actual ambient deformations raising the guaranteed radius to $r+h$ for all small $h>0$, with **exact preservation of the lengths of all selected material arcs**, even when they have common endpoints. For any fixed finite $p\ge1$, the integrated position and first Gram variation prices and the uniform tangential position price per unit step can simultaneously be made arbitrarily small. One may also prescribe arbitrary first derivatives of the finitely many selected lengths.

In fact with $E(V)=\operatorname{sym}D_{\rm tan}V$, $v$ the arc tangent and
$$
                 D_i(V)=\int_{I_i} E(V)[v,v]\,ds ,
$$
the full sequence of derivatives is dense in $c_0$ at arbitrarily small stated prices among fields with $L(V)>1/r$ on every signed focal and actual tight record. Here and below the lengths use fixed material paths after the deformation. We do not assert the paths remain circles.

In a different variation the field can be chosen with $E(V)>0$ on the entire surface at the same arbitrarily small prices, unless the graph contains a **doubly infinite** path. Even in that case it can have $E(V)>0$ on any fixed finite list of the closed arcs. These expansion claims are separate from the length prescriptions.

## Endpoint force balance

We use the [profile separation argument](./R940-the-sharp-pointwise-tube-release-profile-on-every-contact-arc-of-a-fixed-metric.md). In each separation the integrability requirements on $V,E(V)$ contribute only absolutely continuous loads and stresses. A bound on the continuous tangential component of $V$ can add any finite tangent vector measure to $\lambda$, leaving $N\cdot\lambda$ absolutely continuous. Thus the [stress trace formula](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md) gives on each open arc
$$
   T|_{I^\circ}=\tau\,v\otimes v\,ds,\qquad
   H|_{I^\circ}=-(\sigma/r)\tau\,ds.
$$
There is no point mass of $H$ anywhere since $T$ has no atoms and $H-N\cdot\lambda$ is dominated by $|T|_*/r$ (use the normal test in that proof). In angular coordinates $0<t<\ell_i$ the nonnegative pressure density of this arc satisfies
$$
           p_i''+p_i=-r\tau,\qquad p_i(0)=p_i(\ell_i)=0,             \tag{1}
$$
where $\tau$ on the right is the arclength density evaluated at $s=rt$. This is the [individual arc equation](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) with $ds=r\,dt$. We use the actual pressure on the arc, absorbing its center mass into the density. The atoms of its contribution to $H$ are $\sigma p_i'(0+)/r$ and $-\sigma p_i'(\ell_i-)/r$. Their magnitudes must agree with those on the next arc at a common endpoint, and must vanish at an unshared endpoint. Indeed only the two incident arcs can contribute atoms there by the signed finite measure decomposition, also in the presence of other accumulating arcs.

## All integrated length tests at once

The list is countable with lengths tending to zero if infinite, by [uniform finiteness](./R940-uniformly-finitely-many-long-contact-arcs-across-all-exact-poses-and-radii.md). In particular $D(V)\in c_0$. Include any open ball about an arbitrary target in this sequence space, together with the strict record and small-price requirements, in separation from the linear image. The dual of $c_0$ contributes an absolutely summable list of real coefficients $a_i$ to the tangent stress via the arclength integrals. Thus in (1) $\tau=a_i$ is **constant** on each arc. We obtain
$$
             p_i(t)=ra_i\left(\frac{\cos(t-\ell_i/2)}
                                            {\cos(\ell_i/2)}-1\right).
$$
It follows that $a_i\ge0$, and both endpoint magnitudes equal $a_i\tan(\ell_i/2)$. Hence this number is constant on a connected component of edges. A component with a free end has zero constant. A doubly infinite path also has zero constant since the lengths tend to zero and $(a_i)$ is summable. Cycles are excluded. Thus every $a_i$ is zero and every pressure vanishes, including any original pair pressure by preservation of total mass under the short-arc replacement. A functional with zero components on both the records and the lengths cannot separate, since the other open requirements contain zero. This proves density. The proof also allows the record threshold to be any fixed larger constant.

## Exact finite lengths on a real step

For a finite list the same separation with just those coordinates gives arbitrary approximation. The finite derivative map on smooth fields is onto: on a short interior part of one arc disjoint from the other selected closed arcs use a field with nonzero integral of its signed normal component, vanishing near the endpoints. Its length derivative is $-\sigma/r$ times that normal integral by the circle formula. Normalize the fields to give a right inverse. First approximate the prescribed derivatives with record threshold $2/r$ and half the allowed costs, then use this fixed right inverse to correct the small remaining discrepancies. The record threshold stays strictly above $1/r$ by choosing the approximation sufficiently accurate.

For this $V$ take the maps $\mathrm{id}+hV+\sum b_i Z_i$ using the right inverse fields $Z_i$. The lengths are smooth functions of these finitely many parameters by differentiating the nonvanishing speeds along the old arcs. The implicit function theorem sets them equal to their old values plus $h$ times the prescribed derivatives, with $b_i=O(h^2)$. The strict record test gives the tube gain as in the profile proof, unchanged by this quadratic correction. The first Gram variation is $2E(V)$ so taking the initial tolerances small gives the claimed costs.

## Expansion on the arc set or the whole surface

Instead of length tests require positive definite $E(V)$ on the chosen finite union of closed arcs, or on the whole surface. These are open conditions in the corresponding continuous tensor space. A separator now supplies a positive semidefinite matrix measure on that set in addition to the absolutely continuous stress. Thus $\tau\ge0$ on each arc, and vanishes outside the chosen list in the finite case. If $\tau$ is nonzero on an arc, the Dirichlet kernel in (1) gives strictly positive pressure in the interior and strictly positive magnitudes at **both** ends. Each end must continue to another such arc. A finite list cannot contain this support since there are no cycles. In the whole-surface case it must contain a doubly infinite path. Otherwise the pressure vanishes. The remaining requirements can be met by a sufficiently small positive dilation, ruling out separation with zero pressure. This proves the expansion statements.
