# The entire first closed disk of the original ordinary series has a totient bound and at most one quarter of the first digits can underread the central order

On $A:y^2=x^3+225$ use the fixed rational conductor-$90$ source $G_0$ and $J_n=\partial^nG_0(O)$. At a sufficiently large ordinary $p=\pi\bar\pi$ set $e=p-1$ and let $C_p(X)=\sum a_nX^n$ be the original bounded trivial tame series at the marked prime $\pi$. Normalize $v(p)=1$. Define
$$
  b_p=\min_n(v(a_n)+n),\qquad
  N_p=\max\{n:v(a_n)+n=b_p\},\qquad d_p=\operatorname{ord}_0 C_p .
$$
Thus $b_p$ is the content valuation of $C_p(pY)$ and $N_p$ counts all zeros in $v(X)\ge1$, with multiplicities. With $\varphi$ denoting the Euler totient,
$$
         d_p\le N_p\le b_p\le(3/4+o(1))\varphi(e)
                                  \le(1/4+o(1))p.                      \tag{1}
$$
On a set of relative density one among ordinary primes the $3/4$ in (1) can be replaced by $1/2$. More precisely, the limsup of $b_p/\varphi(e)$ on that set is at most $1/2$.

This bounds underreading on all shells together. Take $h\ge0$, $1\le j\le p-1$, and $r=ep^hj$. For each $(h,j)$ take any positive multiple $s$ of $e$ with $v_p(s)=h+1$, allowing one common $s$ on a shell. Then
$$
 \#\left\{(h,j):
    v_p\left(\frac{J_sJ_{r+6}}{J_rJ_{s+6}}\right)<d_p\right\}
                                  \le N_p-d_p.                         \tag{2}
$$
The count is over arbitrarily many depths without a multiplier for the number of depths. It applies to the displayed unscaled rational ratios. The [positive tame comparison for the anticyclotomic product](2026-12-13-the-first-positive-tame-critical-value-reads-the-inverse-cm-point-digit-and-bounds-the-full-original-anticyclotomic-order.md) bounds the central multiplicity of that product. Here the period is the one-sided connected derivative of the original $G_0$, and the estimates apply to the content and all zeros of a closed disk, including possible noncentral zeros.

## The native positive-weight budget

Use either $r=1$ or any fixed prime $r\ge5$ on the progression $r\mid e$. Let $q=e/r$ (so $q=e$ at $r=1$), $U$ generate $A[\pi]$, and take $\chi=\omega^r$, with $\omega$ tautological in the chosen $p$-adic embedding. Consider the actual algebraic number
$$
             Z_{r,\chi}=\sum_{j=1}^{p-1}\chi(j)\partial^rG_0([j]U).
$$
It is an eigenvector under changes of $U$. Its absolute values above any one place of $K(\mu_q)$ are consequently independent of the extension of this place. At every finite place away from $p$ the numbers have one common denominator depending only on fixed $r$. Indeed at good reduction the prime-to-residue-characteristic $p$-torsion remains of order $p$, disjoint from the old pole reductions. A pole has order dividing $90$ even after reduction. At fixed bad places take fixed potential good reduction and clear the vertical poles of the fixed rational function $\partial^rG_0$ on that model. At $\bar\pi$ the $\pi$-torsion is étale and the values are integral. At $\pi$ they are integral as well, since the fixed function is regular on the origin disk.

All complex conjugates satisfy $|Z_{r,\chi}|\ll_r p^{(r+1)/2}$ if $r\ge2$ and $|Z_{1,\chi}|\ll p\log p$. In a complex embedding the grid is the image of $\pi^{-1}\mathcal O_K$ in the fixed torus. Every grid point has distance $\gg p^{-1/2}$ from each old pole, by multiplying the difference by $90\pi$. A disk of radius $R$ contains $O(1+pR^2)$ grid points. Summing reciprocal distances to the power $r+1$ over dyadic annuli proves both bounds.

The resolvents are nonzero also when $r=1$. To check this endpoint, expand the differentiated old zeta sum and write its lattice variable as $c=90j+\pi b+90\pi n$ with $b$ the old label. Up to nonzero constants this gives
$$
        \sum_{(c,90\pi)=1} t(c)\chi(c)c^{-r-1},
$$
where $t$ is the primitive old residue character. The six units compensate by $\chi(u)=u^r$ and $t(u)=u$. For $r\ge2$ this is an absolutely convergent nonzero Euler product. For $r=1$ use radial summation; the constant subtracted in the Weierstrass derivative expansion disappears upon summing the residue labels. Translating the center of a radial cutoff by a fixed distance changes its sum by $O_p(R^{-1})$ at radius $R$. The resulting Hecke value is at $s=1$ for the unitary ideal character $\xi((c))=t(c)\chi(c)(|c|/c)^2$, with the indicated Euler omissions. Both $L(s,\xi)$ and $L(s,\xi^2)$ are holomorphic near $s=1$: on each fixed residue coset the sum of the nonconstant angular character in a disk of radius $R$ is $O_p(R)$. Integrate over lattice cells to see this, using the zero disk integral, $O_p(R)$ boundary cells, and the $O(1/|z|)$ gradient away from the origin. Partial summation gives holomorphy for $\operatorname{Re}s>1/2$ and agreement with the radial sum at one. The Euler inequality
$$
       \zeta_K(s)^3|L(s,\xi)|^4|L(s,\xi^2)|\ge1\qquad(s>1)
