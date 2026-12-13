# The outermost pole eliminates rational frame motions in every genus

**Proved.** The [simple-pole rigidity theorem for spheres](./R940-no-motion-of-a-closed-sphere-with-simple-moving-poles-in-the-material-frame.md) holds on **every connected closed surface**. It even suffices that the finite nonreal simple poles be locally labeled under the hypotheses there. In particular, products of spatially varying rotations from affine quaternion factors with everywhere simple distinct norm roots cannot give an exact nonrigid motion on the torus either. This argument uses the period of real material positions to avoid any assumption on the homology of the forced geodesics.

Pass if necessary to a connected compact oriented finite cover with all poles labeled, by using the orientation cover and the covering of orderings of the finite pole list. Both the differential and the positions pull back. The proof in the linked result through equation (3) is valid on this cover. In particular, at **every** point where a pole has nonzero differential it gives a closed unit-speed material curve $\gamma$ with the following properties. On the curve that pole has a constant value $\lambda_*$. The tangent $T$ in the reference immersion annihilates its matrix residue. The holomorphic continuation of $R(t)T$ through that pole has integral with a fixed nonzero component, equal up to sign to the whole length of $\gamma$.

Suppose some poles vary. Choose a real linear functional $\ell$ on $\mathbb C$ of unit norm which is nonconstant on the image of every varying pole. One can avoid a finite number of directions by choosing a pair of distinct values for each. Let
$$
  H=\max_{j\ \mathrm{varying},p}\ell(\lambda_j(p)),\qquad
  d=\min_{i\ne j,p}|\lambda_i(p)-\lambda_j(p)|>0.
$$
A single pole, if present, can use any $d>0$ in the absence of other poles. For a varying pole attaining $H$, choose a point where $\ell(\lambda_j)>H-d/2$ and $d(\ell\circ\lambda_j)\ne0$. Such points exist arbitrarily close in value to the maximum. For example follow a smooth path from a maximizing point to a lower one until the first drop by an arbitrarily small positive amount, and use the mean value theorem. Apply the curve construction there.

Now consider the function
$$
                      I(t)=\int_\gamma R(t)T\,ds .
$$
It is holomorphic on the complement of the union of the images of the **other** poles along this one curve. Indeed the named pole has canceled identically on the tangent, and on each compact subset of this complement all remaining denominators are bounded away from zero. On the original real interval $I=0$ since it is the period of actual positions. All real numbers and a neighborhood of infinity in the finite plane lie in one component of this complement, since the pole set is compact and disjoint from the real axis.

The value $\lambda_*$ also belongs to that component. Take the ray from $\lambda_*$ in the unit direction of increasing $\ell$. For the first $d/2$ of its length it cannot hit another pole by separation **on the curve**, since the named pole is constant there. Beyond this length its $\ell$ value exceeds $H$, so it misses every varying pole. Any of the finitely many constant poles on this remaining ray can be avoided by small detours inside $\ell>H$. Thus $I(\lambda_*)=0$ by the holomorphic identity theorem, contradicting the nonzero component. In particular a possible obstruction to continuation from loops traced by other pole values can always be avoided by selecting the leaf near a supporting line of the varying pole images.

All poles are therefore fixed. The finite-position theorem applies as in the sphere proof, and rigidity on the cover implies rigidity on the original surface by surjectivity. The conclusion does not require a bound on the genus or a lower bound for the reach. The uniform pole separation here is a consequence of absence of collisions for the given family on a compact surface. No such separation across different candidate families has been assumed.