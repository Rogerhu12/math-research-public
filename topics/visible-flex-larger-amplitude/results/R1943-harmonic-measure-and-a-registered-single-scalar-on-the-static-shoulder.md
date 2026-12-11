# Harmonic measure tests one scalar on the entire stationary four-turn shoulder

**Status.** For the stationary four-turn shoulder with its two registered open collars, a necessary and sufficient geometric test for the circle symmetry is proved below. Two full implicit-shape optimizations and both independent registrations failed the requested numerical gates. The theorem and the numerical conclusions have separate scopes.

## Registration on this physical annulus

Let $A$ be a smooth compact oriented annulus with the exact collar data of [the stationary four-turn belt](R1931-a-fixed-four-turn-belt-with-a-macroscopic-quarter-material-slide.md). On the belt boundary its material $q$ runs at constant speed $4d/(2\pi)$ on the genuine flat cylindrical metric. On the receiver boundary it runs at constant speed $.24$ on the genuine flat planar annulus. Normalize the harmonic potential of its actual spatial first form by $U=0$ at the belt and $U=1$ at the receiver. Put
$$
 C=\int_A |dU|_g^2\,dA,qquad dV=(2\pi/C)*dU,
 qquad \eta=1/|dU|_g^2 .
$$
Choose orientation so that $V$ increases with $q$.

Here $U$ has no critical point. Its boundary gradient is transverse by the Hopf lemma. In any smooth product coordinate frame on the annulus its component in the increasing transverse coordinate has fixed sign along each boundary, so its winding on each boundary is zero. An isolated interior critical point of a nonconstant harmonic function has negative index, as follows from the first nonzero holomorphic term in local isothermal coordinates. The boundary index sum on the annulus therefore excludes interior critical points. Integration by parts identifies the boundary flux with $C$, so $V$ modulo $2\pi$ is single-valued with degree one on either boundary. Equal lengths and perpendicularity of $dU$ and $*dU$ give a local diffeomorphism $(U,V)$ into the standard cylinder. It is a global diffeomorphism by compactness, boundary transversality and covering degree one. The *actual* metric in these coordinates is
$$
 g=\eta(U,V)\big[dU^2+(C/2\pi)^2dV^2\big].
$$

The annulus admits the effective circle of intrinsic shifts compatible with the two hard collars precisely when $\eta$ depends only on $U$. For sufficiency translate $V$. On each boundary the resulting intrinsic isometries act by arclength rotations of period $2\pi$. Since its physical arclength is a constant times $dq$ on each true material boundary, these are exactly $q\mapsto q+\alpha$, up to the fixed choices of angular origins and common orientation. They coincide with these translations throughout sufficiently small open collars by uniqueness of the inward unit normal geodesics from the corresponding boundaries. Constant origins do not change the shift. The same shift therefore matches the genuine belt material on one side and the compensating spatial rotation on the round receiver side, including the spatial jets. For necessity an orientation-preserving intrinsic circle action compatible with the collars fixes the unique Dirichlet potential and its conjugate differential. It acts on each $V$ circle by translations, transitively by its nontrivial boundary action. Its invariant metric then forces $\eta$ to be constant on that circle.

This applies the capacity and conjugate-coordinate principle to *one* physical shoulder: the constant boundary arclengths remove any independent exact angular matching freedom. The entire spatial shape, hard collars and tube must still satisfy their geometric conditions. A small finite-element variation of $\eta$ alone does not certify the continuous registration or any of the three actual Gram entries.

## One geometric field and an elliptic shape derivative

Starting from the actual frozen input of [the two radius and direction fits](R1935-frozen-shoulder-direction-and-radius-on-two-physical-grids.md), the new unknown shape was a single smooth log-radius perturbation over the true spherical-direction chart. It and its first two derivatives vanish on the exact mouths. Azimuth and elevation of that chart stayed fixed; the entire change of material coordinates came from the physical first form. The trial target $\log\eta(U)$ was a degree-seven Bernstein polynomial. The two original spaces used five or seven even positive angular frequencies and clamped cubic radial splines. The finite states of each shape were the Dirichlet finite-element solution $K(x)U=0$ on the free nodes. For a scalar objective $J(x,U)$ the discrete shape derivative used a sparse transposed solve $K_{ff}^T\ell=J_{U_f}$ and the correction $-\ell^T(\partial_x K)U$. A two-sided physical perturbation on the initial seed agreed with this adjoint to relative differences $4.36\cdot10^{-5}$ and $1.67\cdot10^{-4}$. The objectives included radial lapse variation, hard boundary flux, curvature, physical ordered chords and radius. Both words completed the complete requested 60+60 or 75+75 iterations.

Each independent readback rebuilt the Dirichlet and dual flux problems on a doubled grid. The conjugate correction to $q$ was reconstructed by a periodic least-squares gradient solve. A radial cubic spline and angular Fourier interpolation were multiplied by true hard-collar cutoffs on their nonconstant angular parts. Thus the trial $U$ and $V-q$ become functions of the radial material coordinate alone near each mouth. At positive-Jacobian samples the actual spatial Gram matrix was transformed by the inverse Jacobian and compared to the trial radial diagonal tensor. This explicit readback detected loss of orientation in *both* registrations. Counts and Gram maxima in the table reflect the positive-Jacobian subset; the nonpositive samples already prevent these maps from registering a closed movie.

| Word | Steps | Positive / all samples | Minimum determinant | Three actual relative Gram maxima | Maximum curvature / ordered ratio at $.992$ |
|---|---:|---:|---:|---|---|
| broad | 60+60 | 47288 / 47656 | $-.013728$ | 81345, 201.24, 1.996 | 57.89 / 35.20 |
| resolved | 75+75 | 78120 / 78616 | $-.013120$ | 24741, 114.39, 1.216 | 70629 / 28822 |

The fitted physical positions remained positive-star at the sampled points and had sampled maximum radii below 4.416 and 4.358. Neither the physical rolling tests nor the registered full metric passed. These approximate material coordinate failures do not contradict positivity of the exact harmonic-measure chart in the theorem. Both original spaces, all intermediate returns and checksum identities belong to run 48768247288 and are recoverable from its [source and output ledger](../notes/r1943-harmonic-registration-restoration.json).
