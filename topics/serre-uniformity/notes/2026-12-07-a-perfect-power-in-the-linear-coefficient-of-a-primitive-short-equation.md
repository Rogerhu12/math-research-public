# A perfect power in the linear coefficient of a primitive short equation

Let $p>37$ be prime. Take nonzero signed integers $u,B$ with $\gcd(3u,B)=1$ and $B$ odd, and assume that
$$
                    E:\quad Y^2=X^3+3uX+B
$$
is nonsingular and non-CM. If $p\mid v_q(u)$ for every $q\ge5$, then $\bar\rho_{E,p}$ is surjective. This includes $u=\pm2^h3^t y^p$ for arbitrary $h,t\ge0$ and arbitrary signed $y$ prime to six. The odd constant $B$ need only satisfy the indicated coprimality. The same conclusion holds for every quadratic twist.

Here is a simultaneous form when some valuations do not have the indicated divisibility. Let $P_0$ be the squarefree product of any finite nonempty set of actual exceptional primes $p>37$ for this one $E$, and define
$$
 S=\prod_{\substack{q\ge5\\P_0\nmid v_q(u)}} q,\qquad
 m(S)=\dim S_2(\Gamma_0(24S)).
$$
For every $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the part of $P_0$ coprime to $q$ divides
$$
    \det\big((q+1)^2-T_q^2\mid S_2(\Gamma_0(24S))\big)
    \quad\text{and hence is at most } (q+1)^{2m(S)}.                  \tag{1}
$$
In particular $5\mid u$ for every such curve. If $P_0\mid v_5(u)$, then $P_0\le36^{m(S)}$. This estimate depends only on the primes where divisibility of the linear coefficient fails. It uses the distinct residual primes once; (1) asserts no congruence of higher depth.

## The original curve at two, three and five

Suppose the mod-$p$ image lies in the nonsplit Cartan normalizer. The original calculation before the perfect-power hypothesis on the constant in [the primitive short-equation note](2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) gives
$$
                  B^2+4u^3=3^j Z^p,\qquad j\in\{0,2\},\qquad
                               \gcd(Z,6uB)=1.                           \tag{2}
$$
Here $Z$ is a nonzero signed integer. Indeed the original model has discriminant $-432(B^2+4u^3)$ and $J=6912u^3/(B^2+4u^3)$. Its minimal discriminant valuation at two is four. Its finite projective inertia contains a three-cycle and embeds both in the original projective dihedral group and in $A_4$, the supersingular geometric automorphism group modulo its signs. The rotation subgroup of order three is unique in the dihedral group and is self-normalizing in $A_4$. This makes the Cartan character unramified at two. Every prime $q\ge5$ dividing the discriminant is a true pole by primitivity. On the Tate model projective inertia is unipotent, hence has trivial image in the original nonsplit normalizer at a pole. The Cartan quotient is unramified at $p$. Its imaginary quadratic field is thus $\mathbf Q(\sqrt{-3})$, ramified at three. By R1318 the two-torsion sign is then ramified at three, so $3+v_3(B^2+4u^3)$ is odd. A positive valuation of $B^2+4u^3$ at three forces $3\nmid u$, and R2 excludes a pole at three, so this valuation is at most three. The other valuations of this odd integer are those of the original reduced denominator and are multiples of $p$. This proves (2). If $3\mid u$, then $j=0$.

At five the original model has good reduction. A bad prime five would be a pole, contrary to R2 for $p>37$. The Frobenius of five lies outside the nonsplit Cartan because five is inert in $\mathbf Q(\sqrt{-3})$. Its trace is zero modulo $p$, hence zero as an integer by the Hasse bound. The Hasse invariant of $Y^2=X^3+3uX+B$ modulo five is the coefficient of $X^4$ in $(X^3+3uX+B)^2$, namely $6u$. Supersingularity forces $5\mid u$ and primitivity yields $5\nmid B$. This original local step applies before any descent on the linear coefficient.

## An auxiliary equation of signature $(p,p,2)$

For a chosen $p\mid P_0$ write $h=v_2u,\ t=v_3u$ and $u=2^h3^t c y^p$, where $c$ is positive, $p$-power-free, supported away from six, and $y$ is a signed integer prime to six. There can be primes common to $c$ and $y$. Set $a_0=2+3h$, $b_0=3t$, and reduce the exponents prime by prime to write
$$
             2^{a_0}3^{b_0}c^3=A_2 w^p,\qquad
             A_1=3^j,\qquad Y=-wy^3 .
$$
Here $A_2>0$ is $p$-power-free and $w>0$. Then (2) gives
$$
                            A_1 Z^p+A_2 Y^p=B^2 .                        \tag{3}
