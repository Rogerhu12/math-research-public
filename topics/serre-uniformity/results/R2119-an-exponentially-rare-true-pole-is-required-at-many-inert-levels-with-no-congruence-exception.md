# An exponentially rare true pole is required at many inert levels with no congruence exception

**Theorem (proved).** Fix $0<\eta<1/8$. There is a set $\mathcal P$ of primes $p\equiv3\bmod4$, with
$$
              \#\{p\in\mathcal P:X<p\le2X\}\gg_\eta X/\log^2X ,
$$
and for each such $p$ a Chebotarev set $\mathcal B_p$ of primes $q\nmid6p$ of relative density $\le\exp(-p^\eta)$ under **any** nonempty Frobenius condition in **any** finite solvable Galois extension of $\mathbf Q$. One can further require any fixed $2^a3^b\mid p+1$, with the counting constant then depending also on $a,b$.

Fix an imaginary quadratic Cartan field $K$ ramified at two. At every sufficiently large $p\in\mathcal P$ an actual non-CM exceptional pair with that Cartan field satisfying row 3 of [the quartic cancellation theorem](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md) has a true pole $q\in\mathcal B_p$ with $-v_q(J)$ odd. There is no assumption that $J$ be nonintegral. In particular $q\equiv\pm1\bmod p$ is **not** an exceptional alternative. For $K=\mathbf Q(i)$ every $p$ in the set is inert. The set of levels is independent of $K$; the implication for any other fixed $K$ concerns its inert levels.

More generally, assume $J$ nonintegral and just the character hypotheses of [the single-label theorem](R2119-linear-irreducible-singular-support-on-a-single-odd-principal-type-at-a-true-pole.md). For a constant $c_{K,\eta}>0$ the product of conductor primes away from $6p$ belonging to $\mathcal B_p$ must exceed $p^{c_{K,\eta}}$.

## 1. A binary autocorrelation

Use the function $f$ and sums $b$ of [the binary sum theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md) on $G=\mathbf F_p^\times/\{\pm1\}$, $|G|=n=(p-1)/2$ odd. Put
$$
                     g(k)=\sum_{x\in G}f(x) f(kx)\in\mathbf F_2 .
$$
Its multiplicative Fourier coefficients are $b(\chi)b(\chi^{-1})$. Since $|G|$ is odd, if $g(k)\ne g(1)$ there is a character $\chi$ with $\chi(k)\ne1$ and both sums nonzero.

In fact $b(\chi)\ne0$ for a nontrivial $\chi$ forces $\chi(2)\ne1$. Let $e(x)$ be the parity of the least positive representative and let $\delta_p(x)$ be the bit of the quadratic character (zero for squares). Both change by one under $x\mapsto-x$, so $E=e+\delta_p$ descends to $G$. Directly from $p\equiv3\bmod4$,
$$
            f(2x)=e(x)+e(2x)=E(x)+E(2x)+\delta_p(2).
$$
Taking the Fourier coefficient proves the assertion.

Here are two explicit tests. Represent $G$ by $2b$, $1\le b\le n$, and put $C=(p+1)/4$. Then $f(2b)=b\bmod2$, $f(4b)={\bf1}_{b\ge C}$. Hence $g(1)=C$ and $g(2)=\lceil C/2\rceil$ modulo two. They differ for $p\equiv7,11\bmod16$.

For the second test use that $f$ on least representatives has pattern $0,1,1,0$ at residues $0,1,2,3\bmod4$. For $p>5$ put $h_b=\lfloor10b/p\rfloor$, so $0\le h_b\le4$. Then $f(10b)=b+\lceil h_b/2\rceil\bmod2$. It follows that
$$
     g(5)-g(1)=\#\{b\ \text{odd}:p/10<b<3p/10\}\pmod2 .
$$
Indeed $h_b=1,2$ give the odd correction. Writing $p=20u+r$ for $r=3,7,11,19$ gives counts $2u,2u+1,2u+1,2u+2$ respectively. Thus $p\equiv7,11\bmod20$ works. We will use $p\equiv7\bmod20$.

## 2. Many levels with large residual fields

Choose constants $\eta<\gamma<\epsilon/2<1/8$. Use $p\equiv7\bmod20$ and $p\equiv-1\bmod 2^{\max(2,a)}3^{\max(1,b)}$. These compatible conditions give one reduced class modulo a fixed $M$ with prime factors $2,3,5$, and force $(n,30)=1$.

