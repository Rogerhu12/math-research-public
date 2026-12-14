# R3570 — Global lifts of the native Fermat products over the Eisenstein field with square-root bounds at every place and on all simultaneous divisor tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-global-lifts-of-the-native-fermat-products-over-the-eisenstein-field-with-square-root-bounds-at-every-place-and-on-all-simultaneous-divisor-tests.md)。以下保留全部证明正文。

# Global lifts of the native Fermat products over the Eisenstein field with square-root bounds at every place and on all simultaneous divisor tests

Let $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$, and $\mathcal R=\mathcal O_K+\mathcal O_K j$ with $j^2=-1$ and $ja=\bar a j$. Use either $n=19$ or $37$, the [fixed signed cubic table $e_n$ and its positive rational angular product](../notes/2026-12-14-a-single-rational-product-with-fixed-bounded-integer-exponents-reads-the-original-fermat-derivative-at-every-precision.md), and the [old row formula](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md). Let $p=\pi\bar\pi$ be any retained study prime, marked at $\pi$, and $x=p^s$, $s\ge2$. Define one element of $K^\times$ by
$$
 U_{n,x}=\prod_{\substack{Na+Nb=x\\ \pi\nmid ab}}
  (a/b)^{(2-\mathbf1_{\bar\pi\nmid ab})e_n(a+bj)}.                      \tag{1}
$$
Here $a,b$ run through Eisenstein integers. This fixes the lifts globally. Both primes above $p$ have valuation zero on $U_{n,x}$. At the marked prime its residue is
$$
                 U_{n,x}\equiv P_{n,x}^{12}\pmod{\pi^s}.                \tag{2}
$$
Thus $U_{n,x}^{p-1}\not\equiv1\bmod\pi^s$ gives exactly the original finite-depth test. The approximation (2) is at one specified prime even though the element is a unit at both.

At every prime ideal $\mathfrak r$ away from $p$ and at the complex place one has
$$
 \begin{split}
 |v_{\mathfrak r}U_{n,x}|&\ll_n (s+1)\sqrt x\,
             \left\lfloor{\log x\over\log N\mathfrak r}\right\rfloor,\\
 |\log|U_{n,x}||&\ll_n (s+1)\sqrt x\log(2x).                            \tag{3}
 \end{split}
$$
In fact the same bounds hold if the product in (1) is restricted by *any* simultaneous ideal divisibilities $\mathfrak a\mid(a),\ \mathfrak b\mid(b)$ away from $p$. The constants are independent of these ideals, including their prime support. The square-root estimate without the logarithmic factors holds for the weighted count itself. Consequently, for either full product, every fixed $\varepsilon>0$ satisfies
$$
 \sum_{N\mathfrak r\le x^{1/2-\varepsilon}}
 |v_{\mathfrak r}U_{n,x}|\,\log N\mathfrak r
             \ll_{n,\varepsilon} x^{1-\varepsilon}(1+\log x)^2.         \tag{4}
$$
This bounds the joint small-prime contribution to the absolute height and the signed archimedean contribution to the product formula. Large exterior prime factors and the precision of $U_{n,x}^{p-1}-1$ at the marked prime remain.

## The true angular lifts

The split matrix of $y=a+bj$ has rows $(a_+,b_+)$ and $(-b_-,a_-)$, with the first components taken at $\pi$. A primitive matrix of determinant $p^s$ has row module reducing to a free line over $\mathbf Z/p^s$. The twelve left-unit generators of the corresponding left ideal give the same old table. A unit-direction line has a primitive row with both entries units. When both rows are primitive all twelve generators contribute with multiplier one. When just one row is primitive the six units in $\mu_6$ preserve it and the six units in $\mu_6j$ exchange rows. Exactly six generators then contribute and have multiplier two. Each contributing $a/b$ reduces to the specified unit coordinate of that line. Every term in (1) arises this way. These facts prove (2).

For nonzero $a,b$ on the shell, $v_p(Na)=v_p(Nb)=t<s$. Indeed the two positive rational norms sum to $p^s$, and the smaller valuation must agree with the other unless it equals $s$. In a contributing term both $\pi$-valuations are zero, so both $\bar\pi$-valuations equal $t$. This proves the two unit assertions.

## Extracting the marked row from complete norm shells

Take a bounded old table, multiplied by any indicated joint divisor flag. An additional factor can be the archimedean logarithm or one of the bounded spherical functions below. For a test $F$ on pairs with $ab\ne0$ let $A_k(F)$ be the sum on the entire shell $Na+Nb=p^k$, and $B_k(F)$ the sum retaining $p\nmid Na\,Nb$. Put both sums equal to zero at $k=0$. For $u,v\in K^\times$ of equal norm write $[u,v]F(a,b)=F(ua,vb)$. All such operators used here commute. Their action preserves every divisor flag away from $p$ and every archimedean test of $|a/b|$.

