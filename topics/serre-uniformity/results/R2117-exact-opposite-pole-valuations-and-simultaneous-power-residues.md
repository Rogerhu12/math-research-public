# R2117 — Exact opposite-pole valuations and simultaneous original power residues

Take the original negative-square parameter $u=a^{2P},v=b^{2P}$ with positive unequal coprime $a,b$ prime to six, $P=p^h$ and $p>37$. Set $S=u^2-v^2$ and $P_-=(-S,2uS)$ on $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$. A rational half gives positive coprime $X,Y>1$ with $XY=b$ and $3^jX^{4P}-Y^{4P}=2z^2$, $j=1$ or $5$, for the same actual half and its odd index. For $P_+=(S,2vS)$ exchange $a,b$. Assume $q>5$ for primes $q$ of the opposite endpoint $a$ in the geometric assertions. At an original exceptional prime the signed Tate congruence gives $q\ge 2p-1$, so this holds automatically at the first layer.

Put $U=3^jX^{4P}$, $V=Y^{4P}$. For each $q\mid a$ exactly one of $9U-V,\ U-9V$ has valuation $P v_q(a)$, and the other has valuation zero. In particular
$$
                       3\in\mathbf F_q^{\times\,4P}.                 \tag{1}
$$
If $q$ splits in the original signed Cartan field $M=\mathbf Q(\sqrt{-3})$ and the original representation is in the nonsplit normalizer modulo $p$, this forces $2\in\mathbf F_q^{\times p}$ as well. If the original representation is also in the corresponding nonsplit normalizer modulo $P$ with the same sign, then
$$
          q\equiv1\bmod 12P,\qquad
          2\in\mathbf F_q^{\times P},\qquad 3\in\mathbf F_q^{\times\,4P}. \tag{2}
$$
At $h=1$ this applies to every original exceptional prime of the stated signed family. A single split prime of $a$ failing either residue condition therefore excludes a rational half of $P_-$, with no assumptions about the prime divisors of $b$. A positive-density set of single split primes excludes both halves, as proved below.

## The exact order at the given opposite pole

Use the [original chord and denominator calculation](../notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md). For coprime $c,d$, a divisor $\delta$ of $6$ satisfies $|c^2-3d^2|=\delta a^P$. At $q\mid a$ the element $s=c/d$ is integral with $s^2=3$ in the residue field. Put
$$
 H=s^2+4s+1,\quad A=s^2+2s+3,\quad B=s^2-2s-5,\quad L=s^2-3.
$$
The unscaled abscissa $h_0$ of $NG$ on $Y^2=X^3+3X$, $G=(1,2)$, has square $H^4/(A^2B^2)$. Both $A$ and $B$ are units: their residues at $s^2=3$ are $2(3+s)$ and $-2(1+s)$, whose vanishing would force $q\mid6$ or $2$. Likewise $H=4(s+1)$ is a unit. Division in $\mathbf Z[s]$ gives
$$
  3H^4-16A^2B^2=L\{L(-13s^4+48s^3+414s^2+1712s+3867)+2560(5+3s)\}.
$$
Since $(5+3s)(5-3s)=-2\bmod q$ and $q\nmid 2560$, the second factor is a unit. Therefore
$$
                 v_q(h_0^2-16/3)=v_q(L)=Pv_q(a).                    \tag{3}
$$

In the scaled coordinates $9h_0=A_0^2/B_N^2,\ C_0^2=A_0^4+243B_N^4,\ B_N=b^P$ take $C_0>0$. With $\tau=C_0/A_0^2$ we have $\tau^2=1+3/h_0^2$. The [quartic denominator factorization](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) gives $U=(C_0+A_0^2)/3^{2v_3(A_0)}$ and $V=(C_0-A_0^2)/3^{2v_3(A_0)}$. All denominators in the following identity are units at $q$, since $q\nmid b$ and $h_0$ is a unit:
$$
 -\frac9{16h_0^2}(h_0^2-16/3)=\tau^2-25/16
           =-\frac{(9U-V)(U-9V)}{16(U-V)^2}.                        \tag{4}
$$
At $q\mid a$ both $U,V$ are units. Common divisibility of the two numerator factors would imply $80V=0$ in the residue field. This proves the exact alternative. The same calculation applies at every half index, including the indices divisible by three.

