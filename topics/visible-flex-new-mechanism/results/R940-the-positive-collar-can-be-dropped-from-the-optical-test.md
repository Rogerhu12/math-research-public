# The positive collar can be dropped from the optical test

**Proved.** Keep the geometric, regularity and arithmetic assumptions of the [optical variation criterion](./R940-an-optical-variation-on-a-truncated-sphere-suffices-for-exact-image-change.md). Cut at the **outermost parabolic circles**, including those circles and retaining everything between them. Write $D$ for this closed region on the sphere. For one negative waist it consists of just the closed negative belt. For a longer chain keep the inner positive bridges and in the positive waist case keep the positive waist region too.

On $D$ consider single-valued smooth infinitesimal isometries up to the boundary, with the half turn and exchange symmetries. Denote the space of their optical vectors in $\mathbb R^d$ by $E_D$. Extend $D$ into the two outer positive ends using any fixed truncation as in the criterion, still leaving a fixed positive band past the new boundary and before the polar ellipse. Write $E_+$ for the corresponding space of optical vectors for infinitesimal isometries of this larger region. Then
$$
                                  E_D=E_+ .                              \tag{1}
$$
In particular full rank on $D$ gives all conclusions of the optical criterion. We claim equality of finite-dimensional images only. The given negative-side variation need not itself have a homogeneous continuation into the positive end.

## A positive-side distribution

The inclusion $E_+\subset E_D$ is immediate. Let $\alpha$ be a real covector zero on $E_+$. Use the unbordered geometric space $U$ and the $k$ independent cokernel tensors $J_i$ of the [positive collar result](./R940-a-positive-collar-detects-the-whole-unbordered-geometric-kernel-through-any-number-of-simple-turns.md) with supports **past** the chosen truncation. The map $\alpha L$ on the optical rows vanishes on $U$, since all these variations develop and restrict to the larger region.

For a smooth symmetric probe $h$ compactly supported anywhere between the final turn and the terminal ellipse, use its copies and solve the linear geometric problem with metric input
$$
                             h+\sum_i b_i J_i .                           \tag{2}
$$
Take the unique coefficients giving compatibility and allow any solution. Define $\Phi(h)$ to be $\alpha L$ of that solution. This is well defined by vanishing on $U$. On each compact subannulus it is a distribution of finite order, using half-turn averaging for arbitrary probes. In fact we can use the inverse with $k$ observations of the positive collar result. The geometric problem here is posed in the fixed reference charts. The requirement that *nonlinear* metric controls avoid moving extensions does not limit this linear test. To be explicit, the differentiated Gauss equation determines the change of the transverse entry algebraically using the nonzero angular entry, the two free variations and the curvature and metric changes. The latter involve at most two derivatives of $h$. The Codazzi equations then give two fixed sources in the signed first-order system with at most three derivatives of $h$ and smooth coefficients across the turn. These productions use the nonzero angular second entry, with no division by Gaussian curvature. A probe zero on the negative side and smooth through the turn has sources of the same support type. The order-zero forcing estimates of the [signed reduction](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md) and its positive and chain extensions therefore give a bound by a fixed finite smooth norm on the whole strip for probes supported up to the turn, zero on its negative side and supported away from the terminal curve. There are no direct changes of the boundary data in this estimate. One may use these same linear equations and estimate by passage from probes separated from the turn.

For a compact displacement supported inside this open positive part the strain gives a particular solution with $b_i=0$ and no optical change. Thus $\Phi$ annihilates these strains. It is a homogeneous stress there, perpendicular to the second form and divergence free, by testing normal and tangential displacements and averaging. Also $\Phi$ vanishes on every probe supported past the chosen truncation. Indeed (2) then vanishes on the entire retained larger region. The resulting solution develops to a single-valued displacement by the period calculation of the positive collar result. Its restriction is one of the variations defining $E_+$. Elliptic continuation of a homogeneous stress in the connected positive part now gives
$$
                                \Phi=0
$$
all the way up to the turn on its open positive side. No continuation for an inhomogeneous field across that circle has been used.

## Extending a displacement with possibly nonzero strain

Take any of the displacements on $D$. Extend it as an ordinary smooth vector field along the embedding into the two adjoining positive parts, cutting it off strictly before the terminal ellipses. For example, in a collar with positive transverse variable $s$ one can sum the boundary Taylor terms $s^j v_j(z)/j!$ times cutoffs equal to one near zero with successively decreasing supports. Choose the support of each term $j\ge1$ so its norms through order $j-1$ are at most $2^{-j}$, possible by the factor $s^j$ and rescaling the cutoff. The series is smooth with the prescribed jets. Average over the finite symmetries as necessary.

The full strain $h$ is smooth and flat on the last turns, since it vanishes on $D$. Cutting it off to zero within distance $\eta$ of those circles and to its original value beyond distance $2\eta$ gives convergence in any fixed finite smooth norm as $\eta$ decreases to zero. Hence $\Phi(h)=0$ by the fixed-strip bound. On this input the extended displacement itself gives a compatible solution with no auxiliary tensors at all. Independence of the cokernel classes and vanishing on $U$ show that $\Phi(h)$ is exactly $\alpha$ applied to the given optical vector on $D$. Thus $\alpha$ vanishes on $E_D$. Taking annihilators proves (1).
