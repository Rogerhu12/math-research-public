# R1. Uniform content-sensitive finite windows for the original rectangular ideal

**Proved intermediate result.** Use exactly the original marked Kronecker germ and shared integral dilation lattice of [053b R50](../../Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md), commit 4b990d787ee8e355503545e414bca5718fd7b3ed. The [exact-slope supplement](../../Astra-ShaPair-053b0974-20261205/results/R50-supplement-exact-arithmetic-slope-of-the-global-original-jet-ideal.md), commit 58ba501bdd1700942d25fbdf509403251b519cb6, already proves the fixed-prime slope with prime-dependent error. We prove the new prime-uniform finite-window profile, including the actual cubic residue, and an explicit first-occurrence threshold. Infinite support is not proved.

## 1. Content and statement

Retain R50's good split study primes, excluding its fixed finite exceptional set, with $p\ge5$. At either Gaussian place $\mathfrak p$ over $p$, denote by $\mu$ the actual integral centered marked Amice measure for $J_d$ after the integral Igusa coordinate changes of R50(4)–(6); absorb its prescribed unit scalar and unit label changes into $\mu$. Write $W$ for the complete unramified coefficient ring and normalize $v_p(p)=1$. For $x$ a unit let $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$, and define
$$
 \phi_s(x)=1_{\mathbf Z_p^\times}(x)\binom{\ell(x)}s,\qquad
 c_{ab}=\int\phi_a(v)\phi_b(z)\,d\mu(v,z),\qquad
 \nu=\nu_{\mathfrak p,d}=\min_{0\le a\le2,\ 0\le b\le1}v_p(c_{ab}).
$$
The functions are defined to be zero on nonunits, including zero. R50's unconditional order two makes the constant and linear coefficients zero; only $c_{20},c_{11},c_{21}$ enter the minimum. The cubic coefficient cannot be omitted for the content upper bound. R50(6) and its original usual-primary comparison imply $\nu=\infty$ exactly when the original usual primary group is infinite: usual infinitude gives order at least four, and at a finite usual prime at least one of the actual quadratic coefficients is nonzero. The content is not being identified with the order of Sha.

Let $m=\min(N,M)$, $\lambda=v_{\mathfrak p}(\mathfrak b_{N,M,d})$. For $m\ge p-1$ put $x=m/(p-1)$ and
$$
 E_p(m)=\max(0,\lceil x-4-3\log_p(1+x)\rceil),\qquad
 D_p(m)=v_p(m!)+3(1+\lfloor\log_p x\rfloor).
$$
For $m<p-1$ put both equal to zero. With $[u]_+=\max(0,u)$ and $[u-\infty]_+=0$, the assertion is
$$
 \boxed{[E_p(m)-\nu]_+\le\lambda\le[D_p(m)-\nu]_+.} \tag{1}
$$
In particular, for $m\ge p-1$,
$$
 \boxed{|\lambda-[m/(p-1)-\nu]_+|\le 4+3\log_p(1+m/(p-1)).} \tag{2}
$$
All bounds are simultaneous at all eligible primes, all rectangles and both original rows. For $m<p-1$ the exponent is zero.

## 2. Actual content controls the upper bound

On the unit square use the completed group algebra of $(\mathbf Z_p^\times)^2$. At a fixed $p$ choose a topological generator $g$ of $\mathbf Z_p^\times$. R50(C) identifies the local finite pooled images with the third and second powers of its actual dilation difference $D_g=[g]^*-1$. If $g$ is not globally allowed at a later finite window, compare with an allowed generator by the closed-image argument in R50(C) in both directions. On each nonprincipal tame pair one of the two differences is a unit, so that component is in the sum of the two images. On the principal pair, with variables $S,T$ for the generators $1+p$, the images are the ideals $(S^3)$ and $(T^2)$, since the principal exponent of $g$ is a unit. The original principal series has coefficients $c_{ab}$ by binomial expansion. Thus modulo $(S^3,T^2)$ its residue is precisely $\sum_{a\le2,b\le1}c_{ab}S^aT^b$. Subtract $p^\nu$ times the polynomial with coefficients $c_{ab}/p^\nu$ in the principal component; the complement belongs to the sum of the specified two images with integral preimages. If $\nu=\infty$, subtract nothing.

