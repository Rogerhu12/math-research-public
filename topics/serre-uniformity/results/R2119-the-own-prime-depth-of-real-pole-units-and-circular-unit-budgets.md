# The own-prime depth of a real original pole unit and its circular-unit budget

Let $E/\mathbf Q$ be non-CM, let $J=j(E)$ be nonintegral, and let $p>37$ have an actually attained nonsplit-normalizer layer $p^h$, $h\ge1$, on this same curve. Suppose $F=\mathbf Q(\sqrt{J(J-1728)})$ is a real quadratic field. Write $D>0$ for its fundamental discriminant, $h_F$ for its ordinary class number, and choose either root $u+u^{-1}=2-J/432$. Thus $u\bar u=1$. The actual quadratic Cartan field of $E[p^h]$ is not identified with $F$.

Initially assume $v_2J\ge4$ and $v_3J\ge3$. These are exactly the conditions making the small-place set $S_0$ in the [ordinary original pole-class theorem](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) empty. Every pole below is a genuine pole of this original $J$.

For a norm-one $p$-unit $a\in F^\times$, let $t_p(a)$ be the largest $t\ge0$ such that $a$ is a $p^t$-th power in $F_w$, $w\mid p$. This is independent of $w$, since the split values are inverse. For roots of unity of order prime to $p$, use $t_p=+\infty$; the original $u$, the fundamental unit and the circular unit used in the main bound have finite $t_p$. Let $\epsilon>1$ generate norm-one ordinary units modulo $\{\pm1\}$ and put

$$
 \delta_p=t_p(\epsilon),\qquad \nu_p(F)=v_p(h_F)+\delta_p.

$$
For $\chi_D=(D/\cdot)$ and $\zeta_D=e^{2\pi i/D}$ set

$$
 C_D=\prod_{\substack{1\le a\le D\\(a,D)=1}}
                 (1-\zeta_D^a)^{\chi_D(a)}.

$$
It is a positive norm-one ordinary unit of $F$, and

$$
                         t_p(C_D)=\nu_p(F).                         \tag{1}

$$

**Theorem.** Suppose at least one genuine pole $q$ has $432\notin(\mathbf F_q^\times)^p$. Then

$$
                  \min\{h,t_p(u)\}\le\nu_p(F)=t_p(C_D).              \tag{2}

$$
More precisely, let $\mathfrak b$ be the signed pole ideal of the cited theorem, so $(u)=\mathfrak b^{p^h}$. Its class order is $p^\beta$ for $0\le\beta\le h$. With $M=h-\beta$ one has

$$
       \min\{t_p(u),M\}=\min\{\delta_p,M\}.                          \tag{3}

$$
If $t_p(u)\ne\delta_p$, this gives the original layer bound

$$
 h\le \beta+\min\{t_p(u),\delta_p\}
       \le v_p(h_F)+\min\{t_p(u),\delta_p\}.                         \tag{4}

$$
In particular $t_p(u)>\nu_p(F)$ forces $h\le\nu_p(F)$. These statements include primes ramified in $F$ and retain the exact class loss before using $\nu_p(F)$.

There are two direct consequences for original curves.

* If $F$ is $p$-rational, then $t_p(u)=0$. Thus an original unit locally a $p$-th power at its own coefficient, together with the true pole witness, excludes $p$.
* If $w=v_p(J)>0$ or $w=v_p(J-1728)>0$, then

$$
 t_p(u)=\left\lfloor\frac{w-1}{2}\right\rfloor,\qquad
 \min\left\{h,\left\lfloor\frac{w-1}{2}\right\rfloor\right\}
          \le\nu_p(F).                                            \tag{5}

$$
Hence $h>\nu_p(F)$ forces $w\le2\nu_p(F)+2$. For a $p$-rational $F$, every such contact has order at most two. If the original numerator is a signed integer cube and $p$ divides it, its contact order is at least three. Under the true pole witness, this excludes $p$ whenever $F$ is $p$-rational.

For $p\nmid D$, the condition $\nu_p(F)=0$ is equivalent to the generalized Bernoulli number $B_{p-1,\chi_D}$ being a $p$-adic unit. Thus the cube-numerator branch just described necessarily satisfies

