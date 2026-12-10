# Sparsity of the original exceptional invariants at a fixed quadratic field

Fix a nonzero signed squarefree integer $d$. For each $\epsilon>0$,

$$
 \#\{t\in\mathbf Q: H(t)\le X,\ J=1728+dt^2\text{ non-CM},
          \ \exists E/\mathbf Q,\ j(E)=J,\ \exists p>37
                 \text{ with }\bar\rho_{E,p}\text{ nonsurjective}\}
          \ll_{d,\epsilon}X^\epsilon.                                      \tag{1}

$$
Here $H(u/v)=\max(|u|,v)$ in lowest terms with $v>0$. There is also a direct result on the $j$-line. Fix any finite set $\mathcal K$ of imaginary quadratic fields. Among all non-CM $J\in\mathbf Q$ of height at most $X$, the number admitting such a prime with its actual Cartan quotient field in $\mathcal K$ is

$$
                 \ll_{\mathcal K,\epsilon} X^\epsilon.                    \tag{2}

$$
In particular (2) applies to the nine imaginary quadratic fields of class number one together, without prescribing the two-division field, the conductor or the denominator. Both estimates count original invariants or original parameters and include the existential quantifier over primes.

For the integer parameters in (1), or integer invariants in (2), a rate with absolute $C>0$ is

$$
  \ll_{d\ {\rm or}\ \mathcal K}
  \exp\!\left(C\,\frac{\log X\,\log\log\log X}{\log\log X}\right)          \tag{3}

$$
for all sufficiently large $X$ (with threshold allowed to depend on the indicated fixed data). The statements allow an unbounded sequence of exceptional primes. In particular they supply no individual prime bound depending only on $d$ or $\mathcal K$.

## The actual quotient field and the range of primes

By [R1](R1-exact-remaining-image.md) the mod $p$ image at every nonsurjective $p>37$ is the normalizer $N$ of a nonsplit Cartan $C$. Its quotient character to $N/C$ cuts out an imaginary quadratic field $K$. Replacing $E$ by a quadratic twist multiplies its representation by scalars and preserves this quotient character and the containment in $N$. For $J\ne0,1728$ these are all models with this $J$. In (1) the sign field of $E[2]$ is $\mathbf Q(\sqrt{J-1728})=\mathbf Q(\sqrt d)$, with the trivial field allowed. Indeed $J-1728=c_6^2/\Delta$ and the squareclass of the discriminant of the cubic for $E[2]$ is that of $\Delta$. By [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) every odd prime ramifying in $K$ ramifies in this sign field. Consequently the finite list of imaginary quadratic fields ramified only above the prime divisors of $2d$ works simultaneously for all $t$, including every denominator.

