# Every physical update after the parallel surface is globally invertible throughout the third torus movie

Consider the exact signed parallel with offset $17/625$ and the six ambient stages used in [the third physical update](R940-a-third-physical-torus-step-enforces-both-rolling-feet-and-reduces-the-registered-common-tensor-error.md). At every time the image is the image of the entire embedded parallel torus by spatial diffeomorphisms and positive homotheties. In particular its topology cannot change between the stored phases. The following figures are upper bounds on the whole of three-space and all intermediate times. The second derivative norm is the bilinear Euclidean operator norm of the displacement.

| Displacement added to the identity | First derivative | Second derivative |
| --- | ---: | ---: |
| Gaussian field on nine time knots | 0.298927 | 0.339632 |
| Initial curvature repair on 33 knots | 0.005582 | 0.265407 |
| Two released endpoint fields and the interpolation | 0.726339 | 15.570934 |
| First accepted physical step | 0.248525 | 2.856631 |
| Second accepted physical step | 0.102615 | 0.766302 |
| Third accepted physical step | 0.090732 | 0.837333 |

The coefficients, radii and axes are the exact dyadics of the returned floating-point data. For each field write $q=(1-|x-p|^2/w^2)_+^5$. The derivative and Hessian bounds for $q$ are $2.1/w$ and $10/w^2$. For the linear field $(e\cdot(x-p))q$ they are $1.25|e|$ and $14.2|e|/w$. For the quadratic field $(e\cdot(x-p))^2q/2$ they are $0.39w|e|^2$ and $10.2|e|^2$. Indeed the radial and tangential Hessian eigenvalues of the cutoff are $10(1-z)^3(9z-1)/w^2$ and $-10(1-z)^4/w^2$ for $z=|x-p|^2/w^2\le1$. The linear gradient is bounded by $(1-z)^4(1+9z)|e|$. For the quadratic gradient the two normalized terms $\sqrt z(1-z)^5$ and $5z^{3/2}(1-z)^4$ reach their maxima at $1/11$ and $3/11$ and sum to less than $0.39$. The Gaussian has bounds $0.607/w$ and $1/w^2$. Multiplying by the length of each output vector and absolute coefficient, adding within each knot and taking the largest knot bounds proves the table. The time interpolation mixes the complete fields, so the same bounds apply even as support centers change between control knots.

Each sum $V$ has $\|DV\|<1$ globally. For any world point $y$ the contraction $x\mapsto y-V(x)$ gives a unique inverse for $x\mapsto x+V(x)$. These spatial maps are at least $C^4$ and continuous with their first two derivatives in time. The two scalar area normalizations use finite sums of cross-product lengths on the already regular parallel and its ambient images. Both denominators are positive and continuous on the compact time interval. The original parallel regularity is established by [the complete spatial derivative enclosure](../scripts/r940_prove_the_complete_compact_world_field_has_an_embedded_regular_constant_parallel_torus_on_every_time_interval.py).

For one stage, if the input reach is $r$, the output reach is bounded below by $(1-L)^2 r/(1+L+Br)$ with $L,B$ from the table. This follows from the two-point tangent-plane characterization of reach, the Taylor remainder $B|x-y|^2/2$ and the lower chord Lipschitz bound $1-L$. Homothety multiplies reach by its factor. This gives a positive uniform reach, while the threshold $D_0/10$ still needs a sharper focal and global two-foot estimate. The spatial image proof covers the whole natural torus. Inverse parametrizations used to transport a common comparison tensor carry their own regularity and error requirements.

The directed rational calculation is [in the derivative verifier](../scripts/r940_bound_every_continuous_ambient_world_map_after_the_signed_parallel_on_the_three_step_released_torus.py). Native `48179661075`, job `147878910628`, artifact `16226845073`, 5,469 bytes, SHA-256 `a8162311b33ec5460090306c19ee82a8648df20cb1a28debc268a185e6b11fbf`. It saves both exact rational bounds at every control knot and uses integer square roots to enclose the input vector norms.