$$
                            p\mid B_{p-1,\chi_D}.                   \tag{6}

$$
Divisibility is in $\mathbf Z_p$. No uniform nonvanishing as $D$ varies is asserted. Section 5 retains the actual places $2,3$ when $S_0$ is nonempty.

## 1. The same ideal and all the true residue classes

The original Tate argument in the cited pole-class theorem gives

$$
 p^h\mid-v_qJ,\qquad q\equiv1\ \hbox{or}\ -1\pmod {p^h},
                    \qquad J\in\mathbf Q_q^{\times p^h}.

$$
The field $F$ splits at $q$. At the place $\mathfrak q$ where $u$ has negative valuation it gives the stronger identity

$$
           [u]_{\mathfrak q}=[432]^{-1}
                \quad\hbox{in }\mathbf Q_q^\times/
                                     \mathbf Q_q^{\times p^h}.     \tag{7}

$$
This uses the unit part of the actual Tate parameter. The factor $-1$ is a $p^h$-th power. With $S_0$ empty there are no other valuation terms:

$$
 \mathfrak b=\prod_{q\ {\rm pole}}
        (\bar{\mathfrak q}/\mathfrak q)^{-v_q(J)/p^h},
             \qquad (u)=\mathfrak b^{p^h}.

$$
The class order is $p^\beta$, with $\beta\le\min(h,v_p(h_F))$. The exact global-power assertion of the same theorem gives

$$
                     u=\epsilon^c z^{p^M},\qquad
                z\bar z=1,\quad c\in\mathbf Z,\quad M=h-\beta.     \tag{8}

$$
Absorb the possible unit sign into $z$, since $p^M$ is odd. The element $z$ is a unit above $p$, because both $u$ and $\epsilon$ are. The original coefficient place is never a pole, by potential supersingular reduction.

If $M=0$, (3) is tautological and (2) follows from $h=\beta\le v_p(h_F)$. Suppose $M>0$. At the true witness, (7) and (8) imply $[432]=[\epsilon]^{-c}$ modulo local $p^M$-th powers. Therefore

$$
                              p\nmid c.                            \tag{9}

$$
Otherwise $432$ would be a local $p$-th power. This same integer $c$ applies to all poles.

## 2. An integral own-prime reader, including ramification

Discard the prime-to-$p$ Teichmüller part in the $p$-adic logarithm, and define

$$
 {\cal L}_p(a)=
 \begin{cases}
  \log_p(a)/(p\sqrt D),&p\nmid D,\\
  \log_p(a)/\sqrt D,&p\mid D .
 \end{cases}                                                       \tag{10}

$$
At a split prime use either embedding and its corresponding $\sqrt D$. Conjugation inverts $a$ and negates $\sqrt D$, so the quotient is unchanged. At inert or ramified primes the logarithm has trace zero and the quotient is likewise in $\mathbf Q_p$.

When $p\nmid D$, the trace-zero principal-unit logarithms form $p\sqrt D\,\mathbf Z_p$; in the split case this refers to the pair of opposite logarithms. When $p\mid D$, the norm-one residue classes are $\pm1$ and the logarithm lattice is $\sqrt D\,\mathbf Z_p$. Since the ramification index is at most two and less than $p-1$, logarithm and exponential are inverse on principal units. Multiplication by $p^j$ on these rank-one lattices is the $p^j$-power map; the discarded torsion has order prime to $p$. Consequently

$$
                {\cal L}_p(a)\in\mathbf Z_p,\qquad
                    t_p(a)=v_p({\cal L}_p(a)).                     \tag{11}

$$
At a split prime, pair a chosen root with its inverse in the other component. In the field cases its norm is a $p^j$-th root of one in $\mathbf Q_p$, hence is one. Thus a local root may be taken norm one, and (11) tests powers in the full completion.

