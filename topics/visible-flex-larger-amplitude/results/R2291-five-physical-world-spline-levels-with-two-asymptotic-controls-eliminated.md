# R2291. Five physical world-spline levels with the two asymptotic metric controls eliminated

**Numerical result.** Keep the original R2151 initial sphere and the eight clocks of R2287. Each step updates the real Cartesian position with a cardinal cubic ambient field. Recompute its actual first and second fundamental forms, then allow the two pointwise nonnegative asymptotic metric additions only where the actual Gaussian curvature is strictly negative. The maximum remaining relative spectral error on the separate $(187+137)\times157$ material grid is shown in ppb.

| Time | $h=.24$ | $.135$ | $.08$ | $.048$ | $.031$ |
|---|---:|---:|---:|---:|---:|
| 0.01953125 | 1.5952972 | 1.4532560 | 1.4789262 | 1.6816693 | 1.6820536 |
| 0.015225383132953851 | 1.7302838 | 1.4911818 | 1.5649730 | 1.8135136 | 1.7308859 |
| 0.0234375 | 1.3917557 | 1.2538444 | 1.3222906 | 1.3919252 | 1.4139948 |
| 0.125 | 0.6963632 | 0.6345593 | 0.6135257 | 0.5976287 | 0.9070970 |
| 0.2730435313490123 | 0.6190856 | 0.5574970 | 0.5296105 | 0.5209338 | 0.5899062 |
| 0.51953125 | 0.8126427 | 0.7199378 | 0.6563837 | 0.6693644 | 1.2382464 |
| 0.7566990905482439 | 0.6962600 | 0.6116669 | 0.6113132 | 0.6765309 | 0.7102297 |
| 1 | 1.0144126 | 0.8580207 | 0.8881492 | 0.9899428 | 1.0981375 |

At both $5/256$ and $.015225383132953851$, the $.135$ level puts its peak at the same negative-curvature shoulder label, radial index 85 and angular index 6 (zero-based). Thus $x/X=(1-\cos(84.621\pi/185))/2$ and $q=5.621\pi/310$. At those times the underlying actual positions without the two ideal metric additions have sampled peaks $5.47380989$ and $6.82598328$ ppb. The residuals in the table include the local metric relaxation. They do not constitute a constructed wave immersion.

**Method.** At a material point use the R2287 two-ray spectral oracle. Linearize the physical part about the current position and eliminate the free local wave amplitudes on their current face. On the training grid $(113+83)\times107$, solve weighted Cartesian normal equations with the sparse physical spline derivative, then search on the true quadratic Gram and the two directions from the new second form. Each space uses the five powers $2,5,10,20,36$. The actual ambient coefficients are capped by $(60000,20000,800000)10^{-9}$ in value, derivative and Hessian. Widening the Cartesian space past $.135$ does not improve the eight-time maximum on this independent grid. The stored NPZ contains all five cumulative additions as separate coefficient arrays $c_0,\ldots,c_4$, each evaluated on the original world position before summation.

[Immutable calculation](https://github.com/Rogerhu12/math-research-public/blob/e7420eb13c87f56bdd4f345011b8e09e4cc6aa5a/.github/workflows/larger-6b811939-asymptotic-cone-world-spline-normal-system.yml) · [Run 48914406651](https://github.com/Rogerhu12/math-research-public/actions/runs/48914406651). SHA-256 of the uncompressed JSON and NPZ, respectively:

```
d82d51448514410b6c31f769516f0f9855d48dffdce263b2bfb7526acaa0bd44 49f39dcd3555200ebfa8e362f7cc78f1b637b9454cb482bda9800dfcecdb8aea
73b79094ec2d30a9b35b7f3b10a3cbd376b24c902148e3adf04bc489abd4fecd 56c52cbfaa8fe3b75345bd8df890ecd15d37aada1a5865cc2bd9b23709cd2018
b824af2e3b46514d2b11cf9dc5bcf4a095b0ae461a3f833b2500719429d9506b de620ebaa45aef68fea8e553e2d28f4ec5c7bd7be2b8ad67c6cd8298f0fa8ec3
1657a79984f0371f9eda7936db39cd3546c44141d3ebb66209fedd693275520b c9bf974645fa75e51e15474554948df64deffc6597b9abafa88f4d3c6a1c417c
e83b38fbe476febb18ffb94a83d8829e0743f4d524a102bc2c9c4a2d0a9706ca e2d98049970ca814c5cc4bbacbdddda9d061698f591956085f492e71f3af262e
4d24a579d55ce70cd8a9eb4b113be272c623e5b4a0d0772e661d2cbc83ee0c2e 84180bcd2911e0a214cf00c051de8ffb4bc13c51a58f40c173b9a4448b9b6c39
32b87a49f091611bd4f7f0572c2fa32a9d57aae34960ce06f1bcccc789eb88c5 622ffcafb96aadb9c9309bbbca8dc49684569b18b06c634fbc109ca49ed33ac7
7c261210f513e70044536347951b27e9c7a00c8007b6071a27998fec5ec75d87 63abb640a1aafeb2231906a8d2794e95196a9333ab4ef71e594fe106d3aeb34a
```
