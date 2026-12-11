# R2165. Every ray from the origin meets each surface of the fixed thick movie exactly once

**Computer-assisted proof.** For every time of the original R2118 sphere, its radial projection from the origin is a diffeomorphism onto the unit sphere. The ordinary support satisfies $|F\cdot n|>.02$ for a unit normal $n$. This supplies one common system of spatial directions for describing the entire movie. Material labels still follow the original $F_t$.

## A joint control test

Let $A$ be the matrix whose three rows are position $F$ and the two material tangent vectors used by R2118, with the angular vector divided by radius on the disk. The polar limits give two independent tangent directions. The positive tensor Bernstein representation used by R2118 gives every $A$ on a box as a convex combination of joint vertices. For a fixed real matrix $C$ the elementary identity
$$
 AA^T \succeq AC^T+CA^T-CC^T
$$
follows by expanding $(A-C)(A-C)^T$. The right side is affine in $A$. At every vertex of a passing box the calculation tests the leading principal minors of
$$
 AC^T+CA^T-CC^T-\operatorname{diag}(.0004,0,0)-.00005I .
$$
Take $C$ equal to the stored mean of the vertices. The identity holds for any $C$, including this rounded mean. A failed box is bisected along the control dimension of largest endpoint variation. There are 20,736 initial boxes from 576 radial cells, three time slabs and twelve angular cells. All pass or have completely passing children, with maximum subdivision depth two. In each of the four sections of 5,184 initial boxes the number of unresolved leaves was zero.

For arithmetic, retain the $5\cdot10^{-8}$ coordinate enlargement of R2118's joint hull calculation. The same conversion and positive-weight de Casteljau operations are used, at shallower depth. The code checks every coordinate of $C$ and each floating vertex has magnitude below 10. For the floating vertex interpreted exactly, each affine matrix entry assembled in binary64 has error below $10^{-12}$: each dot of three products of modulus at most 100 has error at most $300(3u)/(1-3u)$, $u=2^{-53}$, and the two additions and shifts fit in this allowance. The computed entry magnitudes are below 100. The $10^{-6}$ threshold on each of the three leading minors dominates determinant roundoff and the entry errors. In the largest case the six cubic terms have absolute product sum bounded by $6(101)^3$ and entry perturbation changes their sum by less than $18(101)^2\,10^{-12}$. The explicitly parenthesized determinant expression uses fewer than twenty operations along any path. All three minors are therefore positive. Changing a floating vertex to its exact vertex costs at most $6\cdot10\cdot5\cdot10^{-8}$ per affine entry and at most three times that in operator norm, below the reserved $.00005$. Hence throughout every leaf,
$$
 AA^T \succ \operatorname{diag}(.0004,0,0)+.00004I.
$$

In particular the smallest singular value of the stacked position and two tangent rows exceeds $.00632$. Any spatial-$C^2$ perturbation of the sphere with uniform stacked operator error below $.0063$ therefore keeps this matrix nonsingular and the radial projection locally invertible.

Minimize the quadratic form of $AA^T$ on vectors $(1,-a,-b)$. This computes the square of the distance from $F$ to the tangent plane through the origin and yields $|F\cdot n|>.02$. The original axis charts supply the limits, and reflection covers the other sectors. In particular $F\ne0$ and radial projection has nonsingular derivative everywhere. A local diffeomorphism from a connected compact sphere to the sphere is onto and a covering. Simple connectivity of the target gives one sheet. The orientation can be chosen so that the radial support is positive. The proof concerns the exact finite movie and does not yet give a spatial refinement to an exact isometry.

## Reproduction

Restore [the two programs](../notes/r2165-171.json) using the R1839 loader. Supply the R2118 coupled-state.npz. At revision cb7ae7ead55d0bc6534eafa8f603c4a928daa832 export topics/visible-flex-larger-amplitude/scripts/current-matrix-launch.json as prior.json. Use Python 3.11, NumPy 2.2.6 and python-flint 0.8.0. Compile ordinary.cpp as a C++17 shared library ordinary.so using -O3 -ffp-contract=off -fno-fast-math -march=native -shared -fPIC. Run ordinary.py from each of piece0 through piece3 with SECTION equal to the corresponding digit and one BLAS thread. Join the four roots.json lists, checking the 20,736 distinct box keys as in the workflow. Run 48850459820, job 150214185512, artifact 16558037094. The SHA-256 of all-ordinary.json is e73f36f4d725dfa97b9212e034c9add70eedf398ae850bf3765b0bdbfc4ec958.
