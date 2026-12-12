# R2635. Directed whole-time signed Gram derivatives on the physical Cauchy latitude

For the original R2151 motion and its original initial map, let $R_{ij}=F_{t,i}\cdot F_{t,j}-F_{0,i}\cdot F_{0,j}$. At $x=1/4$, on the full material circle and every real $t\in[0,1]$, bounds on the 36 quantities $\partial_x^a\partial_q^b R_{ij}$ with $a\le2,\ a+b\le4,\ ij=xx,xq,qq$ follow from the same three signed native Cartesian products. Selected outward upper bounds are
$$
 |R_{xx}|<1.669\,10^{-10},\quad |R_{xq}|<4.672\,10^{-10},\quad |R_{qq}|<3.288\,10^{-9}.
$$
For $R=R_{qq}$, each row below starts at angular order zero and continues through the indicated maximal order. These are dimensional coordinate derivatives.

| Native $x$-order | $q^0$ | $q^1$ | $q^2$ | $q^3$ | $q^4$ |
|---|---:|---:|---:|---:|---:|
| 0 | 3.288e-9 | 1.121e-7 | 4.310e-6 | 1.890e-4 | 9.118e-3 |
| 1 | 2.478e-8 | 1.053e-6 | 5.048e-5 | 2.722e-3 | |
| 2 | 7.942e-7 | 2.504e-5 | 8.685e-4 | | |

**Continuous enclosure.** Restore the exact R2151 radial/transmission bases and the three exact time layers, use 540-bit Arb at each native knot and trigonometric node, and enclose the remaining binary64 matrix products with the absolute term sums and outward pads in the program. At $x=.25$ angular frequency is at most 57 and the common positive time denominator $D$ has degree at most 135 and Cartesian numerators at most 136. Clear $D^2$ for signed products and $D^3$ for $c=(F_x\times F_q)\cdot F_{qq}$ and its angular derivatives. Bisect each of the three native time slabs. At the 1025 extrema of the degree-1024 Chebyshev grid and 768 equispaced angles multiply numerator node maxima by $\sec(\pi136k/2048)\sec(\pi57k/768)$ for a product of degree $k=2,3$. This trigonometric norm bound follows by the scalar Bernstein inequality at an extremum (or apply it to the projection of a vector onto its maximizing direction). The denominator minimum is enclosed using its degree-135 second derivative bound in the cosine variable. The discrete signed differences are enclosed before extending to the complete slab. These operations yield all entries in the six archived JSONs.

Let $n$ be the unit surface normal and $b=n\cdot F_{qq}$. On this single circle the genuine trace $F_t+f n,\ f=R/(2b)$, satisfies $|(F_t+fn)_q|^2-|F_{0,q}|^2=|(fn)_q|^2$ by orthogonality. Using the R2603 nonzero lower bounds for $b$ and $|F_x\times F_q|$, and Weingarten's $|n_q|\le3.024|F_q|$, gives relative angular Gram upper bounds in the six chronological half-slabs of .014965, .023711, .507230, 1.717938, .157910 and .047007 ppb. The other two metric entries of this changed trace and its physical joins require their own estimates. An equivalent formula in terms of the nonunit $N=F_x\times F_q$ is $|(R_qc-Rc_q)N+RcN_q|^2/(4c^4)$ for the unnormalized residual.

Reproduce at commit `7a9ba593f5372e6721369b9fcfc7798d98935d03`, public [run 48963629952](https://github.com/Rogerhu12/math-research-public/actions/runs/48963629952). SHA-256 for the six complete result JSONs:

- `5ce5f8c3cb5c0dc94e5eabdae77f25bc6127d048e03e576bfa2eb67df87b536a`
- `7148a51663d6ca330d5dedb63f6c2b6d058bca0d2fed35bd04f6b3b77f2d309a`
- `6d08fe1c8b92663626c73bd3dec7be7a7cd12c58d05fdc11ddfe924bbb379555`
- `07e074dae3a0a37ba1609b3f531876bc5bc74b328d8aa2628f3d2a2b2842cbcd`
- `833aa3bc33ab5084728b34d4d518492ccc100744c718d7ca855093122c911d75`
- `63f52974dae17f7588c294b86e0a277ae5deaa5716fc5d9fefa8d3a6a0b2d145`