$$
follows from $3+4\cos t+\cos(2t)\ge0$ at all unomitted factors; the omitted factors of $\zeta_K$ can only increase the product. The simple pole of $\zeta_K$ and holomorphy of the second character exclude a zero of $L(1,\xi)$. This argument applies at every coefficient conjugate.

At a coefficient embedding indexed by $k\in(\mathbf Z/q)^\times$ fixing $K$, the [connected finite Fourier formula](2026-12-13-two-small-positive-weight-moments-and-one-tame-jacobi-carry-give-a-quadratic-first-layer-test-for-the-original-ordinary-critical-value.md) gives
$$
 v_\pi Z_{r,\chi^k}=\{-k/q\}
  +v_\pi\int_{\mathbf Z_p^\times}\omega^{r(1-k)}(x)
                       \langle x\rangle^r\,d\nu_p(x).                 \tag{3}
$$
Indeed summing the additive characters at the connected points against $\chi^k$ gives its Gauss sum times $\chi^{-k}$ on the units and zero off the units. The invariant differential contributes only a unit. The first nonzero term in the binomial expansion of the Gauss sum in a primitive additive root minus one is at degree $[-rk]_e$, giving the displayed fraction. The residual integrals in (3) are integral. At $k=1$ the second term equals $v_\pi C_p((1+p)^r-1)\ge b_p$, since $r$ is a $p$-unit.

There are $g=\varphi(q)/2$ embeddings fixing $K=\mathbf Q(\mu_3)$, and $k\equiv1\bmod3$. The mean of $\{-k/q\}$ on these embeddings is $1/2+o(1)$ as $q\to\infty$. In fact inclusion-exclusion in any initial interval gives the uniform discrepancy $O(2^{\omega(q)})$ before division by $g$, using only divisors prime to three. Apply the product formula to $Z_{r,\chi}$, averaging over the conjugates. Above the two factors of $p$ the two base weights are $1/2$ each. One marked integral in (3) contributes at least $b_p$, all remaining such integrals contribute nonnegatively, the opposite primes contribute nonnegatively, and the external denominators have bounded logarithmic cost. The archimedean bound yields
$$
                b_p\le (r+1/2+o_r(1))\,\varphi(e/r)/2.                \tag{4}
$$
At $r=1$ this proves (1), since $6\mid e$. The integral coefficients give $N_p\le b_p$ and Weierstrass preparation on the closed unit disk gives the asserted zero count.

If $r\ge5$ is a prime divisor of $e$, then $\varphi(e/r)\le\varphi(e)/(r-1)$. Given $\epsilon>0$, choose any fixed finite set of sufficiently large primes $r$ so that the constant in (4) divided by $(r-1)$ is at most $1/2+\epsilon$ after inclusion of its factor $1/2$. For primes $p\equiv1\bmod3$ the relative density with none of these $r\mid p-1$ is $\prod_r(1-1/(r-1))$, by the Chinese remainder theorem and Dirichlet equidistribution in a fixed progression modulus. This product can be made arbitrarily small. For each fixed $\epsilon$ the upper relative density with $b_p>(1/2+\epsilon)\varphi(e)$ is therefore zero. A diagonal selection gives the stated density-one set.

## Charging an underread to one root

For $e\mid n$ the genuine unit moment is $(1-\pi^{n+1}/p)u_p^{-n}J_n$ with the ordinary marking unit $u_p$. The adjacent moment at $n+6$ is a unit, by reduction to the fixed nonzero $J_6$ outside a fixed finite set. Hence the valuation in (2) is exactly $v_p C_p(X_s)-v_p C_p(X_r)$, where $X_n=(1+p)^n-1$. The original Euler product at all the positive multiple-of-six exponents ensures every ratio is defined.

On the disk $v(X)\ge1$, the valuation of the distinguished unit in the factorization of $C_p$ is constant. Each zero at the origin contributes one to the difference, since $v(X_s)=v(X_r)+1$. A nonzero root $\alpha$ contributes nonnegatively unless $v(\alpha)=v(X_r)$ and $\alpha/p^{h+1}$ reduces to the first digit of $X_r/p^{h+1}$. The latter digit is $-j$ in $\mathbf F_p$. Each noncentral root of the disk can therefore be charged at most once over all the pairs $(h,j)$, proving (2). Neither the zero count nor this bound on underreads forces an observed jump to be at most two.
