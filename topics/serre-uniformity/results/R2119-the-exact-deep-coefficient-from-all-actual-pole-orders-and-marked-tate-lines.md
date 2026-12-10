# The exact deep coefficient from all actual pole orders and marked Tate lines

Status: **Proved**.

Use $p>37$, a full residual nonsplit normalizer, non-CM $E/\mathbf Q$, and a nonquadratic potentially supersingular own-prime type, as in [the regulator construction](R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md). Here $J=j(E)$ is **any rational invariant** in this range, including nonintegral ones. Fix the marked residual projective field $F$, a $p$-adic embedding of it, and one of the finite local good models and markings in that construction. Write $G=\operatorname{Gal}(F/\mathbf Q)$, $C$ for the rotations, $\chi^{\pm1}$ for the two faithful weights, $s$ for the reflection fixing the chosen line $H_0$, and $A_\pm,Y_\pm(T)$ for its two ordinary regulator coordinates and two analytic neighbor sums.

There is a computable threshold $D_F$ depending only on this marked field and local entry. For every prime $q$ in the actual denominator, write $m_q=-v_q(J)$, and mark the actual Tate toric line at one prime over $q$, transporting the marking to all its conjugates. A number $C_q$ is computed from $F,q$ and this line alone. Put

$$
 Z(T)=A_-Y_+(T)-A_+Y_-(T),\qquad z_1=Z'(0).

$$
Then $z_1\ne0$, and every covered original point with $t=\nu+\theta\ge D_F$ satisfies

$$
 \begin{split}
 \mathcal C &=\sum_{q\mid\operatorname{den}(J)}(m_q/p) C_q\ne0,\\
 \nu+\theta &=v_p(\mathcal C)-v_p(z_1),\\
                   T &=V_F^{-1}(\mathcal C/z_1),
              \qquad V_F(T)=Z(T)/z_1=T+O(T^2).
 \end{split}                                                        \tag{1}

$$
The inverse is an isometry on the whole indicated closed disk. In particular for the same field, own-prime marking, denominator and marked Tate lines there is **at most one** deep $p$-adic coefficient, hence at most one original deep $J$. For a fixed denominator there are only finitely many line markings to test. No condition that a true pole be deep, or split in the rotation field, is required. At a single marked true pole either $C_q=0$ and it gives no such deep point, or

$$
     \nu+\theta=v_p(m_q)-1+v_p(C_q)-v_p(z_1).                        \tag{2}

$$
Consequently two actual deep points on the same entry with just this marked prime have their literal own-prime depths differ by the difference of the $p$-adic orders of their actual pole orders.

## Principalizing the marked divisors

At every true pole $q\ne p$ the potential multiplicative Tate description shows $p\mid m_q$ and the residual projective inertia is trivial: a nontrivial unipotent would have order $p$ in the prime-to-$p$ residual group, and a quadratic twist has scalar action. Thus $F/\mathbf Q$ is unramified there. Over a splitting field for the Tate curve its toric $\mu_p$-line descends as a projective line fixed by the decomposition group at the chosen $\mathfrak q\mid q$. This follows from the Galois-stability of the toric submodule, also after twisting. Denote that line by $H(\mathfrak q)$; the lines at $g\mathfrak q$ are $gH(\mathfrak q)$. For a candidate field discard a ramified $q$ and enumerate the lines fixed by its decomposition group. This retains every genuine choice without inferring the line from the denominator alone.

For each $H$ put $I_{q,H}=\prod_{\mathfrak q\mid q,\ H(\mathfrak q)=H}\mathfrak q$, an ordinary integral ideal. Write $h_F$ for the ordinary class number. Choose $\beta\in F^\times$ with $(\beta)=I_{q,H_0}^{h_F}$, let $b_{q,H_0}=\beta\,s(\beta)$, and transport $b_{q,gH_0}=g b_{q,H_0}$. Since $I_{q,H_0}$ and $b_{q,H_0}$ are $s$-fixed, the transported elements are unambiguously defined, with ideals $I_{q,H}^{2h_F}$. Define

$$
 B_{q,\pm}=\sum_{c\in C}\chi(c)^{\pm1}\log_p i(b_{q,cH_0}),\qquad
 C_q=\frac{p^2-1}{2h_F}
               (A_-B_{q,+}-A_+B_{q,-}).                             \tag{3}

$$
The elements in these logarithms are units at every prime over $p$. A different principalization changes the two $B$'s by the two evaluations of an equivariant ordinary-unit map; its restriction to $W$ is a common scalar times the map defining $A_\pm$. The determinant in (3) removes that change. The formula uses full characteristic-zero logarithms, so its rational division is valid also when $p\mid h_F$. Scaling the chosen ordinary regulator multiplies $Z,z_1,\mathcal C$ by the same factor.

For the actual neighboring discriminant $v_H=\Delta(E/H)/\Delta(E)$ the valuation at $\mathfrak q\mid q$ is

