# The material angular mean of the first interior transport coefficient

Take the final physical degree-96 scalar with state SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and its genuine two roots. The following identities are exact for this reference. Put $z=\sqrt{-k}$, $b=-B_{\theta\theta}$, $Q=wb/\sqrt W$, $c=-B_{s\theta}/B_{\theta\theta}$ and $g=-u-(\partial_\tau+c\partial_\theta)\log W$. Angular means have unit mass in the physical material angle. On the slower of the two rays let $d_s$ be the coefficient defined in R488. In its sign convention
$$
 \langle d_s\rangle=-\frac{w^3}{2z}\langle WV\rangle
 +\frac{q(z'/z)^2+2\langle Qg\rangle z'/z+\langle Qg^2\rangle}{8z}
 -\frac{z}{8}\left\langle\frac{(\partial_\theta\log W)^2}{Q}\right\rangle ,
 \qquad q=\langle Q\rangle .
$$
The fast coefficient is its negative. Indeed $h=\sqrt{-K}/W=z/(wW)$, $c_f-c_s=2z/Q$ and the two first-order mixing coefficients of the conservation system have product $\tfrac14[(z'/z+g)^2-(z\partial_\theta\log W/Q)^2]$. This derivation retains the off-shell term in $V=2k/(w^2 W^{3/2})+3F/W^{5/2}$. If $\Phi$ is any smooth oriented material foot map, the transformed coefficient is $\Phi' d_s\circ\Phi$ and its angular mean is exactly the displayed mean, by change of variables. [Complete interior transport](../results/R488-the-complete-central-scalar-jacobi-transport-through-angular-order-minus-one.md)

At each root let $t$ increase into the negative band, $\epsilon=d\tau/dt$, $\kappa(t)=-k/t$ and $D(t)=t^{5/2}\langle d_s\rangle$. These are ordinary smooth expressions up to the root to the two time derivatives used here. In particular $\kappa(0)=-\epsilon k'(\tau_0)>0$ and $\kappa'(0)=-k''(\tau_0)/2$. Integrating the scalar Codazzi identity in material angle gives $q_\tau=\langle uS-wv_\tau F/W^{3/2}\rangle$ with $S=-wB_{ss}/\sqrt W$. Writing $z'/z=\epsilon (1+t\kappa'/\kappa)/(2t)$ gives the regular root coefficients
$$
 D(0)=\frac{q}{32\sqrt{\kappa}},\qquad
 D'(0)=\frac{\epsilon(q_\tau+4\langle Qg\rangle)+3q\kappa'/(2\kappa)}{32\sqrt{\kappa}} .
$$
These identities define the Hadamard finite part in the physical clock unambiguously. For example, on $0<t<a$ the residual after subtracting $D(0)+tD'(0)$ integrates to
$$
 \int_0^a \Big(\frac4{3\sqrt s}-\frac2{\sqrt a}+\frac{2s}{3a^{3/2}}\Big)D''(s)\,ds .
$$
The kernel is nonnegative and has total mass $\sqrt a$. The finite contributions of the two subtracted monomials at the outside boundary are $-2D(0)/(3a^{3/2})$ and $-2D'(0)/\sqrt a$. These formulas permit directed time and angle integration without taking a numerical limit at a singular root.

### Observation at the physical reference

The public evaluator took the cached physical scalar and clock after checking all three hashes. It reconstructed its balanced degree-seven acceleration integrals and the two central moment corrections, evaluated the scalar geometry in the original material angle and integrated each radial piece together with its metric cutpoints. For 256 half-circle angular intervals and three Gauss nodes per radial cell, the south and north halves have 1431 and 1721 cells. Eight cut distances decrease from $.004$ to $.00003125$ by a factor of two. Subtracting the integrated two root powers and eliminating the $\sqrt\epsilon$ and $\epsilon^{3/2}$ cutoff terms from the last three values gave
$$
 \frac1{3\pi}\operatorname{FP}\int_{\tau_S}^{\tau_N}\langle d_s\rangle\,d\tau
 \simeq .6998686427 .
$$
A separate 128-angle, four-Gauss-point evaluation gave $.6998685161$ with the same cutoff extrapolation. On the 256-angle run the root means were $1.007004242672305$ and $.9195273961498781$, within the independent directed physical mean enclosures. The constants $(D(0),D'(0))$ were approximately $(.0069439830824,-.0598243710603)$ and $(.0190575092670,-.572281641591)$.

These are floating-point integral observations. The angular, temporal, and cutoff extrapolation errors are not directed bounds. Application of this signed scalar to a spectral gap also requires identification of both complete turning representations and the physical frequency factor in the same closed return. The separate arithmetic window $[.69885,.70050]$ is compatible with the observation. [Material evaluator](2026-12-06-e68bc6c3-R508-physical-central-finite-part.mjs) · [Narrow true root means](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means.md) · [Complete arithmetic sectors](2026-12-06-e68bc6c3-amplitude-discriminant108-both-halfturn-signs.md)

Reproduce the 256-angle calculation with `node 2026-12-06-e68bc6c3-R508-physical-central-finite-part.mjs /path/to/physical-input.v8 256 3`. Its JSON stdout SHA-256 was `2e074f7ea983f03278132af49392843f374bc58834ae5e49561bcc1586683234`.
