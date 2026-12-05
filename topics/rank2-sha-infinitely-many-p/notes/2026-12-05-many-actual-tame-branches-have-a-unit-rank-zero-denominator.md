# Many actual tame branches have a unit rank-zero denominator

Let $E_-:y^2=x^3-17$ and take the fixed function $g=g_-$, with $g(O)=0$, from the [sparse Euler-product quotient](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md). Put $K=\mathbb Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and write $\Lambda=\Omega\mathcal O$ for its complex period lattice. The poles of $g$ are simple nonzero $\mathfrak f$-division points, where $\mathfrak f=(f)$ is fixed. It is invariant under $\mu_6$. Let $A_n$ be the rational Euler quotient in the cited note.

Fix an integer $d>0$ divisible by six. At every sufficiently large good split rational prime $q$, at least $c_d q/\log q$ distinct residue classes of $n$ modulo $(q-1)/\gcd(d,q-1)$ have the following property:
$$
 D^{dn}g_-(O)\in\mathbb Z_q^\times,\qquad
 A_{dn/6}\in\mathbb Z_q
 \qquad\text{for every positive $n$ in that class.}
$$
Here $D$ is the invariant derivation on $E_-$. The corresponding tame components of the rank-zero measure restricted to $\mathbb Z_q^\times$ are units for multiplicative convolution on $1+q\mathbb Z_q$. In particular $d=24$ gives branches actually visited by the fourth subsequence. The estimate leaves the contributions to the full Hankel denominator from other branches open.

## The actual finite Fourier coefficients

Write $e=q-1$, $l=\gcd(d,e)$, and label the connected place by $\mathfrak q=(\pi)$, so $E[\bar\pi]$ is étale there. Fix a generator $Q$ of $E[\bar\pi]$. For a multiplicative character of $(\mathcal O/\bar\pi)^\times=\mathbb F_q^\times$ put
$$
 F_\chi=\sum_{a\in\mathbb F_q^\times}\chi(a) g([a]Q).
$$
Changing the generator just multiplies $F_\chi$ by a root of unity. Under the chosen embedding at $\mathfrak q$ these characters are the powers of the Teichmüller character $\omega$. Let $\mu$ denote the bounded additive Amice measure of $g$ in the ordinary formal trivialization. For every nontrivial $\chi$, the value $\int_{\mathbb Z_q^\times}\chi(x)\,d\mu$ is $F_\chi$ times a $\mathfrak q$-adic unit, after one choice of generator. Indeed the [isogeny reciprocity and finite-character computation](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md), (1)–(3) and its conductor Gauss-sum calculation, apply to the same primitive conductor character on $E_-$. They give the masses on $a+q\mathbb Z_q$, $a\ne0$, as an $a$-independent unit times $g([a]Q)$ plus an $a$-independent constant. The place-dependent factor is a power of $\bar\pi$ times a fixed nonzero conductor factor, both units at the selected places outside a fixed finite set. The constant is allowed to be nonzero on the rank-zero curve and drops out for nontrivial characters. Fixing $g(O)=0$ also changes only a mass supported at zero if one starts from a different primitive. The principal tame unit, except at the separately described anomalous primes, was already established in the sparse quotient note and is unnecessary for this count.

If $F_{\omega^k}$ is a unit for a nontrivial $\omega^k$, the Iwasawa power series on the associated tame component has unit constant term. For positive $N\equiv k\bmod e$, the moment on all of $\mathbb Z_q$ is congruent modulo $q$ to the tame integral, since $x^N\equiv\omega(x)^k$ on units and nonunits contribute zero modulo $q$. The formal-period factor taking this moment to $D^Ng(O)$ is a unit. Also $D^N g_+(O)$ is integral at every sufficiently large good prime. For $6\mid N$ the quotient of the two raw derivatives is precisely the quotient of the two Abel coefficients, since the factorial cancels. The fixed explicit factor $-2(-64)^{N/6}$ in $A_{N/6}$ is a unit here.

## Complex support on the required characters

The grid $E[\bar\pi](\mathbb C)=(\Omega/\bar\pi)\mathcal O/\Lambda$ has separation and covering radius of order $q^{-1/2}$. For a pole $P=b\Omega/f$ the distance from every grid point to $P$ is at least $c q^{-1/2}$: after taking the nearest lift its difference from $P$ is $\Omega r/(f\bar\pi)$ with a nonzero $r\in\mathcal O$. In the annulus at distances between $j/\sqrt q$ and $(j+1)/\sqrt q$ from a pole there are $O(j+1)$ grid points, by disjoint disks using the separation. Since there are finitely many simple poles, summing the inverse squared distances and the bounded regular part gives
$$
 \sum_{a\in\mathbb F_q^\times}|g([a]Q)|^2\ll q\log q .
$$

Choose a generator $Q$ nearest to one chosen pole $P$; the nearest grid point is nonzero for large $q$. The numerator $r$ above is now bounded, and the nonzero residue gives $|g(Q)|\gg\sqrt q$. Project the sample also to the scalar subgroup $\mu_l(\mathbb F_q)$, in order to control the prescribed decimation. For $u\in\mu_l(\mathbb F_q)$ outside the six scalars coming from $\mu_6(K)$, take the nearest lift of $[u]Q$ relative to any old pole $P'$. Its difference has numerator $r'\in\mathcal O$ with $r'\equiv ur\bmod\bar\pi$. Thus $\bar\pi$ divides $r'^{\,l}-r^l$. This integer of $K$ is nonzero for all sufficiently large $q$: otherwise $r'/r\in\mu_l(K)=\mu_6(K)$ and reduction, using $r\not\equiv0\bmod\bar\pi$, gives an excluded scalar. Consequently $|r'|^l+O_d(1)\ge\sqrt q$. For every such $u$ this gives
$$
 |g([u]Q)|\ll_d q^{1/2-1/(2l)} .