$$
        -m_q(p-1)/p+\frac{m_q}{p}(p^2-1)
                               {\bf1}_{H=H(\mathfrak q)}.            \tag{4}

$$
Indeed $q_E$ for the geometric Tate curve has valuation $m_q$, normalized at the unramified completion of $F$. The toric quotient has Tate parameter $q_E^p$ and its differential normalization contributes $p^{12}$, a $q$-unit. The other quotients have parameter $\zeta_p^i q_E^{1/p}$ and unchanged differential. Their orders relative to the original discriminant are respectively $(p-1)m_q$ and $-(p-1)m_q/p$. Geometric isomorphism and simultaneous change of differential preserve the ratios, so the calculation also reads their original valuations for a ramified quadratic twist.

The first term of (4) is constant on the line labels. At all potential-good primes away from $p$ the valuations of the ratios vanish after potential good reduction, and all the valuations above $p$ are constant on the labels by the own-prime degree-$p$ differential computation. Thus the equivariant geometric map on the $W$-summand, after subtracting the following map in the rationalized multiplicative group,

$$
 [H]\longmapsto
    \sum_{q\mid\operatorname{den}(J)}
          \frac{m_q}{p}\frac{p^2-1}{2h_F}\,[b_{q,H}],

$$
has divisor zero. The kernel of the divisor map after tensoring with $\mathbf Q_p$ is the ordinary unit space, by flatness. Restrict to $W$, which occurs there with multiplicity one. Taking the two marked logarithmic coordinates of this difference now gives the exact identity $Z(T)=\mathcal C$ for every actual point in the common analytic disk. This subtracts the entire marked divisor, including every prime over every true pole. Locally some of the determinant values in (3) might vanish.

## A nonzero derivative and one parameter in the deep disk

At least one of $Y'_+(0),Y'_-(0)$ is nonzero for every compatible local entry. Here is the connection to [the local saturation calculation](R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md). Fix any small coefficient $T_*$ of the chosen tame type with its indicated fractional valuation and let $T_n=p^nT_*$. There is no global curve assumption in the matched-point Taylor calculation. The CM model, marking and scaling stay fixed. For every sufficiently large $n$ its marked four-point cross-ratio has, after the rational Cartan projector to the two weights, logarithm of valuation exactly $v_p(T_n)-1+(p-1)/(p^2-1)$; the nonzero coefficient there is $2G(1,z)-1-\chi(z)$ with its verified nonvanishing choice of labels. More explicitly the proof isolates the term linear in the deleted coefficient coming from $w^p/p$, of residue proportional to the nonzero $\binom{-3/2}{(p-5)/6}$ or $\binom{-3/2}{(p-7)/4}$. Twelfth and scalar norms preserve this order. The marked norm identity for this tuple expresses its $W$-projected logarithm as a *fixed* linear combination of the two weighted neighbor sums in the permutation module; its CM constant vanishes. If both derivatives were zero this combination would be $O(T_n^2)$ on that fixed analytic branch, contradicting the displayed exact linear growth of its valuation. This uses the local computation on a sequence of good equations with the same residual marking, not an assumption that infinitely many of them are global exceptional curves.

The two derivatives are algebraic by the algebraic Taylor expansion with constant one in the regulator construction. The two numbers $A_\pm$ are linearly independent over $\overline{\mathbf Q}$, by the common fundamental-unit decomposition and Brumer's theorem there. Hence $z_1=A_-Y'_+(0)-A_+Y'_-(0)\ne0$ at every such candidate field and marking. The valuation of $z_1$ can be found to certified finite precision. This assertion involves one linear form in unit logarithms; it asserts no algebraic independence of products of logarithms at a pole.

The regulator construction supplies a local disk and a computable bound for every Taylor coefficient of $Y_\pm$. Together with bounds for $A_\pm$ and the now known valuation of $z_1$, shrink effectively to $v_p(T)\ge D_F$ until the series $(Z(T)/z_1-T)/T$ has Gauss norm strictly less than one. On the scaled closed disk $V_F$ is the identity plus a strictly contracting series with zero constant. Iteration provides its inverse on that disk over the finite local coefficient field, or after extension. In particular zero has only the preimage zero, which is the CM center, and a nonzero input has precisely the valuation in (1). Project back to $J$ by the rational formulas in the regulator construction. If $\mathcal C$ is outside the allowed disk there is no deep solution; inside it gives precisely one analytic candidate prior to the original rational, type and representation conditions.

For integral $J$ the sum is empty; this version excludes the field-dependent deepest disk, while the preceding regulator theorem gives one possible depth and the explicit root locations at its field-independent local threshold. For arbitrarily many poles the same threshold $D_F$ in (1) works without any dependence on their number or sizes. The homogeneous target for an integral invariant has thus become a specified inhomogeneous target for a general rational invariant. Finite-precision tests of (1) may be made whether or not one can separately prove $\mathcal C=0$ exactly for a proposed datum. The result does not establish uniform control as the marked fields and the prime vary.
