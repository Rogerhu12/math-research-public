# The exact special-fibre CM discrepancy on the original good and quadratic-good branches

This result treats the coefficient-prime branches left out of the nonintegral-depth theorem. Let $E/\mathbf Q$ be non-CM, let $r>37$ be an original nonsplit-normalizer prime, and let $r^a$ be any attained normalizer level. Suppose the minimal discriminant valuation at $r$ is $0$ or $6$. After the indicated rational quadratic twist, work on a good short model over $\mathbf Q_r$,

$$
                      \mathcal E:\quad y^2=x^3+Ax+B .

$$
The scalar quadratic twist does not change the actual Cartan algebra or its normalizer. Assume one of the following two positive contacts:

$$
 \begin{array}{c|c|c|c|c}
 \text{contact}&m&\mathcal E_0&\alpha&\lambda\\ \hline
 v_r(j(E))>0&
 v_r(A)=v_r(j(E))/3&
 y^2=x^3+B&
 (x,y)\mapsto(\zeta_3 x,y)&\zeta_3\\
 v_r(j(E)-1728)>0&
 v_r(B)=v_r(j(E)-1728)/2&
 y^2=x^3+Ax&
 (x,y)\mapsto(-x,iy)&i
 \end{array}                                                   \tag{1}

$$
In the first row $B\in\mathbf Z_r^\times$, $r\equiv2\bmod3$; in the second $A\in\mathbf Z_r^\times$, $r\equiv3\bmod4$. In both rows $m$ is an integer at least one, by R294. Put

$$
 \tau_b=\frac1{r^{2(b-1)}(r^2-1)},\qquad
 \epsilon(a,m)=
 \begin{cases}
 m-a+r/(r^2-1),&a\le m,\\
 r^{2m-1}\tau_a,&a\ge m.
 \end{cases}                                                  \tag{2}

$$
The two formulas agree at $a=m$.

There is an inertia-equivariant group isomorphism

$$
                      F_a:\mathcal E[r^a]\longrightarrow
                                             \mathcal E_0[r^a]  \tag{3}

$$
such that every point of exact order $r^b$, $1\le b\le a$, has coordinate matching precision

$$
 v\bigl(T(F_aP)-T(P)\bigr)=
 \begin{cases}
 m-b+r/(r^2-1),&b\le m,\\
 r^{2m-1}\tau_b,&b\ge m,
 \end{cases}
 \qquad T=-x/y,\quad v(r)=1.                                  \tag{4}

$$
In particular the least precision is exactly $\epsilon(a,m)>0$. For $a\le m$ the matching is the unique one within distance $>\tau_1$; for $a>m$ this uniqueness is neither asserted nor needed.

The transported automorphism
$\gamma_a=F_a^{-1}\alpha F_a$ lies in the **actual original Cartan** modulo $r^a$. It is independent of the allowable choices in (3), after the geometric tangent orientation in (1) is fixed. Its complete torsion graph lies on the common geometric automorphism graph to normalized thickness $\epsilon(a,m)$. Moreover the special-fibre comparison is exact:

$$
 \boxed{\begin{array}{ll}
 \bar\gamma_a=\bar\alpha\text{ on }\bar{\mathcal E}[r^a],
                                      &a<m,\\[2mm]
 \bar\gamma_a-\bar\alpha\text{ has first nonzero degree }
                 r^{2m-1}\text{ in }T,&a\ge m.
 \end{array}}                                                \tag{5}

$$
The difference in the second line is the difference of group-scheme homomorphisms. Its kernel is the subgroup with parameter ideal $(T^{r^{2m-1}})$, equivalently the kernel of the $(2m-1)$-fold relative Frobenius on the common special curve, viewed inside its $r^a$-torsion. Thus the two actions agree on the entire special $r^{m-1}$-torsion and first differ on the special $r^m$-torsion. They have the same derivative on the special fibre at every level.

There is no bound $a\le m$ in this theorem. The exact formula for $a>m$ decays with the level, in accord with the full local normalizer on the good and quadratic-good branches proved in R1724. The conclusion identifies the first discrepancy between an original Cartan action and a **specified geometric CM action**. It supplies more information than a common Lie character.