A shell with common norm valuation $t$ has a unique decomposition
$$
 a=\pi^i\bar\pi^{t-i}a_0,\qquad
 b=\pi^j\bar\pi^{t-j}b_0,\qquad 0\le i,j\le t,\quad p\nmid Na_0Nb_0 .
$$
Thus $A=B H$ as formal generating series of linear functionals in $T$, with the coefficient of $T^t$ in $H$ equal to the sum of those $(t+1)^2$ translation operators. The elementary product of two geometric sums gives
$$
 H(T)={1-[p,p]T^2\over
             \prod_{u,v\in\{\pi,\bar\pi\}}(1-[u,v]T)}.
$$
To recover the weighted shell in (1), write $D_s(F)$ for the sum with multiplier $2-\mathbf1_{\bar\pi\nmid ab}$ and $\pi\nmid ab$. For $t>0$ it keeps only $i=j=0$ with multiplicity two. Hence
$$
 D(T)= A(T)\,
 { (1+[\bar\pi,\bar\pi]T)(1-[\pi,\pi]T)
        (1-[\pi,\bar\pi]T)(1-[\bar\pi,\pi]T)
       \over 1-[p,p]T^2}.                                               \tag{5}
$$
Rational scalar multiplication by $p$ fixes the old function and all these tests. Coefficients in (5) are therefore bounded sums of complete-shell coefficients at depths $s-i-2h$, with at most sixteen fixed types for each $h$. The mixed and pure operators are precisely left or right multiplication by $\pi$ or $\bar\pi$, up to multiplication by a rational scalar. At the old split place $n$ these multipliers are diagonal. In particular they preserve the nontrivial cubic types used next.

## A uniform Hecke estimate with unrestricted auxiliary level

Let $G=(\widehat{\mathcal R})^\times$, and let $H\subset G$ be a compact open level. Since the order is norm-Euclidean, its locally principal ideal class set is trivial. The refined ideal classes are $\mathcal R^\times\backslash G/H$. With the unnormalized Brandt inner product their point masses are $1/|\mathcal R^\times\cap gHg^{-1}|$, between $1/12$ and $1$. In particular both evaluation at one class and the norm of a bounded function supported on a bounded number of classes have bounds independent of $[G:H]$. The same statement holds with a unitary finite-dimensional archimedean coefficient representation and the usual finite-stabilizer invariance on its values.

Each auxiliary divisibility in the theorem cuts out either an empty set or one right coset $gH'$ of a compact open subgroup in the local quaternion units. At a rational prime split in $K$, divisibility tests one entry of the displayed split matrix modulo a prime power. Since this is an invertible matrix, the condition asserts that it sends a specified coordinate line to the other specified coordinate line over $\mathbf Z/q^d$. This is one coset of the stabilizer of the source line. This argument allows testing either of the two primes above $q$. At an inert or ramified prime put $\mathfrak d=\mathfrak r^d\mathcal O_{K,q}$. This ideal is stable under conjugation. The units with $\mathfrak d\mid b$ are precisely $(\mathcal O_{K,q}+\mathfrak d j)^\times$ inside $\mathcal R_q^\times$: the inverse uses quaternion conjugation and division by the unit norm. The units with $\mathfrak d\mid a$ are its left $j$-translate. Intersections of any number of such cosets are empty or a single coset of the intersection of their stabilizers. At $3n$ refine further by the fixed principal residue level for the old table. This breaks a coset into at most a constant depending on $n$. After averaging over the twelve global left units the support still consists of $O_n(1)$ classes. Bounds on the old table are uniform for all the translations in (5).

Here is the exclusion of the one-dimensional automorphic spectrum. Before taking the signed difference defining $e_n$, the two cubic parts transform under right multiplication at $n$ by $\operatorname{diag}(v,v^{-1})$ by $\xi_n(v^2)$ and $\xi_n(v^2)^{-1}$. This follows for each old line from its transformed row slope. The coefficient difference $e_n$ is a fixed linear combination of these parts. Extend the old function by zero off its stipulated old norm class. The diagonal action preserves each auxiliary divisibility, including ones at $n$, and commutes with the diagonal right translations in (5). Left translations commute with it as well. Choosing a noncube $v$ makes both character averages zero. Since this is a norm-one torus, every automorphic character through reduced norm is constant on it. Global left-unit averaging leaves the orthogonality intact.

