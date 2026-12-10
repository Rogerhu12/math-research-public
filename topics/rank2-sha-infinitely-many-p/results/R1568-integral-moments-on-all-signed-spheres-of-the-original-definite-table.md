# R1568 — Integral moments on all signed spheres of the original definite table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md)。以下保留全部证明正文。

# An integral quadratic moment on every even sphere of the original definite table

Let $E_T:y^2=x^3+225$, $E_R:y^2=x^3+5625$, $K=\mathbf Q(\sqrt{-3})$ and $B=K+jK$ with $j^2=-1$ and $ja=\bar a j$. Let $p$ be a sufficiently large good prime inert in $K$. The series $F=D_{225}/D_{5625}$ from [the integral angular graph](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) satisfies $(F)=(Y\Delta_p)$, and the complete usual primary group of $E_T$ is finite exactly when $\Delta_p(0)\ne0$. We use $X=1+Y$ and write $\iota X=X^{-1}$. The same generator of the anticyclotomic Galois group is used on both curves. Simultaneous reversal preserves every ideal below.

There is a rational integer $a_{p,m}$ obtained from the radius-$2m$ sphere of the **single** fixed integral table for $E_T$. The tests need no division by any auxiliary algebraic central value or its norm. For each $m\ge1$ one has
$$
 a_{p,m}=(-1)^{m-1}p^{1-m}
             \sum_{k=1}^{(p^{2m-1}-1)/2} k^2 h_m(k)\ \in\ \mathbf Z.
                                                                    \tag{1}
$$
Here $h_m(k)$ is the sum on the specified tame orbit divided by six. For all retained $p$,
$$
 \Sha(E_T/\mathbf Q)[p^\infty]\text{ is infinite}
 \quad\Longleftrightarrow\quad
 p^{2m-1}\ \bigm|\ 
       \sum_{k=1}^{(p^{2m-1}-1)/2} k^2 h_m(k)
                 \quad\text{for every }m\ge1.                         \tag{2}
$$
The fixed 182 signed coordinates used for all these $h_m$ are given by the [integral table certificate](../notes/2026-12-10-gaussian-reflections-of-the-original-first-wild-rows-and-the-integral-comparison-at-thirteen.md). Its Gaussian center computation is a separate test. Formula (2) includes every noncentral wild coordinate and uses the symmetric choice of its integer representative.

## Two toric vectors and one common centering

