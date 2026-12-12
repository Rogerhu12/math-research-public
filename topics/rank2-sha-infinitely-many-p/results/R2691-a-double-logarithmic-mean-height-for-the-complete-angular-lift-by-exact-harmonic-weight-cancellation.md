# R2691 — A double-logarithmic mean height for the complete angular lift by exact harmonic weight cancellation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-double-logarithmic-mean-height-for-the-complete-angular-lift-by-exact-harmonic-weight-cancellation.md)。以下保留全部证明正文。

# A double-logarithmic mean height for the complete angular lift by exact harmonic weight cancellation

For either complete norm-one lift $W_q$ and absolute table mass $B_q$ of [the pointwise height theorem](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md), let $\mathbb E_X$ denote the normalized average over good split rational primes in $[X,2X]$. Then
$$
          \mathbb E_X h(W_q)
                  \le 8\,\mathbb E_X B_q\,\log\log X+O(X)
                  \ll X\log\log X.                                  \tag{1}
$$
The same statement holds on any fixed subfamily with positive lower relative density in the dyadic intervals, with its own normalized average and implied constant. This removes the unspecified rate in [the two large sieves](../notes/2026-12-12-sublinear-mean-logarithmic-height-relative-to-the-full-angular-budget-by-two-level-large-sieves.md). We keep the harmonic weight in both applications of the spectral inequality, including for the CM point evaluation.

## The geometric inequality with its actual weight

Use the usual unnormalized Petersson integral on $\Gamma_0(N)\backslash\mathfrak H$ at weight two. If $F(z)=\sum A_F(n)e(nz)$, then for any $L\ge1$
$$
          \sum_{L\le n\le2L}|A_F(n)|^2/n
             \ll(1+L/N)\|F\|_{\rm Pet}^2.                           \tag{2}
$$
Indeed integrate $|F(x+iy)|^2\,dx\,dy$ over $0\le x<1$, $1/L\le y\le2/L$. Each indicated Fourier coefficient contributes at least a fixed multiple of $|A_F(n)|^2/L$. For each $z=x+iy$ of the quotient, the overlap multiplicity is bounded by the number of primitive lower rows $(Nu,v)$ with $|(Nu)z+v|^2\le Ly$, up to sign. Such rows are primitive as pairs $(u,v)$ in the lattice with basis $Nz,1$ of covolume $Ny$. In any planar lattice, the number of primitive vectors in a disk centered at zero of radius $R$ is $O(1+R^2/\operatorname{covol})$. To see this, use a shortest vector of length $\lambda$, and reduce a complementary basis vector parallel to it. The spacing between rows is $d=\operatorname{covol}/\lambda\ge\sqrt3\lambda/2$. If $R<d$ only the two shortest primitive vectors on the central line can occur; otherwise there are $O(R/d)$ rows with $O(R/\lambda)$ points per row. Applying this with $R^2=Ly$ proves (2) by invariance of the weight-two density.

For a normalized newform $f$ with $\lambda_f(1)=1$ let $w_f$ be the squared first Fourier coefficient of its Petersson-unit vector. Finite-dimensional Hilbert-space duality applied to (2) gives both
$$
 \begin{split}
 \sum_f w_f\left|\sum_{n\asymp L} a_n\lambda_f(n)\right|^2
             &\ll(1+L/N)\sum_{n\asymp L}|a_n|^2,\\
 \sum_{n\asymp L}\left|\sum_f c_f\lambda_f(n)\right|^2
             &\ll(1+L/N)\sum_f |c_f|^2/w_f .                       \tag{3}
 \end{split}
$$
Here and below the displayed blocks are $[L,2L]$. Conjugating coefficients makes no difference in these norm estimates. The newforms of one exact level form an orthogonal family, so the same bound holds on any subset. At the compared levels $N=N_0\ell$, $N_0$ ranges over a fixed finite set and $\ell$ is prime to it.

## Harmonic fourth moments on the two CM packets

Retain the fixed-conductor CM flags and the finite old test spaces of the two large sieves. For a counting-orthonormal pure vector $e$ new at $\ell$ attached to $f$, the period estimate there in its harmonic normalization is
$$
            |e(x)|^2\ll w_f\sum_\chi |L(1/2,f_K\otimes\chi)|        \tag{4}
$$
at every fixed-CM-type source or target in the line counts. Indeed the counting-to-adelic square-norm conversion is $\asymp\ell^{-1}$, the adjoint denominator is $L(1,\operatorname{Ad} f)$, and the newform norm formula identifies $w_f\asymp[\ell L(1,\operatorname{Ad} f)]^{-1}$. The old local corrections are bounded above and below by fixed constants since the conductor factors there are bounded and the parameters tempered. At the Steinberg prime the adjoint Euler factor is bounded in both directions and the horizontal toric integral is bounded uniformly as verified in the two large sieves. See [Cai, Shu and Tian, §2 and Proposition 1.11](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). Thus (4) retains the actual varying adjoint factor without any lower bound for its value.