If every prime of $a$ exceeds five, this supplies an integer test requiring no factorization of $a$: with $W=(9U-V)(U-9V)$ one must have $a^P\mid W$ and $\gcd(a,W/a^P)=1$. Both factors are nonzero since $X,Y$ are prime to three and $j$ is one or five. The primes of $a$ partition uniquely as $a=a_1a_2$, with $(a_1,a_2)=1$, $a_1^P\mid9U-V$, $a_2^P\mid U-9V$, and with exactly the stated valuations. In particular each $a_i\le(9\cdot3^j)^{1/P}\max(X,Y)^4$. Testing a candidate $(X,Y)$ modulo $q^{Pv_q(a)+1}$ checks both the required divisibility and the required failure at the next digit.

Modulo $q$, (4) gives $(Y/X)^{4P}=3^k$ where $k=j+2$ or $j-2$. The possibilities $-1,3,7$ are prime to $4P$. Bezout in the cyclic residue group proves (1). More generally for $b>1$ put $m=\gcd_{\ell\mid b}v_\ell(b)$. Both $X,Y$ are $m$th powers. If $D$ denotes the largest divisor of $4Pm$ relatively prime to the actual $k$, Bezout gives $3\in\mathbf F_q^{\times D}$. At a prime dividing $k$ the exact condition is that the class of $3$ in $\mathbf F_q^\times/\mathbf F_q^{\times\,4Pm}$ is killed by $k$.

## The original split Tate representation

At $q\mid a$ splitting in $M$, the decomposition action is in the nonsplit Cartan at the level assumed in (2). A quadratic twist gives a Tate representation; the twisting signs are scalar in the Cartan. A Cartan element with a primitive eigenvector over $\mathbf Z/P$ is scalar: identify the free module with the unramified quadratic order modulo $P$, in which a primitive vector is a unit, and cancel that unit in the eigenvector relation. The Tate line has a primitive generator. Frobenius on the two diagonal factors consequently gives $q=1\bmod P$; the full action on the Tate curve's $P$-torsion is trivial since its quotient line is trivial and all elements act as scalars. Thus its Tate period is a $P$th power locally. In the original
$$
                   j=-432(u^2-v^2)^2/(uv)^2
$$
the unit class of the Tate period after removing uniformizer powers is $-[432]$ in additive notation modulo $P$th powers: the factor $(u/v)^2$ is a $P$th power, $1-(u/v)^2$ is a principal unit and so is a $P$th power, the sign is a $P$th power, and the Tate expansion is $j^{-1}(1+O(j^{-1}))$. Here $q\ne p$, as already follows at the original first-level poles. The resulting $4[2]+3[3]=0$ is the original Tate relation already used in the [five-isogeny calculation](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md). There it is combined with the Frey Tate classes at primes of $X$ and $Y$. Here (1) gives $[3]=0$ at a prime of the opposite endpoint $a$, hence $[2]=0$ there. Also $q=1\bmod3$ and $(3/q)=1$ imply $q=1\bmod12$. This proves (2). With only first-level Cartan containment one uses the same proof with modulus $p$, retaining (1) at level $4P$ from the given endpoint exponents.


## A size consequence from two independent rational units

The subgroup of $P$th powers in (2) has order $(q-1)/P$. It contains the distinct residues $\pm2^i3^k$ for all $i,k\ge0$ with $2^i3^k<q/2$. Uniqueness of prime factorization distinguishes the positive integers, and the size restriction also distinguishes the negative residues from them. Flooring both coordinates of points in the open triangle $i\log2+k\log3<\log(q/2)$ proves
\[
 q-1\ge 2P\,\#\{(i,k)\in\mathbf Z_{\ge0}^2:2^i3^k<q/2\}
 \ge\frac{P(\log(q/2))^2}{\log2\log3}.
\]
This consequence uses the actual prime and power level; no enumeration of possible exceptional primes enters.

## Independence from the two opposite-endpoint comparison traces

Fix any finite Galois extension $D/\mathbf Q$ of $2$-power degree containing the splitting field of $T^4-3$ and $\mathbf Q(\sqrt{-3})$. It may include the fixed quartic square-class fields as well. Put $K=D(\mu_P)$ and
$$
 F:y^2=x^3+4x^2+6x,\qquad B:y^2=x^3+8x^2-2x,\qquad
 H=K(F[P],B[P]).