We recall the sieve details. Require $n$ to have no prime factor below $z=(2X)^\epsilon$ for $X<p\le2X$. For squarefree $d$ coprime to $M$ the condition $d\mid n$ on these primes is a single reduced class modulo $Md$, with expected count
$$
                 \frac{\operatorname{li}(2X)-\operatorname{li}(X)}
                      {\varphi(M)\varphi(d)} .
$$
By Bombieri–Vinogradov the absolute remainders sum to $o(X/\log^2X)$ up to $D=X^{1/2}/(\log X)^B$ for sufficiently large fixed $B$ (absorbing the fixed $M$). The dimension-one lower linear sieve gives $\gg_{M,\epsilon}X/\log^2X$ sifted primes: the local density at $r\nmid M$ is $1/(r-1)$, the Euler product is $\asymp_M1/\log z$ by Mertens and the convergent correction, and $\log D/\log z\to1/(2\epsilon)>2$ where the lower sieve function is positive. We use the classical linear sieve with well-factorable or ordinary bounded lower weights, e.g. Friedlander–Iwaniec, *Opera de Cribro*, chapters on the linear sieve and primes in arithmetic progressions. The sieve here only needs the ordinary level of distribution $1/2$.

Discard any such $p$ having a prime divisor $r$ of $n$ with $2^j\equiv\pm1\bmod r$ for some $1\le j\le(2X)^\gamma$. These $r$ divide the product of $2^{2j}-1$ in this range, hence number $O(X^{2\gamma})$ by its logarithm. Each is at least $z$ and divides $p-1$ for $O(X^{1-\epsilon})$ candidate integers. The total discarded is $o(X/\log^2X)$. Equivalently define $\mathcal P$ by the congruences and the pointwise conditions $r\ge p^\epsilon$ and $2^j\not\equiv\pm1\bmod r$ for $1\le j\le p^\gamma$ for every $r\mid n$ prime. This proves the counting assertion.

Now §1 supplies $\chi$ of order $m\ge p^\epsilon$ satisfying both binary sum conditions and $\chi(2)\ne1$. Take the unique odd-order lift $\alpha$ with $\bar\alpha^2=\chi$ at a fixed place over two, using the inverse of squaring on the odd character group and Teichmüller lifting. Every irreducible residual system of this principal pair has simple projective image over $\mathbf F_{2^j}$ with $m\mid2^j\pm1$ by [the dihedral exclusion](R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field.md). Therefore $j>p^\gamma$.

## 3. The required prime on the actual curve

For each $p$ take the union of bad Frobenius classes on these irreducible lines for the enlarged trace condition
$$
                      \bar a_q\in\{z+z^{-1}:z^{p+1}=1\}
$$
including zero. We may take all odd-order nontrivial principal labels at once, since every prime factor of their orders obeys §2. This gives $\mathcal B_p$ after excluding $q\mid6p$. The projective counting argument of §3 of the dihedral exclusion gives a proportion $O(p/2^j)$ for each line, conditional on any solvable extension because the image is simple nonabelian. There are $O(p^2)$ labelled lines in total. Thus the relative density is $\ll p^3 2^{-p^\gamma}\le\exp(-p^\eta)$ for large $p$, by Chebotarev. Omit finitely many initial levels if needed.

Suppose the product in the general assertion were $\le p^{\epsilon/(2\cdot10^5 h_K)}$. Take $Q$ to be this product times three if three occurs in the conductor. It satisfies the bound of [the moving deletion theorem](R2119-deleting-a-moving-product-of-small-conductor-primes-at-a-single-principal-label.md) for large $p$. That theorem at the selected $\alpha$ requires an irreducible failure outside $Q$, since $p/Q^5$ tends to infinity. Such a prime lies in $\mathcal B_p$ by construction and would have been included in $Q$, a contradiction.

Finally in row 3 the rotation with kernel of order $(3,p+1)$ kills every cubic inertia away from $p$, including at three, and its product with the binary sign is unramified at two by the matching condition. All remaining unit characters away from $2p$ are quadratic or trivial. The quartic cancellation theorem at fixed $K$ already excludes integral $J$ in this row and identifies the conductor support away from $6p$ with odd-depth true poles. Applying the general assertion proves the claim. Relative density, however small, does not itself exclude such a pole on an individual curve.
