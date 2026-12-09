# Real trace rigidity for the integral original two-division marks

Let $E/\mathbf Q$ be non-CM, with irreducible two-division cubic and integral invariant $J=j(E)$. Suppose its two-division splitting field $L$ is totally real, and put $F=\mathbf Q(r_1)$, where $r_1,r_2,r_3$ are the abscissas of the three nonzero two-torsion points. Define

$$
 w_i=-\frac{(r_j-r_k)^2}{(r_i-r_j)(r_i-r_k)},\qquad w=w_1.

$$
The normalization is the one in the [marked-pole theorem](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md). In particular

$$
 \prod_iw_i=1,\quad \sum_iw_i=3,\quad
 (w_i-1)^3=(J/256)w_i.                                      \tag{1}

$$
We prove the following assertions.

1. If $v_2J\ge8$, the element $w$ is an ordinary unit of $F$. In the free rank-two group
   
$$
               U=\ker\big(N_{F/\mathbf Q}:
                       \mathcal O_F^\times\longrightarrow\{1,-1\}\big)
   
$$
   its content is either $1$ or $3$: in any basis of $U$, the greatest common divisor of its two exponent coordinates is $1$ or $3$.
2. For every prime $p>37$, whether or not $v_2J\ge8$,
   
$$
                            w\notin F^{\times p}.             \tag{2}
   
$$
   No nonsplit-normalizer assumption is required for this assertion.
3. Now let $N=\prod p^{a_p}$ be a product of attained nonsplit-normalizer levels with
   
$$
                      v_pJ>0,\qquad 3\nmid v_pJ.              \tag{3}
   
$$
   The [ordinary quotient over the moving two-division field](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md) therefore has its full order:
   
$$
   \operatorname{Gal}\!\left(
    L(\mu_N,2^{1/N},w_1^{1/N},w_2^{1/N},w_3^{1/N})
       /L(\mu_N,2^{1/N})\right)\simeq(\mathbf Z/N)^2.           \tag{4}
   
$$
   It is the ordinary class quotient with all the splitting requirements of that theorem. If $v_2J\ge8$, there is also a direct obstruction in the small cubic field. For every selected $p$, the class of $w$ has exact order $p^{a_p}$ in
   
$$
   \ker\!\left(
      U/U^{p^{a_p}}\longrightarrow
      \prod_{\mathfrak p\mid p}F_{\mathfrak p}^{\times}/
                          F_{\mathfrak p}^{\times p^{a_p}}
         \right).                                          \tag{5}
   
$$
   Thus injectivity of the ordinary unit map modulo $p$ excludes the actual isolated first layer. This test needs no assumption on $h(F)$, on the real quadratic resolvent class number, or on its fundamental unit.

The fields in these assertions may vary arbitrarily. Neither the determinant of the cubic local unit map nor the class number in (4) is asserted to be uniformly a unit or bounded. Thus (2) removes global root loss in a specified integral branch, and (5) is a precise conditional exclusion; they do not prove Serre uniformity.

## 1. An elementary real trace lemma

Let $F$ be a totally real cubic field, and let $w\in\mathcal O_F^\times$ have norm one and trace three. Assume its three conjugates consist of one positive number and two negative numbers. Then $w$ is not an $m$-th power in $F^\times$ for any odd integer $m>3$.

Suppose $w=\beta^m$. Since both $w$ and $w^{-1}$ are algebraic integers, so are $\beta$ and $\beta^{-1}$; hence $\beta$ is an ordinary unit. The oddness of $m$ gives $N\beta=1$. Write its three conjugates as

$$
                    a,\ -b,\ -c,\qquad a,b,c>0.

$$
They satisfy

$$
                   abc=1,\qquad a^m-b^m-c^m=3.               \tag{6}

$$
In particular $a>\max(b,c)$, $a>1$, and, after interchanging $b,c$, $c<1$. Consequently

