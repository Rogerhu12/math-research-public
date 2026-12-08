# An absolute finite set of possible pole primes for loss after one abelian step

Let $E/\mathbf Q$ be non-CM with an actual nonsplit-normalizer prime $p>37$. Let $q$ be a genuine pole of $J=j(E)$, set $M=\mathbf Q(\zeta_3)$ and $T=\mathbf Q(E_{\rm tors})$, and take any $B_c:y^2=x^3+c$ with $c\in\mathbf Q^\times$. There is an absolute integer $C_0$ with the following property, uniform in $E$, $p$, $q$ and $c$:
$$
             M(B_c[q])\subset T\quad\Longrightarrow\quad q\le C_0.           \tag{1}
$$
As a result, for every $q>C_0$, $j\ge1$, all of $H^1(\mathbf Q,B_c[q^j])$ injects into $H^1(T^{\rm ab},B_c[q^j])$. All independent rational marks modulo $q$ on this same curve have full joint $q$-adic Kummer image there. If the original exception has $2p-1>C_0$, these statements hold at all of its genuine poles and for every $B_c$, simultaneously prime by prime. The constant bounds the possible loss of the first layer in the [whole division field criterion](./R2119-the-whole-original-division-field-and-its-first-abelian-step.md). Existence of an exceptional original elliptic curve is consistent with such full Kummer images.

At all but a finite set of rational $J$ one may take the explicit cutoff $83\,432\,853\,504\,001$. The exceptional set in this numerical assertion comes from a fixed collection of at most twelve small-prime modular problems over the one fixed field $M$. The absolute existence in (1) applies to those invariants as well.

The [large-prime theorem](./R2119-residual-cm-containment-forces-a-37-smooth-pole-neighbor.md), proof blob 0fdd9daaaffe1886cce96bbe710ed982d862adca, proves that the containment in (1) makes every prime factor of $q-\chi_M(q)$ at most $37$. It uses both the nontrivial anti-character at the true pole and the actual diagonal character of the original curve on wild inertia at a putative large prime divisor. Our additional step bounds each of the remaining prime exponents uniformly across the changing non-CM curve.

## Bounding the small prime powers without a bound on the curve

Assume the containment in (1), put $k=q-\chi_M(q)$, and fix a prime $r\le37$ dividing $k$. All genuine poles are greater than $37$. Over $M$ project $x/\bar x$ for the mod-$q$ CM character onto its full $r$-primary part, and denote the resulting anticyclotomic character by $\theta$. At $q$ its inertia for $B_1$ has order $r^{v_r(k)}$ by the split and inert calculations of the whole division field result. Replacing $B_1$ by $B_c$ changes the ratio by the quotient of a sixth root of unity by its conjugate, hence by a cube root of unity. This has no effect on its inertia order for $r\ne3$; for $r=3$ it can decrease that order by at most a factor of three. The simultaneous three-torsion argument in [the single possible pole theorem](./R2119-at-most-one-original-pole-can-lose-a-residual-kummer-layer.md) therefore gives $v_3(k)\le2$, and $v_3(k)\le1$ for the actual $C$ since $C\simeq B_1$ over $T$.

For $r\ne3$ put $b=1$ for odd $r$ and $b=2$ for $r=2$. Let $\theta'=\theta^b$. This character descends after deleting the $q$-adic coordinate except for its determinant. Indeed the discarded kernel is a normal subgroup of $\mathrm{SL}_2(\mathbf Z_q)$ under the original group, maps modulo $q$ onto either a central group of order dividing two or the entire perfect special linear group, and has pro-$q$ congruence kernel. The factor $b$ pays even for the central involution. Denote the reduced image of $G_M$ by $G'$, and retain the rational ambient image for complex conjugation as before.

Take $i$ in a pro-$r$ Sylow subgroup of inertia at $q$ mapping to a generator of the target inertia image. In $G'$ the element $i^b$ acts trivially at all coordinates except possibly the $r$-adic coordinate and the single determinant at $q$. The potentially multiplicative Tate sign is killed by $b$ when $r=2$, and is already trivial for odd $r$. At $r$ its matrix in the local Tate basis is a single upper unipotent $U$. Thus we may write $i^b=(U,z)$ in these two recorded coordinates, with $z$ a central determinant coordinate.

