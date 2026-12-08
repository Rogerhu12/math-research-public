# A nondivisible valuation on the two mandatory contact factors from the signature $(p,p,2)$ equation

**Status and scope.** Proven for the original five-field branch in the ranges stated below. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. Full source 8f28a4bdfca4265882ff66b1df209087de5546dc was read by root and independently reviewed by height and global; root checked both primary papers and the final integral contact identity. This excludes simultaneous divisibility of the two contact factors' valuations; it does not supply an absolute bound for every original exceptional prime.

Let $E,\mathcal A_d,N,p$ be in the actual five-field branch, with $d=11,19,43,67,163$, $p>37$ an original exceptional prime dividing the full pole gcd $N$, $k=\mathbf Q(\sqrt{-d})$. Use the primitive $(X,Z)$ of the bare-cubic theorem, the fixed quadratic form $Q=(AX+BZ)^2+dZ^2$ there, and its polynomial primitive form $Q_2=Q/4$. Denote by

$$

 \xi=\frac{AX+(B+\sqrt{-d})Z}{c}\in\mathcal O_k,\qquad
 c=\gcd(AX+(B-1)Z,2Z),\qquad Q^*=\operatorname N\xi,\qquad
 I=\frac{\xi-\bar\xi}{\sqrt{-d}}=\frac{2Z}{c}

$$

the primitive local normalization, with $c>0$. Then, for $d=11,19,43,67$, there exists a rational prime $r\nmid 2d$ such that

$$

                 v_r(|I|Q^*)>0,\qquad p\nmid v_r(|I|Q^*).             \tag{1}

$$

For $d=163$ the same holds for all $p$ exceeding an effective absolute constant. For all five fields there also exists $r\nmid2d$ such that **at least one** of the two *fixed actual contact factors* $Z(X,Z)=Z$, $Q_2(X,Z)$ has positive valuation not divisible by $p$. In this last statement we use the same ranges of $p$ as in (1). Each such witness supplied here is a genuine prime with $v_r(j(E)-j(\mathcal A_d))>0$. At fixed primes where component roots meet, the statement concerns a valuation on the indicated factor, and need not give its precise valuation in the product of all contact factors.

Equivalently the gcd of all positive valuations on these two fixed polynomials outside $2d$ is coprime to the part of $N$ supported on the stated primes. If all their values were supported on $2d$, the contradiction works as well, using gcd zero for an empty set. No condition on the number or sizes of their primes, the archimedean height, the number of poles, or the matrix ranks is needed. In particular, if the true congruence rows on $Q^*$ force every $m_j=v_{q_j}(Q^*)$ to be divisible by $p$, then the actual $I$ necessarily has a nondivisible prime outside $2d$. The earlier individual lower bounds on the number of different primes on each orbit allow all valuations there to be multiples of $p$; they do not provide this conclusion.

## 1. A primitive rational signature equation

The fixed coefficients $(A,B)$ in order are $(-4,31),(-12,171),(-120,8127),(-660,130851),(-80040,272570067)$. The formal sources for the original parameters and the identities used below are the bare-cubic converse be830a5382f1b96d5fe356ba2b725830c3b61780 and the coupled powers 0f230a1b, proof blob 10c4340a41c542cecdc6ba1071f748f70fc0d0f4. The coordinates of $\xi=x+y(1+\sqrt{-d})/2$ are coprime and $I=y$. The actual $d$-unit condition on the bare index gives $d\nmid Q$. Every $r\mid Q^*$ is split in $k$, only one of the two prime ideals occurs in $(\xi)$, and $(\xi),(\bar\xi)$ are relatively prime. In particular $Q^*$ is odd, as 2 is inert in all the five fields. Put $T=\operatorname{Tr}(\xi)=2x+y$, so $T\equiv I\bmod2$ and

$$

                            T^2+dI^2=4Q^*.                              \tag{2}

$$


Precisely the following coprimalities will be used. Odd common divisors of $T,I$ divide both $x,y$. A prime dividing $I,Q^*$ is odd and would also divide $T$ by (2). No odd prime divides $T,Q^*$, since it would divide $dI^2$ but $d\nmid Q^*$; nor does $d$ divide $T$. The pair has $Z\ne0$: if $Z=0$, primitivity gives $|G_d(X,0)|=1$, contrary to the existence of a pole. Hence $I\ne0$. Trace zero would give $d\mid Q^*$ by (2), so $T\ne0$. If $Q^*=1$, then $\xi$ is one of the only two units $\pm1$ in $k$, forcing $I=0$. Thus $Q^*>1$.

If (1) fails, there are positive integers $a>1,b\ge1$ and $e,f\ge0$ with

$$

              Q^*=a^p,\qquad |I|=2^e d^f b^p,\qquad (b,2d)=1

$$