$$
The three entries $A_1Z,A_2Y,B$ are pairwise coprime; this uses (2) and $jt=0$. At primes at least five, $A_2$ is supported on $S$ since $3$ is invertible modulo $p$. An exceptional $p$ that divides $A_2$ is itself a divisor of $S$. At any prime $q\ge5$ dividing $u$ with $P_0\mid v_q(u)$, the even term $A_2Y^p=-4u^3$ is divisible by $q$ while $q\nmid A_2$; in particular $q\mid Y$ and $|ZY|>1$. This last fact supplies the nontriviality condition in level lowering.

If $h=1$, then $v_2J=11$, excluded by the [original dyadic classification](2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md). For $h\ge2$, the whole even term has valuation $2+3h\ge8$. With the sign of $B$ chosen as in Bennett–Skinner, §2(v), the Frey curve has multiplicative reduction at two. For $h=0$, the even coefficient has valuation exactly two; both variables are odd, and the sign of $B$ can be chosen as in §2(iii). Lemma 2.1(b) in that case gives a factor of four or eight at two, including the radical factor. At odd primes Lemma 3.2 leaves only primes dividing $A_1A_2$, each with conductor exponent one. Lemma 3.3 supplies a weight-two newform $g$ of trivial character and level dividing $24S$. If $p\mid A_2$ it restores one factor of $p$ to the prime-to-$p$ conductor, already available in $S$. If $p\nmid A_1A_2$, no restoration is required. The conductor includes only the indicated $p$-power-free coefficients; a prime transferred to $Y$ contributes no new odd factor. [Bennett and Skinner, §§2–4](https://doi.org/10.4153/CJM-2004-002-2)

## A single Hecke operator

At each $q$ in (1) the auxiliary Frey curve has multiplicative reduction by Bennett–Skinner Lemma 2.1(b). For $p\ne q$ its mod-$p$ representation is unramified there and has trace $\pm(q+1)$ modulo $p$ on Frobenius, by the Tate description. By level lowering this is $a_q(g)$ modulo a prime of its coefficient field over $p$. View $g$ as an oldform if necessary in $S_2(\Gamma_0(24S))$. For every such $p$ the integer determinant in (1) therefore vanishes modulo $p$. Integrality follows from the usual integral Hecke lattice. It is positive whenever the space is nonzero, because the eigenvalues of $T_q$ are real and bounded by $2\sqrt q$ in every embedding. Every eigenvalue of $(q+1)^2-T_q^2$ is thus in $[(q-1)^2,(q+1)^2]$, proving the simultaneous estimate. If the space is zero the determinant is one, and the required level-lowered system cannot exist.

Under the theorem's perfect-power hypothesis, apply this with $P_0=p$, $S=1$ and $q=5$; the necessary divisibility $5\mid u$ was proved on the original curve. The space $S_2(\Gamma_0(24))$ has dimension one. Its normalized form is $\eta(2z)\eta(4z)\eta(6z)\eta(12z)$, with fifth coefficient $-2$ by direct expansion. Hence the fixed integer in (1) is $36-4=32$. No prime exceeding $37$ can divide it. Equivalently the genus-one dimension alone gives $p\le36$. R1 concludes surjectivity. [Level 24 newform and eta product](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/24/2/a/a/)

The exponent hypothesis permits the necessary factor five in the original linear coefficient: for instance $u=\pm5^p y^p$ with $\gcd(y,30)=1$ and arbitrary odd $B$ coprime to $3u$ satisfies the theorem while already passing $5\mid u$. Other primes in $y$ may be arbitrarily large or numerous. The auxiliary representation enters through its own local trace and its level-lowered newform; the original representation enters through (2), the dyadic valuation and its Frobenius at five.

Fix any finite set $T$ of primes at least five. An effective consequence for one curve and all residual primes follows from the [denominator-free support bound of R2099](2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md). The radical of $6c_4(E)$ on this integral equation divides $6\prod_{q\in T}q$ whenever all prime factors of $u$ outside six lie in $T$. Thus R2099 gives an effective constant $F_T$ bounding every actual exceptional prime, uniformly in all exponents and in $B$. Let $M_T$ be the product of the primes in $(37,F_T]$, taking the empty product to be one. Every non-CM primitive member with
$$
          u=\pm 2^h3^t\prod_{q\in T}q^{M_T e_q},\qquad h,t,e_q\ge0,
$$
has full mod-$p$ image for all $p>37$, simultaneously. Indeed any exceptional $p$ would divide $M_T$ and all the indicated valuations, contrary to the level-$24$ calculation. This permits arbitrary fixed $T$ containing five, with no bound on the number or size of its primes, and no prime-support restriction on the odd constant term other than primitivity.
