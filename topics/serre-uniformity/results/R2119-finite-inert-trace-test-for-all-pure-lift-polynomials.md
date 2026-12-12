# A finite discriminant test for every pure lift polynomial

Keep the supersingular lift set and the pure polynomial spaces $P_d$ of [the pure-powers theorem](R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md), and write $p>37$, $h=(p-1)/2$, $\chi=(-1)^h$. Put
$$
             N=2d+1,\qquad M=N(h+1),\qquad
             W=3/2+(p+1)M,\qquad
             B_d=\left\lfloor\frac{3+N(p+1)^2}{4}\right\rfloor .
$$
Use the conventions of [the first inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). In particular $t_n(V)$ denotes the weighted trace of a function $V$ over CM lifts of discriminant $-n$ including imprimitive forms when $(-n/p)=-1$. The weights are reciprocal stabilizer orders in $\mathrm{PSL}_2$.

**Theorem (proved).** For every $1\le d\le p-1$ there is a linear map given by
$$
        X_V=\sum_{(-n/p)=-1} n^N t_n(V) q^n
           \ \in\ S^+_W(\Gamma_0(4);\overline{\mathbf F}_p),
               \qquad V\in P_d .                                    \tag{1}
$$
All inert CM traces of $V$ vanish if and only if the primitive ones with $n\le B_d$ vanish. The same test applies to $V+\iota^*V$. If $V$ is a simultaneous good eigenvector, it suffices to test negative **fundamental** discriminants with $n\le B_d$.

At $d=1$ the earlier bound $p$ is stronger. The point here is polynomial dependence on $p,d$ for all pure degrees. Combined with [the two-line theorem](R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range.md), this supplies a finite test for each of the generic ordinary nonsplit and nonordinary systems in the common annihilator on the entire lifted space of Frobenius-invariant functions. Only $d\le (p+1)/2$ is needed for those tests.

## 1. Interpolation of the lift polynomial

Work over finite coefficient fields and unramified integral lifts as necessary. Use the modular lift $H=E_{p-1}$ of the Hasse invariant, $B=\partial H$ for the Serre derivative and $J$ for the classical elliptic invariant of constant term $744$. Write $x$ for the framed special curve and $E$ for its lift. Recall
$$
           s(\iota E)=s(E)^p=\overline{H(E)/p},\qquad
                       B(x)=\beta_x\in\mathbf F_p^\times ,
$$
in the conjugate frame for $\iota E$, by R1763 as in the first inert trace form theorem. Let $V=\sum_{i=0}^d f_i(x)s^i$. By the evaluation used in the pure-powers theorem one may take $f_i$ modular of weight $i(p-1)$ for $i\ge1$. For $f_0$ represent the function $x\mapsto f_0(x^\varphi)$ by a modular form $g_0$ of weight $p^2-1$. This weight has trivial character on the special frames and evaluation is surjective. To see surjectivity directly, the forms $\Delta^{(p^2-1)/12}Q(J)$ with $\deg Q<(p^2-1)/12$ allow interpolation at all the supersingular invariants since the initial factor is nonzero there and there are at most $p/12+2$ classes.

Using integral lifts, let $f_i^\sharp$ indicate inverse Frobenius applied to the coefficients before lifting. Form the rational function
$$
          R=p^d\frac{g_0}{B^{p-1}}+
               \sum_{i=1}^d p^{d-i}
                   \frac{(f_i^\sharp)^p H^i}{B^{(p-1)i}} .           \tag{2}
$$
Each term has weight zero, and the denominators are invertible at supersingular points. Indeed use powers of $\Delta$ of matching weight to exhibit quotients of polynomials in $J$ integral at $p$. On every unramified lift $R$ is divisible by $p^d$ and
$$
                     \overline{R(J(E))/p^d}=V(\iota E) .
$$
The coefficient lift works since $(f_i^\sharp(x))^p=f_i(x^\varphi)$.

Let $\widehat S$ be a monic integral lift of the product of the distinct supersingular linear factors in $J$. Replace (2) by an integral polynomial $P(J)$ modulo $\widehat S^{d+1}$. We may and do arrange that $P(J)$ has constant coefficient zero on expansions at infinity. Indeed by §5 of the first inert trace form theorem some $\widehat S^2 J^b$ has unit constant coefficient. Its $p$th power retains this property, and is divisible by $\widehat S^{d+1}$, so subtract a suitable integral multiple of that power. There is no degree constraint here. Since $\widehat S(J(E))$ is divisible by $p$, we obtain
$$
         t_n(P)\equiv0\pmod{p^d},\qquad
                \overline{t_n(P)/p^d}=t_n(V)
                  \quad\text{if }(-n/p)=-1.                        \tag{3}
$$
The multiset of the CM lifts with the given order is invariant under $\iota$, and all weights have invertible denominators.

## 2. A multiple-zero differential operator