$$
                         a-b-c>-c>-1.                      \tag{7}

$$
We claim that $a-b-c<0$. If $a\ge b+c$, the identity

$$
 a^3-b^3-c^3-3abc
  =(a-b-c)(a^2+b^2+c^2+ab+ac-bc)

$$
gives $a^3-b^3-c^3\ge3$; the second factor is positive. Because $m>3$ and $b,c<a$, we would then have

$$
 \begin{split}
  3&=a^m-b^m-c^m\\
   &>a^{m-3}(a^3-b^3-c^3)
     \ge3a^{m-3}>3,
 \end{split}

$$
a contradiction. Together with (7) this proves

$$
                           -1<\operatorname{Tr}\beta<0.

$$
The trace of an algebraic integer is an integer. This contradiction proves the lemma. In particular no theorem about a unit equation over an unspecified varying field, and no analytic estimate, enters the proof.

## 2. The actual marks and their global content

Ordering the real abscissas immediately shows that precisely one $w_i$ is positive and two are negative. For example, after an affine change the abscissas may be written $0,\lambda,1$, $0<\lambda<1$, and the three values are

$$
       -\frac{(1-\lambda)^2}{\lambda},\qquad
        \frac1{\lambda(1-\lambda)},\qquad
       -\frac{\lambda^2}{1-\lambda}.

$$
Their product is one and their sum is three. These are exactly the original conjugates, irrespective of the labeling chosen in $F$.

By (1), the element $w$ has monic polynomial

$$
                X^3-3X^2+(3-J/256)X-1.                     \tag{8}

$$
If $J$ is integral and $v_2J\ge8$, all its coefficients are integral. Its constant term is $-1$, so $w$ is a unit. Its norm is one. The group $U$ is free of rank two: the only roots of unity of a totally real cubic field are $\{\pm1\}$, and $-1$ has norm $-1$.

The real trace lemma rules out every odd power $m>3$ in $U$. An even power in $U$ would have all three real conjugates positive, whereas $w$ does not. If $w=\varepsilon_1^{n_1}\varepsilon_2^{n_2}$ in a basis of $U$, its nonzero content $g=\gcd(n_1,n_2)$ is therefore either $1$ or $3$. This proves the first assertion and (2) in this case.

For completeness consider $0\le v_2J<8$. At a place of $L$ over 2, a permutation of the three labels makes $\lambda$ have positive valuation and $1-\lambda$ valuation zero. Indeed, if all three cusp coordinates were units, the Legendre formula would give $v_2J\ge8$. The same formula yields

$$
                    v_2\lambda=(8-v_2J)/2,\qquad
                       0<v_2\lambda\le4.

$$
Two of the $w_i$ have valuation $-v_2\lambda$. In an integral normalization, at least one conjugate thus has a nonzero valuation of absolute value at most $24$, since the ramification degree of $L/\mathbf Q$ is at most six. This is not divisible by any prime $p>37$. If $w$ were a $p$-th power in $F$, all its conjugates would be $p$-th powers in $L$, contradicting that valuation. This proves (2) for all integral $J$.

In particular the argument uses ordinary units only when they really are units. It does not treat a nonintegral invariant or a dyadic $S$-unit as an ordinary unit.

## 3. The actual local unit obstruction at every attained depth

Assume $v_2J\ge8$ and (3). The sharp original cubic-contact theorem gives

$$
      p\equiv2\pmod3,\qquad
      v_p(w_i-1)=v_pJ/3\ge a_p+1/3.

$$
The logarithm divided by $p^{a_p}$ remains in the domain of the exponential. Thus $w$ is a $p^{a_p}$-th power at every completion of $F$ above $p$. Its global class in $U/U^{p^{a_p}}$ has exact order $p^{a_p}$, by its content $1$ or $3$. This proves (5), including the case of an isolated first layer. There is no class-number hypothesis here: the element itself is already a unit.

