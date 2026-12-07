# Bounded depth of finitely many fixed algebraic logarithms on a prescribed set of primes

Let $L/\mathbf Q$ be a fixed finite Galois extension. Normalize $v_{\mathfrak p}(p)=1$ at every unramified prime above $p$. The logarithm of a local unit is the branch vanishing at roots of unity. Fix $\gamma_1,\ldots,\gamma_r\in L^\times$ of infinite multiplicative order. Discard the finite set of ramified primes, $2$, and primes where any $\gamma_i$ is not a unit. Write $\vartheta_A(X)=\sum_{p\le X,\,p\in A}\log p$.

**Proposition.** Given $\epsilon>0$ there is an integer $S$ depending only on $\epsilon,L,\gamma_1,\ldots,\gamma_r$ such that
$$
\limsup_{X\longrightarrow\infty}\frac{\vartheta_{\{p:\ \exists i,\mathfrak p\mid p,\ v_{\mathfrak p}(\log_p\gamma_i)\ge S\}}(X)}{X}<\epsilon.
$$
The same upper bound holds for the upper natural density among the rational primes. Thus on any fixed Chebotarev set of positive density $\delta$, one can secure simultaneous depth $<S$ at all markings and embeddings on a set of lower prime density at least $\delta-\epsilon$.