$$
These are the two non-CM curves appearing in the [opposite trace comparison](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md). Among the rational primes splitting completely in $H$ at which $432$ is a $P$th power, the relative density of primes satisfying (2) is exactly $1/P$. In particular positive-density sets of primes satisfy even trivial Frobenius on both fixed modules, the fixed quartic tests and the original scalar period condition, and fail the necessary test for the opposite half. This counts prime conditions. An original exceptional parameter with any prescribed list of these primes would be a further assertion.

For each of $F,B$ the mod-$p$ representation is irreducible. By Mazur's prime-isogeny theorem reducibility for $p>37$ is possible only at $43,67,163$. At those three primes the Frobenius discriminant of $F$ at $5$ is $-16$ (trace $-2$); the discriminant of $B$ at $13$ is $-36$ (trace $4$). Both discriminants are nonsquares in all three prime fields, since each prime is $3\bmod4$. The traces follow from the short finite-field counts below. [B. Mazur, *Rational isogenies of prime degree*, Invent. Math. 44 (1978), Theorem 1](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf)

Both curves have $v_3(j)=-2$, using $j=256(a_2^2-3a_4)^3/(a_4^2(a_2^2-4a_4))$ in these equations. The Tate representation at $3$ therefore supplies all the transvections on one line, with coefficient module $\mathbf Z/P$: tame inertia acts on the root of the Tate period with coefficient $2$ times a $p$-adic unit, and a quadratic twist has trivial sign on this pro-$p$ group. Irreducibility modulo $p$ moves this line to another line independent modulo $p$. The two primitive generators form a basis over $\mathbf Z/P$; in it, the two full parameter groups give all upper and lower elementary matrices. They generate $\operatorname{SL}_2(\mathbf Z/P)$ by elementary row operations over the local ring. The determinant is cyclotomic, so the group over $\mathbf Q(\mu_P)$ is precisely this special linear group $G$. It is perfect: commutation with $\operatorname{diag}(2,1/2)$ produces each upper and each lower elementary matrix since $3$ and $3/4$ are units. Its intersection of fields with $K/\mathbf Q(\mu_P)$ is trivial, since the latter is Galois of $2$-power degree, and a perfect group has no nontrivial solvable quotient. Thus both projections of $\operatorname{Gal}(H/K)$ onto $G$ are surjective.

This subdirect product has no quotient of order $p$, including at $h>1$. For a homomorphism to $\mathbf F_p$, its restriction to the kernel of the first projection gives a conjugation-invariant homomorphism $N\to\mathbf F_p$ on a normal subgroup $N$ of the second $G$. Filter $N$ by its intersections with the principal congruence groups $G_i$ modulo $p^i$, $1\le i\le h$. The layers inject through $1+p^i A\mapsto A\bmod p$ into $\mathfrak{sl}_2(\mathbf F_p)$ and are stable under conjugation by $\operatorname{SL}_2(\mathbf F_p)$. Its adjoint module is irreducible and nontrivial: stability under conjugation by upper and lower unipotents for all parameters gives stability under the commutators with both elementary nilpotents by interpolation of quadratics, hence an ideal in the simple Lie algebra $\mathfrak{sl}_2$ in characteristic $p>3$. The graded layers therefore have zero invariant homomorphisms to $\mathbf F_p$. Induction upwards from $G_h=1$ kills $N\cap G_1$. The image of $N$ modulo $p$ is either central or the whole special linear group, by simplicity of $\operatorname{PSL}_2(\mathbf F_p)$ and perfection of $\operatorname{SL}_2(\mathbf F_p)$. Both have no quotient of order $p$. The remaining homomorphism from the subdirect product factors through the first copy of $G$, which is perfect. This proves the claim.

At primes over $2,3$ in $K$ the ramification indices are powers of two, since $\mathbf Q(\mu_P)$ is unramified there and $D$ has $2$-power degree. Valuations show that $2^i3^k\in K^{\times P}$ forces $P\mid i,k$. Kummer theory therefore gives a group $(\mathbf Z/P)^2$ for $K(2^{1/P},3^{1/P})/K$. Its intersection with $H$ is $K$ because every nontrivial abelian $p$-group has a quotient of order $p$. Over $H$, write the two Frobenius exponents as $c_2,c_3$. The original period relation is $4c_2+3c_3=0$, which cuts out $P$ elements. Exactly the zero pair supplies (2), since split primes of $K$ already have $3$ a fourth power and $(4,P)=1$. Both the entire line and its zero are invariant under conjugacy over $\mathbf Q$ (the radicals have rational radicands and the action on the exponents is scalar). Chebotarev gives the stated relative density.

