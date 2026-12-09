# Two explicit rational points and the basic Heegner indices of the rotation-field twists

Let $E/\mathbf Q$ be a non-CM elliptic curve with rational invariant $J$. Assume that at least one actual nonsplit Cartan-normalizer prime $p>37$ occurs; the theorem concerns this exceptional input. For each actual nonsplit Cartan-normalizer prime $p>37$, let $p^{a_p}$ be its highest attained level, and let $K_p$ be its imaginary rotation field. For an occurring field $K$, put $N_K=\prod_{K_p=K}p^{a_p}$. Write $D=\operatorname{den}J$.

There are infinitely many distinct rational quadratic twists $C$ of $E$, given by the same one-parameter construction for **all** the fields $K$, with the following properties.

* Two specified rational points on $C$ are independent, span a lattice saturated away from primes at most 11 in its rational span, and have zero local Kummer classes at **every** $q\mid D$ for every attained level. In fact both points are divisible by every positive integer coprime to $2q$ in $C(\mathbf Q_q)$ at each such $q$.
* For every $K$, the rotation-field twist $C'=C^{(\chi_K)}$ has a copy of $(\mathbf Z/N_K)^2$ in its finite Selmer group over $\mathbf Q$. If its rational rank is $r'$, the image of the two points gives a subgroup $(\mathbf Z/N_K)^{\max(0,2-r')}$ in $\Sha(C'/\mathbf Q)[N_K]$. These statements hold for the same $C$ throughout.
* Take any imaginary quadratic $H\ne K$ of discriminant less than $-4$ in which every conductor prime of $C'$ splits. Every basic Heegner trace $y_H'$ obtained from the optimal modular quotient followed by a minimal isogeny to $C'$, with the model/isogeny conventions of the [rank and index comparison](R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md), belongs to $[N_K]C'(H)$. For a non-torsion trace this means that $N_K$ divides its actual index in the free rank-one group. A trace whose reduction or local Kummer image fails this divisibility at even one place therefore rules out the proposed level for that rotation field. This test requires no prior calculation of either rational rank. The theorem makes no existence assertion for a non-torsion trace on every constructed companion.

Measured by the absolute value of the squarefree multiplier relative to a fixed model of $E$, at least $\gg_E X^{1/7}/\log X$ distinct twists up to $X$ satisfy all these assertions, for $X$ sufficiently large in terms of $E$. The generic pair is Mestre's classical rank-two family. Stewart and Top give its formulas, the degree-four maps and the quadratic factor in the twist polynomial in the proof of [Theorem 3, JAMS 8 (1995), pp. 957–958](https://www.math.rug.nl/~top/StewartTop.pdf#page=15). Here the local vanishing at the original denominator and simultaneous saturation of the two specialized points permit the full Heegner index conclusion independently of the number and signs of the multiplicative places. In particular one does not assume the rank bound involving the pole defect in the earlier comparison.

## 1. The two rational points and their integral height pairing

Use the fixed rational twist of $E$

$$
 E_0:y^2=f(x)=x^3+Ax+B,\qquad A=b,\quad B=b^2,\quad
 b=\frac{4(1728-J)}{27J}.

$$
These coefficients are nonzero and have invariant $J$. Any two rational curves with this invariant are rational quadratic twists as $J\ne0,1728$. Set $c=-B/A$, $L=t^2+1,\ U=t^2+t+1,\ V=t^2-t+1,\ F=UV=t^4+t^2+1$. Put

$$
 X_1=\frac{c F}{t^2 L},\qquad X_2=t^2 X_1,\qquad
 g=f(X_1)=X_1^3-\frac{B}{t^2 L}.

$$
The identity $f(X_2)=t^6g$ gives the points $P_1=(X_1,1),P_2=(X_2,t^3)$ on $C:g y^2=f(x)$. The degree-four rational functions $X_1,X_2$ have coprime numerator and denominator.

Over $\mathbf Q(\sqrt g)$ regard these points on the one fixed $E_0$. The addition formula gives

$$
 x(P_1+P_2)=
 \frac{c U V^3-(B/c^2)t^2L^2}{(t+1)^2 L V^2},
 \qquad x(P_1-P_2)=x(P_1+P_2)\big|_{t\mapsto-t}.
                                                               \tag{1}

$$
Indeed the first slope is $(t^3-1)\sqrt g/((t^2-1)X_1)$, and
$((t^3-1)/(t^2-1))^2-L=t^2/(t+1)^2$.
At a zero of $V$ the second numerator term is nonzero, and at a zero of $L$ the first is nonzero. At $-1$ the numerator is $27c-4B/c^2\ne0$ by the nonzero discriminant. Both maps in (1) have degree eight. No specialization theorem or saturation assumption on the generic Mordell–Weil group enters here.

Write $h(t)$ for absolute logarithmic height, $\widehat h$ for the canonical height normalized by $\widehat h=h(x)/2+O_{E_0}(1)$, and use its symmetric bilinear pairing. The same height formula applies to these twisted points over the quadratic identification since the target $E_0$ is fixed. For each of the four fixed coprime rational maps used above, $h(F_i(t))=(\deg F_i)h(t)+O_{E_0}(1)$, by its upper coefficient bound and homogeneous resultant lower bound. It follows that both diagonal entries of the height matrix are $2h(t)+O_{E_0}(1)$ and its off-diagonal entry is $O_{E_0}(1)$. In particular the two points are independent for all $h(t)$ sufficiently large, and

$$
 \widehat h(iP_1+jP_2)\le(2h(t)+C_E)(i^2+j^2)                \tag{2}

$$
for all integers $i,j$. All the height bounds here have constants depending only on the fixed displayed curve and functions. They can also be obtained by the homogeneous duplication map and a convergent geometric series for the naive-to-canonical height difference.

## 2. The same congruence at every true pole

Every $q\mid D$ is at least $2p-1$ for each attained $p$. Thus $q\ge5$ and $q$ differs from every coefficient prime. Put $d_q=-v_qJ>0$. Then $A,B$ are $q$-units and

$$
 v_q(4A^3+27B^2)=d_q.

$$
The displayed integral short model of $E_0$ is minimal and multiplicative there. Modulo $q$, write $f(x)=(x-r)^2(x+2r)$, where $r=-3B/(2A)\bmod q$ is a nonzero residue. Choose

$$
             t\equiv1\pmod {q^{d_q+1}}\qquad(q\mid D).         \tag{3}

$$
Since the denominators in $X_i$ at 1 are units at $q$, both specialize to $x_c=-3B/(2A)$ modulo that power. Directly

$$
 f(x_c)=-\frac{B(4A^3+27B^2)}{8A^3},\qquad
 f'(x_c)=\frac{4A^3+27B^2}{4A^2}.

$$
In the at most quadratic completion adjoining $\sqrt g$, normalize the valuation by $v(q)=1$. The two ordinates $\sqrt g,t^3\sqrt g$ and the two doubling slopes $f'(X_i)/(2y_i)$ all have valuation exactly $d_q/2>0$. The coordinates of each doubled point therefore reduce to $(-2r,0)$, a smooth point of order two on the reduced nodal cubic. On the connected smooth subgroup reduction is a homomorphism. Hence $4P_1,4P_2$ belong to the formal group over that completion. For $(m,2q)=1$, multiplication by $m$ is invertible there. The twist identification respects it, and the quadratic point norm, of degree at most two on rational points, descends this divisibility to $C(\mathbf Q_q)$ itself. This proves the strict condition with no shared-sign hypothesis on the fields $K_p$. If $D=1$ the set of congruences (3) is empty.

## 3. An auxiliary prime and simultaneous saturation

Put $M=\prod_{q\mid D} q^{d_q+1}$. Choose any sufficiently large prime $\ell\equiv1\bmod4$ not dividing the fixed bad coefficients, $2M$, or the discriminant of $E_0$. Represent $\ell=N(\pi)$ in $\mathbf Z[i]$. Modulo $M$, $\pi$ and $1+i$ are units. Take a nonzero $z\in\mathbf Z[i]$ congruent to $(1+i)\pi^{-1}\bmod M$, with real and imaginary coordinates bounded by $2M$. For $M=1$ use $z=1$. Write $u+iv=z\pi$ and take $t=u/v$. We have $u\equiv v\equiv1\bmod M$ when $M>1$. For $\ell>8M^2$,

$$
 v_\ell(u^2+v^2)=1,\quad \ell\nmid uv,\quad
 \tfrac12\log(\ell/2)\le h(t)\le\tfrac12\log\ell+O_M(1).    \tag{4}

$$
Indeed $\ell\nmid N(z)$, and divisibility of either coordinate by $\ell$ would give divisibility of both and of the norm by $\ell^2$. The lower bound uses this same assertion after reducing the fraction. Thus (3) holds. The numerator $F=t^4+t^2+1$ is $1\bmod\ell$; $v_\ell(X_1)=-1$ and $v_\ell(g)=-3$. In particular the twist ramifies at $\ell$.

Every non-torsion point $Q\in C(\mathbf Q)$ satisfies

$$
                 \widehat h(Q)\ge\tfrac16\log\ell-C_E'.        \tag{5}

$$
To see it, return to $E_0$, with rational abscissa $s=u_0/v_0$ in lowest terms. If $\ell\mid v_0$, then $h(s)\ge\log\ell$. Otherwise $v_\ell f(s)$ is odd since $f(s)\in g\,\mathbf Q^{\times2}$. It is nonnegative by the good integral equation at $\ell$. Hence $\ell$ divides the nonzero integer obtained by clearing a fixed rational denominator from $u_0^3+Au_0v_0^2+Bv_0^3$, whose absolute value is at most $O_E(\exp(3h(s)))$. The value cannot vanish for a non-torsion point. This gives (5).

Fix a prime $s\ge13$. If the two points have a nontrivial relation modulo $s$ in $C(\mathbf Q)/\mathrm{tors}$, the inverse image of its reduced relation line in $\mathbf Z^2$ has index $s$. Among pairs in $[0,\lfloor\sqrt s\rfloor]^2$ two have the same image in its quotient. Their difference $(i,j)$ is nonzero modulo $s$, with $i^2+j^2\le2s$. Thus $iP_1+jP_2=[s]Q+T$ for a non-torsion $Q$ and a torsion point $T$, using the independence already proved. By (2) and (4),

$$
           \widehat h(Q)\le \frac{2\log\ell+C_{E,M}}s.

$$
This contradicts (5) for all sufficiently large $\ell$, **uniformly in all $s\ge13$**, since $2/13<1/6$. Thus the span is saturated at every such $s$, including all actual coefficient primes. By the structure theorem for free abelian groups it gives a copy of $(\mathbf Z/p^a)^2$ in $C(\mathbf Q)/p^a$ for every actual level at once.

For the counting assertion, the squareclass of $g$ is represented by

$$
 (t^2+1)\{c^3(t^4+t^2+1)^3-Bt^4(t^2+1)^2\}.

$$
Indeed one multiplies $g$ by $t^6(t^2+1)^4$. Homogenize this polynomial to degree 14 and clear fixed denominators by a fixed square. From (4) the corresponding squarefree integer $d$ satisfies $\ell\mid d,\ 0<|d|\ll_E \ell^7$. Changing the reference $E_0$ to the original $E$ only introduces a fixed squareclass, and all sufficiently large chosen $\ell$ still divide the new squarefree multiplier. There are $\gg Y/\log Y$ available primes $\ell\in[Y,2Y]$ by the prime number theorem modulo 4. A nonzero multiplier of size $O_E(Y^7)$ has at most eight distinct such prime divisors for large $Y$. This proves the claimed lower bound for distinct twists. The dependence on the original denominator through $M$ is allowed in $\gg_E$.

## 4. The indices on the companion curves

Fix one actual $P=p^a$, with rotation field $K$. The same trace-zero Cartan unit gives the $G_{\mathbf Q}$-equivariant self-twist isomorphism $C[P]\to C^{(\chi_K)}[P]$ at every place. Away from the true poles the Kummer local conditions agree, including at $p,2,3$, by the full-level local comparisons in the [rank and index theorem, §1](R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md). At the poles the two classes just constructed are zero before transport. It follows that their independent span is a full copy of $(\mathbf Z/P)^2$ in $\mathrm{Sel}_P(C'/\mathbf Q)$. Quotient by the rational point subgroup of rank $r'$; the elementary-divisor argument of that theorem gives the stated free subgroup in $\Sha[P]$. Distinct primes combine by primary decomposition with the same $C'$ when $K$ is held fixed.

For the Heegner assertion, $H$ has degree two, so restriction on the transported $p$-primary Selmer classes is injective. Under the hypotheses displayed in the statement, $C'(H)[p]=0$, as checked by the residual Cartan and reflection argument in the [marked comparison](R2119-an-original-heegner-trace-at-every-strict-place-of-its-marked-selmer-class.md). If the trace is torsion it is automatically divisible by $P$. Otherwise the published Matar–Nekovář index bound ([Theorem 0.3 in the corrected author version](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf)), applied exactly as in the rank and index theorem, gives $\operatorname{rank} C'(H)=1$ and $p^m\Sha(C'/H)[p^\infty]=0$, where $m=v_p([C'(H)/\mathrm{tors}:\mathbf Z\bar y_H'])$. If $m<a$, multiplication by $p^m$ sends the restricted two-generator group into the cyclic $C'(H)/P$, an impossibility. Thus $P$ divides the index and $y_H'\in[P]C'(H)$. Combining at the primes with the same $K$ completes the assertion.

The resulting necessary condition can be tested on a prescribed trace without producing a basis for the Mordell–Weil group. Large $p$-divisibility of all these traces, or companion curves on which they are torsion, is compatible with the argument. It supplies no general upper bound for an isolated exceptional prime.