because $(I,Q^*)=1$, $Q^*$ is odd and $d\nmid Q^*$. Take $e=v_2(I),f=v_d(I)$ exactly. For $e=0$ the trace is odd and (2) gives

$$

                   4 a^p+d^{\,2f+1}(-b^2)^p=T^2.                      \tag{3}

$$

For $e\ge1$ divide (2) by four:

$$

              a^p+2^{\,2e-2}d^{\,2f+1}(-b^2)^p=(T/2)^2.              \tag{4}

$$

The signed power of $-b^2$ is legitimate since $p$ is odd. In both cases the two coefficient-weighted bases and the square variable are nonzero and pairwise coprime. At odd primes this follows from the coprimalities above, including $d\nmid aT$; at two, both bases distinct from the displayed coefficient of two are odd. In (4) with $e=1$ the coefficients and bases are odd, while $T/2$ may be even; this is permitted. In (4) with $e\ge2$, $T/2=x+y/2$ is odd as $4\mid y$ and $(x,y)=1$. In (3) the trace is odd. The product of the two bases is never $\pm1$ because $a>1$. This verifies also the stronger primitive conventions in the original modular theorems.

## 2. The four fields without an extra exponent threshold

We use M. A. Bennett and C. M. Skinner, *Ternary Diophantine equations via Galois representations and modular forms*, Canad. J. Math. 56 (2004), 23–54, Theorem 1.3 on p. 25, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EE8F7CB50159F52DE5CCA7350CD8936C/S0008414X0003162Xa.pdf/div-class-title-ternary-diophantine-equations-via-galois-representations-and-modular-forms-div.pdf . The theorem treats prime $n\ge11$, coprime integer coefficients $A_1,B_1$, valuation $\alpha\ge0$ of their product at the prime two, and odd prime exponent $\beta\ge1$. For

$$

 A_1B_1=2^\alpha \ell^\beta,\qquad
 \ell\in\{11,13,19,29,43,53,59,61,67\},

$$

its main list applies to $\alpha=0$ and every $\alpha\ge3$. The supplemental list includes $\alpha=2$ for each $\ell\in\{11,19,43,59,61,67\}$, as well as $\alpha=1$ for $\ell=19$. It excludes nonzero pairwise coprime solutions to $A_1x^n+B_1y^n=z^2$, apart from $n\mid A_1B_1$ or the displayed exceptional pairs of the paper. Within the four relevant $\ell$ its table has no exceptions for 11; for 19 only $n=11,\alpha=1$; for 43 only $n=11,\alpha=0,3,\text{ or }\ge7$; for 67 only $n=11,\alpha=0,3,6$, $n=13,\alpha=0,3$, and $n=17,\alpha=0,3,\text{ or }\ge7$. None of these has $n>37$.

In (3) one has $\alpha=2,\beta=2f+1$. In (4), $\alpha=2e-2$ is zero, two or at least four, and $\beta=2f+1$. The coefficients are coprime, $\beta$ can be arbitrary, and $p\nmid 2d$ since $p$ is odd and inert in $k$, while $d$ is ramified. The theorem directly contradicts both equations for the stated four fields. In fact this rational signature argument only needs $p>37$ and $p\nmid2d$ in these fields. Neither $p\mid \beta$ nor very large $2$-adic exponents cause a loss: the theorem's exception is $p\mid A_1B_1$, not divisibility of a valuation by $p$.

## 3. The fifth field with an absolute effective threshold

Put $d=163$. We use W. Ivorra and A. Kraus, *Quelques résultats sur les équations $ax^p+by^p=cz^2$*, Canad. J. Math. 58 (2006), 115–153, Theorem 1.1 on pp. 120–121 and Lemmas 5.1, 5.2 on pp. 135–137, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0FDE73BBCF83860664910BA476ED666/S0008414X00019581a.pdf/quelques-resultats-sur-les-equations-axpbypcz2-.pdf . Their $S_p(A_1,B_1,1)$ uses nonzero primitive signed bases. The criterion in Theorem 1.1(2) applies to the pair $(\ell,n)=(163,n)$ for every $n\ge0$: $163\equiv3\bmod8,\ 163\ne3$, and $163-2=161$ is not a square, including the special $n=1$ case. We may for example take

$$

                       p>(100\cdot164)^{100\cdot164},                  \tag{5}

$$

an intentionally coarse absolute number exceeding both constants $D(163)$, $C(163)$ in the cited proofs. The coefficient exponents $2f+1,2e-2$ of the *input* need not be below $p$. We handle this rather than applying the theorem before reducing powers.

