# R1832 — A linear index bound for the entire inert theta test by a generic square

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-linear-index-bound-for-the-entire-inert-theta-test-by-a-generic-square.md)。以下保留全部证明正文。

# A linear index bound for the entire inert theta test by a generic square

Use $E,N,p,q$ of [the inert logarithm theta calculation](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md). We only require $q\nmid pN$, $p\mid q+1$ and $q\equiv2\bmod3$ at the inert conductor. Let $B_{\min}$ be the first positive index at which **some** original ternary series, with its chosen marking residue, is nonzero modulo $p$. If this index exists then
$$
     \boxed{\quad B_{\min}\le
            \frac7{24}\,q\,[\mathrm{SL}_2(\mathbf Z):\Gamma_0(16Np)]
                    =\frac{56}{5}\,N q(p+1).\quad}                 \tag{1}
$$
This is a bound on the original index, including the old square factors. It detects nonvanishing of the whole family, without a hypothesis on the nonvanishing of a particular unary contraction. In particular any successful full inert logarithm test at this $p,q$ has a successful preceding order within (1).

## Marking characters and the rescaled family

Write $\nu:\Lambda_x\to\mathbf Z/60$ for the scalar of $v$ on the marked subgroup of order $60$. The kernel $\Lambda_x^\flat$ has level dividing $M=16Np$ and index $60$, by the diagonal-coordinate calculation in [the weight-five contraction](../notes/2026-12-11-a-weight-five-contraction-with-an-index-bound-independent-of-the-inert-conductor.md). This calculation uses only the lattice at $2,3,5,p$.

At a fixed norm $B$ with the required splitting, the value of $\nu(v)$ determines the entire marking root of $(1+v)/2$ modulo $N$. At odd level primes the two roots are distinct already in the residue field. At $2$ the roots of $X^2-X+(1+pB)/4$ are distinct modulo two, and $v\bmod4$ on the marking determines the chosen one. Conversely the marking root determines $\nu(v)$. The unit condition on $\nu$ imposes precisely the split unit conditions at the three level primes by the same local diagonal coordinates.

Thus one may Fourier transform the marking weight by characters $\eta$ of $(\mathbf Z/60)^\times$, extending each by zero off the units. This operation is invertible modulo $p$ for all large $p$. Only odd characters can contribute, since negating $v$ negates the nonsplit logarithm vector and preserves the quadratic values. In particular if $B_{\min}$ exists there is an odd $\eta$ for which the rescaled vector of series below has a nonzero entry.

Keep this character. For each nonsquare shell $D$ at $q$ use its weight $W_{\sqrt D}$ of [the finite Weil calculation](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md). Write $F_D$ for the corresponding ternary sum with weight $\eta(\nu(v))$ and **exponent $Q(v)/q$**. At any index $B$ only the shell $D=-pB\bmod q$ can contribute. In the reduction every entry of this vector has order at least $B_{\min}/q$ at infinity. Choose algebraic integral coefficient lifts of the local logarithm weights and the harmonic quadratics as in the cited calculations, using integrality at the chosen prime above $p$.

## The square and its slashes

Consider $F=\sum_D c_D F_D$ with algebraic coefficients integral at the prime above $p$. Its square is a linear combination of rank-six theta components of weight seven. Indeed use the two copies of the lattices
$$
                        (q\Lambda_x^\flat,Q/q)
$$
in an orthogonal sum, allowing different vertices in the two copies. The product of the degree-two harmonic polynomials is harmonic of degree four on the sum, since the variables are disjoint. Each dual lattice is $(\Lambda_x^\flat)^\vee$. Its finite module splits into the $q$-part $\Lambda_x^\flat/q\Lambda_x^\flat$ and the old part $q(\Lambda_x^\flat)^\vee/q\Lambda_x^\flat$. The old cosets used by the character are isotropic and permuted by scalar units. The levels divide $Mq$.

The even-rank Weil law therefore makes $F^2$ modular for $\Gamma(Mq)$. For $\gamma\in\Gamma_0(M)$ its old part acts by a unit scalar, the same across vertices, by upper triangular action on the isotropic cosets with the character $\eta$ on each copy. See [Scheithauer, Propositions 4.3–4.5](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf#page=13). The old discriminant modules are locally isometric by the fixed lattice models. The $q$-part is a rank-six finite transformation over a field of characteristic zero with integral entries at $p$, since all Fourier denominators there are units. Write the local matrix as a word in inversion and the upper unipotents. For each letter the operator is, up to a unit scalar, the tensor square of the same ternary operator. This follows directly from the orthogonal decomposition for both Fourier summation and phase multiplication.

After reduction, the rank-three operators on the line weights factor through the nonsplit quotient in the finite Weil calculation. Explicitly the sum-zero line weights are taken modulo constants by the zero Hecke sum. Any split shell contribution is zero in the contracted series by the full permutation of the horizontal classes. These errors stay in the same kernel through all finite transformations. Multiplication by the old marking character does not change the cancellation, which holds at each fixed norm and marking. Thus for each $\gamma$ the reduction at infinity of $F^2|_7\gamma$ is a unit times
$$
                        \left(\sum_D c'_{D,\gamma}\,\overline F_D\right)^2 ,
                                                                         \tag{2}
$$
where the vector $c'_\gamma$ is an invertible linear transformation of the residue vector $c$. The two factors use identical local words, so no choice of a half-integral weight scalar multiplier is needed.

## Avoiding simultaneous cancellation

Use the finitely many cosets of $\Gamma(Mq)$ in $\Gamma_0(M)$. For each one the vanishing of the inner sum in (2) is a proper linear subspace condition on $c$, since the vector of series is nonzero and the local operator invertible. Over $\overline{\mathbf F}_p$ a finite union of proper linear subspaces does not cover the whole space. Choose coefficients outside this union and lift them over a finite extension. Then **every** slash is integral at infinity with nonzero reduction of order at least $2 B_{\min}/q$.

Multiply the slashes over these cosets, whose number is denoted by $D_0$. The resulting norm is modular on $\Gamma_0(M)$ of weight $7D_0$ with nonzero reduced expansion. If one uses a smaller subgroup to remove a finite character, the weight and order estimates acquire the same factor. By the Sturm bound, or by taking the further cusp-normalized norm to level one as in the weight-five calculation,
$$
                     2 D_0 B_{\min}/q\le
                            \frac{7D_0}{12}
                             [\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)] .
$$
This proves (1). No division in characteristic $p$ by a local group order has occurred. The argument supplies a bound conditional on a nonzero vector. It does not prove that vector nonzero on an infinite set of study primes.