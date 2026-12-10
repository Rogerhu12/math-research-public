# All coefficient classes on the original reciprocal integers and a fixed-numerator bound

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM and let $J=A/D$ be its reduced invariant with $D>0$. A layer $p^h$, $p>37$, always denotes an attained nonsplit-normalizer layer of this curve. Write $K$ for its actual imaginary quadratic quotient.

For every reciprocal positive integer $J=1/D$, the representation is surjective at every $p>37,\ p=1\bmod4$. It is surjective at **every** $p>37$ if $2$ or $3$ divides $D$. When $(D,6)=1$, the same conclusion holds if every possible rotation field has a supported witness as in §4, in particular when $d=\operatorname{sf}(1728D-1)$ satisfies the explicit uniqueness criterion (3) below. This includes prime $d$, as well as a family with arbitrarily many moving prime factors. A denominator-independent effective bound for more general square numerators gives the proof.

## 1. A finite integer for each positive square numerator

Suppose $A$ is a positive square prime to six and $0<J<1728$. In any proposed exception $D$ is coprime to $6p$ by [R35](R35-prime-power-tate-criterion.md). Define

$$
 d=\operatorname{sf}(1728D-A),\qquad F=\mathbf Q(\sqrt{-d}).

$$
For every proposed exception with $K=F$ all its layers satisfy

$$
                  p^h\le\max(A,|1728-A|)^8.                       \tag{1}