Extend by the same two centered strip laws of R50(5),(6), not a different measure. In R50's naming convention write $\eta=\epsilon/\pi$ (unit), $L_1(v,z)=(\bar\pi v,\pi^{-1}z)$, $L_2(v,z)=(\pi^{-1}v,\bar\pi z)$. The extension of a bounded integral unit-square measure $\gamma$ on a continuous test $h$ is
$$
 \sum_{i,j\ge0}\eta^{i+j}\int h^{++}(L_1^iL_2^j(v,z))\,d\gamma,\quad
 h^{++}(v,z)=h(v,z)-h(0,z)-h(v,0)+h(0,0).
$$
Uniform continuity makes the summands tend uniformly to zero as $\max(i,j)\to\infty$, so the extension is integral, centered and commutes with both true differences. R50's two strip laws identify this extension of the actual unit-square restriction with the actual full centered source. Transporting back by the integral Igusa charts therefore gives
$$
 J_d=p^\nu R+D_{g,1}^3 A+D_{g,2}^2 B,\qquad R,A,B\in twW[[t,w]],
$$
with only the last two terms when $\nu=\infty$.

The argument of R50(D), using integral raw derivatives and the signed Stirling change of coordinates, gives $p^{D_p(m)}$ annihilating the entire integral quotient, not just $J_d$. For $m<p-1$ the shorter axis difference is invertible on all positive degrees, since $g^k-1$ is a unit there. Thus the displayed identity gives the upper bound in (1) for the same actual lattice. All calculations descend from $W$ by the finite Smith normal form over the completed Gaussian DVR, which is unchanged on unramified extension.

## 3. Explicit uniform Mahler bound

For $s=0,1,2$, write $\phi_s(x)=\sum_{n\ge0}a_{s,n}\binom{x}{n}$. We prove
$$
 v_p(a_{s,n})\ge\max\{0,n/(p-1)-4-3\log_p(1+n/p)\}. \tag{3}
$$
On a cell $x=r+py$ with $1\le r<p$, expand
$$
 \ell(r+py)=\ell(r)+\sum_{k\ge1}
  \frac{(-1)^{k+1}p^k}{kr^k\log_p(1+p)}y^k .
$$
The constant is integral and the positive coefficient has valuation $k-1-v_p(k)$. The coefficient $b_k$ of $y^k$ in its binomial polynomial of degree $s\le2$ thus has valuation at least $k-2-2\log_p(k+1)$ for $k\ge1$: every product term has at most two positive indices summing to $k$, and $2$ is a unit. Its constant is integral. This real lower bound increases for $k\ge1$ when $p\ge5$. The series converge uniformly on each cell. For local Mahler coefficients $u_j$ the integer Stirling expansion of $y^k$ gives
$$
 u_j=j!\sum_{k\ge j}b_k {k\brace j}.
$$
It follows by uniform convergence or finite differences that $v_p(u_j)\ge j+v_p(j!)-2-2\log_p(j+1)$ for $j\ge1$; $u_0$ is integral. Legendre's formula and $s_p(j)/(p-1)\le1+\log_p(j+1)$ give for all $j\ge0$
$$
 v_p(u_j)\ge j+j/(p-1)-3-3\log_p(j+1). \tag{4}
$$

The global Newton transform $(1+T)^{-1}\sum_{x\ge0}f(x)(T/(1+T))^x$ follows from binomial inversion on nonnegative integers. For the cell function $1_{x\equiv r\bmod p}\binom{(x-r)/p}j$, it is exactly
$$
 \frac{T^{r+pj}(1+T)^{p-r-1}}{((1+T)^p-T^p)^{j+1}}, \tag{5}
$$
by the geometric binomial sum. The base of the denominator is $1+pU(T)$, where $U$ is integral, has degree at most $p-1$, and has zero constant. The coefficient of degree $h$ in its negative integral power has valuation at least $\lceil h/(p-1)\rceil$, since at least that many factors $pU$ are needed. At degree $n$ in (5), the numerator has degree $pj+p-1$, so its contribution has valuation at least $n/(p-1)-pj/(p-1)-1$ (also valid if this real bound is negative). Only $j$ with $r+pj\le n$ contribute. Multiplying by (4), the terms $j+j/(p-1)-pj/(p-1)$ cancel exactly. Summing over the finitely many $r,j$ at degree $n$ gives the real bound in (3), since $j\le n/p$. Integrality also follows from finite differences of the integer-valued functions. These global coefficients indeed give the actual Mahler expansions: the bounds tend to infinity, so the series converge uniformly, agree at nonnegative integers by binomial inversion, and hence agree on $\mathbf Z_p$ by density.