## 1. The formal estimates, including the boundary $m=1$

Both models in (1) are good over an unramified coefficient ring after adjoining the indicated roots of unity. Denote their multiplication-by-$r$ series by $f,f_0$. They differ in one Weierstrass coefficient $C$, of valuation $m$, with $C=A$ in the cubic row and $C=B$ in the quartic row. Universal integral formal group laws give

$$
 f-f_0\in C T R[[T]],\qquad
 [r^b]_{\mathcal E}-[r^b]_{\mathcal E_0}\in C T R[[T]].

$$
The two corresponding Hasse expansions in R294, equations (294.34)–(294.35) and (294.39)–(294.40), have a unit coefficient on the term linear in $C$. Since $[r]$ modulo $r$ factors through relative Frobenius, the coefficient differences below degree $r$ are divisible by $rC$; the linear coefficient difference is zero. The degree-$r$ coefficient difference is $C$ times a unit, and all subsequent differences are divisible by $C$. It follows exactly that

$$
        v(f(z)-f_0(z))=m+r\,v(z)
                          \quad(0<v(z)\le\tau_1).            \tag{6}

$$
The inequalities proving that the degree-$r$ term is the unique minimum still hold when $m=1$.

The comparison is supersingular over an unramified ring, and $C\in rR$. Therefore all coefficients of $f$ and $f_0$ below degree $r^2$, other than the zero constant term, are divisible by $r$; the linear coefficient is $r$, and the degree-$r^2$ coefficient is a unit. The Newton polygon then gives, on both curves,

$$
 v(T(P))=\tau_b\quad(P\text{ of exact order }r^b),\qquad
 v(T(P)-T(Q))\le\tau_1\quad(P\ne Q).                         \tag{7}

$$
The inductive polygon for a preimage of a point of parameter depth $\tau_b$ has first segment from $(0,\tau_b)$ to $(r^2,0)$; this proves the claim at every depth.

Writing an invariant differential as $g(T)dT$, with $g$ an integral unit series, gives

$$
 [r^a]'(T)=r^a g(T)/g([r^a](T)).

$$
Weierstrass preparation and differentiation at any torsion root consequently give the exact distance sum

$$
       \sum_{Q\ne P}v(T(P)-T(Q))=a
                       \quad(P,Q\in\mathcal E[r^a]).        \tag{8}

$$
The same equality holds on the comparison.

For a CM parameter $q$ of exact order $r^b$, the error iteration from the sharp coefficient-prime theorem applies verbatim. Its first error has depth $m+r\tau_b>1$, including $m=1$. For an error of depth $d>1$, the invariant-differential formula and integral Taylor coefficients show that its propagation under $f$ has depth $d+1$. At the next step the newly introduced error is smaller, since

$$
                       1+r\tau_{j+1}-r\tau_j
                                  =1-r^{1-2j}>0.

$$
At the final step,

$$
                   v([r^b]_{\mathcal E}(q))=m+r\tau_1.

$$
Every subsequent multiplication by $r$ increases the depth by one. Thus for $b\le c$,

$$
                   v([r^c]_{\mathcal E}(q))
                         =m+(c-b)+r\tau_1.                 \tag{9}

$$
Here $c$ is an arbitrary positive integer. This formal calculation does not require an attained global normalizer at level $r^c$.

## 2. The unique matching through level $r^m$