For clarity the complete norm shell, with axes provisionally included, corresponds to the integral spherical Hecke operator $T_{p^k}$, times the twelve global generators. At $p$ its representatives range over *all* integral right ideals of norm $p^k$, with no primitive restriction. Principalize each such right ideal by a generator $y$. At the tame places the resulting representative is $y^{-1}=\bar y/p^k$ with the quaternion conjugation. Our finite tests are unchanged by rational unit scalars there. Quaternion conjugation exchanges the right-generator orbits with the left-generator orbits of the complete norm shell. With an archimedean coefficient the corresponding unit quaternion is $\bar y/\sqrt{p^k}$. This verifies the shell normalization, including the imprimitive central slices.

By Jacquet–Langlands the complementary spectrum is cuspidal on $\mathrm{GL}_2$, holomorphic discrete series at infinity for these definite-quaternion coefficients. The Ramanujan bound gives operator norm at most $(k+1)p^{k/2}$ for the counting normalization of $T_{p^k}$. More explicitly its eigenvalues are the complete symmetric sums of degree $k$ in the two Satake parameters of absolute value $\sqrt p$, uniformly in the archimedean type and in the tame level. Combined with the point-mass bounds this proves
$$
 \left|\sum_{Na+Nb=p^k}F_{\rm old}(a,b)\,
          \mathbf1_{\mathfrak a\mid(a),\mathfrak b\mid(b)}
          \langle\rho((a+bj)/\sqrt{p^k})v,w\rangle\right|
            \ll_n (k+1)p^{k/2}                                         \tag{6}
$$
for any unit vectors in an irreducible representation of $\mathrm{SO}(3)$, using the map from unit quaternions by conjugation. To see the vector norm directly, average $F_{\rm old}$ times the fixed vector against the twelve global units with their unitary action; evaluation pairs the resulting Hecke value with the second unit vector. Each finite class still carries a vector of bounded norm. Equivalently one can use the contragredient convention for this matrix coefficient. The trivial representation gives the unweighted archimedean factor. Axes have $O(k+1)$ representatives, since an Eisenstein integer of norm $p^k$ is a unit times $\pi^d\bar\pi^{k-d}$. They can thus be omitted in (6). These inputs are the [Jacquet–Langlands correspondence](https://publications.ias.edu/sites/default/files/automorphic-forms-on-gl2-nice_rpl_1.pdf) and the [Ramanujan bound](https://numdam.org/articles/10.1007/BF02684373/).

Taking coefficients of (5) costs a bounded geometric sum relative to $(s+1)p^{s/2}$. This proves the signed-count estimate uniformly in every auxiliary flag. Expanding a valuation as the difference of two sums of divisibility indicators costs at most $\lfloor\log x/\log N\mathfrak r\rfloor$ terms of each kind, since the norms of the nonzero coordinates are less than $x$. Any initial divisibilities just intersect the new flag. This gives the first bound (3). The elementary $O(Y)$ bound for the number of ideals of norm at most $Y$ in this fixed imaginary quadratic field proves (4).

## The signed complex logarithm without a power loss

On the nonaxis shell put $t=(Na-Nb)/p^k$. The identity
$$
 \log|a/b|=\tfrac12\log\frac{1+t}{1-t}
       =\sum_{\substack{l\ge1\\l\ {\rm odd}}}
                    \frac{2l+1}{l(l+1)}P_l(t)                           \tag{7}
$$
holds on $-1<t<1$. For example integration by parts with Legendre's equation gives the displayed coefficients. The zonal spherical function $P_l(t)$ is the degree-$l$ rotation representation's matrix coefficient between a fixed unit vector and itself: the Hopf projection of $(a+bj)/\sqrt{p^k}$ has axial coordinate $t$. Thus (6) applies uniformly in $l$ to each summand. The equality in (7) also follows from its $L^2$ Legendre expansion and local uniform convergence. Indeed the elementary integral for $P_l$ averages $(t+i\sqrt{1-t^2}\cos\theta)^l$ for $0\le\theta\le\pi$, giving
$$
                 |P_l(t)|\ll l^{-1/2}(1-t^2)^{-1/2}.
$$
At every true nonaxis point $1-t^2=4NaNb/p^{2k}\gg p^{-k}$. The pointwise tail of (7) past $L$ is $O(\sqrt{p^k/L})$. The complete shell has $12(1+p+\cdots+p^k)\ll p^k$ elements. Taking $L=p^{2k}$ bounds the whole tail by $O(p^{k/2})$, also with the old weights and any initial divisibility flags. The retained coefficient mass is $O(\log(2p^k))$. Equation (6), followed by (5), proves the second bound (3).

The construction uses complete prime-power norm shells and all their exterior divisors. The earlier norm-four, norm-sixteen and split-thirteen equations concern translations of the test at fixed auxiliary places. The passage here to arbitrary simultaneous exterior flags uses the support of one coset in the full Brandt set. In particular (3) estimates the actual signed global lifts; it does not give a lower bound on their distance from a Teichmüller unit at the marked prime.
