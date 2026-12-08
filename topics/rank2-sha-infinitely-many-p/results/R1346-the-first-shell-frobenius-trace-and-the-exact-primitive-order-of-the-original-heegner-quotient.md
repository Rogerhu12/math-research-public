# R1346 — 第一壳 Frobenius 迹及原 Heegner 比值的精确积分阶

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-first-shell-frobenius-trace-and-the-exact-primitive-order-of-the-original-heegner-quotient.md)。以下保留全部证明正文。

# The Frobenius trace on the entire first shell and the order of the original Heegner quotient

Fix a sufficiently large inert study prime $p$, write $q=p^2$, $d=p+1$, and retain the genuine marked Heegner maps $B,E$, valued on $A=E_{-72}$. Use the [full first shell](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md) with its original old characters, and the [opposite Taylor readings](../notes/2026-12-08-the-negative-finite-parts-and-both-prime-power-heegner-readings.md). Thus $z=u^d/p$, $J_i(z)=\log_A W_i(pz)/(pd)$, where $W_i$ is the original full centered tame sum, and
$$
 L=(1+\lambda z)V,\quad a=-1/\lambda,\quad Z=z/L^d,\qquad
 J_i(0)=J_B(a)=0,\quad -J_E(a)=S_E(0)=\alpha_{\rm old}\log_A(6,12)/p\ne0 .
$$
$L,V,V^{-1},J_i$ overconverge on the whole scaled disk, $V\equiv1\bmod p$ and $\bar\lambda\in\mathbf F_p^\times$. Work over the unramified coefficient field $K$ of the comparison, adjoining a $d$th root $y_0$ of $a$ unramified if necessary. All constructions on $z$ descend. Write $\mathcal B=K\langle z\rangle^\dagger$, the union of disks of convergence of radius $R>1$ in the sense of function algebras, and $\mathcal B_R$ for the Banach algebra of analytic functions on the closed radius-$R$ disk. The transfer below is $K$-linear.

## The two endpoints and the finite map of disks