$$
For the six scalars of $\mu_6(K)$ the value is exactly $g(Q)$. Hence the average $l^{-1}\sum_{u\in\mu_l(\mathbb F_q)}g([u]Q)$ has absolute value $\gg_d\sqrt q$.

Let $\mathcal S$ be the set of characters trivial on $\mu_l(\mathbb F_q)$ for which $F_\chi\ne0$ in characteristic zero, and set $M=|\mathcal S|$. Fourier inversion on this projection gives $\big|\sum_{\chi\in\mathcal S}F_\chi\big|\gg_d e\sqrt q$. Parseval gives $\sum_\chi|F_\chi|^2=e\sum_a|g([a]Q)|^2\ll q^2\log q$. Cauchy–Schwarz therefore yields
$$
 M\gg_d q/\log q .
$$

## The opposite-place divisor and the norm

The field $K(E[\bar\pi])$ is totally ramified of degree $e$ at $\bar{\mathfrak q}$: at that place the connected first Lubin–Tate division extension already has degree $e$, and the global Galois action on this one-dimensional line embeds into $\mathbb F_q^\times$. The same ray field is unramified at $\mathfrak q$, since the line there is étale on a good model. The field $K(\mu_e)$ is unramified at both places. The two extensions are thus linearly disjoint over $K$. In particular $\mathcal S$ is stable under $\operatorname{Gal}(K(\mu_e)/K)$ on characters. More generally every automorphism of their compositum over $K$ permutes the $F_\chi$ in this set up to $e$th roots of unity. Thus for $H=\prod_{\chi\in\mathcal S}F_\chi$ we have $H^e\in K^\times$.

At $\bar{\mathfrak q}$ the point $Q$ has formal parameter of valuation $1/e$, with $v(q)=1$. We may take an integral parameter $T$ on this formal group such that $T([u]Q)=\omega(u)T(Q)$ for $u\in\mathbb F_q^\times$, where $\omega$ now labels the Teichmüller lifts at this opposite place. For example replace any integral parameter $t$ by $e^{-1}\sum_{\zeta\in\mu_e}\zeta^{-1}t([\zeta]Z)$ using the $\mathbb Z_q$-action of the formal group. This has the same linear term and the stated equivariance; the Teichmüller lift and any integral representative act identically on the first torsion layer. The series of $g$ in $T$ is integral. If $\chi=\omega^{-k}$ with $0\le k<e$, summing the expansion for $g([a]Q)$ annihilates all powers except those congruent to $k\bmod e$. Therefore
$$
 v_{\bar{\mathfrak q}}(F_\chi)\ge k/e.
$$

For completeness, the mean of these exponents over $\mathcal S$ is $1/2+o(1)$ with error independent of which Galois orbits occur. At order $r\mid e/l$ the exponents $k/e$ are primitive fractions of denominator $r$. The Galois group over $K$ is all cyclotomic automorphisms if $3\nmid r$; if $3\mid r$ it splits the primitive numerators into the two classes modulo three. These are the restrictions from level $e$ as the relevant fields are Galois. A full primitive orbit of order $r>1$ has mean $1/2$. On a class modulo three the sum of the deviations from $1/2$ has absolute value at most $2^{\omega(r)}/6$, where here $\omega(r)$ counts prime divisors. Indeed Möbius inversion of the coprimality condition uses divisors $a\mid r$ prime to three. With $N=r/a$ divisible by three, the sum of $t/N-1/2$ over $t\le N$ in either invertible class modulo three is $1/6$ or $-1/6$. The trivial character costs at most $1/2$. Since $\sum_{r\mid e/l}2^{\omega(r)}\le\tau(e/l)^2=q^{o(1)}$, this proves
$$
 v_{\bar{\mathfrak q}}(H)\ge M/2-O(\tau(e/l)^2+1).
$$

There is a fixed positive integer $C$ such that every $C g([a]Q)$ above is an algebraic integer. At primes outside a fixed set the good model and the rational function have no vertical denominator. At any other fixed place take a fixed potential good model, available since the $j$-invariant is zero, and clear the finitely many vertical pole orders there. On these smooth models the horizontal pole sections have bounded torsion order dividing a fixed integer. At residue characteristics different from $q$, each $[a]Q$ reduces with exact order $q$. At characteristic $q$ it reduces either to a point of exact order $q$ or to $O$, while all pole sections reduce with their nontrivial prime-to-$q$ orders. Thus no evaluation meets a horizontal pole in any special fibre once $q$ exceeds the fixed exclusions. Clearing the vertical divisors as above gives the assertion. In particular $(C^M H)^e$ is an algebraic integer in $K$.

At the complex embedding, AM–GM applied to Parseval gives
$$
 2\log|C^M H|\le M\log(C' q^2\log q/M).
$$
Taking the norm from the imaginary quadratic $K$ of $(C^M H)^e$ and discarding the nonnegative contributions at other primes gives, for $q\nmid C$,
$$
 \big(v_{\mathfrak q}(H)+v_{\bar{\mathfrak q}}(H)\big)\log q
 \le M\log(C' q^2\log q/M).
$$
Combining the two places and the lower bound for $M$ yields
$$
 \sum_{\chi\in\mathcal S}v_{\mathfrak q}(F_\chi)
 \le \left(\tfrac12+O_d(\log\log q/\log q)\right)M .
$$
At the selected place the field of the division points and character values is unramified, so each nonunit in this sum costs at least one. At least $(1/2-o(1))M$ characters in $\mathcal S$ therefore give units. Discarding the trivial character costs at most one. These are distinct classes in the stated decimation and the first section proves the claimed assertion about their actual arithmetic denominators.