Take $1\le c\le m$. The right side of (9) is greater than $c+\tau_1$, even at the boundary $c=b=m$, because $r\tau_1>\tau_1$. For a CM torsion parameter $q$, choose an $\mathcal E[r^c]$-root $z$ closest to it. If its depth $d=v(q-z)$ were at most $\tau_1$, each other distance would be $\min(d,v(z-z'))$, with equality also when the two valuations tie by maximality of $d$. Factoring the multiplication series and using (8) would give depth at most $c+\tau_1$, a contradiction. Hence this root is unique with distance $>\tau_1$, and (8)–(9) yield

$$
                         v(q-z)=m-b+r\tau_1.               \tag{10}

$$

Match the zero point to zero. Distinct CM torsion roots cannot match the same root by (7), so this is a bijection. The integral formal group laws are Lipschitz and differ by a series in
$C T_1T_2R[[T_1,T_2]]$. Thus the sum of two matched points stays within precision $>\tau_1$ of the corresponding CM sum. Uniqueness proves additivity. We obtain compatible group isomorphisms $F_c$, in the direction from $\mathcal E$ to $\mathcal E_0$, for all $c\le m$. Their restrictions agree by the same unique-proximity characterization.

These maps commute with inertia, in fact with all automorphisms fixing the two good models. The models in the present section are defined over $\mathbf Q_r$; in the quadratic-good case they are the models after removing the one common scalar twist. This proves (3)–(4) for $a\le m$.

## 3. Extending the actual isomorphism when $a>m$

Now suppose the original level $r^a$ is attained and $a>m$. The good-model inertia comparison proved in R2118 gives an isomorphism of the full inertia modules

$$
                   \mathcal E[r^a]\simeq\mathcal E_0[r^a].

$$
Both are the same Lubin–Tate character, up to the chosen unramified quadratic embedding, after the common quadratic twist has been removed. The reduction direction is fixed to agree with $F_m$.

The residual inertia contains a matrix with irreducible characteristic polynomial. Its centralizer modulo $r^m$ is the unramified quadratic Cartan algebra: use a cyclic basis $v,gv$, as in the proof of the preceding theorem. Since inertia contains that Cartan's units on this good branch, the automorphism group of the inertia module at level $r^m$ is exactly
$(\mathbf Z_{r^2}/r^m)^\times$. Hence the restriction of the chosen inertia isomorphism and $F_m$ differ by one of these units on the CM target. Lift this unit to
$(\mathbf Z_{r^2}/r^a)^\times$ and realize it by an element of the CM order modulo $r^a$. Composing on the target gives an inertia-equivariant isomorphism $F_a$ whose restriction to $r^m$-torsion is exactly $F_m$.

For each fixed $a$, this map is defined over a finite unramified extension $L/\mathbf Q_r$, because it is an inertia-invariant element of a finite set of generic torsion maps. Over its integer ring $R$, Raynaud's full faithfulness with ramification index one extends it, and its inverse, to finite flat group schemes. No assertion about an isomorphism of the whole elliptic curves is made.

All the $r^a$-torsion lies in the formal neighborhood of the identity. Write the pullback of the target parameter as a polynomial remainder $g_a(T)$ of degree less than $r^{2a}$ in

$$
       R[[T]]/([r^a]_{\mathcal E}(T))
              =R[T]/(P_a(T)),\qquad
              P_a(T)\bmod r=T^{r^{2a}}.

$$
Preservation of the identity gives $g_a(0)=0$. Because the base is unramified, each coefficient is either a unit or has valuation at least one.

At a primitive $r^m$-torsion point, the equality with $F_m$ and (10) give

$$
                        v(g_a(z)-z)=r\tau_1<1.             \tag{11}

$$
Thus $g_a(T)-T$ has a unit coefficient. Let $D$ be the least degree of such a coefficient. If $D\tau_m\ge1$, every term evaluated at $z$ would have depth at least one, contrary to (11). Otherwise the degree-$D$ term is the unique term of least valuation: all smaller degrees have coefficients divisible by $r$, and all larger degrees have strictly greater parameter valuation. Therefore

$$
                          D\tau_m=r\tau_1,\qquad
                          D=r^{2m-1}.                      \tag{12}

$$
In particular, on the common special group scheme,

$$
                 \bar g_a(T)=T+cT^{r^{2m-1}}+
                              O(T^{r^{2m-1}+1}),\qquad c\ne0.   \tag{13}

$$
This is a calculation on the whole finite-flat coordinate algebra. It has not been inferred from values at the reduced geometric points, all of which are zero.

For completeness the fact that $D$ is a power of $r$ also follows intrinsically. The group-scheme difference $\bar F_a-\operatorname{id}$ is a homomorphism of the common supersingular $r^a$-torsion. If its first nonzero parameter term has degree $D<r^{2a}$, comparison of the degree-$D$ homogeneous terms of its group law forces all intermediate binomial coefficients $\binom Di$ to vanish in characteristic $r$, hence $D$ is a power of $r$. The quotient relations begin in degree $r^{2a}>D$ and do not interfere with this calculation. Equation (12) identifies that power exactly.

At a point of exact order $r^b$ with $b\ge m$, $\tau_b\le\tau_m$, so the same unit degree-$D$ term is uniquely dominant. Equations (12)–(13) give

$$
                        v(g_a(T(P))-T(P))
                                      =r^{2m-1}\tau_b.     \tag{14}

$$
At $b\le m$, (10) applies by restriction. This proves every equality in (4), including their independence of the choice of extension above level $m$.

## 4. The actual Cartan action and its first special discrepancy

Define $\gamma_a=F_a^{-1}\alpha F_a$. It commutes with inertia, since $F_a$ is inertia-equivariant and the CM endomorphism $\alpha$ is defined over the unramified coefficient field. A nonscalar residual inertia matrix belongs to the actual Cartan at the attained level $r^a$. Its centralizer over $\mathbf Z/r^a$ is exactly that Cartan algebra, by the cyclic-basis proof. Hence $\gamma_a$ is in the actual original Cartan.

It has the same characteristic polynomial and determinant as $\alpha$: $x^2+x+1$, determinant one in the cubic row; $x^2+1$, determinant one in the quartic row. If two inertia-equivariant choices of $F_a$ are used, their ratio on the CM target is a Cartan unit and commutes with $\alpha$. Therefore the transported $\gamma_a$ does not change. The residual tangent orientation from (1) selects one of its two inverse possibilities.

For $a=m$, extend the map $F_m$ over an unramified finite base by Raynaud and apply the same polynomial-remainder argument (11)–(13) directly. Now suppose $a\ge m$. In the parameter $T=-x/y$ the geometric automorphism is exactly $T\mapsto\lambda T$, with $\lambda$ as in (1). Conjugating (13) yields

$$
 \bar\gamma_a(T)=\lambda T+
          c(\lambda-\lambda^{r^{2m-1}})T^{r^{2m-1}}
                    +O(T^{r^{2m-1}+1}).                    \tag{15}

$$
Since $r$ is inert in the indicated CM field, and $2m-1$ is odd,
$\lambda^{r^{2m-1}}=\lambda^r=\lambda^{-1}$. The coefficient
$c(\lambda-\lambda^{-1})$ is nonzero in characteristic $r>37$. Group subtraction of the geometric map has the same first degree and a nonzero coefficient: the divided difference of the formal group law has unit leading coefficient. Thus its kernel in the common special $r^a$-torsion has exactly the coordinate ideal
$(T^{r^{2m-1}})$. This is also the kernel of the indicated iterate of relative Frobenius. In particular the maps agree on $\bar{\mathcal E}[r^{m-1}]$ and disagree on $\bar{\mathcal E}[r^m]$.

If $a<m$, use the **local** map $F_m$ constructed in §2. Its construction needed no attained global level $r^m$. It is an inertia-equivariant generic group isomorphism and therefore extends over an unramified finite base by Raynaud. Applying the polynomial-remainder argument (11)–(13) to this map itself puts its first special difference in degree $r^{2m-1}$. Restrict to the special $r^a$-torsion. Its parameter algebra has relation $T^{r^{2a}}=0$, with $2a\le2m-2<2m-1$; hence this restriction is the identity. It follows that $\bar\gamma_a=\bar\alpha$ on that whole finite group. This proves (5) in all cases.

The group-scheme equality in the first line of (5) is strictly stronger than equality on special geometric points, which all vanish, or on their one-dimensional Lie spaces. The first nonzero difference at level $r^m$ is precisely what permits arbitrarily high **local** normalizer levels on this branch without the false inequality $a\le m$.

## 5. What the matching supplies to a determinant, and what it does not supply

For every $P\in\mathcal E[r^a]$, both $P$ and $\gamma_a P$ have the precision in (4) under $F_a$. Since $F_a\gamma_a=\alpha F_a$, it follows that their coordinates lie on the geometric $\alpha$-graph to thickness $\epsilon(a,m)$. This uses the common good models, which agree to thickness $m$, and
$0<\epsilon(a,m)<m$. In the range $a\ge m$, (15) also shows that the discrepancy on a primitive $r^a$-point has exactly this depth: the first unit term is dominant as in (14). In the range $a<m$, the lower bound in (4) suffices.

Thus the same local Smith estimate as in the full composite positive-contact proof applies to the **single original modulus $r^a$**. Its one actual Cartan inverse pair has trace $-1$ or zero and determinant one. If

$$
 d=2\left\lfloor\frac{r^a/\sqrt2-2}{2}\right\rfloor,\qquad
 G=(d-2)/4,

$$
the normalized contribution of this coefficient prime to its fixed graph determinant is at least

$$
                              G\,\epsilon(a,m)\log r.      \tag{16}

$$
The all-place normalized weights sum to one. The sections may collide in the special fibre; the graph-ideal Smith estimate does not require that they be finite étale.

For the cubic row there is a stronger simultaneous consumer. Keep the same original curve and the attained exponent $a$, and define

$$
 X_r=\sum_{\substack{q\nmid6r\\v_qJ>0\\3\nmid v_qJ}}
                                      v_qJ\log q .

$$
For $1\le c\le a$ put

$$
 \begin{split}
 d_c&=2\left\lfloor\frac{r^c/\sqrt2-2}{2}\right\rfloor,\qquad
 G_c=(d_c-2)/4,\\
 C_c&=H/12+C_0+\log(d_c+H+20),
       \qquad H=h(J).
 \end{split}

$$
The original Cartan and its two primitive cube roots reduce compatibly at all these attained sublevels. The maps in §§2–4 induce precisely that inverse pair at each sublevel: their choice independence makes this true even when a sublevel exceeds $m$. At a prime $q$ counted in $X_r$, the finite étale comparison from the full positive-contact theorem identifies the geometric order-three inertia with one of the two elements of this **same actual pair**. Thus, at a fixed $c$, all these $q$'s and the new coefficient-prime term use one fixed characteristic-zero graph minor; changing its representative just replaces the local geometric automorphism by its inverse. The normalized weights over every rational prime sum to one.

Consequently for every $1\le c\le a$,

$$
 \boxed{\displaystyle
       G_c\left(\frac{X_r}{3}+\epsilon(c,m)\log r\right)
                                                  \le C_c.}     \tag{17}

$$
The sum $X_r$ does not depend on $c$: the excluded rational primes are always exactly those dividing $6r$, not a changing collection of coefficients, and all its valuations come from the same $J$. Taking the finite minimum therefore gives the exact support constraint

$$
 \boxed{\displaystyle
 \frac{X_r}{3}\le
    \min_{1\le c\le a}
       \left\{\frac{C_c}{G_c}-\epsilon(c,m)\log r\right\}.}        \tag{18}

$$
A negative value on the right is itself a contradiction. The minors at different sublevels are allowed to have different sizes; within each sublevel there is only the one fixed minor just described. The highest level retains its strongest exterior cubic-mass restriction while the smaller levels retain their larger coefficient-prime contact. No independence of these inequalities or of fields is needed.

For a simple consequence of (17), choose $c_0=\min(a,m)$. For every fixed $\eta>0$ and all sufficiently large $r^{c_0}$, with an effective absolute threshold depending only on $\eta$,

$$
 \boxed{\displaystyle
     H\ge\left(\frac3{\sqrt2}-\eta\right)
                                  r^{c_0-1}\log r.}             \tag{19}

$$
Indeed $\epsilon(c_0,m)\ge r/(r^2-1)$, so (17) implies the exact lower bound

$$
 H\ge 12G_{c_0}\frac r{r^2-1}\log r
                  -12C_0-12\log(d_{c_0}+H+20).

$$
If $c_0=1$, use instead the elementary $H\ge v_r(J)\log r=3m\log r$, which already exceeds (19). If $c_0\ge2$ and $H\ge r^{2c_0}$, (19) is immediate for large $r^{c_0}$. Otherwise its logarithmic error is $O(c_0\log r)$, and
$c_0/r^{c_0-1}\to0$ uniformly as $r^{c_0}\to\infty$ with $r>37,c_0\ge2$. Finally
$G_{c_0}=r^{c_0}/(4\sqrt2)+O(1)$ and
$r^{c_0+1}/(r^2-1)\ge r^{c_0-1}$.
This proves (19) with its stated uniformity. The finite minimum (18) is retained as the stronger statement; it also retains the excess $m-c$ and the original exterior contact mass.

There is no need to identify a universally best sublevel after integer rounding. Ignoring only that rounding, $r^c\epsilon(c,m)$ increases through $c=m-1$ when $m\ge2$, and its ratio on the last step to $c=m$ is
$r^2/(r^2+r-1)<1$; beyond $m$ it decreases by a factor $r$ at each step. Actual $G_c$ rounding can alter a small-level comparison. Formula (18) uses the exact finite list and is unaffected by this issue.

For a product of other original prime-power factors, their finite étale specialization identifies a geometric CM action, but in the present good or quadratic-good situation there is no nontrivial cubic or quartic inertia to put that action automatically in their original Cartans or normalizers. Consequently the single-factor calculation here must not be appended to the whole-product determinant without that additional actual identification. The nonintegral cubic-depth theorem supplies that identification by its genuine three-part of descent; it is absent here. This is the remaining whole-product consumer, not a tacit premise.

In particular local normalizer existence, geometric-CM identification of a special finite group, and containment of a list of marked sections in a truncated geometric graph are three different assertions in this setting. Equations (4)–(5) specify exactly the latter two for the actual own-prime group while allowing the first at arbitrarily high local level.

## Dependencies and prior comparisons

1. [R294, §§5–6](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) proves both Hasse expansions, $m\ge1$, the local inertness congruences and the good models at $\delta=0,6$.
2. [The sharp coefficient-prime theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), §§1–2 and 5, gives the exact-error and closest-root method. Here the boundary $m=1$, the integral case $a=m$, and the extension across $a>m$ have all been verified in §§1–3, rather than importing its nonintegral-depth necessity.
3. [R2118](R2118-full-depth-inertia-and-principal-ideals.md), equation (1) with its complete finite-flat proof, gives equality of the two full inertia characters at an attained layer. Raynaud's published full faithfulness, *Schémas en groupes de type $(p,\ldots,p)$*, BSMF **102** (1974), Corollaire 3.3.6(1), extends the resulting maps over the unramified good base. For a full statement for finite groups of arbitrary $r$-power order over the unramified base used here, see also [*Finite Group Schemes over Bases with Low Ramification*, Corollary 1.6 and Lemma 4.1](https://doi.org/10.1023/A:1001788509055). The isomorphism is adjusted at the finite layer using the surjection of unramified Cartan unit groups; no compatibility of arbitrarily chosen infinite lifts is assumed.
4. [R1724, §§3–4](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) already proves the full local normalizer on the good and quadratic-good branches. Nothing here contradicts it: for $a>m$ the geometric contact becomes $r^{2m-1}\tau_a$, and the geometric automorphism is already different from the original Cartan action on the special $r^m$-torsion.
5. [The original single-prime CM contact theorem, §4](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md) required $u>2a$ and obtained thickness $u-a$. The exact special finite-flat transition at $2m-1$, and the positive matching at every higher layer in (2), are not consequences of that coarse Hensel range. The other potential overlap checked was the conjugate-CM-invariant separation theorem; its quaternion centralizer concerns different global CM curves and a bounded-degree isogeny, rather than the special finite-flat action of this same original curve.

All maps in (3) and (5) are genuine finite group-scheme maps after the stated extension, and every Cartan in the conclusion is the one from the original representation. This result leaves the absolute exceptional-prime bound open.