On the cover $y^d=z$ near $y_0$ put $w=L(y^d)/y$. On the $z$ disk itself put
$$
 \eta=-d^{-1}d\log Z,\qquad
 \mathcal D f=\frac{d zL}{d z L'-L}\,f'.
$$
In the fraction on the right $d$ denotes the integer $p+1$; thus $df=(\mathcal Df)\eta$. The denominator reduces identically to $-1$, hence is a unit on a slightly larger disk. $\mathcal D$ is bounded for the radius-one Gauss norm and bounded on all sufficiently close larger disks. Its simple zeros are $0,a$. The residues of $\eta$ there are $-1/d,1$. Therefore
$$
 \mathcal D\mathcal B=\{f:f(0)=f(a)=0\}.                                     \tag{1}
$$
Indeed $f\eta$ is regular at both poles exactly under these two conditions. Its integral from zero is dagger: integrating coefficients costs at most the ordinary integer index, absorbed by any strict radius decrease. The kernel of $\mathcal D$ consists of constants. Since its image contains no nonzero constant, $\ker\mathcal D^r=K$ for $r\ge1$. In particular $\mathcal B/\mathcal D\mathcal B=K^2$ and $\mathcal D^r\mathcal B/\mathcal D^{r+1}\mathcal B$ for $r\ge1$ is one-dimensional, measured on a primitive of order $r$ by the difference of its endpoint values.

There is a unique integral dagger function $A_0\equiv1\bmod p$ solving
$$
 A_0 L(z)^q=L(z^q A_0^d),\qquad \Phi(z)=z^q A_0(z)^d,\qquad Z(\Phi)=Z^q .     \tag{2}
$$
To see this, subtract the right side of the first equation from the left. At $A_0=1$ the reduction is zero, since $\bar L=1+\bar\lambda z$ and $\bar\lambda^q=\bar\lambda$. The derivative in $A_0$ is $1\bmod p$. On a slightly enlarged radius $R$, with $R^q$ still in the domain of $L$, the power series in $A_0-1$ converges for some positive radius about $0$ containing the required Newton iteration. Explicitly at radius one the constant term has norm at most $|p|$, the linear coefficient is $1\bmod p$, and all higher coefficients have norm at most one by binomial expansion. On a disk strictly inside the analytic domain in $(z,A_0-1)$ these estimates persist with arbitrarily small multiplicative slack as $R$ decreases to one. They give a strict contraction for $A_0-1$ on a fixed ball of radius between $|p|$ and one. Reduction at radius one gives the claimed congruence. Uniqueness in the residue class follows by the same unit derivative. Equation (2) follows by substitution of the first identity.

At radius one $\Phi\equiv z^q\bmod p$. For all sufficiently close $R>1$, $\|\Phi-z^q\|_R<R^q$. The equation $\Phi(z)-t=0$ is distinguished of degree $q$ in $z$ over the closed $|t|\le R^q$ algebra: the degree-$q$ coefficient is a unit of norm one, the normalized lower terms have norm at most one, the higher terms have norm strictly less than one, and the constant includes $-t$. Weierstrass division (after scalar extension for the two radii, or with the weighted Gauss norms) gives the basis $1,z,\ldots,z^{q-1}$. Substitution of $t=\Phi(z)$ identifies this quotient with $\mathcal B_R$. Thus the disk morphism is finite free of degree $q$, also at $R=1$, and the maps are compatible on restriction.

The fiber of zero is $q[0]$, since $A_0$ is a unit. The first equation gives $L(\Phi(a))=0$, whence $\Phi(a)=a$. The lift $y\mapsto y^q A_0(y^d)$ fixes $y_0$: it maps to a root of $y^d=a$ with the same residue since $\bar y_0^d=\bar a\in\mathbf F_p^\times$ and $d(p-1)=q-1$. Distinct such roots have distinct residues. In this branch $w$ is an integral parameter, with unit derivative both in $y$ and in $z-a$. Equation (2) now gives $w\mapsto w^q$ exactly. Hence the fiber at $a$ is $q[a]$ as well. These are statements about both full fibers of one finite map. This $\Phi$ lifts the coordinate $q$th power on the actual first-shell disk. No global isogeny or Hecke correspondence on the original modular curve is identified with it here.

## The normalized trace and its complete spectrum

Identify the base disk with its coordinate $z$ after applying $\mathcal U=q^{-1}\operatorname{Tr}_\Phi$. Total ramification and the local parameter give the exact formula
$$
 G(z(w))=\sum_{n\ge0}c_n w^n
 \quad\Longrightarrow\quad
 (\mathcal UG)(z(w))=\sum_{n\ge0}c_{qn}w^n .
                                                                         \tag{3}
$$
Indeed the completed finite free extension is $K[[w^q]]\subset K[[w]]$, and the trace of a monomial is zero or $q$ times the descended monomial according to its exponent. In particular $\mathcal U$ fixes both endpoint values, the second by (3) and the first by the length-$q$ fiber at zero. Locally $\mathcal D=w\,\partial_w$, hence on the entire disk $\mathcal U\mathcal D=q\mathcal D\mathcal U$ by (3) and injectivity of expansion. Thus $\mathcal U$ acts identically on the two-dimensional quotient in (1) and by $q^r$ on its $r$th derived quotient.

For $G\in K\langle z\rangle$ the supremum of the absolute values of the Taylor coefficients in (3) is exactly $\|G\|_1$. The integral inverse parameter has unit linear term at $a$. After dividing $G$ by a coefficient attaining the Gauss norm, its reduction is a nonzero polynomial in $\bar z$, and substitution of the inverse parameter gives a nonzero member of $k[[w]]$. The opposite inequality follows from the integral substitution, including translation by the integral endpoint. Consequently $\|\mathcal UG\|_1\le\|G\|_1$, including the normalization $q^{-1}$. On larger disks $\|\mathcal UG\|_{R^q}\le|q|^{-1}\|G\|_R$ by taking the sum of values over each finite fiber with multiplicity. The restriction from radius $R^q$ to $R$ is completely continuous, as is seen by truncating power series. Hence $\mathcal U$ on $\mathcal B_R$ is completely continuous.

There is a dagger limit $\Pi G=\lim_{h\to\infty}\mathcal U^hG$ for every $G\in\mathcal B$. By (1) write $\mathcal UG-G=\mathcal D H$. Telescoping yields
$$
 \mathcal U^hG=G+\sum_{j<h}q^j\mathcal D\mathcal U^j H .
$$
At radius one the terms are bounded by $C|q|^j$. Take $R>1$ small enough for $G,H$ and the coefficient of $\mathcal D$. Since $\|\mathcal U^jH\|_R\le |q|^{-j}\|H\|_R$, log convexity of the Gauss norms gives $\|\mathcal U^jH\|_{R^\theta}\le C_\theta |q|^{-j\theta}$ for $0<\theta<1$. The derivative is bounded on that intermediate disk, and the series converges there. The limit is fixed, preserves endpoint values, and kills $\mathcal D H$ since $\mathcal U^h\mathcal D H=q^h\mathcal D\mathcal U^h H\to0$ by the same bounds. Its image is therefore two-dimensional with basis $1,G_*=\Pi(z/a)$, where $G_*(0)=0,G_*(a)=1$. For $r\ge1$, $\mathcal D^rG_*$ is a nonzero eigenfunction of eigenvalue $q^r$ because $G_*$ is nonconstant.

These are all nonzero eigenvalues with their full multiplicities, for every sufficiently close $R>1$ on which $G_*$ and the differentiating coefficient are analytic. Over a complete algebraically closed extension take a nonzero generalized eigenvector $x$ of eigenvalue $\xi\ne0$. There is a finite maximum $r$ with $x\in\mathcal D^r\mathcal B$. Indeed if $x=\mathcal D^r y_r$, then $\|\mathcal U^h x\|_1\le C_r |q|^{rh}$ by the radius-one contraction. On its finite generalized eigenspace, $\xi^{-h}\mathcal U^h x\to x$ along $h=p^m$ by the binomial theorem for a nilpotent matrix. This excludes $|q|^r<|\xi|$. On the maximal nonzero grade of $x$ one has $\xi=q^r$, by (1) and the commutation. The vector $(\mathcal U-q^r)x$ lies one step deeper and, if nonzero, would be another generalized $q^r$ vector, contradicting that norm estimate. There are therefore no nontrivial Jordan blocks. The grade dimensions above are attained by the displayed eigenvectors. The Fredholm determinant is
$$
       \det(1-T\mathcal U\mid\mathcal B_R)=(1-T)^2\prod_{r\ge1}(1-q^rT).
                                                                         \tag{4}
$$
Here one can take compatible radii in the value group after scalar extension. The determinant statement uses the Fredholm factorization for completely continuous operators on a $p$-adic Banach space with countable orthonormal basis (the scaled monomials here). See [Serre, Endomorphismes complètement continus des espaces de Banach $p$-adiques](https://www.numdam.org/item/PMIHES_1962__12__69_0/). Formula (4) describes the first-shell trace normalized in (3).

## Detecting the original source inside these spaces

Let $s=\operatorname{ord}_{T=0} F_p(T)$ for the original nonzero integral Heegner quotient, $f_s=[T^s]F_p$ and $b$ its original norm-one generator ratio. For $n=p^j$ put
$$
 \mathcal T_n(G)=\frac{(-1)^{n-1}y_0^{-n}}{\binom{n/d}n}[w^n]G(z(w)).
$$
The binomial is a $p$-unit by Lucas on its $j$th digit. The marked comparison, equations (9)–(11) of the opposite Taylor readings, gives
$$
 \mathcal T_n(J_B)=F_p(b^{-n}-1)\mathcal T_n(J_E),\qquad
 \mathcal T_n(J_E)\longrightarrow S_E(0)\ne0 .
$$
There is no unknown isogeny factor in passing to $\mathcal T_n$: its $y_0^{-n}$ cancels the branch change in the Taylor coefficient.

For every $G\in\mathcal B$ one has $\mathcal T_n(G)\to G(0)-G(a)$. To prove this using only the already verified marked comparison, take $c,k$ with $G-c-kJ_E$ zero at both endpoints, possible by $J_E(0)=0$ and $J_E(a)\ne0$. The remainder is $\mathcal D H$ by (1). One has $\mathcal T_n(\mathcal D H)=n\mathcal T_n(H)$ and $|\mathcal T_n(H)|\le\|H\|_1$ by the unit binomial and Taylor bound. The limit is $kS_E(0)=G(0)-G(a)$.

Start with $G_0=J_B$. Provided $G_r(0)=G_r(a)=0$, define $G_{r+1}(z)=\int_0^zG_r\eta$ on the full disk. In particular $G_r(0)=0$ throughout. The exact input at $n=p^j$ is
$$
 \mathcal T_n(G_r)=n^{-r}F_p(b^{-n}-1)\mathcal T_n(J_E).
$$
For $r<s$ its limit is zero, giving both endpoint zeros for the next step. At $r=s$ it gives the nonzero value
$$
           G_s(0)-G_s(a)=f_s(-\log_p b)^s S_E(0).
                                                                         \tag{5}
$$
All centered primitives used at the preceding stages exist as dagger functions by (1), with any intervening radius losses allowed. Were there an $(s+1)$st primitive, $G_s$ would differ by a constant from an element of $\mathcal D\mathcal B$, since $\ker\mathcal D^s=K$ for $s\ge1$. This contradicts (5). The same endpoint argument handles $s=0$ directly whenever it is applied to a source with nonzero constant ratio. For this original numerator $s\ge1$.

Finally the normalized traces of the original full numerator converge as functions on a neighborhood of the closed disk:
$$
 q^{-hs}\mathcal U^hJ_B=\mathcal D^s\mathcal U^hG_s
    \ \longrightarrow\ G_s(a)\,\mathcal D^sG_* \ne0 .                     \tag{6}
$$
Here the fixed radius may depend on $p,s$ and on the functions. The scalar uses the whole marked numerator, including the regular terms, and the exact nonzero reference in (5). For the usual primary group the earlier arithmetic implication says that infinitude forces $F'_p(0)=0$. Thus for every such study prime an infinite usual primary group forces a second dagger primitive for the actual $J_B$. The disk calculation supplies the exact filtration of the original source at that prime; an upper bound of one for its depth at infinitely many distinct primes remains open.
