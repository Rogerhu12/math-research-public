# R1771 — One fixed harmonic Cauchy matrix for the cubic supersingular trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)。以下保留全部证明正文。

# One fixed harmonic Cauchy matrix for the cubic supersingular trace

Use the original weight-$p+3$ form $M_c$ and the [supersingular test](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md) for $E:y^2=x^3+225$. Write $K=\mathbf Q(\sqrt{-3})$ and take sufficiently large inert primes $p$. Use a fixed principal level divisible by two and all the old levels, with connected curve $X$ as in that test. Here we give a characteristic-zero formula valid at every one of these primes. Its matrix is
$$
 \mathcal K_{jk}=\frac{H_j-H_k}{j+k+1},\qquad
 H_i=\sum_{l=1}^{i}\frac1l,\quad H_0=0
                         \qquad (j,k\ge0).                           \tag{1}
$$
There is no dependence on $p$ in (1). We also give a reduction with no divisions by $p$ at all.

Let $x=\lambda$ on $X(2)$, with cusps $0,1,\infty$ and with $x=0$ at the standard $q$-expansion. Put $D=x(1-x)$ and use the weight-two section $B$ corresponding to $2\,dx/D$ under Kodaira–Spencer. It has expansion starting with one since $x$ has order one in $q^{1/2}$. All even-weight calculations descend through the ineffective sign of level two. Write
$$
      J_n(x)=P_n(1-2x)=\sum_{j=0}^n a_{n,j}x^j,\qquad
      a_{n,j}=(-1)^j\binom n j\binom{n+j}j
$$
for the shifted Legendre polynomial. Fix a weight-two cusp form $\phi$ on $X$ defined over a fixed number field and integral outside a fixed set, for instance a member of the old CM space. Let $\mathrm{Tr}$ denote field trace from $X$ to the $x$-line. Use all sheets with multiplicity one over a noncuspidal point.

For **every** integer $n\ge1$ form the binary harmonic input $M_c^*(n)$ by using in place of the divided form $h_a$ the series
$$
          h^*_{n,a}=\sum_{\alpha\equiv a\bmod180}
                       (\alpha^{2n+2}-\bar\alpha^{2n+2})q^{N\alpha}.
$$
Keep the same $g_b,w_c$ in the two terms of $M_c$. Compute
$$
  U_{n,c,\phi}(x)=
       \frac1D\operatorname{Tr}\left(\frac{M_c^*(n)\phi^{2n+1}}
                                               {B^{3n+3}}\right)
       =\sum_{k=0}^{3n} u_{n,k}x^k .
                                                                    \tag{2}
$$
This is a polynomial. All factors before tracing have fixed level, and the weights in the ratio agree. The differential $2\,dx/D$ as a section of the logarithmic cotangent bundle has its only zero at $\infty$, of order one. Thus the trace before dividing by $D$ has no finite poles. It vanishes at $0,1$ by cuspidality and has order of pole at most $3n+2$ at $\infty$, since the numerator vanishes at every cusp above it. Here an order strictly smaller than $3n+3$ in the base parameter suffices, since the trace has integral orders. This proves (2).

For $n=(p-1)/2$ one has $u_{n,k}/p$ integral at every chosen good place over $p$. The trace and division in (2) commute with reduction after this scalar division. Indeed the divided harmonic inputs are integral sections by the binary theta calculation, and the map over the noncuspidal line is finite étale after fixed exclusions. Thus the polynomial divided by $p$ has no vertical pole by testing over the generic point of this line. The reductions at smooth noncuspidal points are the fiber sums. In particular, if $\phi$ reduces into the kernel of Cartier, the scalar of (1) of the supersingular test satisfies
$$
 \boxed{\quad
     \mathcal B_{p,c}(\bar\phi)
       =\overline{\frac{16}{p}
              \sum_{k=0}^{3n}u_{n,k}
                        \sum_{j=0}^n a_{n,j}\mathcal K_{jk}} .
          \quad}                                                    \tag{3}
$$
The bar means reduction **after** forming the indicated rational combinations in the coefficient field. For each $k$ the inner sum is integral at $p$. In particular a nonzero value in (3) certifies finiteness of the original usual primary. For the vanishing test it is enough to take a fixed basis of the CM factor occurring there, with duality understood on its isogeny summand. Indeed one can choose the complement by the polarization of the Jacobian. The map sending a Cartier-kernel differential to its class of polar parts in the preceding proof is additive and Frobenius-semilinear up to inversion. It is functorial for pullbacks by the construction with rational primitives, and an isomorphism onto the Frobenius kernel by the same construction and the $p$-basis criterion. More explicitly one may take the CM subspace spanned by pullbacks from the elliptic factors over a fixed number field. The induced map from a product of these curves onto the CM factor is an isogeny after selecting independent factors. Their differentials and $H^1(\mathcal O)$ are entirely in the respective kernels at inert primes, and their two images pair perfectly on the summand by the polarization up to the fixed isogeny degree. Alternatively allow every holomorphic Cartier-kernel vector in characteristic $p$ by using the reduced polynomial construction directly.

