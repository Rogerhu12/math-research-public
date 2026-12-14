# One material tensor for the 72-control sphere motion with a sharp two-pose test

## A bound independent of the chosen material tensor

**Proved by interval arithmetic.** On the motion defined below, every single comparison metric $h$ has maximum relative spectral error strictly greater than $85.55060026$ ppm. The obstruction already occurs on the original affine portions after moving both sides. It does not cover other physical displacements. In particular, a further reduction below this bound requires moving the trajectory or changing the time-dependent material labels.

### Physical motion

Start from [the 123-term motion](./R940-a-free-initial-vertex-and-123-compact-terms-lower-the-whole-sphere-motion-below-95-ppm.md), before adding any further compact terms. This retains the old two local vertex adjustments as well as all 123 terms. On the first 71 links add one displacement $B_i$ per integer time $i=0,\ldots,71$, interpolated affinely in link time even on the old cubic links. On the remaining 71 links apply the same time reversal, angular exchange and Cartesian exchange as before.

Use the [joint position reader](../scripts/r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history.py) at 54e0599e41e6e5a74a55d5a7a3b9b3f1e8ead085. The [search notes](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#true-physical-changes-driven-by-two-or-four-directional-terms) give the native generating procedure. The target-84 pressure-position.npz comes from [run 49236943228](https://github.com/Rogerhu12/math-research-public/actions/runs/49236943228), archive 16728855060 SHA-256 fd0270f778a904527098588b0ea71d66420500c68560fa6c2c092a1bec2cf128. File SHA-256 53865509d978460e1aa3157223578a5bf4e32c9ac74d54e4cf15fc600991e668. Use the $72\times1629$ coefficient array as exact binary rationals in physical length units. Its little-endian binary64 row-major SHA-256 is 5742edf96c467243e48ad22786568a65dfe4137ba98737eddf85e900aca0c049.

The first 1626 coefficients of each row use the cubic tensor product position basis at 20 equal angular intervals in the octant. Its radial knots are the old mesh entries numbered
$$
 0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102.
$$
The reflected control extensions in the pinned operators impose even horizontal and odd vertical parity at the waist, and the two coordinate mirror conditions on the sides. The last three radial control rows vanish, so the field is $O(\rho^3)$ in $\rho=1-v$ at the pole, with bounded angular derivatives through order two and the corresponding powers lost under radial differentiation. This gives a vanishing Cartesian two-jet at the pole.

The final three coefficients $(a,b,c)$ add only a vertical field. With $L$ the original meridian length parameter, form
$$
 a\,I(S)+(b+c\cos(2\phi))\,I\big(S L^2\rho^2/2\big),\qquad
 S=10u^3-15u^4+6u^5,\quad u=\max(0,\min(1,(v-.58)/.33)).
$$
Here $I$ is the quintic interpolant on every old mesh span with endpoint values, first derivatives and second derivatives prescribed by its argument. This specifies the exact transition used for the proofs. In a neighborhood of the pole this field is exactly a Cartesian quadratic plus a constant. At $i=71$ the horizontal arrays are each other's angular reversals, the vertical array is symmetric, and $c=0$, checked on the exact coefficient values. Thus the new family is continuous in spatial $C^2$ through all joins and both poles.

### Two exact prices in one direction

Take
$$
 v=.2665+.0238\cdot7/9,\qquad 480\phi/\pi=96.25,\qquad
 w=\frac{\cos\alpha}{L}\partial_v+\frac{\sin\alpha}{C}\partial_\phi,\quad
 \alpha=1824\pi/2048 ,
$$
with $C$ the constant angular scale in the pinned reader. In the coordinate units before the final common spatial scale, the [point check](../scripts/r940_a_positive_matching_of_true_directional_prices_on_the_72_control_motion.py) at 5fdaefb899dbc309556213d19c2711705d8472fc gives the following strict enclosures. It uses radial Bernstein evaluation, polynomial angular enclosures and the old and new position derivatives themselves. The direction search is outside the proof.

| Link time | Squared length in direction $w$ |
|---|---|
| $140$ | $1.26050012884332144 < A < 1.26050012884332145$ |
| $3.5$ | $1.26028447420739930 < B < 1.26028447420739931$ |

At time 140 the label is angularly reflected and the mixed component of the Gram matrix changes sign. The same global scale multiplies both lengths. Any common metric with maximum relative tolerance $\epsilon$ gives $A/(1+\epsilon)\le B/(1-\epsilon)$ for $\epsilon<1$. Hence
$$
 10^6\epsilon\ \ge\ 10^6\frac{A-B}{A+B}>85.55060026.
$$
The calculation is [run 49243532891](https://github.com/Rogerhu12/math-research-public/actions/runs/49243532891), job 151495629987. No optimality assumption on the witness or on the metric enters this bound.