Theorem (a) of Masser and Wüstholz, *Galois properties of division fields of elliptic curves*, p. 247, gives $p\le c\max(1,h(J))^\gamma$ here. Their $h$ is the absolute logarithmic Weil height of $j$ itself. We apply the theorem over $\mathbf Q$, where the determinant is surjective. Thus this estimate has no dependence on a twist, a conductor or the field $K$. In (1), $h(J)\le 2\log X+\log(1728+|d|)$; in (2) it is at most $\log X$. Therefore at most $O_{d\ {\rm or}\ \mathcal K}((\log(2X))^\gamma)$ primes enter. [Masser–Wüstholz, original theorem](https://archive.mpim-bonn.mpg.de/id/eprint/2936/1/preprint_1991_39.pdf).

## Trace zero at an inert prime

Let $q>3$, $q\ne p$, be inert in $K$. For a finite nonspecial residue $J\bmod q$, there exists a good local quadratic twist: put $b=J/(J-1728)$ and use $y^2=x^3-3bx-2b$, whose discriminant is $1728 b^2(b-1)$, a $q$-unit. Its $j$ is $J$. The trace of Frobenius on its $p$-torsion is zero modulo $p$, because a Frobenius lift lies outside $C$ and a quadratic twist preserves that coset. Trace zero there follows by identifying $C$ with the multiplications in $\mathbf F_{p^2}$: a semilinear map $x\mapsto a x^p$ squares to $N(a)$ and is nonscalar. This works even when the original chosen model has bad reduction.

Write $U_{p,q}$ for the finite nonspecial $j_0\in\mathbf F_q$ admitting a curve over $\mathbf F_q$ with Frobenius trace $0\bmod p$. We prove

$$
        |U_{p,q}|\le \frac{2(q+1+2g_p\sqrt q)}{p-1},\qquad
        g_p=1+\frac{(p-6)(p^2-1)}{24}.                                  \tag{4}

$$
Fix $\zeta\in\overline{\mathbf F}_q$ primitive of order $p$. The smooth connected projective full-level curve for bases with Weil pairing $\zeta$ has the stated genus: its projective index is $p(p^2-1)/2$, it has $(p^2-1)/2$ cusps and no elliptic stabilizers, so the genus formula gives $1+p(p^2-1)/24-(p^2-1)/4=g_p$. We use the geometric full-level curve, whose open points are isomorphism classes of curves with bases. See Castryck and Hubrechts, §2, formula (1), applied with level $p$ prime to the characteristic $q$. [Original article](https://arxiv.org/pdf/0902.4332).

Choose $g\in\mathrm{GL}_2(\mathbf F_p)$ of characteristic polynomial $T^2+q$. Its discriminant is nonzero mod $p$. Every Frobenius of trace zero and determinant $q$ is conjugate to $g$. Regard an ordered basis $B$ as a map from column vectors to $E[p]$. The semilinear descent datum on the fixed-pairing curve sends $B$ to $\sigma(B)g^{-1}$, transporting the curve by arithmetic Frobenius $\sigma$. The pairing changes first to $\zeta^q$ and then back to $\zeta$ since $\det(g)=q\bmod p$. Taking $m$ the order of $g$, the original component is defined over $\mathbf F_{q^m}$; the $m$-fold datum is its usual $\sigma^m$. Change of basis commutes with Galois transport, so this gives a cyclic finite Galois descent, also on the smooth projective completion. Its descended curve over $\mathbf F_q$ has genus $g_p$.

For each $j_0\in U_{p,q}$, choose one curve over $\mathbf F_q$ of that invariant. The centralizer of $g$ is either the group of units of $\mathbf F_p\times\mathbf F_p$ or of $\mathbf F_{p^2}$, and determinant is its surjective norm map. Hence a basis with Frobenius $g$ can always be adjusted in this centralizer to have pairing $\zeta$. The set of such bases on the chosen curve has size $p-1$ or $p+1$, the size of the norm-one centralizer. The geometric automorphism group of the curve is $\{\pm1\}$, so these yield at least $(p-1)/2$ distinct $\mathbf F_q$-points of the descended curve. Distinct $j_0$ give disjoint sets. The Weil bound gives (4).

For $z=t$ and $f(z)=1728+dz^2$, take $q\nmid d$. For $z=J$ use $f(z)=z$. Each nonspecial residue has at most two preimages in the first case and one in the second. The union of the preimages of $0,1728,\infty$ has size at most four in the first case (two, one and one) and three in the second. The point $\infty$ accounts for all possible denominators divisible by $q$. Thus every original $z$ belonging to the fixed pair $(p,K)$ reduces to at most

$$
          \nu(q)\le 4+2|U_{p,q}|\le C_0q/p\qquad(q\ge 4p^6)             \tag{5}

$$
projective residue classes. $C_0$ is absolute and does not depend on $p,d,K,q$.

## The sieve

Suppose $A$ consists of distinct rationals $z_i=u_i/v_i$ of height at most $X$. At each $q$ in a finite prime set $\mathcal Q$ let their projective residue classes number at most $\nu(q)>0$. Each integer $u_iv_j-u_jv_i$ for $i\ne j$ is nonzero of absolute value at most $2X^2$. Equal projective residues at $q$ force divisibility of this determinant by $q$, including the class at infinity. With $N=|A|$, Cauchy's inequality on the residue counts gives at least $(N^2/\nu(q)-N)/2$ colliding pairs. Summing $\log q$ per collision and using the determinant bound gives, whenever the denominator is positive,

$$
 N\le
 \frac{\sum_{q\in\mathcal Q}\log q-\log(2X^2)}
      {\sum_{q\in\mathcal Q}\log q/\nu(q)-\log(2X^2)}.                   \tag{6}

$$
This is the projective version of Gallagher's larger sieve. We have included its proof to account for numerator and denominator simultaneously. [Gallagher, Theorem 1](https://doi.org/10.4064/aa-18-1-77-81).

Choose $0<\epsilon<1$, put $Q=X^{\epsilon/3}$, and take inert $q\in[\sqrt Q,Q]$ with $q\nmid 6d$, omitting $d$ in (2). The prime number theorem in fixed arithmetic progressions and partial summation give

$$
                 \sum_{q\in\mathcal Q}(\log q)/q
                       =(1/4+o_{K,d}(1))\log Q.                         \tag{7}

$$
Indeed the inert classes occupy half of the reduced residue classes modulo $|\operatorname{disc}K|$; the logarithmic length of the interval is $\tfrac12\log Q$. The heights bound $p$ by a fixed power of $\log X$, so eventually $\sqrt Q\ge4p^6$ simultaneously for every prime being tested. For any $p>P_\epsilon$, with $P_\epsilon$ a sufficiently large absolute multiple of $C_0/\epsilon$, equations (5) and (7) give denominator at least $\log X$ in (6). Since $\sum_{q\le Q}\log q=O(Q)$, this bounds the number of $z$ at each $(p,K)$ by $O(Q/\log X)$. Summing over the polylogarithmically many $p$ and finitely many $K$ gives $O(X^\epsilon)$.

The finitely many $37<p\le P_\epsilon$ give finitely many rational $J$ independent of $X$. Indeed $X_{\rm ns}^+(p)$ has index $p(p-1)/2$ in the projective modular group, and Abramovich's $7/800$ times the index lower bound for complex gonality exceeds two throughout this range ($p\ge41$). Thus its genus exceeds one and Faltings applies separately to each curve. Each $J$ has at most two preimages under $f$. [Abramovich, Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), [Faltings, finiteness theorem](https://doi.org/10.1007/BF01388432). This proves (1) and (2); no computation of the rational exceptional set is asserted.

## Rate for integers

Write $L=\log X,\ l=\log L,\ l_3=\log l$. Integers $|z|\le \exp(L/l)$ already meet (3) by the trivial count. For $\exp(L/l)<|z|\le X$, one has $\log\log|f(z)|\ge l/2$ for large $X$, both for $f(z)=z$ and $f(z)=1728+dz^2$. The upper bound of Bajolet and Sha, Theorem 1.2, on the actual integral point $P\in X_{\rm ns}^+(p)(\mathbf Q)$ is

$$
        \log|j(P)| <41993\,13^p\,p^{2p+7.5}(\log p)^2.

$$
In particular $\log\log|f(z)|\ll p\log p$ with an absolute constant. Splitting into $p\ge l$ and $p<l$ gives $p\ge c_1 l/l_3$ for an absolute $c_1>0$. [Bajolet–Sha, Theorem 1.2](https://arxiv.org/pdf/1203.1187).

Now take $Q=\exp(BL l_3/l)$, with $B$ an absolute constant large enough that $p\log Q/(5C_0)\ge4L$. Again $\sqrt Q$ eventually exceeds every $4p^6$, and (7) applies to the fixed finite list. Equations (5)–(7) bound the count by $O(Q/L)$ per pair. The polylogarithmic number of pairs is absorbed by increasing $B$ by one. This proves (3).

## Prior counting results and remaining quantifiers

Zywina's Proposition 7.5 gives an $O_{E,\epsilon}(X^{1/2+\epsilon})$ exceptional count for integer parameters in one-variable families. Cojocaru–Grant–Jones, Definition 3 and Main Theorem, give stronger rational-parameter estimates in their $j$-usual case under their full generic image hypothesis (4). A polynomial $j$-map is $j$-unusual by their definition, and their estimate (2) in that case counts $O_{E,\epsilon}(X^{1+\epsilon})$ rational parameters under (4). Grant's genus-at-least-two bound (Lemma 1) counts points of one fixed curve, with its constant depending on the curve. The estimates here retain one fixed rotation field or a fixed two-division sign through the sum over all exceptional $p>37$. An infinite sequence in a fixed field whose counting function grows more slowly than every positive power of height remains possible. [Zywina, Proposition 7.5](https://pi.math.cornell.edu/~zywina/papers/Quantitative-HIT.pdf), [Cojocaru–Grant–Jones](https://www.alinacarmencojocaru.com/cojocaru-grant-jones-2011.pdf), [Grant, Lemma 1](https://math.colorado.edu/~grant/publications/exceptional.pdf).
