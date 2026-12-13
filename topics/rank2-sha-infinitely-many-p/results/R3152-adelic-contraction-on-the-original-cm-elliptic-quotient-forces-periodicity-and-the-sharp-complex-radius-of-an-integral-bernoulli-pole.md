# R3152 — Adelic contraction on the original CM elliptic quotient forces periodicity and the sharp complex radius of an integral Bernoulli pole

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-adelic-contraction-on-the-original-cm-elliptic-quotient-forces-periodicity-and-the-sharp-complex-radius-of-an-integral-bernoulli-pole.md)。以下保留全部证明正文。

# Adelic contraction on the original CM elliptic quotient forces periodicity and the sharp complex radius of an integral Bernoulli pole

On $E_1:y^2=x^3+1$ take the differential $dz=dx/(2y)$, its complex period lattice $\Lambda$ and the rational coordinate $T=x^{-3}$ on $E_1/\mu_6$. Let $f(T)\in\mathbf Q[[T]]$ be integral at all but finitely many primes and have positive convergence radius at each remaining prime. Suppose the complex germ
$$
                      F(z)=f(T(\exp_{E_1}z))                            \tag{1}
$$
extends as a single-valued meromorphic function to $\mathbf C$. Then there exist an integer $r\ge1$ and a rational function $R\in\mathbf Q(T)$ such that
$$
                        F(rz)=R(T(\exp_{E_1}z)).                        \tag{2}
$$
In particular $F$ is periodic under $r\Lambda$. If $F$ is entire, it is constant. The poles of $F$ can be arbitrary. The conclusion also holds for the fixed sextic curve $E_{225}$ using $T=225/x^3$, with its own differential and periods.

For the original infinitude problem this supplies the following sufficient input. Suppose one finds a single rational germ as in (1) whose complex continuation is single-valued and meromorphic and is not periodic under any $r\Lambda$. Suppose it has positive radius at every finite place and is integral at every sufficiently large prime where the original whole usual primary is infinite. Then that fixed rank-two curve has finite whole usual primary at infinitely many different primes. The result also applies to a sixfold-invariant meromorphic quotient of entire functions whenever this quotient gives the stated rational germ at zero. It requires integrality of the rational power series in the physical coordinate, including the inert primes. The [fourth-order elliptic Bernoulli–Hurwitz test](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md) instead uses a weight-five logarithm. The [geometric-average inverse](../notes/2026-12-13-one-global-inverse-of-an-explicit-geometric-average-tests-the-original-characteristic-zero-order-at-every-prime-in-a-fixed-positive-density-class.md) allows horizontal poles in its auxiliary indeterminate. Neither is asserted to meet all the hypotheses of (1).

There is a sharp related restriction on a simultaneous correction of an ordinary Bernoulli pole. If $H(u)\in\mathbf Z[[u]]$, then the complex radius at the origin of the regular germ
$$
            \frac{1}{e^z-1}+H(e^z-1)-\frac1z                          \tag{3}
$$
is at most $2\pi$, with equality for $H=0$. More generally, an $H\in\mathbf Q[[u]]$ integral outside a fixed finite set and of positive radius at every exceptional prime gives finite radius in (3). Thus changing the bounded integral part under these finite-place conditions cannot give the Hurwitz moments Gevrey order below one. A second statement below applies to arbitrary pole order with two genuine simultaneous smoothings.

## An elementary slit-plane rationality criterion

Let $g(t)=\sum b_jt^j\in\mathbf Q[[t]]$ be integral outside a finite set $S$. Suppose that at every $p\in S$ we have $|b_j|_p\le C_p\rho_p^{-j}$ with $0<\rho_p<1$. Write $d=\prod_{p\in S}\rho_p$, taking the empty product as one. Fix $a>1$ with $a/4<d$. The exterior of the ellipse
$$
                    \xi=-\tfrac12+(w+w^{-1})/4,\qquad |w|=a,
$$
contains $\infty$ and misses $[-1,0]$. If $g(1/\xi)$ continues meromorphically from $\infty$ across the closed exterior of the ellipse, with finitely many poles there, then $g\in\mathbf Q(t)$. We may perturb $a$ within the strict inequalities to avoid a pole on the contour.

Define a complex linear functional by $L(\xi^j)=b_j$. By Cauchy's formula on a large circle, $L(B)$ is the integral of $B(\xi)g(1/\xi)d\xi/(2\pi i\xi)$. Deform to the ellipse, adding the finitely many residues in the exterior. Take a fixed monic polynomial $D(\xi)$ vanishing at these poles with their multiplicities, with $D=1$ if there are none. Let $e=\deg D$. For $j<e$ use $V_j=\xi^j$, and for $j\ge e$ use $V_j=D\,C_{j-e}$, where $C_0=1$ and $C_k=2\cdot4^{-k}{\rm T}_k(2\xi+1)$ for $k>0$, using the usual Chebyshev polynomials. These are all monic. The Chebyshev formula in $w$ gives $\sup_{\rm ellipse}|V_j|\le C(a/4)^j$, also for the finitely many first choices. All exterior residues of $L(V_iV_j)$ vanish when at least one of $i,j$ is at least $e$. Enlarge a fixed constant for the remaining finite block. Then
$$
                         |L(V_iV_j)|\le C'(a/4)^{i+j}.
