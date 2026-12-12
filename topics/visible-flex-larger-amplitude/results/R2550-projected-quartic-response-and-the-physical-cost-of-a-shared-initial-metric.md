# R2550. Projected quartic response and the physical cost of a shared initial metric

**Numerical test on a new metric.** Starting with the R2386 fine prediction, use R2490's shared linear responses to design eleven initial position changes on $(28,20,12)$ with grading .83. Keep the moving space $(252,189,79)$ with grading .831. Sweep the three error powers, four damping scales and two pole prices in the program's pencil routine. Concatenate the response columns and the corresponding weighted sums with normalizations one and two respectively. Take the first eleven left singular vectors with positive largest entry, scaled by $9\cdot10^{-6}$. Denote the resulting physical columns by $T$.

For each of the eighteen clocks, put $r=G(F_t)-G(F_0)$, whitened in the initial frame, $J_t$ the moving linearization, and $S$ the damped least squares solution operator with zero incremental waist coordinate and the **negative** sign included. For $v\in\mathbb R^{11}$ write
$$
 b=r-J_0Tv,\quad X=Sb,\quad
 c=b+Q(X)-Q(Tv),\quad Y=Sc ,
$$
where $Q$ is the exact quadratic gradient Gram in the original frame. Store the Gram matrix of $(c+J_tY,\sqrt{\Lambda}Y)$ in the 78 monomials of degree at most two including the constant. Here $\Lambda$ is the actual diagonal normal matrix damping. Thus the value of the model on each clock is a quartic. The quadratic response includes the constant and all cross terms, but the model leaves out the further replacement of $Q(X)$ by $Q(Y)$.

Use powers 2,5,10,20 of the per-clock energies, the program's .007 regularizer in scaled units, box $[-1.4,1.4]^{11}$ and the five prescribed starts. The maximum square root model energy in $10^{-10}$ units fell from 1.286115 at .856 to .746864 at .916. This is a penalized RMS prediction. For an independent test change the actual initial position by $Tv$ and recompute its induced metric. At each time add the initial cardinal multiple of $Tv$ to the prior predictor and solve the nonlinear physical position problem anew. Use five probes at .5 and independently audit with seven at .247, including the axes and all three physical components.

Time|Relative spectral peak in ppb|Frobenius RMS in ppb|Largest absolute curvature
---:|---:|---:|---:
.015225383132953851|.02404|.008906|2.99699
.1464466094067262|.21346|.14044|2.93981
.703125|.14913|.08653|2.87371
.856|.15455|.09137|2.92849
.972|.27142|.15081|3.02788
.995|.17273|.08865|3.10883
1|.17606|.08866|3.12774

The worst of the eighteen design peaks occurs at 1. Among the ten additional times .972 exceeds every design peak. The late curvature exceeds the working screen as well. Hence the reduced objective missed both the off-grid maximum and the curvature cost. No uniform metric or reach conclusion follows from the model. This change of initial metric is separate from the refinement in R2530.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/cc715c02cb91df2852cd80cb90ad226f7cf73cec/.github/workflows/larger-6b811939-projected-quartic-response.yml) · [Public run 48946282307](https://github.com/Rogerhu12/math-research-public/actions/runs/48946282307) produced the shared matrix in part zero. Small differences in independently computed singular vectors stopped the original joint replay. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1d96f288896234191c97e73d0707681809da9d62/.github/workflows/larger-6b811939-projected-quartic-response.yml) · [Public run 48947866110](https://github.com/Rogerhu12/math-research-public/actions/runs/48947866110) used this single matrix for all six three-clock parts and all five nonlinear replays, in the program's stated order. Below are the six forward NPZ SHA-256 values, then the five replay position NPZ SHA-256 values.

~~~
0 2a98889b426cd9fd19218aa701c8ade98abb33f6b9da97a8584b118def91dbca
1 79ac483ba26e2b64c0069a8f7a8ce234bab363aa03327c4aa936481c5be9a0c5
2 1bc779e5f2fd1caf6fb40c3a31b37872c55c3a75bc532020c22d8b4646bb04b8
3 7c06201e9b478d16f91677fa53d3e1111236e395a4ae0eeea57f2d81b9b5f9d5
4 2390fd89f10245cc36aad7553fe0468f45f08d457c9b16d2843561d26e9d7145
5 606527bfe6d783de5de52b53c2aba2ffdf3d31fcf3b2a31eada735cde1fbb589
0 6bca04bbe6fb94035e20dc60330cbadcd9d924f3fdc1a546eb8072f1c5e02ffe
1 85c7ab7729ef544cfb0fdc3220f267fd311632c7360628b7bd74503915ed6e90
2 cece72c7631e0017f0fdb5b73cfbbd6b7d26d5715cf307bd2c23cb794c27b306
3 30b18f05e74f29532e2cb276616df2076a980772e328524f058014f2c712565c
4 b350ab1255351fe4368a96a32d22c04d3d994d4f20cf03b6eac56d403aab4072
~~~