The proof adapts the determinant of [Jaswal, sections 4, 5 and 6.4](https://manvirjaswal.github.io/papers/largest-prime-factor/jaswal-largest-prime-factor.pdf), whose stated cases are positive rationals and quadratic elements of norm one. The Frobenius action on the negative indices below covers arbitrary algebraic numbers. We give all details needed for the qualitative bound.

## Reduction to two sites

It suffices to treat one $\gamma$ and one $\sigma\in\mathrm{Gal}(L/\mathbf Q)$, and to count rational primes admitting at least one $\mathfrak p$ with Frobenius $\sigma$ and $v_{\mathfrak p}(\log_p\gamma)\ge S$. The number of these choices is fixed. At such an unramified $\mathfrak p$ the Frobenius extends isometrically to $L_{\mathfrak p}$. Thus $\gamma^p/\sigma(\gamma)$ belongs to $1+p\mathcal O_{\mathfrak p}$, and
$$
v_{\mathfrak p}(\gamma^p/\sigma(\gamma)-1)
=v_{\mathfrak p}\bigl(p\log_p\gamma-\sigma(\log_p\gamma)\bigr)
=v_{\mathfrak p}(\log_p\gamma).
\tag{1}
$$
The first equality uses the isometry for the logarithm on $1+p\mathcal O_{\mathfrak p}$ at odd unramified primes. The last uses valuations differing by one. The logarithm is nonzero because its kernel on local units is the finite group of roots of unity.

Fix integers $d\ge8$ and $S\ge1$. Take integral $Y$ tending to infinity with these parameters fixed. The sites are the $4Y$ integers from $-2Y$ through $2Y-1$. Write $g_b=\gamma^b$ for $0\le b<d$, and put
$$
u_b(x)=\begin{cases}g_b^x&x\ge0,\\g_b^x\sigma(g_b)&x<0.\end{cases}
$$
The $g_b$ are distinct. Define
$$
A=\left\lfloor\frac{2S(2Y-d+1)-1}{d}\right\rfloor,\quad
N=A+1,\quad W=dN,\quad k=\lceil N/S\rceil,\quad l=\mathrm{lcm}(1,\ldots,k).
$$
Then $0\le4SY-W\le2Sd$ for large $Y$, and $k/Y\to4/d$. In particular $k<Y$. For $i=0,\ldots,N-1$ use the degree-$i$ polynomial
$$
F_i(X)=\binom Xk^{\lfloor i/k\rfloor}\binom X{i\bmod k}.
$$
The nonconstant binomial factors number at most $S$.

Choose a positive integer $D$ so that $D$ times each of $\gamma,\gamma^{-1},\sigma(\gamma)$ is an algebraic integer. Multiply every row by the same scalar $D^{(2Y+1)d}$ and call the resulting matrix $M$. Before this multiplication its entry in row $(x,j)$ and column $(b,i)$ is
$$
u_b(x)[U^j]F_i(x+lU),\qquad 0\le j<S.
\tag{2}
$$
Every entry of $M$ is integral. Indeed $\binom{x+lU}{h}\in\mathbf Z[U]$ for $h\le k$ by Vandermonde and $\binom{lU}{v}=(lU/v)\prod_{w=1}^{v-1}(lU/w-1)$. The common multiplier clears the exponential denominators. We omit primes dividing $D$.

## A nonzero minor and its height

The columns of (2) are independent. Otherwise choose a relation with nonzero polynomials $Q_b$ of degree $\le A$ on a set $B$ of $d'$ columns of exponential bases. At every site $x$ the polynomial $\sum_{b\in B}u_b(x)Q_b(X)$ vanishes to order $S$ at $x$. Consider
$$
P(X)=\det(g_b^e Q_b(X+e))_{0\le e<d',\,b\in B}.
$$
Its leading coefficient is the product of the leading coefficients of the $Q_b$ times the Vandermonde determinant in the $g_b$, hence it is nonzero. At every $x$ for which $x,\ldots,x+d'-1$ lie in the same half of the sites, multiply each column by $u_b(x)$ and replace any column by the sum of the columns. Its $e$th entry is divisible by $(X-x)^S$ because $u_b(x+e)=u_b(x)g_b^e$. Thus the determinant has at least $2(2Y-d'+1)S$ zeros with multiplicity. This exceeds $d'A$ by the definition of $A$. This proves the independence and provides an integral square minor $\Delta\ne0$ of size $W$.

For every complex embedding, every $|x|\le2Y$ and $j<S$, Cauchy's estimate on $|z|=1$ gives
$$
|[U^j]F_i(x+lU)|\le l^j((3Y)^k/k!)^S .
$$
Indeed $|\binom{x+z}{h}|\le (3Y)^h/h!$ for $h\le k$ and $Y$ large. The prime number theorem gives $\log l\le2k$ for large $k$. From $k!\ge(k/e)^k$ and $k/Y\to4/d$, it follows, with an absolute constant, that the logarithm of this bound is $O(SY(1+\log d)/d)$. All exponential factors, including the common multiplier, have absolute value at most $\exp(C_\gamma dY)$ at each embedding, with $C_\gamma$ independent of $S,d,Y$. Hadamard and $W\le4SY$ now give
$$
\log|N_{L/\mathbf Q}\Delta|
\ll_L W\big(C_\gamma dY+SY(1+\log d)/d+\log W\big).
\tag{3}
$$

## Divisibility at every prime of high depth

Fix $Y<p\le2Y$ counted for this $\sigma$. In $\mathcal O_{\mathfrak p}$, for $0\le x<p$ the exponentials $u_b(x)$ and $u_b(x-p)$ differ by the factor $(\gamma^p/\sigma\gamma)^b\equiv1\bmod p^S$. The integer $l$ is a unit. Taylor translation $F_i(x+lU)=F_i(x-p+l(U+p/l))$ gives the row congruences
$$
M(x,j)\equiv\sum_{j\le h<S}\binom hj(p/l)^{h-j}M(x-p,h)
\bmod p^{S-j}.
$$
All the right hand rows lie in the negative half. Subtract them from the left hand rows by a unipotent integral row transformation. Each transformed row with $x<p$ and $x\ge0$ is divisible by $p^{S-j}$. A maximal minor omits at most $2Sd$ rows, each worth at most $S$. Cauchy–Binet applied to the inverse integral row transformation gives for the original minor
$$
v_{\mathfrak p}(\Delta)\ge pS(S+1)/2-2S^2d\ge YS^2/4
$$
for $Y\ge8d$. Since $\Delta$ is integral, its absolute norm is divisible by $p^{\lceil YS^2/4\rceil}$ even if only one $\mathfrak p\mid p$ is counted. Summing and using (3) yields
$$
\limsup_{Y\to\infty}\frac1Y
\sum_{\substack{Y<p\le2Y\\p\ {\rm counted\ for}\ \sigma}}\log p
\ll_L C_\gamma d/S+(1+\log d)/d.
$$
Choose $d$ large, then $S$ large. Summing over the finitely many $\sigma,\gamma_i$ still makes this limsup arbitrarily small. Dyadic summation gives the stated $\vartheta$ bound, and partial summation gives its natural-density version. Chebotarev gives the final assertion.

## The missing comparison for the fixed curves

For a true full-precision invariant $J_{p,E}$ a congruence $J_{p,E}\equiv b_p\log_p\gamma\bmod p^S$ with $v_{\mathfrak p}(b_p)=0$ on the chosen ray would suffice on its subset of bounded depth, provided $J_{p,E}\ne0$ implies finite usual $\Sha(E/\mathbf Q)[p^\infty]$. Likewise an integral fixed linear combination of logarithms may be combined into the logarithm of the fixed product if that product has infinite order. The $S$ in the comparison must be at least the bound obtained for that ray. The proposition applies to the separate norm-one fixed logarithms in R1228 and the neighbouring common-twist calculation. A congruence of this strength for the complete marked elliptic quantity has not been proved. An algebraic-coefficient linear form, a changing family of torsion fields of unbounded degree, and a single known residue modulo $p$ would require additional arguments.

## Application to the actual odd term on the strong split ray

Use the exact identity in [R1228](../results/R1228-the-original-source-as-two-unshifted-rank-zero-products.md). On its strong split ray the odd term has the coefficient $m=1-\bar\pi^{-1}$, with $\pi\bar\pi=p$ at the selected ordinary place. At any sufficiently large $p$ with $m$ a nonunit, $p$ divides $N(1-\bar\pi)=p+1-\mathrm{Tr}(\pi)$. Since $|\mathrm{Tr}(\pi)|\le2\sqrt p$, this forces $\mathrm{Tr}(\pi)=1$. In a fixed imaginary quadratic lattice the integers with trace one lie on a line, which contains only $O(\sqrt X)$ elements of norm at most $X$. Thus requiring that $m$ be a unit discards a set of prime density zero. In fact on any ray forcing an even trace the exception is empty at large $p$.

Here $\rho=\omega^2\gamma/\bar\gamma$ with $\gamma=(7+\sqrt{-3})/2$. The ideals of $\gamma,\bar\gamma$ are the two distinct primes above $13$, so $\rho$ has infinite order. The proposition now applies to the actual odd term $m\log_p\rho$. Given any $\epsilon$ smaller than the density $\delta$ of the strong ray, there exists one integer $S$ such that $v_p(m\log_p\rho)<S$ on a subset of lower density $\delta-\epsilon$. The identity reads
$
-672\sqrt{-3}\,L_p(S_{\rm original})=m\log_p\rho+E_p .
$
If on all but a subset of upper density less than $\delta-\epsilon$ of that ray the actual even term $E_p$ were in $p^S\mathcal O$, this formula would give the required infinite nonvanishing for $E_{17}$. Only the stated density bound for the odd term is proved here. The even term remains the same complete four-integral expression of R1228.

Session Astra-rank2-Sha-405cb21f-20261207.
