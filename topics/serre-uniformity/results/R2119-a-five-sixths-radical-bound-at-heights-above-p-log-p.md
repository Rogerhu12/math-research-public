# A five-sixths radical bound at heights above p log p

**Proved.** For an actual sufficiently large exceptional prime $p$ of a non-CM $E/\mathbf Q$ put
$$
   J=A/B,\qquad (A,B)=1,\qquad B>0,\qquad
   T=A-1728B,\qquad H=\log\max(|A|,B).
$$
Then, unconditionally,
$$
 \begin{aligned}
 \log\operatorname{rad}(1728ABT)
   &\le \tfrac13\log|A|+\tfrac12\log|T|+\tfrac1p\log B\\
   &\qquad+O\left(H/p+\sqrt{p(H+1)\log p}+p\log p\right).             \tag{1}
 \end{aligned}
$$
Consequently if $H/(p\log p)\to\infty$ the right side is at most $(5/6+o(1))H$. In this regime the coprime triples obtained from $A=T+1728B$ by dividing the common divisor and moving negative terms have abc quality at least $6/5-o(1)$, where quality means the log of the largest term divided by the log radical. More precisely $B=b^p$, and up to signs and factors supported at $2,3,p$ we have $A=a^3 A_0$, $T=t^2 T_0$ with
$$
      \log A_0\ll (H+\log p)/p,\qquad
      \log T_0\ll H/p+\sqrt{p(H+1)\log p}+p\log p .
$$
Here $A_0$ can retain the **whole** powers with exponent not divisible by three, and $T_0$ the whole powers of odd exponent.

This sharpens the leading radical coefficient in the large-height range of Lucas Hamada, [*ABC implies Serre's uniformity conjecture*](https://hexagonmath.org/pdf/2612.00794v1), 2026, Theorem 1, using the smaller outside-inertia estimate on the original point. The proof below uses only the arguments proved here and in the linked repository results. It neither assumes an abc inequality nor derives an unconditional contradiction from the resulting quality.

## 1. The full linear defects

For $q\nmid6p$ put $w=v_q(J)$ and $w'=v_q(J-1728)$. We show
$$
 \sum_{\substack{w>0\\3\nmid w}} w\log q
       +\sum_{\substack{w'>0,\ w'\ {\rm odd}\\ q\nmid\operatorname{disc} K}}
                                w'\log q
                  \ll (H+\log p)/p ,                               \tag{2}
$$
with $K$ the actual Cartan field. Use a good short equation over a local extension obtained by scaling as in [the outside-inertia argument](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). Its coefficients $A',B'$ satisfy $v_q(A')=w/3$ when $w>0$ and $v_q(B')=w'/2$ when $w'>0$, because its discriminant is a unit. These are normalized valuations.

For the first sum the scaling inertia has order divisible by three: the minimal discriminant valuation is congruent to $-w$ modulo three. The order-three subgroup acts through the Cartan. On the residue curve it acts by $(x,y)\mapsto(\xi x,y)$ for a primitive cube root $\xi$, up to inversion. Modulo the ideal of depth $w/3$ the coefficient $A'$ vanishes. Hence this automorphism acts on the whole truncated good curve over that ring, after adjoining $\xi$. Its action on the marked $p$-torsion is the corresponding inertia element because the action agrees on the special fibre and the torsion is étale there. The two order-three elements in the nonsplit Cartan are inverse, and either can be realized by choice of the automorphism. They form a stable pair under Galois.

For the second sum scaling inertia has order four by §2 of the outside-inertia argument, and lies in the Cartan because $K$ is unramified there. Modulo depth $w'/2$ the coefficient $B'$ vanishes. The same proof with $(x,y)\mapsto(-x,iy)$ gives the two inverse order-four elements on the truncated good curve. If the requisite orders do not occur in the corresponding norm-one Cartan then the respective sets are empty.

For each of the two sums use [the rectangular determinant](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) at degree one. Its general Galois-weight statement applies even when the two conjugates are inverses different from negatives, since both inverses are realized at the full indicated depth. Thus the weight in each case is one. This proves (2).

## 2. The original integers

The remaining odd exponents away from $6p$ in $T$ occur exactly in the outside sum of the cited outside-inertia theorem. This proves the two defect estimates. Every pole has order divisible by $p$: at $p$ potential good reduction was proved in the level-prime argument, and elsewhere after a quadratic twist the Tate parameter $Q$ has $v_q(Q)=-v_q(J)$. The normalizer has order prime to $p$, so the inertia action on the twisted Tate $p$-torsion is trivial since it is unipotent. Thus $Q$ has a $p$-th root over an unramified extension (the roots of unity are unramified), giving the divisibility. This also proves $B=b^p$ at two and three.

For a nonzero integer $U$ and $d=2$ or $3$ each prime outside $6p$ with $d\mid v_q(U)$ contributes at most $v_q(U)\log q/d$ to its log radical. For the remaining primes there one can charge the additional $(1-1/d)v_q(U)\log q$ to the full defect. Since $(A,B)=(T,B)=1$, positive valuations of $J,J-1728$ are exactly the valuations in $A,T$. Charging $2,3,p$ just once at total cost $\log(6p)$ proves (1). Finally the common divisor of the three terms divides $1728$, the largest absolute term is between $\exp H$ and $1729\exp H$ before cancellation, and the log radical can only decrease on cancellation. This gives the quality assertion.
