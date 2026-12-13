# One fixed Kronecker germ bounds the global height of every ordinary angular entry and gives simultaneous units in a growing square and diagonal

Use the original curve $E:y^2=x^3+225$, the fixed old residues $r_P$ and the algebraic numbers $b_{k,r}$ in the [ordinary reciprocal square](2026-12-13-the-entire-growing-square-of-ordinary-angular-derivatives-is-reciprocal-and-its-prime-antidiagonal-reads-every-interior-critical-value-of-one-original-hecke-power.md). For all $k,r\ge1$ these numbers belong to one fixed number field $F$ and satisfy the absolute logarithmic height bound
$$
                  h(b_{k,r})\ll (k+r+1)\log(2+k+r).                    \tag{1}
$$
Consequently there is a single relative-density-one set of ordinary primes on which both of the following hold at once, at every place above the marked prime.

* In the entire square $1\le k,r\le p^{1/3}/\log p$, every nonzero characteristic-zero $b_{k,r}$ gives a unit in the actual angular reading $S_{k,r}=\sum_j j^r\partial^kG([j]V)$ in the permitted class $6\mid k+r$. This includes all its off-diagonal entries in that class.
* On the longer diagonal $1\le k\le\sqrt p/\log p$ with $3\mid k$, the same statement holds for every nonzero central coefficient $b_{k,k}$. The zero pattern there is exactly its characteristic-zero zero pattern.

All implied constants and exceptional fields are fixed for the original source.

## Generating the exact old coefficient

Let $\sigma$ be the Weierstrass sigma function of the fixed hexagonal lattice with $\sigma'(0)=1$, let $\zeta=\sigma'/\sigma$, and put $A=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. The holomorphic two-variable germ needed here is
$$
 {\cal H}(z,w)=\frac{w}{\sigma(w)}\sum_P r_P
       \frac{\sigma(P+z+w)}{\sigma(P+z)}
                               \exp(-w\bar P/A).
$$
In these coordinates
$$
                 b_{k,r}= k!r!\,[z^k w^{r+1}]{\cal H}(z,w).            \tag{2}