One may express the same obstruction by an ordinary cubic local regulator matrix. The fractional valuation in (3) implies that $F$ has a single, totally ramified cubic completion at $p$. Since $p\equiv2\bmod3$, this completion can be written

$$
                  F_{\mathfrak p}=\mathbf Q_p(\theta),
                     \qquad \theta^3=p.

$$
To justify this normalization, start with any local uniformizer $\varpi$. The residue of $\varpi^3/p$ has a cube root in $\mathbf F_p^\times$; after lifting that root to $\mathbf Z_p^\times$, Hensel's lemma takes a cube root of the remaining principal unit. Dividing $\varpi$ by these factors gives $\theta$. The valuation classes $0,1/3,2/3$ show that
$\mathcal O_{F_{\mathfrak p}}=\mathbf Z_p[\theta]$.

Use the usual unit logarithm, with residue roots of unity removed. For any $\varepsilon\in U$, its logarithm belongs to the trace-zero lattice

$$
                            \Lambda=\mathbf Z_p\theta
                                      \oplus\mathbf Z_p\theta^2 .

$$
In fact the residue of a norm-one global unit has cube one in the residue field, hence is one because $p\equiv2\bmod3$. The residue degree is one, logarithm and exponential are inverse on the maximal ideal for $p>37$, and the trace of the logarithm is the logarithm of the norm. Thus for a basis $\varepsilon_1,\varepsilon_2$ of $U$ write

$$
 \log\varepsilon_j=A_{1j}\theta+A_{2j}\theta^2,\qquad
                           A\in M_2(\mathbf Z_p).

$$
The same primitive exponent vector $n=(n_1,n_2)^t$, primitive at every $p>3$, satisfies

$$
                            An\in p^{a_p}\mathbf Z_p^2.      \tag{9}

$$
Consequently the largest Smith exponent of $A$ is at least $a_p$ when $A$ has full rank, and in all cases

$$
                            \det A\in p^{a_p}\mathbf Z_p.    \tag{10}

$$
If the matrix is singular, (10) still holds and (5) is the intrinsic statement. No Leopoldt hypothesis was used. A change of global unit basis or of integral basis of $\Lambda$ multiplies the determinant by a $p$-adic unit.

For several selected coefficient primes, $w$ has order $N$ in $U/U^N$ and is an $N$-th power at every completion above those primes: the other prime factors of $N$ act invertibly on the principal units. Thus all these local divisibilities are attached to the same actual global unit, and are not separate choices of convenient units.

## Scope against the prior results

The complex-cubic [bounded fundamental-unit exponent theorem](R2119-bounded-fundamental-unit-exponents-for-integral-original-invariants.md) concerns unit rank one and an effective absolute exponent bound. The present elementary trace argument applies to unit rank two and proves the exact content $1$ or $3$. The ordinary moving-field Kummer theorem allowed the loss $t_p$ from a global $p^{t_p}$-th root; (2) removes that loss throughout the integral totally real branch. The relative real-quadratic class construction starts after a genuine global root exists, whereas no such root exists here.

This is not a claim about the nonintegral branch, about complex cubic fields, or about the four fixed imaginary-CM comparisons. The new exclusion is the one stated in (5): an actual selected level is impossible when the specified ordinary cubic unit map is injective modulo $p$. The remaining possibility of arbitrarily large varying cubic regulators with this local defect is retained.


The multiplicative content here is also distinct from [R2060](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md): its uniformly primitive object is the additive Mordell point $P_J$, and its later strict Selmer construction is for the original elliptic $E[p]$ over bounded degree fields. [R2090](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) gives growing two-division sign discriminants for eligible Cartan fields, without a saturation statement for the cubic unit map. The main hypothesis of [R2095](R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md) makes the two-division sign field itself the imaginary Cartan field; that branch is disjoint from the totally real splitting field here. None supplies assertion (2) or the class-number-free obstruction (5).