$$
The two monic changes of basis preserve the leading Hankel determinant $H_n=\det(b_{i+j})_{0\le i,j<n}$, so
$$
          |H_n|_\infty\le n!(C')^n(a/4)^{n(n-1)},\qquad
          |H_n|_p\le C_p^n\rho_p^{-n(n-1)}\quad(p\in S).
$$
The finite bounds are applied to the original rational matrix. At all other primes the determinant is integral. The product formula gives $H_n=0$ for every sufficiently large $n$.

For completeness this forces a rational series using just these leading minors. Choose the largest $m$ with $H_m\ne0$, including $H_0=1$. There is a monic polynomial $P$ of degree $m$ with $L(P\xi^j)=0$ for $0\le j<m$, by the nonsingular $m$-block. If $k\ge m$ were the first index with $L(P\xi^k)\ne0$, use the basis $1,\ldots,\xi^{m-1},P,\xi P,\ldots,\xi^{k-m}P$ up to degree $k$. Its Gram matrix is block diagonal. In the last block the terms with index sum less than $k-m$ vanish, and the anti-diagonal of index sum $k-m$ has constant nonzero entries $L(P\xi^k)$. Thus $H_{k+1}\ne0$, a contradiction. All moments satisfy the linear recurrence from $P$, proving rationality over $\mathbf Q$.

## Multiplication on the actual elliptic quotient

The map $[r]$ commutes with $\mu_6$ and induces $L_r(T)\in\mathbf Q(T)$ on the quotient, with $L_r(0)=0$. Indeed over $\overline{\mathbf Q}$ the invariants of $x\mapsto\zeta_3 x$ and $y\mapsto-y$ on the function field are exactly $\overline{\mathbf Q}(x^3)$. Rationality of the maps gives descent. At all $p>3$ the germ of $L_r$ is integral for every positive integer $r$, including $p\mid r$. In the formal group take $w=x^{-1/2}$ with $w\sim -x/y$ and the compatible branch at the identity. Here $T=w^6$ and the usual parameter is $w/\sqrt{1+w^6}$. This change and its inverse are integral at odd $p$. The formal multiplication series for the integral Weierstrass model is integral, and invariance under $\mu_6$ makes $T([r])$ a series in $w^6$. Include 2 and 3 in $S$ if needed.

At every $p\in S$, including 2 and 3, fix a radius $\rho_p<1$ in the value group of $\mathbf C_p$, with the product of these radii greater than $1/2$. For a nonzero geometric $T$ in this closed disk every point above it has $|x|_p=|T|_p^{-1/3}>1$ and $|y|_p=|x|_p^{3/2}$. It lies in the Weierstrass formal group with parameter $t=-x/y$ satisfying $|t|_p=|T|_p^{1/6}$. On the identity formal group of this integral Weierstrass equation, $[p](t)=pt+O(t^2)$ with integral coefficients, also at the bad primes. Iterating contracts every fixed smaller closed disk uniformly to zero: for $v=v_p(t)>0$ the new valuation is at least $\min(1+v,2v)$. Choose $r$ divisible by sufficiently high powers of all the finitely many $p\in S$. The remaining integer factor in multiplication acts integrally. Uniform contraction sends every such lift into an arbitrarily small identity disk, where $T$ again tends to zero. Thus $L_r$ has no poles on the $T$-disk and maps it strictly inside the given positive convergence radius of $f$. The rationality of $L_r$ makes it an analytic function there without requiring a square root on the disk at 2. Taking the contraction on a slightly larger disk if necessary, $g(T)=f(L_r(T))$ satisfies the local bounds of the criterion. Elsewhere $g$ is integral.

At the complex place one has
$$
 z(w)=\int_0^w\frac{du}{\sqrt{1+u^6}}
       =w\int_0^1(1+Tt^6)^{-1/2}\,dt,\qquad w^6=T .                  \tag{4}
$$
This follows from $x=w^{-2}$, $y=-w^{-3}\sqrt{1+w^6}$. Use the branch in the $T$-plane cut along $(-\infty,-1]$. The integral factor in (4) is single-valued and holomorphic there. The six choices of $w$ multiply $z$ by sixth roots of unity, and $F$ is invariant under these multiplications by its original germ and analytic continuation. Thus $F(rz(w))$ continues $g(T)$ meromorphically to the slit plane, with the origin regular. In the inverse variable $\xi$ the closed exterior of any of the displayed ellipses, including $\infty$, is a compact subset of the domain on the Riemann sphere obtained by removing $[-1,0]$. Only finitely many poles of the continued function can occur on a neighborhood of that compact set, even when $F$ has no periodic support of poles. The rationality criterion with $a$ close to two proves $g=R\in\mathbf Q(T)$. Uniformization and the meromorphic identity theorem now give (2) on the plane. An entire doubly periodic function is constant by boundedness on a fundamental parallelogram.

For $y^2=x^3+c$ with fixed $c=225$, rescaling by $\tau^6=c$ over $\mathbf C$ replaces $z(w)$ in (4) by a fixed nonzero scalar times the same expression and leaves $T=c/x^3$ unchanged. The rational Lattès maps $L_r(T)$ therefore agree with the maps already treated. This proves the asserted extension, including at primes dividing $c$.

## The multiplicative coordinate and a sharp finite radius

For $h\in\mathbf Q[[u]]$ integral outside $S$ and of positive radius at those finitely many places, there is an integer $r$ with the following property. If the complex germ $V(z)=h(e^z-1)$ extends holomorphically to $|z|<R$ for $R>2r\log 3$, then $h((1+u)^r-1)$ is rational. As above arrange $\prod\rho_p>1/2$. The maps $u\mapsto(1+u)^{p^k}-1$ uniformly contract each smaller closed $p$-adic disk at $p$ by the same linear-term estimate. Thus a single $r$ gives the requisite finite-place bounds and all other local coefficients stay integral. If $h$ is integral everywhere, take $r=1$ and no exceptional radii. For the complex continuation in the inverse variable of the ellipse, one has
$$
   \log(1+1/\xi)=2\log\frac{w+1}{w-1}
               =4\sum_{j\ge0}\frac{w^{-(2j+1)}}{2j+1}.
$$
On $|w|\ge2$ its modulus is at most $2\log3$. Hence $V(r\log(1+1/\xi))$ satisfies the archimedean condition, proving rationality. If $V$ is entire, the rational function in $e^{z/r}$ has no poles on $\mathbf C^\times$. It is a finite Laurent polynomial in $e^{z/r}$ with rational coefficients.

For (3), apply the result to $h(u)=1+uH(u)$. If the regular germ in (3) had radius strictly greater than $2\pi r$, then $V(z)$ would be analytic there. It would equal a rational function of $e^{z/r}$, and $V(z)/(e^z-1)$ would be meromorphic and $2\pi ir$-periodic. Its pole of residue one at zero repeats at $2\pi ir$, contradicting the assumed radius of the regular germ. This gives the upper bound $2\pi r$, and proves the exact optimal constant $2\pi$ in the everywhere integral case.

## Two independent smoothings and arbitrary pole order

More generally let $b_n\in\mathbf Q$ for $n\ge1$, and fix $m\ge1$. Suppose the two germs
$$
 h_c(u)=\left.\sum_{n\ge1}(1-c^n)^m b_n\,\frac{z^n}{n!}
                                    \right|_{z=\log(1+u)},\qquad c=2,3,
$$
are integral outside a finite set and have positive local radii at all exceptional primes. If $\sum b_nz^n/n!$ is entire, both smoothed functions in $z$ are entire, being finite linear combinations of its dilates. The multiplicative result says that for $c=2,3$ their moments at all $n\ge1$ are exponential sums with finitely many rational nonzero bases. The possible base zero affects only the constant coefficient. Write the corresponding elements as $P_c$ of the group ring $\mathbf Q[\mathbf Q^\times]$, so evaluation at weight $n$ sends $[b]$ to $b^n$. Vandermonde independence on the positive integers gives the group ring identity
$$
                    (1-[3])^mP_2=(1-[2])^mP_3 .
$$
In the finitely generated Laurent ring containing both expressions, with the prime bases 2 and 3 included, the factors $1-[2]$ and $1-[3]$ are coprime in the divisibility sense. Indeed take each rational prime occurring in a numerator or denominator as an independent Laurent variable. The sign group ring splits over $\mathbf Q$ into two copies, and in each Laurent polynomial ring the two factors are distinct primes. It follows that $P_2=(1-[2])^mP$ for a finite $P$ in that group ring. Evaluating at $n>0$ yields $b_n=\sum_j d_j a_j^n$ with fixed $a_j,d_j\in\mathbf Q$. The denominators of all these moments are supported on one finite set. Conversely finite exponential sums of this form give the two local properties and an entire exponential generating function, since $(1+u)^a$ is integral at primes not dividing the denominator of a rational $a$ and has a positive radius at every prime.

Consequently two such full smoothings of a rational kernel with negative moment valuations at infinitely many distinct primes require a finite complex convergence radius for its exponential generating function (zero radius is possible). A scalar prescribed only through the separate denominators at each integer weight need not have either smoothed integral power series.