$$
The underlying theta generating function for Eisenstein–Kronecker numbers is classical. See Bannai and Kobayashi, [Algebraic theta functions and the $p$-adic interpolation of Eisenstein–Kronecker numbers](https://arxiv.org/abs/math/0610163).

To check (2) for the particular pure component used here, restore $\exp(-w\bar z/A)$ in the germ and divide by $w$. The resulting function is elliptic in $z$ because the hexagonal lattice has quasi-period $\eta_\lambda=\bar\lambda/A$. At $-P$, the principal part of its $r$th $w$ derivative at zero is $(-1)^r r_P(\bar z/A)^r/z$ in the local coordinate. The possible $w^{-1}$ term has no effect on this coefficient, equivalently take $r!$ times its $w^r$ Laurent coefficient. The difference from the corresponding old pure component is smooth periodic polyanalytic, hence constant by Fourier expansion. Taking $k\ge1$ holomorphic derivatives eliminates that constant and gives exactly the component with pole exponent $k+1$. Indeed differentiation of a pure component shifts its trace eigenvalue by $\delta^k$. At $O$, taking the holomorphic derivative means setting $\bar z=0$. This proves (2).

## Coefficients at all finite places

Choose $F$ to contain the old coordinates, residues and $E_1^*(P)=\zeta(P)-\bar P/A$. Although $\bar P/A$ appears separately in the displayed complex expression, the logarithm of its shifted sigma quotient is the algebraic formal series
$$
   \int_0^w\left(E_1^*(P)-\int_0^{z+t}x(P+u)\,du\right)dt.            \tag{3}
$$
Here $x=\wp$ and the invariant differential is $dz=dx/(2y)$. Formula (3) proves descent of the germ once $w/\sigma(w)$ is expanded at zero.

At every sufficiently large rational prime $\ell$, normalize $v(\ell)=1$ at any place of $F$ above $\ell$. A useful coefficient bound for a power series is $v(a_I)\ge-c|I|/(\ell-1)$ in total degree $|I|$, with integral constant. This bound is preserved under sums and products with the same $c$, under inversion of a series with unit constant, and under substitution of a sum of variables for a variable. An antiderivative with zero constant raises $c$ by at most one since $v_\ell(i)\le (i-1)/(\ell-1)$. Exponentiating a series of zero constant also raises it by at most one, using $v_\ell(j!)\le j/(\ell-1)$.

For (3), the coefficients of $x(P+u)$ are $\partial^i x(P)/i!$. Iterated invariant derivatives are integral at $P$ outside a fixed finite set: $\partial x=2y$ and $\partial y=3x^2$ in the chosen model. Thus start with $c=1$. The two integrations and the exponential give $c=4$.

For the unshifted factor, write $z(s)=\int_0^s(1+225v^6)^{-1/2}dv$ in the parameter $s=x^{-1/2}$ with the chosen sign. The normalized series $z(s)/s$ has $c=1$ since $v_\ell(i+1)\le i/(\ell-1)$. So does its compositional inverse in the form $s(z)/z$: in the recursion for the coefficient of degree $i$ of the normalized inverse, each product of normalized coefficients has indices of total weight $i$, and the leading coefficient is one. Hence $z^2x(z)$ has $c=1$. Integrating $\zeta'=-x$ after removing the principal terms gives $c\le2$ for $z\zeta(z)$. The normalization has no integration constant and the Laurent pole causes only a divisor $i-1$ at relative degree $i\ge2$. Integrating $\zeta-1/z$ gives $c\le3$ for $\log(\sigma(z)/z)$. Exponentiating its negative gives $c\le4$ for $z/\sigma(z)$.

Combining the two factors therefore gives at every such place
$$
       v([z^k w^{r+1}]{\cal H})\ge -4(k+r+1)/(\ell-1).               \tag{4}
$$
All coefficients through total degree $d$ are integral at these places when $\ell>d+2$, by the same recursions: no integer denominator in the displayed constructions through this degree has a prime divisor larger than $d+2$. At each of the fixed exceptional places there is a lower bound $-C_v(d+1)$. For instance rescale the additive variables by a fixed local scalar to make the algebraic expansions and both shifted-coordinate initial values bounded; derivatives of $x(P)$ have weighted polynomial degree $i+2$ in the fixed coordinates and the model coefficients, with integer coefficients. Integration, inversion and exponentiation then cost at most a fixed linear valuation in total degree there as well. For the unshifted binomial at $2$ its denominators likewise cost only a fixed linear valuation. The finitely many $r_P$ are absorbed in the constant. This proves the claimed fixed-field assertion and controls all finite denominators even at inert primes. Multiplication by $k!r!$ in (2) introduces none.

Under each complex embedding, the algebraic Taylor data again define analytic germs of positive radius: the expansions of $x$ solve the same elliptic differential equation with conjugate old coordinates, the other series arise by analytic integrations and exponentiation near zero. Cauchy's bounds and the factorials in (2) give $\log^+|\tau b_{k,r}|\ll d\log(2d)$. Summing (4) over primes up to $d+2$ gives the same bound for all finite denominators, using $\sum_{\ell\le d+2}\log\ell/(\ell-1)\ll\log(2d)$. This proves (1).

## Simultaneous reductions

For $X\le p\le2X$ a nonzero $b_{k,r}$ can fail to be a unit at some place above at most $O((k+r+1)\log(2+k+r)/\log X)$ rational primes in this interval, by (1) for both $b_{k,r}$ and its inverse and the fixed degree of $F$. Summing over $k,r\le K$ costs $O(K^3\log(2K)/\log X)$ exceptional primes. On the diagonal up to $D$ the cost is $O(D^2\log(2D)/\log X)$. Taking $K=(2X)^{1/3}/\log X$ and $D=\sqrt{2X}/\log X$ gives a combined $O(X/(\log X)^2)$ exceptions in each dyadic interval. The ordinary reciprocal-square formula then identifies the remaining units with the actual untranslated readings, simultaneously in both ranges. In the diagonal assertion the normalized coefficients in question are the values of $L^{(90)}(\bar\psi^{2k+1},k+1)$. The argument gives no uniform integrality or nonvanishing assertion at $k=(p-1)/2$.