Let $\alpha=2$ for (3), and $\alpha=2e-2$ for (4). Set $m=(2f+1)\bmod p$ in $[0,p-1]$. If $m=0$, absorb the entire $d^{2f+1}$ into its corresponding $p$-th power. The equation is $x^p+2^\alpha y^p=z^2$, allowing exchange of the two signed bases, with unchanged primitive properties and $|xy|>1$. If $\alpha=0$, Bennett–Skinner Theorem 1.1 with $C=1$ (Darmon–Merel) excludes it for our $p$. If $\alpha\ge2$, their Theorem 1.2 with $C=1,\alpha_0=2$ excludes it. These two alternatives exhaust the even $\alpha$, with no reduction of $\alpha$ required in this case.

If $1\le m<p$, absorb $d^{p\lfloor(2f+1)/p\rfloor}$ and $2^{p\lfloor\alpha/p\rfloor}$ into the same respective power bases as their coefficients, leaving $m$ at $d$ and $a_2=\alpha\bmod p\in[0,p-1]$ at two. This operation preserves the coprimality of the two coefficient-weighted bases. When $a_2=0$, reorder as $u^p+d^m v^p=z^2$. Here $d\nmid u$. Lemma 5.1 of Ivorra–Kraus for $p>\max(m,D(163))$ forces $d\mid u$, a contradiction.

For $a_2>0$ put $n=\min(a_2,p-a_2)$, so $p>n+6$ for $p>37$. Lemma 5.2 applies to *both* exponents $n$ and $p-n$ at two, once $p>\max(m,n+6,C(163))$. In (3) the prime powers $2^{a_2}$ and $d^m$ are on opposite sides of the two bases. The base $u$ multiplied by $2^{a_2}$ is prime to $d$ and the other base $v$ is odd. Part (i) of Lemma 5.2 says $d\mid u$ or $v$ is even, impossible. In (4) both prime powers are on the same base $u$, and the coefficient-one base $v$ is odd and prime to $d$; part (ii) of that lemma gives the opposite necessary alternatives, again impossible. The changes of signs permitted by the square on the right do not affect either test. This pays a bound independent of $v_2(I),v_d(I)$ and all other valuations. It proves (1) in the fifth field under (5), without a numerical scan of original exceptional primes.

## 4. The fixed forms and their actual contact interpretation

Every prime dividing $2A$ is inert in the corresponding $k$. For the odd primes one can verify this from the following residues of $-d$, using the ordinary quadratic nonresidue test.

$$

 \begin{array}{c|l}
  11&\text{no odd prime in }A\\
  19&3:2\\
  43&3:2,\ 5:2\\
  67&3:2,\ 5:3,\ 11:10\\
  163&3:2,\ 5:2,\ 23:21,\ 29:11 .
 \end{array}

$$

The test at $2$ is $d\equiv3\bmod8$. Consequently $Q^*$ is prime to $2A$, and no odd prime of $c\mid2|A|$ divides $Q^*$. Since $Q_2=(c/2)^2Q^*$, there are two cases. If an odd $r\mid c$, it is distinct from $d$ and has $v_r(Q_2)=2v_r(c)\le 2v_r(2A)=2$ by the five rows. Thus it witnesses a nondivisible valuation on the fixed quadratic polynomial; it divides $Z$ as well since $c\mid2Z$. If $c$ is a power of two, the odd valuations of $Q_2$, $Z$ equal those on $Q^*,I$, and (1) supplies the prime. This also explains why multiplication of the two *fixed* factors should be avoided at a prime dividing $c$; the theorem there asserts one nondivisible component valuation, not divisibility of their sum.

A divisor of $Q^*$ is always a true positive contact by the compulsory-factor theorem. For an odd $r\mid Z$ away from $d$, the monic $G_d$ is a unit, as $r\nmid X$. The fully integral identity in [The real place and all three original CM-contact supports](R2119-the-real-place-and-all-three-original-cm-contact-supports.md) is
$$
 j(E)-j(\mathcal A_d)
   =\frac{4096d\,Z\,Q_2(X,Z)\,C_{3,d}(X,Z)}{G_d(X,Z)^2},
$$
where $C_{3,d}\in\mathbf Z[X,Z]$ is the fixed primitive cubic tabulated there. Its denominator is an $r$-unit, and its numerator is divisible by $r$. Thus the contact is positive also at $r=3$, with no short-equation division by three. This applies to the odd content primes as well. Consequently every witness supplied on the $I$ or $Z$ side is a genuine positive finite contact. The conclusions refer to the original $N$ and, by the bare converse, to every sufficiently large admissible prime exponent of the five primitive binary cubics. They make no claim of excluding solutions when a qualifying nondivisible valuation is present.


## Repository dependencies

The original objects and the full quantifiers are in [the bare-cubic equivalence](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md), [the primitive quadratic block](R2119-a-compulsory-positive-quadratic-factor-and-nearly-full-scalar-cm-frobenius.md), [the coupled power residues](R2119-coupled-power-residues-at-all-primes-of-the-original-quadratic-factor.md), and [the three exact contact factors](R2119-the-real-place-and-all-three-original-cm-contact-supports.md). The proof above uses the actual integral parameters from those statements.