For each of the fixed class characters $\chi$ one has
$$
        \sum_f w_f |L(1/2,f_K\otimes\chi)|^2\ll(\log(2\ell))^7.    \tag{5}
$$
For detail, let $g_\chi$ be its degree-two automorphic induction. The finitely many conductors and gamma factors in the Rankin approximate functional equation have central length $\asymp\ell$, up to bounded factors. Away from the old places and $\ell$ its coefficients are the square-divisor convolution of $\lambda_f(n)\lambda_{g_\chi}(n)$ with a degree-one character on the square index $d^2$. This includes the sum of two fixed characters when $g_\chi$ is isobaric. On a dyadic block $L\le n\le2L$ the squared coefficient norm of $\lambda_{g_\chi}(n)/\sqrt n$ is $O(\log^3(2L))$, since $|\lambda_{g_\chi}(n)|^2\le d(n)^2\le d_4(n)$ and $\sum_{n\le x}d_4(n)\ll x\log^3(2x)$. For the central cutoff at $d^2n/\ell$ the same bound acquires an arbitrary fixed power of $(1+d^2L/\ell)^{-1}$. The forced prime-power sums at the finitely many omitted places have bounded total absolute central weight: all unitary coefficients are bounded by a fixed divisor function, and the sums have weights $v^{-a/2}$. One may sum over those powers by Minkowski, with the extra scaling in the cutoff only shortening the range. Finite choices of conductors may be treated separately. The dual sum obeys the same bound, with a factor of absolute value one on each form.

Taking the square root of the harmonic moment, the first inequality of (3) and Minkowski thus bound it by a constant times
$$
     \sum_{d\ge1}\frac1d
       \sum_{L=1,2,4,\ldots}
       \left(1+\frac L\ell\right)^{1/2}
       \left(1+\frac{d^2L}{\ell}\right)^{-3}\log^{3/2}(2L)
                         \ll\log^{7/2}(2\ell).
$$
For $L\le\ell$ the $d$-sum is $O(\log(2\ell))$, the number of blocks is $O(\log(2\ell))$; the blocks above $\ell$ have a geometric tail, including their displayed logarithms. This proves (5).

For the signed or absolute first-shell error $E_\ell(q)$, write $E_\ell(q)/\sqrt q=\sum_f c_f\lambda_f(q)$ as in the preceding note. Its newform coefficients are finite sums of products of the CM point evaluations entering (4). The finite old multiplicities are bounded. In (3) the dividing weight cancels one of the two copies of $w_f$ from (4); (5) gives
$$
                      \sum_{\rm new\ at\ \ell}|c_f|^2/w_f
                                             \ll\log^7(2\ell).       \tag{6}
$$
The subtracted inflated target vanishes on this part. The finitely many forms old at $\ell$ contribute $O(1/\ell)$ at each prime to the normalized error by the endpoint bounds and Deligne. Applying (3) to (6) at length $X$, and using the number $\asymp X/\log X$ of split primes, yields for $\ell<X$
$$
               \mathbb E_X |E_\ell(q)|
                   \ll\sqrt{X/\ell}\,(\log(2X))^4.                 \tag{7}
$$
Restricting to any fixed positive-proportion subfamily changes only the implied constant. We have used positivity before restricting, so this does not require a prime large sieve.

## The range that now contributes only a linear error

Take $Y=X/(\log X)^8$. By (7) and partial summation of Chebyshev's bound $\sum_{\ell\le u}\log\ell\ll u$,
$$
       \sum_{\ell\le Y}\log\ell\,\mathbb E_X|E_\ell(q)|
                                  \ll\sqrt{XY}\,(\log X)^4\ll X.
$$
Any bounded corrections from removed axes cost $O(Y)$. The sum of signed errors of all higher shells remains $O(X)$ pointwise, since such shells have $\ell\le\sqrt{10X}$, using the uniform single-shell bound of the pointwise theorem. At the small primes the mean genuine height is therefore $O(X)$, while the first shells alone recover $B_q\log Y$ of the gross budget up to an $O(X)$ mean error. The gross budget is bounded by $B_q\log X+O(X)$ and the marked calibration adds $O(\log X)$. This gives (1). The result controls divisors of global representatives of the full angular residues; large multiplicative orders of the reductions in each avoidance progression still need to be forced.