$$
In fact they divide one and the same explicit nonzero integer $H(A)$, defined below, independently of the denominator and the field. Equality $K=F$ holds automatically for $p=1\bmod4$ by [R1927 (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md). Section 2 supplies an all-residue-class test directly from the prime factors of $d$.

Use either root $w$ of $w+w^{-1}=2-J/432$. Its field $\mathbf Q(\sqrt{J(J-1728)})$ equals $F$ because $A$ is a square. At a true pole $q$, the trace has negative valuation and the roots have distinct integral valuations in $\mathbf Q_q$: after dividing the root by the trace the polynomial has distinct simple residual roots zero and one. Thus $q$ splits in $F$. When $F=K$ the full split Tate criterion gives $q=1\bmod p^h$ and $D=1\bmod p^h$. Away from true poles the only nonunit places of $w$ are the conjugate places over two and three, with valuations $\pm4,\pm3$, respectively.

At these two primes [R20 §§5–6](R20-exact-quotient-field-and-small-unit-tests.md) gives same-invariant good quadratic twists. The traces are $a_2=-1$, and $a_3=1$ when $J=1\bmod3$ or $a_3=-2$ when $J=2\bmod3$. For each $\ell=2,3$ let $r_\ell$ be the ratio of the roots of $X^2-a_\ell X+\ell$, with either ordering. The fields of the two ratios are $\mathbf Q(\sqrt{-7})$ and $\mathbf Q(\sqrt{-11})$ or $\mathbf Q(\sqrt{-2})$, respectively. The twelfth-power ideal character of [R2118 (2)](R2118-full-depth-inertia-and-principal-ideals.md) is trivial on true pole ideals. Its value on the ratio of the two ideals above $\ell$ is $r_\ell^{\pm12}\bmod p^h$, using the same coefficient embedding: inertia after the good twist is scalar and the two Frobenius eigenvalues of this same twist are the two roots, distinct modulo $p$. The initial quadratic sign is killed by the twelfth power. This gives

$$
 A\equiv a_\xi=432(2-u-u^{-1})\pmod {p^h},
 \qquad u=\xi r_2^{\pm4}r_3^{\pm3},\qquad \xi\in\mu_{12}.         \tag{2}

$$
Indeed $w/(r_2^{\pm4}r_3^{\pm3})$ has twelfth power one, hence is the reduction of a twelfth root of unity since $p>37$. The local embedding can be fixed once, with the signs in (2) covering the possible orderings.

Both $a_\xi$ and all its conjugates are real and lie strictly between zero and 1728. To check integrality, if $\pi,\bar\pi$ are the two integral Weil roots at $\ell$, then $r_\ell=\pi^2/\ell$, $r_\ell^{-1}=\bar\pi^2/\ell$. The multiplier $432=2^4 3^3$ clears every denominator in each term. All conjugates of $u$ have absolute value one. In the field $L=\mathbf Q(\mu_{12},\sqrt{-7},\sqrt{-11})$, or with $\sqrt{-2}$ in the last slot, there is an automorphism fixing $\mu_{12},r_3$ and inverting $r_2$: seven ramifies in $\mathbf Q(\sqrt{-7})$ and is unramified in the compositum of the other displayed fields. If $u+u^{-1}$ were rational, this automorphism would fix or invert $u$. The first case forces a nonzero power of $r_2$ to be one, and the second forces a nonzero power of $r_3$ to be a root of unity. The Weil roots at each of two and three have norm $\ell$ and trace prime to $\ell$, so their quotient has opposite nonzero valuations at the two primes over $\ell$. Both cases are impossible. In particular no endpoint $0,1728$ occurs. All $a_\xi$ belong to the real subfield $L^+$, of degree at most eight.

Define $H(A)$ as the product of $|N_{\mathbf Q(a_\xi)/\mathbf Q}(A-a_\xi)|$ over the finite list (2), allowing repetitions and both ternary rows. It is a positive integer because no $a_\xi$ is rational. For the one term giving the congruence, $p^h$ divides its norm by integrality (even divisibility of one local conjugate suffices). At every real embedding $|A-a_\xi|\le\max(A,|1728-A|)$, proving (1). Thus even across different curves all occurring prime powers with the same $A$ divide $H(A)$. A positive sixth power $A$ permits order four in place of twelve by [the lower-power principal identity](R2119-original-square-shifts-at-every-coefficient-prime-congruent-to-one-modulo-four.md), since $v_3J=0$. In that case $L$ only needs $\mu_4$ and the exponent eight in (1) can be replaced by four.

## 2. Identifying the actual field with arbitrarily many potential ramification primes

For the same $A,J$, $d$ is squarefree prime to six, $d=23\bmod24$, because $A$ and the square removed from $1728D-A$ are units and squares modulo 24. Both two and three split in $F$. For any original exceptional $p$, write $K=\mathbf Q(\sqrt{-m})$ with $m>0$ squarefree. Necessarily

$$
  m\mid d,\quad m=23\bmod24,\qquad
               (m/q)=1\quad\text{at every }q\mid d/m.             \tag{3}

$$
Here $(m/q)$ denotes a Legendre symbol. In particular when $m=d$ is the only divisor satisfying (3), the bound of §1 applies to every coefficient residue class.

Indeed the good twists at two and three have nonzero Frobenius trace modulo $p$, so both primes split in $K$, by R20 and the zero trace of exterior normalizer elements. The own prime $p$ is unramified inert, and true poles are unramified. If $q\ge5,\ q\ne p$ is potentially good and ramifies in $K$, an exterior inertia element in $\mathrm{SL}_2$ has square $-I$. Its geometric inertia therefore has order four: the finite automorphism groups in residue characteristic at least five have possible cyclic inertia orders $1,2,3,4,6$. The resulting minimal discriminant exponent is $3$ or $9$, so $v_q(J-1728)=2v_q(c_6)-v_q(\Delta_{\min})$ is odd. Thus no prime outside $d$ ramifies, and the two local splitting conditions give $m=23\bmod24$.

Conversely take $q\mid d/m$. For $q\ne p$ it is a nonpole with $v_qJ=0$ and $v_q(J-1728)$ odd. The minimal discriminant exponent is then an odd multiple of three, hence $3$ or $9$: after a minimal short equation at $q\ge5$ the potentially good exponent is less than twelve. Its tame geometric inertia is cyclic of order four and embeds faithfully into the residual representation. As $K$ is unramified at $q$, its generator $g$ lies in the Cartan. For $p=1\bmod4$ this is impossible in the determinant-one Cartan. For $p=3\bmod4$, an interior Frobenius fixes $g$ while an exterior Frobenius acts on it by $g\mapsto g^p=g^{-1}$. Tame conjugation is $g\mapsto g^q$. Thus $\chi_K(q)=(-1/q)$, giving (3). This is the [directed quartic-inertia comparison](R2082-directed-cartan-signs-and-fourth-power-support-in-the-original-cube-numerator.md) of the original normalizer. If $q=p$ the coefficient prime is inert and has supersingular reduction $J=1728\bmod p$, forcing $p=3\bmod4$; once again $\chi_K(p)=-1=(-1/p)$. This last case does not use a prime-to-$q$ comparison at its own coefficient prime.

There is also a full-depth residue of the original denominator for every candidate *actual* $K$, including $m<d$. At genuine poles the full Tate criterion gives $q\equiv\chi_K(q)\bmod p^h$. Thus $D\equiv\chi_K(D)\bmod p^h$. The character $\chi_K$ has fundamental discriminant $-m$ and conductor $m$. Since $m\mid1728D-A$, $\chi_K(1728D)=\chi_K(A)=1$ because $A$ is a square prime to $m$. Also $\chi_K(1728)=1$ because two and three both split. Hence $D\equiv1\bmod p^h$ and $J\equiv A\bmod p^h$ without supposing that every single pole splits in $K$.

The criterion includes every prime $d$. It also includes products with arbitrarily many moving prime factors. Suppose

$$
 d=q_0q_1\cdots q_n,\quad q_0=23\bmod24,\quad q_i=1\bmod24\ (i>0),\quad
 (q_0/q_i)=-1,\quad (q_j/q_i)=1\ (i,j>0,\ i\ne j).

$$
A divisor $m=23\bmod24$ contains $q_0$. At any omitted $q_i$ its symbol is $-1$, contrary to (3). Such denominator data are infinite even for $A=1$: choose a prime $q_0=1727\bmod10368$, and recursively choose $q_i=1\bmod10368$ equal to one modulo the earlier $q_j$, $j>0$, and a quadratic nonresidue modulo $q_0$. The Chinese remainder theorem, Dirichlet's theorem and quadratic reciprocity give the asserted symbols with distinct primes. Then $D=(d+1)/1728=1\bmod6$, $d=\operatorname{sf}(1728D-1)$. This construction describes infinitely many rational original invariants without presuming that their denominators satisfy the necessary Tate power condition of any exceptional coefficient.

## 3. The original numerator one

Take $J=1/D$ with arbitrary $D\ge1$. If two or three divides $D$, R35 already excludes all $p>37$. Otherwise there is no $p=1\bmod4$ on **any such reciprocal integer**, without a condition on $\operatorname{sf}(1728D-1)$. Indeed $K=F$, $J=1\bmod p^h$, and the square principal identity in the cited lower-power theorem gives $\xi\in\{\pm1\}$. Write $s_0=r_2^{\pm4}r_3^{\pm3}$; its trace $s_0+s_0^{-1}$ has denominator $432$ and numerator

$$
      Y=-155\pm24\sqrt{77}\quad\text{or}\quad -713\pm30\sqrt{14}.
      \tag{4}

$$
For the first case the only square values of $432(2\pm(s_0+s_0^{-1}))$ are $709\pm24\sqrt{77}$; the others are $11(1\pm12\sqrt{77}/11)^2$ and eleven is a nonsquare at $p$. For the second they are $151\pm30\sqrt{14}$; the others are $2(1\pm15\sqrt{14}/2)^2$ and two is a nonsquare. These are immediate from the two nonsplit discriminants $-7,-11$ or $-7,-8$ in R20 and $p=1\bmod4$; reduction is the nonzero square one here. Substituting $A=1$ in the two allowed quadratics gives $456912=2^4 3^2\cdot19\cdot167$ or $9900=2^2 3^2 5^2\cdot11$, with no prime $p>37,\ p=1\bmod4$.

For all other coefficient residues assume that (3) forces $m=d$, or equivalently for this argument just require the actual $K=F$. At the original layer, $\xi\in\mu_4$ because the numerator is a cube and $J$ is a ternary unit. Thus $D_4(863/432)=D_4(Y/432)\bmod p$, where $D_4(z)=z^4-4z^2+2$ is the fourth Dickson polynomial. The identity $D_4(x)-D_4(y)=(x-y)(x+y)(x^2+y^2-4)$ says $p$ divides one of the two quadratic norms of the three integer factors

$$
       n-Y,\qquad n+Y,\qquad n^2+Y^2-4\cdot432^2,\quad n=863.

$$
The only candidates above 37 are the primes in the following exact lists. The last check uses the same residue $J=1\bmod p$, whose fixed comparison is $C:y^2=x^3+3\cdot1727 x+2\cdot1727^2$. Its invariant is $1$, and it has good reduction at all listed primes. At a supersingular rational prime $p>3$ its integral Frobenius trace must vanish.

| Quadratic field of (Y) in (4) | Norms of the three factors in order | Prime divisors above 37 |
|---|---|---|
| $\mathbf Q(\sqrt{77})$ | $991972,\ 456912,\ 179995300$ | $247993,\ 167,\ 1873$ respectively |
| $\mathbf Q(\sqrt{14})$ | $2471176,\ 9900,\ 243990456964$ | $103,2999$; none; $103,2351,251897$ |

| $p$ | $103$ | $167$ | $1873$ | $2351$ | $2999$ | $247993$ | $251897$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $a_p(C)$ | $-6$ | $-18$ | $-54$ | $42$ | $6$ | $-505$ | $-443$ |

All seven traces are nonzero, so the reduction of the original curve, geometrically isomorphic at its good fibre to the comparison with $j=1$, cannot be supersingular. This proves the full surjectivity assertion on (3), and gives the same pointwise contradiction whenever $K=F$ at the single proposed coefficient, even if other quadratic supports are formally possible. Section 4 treats further cases in which (3) has multiple solutions.

The [fixed-input script](../scripts/R2119_unit_numerator_fixed_seven.py) was executed in [public Actions run 48445029261, job 148806296133](https://github.com/Rogerhu12/math-research-public/actions/runs/48445029261/job/148806296133) at source commit `469dec82bed6dfe89ae6cebfcf2ee933cc11fc37`, script SHA-256 `0c3a3b11544c323f7858036257c76f42c9aae301a0ea6e065bde8c51bef15d9d`. Its integer trial division gives exactly the prime divisors of each of the six displayed norms. For the seven resulting coefficients it computes $a_p(C)=-\sum_{x\in\mathbf F_p}(\frac{x^3+3\cdot1727x+2\cdot1727^2}{p})$ by a table of nonzero squares. The finite calculation closes the prescribed algebraic list; the field identification and the reduction to that list hold for every original coefficient above 37. The general uniformity question remains open.

## 4. Eliminating a proper rotation field with a second mark supported on genuine poles

Keep $J=1/D,\ (6,D)=1$. For any divisor $m$ permitted by (3), one can discard it if there are positive integers $B,z$ with

$$
      \operatorname{supp}(B)\subseteq\operatorname{supp}(D),
                         \qquad 1728B-1=mz^2.                       \tag{5}

$$
A different $B$ may certify each candidate. The original choice $B=D$ always discards $m=d$. Thus if every candidate in (3) admits (5), the original representation at every $p>37$ is surjective.

To prove this assume the *actual* field is $K=\mathbf Q(\sqrt{-m})$. The square assumption in (5) puts either solution of

$$
              w_B+w_B^{-1}=2-\frac1{432B}

$$
in this $K$. At any $q\mid B$ its trace has negative valuation and the two Newton branches are split. Such $q$ is a genuine pole of the original $1/D$; hence $q=1\bmod p^h$ and $B=1\bmod p^h$. The mark's ideal away from the primes over two and three is supported only at these genuine poles. Its valuations at the two places over two are $\pm4$, and at the two places over three are $\pm3$. Apply the fourth-power principal identity to $w_B$ using the character of the original $E$. At two and three use precisely the original Frobenius eigenvalues from §1, whichever ternary row the original $1/D$ selects. The prime factors of $D$ omitted from $B$ have zero exponent here. Reduction of $432(2-w_B-w_B^{-1})=1/B$ is again one, giving the six norms of §3 and their seven prime divisors above 37. Independently the original $J=1/D$ is also one modulo $p$, by the full denominator sign calculation in §2 for this possibly proper $m$. The same seven nonzero traces of the fixed good model exclude these coefficients. No assumption about an exceptional representation on a curve of invariant $1/B$ is made.

There are infinitely many data for which neither candidate can be discarded merely by uniqueness in (3). Choose a prime $m_0=1727\bmod10368$, put $B_0=(m_0+1)/1728$, and take a prime

$$
 r\equiv1\pmod{\mathrm{lcm}(10368,1728B_0,m_0)}.

$$
Then $d=m_0r$, $D=(d+1)/1728$ is an integer equal to one modulo six, $B_0\mid D$, and $d$ is already squarefree. The four divisors are $1,r,m_0,m_0r$. The first two are one modulo 24; the latter two are 23 modulo 24. For $m=m_0$ the omitted symbol is $(m_0/r)=(r/m_0)=1$; for $m=d$ there is no omitted symbol. Thus exactly two candidates satisfy (3). The witnesses are $B_0$ and $D$, respectively, both with $z=1$. Dirichlet's theorem permits both $m_0$ and $r$ to move through infinitely many choices.

The same two-candidate construction allows an arbitrarily large number of forced prime factors in both candidates. Start with any product $m_0=q_0q_1\cdots q_n$ built in §2 with $m_0=1727\bmod10368$. Choose $r$ as above. Every candidate of (3) must contain $q_0$, and omitting $q_i$, $i>0$, gives symbol $-1$ even if $r$ is selected, since $r=1\bmod q_i$. Only $m_0,d=m_0r$ remain, with the same two witnesses. This is a condition on actual rational invariants with no size bound on their denominators. It does not assert that a proposed nonsurjective coefficient would pass every other previously known test.