Suppose the $r$-adic projection of $G_M$ contains in this basis a matrix $\operatorname{diag}(w,1)$ with $w>1$ a rational integer. Pick $h\in G'$ lifting it, without prescribing any other coordinate. Then $[h,i^b]$ has $r$ component $U^{w-1}$ and all its other components are $1$. Its character under $\theta'$ vanishes since it is a commutator of two elements of $G'$. Inside the product the element $(i^b)^{w-1}$ differs from this commutator only by the central determinant at $q$. Consequently their commutators with $c_\infty$ agree. The anticyclotomic property yields
$$
                         \theta(i)^{\,2b^2(w-1)}=1.                         \tag{2}
$$
The identical proof applies to $\operatorname{diag}(w,w^{-1})$ with $w-1$ in (2) replaced by $w^2-1$. This use of a single matrix in the actual $r$-adic image works in an arbitrary integral Tate basis and requires no independence between different original prime-adic images.

Apply Arai, *On uniform lower bound of the Galois images associated to elliptic curves*, JTNB 20 (2008), 23–43, [Theorem 1.2, p. 24](https://www.numdam.org/item/10.5802/jtnb.614.pdf#page=3). For each fixed $r$ there is an $n_r\ge1$ depending only on $M,r$ such that $\rho_{E,r}(G_M)$ contains $1+r^{n_r}M_2(\mathbf Z_r)$ for every non-CM $E/M$. Apply this in the local Tate basis with $w=1+r^{n_r}$. Formula (2) gives $v_r(k)\le n_r$ for $5\le r\le37$ and $v_2(k)\le n_2+3$. Combining the absence of all larger prime factors and the three-adic bound gives, for example,
$$
                C_0=1+2^{\,n_2+3}3^2
                        \prod_{5\le r\le37,\ r\ {\rm prime}}r^{n_r}.
$$
This proves (1). No effective values for the small exceptional curves in Arai's Theorem 1.2 are used.

For the numerical assertion use [Arai, Theorem 1.3, p. 24](https://www.numdam.org/item/10.5802/jtnb.614.pdf#page=3) over the same fixed $M$ and take the union of the finitely many exceptional sets for the primes through $37$. Outside this union the determinant-one congruence group is contained to level $11$ at $2$, at most $3$ at $5$, $2$ at $7$, $1$ at $11,13,17,19$, and $0$ at $23,29,31,37$. For the positive levels take $w=1+r^n$ in $\operatorname{diag}(w,w^{-1})$. For odd $r$ one has $v_r(w^2-1)=n$, and at $2$ it is $12$ for $n=11$. For the four level-zero primes take any integer $w$ prime to $r$ and different from $\pm1$ modulo $r$ to exclude $r\mid k$. Hence
$$
         k\mid 2^{15}3^2 5^3 7^2\cdot11\cdot13\cdot17\cdot19 .
$$
Since $q=k+\chi_M(q)$ this gives the claimed numerical cutoff outside the stated finite set. Finally apply (1) and the exact first abelian step theorem to obtain all the cohomology and marked consequences.


## Verification record

The complete source is immutable Git blob `45404a53f3b09a24460aaed37cf8076367e12c64`. Root and height independently read the proof, and each read Arai's original Theorems 1.2 and 1.3 on p. 24. The fixed number field in both applications is always $M=\mathbf Q(\zeta_3)$; the curve may vary. The central involution and the potentially multiplicative sign at $2$ are both paid in the factor $2b^2$, and the determinant-only remainder of the commutator is central in the same projected rational image. Root independently multiplied the numerical factors as exact integers, obtaining $83\,432\,853\,504\,000$ for the neighboring integer and one more for the pole cutoff. The finite-exception numerical cutoff is distinguished from the unconditional, not effectively evaluated, constant $C_0$. Neither is a bound for the original exceptional prime without an additional argument forcing residual loss.
