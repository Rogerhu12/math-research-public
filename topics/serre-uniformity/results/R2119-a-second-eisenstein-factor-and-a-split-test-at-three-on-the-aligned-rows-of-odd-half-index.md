# A second Eisenstein factor and a split test at three on the aligned rows of odd half-index

Use [the aligned integral three and four rows](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) with $n_0=1,-3$, $K=D=K_3$ and $p$ sufficiently large. Write
$$
  \epsilon=2+\sqrt3,\quad \epsilon^j=A_j+B_j\sqrt3,\quad
  v=(n+1)/2,\quad v_0=(n_0+1)/2,\quad m=|n-n_0|,\quad
  H=\log|J|,\quad R=\operatorname{ord}_p\epsilon.
$$
Thus $v_0=\pm1$, $v\equiv v_0\bmod6$. Use $k=\mathbf Q(\sqrt{-3})$ and $\chi(u)=(-3/u)$, i.e. the sign of the nonzero residue of $u$ modulo three. For odd $u$ put
$$
                 C_u=(1+B_u\sqrt{-3})/2\in\mathcal O_k .
$$

**Theorem.** If $p\equiv1\bmod3$ then $H\gg p\log R$. More precisely for every signed divisor $u$ of $v$,
$$
          \epsilon^u=\epsilon^{\chi(u)}
                  \quad\text{or}\quad -\epsilon^{-\chi(u)}\bmod p . \tag{1}
$$
In particular $|v|$ has no prime factor smaller than $R/2-1$, and $J$ modulo $p$ is one of the two invariants of the rows $1,-3$.

For some absolute $c'>0$ if $H\le c'p\log\log p$, there is an integer $j\equiv v\bmod6$ satisfying
$$
    0<|j-v_0|\ll H/p,\qquad v\equiv j\bmod R,\qquad
           p(A_j/2)^2\mid (B_v-B_j)/2 .                             \tag{2}
$$
Moreover the part of $C_v$ supported on primes which admit no generator in $\mathbf Z+3p\mathcal O_k$ is $C_j$ up to sign, with the choice in §2.

## 1. CM contacts on the odd half-index

For any signed divisor $u$ of $v$, the coefficient $A_u$ is twice an odd integer and $B_u$ is odd by $\epsilon^2\equiv-1\bmod4$. Hence $C_u$ has odd norm $(A_u/2)^2$. It is primitive since its coordinates in the basis $1,(1+\sqrt{-3})/2$ are $(1-B_u)/2,B_u$. Every $q\mid A_u/2$ is different from three and splits in $k$ since $3B_u^2\equiv-1\bmod q$.

The identity $\epsilon^{2u}=-1+2A_u\epsilon^u$ and oddness of $v/u$ give $\epsilon^{n+1}=-1\bmod q^{v_q(A_u)}$. Since $(1+\sqrt3)\epsilon^{-1}=-1+\sqrt3$, the first coordinate of $(1+\sqrt3)\epsilon^n$ is one to that depth. Therefore
$$
                  v_q(J)\ge3v_q(A_u)
$$
by the parametrization $J=[4s(4-s^3)]^3$ with $s$ equal to that first coordinate minus one. The prime $q$ splits in $K=D$ because $[J-1728]=[-3]$ locally. In particular $q\ne p$.

Call a prime in these contacts bad if its primes in $k$ do not have a generator in $\mathbf Z+3p\mathcal O_k$. As in [the other Eisenstein factor, §1](R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert.md), a degree-one Frobenius lift at the ordinary special invariant zero acts by $\pi\in\mathcal O_k$ of norm $q$ on the special prime-to-$q$ torsion, incorporating the descent automorphism. The projective action at three has order dividing eight by the pairing resolvent of the rational cube, and dividing three from $(\mathcal O_k/3)^\times/\mathbf F_3^\times$. Thus $\pi\in\mathbf Z+3\mathcal O_k$ by factoring the difference from a scalar through $[3]$.

If $p\equiv1\bmod3$ the action on $p$-torsion is in both a split and the marked nonsplit Cartan, hence scalar. Factoring through $[p]$ gives $\pi\in\mathbf Z+3p\mathcal O_k$ so there are no bad primes. In the inert case we have
$$
          \sum_{q\ {\rm bad}}v_q(J)\log q\ll H/p.                   \tag{3}
$$
Indeed at every bad prime $\pi$ acts as a nonscalar in the marked Cartan modulo $p$. Thus $\sqrt{-3}$ on the special curve belongs to the same Cartan algebra, with sign chosen to match the fixed marked direction. This direction lifts to depth $v_q(J)/3$ by removing the linear term in a short good equation. The [rectangular torsion determinant, equation (1)](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) applies on the full union, giving (3) since $H\gg p$.

## 2. The two reductions of the generator

Factor $C_u=\xi_u\eta_u$ by extracting in $\xi_u$ exactly the nonbad primes, with their full multiplicities and generators in $\mathbf Z+3p\mathcal O_k$, taking conjugates as needed. Such a generator is determined up to sign since its reduction at three is an invertible scalar and no unit other than a sign is scalar there. Then $\eta_u$ is primitive, and $\log|\eta_u|\ll H/p$ by (3) and the contact depth above.

In the split case $\eta_u$ is a unit. Its projective coordinates modulo three in $1,\sqrt{-3}$ are $[1:B_u]$ since $\xi_u$ is scalar there. For odd $u$ the binomial formula gives $B_u\equiv u\bmod3$, including negative $u$ by inversion. Hence $\eta_u=\pm(1+\chi(u)\sqrt{-3})/2$. Reduction at $p$ now gives $B_u\equiv\chi(u)\bmod p$ and $A_u\equiv\pm2\bmod p$ by the norm equation, proving (1).

If $u$ is a positive prime factor of $v$, (1) implies $R\mid2(u\pm1)$ and $u\ge R/2-1$. Taking $u=v$ and squaring (1) gives
$$
               \epsilon^{n+1}=\epsilon^{\pm2}\bmod p,
$$
so $\epsilon^n$ is $\epsilon$ or $\epsilon^{-3}$ as claimed. For $H\le c p\log R$ with $c$ sufficiently small [the full-order factorization](R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md) gives $n\equiv n_0\pm C\bmod R$ with $12\mid C$, $C\le R^{1/4}$. For large $R$ this contradicts $n\equiv1,-3\bmod R$ since $C>4$. This proves the split-case bound.

## 3. Exact recovery of the bad part at low height

Since $p$ divides the nonzero norm of $\epsilon^R-1$ we have $R\gg\log p$. Under the small height hypothesis of (2) write $m=CL$ by the same full-order factorization, with $12\mid C$, $\log C\ll H/p$, $L\equiv\pm1\bmod R/\gcd(R,2)$. Then $j=v_0\pm C/2$ gives $v\equiv j\bmod R$ for a suitable sign, using $4\mid C$. Moreover $j\equiv v\bmod6$.

Thus $C_v\equiv C_j\bmod p$ and the coordinate determinant of $\eta_v,C_j$ is divisible by $p$. For $c'$ small, $C\ll(\log p)^{1/2}$ and the determinant has absolute value $\ll|\eta_v||C_j|=\exp(O(H/p+C))=o(p)$. Its vanishing and primitivity give $\eta_v=\pm C_j$. Consequently $|j-v_0|\ll1+\log|\eta_v|\ll H/p$. Finally the coordinate determinant of $C_j,C_v$ equals $(B_v-B_j)/2$, and is divisible by $p\operatorname{N}(C_j)$ since $C_v/C_j=\pm\xi_v$ is scalar modulo $p$. This proves (2).
