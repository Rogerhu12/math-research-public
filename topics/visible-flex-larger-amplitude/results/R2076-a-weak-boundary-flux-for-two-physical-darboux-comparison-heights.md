# R2076. A derivative-free polar contribution to the balanced shoulder load

**Proved identity and comparison criterion.** The exact polar traction in R2028 can be tested against a smooth material field using only the scalar conormal height derivative, without differentiating that unknown function of angle. Two physical comparison heights with the prescribed rim and opposite Darboux inequalities therefore enclose the integral against a fixed test field. **Numerical evidence.** Two such trial barriers at each of the actual R2052 clocks 30 and 32 pass the sign and convexity checks on an independent 83-radius, 384-angle grid. The resulting sampled flux envelopes for the two selected fields are below one. The whole-disk inequality for these *specific tighter trials* and a directed integral estimate are additional steps before asserting an exact capacity bound.

Use $s,T,n,k,\phi$ as in R2060, with the cap-inward material conormal $n$ at the polar edge of the annulus, the R2028 larger-$x$ direction. Choose the upward surface normal. Put $a=\phi'$, $q=1-a^2$, $b=\partial_n z$ and $\eta=\arcsin(b/\sqrt q)$. In these material unit directions
$$
 k_n={\phi''\over\sqrt q}\sec\eta-k\tan\eta,\qquad
 \tau_g=\eta'-{a\phi''\over q}\tan\eta+{ka\over\sqrt q}\sec\eta .
$$
Indeed $\sqrt{1-|dz|^2}=\sqrt q\cos\eta$, $\nabla^2 z(T,T)=\phi''-kb$ and $\nabla^2 z(T,n)=b'+ka$. The shape tensor is the height Hessian divided by the upward normal's vertical component. For $w_n=\langle W,n\rangle$, $w_T=\langle W,T\rangle$, integrate the $\eta'$ term by parts on the closed material rim to obtain its entire signed contribution
$$
\int [A\sec\eta+B\tan\eta+w_T'\eta]\,ds,\quad
 A=(w_n\phi''-w_Tka)/\sqrt q,\quad B=-w_nk+w_Ta\phi''/q .
$$
Both $w_T'$ and $\phi''$ belong to known boundary data. If $\eta$ lies in a specified interval, put $E=\max(|\eta_-|,|\eta_+|)$. The integrand's change from its value at an interior angle $\eta_0$ is at most
$$
 (|A|\sec E\tan E+|B|\sec^2E+|w_T'|)\max(\eta_+-\eta_0,\eta_0-\eta_-).
$$
For a pair of strictly concave spacelike trial heights $Z_+, Z_-$ with the same boundary $\phi$, let the normalized Darboux residual $\mathcal R=\det_g\nabla^2Z/K-(1-|dZ|^2)$ be positive everywhere for $Z_+$ and negative everywhere for $Z_-$. Comparing logarithmic determinants on the convex downward branch and using the boundary point lemma gives $Z_-<z<Z_+$ in the disk interior and $\partial_n Z_-<b<\partial_n Z_+$ on its rim. This yields the two angles needed in the integral. In particular, opposite signs of this particular normalized residual give the indicated order on the upward heights.

**Actual physical trials.** In the pure degree-5, 8 and 11 radial bases with angular frequencies through 10, fit the whole original-endpoint height blend at fixed actual repaired Dirichlet values. The $j=-1$ coefficients come only from section 1 of the repaired data, including the shared midpoint, as in R2052. No high-order height interpolant enters the physical comparison field. Fit the three successive centres $Z$, always prolonging the previous one. Holding every trace coefficient fixed, fit a response $w$ to $D\mathcal R_Z(w)=1$ on 35 Gauss radii and 160 angles. For its states $Z\pm\delta w$ the exact residual polynomial is $\mathcal R(Z)\pm\delta D\mathcal R_Z(w)+\delta^2(\det_g\nabla^2w/K+|dw|^2)$. On 49 independent Gauss radii plus the two ends and 256 angles choose $\delta=1.7\max|\mathcal R(Z)|/\min D\mathcal R_Z(w)$. Evaluate both perturbed heights directly on 81 new Gauss radii plus the two ends and 384 angles. Positive slope gap, negative radial Hessian and positive Hessian determinant were checked on both sides on that grid.

| Time | Degree | Smaller sampled sign margin | Maximum conormal half-width | Selected ratio at centre | Weak-load allowance in ratio units |
| --- | ---: | ---: | ---: | ---: | ---: |
| .45099143 | 5 | .0098822 | .0138538 | .964542 | .232031 |
| .45099143 | 8 | .0023624 | .0027894 | .972266 | .043399 |
| .45099143 | 11 | .0006006 | .0006721 | .972001 | .010238 |
| .50000000 | 5 | .0087957 | .0128748 | .967363 | .219465 |
| .50000000 | 8 | .0022438 | .0026832 | .975311 | .042455 |
| .50000000 | 11 | .0005480 | .0006162 | .975041 | .009545 |

The selected field at each centre uses the R2032 signed capacity and the original 768-angle R2016 incoming data on a $49\times288$ annular quadrature. In each of the six cases integration by parts at the centre agrees with the direct outgoing traction to $9\cdot10^{-16}$ in absolute load on the sampled grid. At degree 11 the ratio plus allowance is $.982239$ and $.984586$ when rounded up. These values concern two particular selected fields, with numerical incoming data and quadrature. They do not imply a mixed-annulus filling.

**Reproduction.** [Run 48891707672](https://github.com/Rogerhu12/math-research-public/actions/runs/48891707672) used [workflow d70db5935c20fcddedf3c977734ff79a8f18f670](https://github.com/Rogerhu12/math-research-public/blob/d70db5935c20fcddedf3c977734ff79a8f18f670/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The reconstructible degree-11 comparison coefficients and response are in output 16577930847, ZIP SHA-256 `08d069af1b7b60e080d10849f6e8f485e3c7a71b5b5cc70f19b8971bd4ad7dbc`.