Write $\pi_i$ for the definite transfer of $\operatorname{AI}_{K/\mathbf Q}\bar\psi_i$, the weight-two representation of $E_i$, for $i=T,R$. Use the trivial torus character on both. In the local distinction criterion the two factors on base change are dual in unitary normalization, so the division places are the places at which $\eta_{K_v/\mathbf Q_v}(-1)=-1$, namely three and infinity. This is also [Burungale–He–Kobayashi–Ota, Lemma 3.2](https://arxiv.org/pdf/2408.13932). At $2,3,5$ take the line invariant by $K_v^\times/\mathbf Q_v^\times$. These groups are compact and the lines exist and have dimension one by local distinction. At three this includes the torus uniformizer $\delta=\sqrt{-3}$. At every other finite place take the spherical vector and at infinity the weight-zero vector. These are globally defined weight-two class functions $f_i$, up to fixed scalars. They can be normalized over $\mathbf Q$: the definite class model, its Hecke operators, the rational eigenvalues and the trivial toric equations are rational, and multiplicity one gives the prescribed line in a finite rational class space. Clear the denominators once. We use the integral primitive table of the certificate for $f_T$. In the rank-zero reference one could equivalently use any nonzero fixed algebraic integral normalization and exclude its finitely many exceptional primes.

The original root values are $f_T(1)=0$ and $f_R(1)\ne0$. Indeed the global toric period at conductor one is the root value times a fixed positive volume since $h_K=1$ and all the compact torus conditions are retained. Its Waldspurger square is a nonzero constant times $L(E_i,1)^2$: the chosen vector spans the full nonzero local invariant line at every bad place, the good spherical local integral is nonzero and the archimedean representation is trivial. The two central values are the original zero and the previously certified nonzero reference. The old action of $j$ has product sign $+1$ in each case: for the target use [the rotary calculation](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md); for the reference rational conjugation preserves the nonzero period. At good places and at infinity $j$ fixes the test.

The inert torus acts simply transitively on each sphere of positive radius $n$, with group $U_n=(\mathcal O_K/p^n)^\times/(\mathbf Z/p^n)^\times$. Its tame part has order $p+1$ and its pro-$p$ quotient has order $p^{n-1}$. Choose a compatible ray and the generator giving $X$. Initially $j$ acts on its wild coordinate by $k\mapsto b-k$ for a single $b\in\mathbf Z_p$, by compatibility of the vertices and inversion on the torus. Take the compatible center $b/2$ as the origin. This works also when no individual tame vertex is fixed. For radius $n$, sum each of $f_i$ over all $p+1$ tame vertices with prescribed centered coordinate $k$, and divide by six. These are integers: the rational elements $\omega,\delta$ give a free subgroup of order six on the tame parameter, preserve the full old test, and act at the other good places in the spherical compact up to rational centers. The usual ring-class quotient already divides by the three projective global units; our sum has the further common factor $1/2$ from $\delta$. This normalization applies on every sphere and to both curves. Denote the rows at $n=2m$ by $h_{i,m}(k)$, writing $h_m=h_{T,m}$. The sign of $j$ gives $h_{i,m}(k)=h_{i,m}(-k)$.

## Signed integral division and its augmentation

Set $N_m=p^{2m-1}$, $L_m=(N_m-1)/2$, and use Laurent polynomials
$$
 P_{i,m}(X)=\sum_{k=-L_m}^{L_m}h_{i,m}(k)X^k,\qquad
 \phi_j(X)=\sum_{a=-(p-1)/2}^{(p-1)/2}X^{a p^{j-1}},
 \qquad C_m(X)=\prod_{j=1}^{m-1}\phi_{2j}(X).
$$
In particular $\phi_j$ differs from $\Phi_{p^j}$ by a Laurent monomial and $\phi_j(1)=p$. The polynomials $P_{i,m}$ are invariant under $X\mapsto X^{-1}$. If $m\ge2$ the standard sphere recurrence gives
$$
 P_{i,m}(X)\equiv-\phi_{2m-2}(X)P_{i,m-1}(X)
                          \pmod{X^{p^{2m-2}}-1}.                       \tag{3}
$$
Indeed each vertex on radius $2m-1$ has $p$ outward children and one inward neighbor. The sum of the children is minus the value at its parent, since $a_p(E_i)=0$. When projected to the wild group each vertex at radius $2m-2$ occurs in the $p$ lifts represented by $\phi_{2m-2}$. The compatible centering and the division by six are preserved. Formula (3) is the raw distribution used in Proposition 4.7 of the cited paper.

At every primitive $p^{2a}$-th root with $1\le a<m$, (3) and induction give $P_{i,m}=0$. The monic irreducible cyclotomic factors are distinct and their product divides $P_{i,m}$ in $\mathbf Z[X,X^{-1}]$ by Gauss' lemma. Thus $C_m$ divides there as well. Put $S=X+X^{-1}-2$. Reciprocity of numerator and denominator gives an **integral polynomial**
$$
 U_{i,m}(S)=(-1)^{m-1}\,P_{i,m}(X)/C_m(X)\ \in\ \mathbf Z[S].          \tag{4}
$$
Here $\mathbf Z[X,X^{-1}]^\iota=\mathbf Z[S]$, by the recursion on $X^k+X^{-k}$. Formula (3) at $1$ and at every primitive $p^{2a-1}$-th root with $1\le a<m$ gives $U_{i,m}=U_{i,m-1}$ at the associated $S$-values. The newly divided $\phi_{2m-2}$ has value $p$ at these points and the minus signs cancel. Each real polynomial $\phi_{2a-1}(X)=c_{2a-1}(S)$ is monic of degree $\varphi(p^{2a-1})/2$ and has $c_{2a-1}(0)=p$. It has as simple roots precisely the distinct values $\zeta+\zeta^{-1}-2$ for $\zeta$ primitive of that order. It follows integrally that
$$
 S\prod_{a=1}^{m-1}c_{2a-1}(S)\ \mid\ U_{i,m}(S)-U_{i,m-1}(S).
$$
Each factor on the left belongs to $(p,S)$. The sequence converges to $\Theta_i(S)\in\mathbf Z_p[[S]]$. For fixed $m$, its difference from $U_{i,m}$ belongs to the closed ideal generated by $S\prod_{a=1}^{m}c_{2a-1}(S)$. These are the signed distributions of conductor of **even** exponent, corresponding to the negative quaternionic branch in BHKO Theorem 4.9(b), in the common symmetric monomial and initial-sign convention (4).

The total at radius two is the action of the cyclic sphere operator $T_p^2-(p+1)$; hence $\Theta_i(0)=-(p+1)f_i(1)/6$. In particular the reference is a unit for all sufficiently large $p$. This computes its augmentation from the actual sphere, including its sign, without extending a primitive interpolation formula to the trivial character. It agrees up to the common sign and Haar factor with BHKO Remark 4.10(i).

Since $\Theta_T(0)=U_{T,m}(0)=0$, the difference of their $S$-linear coefficients belongs to $p^m\mathbf Z_p$. The identity $\left.(X^k+X^{-k}-2)/S\right|_{S=0}=k^2$ and $C_m(1)=p^{m-1}$ show that the coefficient of $S$ in $U_{T,m}$ is exactly (1). In particular the power of $p$ displayed in its denominator cancels in $\mathbf Z$ on each individual sphere, and
$$
              a_{p,m}\equiv a_p^*:= [S]\Theta_T(S)\pmod {p^m}.
                                                                        \tag{5}
$$

## Comparing the two complete distributions to the original usual group

We explain why $a_p^*$ measures the original derivative. At a character $\xi$ of exact order $p^{2m-1}$, write $\xi(X)=\alpha$. Before any signed division, the two toric sums are the periods of the actual unramified spherical translates at local conductor $p^{2m}$. This follows by the same class-number-one unfolding with compact-unit representatives. The primitivity kills the inward term of a stabilization, should one use stabilized vectors. Waldspurger factorizes each square into its Rankin central value and local factors. In both rows the study representation is the same unramified principal series: $a_p=0$ and the central character is trivial. Thus the entire primitive local test factor agrees, as do the class index, choice of center, $(p+1)$-part and signed factor $C_m(\alpha)$. At every old inert place an unramified anticyclotomic $\xi$ is trivial on the full torus. At the ramified place three its value on $\delta$ has square one and $p$-power order, hence is also one. At infinity it is trivial. The only primes in the two tame conductors are $2,3,5$, with no split bad prime where varying unramified phases could occur. At the good unramified places the normalized spherical factors give the primitive Hecke Euler factors. Equivalently these are the factors in BHKO Proposition 4.3 and Theorem 4.9(b); restoring a removed bad Euler factor uses the actual two CM local characters, which are ramified at the old conductor, and no study Euler factor is present at primitive conductor. All remaining local factors and period normalizations in the two rows are fixed nonzero constants.

Specifically, since $\bar\psi_i^c=\psi_i$ and $\xi^c=\xi^{-1}$, the Rankin central value factors as $L(1,\bar\psi_i\xi)L(1,\bar\psi_i\xi^{-1})$. In the normalized ratio of the two squares the resulting expression is a constant times
$$
 \frac{L(1,\bar\psi_T\xi)L(1,\bar\psi_T\xi^{-1})}
      {L(1,\bar\psi_R\xi)L(1,\bar\psi_R\xi^{-1})}.
$$
The reference factors are nonzero by its signed Rubin unit and the primitive interpolation. Use Rubin's formula (1.5) in BHKO for the two curves, or the local comparison immediately preceding (9) in [the original wild evaluation](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). Over $\mathbf Q_p$ the change of curve uses a cube root of $5$, a unit which exists because $p$ is inert in $K$ and cubing is bijective on $\mathbf F_p^\times$. The resulting isomorphism transports the marked local Tate modules; the invariant differentials differ by a unit. Compatible integral signed generators then differ at most by a single Iwasawa unit. Thus the two generalized Gauss factors at a **given** $\xi$ cancel across curves, and the same holds separately at $\xi^{-1}$. This argument does not identify an individual Gauss factor with a cyclotomic product. The Betti period ratio is algebraic by the fixed sextic change of coordinate. Alternatively the algebraicity of the fixed ratio of period constants follows by evaluating the remaining algebraic period ratios at one common nonzero primitive character, available at high level by the nonzero bounded original and reference series. We exclude the prime divisors of the fixed nonzero algebraic constants. The local differential factors are units throughout.

In a finite unramified coefficient extension large enough for the fixed data, we obtain a unit $u_p(Y)$ with the identity
$$
 \Theta_T(S)^2 =
 u_p(Y)\,\Theta_R(S)^2
 \frac{\mathscr L_{225}(Y)\mathscr L_{225}(\iota Y)}
      {\mathscr L_{5625}(Y)\mathscr L_{5625}(\iota Y)},\qquad
 S=\frac{Y^2}{1+Y},\quad \iota Y=(1+Y)^{-1}-1 .                      \tag{6}
$$
Indeed the equality holds at every primitive root on the indicated infinite branch, for one bounded unit coming from the transported signed generators and the fixed normalization. All the involved series are bounded, the reference is a unit, and Weierstrass preparation gives (6). This is a comparison **of two different CM representations**; the individual factorization proposed in BHKO (1.12) is not needed.

The original integral comparison gives $(\mathscr L_{225})=(F^2)$ and $\mathscr L_{5625}$ is a unit. The coefficient power-series ring is factorial, so (6) gives
$$
      (\Theta_T(S))=(F(Y)F(\iota Y)),\qquad
      \left|[S]\Theta_T(S)\right|_p=\left|F'(0)\right|_p^2 .           \tag{7}
$$
The second equality follows from the first because $\Theta_T(0)=F(0)=0$ and $S=Y^2/(1+Y)$. No analytic square root or value-by-value sign has been selected. The positive order of $F$ and the original comparison with the whole usual primary group now give (2) from (5). In particular a single failure of the displayed divisibility, at any depth, suffices even when $F'(0)$ is a nonunit. At the first layer the second moment can vanish modulo $p$ without settling the condition at every subsequent depth. Controlling these simultaneous integer divisibilities for infinitely many varying study primes remains necessary.

## 补证：Order comparison at every good inert prime and three complete first spheres

完整补证原稿见 [来源笔记](../notes/2026-12-10-an-all-prime-order-comparison-and-three-complete-first-wild-spheres.md)。以下保留全部证明正文。

# An all-prime order comparison and the complete first wild rows at 17, 29 and 41

Let $E_T:y^2=x^3+225$, $E_R:y^2=x^3+5625$ and $K=\mathbf Q(\sqrt{-3})$. Use the primitive integer-valued definite table $W$ for $E_T$ with $W(2,3)=2$. There is a characteristic-zero comparison valid at **every inert prime $p>5$**, including primes dividing an old normalization. Write $Y=\gamma-1$ for a generator of the wild anticyclotomic group and $S=Y^2/(1+Y)$. With the two signed distributions of [the all-sphere quadratic moment](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), one has
$$
 \operatorname{ord}_{Y=0}\Theta_T(S(Y))
       =\operatorname{ord}_{Y=0}\mathscr L_{225}(Y).                 \tag{1}
$$
In particular the $17$-, $29$- and $41$-primary subgroups of the usual Tate–Shafarevich group of $E_T/\mathbf Q$ are all finite. The proof also gives a test for finiteness at any depth for the other inert $p>5$.

## The order over the characteristic-zero local ring

First, the integral polynomial construction of the all-sphere note, through its (5), uses only the tree, the two rational old vectors, $p>5$ and the common centering. It applies at every prime under consideration. Its constant terms are
$$
 \Theta_i(0)=-(p+1)f_i(1)/6,\qquad f_T(1)=0,\qquad f_R(1)\ne0 .
$$
The nonzero root for the reference follows from its positive complex central value, with all the local trivial toric lines retained.

To compare at the same $p$, use the two primitive interpolation formulas as in (6) of the all-sphere note, this time cross-multiplied. Over a finite coefficient field at $p$, they give
$$
 \Theta_T(S(Y))^2\,\mathscr L_R(Y)\mathscr L_R(\iota Y)
   =c_p u_p(Y)\Theta_R(S(Y))^2\,
                  \mathscr L_T(Y)\mathscr L_T(\iota Y),             \tag{2}
$$
where $\iota Y=(1+Y)^{-1}-1$, $c_p$ is a nonzero scalar and $u_p$ is a bounded unit with inverse bounded after scaling. Here is why the old exclusions for an *integral* period ratio can be discarded in this equation. Both curves have good reduction and CM character unramified at $p$. Their local representations at $p$ have the same unramified parameters with trace zero. The isomorphism of the curves scales their invariant differentials by a unit: $5625/225=25$ and $5$ has a cube root in $\mathbf Q_p^\times$, since $p\equiv2\bmod3$. Use it to transport the marked local Lubin–Tate module, its Tate generator and the signed local generator from one row to the other. Any remaining change of the signed basis is by a unit of the Iwasawa algebra, including the inverse-character copy. At exact order $p^{2m-1}$ the two Coates–Wiles factors therefore cancel in pairs after cross multiplication. On the definite side the study-place matrix coefficient, signed cyclotomic factors, torus indices and generator convention agree at that level. Each old nonsplit place sees a trivial character: at three its value on the ramified uniformizer has order dividing both $2$ and $p^{2m-1}$. The old local pairings and Betti period ratios are fixed nonzero factors. A fixed algebraic factor may have nonzero $p$-valuation and still has $Y$-order zero. The compatibility of normalized CM $L$-values follows either from algebraicity of CM periods in the normalized ratios or by evaluating the constant period ratio at a common nonzero high character; each representation has nonzero values at sufficiently deep characters of this parity. Thus the primitive equalities hold at all the characters of this parity, including the ones where either numerator vanishes. Clear the finitely many scalar denominators for this fixed $p$. Uniqueness for bounded series at infinitely many finite characters then gives (2). This comparison uses the quotient across the two CM curves and the individual formulas of [Burungale–He–Kobayashi–Ota, Theorems 4.9(b) and 4.14](https://arxiv.org/pdf/2408.13932).

For the Selmer step one works at the augmentation in the characteristic-zero DVR $K_p[[Y]]$. The assumptions in [Agboola–Howard, Introduction, Proposition 3.4 and Theorems 3.6, 4.2, 4.3](https://arxiv.org/pdf/math/0401124) are a rational CM elliptic curve with maximal order and a good inert $p>3$ in the present setting. The signed local direct sum is the theorem of [Burungale–Kobayashi–Ota](https://annals.math.princeton.edu/2021/194-3/p08). In particular (S1) and (S2) in [the signed Bockstein comparison](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md) apply here without requiring the angular graph or its normalizations. The specialization of the minus complex gives the ordinary Bloch–Kato finite condition at $p$. Away from $p$ the characteristic-zero local fiber is acyclic. The dimension of the usual Selmer group over $K$ with $K_p$ coefficients is at most the $Y$-order of the signed Rubin series. For a zero Selmer space its order is zero, since there are then no nonunit elementary divisors in that DVR.

Apply this last assertion to $E_R$. The analytic rank-zero theorem gives finite usual primary groups and rank zero over $\mathbf Q$ from $L(E_R,1)\ne0$. The second summand upon quadratic base change is the $-3$ twist, rationally $3$-isogenous to $E_R$. Thus its usual $K_p$-linear Selmer group over $K$ vanishes. In (2) both reference factors now have order zero. The substitution $\iota$ preserves order, so division of the two equal orders by two gives (1). In particular $[S]\Theta_T\ne0$ gives $\operatorname{ord}_Y\mathscr L_T=2$. Its usual Selmer dimension over $K_p$ is already at least two from the independent rational points. Equality implies finite usual primary group by the Kummer sequence. Conversely, in the finite case the full signed Mordell–Weil height is nondegenerate by the signed Bockstein proof (S2)–(S4); the height argument there assumes only good inert $p>5$. This gives order two. Consequently, for every such $p$, the whole usual primary group is finite exactly when for **some** $m\ge1$,
$$
 p^{2m-1}\nmid \sum_{k=1}^{(p^{2m-1}-1)/2} k^2 h_m(k).             \tag{3}
$$
No assertion about the integral order of the primary group is used in this implication.

## Reading all of the first wild row

The [Actions certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48457710550) ran [the exact table script](../scripts/verify_original_225_gaussian_axis_parity.py) at commit <code>3392d4ad6e1b4574018f18414c197accd8354a1f</code>, job <code>148849919951</code>. It first re-isolated the rational Hecke line, scaled it to be primitive and checked its integer eigenvalue equations on the 182 old coordinates. The three primes are $1\bmod4$, so choose $c\in\mathbf Z/p^2$ with $c^2=-1$. In the local model on $\mathcal O_K/p^2$, $a+jb$ acts by $z\mapsto az+c\,\overline{bz}$. Enumerate all $a,b\in\mathcal O_K$ with $N a+N b=p^2$ except those for which both coordinates are divisible by $p$. Their images modulo $p^2$ are free cyclic lines: at least one of the columns at $1,\omega$ is a unit modulo $p$, and the determinant vanishes modulo $p^2$. The script checked that all $p(p+1)$ lines occur exactly twelve times and that all twelve representatives give the same old weight.

For a unit generator $z$ of such a line, take the $\omega$ coefficient of $(z^{p^2-1}-1)/p$ modulo $p$. This kills rational scalars and the tame subgroup and gives an isomorphism from the remaining wild group to $\mathbf F_p^+$. Indeed on $1+p(a+b\omega)$ the map is $b\mapsto-b$. Conjugation reverses the coordinate. The scalar $c$ has no wild coordinate, so $j$ gives the centered inversion. Each $k$ occurred exactly $p+1$ times in the distinct-line list. The sum of the old weights for each $k$ is divided by six as in the all-sphere construction. All these divisions, the total zero and the equality $h_1(k)=h_1(-k)$ were checked over the integers. The half rows in increasing $k=0,\ldots,(p-1)/2$ are

| $p$ | $h_1(k)$ | $\sum_{k>0}k^2h_1(k)\bmod p$ |
|---:|---|---:|
| 17 | $-2,-1,1,3,0,-2,-4,0,4$ | 7 |
| 29 | $4,4,-4,0,-1,0,2,1,3,-5,1,-2,0,-2,1$ | 2 |
| 41 | $4,3,-2,-2,3,-2,-1,-3,-2,-1,-3,-6,0,-2,3,-1,-1,5,1,5,4$ | 15 |

The integer symmetry forces even central rows. Each of these three full circles nevertheless contains odd noncentral rows, and in all three cases the actual quadratic moment already detects (3) at $m=1$. A different generator scales its reduction by a square in $\mathbf F_p^\times$. These finite witnesses provide neither a uniform source of noncentral oddness nor nonvanishing of the quadratic moment at infinitely many study primes.