For ramified $p$, there is a particularly direct integral version. Write a norm-one ordinary unit $a=(A+B\sqrt D)/2$, with integral $A,B$. The norm equation gives $A^2-DB^2=4$, so $A$ is a unit at $p$. In $a$ minus its residual sign, the $B\sqrt D$ term has valuation $v_p(B)+1/2$, strictly smaller than the rational term. Therefore

$$
                         t_p(a)=v_p(B)\quad(p\mid D).

$$
In particular the ramified circular-unit budget is exactly the $p$-valuation of the $\sqrt D$ coefficient of $C_D$.

Applying (10) to (8) gives

$$
 {\cal L}_p(u)=c{\cal L}_p(\epsilon)+p^M{\cal L}_p(z).               \tag{12}

$$
Condition (9) proves (3). If its two finite valuations differ, $M$ cannot exceed their minimum, proving (4). For (2), if $\delta_p<M$, (12) gives $t_p(u)=\delta_p$. If $\delta_p\ge M$, then $h=\beta+M\le\beta+\delta_p$. In either case

$$
                   \min(h,t_p(u))\le\beta+\delta_p
                                         \le v_p(h_F)+\delta_p.

$$
No nonunit row has been discarded.

There is a rational check on $t_p(u)$. Define $D_0(X)=2$, $D_1(X)=X$, and $D_{n+1}(X)=XD_n(X)-D_{n-1}(X)$. Set $x=2-J/432$, $s=p^2-1$, and let $e\in\{1,2\}$ be the ramification index at $p$. Then

$$
 t_p(u)\ge i\quad\Longleftrightarrow\quad
     v_p(D_s(x)-2)\ge2i+\lceil2/e\rceil.                            \tag{13}

$$
Indeed $D_s(x)-2=(u^s-1)^2/u^s$, and $s$ kills the residual part while remaining prime to $p$. Formula (11) proves (13). This intrinsic root-depth calculation is the one already used in the imaginary pole-unit theorem; its present input field is real.

## 3. Circular units and the class-regulator loss

The kernel of $\chi_D$ fixes $C_D$, and the other automorphism sends it to its inverse. Pairing $a$ and $-a$ shows positivity. It is a unit: for $D$ not a prime power every factor is a cyclotomic unit; for a prime power the factors have the same valuation at the unique ramified prime, and $\sum_a\chi_D(a)=0$ cancels it.

Let $\epsilon_0>1$ be an ordinary fundamental unit. The finite Fourier formula and quadratic Gauss sum, followed by the real quadratic Dirichlet class-number formula, give

$$
 \log C_D=\sum_a\chi_D(a)\log|1-\zeta_D^a|
        =-\sqrt D\,L(1,\chi_D)=-2h_F\log\epsilon_0.

$$
Thus

$$
                         C_D=\epsilon_0^{-2h_F}.                   \tag{14}

$$
If $N\epsilon_0=1$, then $\epsilon=\epsilon_0$; otherwise $\epsilon=\epsilon_0^2$. Hence $C_D=\epsilon^{-\kappa h_F}$ for $\kappa=2$ or $1$. As $p\nmid\kappa$, (10) proves (1).

Let $\mathcal T_F$ be the finite $\mathbf Z_p$-torsion in the abelianization of the maximal pro-$p$ extension of $F$ unramified outside $p$. The class-regulator formula gives

$$
 v_p|\mathcal T_F|=v_p(h_F)+\delta_p=\nu_p(F)
                                      =v_pL_p(1,\chi_D).