Take the weakly holomorphic plus form $G$ of weight $w=3/2$ from [D. Zagier, *Traces of singular moduli* (2002), §6, Theorem 5(ii)](https://people.mpim-bonn.mpg.de/zagier/files/tex/TracesSingModuli/fulltext.pdf#page=10) as in the first inert trace form theorem, with positive coefficients $t_n(P)$. Its polar indices are negative squares, possibly divisible by $p$ here. Its expansion is integral at $p$. Set
$$
                   F(X)=X^N(X^h-\chi)^N
                         =\sum_{i=0}^N c_i X^{m_i},
                     \qquad m_i=N+ih.
$$
At indices in the split class and indices divisible by $p$, including zero and all the polar indices, $F(n)$ is divisible by $p^N$. At inert indices use (3). Therefore on expansions
$$
              (-2\chi)^N X_V=\overline{F(\Theta)G/p^d}.             \tag{4}
$$

Use the weight-raising derivation $\mathfrak d$ of the pure-powers theorem, now also on half-integral weight forms. Thus $t$ is formal of weight two, $\partial t=-t^2-E_4/144$ and $\mathfrak d=\partial+vt$ on weight $v$. The specialization $t=T=E_2/12$ is $\Theta$ on expansions, and the same commutator calculation gives
$$
      [u^a](\mathfrak d^m G)_{t=T+u}
          =\binom ma (w+m-1)_{\underline a}\,\Theta^{m-a}G,        \tag{5}
$$
where the subscript denotes the falling product. This identity follows in characteristic zero by formal Taylor expansion, with integral right side at $p$. For $a\le d$ the factor in front is a polynomial of degree $2a$ in $m$ over the local coefficient ring, since $a!$ is a unit.

Consider the weakly holomorphic form
$$
             Q=H^M\sum_{i=0}^N c_i H^{N-i}
                          (\mathfrak d^{m_i}G)_{t=B/H} .           \tag{6}
$$
Indeed the exponents $m_i$ are at most $M$, so $H^M$ clears all introduced denominators. The summands have common weight $W$, since $2h=p-1$, and are integral away from the cusps by the Serre derivative and the tame level conventions of the first inert trace form theorem. We claim
$$
                         Q\equiv F(\Theta)G\pmod{p^{d+1}}            \tag{7}
$$
on expansions. Only $B/H-T\equiv0\bmod p$ and $H-1\equiv0\bmod p$ will be needed.

First omit the outer $H^M$ in (6). Expand by (5) in $B/H-T$ and by the binomial formula in $H-1$. Terms of total order greater than $d$ are automatically divisible by $p^{d+1}$. At fixed orders $a,b$ with $1\le a+b\le d$, the coefficient of the two correction series to these powers is
$$
            \sum_{i=0}^N c_i P_{a,b}(m_i)\Theta^{m_i-a}G ,
\quad
     P_{a,b}(m_i)=\binom{N-i}{b}
                 \binom{m_i}{a}(w+m_i-1)_{\underline a}.
$$
It is a polynomial in $m_i$ of degree at most $2a+b$ with integral coefficients since $i=(m_i-N)/h$. To test this series at an index $n$ divisible by $p$, use $m_i-a\ge N-a$, which is at least $d+1$ throughout. At an inert index apply (3), giving divisibility by $p^d$ before multiplying by the correction series. At any other index $n$ prime to $p$ we have
$$
            \sum_i c_i P_{a,b}(m_i)n^{m_i-a}
                    =n^{-a}\big(P_{a,b}(X\,d/dX)F\big)(n).
$$
Each differentiation loses at most one factor of $X^h-\chi$, so this is divisible by $p^{N-2a-b}$. Multiplying by the corrections recovers divisibility by $p^{N-a}$, hence by $p^{d+1}$. This proves the congruence before the outer factor, and that factor makes no difference since $F(\Theta)G$ is divisible by $p^d$.

## 3. Reduction, valence, and the fundamental discriminants

Equation (7) permits division of (6) by $p^d$ as a weakly holomorphic form with integral coefficients. This uses the tame expansion principle as in §1 of the first inert trace form theorem, clearing any cusp poles by a power of $\Delta$ before division. After reduction (4) shows there are no polar or constant terms at infinity and the support is in the plus indices $0,3\bmod4$. The four translates by multiples of $1/4$ as in that same section show vanishing at both other cusps. This gives (1).

The fourth power of a nonzero form in (1) has ordinary integral weight $4W$ with trivial multiplier at level four. The index is six, so the valence bound gives order at infinity at most $2W$ for the fourth power. Thus (1) has a nonzero coefficient with $n\le\lfloor W/2\rfloor=B_d$. Passage from all CM forms to primitive forms is triangular over square divisors, and the weights for each order are constant and invertible. This proves the stated finite test. The trace of a Frobenius symmetrization is twice the trace of the given function.

Finally for a genuine eigenvector of system $\lambda_\ell$, the weighted CM divisor identity used in §6 of the first inert trace form theorem reads
$$
       t_{n\ell^2}(V)=
           \left(\lambda_\ell-\left(\frac{-n}\ell\right)\right)t_n(V)
                                      -\ell t_{n/\ell^2}(V)
                      \qquad (\ell\ne p).
$$
With invalid indices set to zero, this includes $\ell=2$ by the plus convention. It propagates vanishing from the negative fundamental discriminants to all inert discriminants through the same bound. This proves the final assertion.

## 4. The eigenvalues and formal Shimura series

Write $k=W-1/2$. Then $k-1\equiv2N\bmod (p-1)$. With the level-four plus coefficient rule of §6 of the first inert trace form theorem, the same divisor identity gives
$$
                 T(\ell^2)X_V=\ell^{2N}X_{\mathcal B_\ell V}.
$$
Indeed the three terms at an inert index $n$ acquire the common scalar $\ell^{2N} n^N$ after the coefficient at $n/\ell^2$ is given the additional factor $\ell$ from that identity. At the other indices the terms are all zero.

For a fundamental $-D$ use the formal Shimura series of that theorem with this $k$. If $V=L_d(g)$ with $g$ a normalized eigenform in $S_{d(p-1)}$, then
$$
                \operatorname{Sh}_D(X_V)= [q^D]X_V\cdot\Theta^{2N+1} g.
$$
In fact the eigenvalue at $\ell\ne p$ is $\ell^{2N+1}a_\ell(g)$, and $2k-1\equiv 2(2N+1)+d(p-1)-1\bmod (p-1)$. These give the denominator for the prime-power coefficients exactly as in §6 there. The same divisor sum cancels the same numerator. At indices divisible by $p$ both sides vanish by support and the positive powers in the divisor sum and in theta.