## One split prime excludes both original halves

In the positive-density set above take $q$ for which $c_3\bmod p$ is nonzero and $4c_2+3c_3=0\bmod P$. These comprise the fraction $(p-1)/p$ of the primes splitting in $H$ with $432$ a $P$th power. Both $2$ and $3$ fail to be $p$th powers. If $q\mid a$, (1) excludes $P_-$ directly. For $P_+$ this same $q$ is on the tested endpoint. A proposed rational half would give the exchanged primitive equation of the same signature with $q\mid X$ or $q\mid Y$ for its own distinguished factors. Its Frey curve has nonscalar Frobenius at $q$, whereas the fixed comparison curve $F^{(e)}$ for its sign $e$ has scalar Frobenius because $q$ splits in $F[p]$. This excludes the other half for any coprime other endpoint.

In detail, for $P=p^h$ write the two bases first as $p$th powers of $X^{P/p},Y^{P/p}$. The [fixed Bennett–Skinner module comparison and its Tate units, equation (6)](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md) apply at the residual prime $p$. Modulo $p$th powers its Tate unit at $q\mid X$ is $3^{2j}2^{-12}$, and at $q\mid Y$ it is $-2^{-6}3^{-j}$. Since $4[2]+3[3]=0$ at these prescribed primes, their classes are $-(36+8j)[2]/3$ and $(4j-18)[2]/3$. Both are nonzero for $j=1,5$ and $p>37$. Its discriminant valuation is divisible by $p$, $q=1\bmod p$, and a nonsplit multiplicative twist contributes a scalar sign. The remaining nontrivial unramified unipotent gives the nonscalar Frobenius asserted above. The irreducible global comparison identifies the actual modules. This application uses the verified arithmetic of $q$ and the half's primitive equation.

For a cubic $F_C$ with $v_2(S)\ge8$, the [individual class calculation](../notes/2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) now gives two independent unramified quadratic classes and $4\mid h(F_C)$ from this one opposite pole, using the established nonsquare product. At $v_2(S)\ge9$ in the matched case it likewise gives two independent classes in the rational two-Selmer group of the matched CM model. The primes described here split on the full two fixed $P$-division modules; the failure at the good prime is visible in the actual Frey local extension, beyond a trace-discriminant test.

## Algebraic certificate and verification

The exact-valuation identity in §1 was checked by the root with integer polynomial arithmetic, with every coefficient of the difference equal to zero. Its second factor reduces to $2560(5+3s)$ modulo $s^2-3$, and $(5+3s)(5-3s)\equiv-2$ shows precisely why no prime $q>5$ can increase that valuation.

The complete 16224-character source [note](../notes/2026-12-08-exact-valuations-and-power-residues-at-the-opposite-original-endpoint.md) was read at commit `265e464e21059c7d4cf54c52b7df6ebe1a7c61ed`, blob `13c37c9367f34f5fa102b46f7dcb579918c1eb1d`. The root read the full earlier chord/denominator input (blob `e26a123edbfac04c435ef247169551a47b0f7039`) to check the actual half, the factor $\delta\mid6$, the same index, and all coprimality conditions. It independently checked the unique two-factor alternative, the cyclic-group Bézout step, the original split Cartan line, the absence of a cyclic $p$-quotient in the full subdirect product, the radical intersection, and the exclusion of the second half from the actual nonscalar Tate extension.

For completeness the two small trace inputs in the full-image proof are directly given by the finite character sums $a_5(F)=-2$ and $a_{13}(B)=4$; the three potentially remaining primes in that proof are $3\bmod4$, making $-16$ and $-36$ nonsquares. This verifies irreducibility for every $p>37$, rather than assuming a residual image from a finite scan. The alternative already registered Lemos criterion applies as well since each fixed curve is non-CM and has a rational two-isogeny.

The formal statement does not use the four least-prime computations in the source. It proves constraints on an original half and the stated densities among necessary local prime conditions. It does not assert that those prime conditions are realized by exceptional elliptic curves, and it leaves the possible surviving half configurations and absolute uniformity bound open.