$$
The ramified normalization (10) accounts for the factor $p^{1/e}$. In particular $\nu_p(F)=0$ is equivalent to $p$-rationality. These equalities and the class/unit criterion are in [Benmerieme–Movahhedi, (2.1)–(2.4), Corollaries 2.2 and 2.6](https://arxiv.org/pdf/2007.04864#page=4). They imply no uniform bound for $\nu_p(F)$.

For $p\nmid D$, [Bouazzaoui, Corollary 3.2, p. 106](https://www.fq.math.ca/Papers1/58-5/bouazzaoui.pdf#page=4) identifies $p$-rationality with $L(2-p,\chi_D)$ being a $p$-adic unit. The identity $L(2-p,\chi_D)=-B_{p-1,\chi_D}/(p-1)$ proves the stated Bernoulli criterion and (6). Only the unit criterion is used; equality of higher valuations with one Bernoulli number is not inferred.

The full valuation of $p\mid h_F$ contributes to $t_p(C_D)$. It is not legitimate to divide a circular-unit row by that factor modulo $p^h$ without the corresponding precision and exact class information.

## 4. The original positive contact

The identities

$$
 \frac{(u-1)^2}{u}=-\frac J{432},\qquad
 \frac{(u+1)^2}{u}=-\frac{J-1728}{432}

$$
show that at a positive contact of order $w$, the logarithm of $u$ after removing its sign has rationally normalized valuation $w/2$. The other of $J,J-1728$ is a unit, because $p>37$. The prime $p$ is ramified in $F$ exactly when $w$ is odd. For even $w$, (10) gives $t_p(u)=w/2-1$; for odd $w$, it gives $(w-1)/2$. This proves (5). The cube-numerator exclusion uses only divisibility by three of the actual contact order and the true pole witness, without bounding $D$ or identifying $F$ with the Cartan field.

## 5. A fixed unit vector with every small-place term and bounded loss

Allow arbitrary $S_0$ as in the pole-class theorem, and write $s_0=|S_0|$ and $e_t=v_t(432)-v_tJ$. Choose a basis

$$
 \epsilon,\eta_1,\ldots,\eta_{s_0}

$$
of the norm-one $S_0$-units modulo $\{\pm1\}$, with the ordinary norm-one unit first. The remaining valuation vectors form a basis of the image lattice at the chosen negative places $\mathfrak t$ over $S_0$. Let $A_p$ be the $(s_0+1)$-square matrix whose first $s_0$ rows are these valuations and whose last row is the integral reader (10). Put

$$
 y_p=((-e_t)_{t\in S_0},{\cal L}_p(u))^{\rm t},\qquad
                         c_p=A_p^{-1}y_p.                          \tag{15}

$$
This vector is defined over $\mathbf Q_p$ and depends only on the fixed original $J,p$ and the unit basis, not on $h$. The matrix is invertible: its valuation block has full rank and its ordinary-unit entry in the last row is nonzero.

Here is a necessary condition with the unit parameters eliminated. If

$$
                              h>\nu_p(F),

$$
then $c_p$ is integral and, for every true $q\equiv1\bmod p$,

$$
             l_q(432)+E_qc_p\equiv0\pmod {p^{h-\nu_p(F)}}.          \tag{16}

$$
Here $l_q$ discards the uniformizer and reads the residue unit by a chosen generator of $\mathbf F_q^\times$, with values in $\mathbf Z/p^{s_q}$, $s_q=v_p(q-1)$, and

$$
                     E_q=(l_q(\epsilon),l_q(\eta_1),\ldots).

$$
All these global units are units at the true poles. The original full-layer Tate condition gives $s_q\ge h$ for these $q$.

Thus nonintegrality of the fixed vector $c_p$ implies the actual upper bound $h\le\nu_p(F)$. If it is integral, let $d_q$ be the valuation of $l_q(432)+E_qc_p$, capped at $s_q$. Then every indicated actual pole gives

$$
                              h\le\nu_p(F)+d_q.                    \tag{17}

$$
If there is no true $q\equiv1\bmod p$, no bound from (17) is asserted. The poles with $q\equiv-1\bmod p$ have zero unit $p$-quotient and are not treated as a failed row. The same vector must pass all the other true rows, including for varying numbers and sizes of poles.

We prove that the precision loss in (16) is at most the already specified $\nu_p(F)$. Let $C_S$ be the subgroup of $\mathrm{Cl}(F)$ generated by the $[\mathfrak t]$ and put $\sigma=v_p|C_S|$. The valuation lattice of norm-one $S_0$-units is contained in the kernel of

$$
 \mathbf Z^{s_0}\longrightarrow\mathrm{Cl}(F),\qquad
       (a_t)\longmapsto\sum_t 2a_t[\mathfrak t].

$$
Inside this kernel its index is at most two. Indeed a generator of the corresponding principal ideal of norm one has rational norm $\pm1$; its sign modulo the norms of ordinary units is the only obstruction to choosing a norm-one generator. This defines a homomorphism to a group of order at most two with exactly that kernel. Since $p$ is odd, the determinant of a valuation-lattice basis has valuation $\sigma$. It follows that

$$
                  v_p\det A_p=\sigma+\delta_p.                    \tag{18}

$$

Let $p^{\beta_S}$ be the exact order of the original pole ideal in the ordinary $S_0$-class group. The cited exact decomposition gives

$$
 u=\epsilon^{c_0}\prod_i\eta_i^{c_i}z^{p^{M_S}},
 \quad N z=1,\quad M_S=h-\beta_S,\quad c_i\in\mathbf Z.

$$
The ordinary localized class group is $\mathrm{Cl}(F)/C_S$, so

$$
          \beta_S\le v_p(h_F)-\sigma,\qquad
            \beta_S+v_p\det A_p\le\nu_p(F).                         \tag{19}

$$
Reading this decomposition at the small places and at the own coefficient gives

$$
                        y_p=A_pc+p^{M_S}b,
                        \qquad b\in\mathbf Z_p^{s_0+1}.

$$
All cofactors of $A_p$ are integral. Therefore

$$
 c_p-c=p^{M_S}A_p^{-1}b
                  \in p^{h-\nu_p(F)}\mathbf Z_p^{s_0+1}
                  \quad\hbox{if }h>\nu_p(F).

$$
This proves integrality, and the same decomposition at the actual negative pole places gives $-l_q(432)=E_qc\bmod p^{M_S}$. Substitution proves (16), hence (17). This proof includes $p\mid h_F$ and a nonunit own regulator.

An integral change of the unit basis changes $A_p,E_q,c_p$ compatibly and leaves the scalar residual in (16) unchanged. A change of residue generator multiplies that entire row by a unit. The capped $d_q$ is consequently intrinsic to the indicated negative pole place. No unknown global unit vector remains in (16); the only precision loss retained is a proved bound for the actual class and local-unit losses.

## 6. A principal-generator version and exact nonunit rows

Now allow the exact set

$$
 S_0=\{2:v_2J<4\}\cup\{3:v_3J<3\},\qquad
 e_t=v_t(432)-v_tJ>0.

$$
Each $t\in S_0$ splits in $F$; choose $\mathfrak t$ at the negative branch of $u$. The original ideal identity is

$$
 (u)=\mathfrak b^{p^h}
       \prod_{t\in S_0}(\bar{\mathfrak t}/\mathfrak t)^{e_t}.         \tag{20}

$$
Choose $H_0>0$ annihilating the subgroup of $\mathrm{Cl}(F)$ generated by $[\mathfrak b]$ and the $[\mathfrak t]$. One may take $H_0=h_F$; the smaller actual subgroup avoids spending unrelated class factors. Choose

$$
 (\lambda_t)=\mathfrak t^{H_0},\qquad
 A_t=\bar\lambda_t/\lambda_t,\qquad
 U=u^{H_0}\prod_{t\in S_0}A_t^{-e_t}.                               \tag{21}

$$
Then $U$ is norm one, is a unit above $p$, and $(U)=(\mathfrak b^{H_0})^{p^h}$. Therefore

$$
                        U=\epsilon^c z^{p^h},
                  \qquad z\bar z=1,\quad c\in\mathbf Z.            \tag{22}

$$
There is no narrow-class assumption: if $(\gamma)=\mathfrak b^{H_0}$ and $U=\eta\gamma^{p^h}$, then $N\gamma=\pm1$ and $N\eta=N\gamma$. Replace $\gamma$ by $\eta\gamma$ and the unit by $\eta^{1-p^h}$. Both resulting factors have norm one. Absorb its possible sign into $z$.

At a true pole with $q\equiv1\bmod p^h$ choose an additive discrete-log reader

$$
 l_q:\mathbf Q_q^\times\longrightarrow
                    \mathbf Z/p^{v_p(q-1)}

$$
which discards the uniformizer part and reads the residue unit using a generator of $\mathbf F_q^\times$. Reduce it modulo $p^h$. At other true poles the unit $p$-quotient is trivial and its row is zero. Define

$$
 a={\cal L}_p(\epsilon),\quad
 X={\cal L}_p(U)
   =H_0{\cal L}_p(u)-\sum_t e_t{\cal L}_p(A_t),\quad
 E_q=l_q(\epsilon),\quad
 R_q=H_0l_q(432)+\sum_t e_tl_q(A_t).

$$
Every $A_t$ is a unit at the true poles. Equations (7), (21), and (22) give the simultaneous system

$$
                 X\equiv ca,\qquad -R_q\equiv cE_q\pmod {p^h}
                                  \quad\hbox{for all true }q.      \tag{23}

$$
In particular

$$
                           aR_q+XE_q\equiv0\pmod {p^h}.             \tag{24}

$$
If $a$ is a unit, this eliminates the unknown unit exponent:

$$
                       R_q+(X/a)E_q\equiv0\pmod {p^h}
                                  \quad\hbox{for every true }q.    \tag{25}

$$
One failed row rejects the original attained layer. The same $X/a$ applies at all the original poles.

Here is an exact test also when $a$ is not a unit. Form the column $d=(a,(E_q)_q)$ and target $y=(X,(-R_q)_q)$ in $(\mathbf Z/p^h)^{1+\#q}$. Let $g$ be the least valuation of the column entries, capped at $h$. If $g=h$, (23) is equivalent to $y=0$. Otherwise every target entry must be divisible by $p^g$. Divide column and target by $p^g$, select a unit entry of the resulting column, and solve for $c$ modulo $p^{h-g}$. All other rows must agree with that value. This is equivalent to (23). Thus the determinants alone do not replace a nonunit row without its divisibility conditions.

If at least one corrected $R_q$ is nonzero modulo $p$, (23) forces $p\nmid c$ and proves

$$
                      \min\{t_p(U),h\}=\min\{\delta_p,h\}.          \tag{26}

$$
For example, $a$ a unit and $X=0\bmod p$ require every corrected $R_q=0\bmod p$. This directly excludes original layers with arbitrary $S_0$ and pole support when a corrected true row fails.

The tests are independent of the choices of $\lambda_t$. Multiplication by an ordinary unit changes $A_t$ by a norm-one ordinary unit, up to a sign killed by every reader. Write its combined effect as $\epsilon^k$. The changes $X\mapsto X-ka$ and $R_q\mapsto R_q+kE_q$ preserve (24), (25), and solvability of (23). A different residue generator multiplies the entire corresponding row by a unit. The depth $t_p(U)$ itself is not asserted independent of the principal generators; (26) is valid with the same fixed choices on both sides of its hypothesis.

If $p\nmid h_F$, $C_D$ may replace $\epsilon$ in these column tests, since its exponent in (14) is a $p$-adic unit. If $p\mid h_F$, using the circular unit without saturation can create zero rows. They cannot be discarded or divided by $p$. The empty-$S_0$ bound (2) retains the exact class loss even in this case.

## 7. Scope of the consumer

The new consumers are the original layer and contact bounds (2)–(5), the $p$-rational exclusion, the Bernoulli consequence, and the fixed unit vector and actual pole-depth bounds of §5. Section 6 supplies an additional exact principal-generator form, including nonunit rows. The cyclotomic product and class-regulator formula are standard inputs. Neither a true pole failing the $432$ test nor a uniform bound on $\nu_p(F)$ has been proved for every original curve. The corrected system can be solvable and its nonunit rows can genuinely vanish. The unbounded discriminant and the original absolute exceptional-prime problem remain open.

## Bibliographic references

Y. Benmerieme and A. Movahhedi, *Multi-quadratic p-rational Number Fields* (2020), arXiv:2007.04864, equations (2.1)–(2.4), Corollaries 2.2 and 2.6. Z. Bouazzaoui, *On Periods of Fibonacci Sequences and Real Quadratic p-Rational Fields*, The Fibonacci Quarterly 58(5) (2020), 103–110, Corollary 3.2 on p. 106.