## The trace with its full weights

On the Legendre chart the Hasse invariant is
$$
                           A=B^n J_n(x)\pmod p .
$$
Indeed $A/B^n$ is polynomial of degree at most $n$ and has the $n$ simple roots of the Legendre Hasse polynomial $\sum_{j=0}^n\binom nj^2x^j$. This follows by the same extraction from the cubic as in the supersingular test. Since $-1-n=n\bmod p$ this is the reduction of $J_n$, and both constant terms at $x=0$ equal one. Thus on the supersingular divisor
$$
                         A'=B^{n+1} D J_n'/2 .
$$
Consequently the sum on $X$ is exactly eight times
$$
             \sum_{J_n(r)=0}\frac{\bar U(r)}{D(r)^2 J_n'(r)^3},
                  \qquad \bar U=\overline{U_{n,c,\phi}/p}.           \tag{4}
$$
In particular the summand has the cube of the derivative. A first-order Lagrange formula without the other two factors would give a different linear functional.

## A characteristic-zero identity

Put $J=J_n$ and
$$
         L(x)=\int_0^1\frac{J(t)-J(x)}{t-x}\,dt,\qquad
         V(x)=\sum_{i\ge1}\frac{x^{-i}}i .
$$
At every root $r$ of $J$ one has $L(r)=1/(D(r)J'(r))$. For a direct proof use the operator $\mathcal D=(D\,d/dx)'$ in the Legendre equation, so $\mathcal D J=-n(n+1)J$. The kernel $1/(x-t)$ has equal $\mathcal D_x$ and $\mathcal D_t$ actions by direct differentiation. Hence
$$
             Y=J V-L=\int_0^1\frac{J(t)}{x-t}\,dt
$$
is a second solution by integration by parts, first for real $x>1$. The Wronskian $D(JY'-J'Y)$ is constant. Since $V' =1/D$, its expression is $J^2+D(J'L-JL')$, a polynomial with value one at $0$. Evaluation at $r$ proves the assertion. The polynomial $L$ is integral away from the denominators $1,\ldots,n$.

For $\deg U\le3n$ the sum in (4) over characteristic zero is the coefficient of $x^{-1}$ at infinity of $UL^2/J$. Indeed the only finite poles are at the simple roots of $J$, with exactly the indicated residues. The Rodrigues formula
$$
              J_n(t)=\frac1{n!}\left(\frac{d}{dt}\right)^n
                                        (t^n(1-t)^n)
$$
gives $\int_0^1 J(t)t^i\,dt=0$ for $0\le i<n$. Hence $Y=O(x^{-n-1})$ at infinity and
$$
  [x^{-1}]\frac{UL^2}{J}
            =[x^{-1}]U(2LV-JV^2).                                 \tag{5}
$$
In fact the discarded term $UY^2/J$ is $O(x^{-2})$ even at degree $3n$. At $U=x^k$ the contribution of $2LV$ from the $j$th monomial in $J$ is
$$
  2a_{n,j}\sum_{i=0}^{j-1}\frac1{(j-i)(k+i+1)}
    =2a_{n,j}\frac{H_j+H_{j+k}-H_k}{j+k+1}.
$$
The $JV^2$ contribution to be subtracted is $2a_{n,j}H_{j+k}/(j+k+1)$. This proves the matrix identity giving (3). Integrality of each inner sum follows immediately from the left side of (5) for $U=x^k$, since the leading coefficient $(-1)^n\binom{2n}n$ of $J$ is a $p$-unit. Reduction of the residues commutes with the sum because $J$ has separable reduction of the same degree with neither endpoint a root. This justifies reduction in (3) including the apparent singular anti-diagonals.

## A division-free reduction at the native prime

One may replace $V$ in the right side of (5) by just $V_0=\sum_{i=1}^{2n}x^{-i}/i$. In fact $J(V-V_0)=O(x^{-n-1})$, so $J V_0-L$ still has the same sufficient order. This proof works over the rationals before reduction. Thus with $\ell(x)=\sum_{i=1}^{p-1}x^i/i$ one can use $V_0\equiv-x^{-p}\ell(x)$ and obtain
$$
   \mathcal B_{p,c}(\bar\phi)
       = -16[x^{p-1}]\bar U L\ell
          -8[x^{2p-1}]\bar U J\ell^2 .                             \tag{6}
$$
Every coefficient operation on the right is now over the residue field. The complete shifted numerator and both terms are required. The identity (5) holds for every polynomial of the allowed degree. The extra arithmetic assertion under infinitude of the original primary is the vanishing of (3) for the actual inputs (2). Establishing a failure of that vanishing for infinitely many inert primes remains necessary for this approach.
