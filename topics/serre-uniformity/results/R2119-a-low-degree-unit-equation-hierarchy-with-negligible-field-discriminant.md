# A low-degree unit-equation hierarchy with negligible field discriminant

**Proved.** For a non-CM $E/\mathbf Q$ with sufficiently large exceptional prime $p$, let $H=h(j(E))$ and
$$
                   \eta=\exp(-c\sqrt{\log p/\log\log p})
$$
with the constant of [the weighted divisor estimate](R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings.md). One can form five pairs $(F,u)$ with $u\ne0,1$ in the following table. Here $h$ is absolute logarithmic height and
$$
 \mathcal R_F(u)=\frac1{[F:\mathbf Q]}
       \sum_{\substack{v\text{ finite}\\
               \operatorname{ord}_v(u)\ne0\ \text{or}\
                         \operatorname{ord}_v(1-u)\ne0}}\log Nv .
$$

| Field and parameter | Degree at most | Height | Upper bound for $\mathcal R_F(u)/h(u)$ |
|---|---:|---:|---:|
| $\mathbf Q$, $u=J/1728$ | $1$ | $H+O(1)$ | $5/6+O(\eta)$ |
| $\mathbf Q(\sqrt{1-J/1728})$, $u=(1+\sqrt{1-J/1728})/2$ | $2$ | $H/2+O(1)$ | $2/3+O(\eta)$ |
| Field of an actual two-line, $u=-t/64$ on $X_0(2)$ | $3$ | $H/3+O(1)$ | $1/2+O(\eta)$ |
| Field of an actual three-line, $u=-t/27$ on $X_0(3)$ | $4$ | $H/4+O(1)$ | $1/3+O(\eta)$ |
| $\mathbf Q(E[2])$, a Legendre parameter $u=\lambda$ | $6$ | $H/6+O(1)$ | $O(1/p)$ |

For all five fields, simultaneously,
$$
                  \frac{\log|\operatorname{disc}F|}{[F:\mathbf Q]}
                                      \ll \eta H.                  \tag{1}
$$
The bounds are uniform in $E$ and require no pole hypothesis. In the last row, more precisely,
$$
                           \mathcal R_F(\lambda)\le H/p+\log2.      \tag{2}
$$
Thus any fixed positive lower coefficient for the radical in terms of height, with a bounded linear loss in the normalized field discriminant, on the **last family of actual points** would exclude unbounded exceptional primes. This is a reduction to a specific varying-field unit equation, without such a lower bound being asserted.

## 1. Fields, good reduction and the rational row

Use the twist $E_1$ of [the simultaneous conductor theorem](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md), improved by the weighted divisor estimate. Write $N=N(E_1)$, so $\log N\ll\eta H$. The projective two- and three-division fields are unchanged by twisting. All the fields in the table are subfields of the compositum of the full two- and three-division fields of $E_1$. For the quadratic field this follows because its character is the two-division sign multiplied by $\chi_{-3}$, and $\sqrt{-3}$ is supplied by the Weil pairing on the three-division points. Equation (2) of the simultaneous conductor theorem with $m=6$ bounds the root discriminant of that compositum by $O(\eta H+1)$. The discriminant tower formula proves (1) for each subfield. The rational row follows directly from the radical part of that theorem.

At all $q\nmid6N$, $E_1$ has a good short Weierstrass equation and unit discriminant. Thus $v_q(J)>0$ has order divisible by three, and $v_q(J-1728)>0$ has order divisible by two. These statements persist in extensions with local integral valuations. All primes of true poles of $J$ together have log radical at most $\log B/p\le H/p$ since $B$ is a $p$-th power. For any set of rational primes, its contribution to $\mathcal R_F$ is at most the sum of their logarithms, since $\sum_{v\mid q}f_v\le[F:\mathbf Q]$. These observations bound all excluded primes by $O(\log(6N)+H/p)$.

## 2. The quadratic row

Here $u(1-u)=J/6912$. Away from $6N$ and the poles, $u$ and $1-u$ are integral by their monic quadratic equation. If either has positive valuation, the other is a unit and the positive valuation equals that of $J$, which is divisible by three. The sum of the log norms of those primes, normalized by the degree, is therefore at most
$$
                         \tfrac13\{h(u)+h(1-u)\}
                                       =\tfrac23 h(u)+O(1).
$$
The contribution from the remaining places was just bounded. The height assertion follows from the fixed degree-two map $u\mapsto6912u(1-u)$.

## 3. The two-line row

Over the field of a chosen nonzero two-torsion point put the curve in the form
$$
                  y^2=x(x^2+a x+b),\qquad b(a^2-4b)\ne0 .
$$
The invariant is $256(a^2-3b)^3/(b^2(a^2-4b))$. Set $t=256b/(a^2-4b)$. Direct expansion gives
$$
        J=\frac{(t+256)^3}{t^2},\qquad
        J-1728=\frac{(t-512)^2(t+64)}{t^2}.                           \tag{3}
$$
This is unchanged by a quadratic twist. At a place above $q\nmid6N$ with integral $J$, $t$ is a unit: positive valuation would make the first quotient in (3) negative, as would negative valuation. Thus $u=-t/64$ is a unit. If $1-u=(t+64)/64$ has positive valuation, $t-512$ is a unit, and that valuation equals the even valuation of $J-1728$. Consequently its radical costs at most $h(1-u)/2=h(u)/2+O(1)$ away from the excluded places. The degree-three map in (3) gives the height assertion.

## 4. The three-line row

Over the field of a three-line a quadratic twist makes its generator rational, since the character on the line has values in $\{\pm1\}$. Put that generator at $(0,0)$ with tangent $y=0$. The normal equation has the form
$$
                         y^2+a_1xy+a_3y=x^3
$$
because the tangent has a triple intersection at an order-three point. Here $a_3\ne0$ and $a_1^3-27a_3\ne0$. With $s=a_1^3/a_3$ and $t=729/(s-27)$ its invariants give
$$
          J=\frac{s(s-24)^3}{s-27}
                         =\frac{(t+27)(t+243)^3}{t^3}.              \tag{4}
$$
The same formula defines $t$ independently of the quadratic choice. For a finite integral $J$ at $q\nmid6N$ the parameter $t$ is a unit by the valuations at zero and infinity in (4). If $1-u=(t+27)/27$ has positive valuation then $t+243$ is a unit, so that valuation equals the valuation of $J$, divisible by three. The identical height argument gives radical coefficient $1/3$ and $h(u)=H/4+O(1)$.

## 5. The full binary row

Order the roots $e_1,e_2,e_3$ of a short Weierstrass equation and put
$$
                 \lambda=\frac{e_3-e_1}{e_2-e_1},\qquad
        J=256\,\frac{(1-\lambda+\lambda^2)^3}
                            {\lambda^2(1-\lambda)^2}.
$$
At an odd prime of integral $J$, both $\lambda$ and $1-\lambda$ are units. Indeed positive valuation of either makes the denominator have positive order and the numerator a unit, while negative valuation of $\lambda$ gives $v(J)=2v(\lambda)<0$. This argument uses no good-reduction hypothesis. The radical is therefore supported only above two and true poles, proving (2). The fixed degree-six map gives the height assertion.

Finally all listed heights tend to infinity with $p$ since $H\gg p$. Division by them gives the table, since $H/p+1=O(\eta H)$. If on the last family one had $\mathcal R_F(\lambda)\ge c_0 h(\lambda)-C_0(1+\log|\operatorname{disc}F|/[F:\mathbf Q])$ with fixed $c_0>0,C_0$, then (1)–(2) would contradict it for large $p$. This states precisely the missing additional inequality.