For $n\ge m\ge p-1$, the expression $n/(p-1)-4-3\log_p(1+n/p)$ increases (its derivative is $1/(p-1)-3/((p+n)\log p)>0$). Its value at $m$ is at least $x-4-3\log_p(1+x)$. The uniform truncation error at degree $m$ of each $\phi_s$ therefore belongs to $p^{E_p(m)}\mathbf Z_p$, using the integrality of all binomial functions. For smaller $m$ the trivial integral error suffices. All truncations vanish at zero, as their constant Mahler coefficient is zero.

## 4. The lower bound in the same finite quotient

For finite $\nu$ select a pair $(a,b)$ attaining its minimum in the actual quotient. The test $h(v,z)=\phi_a(v)\phi_b(z)$ is annihilated by the adjoint third difference in the first coordinate and second difference in the second coordinate for every permitted unit dilation: multiplication translates $\ell$ by a constant on units, the relevant degrees are at most two and one, and the nonunit locus is preserved. Its integral against the actual source has valuation $\nu$. In particular this includes the test $\phi_2(v)\phi_1(z)$ for the cubic coefficient, unlike the previous fixed-prime argument using only quadratic tests.

Truncate the two Mahler series at $N,M$ and multiply them. The resulting test $h_{N,M}$ is integral, vanishes on both axes, and differs uniformly from $h$ by a multiple of $p^{E_p(m)}$. It is an integral functional on the positive finite Amice jet and hence on the original native jet by the integral Igusa maps. When $E_p(m)>\nu$, its value on the actual source has valuation exactly $\nu$. On the actual image lattice its value is in $p^{E_p(m)}W$: lift the finite integral preimages to full integral series (e.g. zero extend the Amice coefficients), use the exact adjoint annihilation on their bounded measures and then the uniform error. The finite test depends only on the given finite jet, regardless of lifts. This applies to the entire pooled lattice by R50(C).

If a scalar puts the original source jet in the image, its valuation plus $\nu$ must be at least $E_p(m)$. The lower bound is trivial if $E_p(m)\le\nu$. This proves (1); (2) follows from $D_p(m)\le x+3+3\log_p x$ and the 1-Lipschitz property of positive part.

## 5. First occurrence and global formula

For finite $\nu$, let $m_{\mathfrak p,d}$ be the first positive square side for which the original ideal has nonzero exponent. Then
$$
 \boxed{|m_{\mathfrak p,d}/(p-1)-\nu|\le21(1+\log_p(\nu+2)).} \tag{6}
$$
Indeed no side below $p-1$ detects anything. If $x=m_{\mathfrak p,d}/(p-1)\le\nu$, (1) requires $x+3+3\log_p x>\nu$, proving the lower side. Otherwise that side is automatic. For the upper side take $x_0=\nu+20(1+\log_p(\nu+2))$ and $m=\lceil(p-1)x_0\rceil$. Since $20/(\nu+2)\le10$ and $\log_p t/t\le1/(e\log5)$ for $t\ge2$, one has $1+x_0\le16(\nu+2)$. Consequently $x_0-4-3\log_p(1+x_0)>\nu$, using $20-4-3\log_5 16>0$. The expression increases for $x\ge1$, so rounding up preserves the inequality. This square has $E_p(m)>\nu$ and detects the source by (1); rounding costs at most $1/(p-1)$. This proves (6) with a prime-independent constant.

For all rectangles the **finite-window** norm formula is
$$
 \log\mathrm N_{K/\mathbf Q}\mathfrak b_{N,M,d}=
 \sum_{\substack{p\in\mathcal P\\p-1\le m}}\ \sum_{\mathfrak p\mid p}
   [m/(p-1)-\nu_{\mathfrak p,d}]_+\log p+O(m). \tag{7}
$$
The constant is absolute: sum (2), use Chebyshev's $\sum_{p\le m+1}\log p=O(m)$, and bound the other sum by $\sum_{k=1}^m\log(1+m/k)=\log\binom{2m}m\le2m\log2$. The two places are kept separately. For the intersection of the two actual ideals the same formula uses the minimum of their contents at each place, since the local exponent of the intersection is the maximum. One may omit infinite contents from the error sum; in particular fixed finite support gives error $O_S(\log(m+2))$. For fixed $p$, (2) recovers the previously proved exact slope. 

This does not independently bound (7)'s unknown main term below or prove infinitely many finite contents. The novelty is the explicit uniform errors, the full cubic-inclusive content in the upper bound, and the essentially linear onset in the unknown content. Prior fixed-prime slope and the weighted-series characterization already belong to R50. Both original Sha goals remain open; an independent input on infinitely many original contents, or an independent lower bound outside each fixed finite support of the same ideal, is still required.
