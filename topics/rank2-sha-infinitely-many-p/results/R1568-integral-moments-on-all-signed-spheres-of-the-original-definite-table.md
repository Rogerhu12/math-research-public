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


## 补证：The all-depth old matrix alphabet and the integral first moment of the single original coordinate

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md)。以下保留全部证明正文。

# The bounded old matrix alphabet at all depths and the first integral moment of the single original theta coordinate

Let $C,B$ be the two rigidified sections of $L=\mathcal O(90[O])$ on the coordinate curve $E_1$ for the arithmetic curve $E_{225}$. Keep the place $p$ good, inert and outside the fixed old exclusions. Put $d=90$, $\Lambda=\mathcal O_K$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $r=p+1$, and $g=(1+p\delta)/(1-p\delta)$. The norms, area form and unitary complex lattice coordinates are those of [the first graph descent](../notes/2026-12-10-descent-of-all-first-layer-weil-graphs-to-the-fixed-old-theta-lattice-and-their-marked-depth-two-kernels.md). Let $C_R=D_R$ denote the integral angular coordinate for a tame-averaged section $R$ as in [the complete signed spectrum](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md); below we write $D_R$ only. The original series is $F=D_C/D_B$, with $F(0)=0$, $D_B(0)=r$. Its nonzero derivative is equivalent to finiteness of the complete usual primary group at this prime.

We produce integral elements in actual cyclic group rings at every odd depth. Their individual coefficients belong to the sum of $r$ copies of one finite set of algebraic numbers depending only on the fixed sections. Signed division gives the single original coordinate times an integral unit. In particular its derivative can be read by sums of the ordinary integer labels of the cyclic group against those actual bounded rows.

## The complete rows

Take $h\ge1$, $N=p^h$, and $e=2h-1$. Fix a Teichmüller element $\theta_0$ of norm $-1$ in the unramified local quadratic extension. Put $\theta_{\epsilon,j}=\theta_0\epsilon g^j\bmod N^2$, with $\epsilon\in\mu_r$ and $j\in\mathbf Z/p^e$. For fixed sections $R,S$ of the old line define
$$
 b_h^{R,S}(j)=\frac1N\sum_{\epsilon\in\mu_r}
                    \sum_{x\in\Lambda/N}
               R(x/N)\,S(\theta_{\epsilon,j}x/N).                    \tag{1}
$$
These are the unitary coefficients in the straight rigid frames, including the origin. Take an integral lift of $x$ and use the same lift for the two coordinates. Replacing $x$ by $x+N l$ gives total fiber multiplier $e_N(\frac d2(1+N\theta_{\epsilon,j})[l,x])=1$, where $N\theta_{\epsilon,j}$ in this multiplier denotes the field norm of the slope. Changing the slope by $N^2$ also leaves the coefficient unchanged. We use $N_K$ below for the field norm when necessary. The expression is independent of the Teichmüller choice of $\theta_0$ since the other choices differ by $\mu_r$.

Here is the true old evaluation of each summand of the outer sum. For $\vartheta=\theta_{\epsilon,j}$ choose $a,b\in\Lambda$ with $N_Ka+N_Kb=N$ and $b/a=\vartheta\bmod N$. To see existence including primitivity, take the lattice $b=\vartheta a\bmod N$. Its covolume is $3N^2/4$. The open four-dimensional ball of squared radius $2N$ gives a nonzero vector of squared norm $N$ by Minkowski and the congruence. Its perpendicular $(-\bar b,\bar a)$ also belongs to the lattice. The two vectors form a $\Lambda$-basis because the determinant is $N$, of absolute norm $N^2$, the index of the lattice. Hence $a,b$ are units at $p$: if either were divisible by $p$ both basis vectors would have this property, whereas $(1,\vartheta)$ lifts to a lattice vector. Write $M$ for the matrix with these two basis columns.

Put $k=(\vartheta a-b)/N\bmod N$ and $u=\frac d2[k,b]$. With the true rigidification of $M^*$, replacing the second lift $\vartheta a t$ by $bt$ contributes $e_N(u N_K t)$ from $S(bt/N)$ to $S(\vartheta at/N)$. On degree $dN$ let
$$
 W_{u,N}=N^{-1}\sum_{t\in\Lambda/N}e_N(uN_Kt)G_{t/N}.
$$
Exactly as in the first-layer proof this operator conjugates $G_{t/N}$ to $G_{\eta t/N}$ without an extra character, where $\eta=(u-d/(2\delta))/(u+d/(2\delta))\bmod N$. The denominator and $1-\eta$ are units. The same coefficient orthogonality proves unitarity over this finite ring: a nonzero $v\bmod N$ gives a nontrivial additive character on the entire ring because $u-d/(2\delta)$ is a unit and the trace pairing is perfect.

Choose $M'$ of determinant $N$ with $\ker M'=\operatorname{diag}(\eta,1)\ker M\bmod N$ by the same lattice argument. The kernels are complementary free lines modulo $N$ because they are transverse after reduction modulo $p$. The two-invariant-space proof, with projections onto the actual rigidified lifts, now gives
$$
 \frac1N\sum_{x\bmod N}R(x/N)S(\vartheta x/N)
       =[U_Q(R\otimes S)](O,O),\qquad
 U_Q=N(M'^*)^{\rm adj}M^*,\qquad Q=M'M^\dagger.                    \tag{2}
$$
Indeed the two image spaces have dimension $d^2$ by translation orthogonality; the zero-label coefficient $1/N$ compares $(W_{u,N}\otimes1)M^*$ with $N$ times projection to the other invariant space exactly. The matrices use the original Hermitian metrics with Haar probability. The matrix $Q$ has determinant $N^2$, is primitive at $p$ and has kernel of slope $\vartheta\bmod N^2$. For the last assertion $M^\dagger(1,\vartheta)/N$ has coordinates $((1+N_K b\, k/b)/a,k)$ modulo $N$. Its slope divided by $-b/\bar a$ equals $x_0/(x_0-1)$ for $x_0=N_K a\,k/b$. From $N_K\vartheta=-1\bmod N^2$ and $N_Ka+N_Kb=N$ one gets $\operatorname{Tr}(k/b)=1/N_Ka\bmod N$, whence $x_0=1/2+\delta u/d$. The slope ratio is therefore $\eta^{-1}$. Primitivity follows from transversality of $\ker M'$ to $\operatorname{im}M^\dagger$ modulo $p$. The determinant gives the full kernel once the indicated primitive vector belongs to it.

## Why the same fixed integral group works at every depth

The first-layer argument for integrality of $p^{-1}$ times a theta sum does not justify division by $p^h$ from one reduction. Instead we factor the exact isometry (2). Write $\Gamma=\Lambda^2$. For a rational unitary matrix $g_0$, let $D(g_0)=[\Gamma:\Gamma\cap g_0^{-1}\Gamma]$. Its normalized isogeny correspondence, on an old section $v$ in the unitary frame, has the formula
$$
 (\mathcal T_{g_0}v)(z)=D(g_0)^{-1/2}
      \sum_{\ell\bmod\Gamma\cap g_0^{-1}\Gamma}
       e^{-\pi i d[\ell,z]}\,v(g_0(z+\ell)),                       \tag{3}
$$
where $\ell$ runs in $\Gamma$ and the two area forms are added. The evenness of $d$ makes (3) independent of representatives. For (2) take $g_0=MM'^{-1}=(Q/N)^{-1}$. The lattice $M'\Gamma$ is inside the intersection in (3); the index of each is $N^2$ by the elementary divisors of the primitive matrix $Q$. Thus they agree. Averaging the pullback over the $N^2$ preimages of $M'$ gives its metric adjoint, with the displayed fiber multipliers. Consequently $\mathcal T_{g_0}=U_Q$ including its positive real normalization.

The correspondences multiply without a scalar when their indices multiply. Indeed for two successive pullbacks the subgroup
$$
 \Gamma\cap g_2^{-1}\Gamma\cap(g_1g_2)^{-1}\Gamma
$$
has index at most $D(g_2)D(g_1)$ and is contained in $\Gamma\cap(g_1g_2)^{-1}\Gamma$. If $D(g_1g_2)=D(g_1)D(g_2)$ both bounds are equalities. In particular representatives for $\Gamma/(\Gamma\cap g_1^{-1}\Gamma)$ can be chosen in $\Gamma\cap g_2\Gamma$. Writing these as $g_2\ell'$ allows the composite of the sums in (3) to use the single integral lift $\ell+\ell'$. Its only extra phase is $e^{-\pi i d[\ell',\ell]}=1$. The composed sum is exactly (3) for $g_1g_2$, with the order of operators following the pullback convention.

A primitive quaternion matrix $Q$ of norm $p^{2h}$ factors into $2h$ integral norm-$p$ quaternion matrices up to an integral unit. In fact its kernel modulo $p$ is a norm-$(-1)$ graph: the columns of the adjoint are isotropic modulo $p$ and span that kernel. Choose a norm-$p$ right factor $A$ with this kernel. Then $QA^\dagger/p$ is integral, since the columns of $A^\dagger$ lie in the kernel. The quotient stays primitive since $Q=(QA^\dagger/p)A$ is primitive. Iterate and absorb any remaining integral unit. Pairing consecutive factors gives $h$ primitive norm-$p^2$ matrices; otherwise the whole product would be divisible by $p$. After division by $p$ each pair has correspondence index $p^2$ and their product has index $p^{2h}$. Every such pair is of the first-layer form $M'M^\dagger$ with transverse kernels, since the adjoint of a norm-$p$ quaternion matrix again has norm $p$. The induced ratio of the two kernel slopes is norm one and distinct from one, hence comes from a unique finite Cayley parameter. Their integral isometries were proved in the first graph descent. Multiplicativity in (3) now proves that (2) is a product in the very same fixed finite group of simultaneous integral old isometries. This works for every $h$.

Consequently there is one finite set $\mathcal V_{R,S}$, independent of $p,h,j$, of actual algebraic numbers such that each coefficient (1) is the sum of $p+1$ elements of this set, counted with multiplicities. A fixed integer clears their finite-place denominators and their norms at every infinite embedding are bounded solely in terms of the tests. Each row coefficient therefore has absolute value $O_{R,S}(p+1)$ at every such embedding, uniformly in depth. This bound uses the old section itself and a genuine nonbacktracking factorization of its quaternion matrices.

## The unique primitive characters and signed division

Regard $b_h^{R,S}=\sum_j b_h^{R,S}(j)\tau^j$ in the cyclic group ring with $\tau$ of order $p^{2h-1}$. Here are the orientation and the reference normalization. On sections on the $N$-grid use the inverse-pullback convention $T v(x)=v(g^{-1}x)$ in the rigid frames, including the multiplier when the lift changes. Give two such vectors the bilinear pairing
$$
                [v,w]_h=N^{-1}\sum_{x\bmod N}v_x w_{\theta_0 x}.
$$
This is well defined in the fibers, is nondegenerate by its permutation of the grid, and is invariant under simultaneous norm-one action by reindexing. It pairs the tame-invariant subspace perfectly with itself since the tame projector is self-adjoint for this bilinear pairing. In this convention $b_h^{R,S}(j)$ is $[R,T^{-j}S_{\rm tame}]_h$, where $S_{\rm tame}$ is the unnormalized tame average. If the marked angular operator uses the opposite convention one inverts $\tau$ in the corresponding single-factor identity below.

The tame-invariant space has one-dimensional eigenspaces for the trivial character and for each character of order $p^{2i-1}$, $1\le i\le h$, by the complete signed spectrum. All other characters are absent. The inverse characters pair perfectly on the two factors. At $\tau=\alpha$, summing $\alpha^j b_h(j)$ selects eigenvalue $\alpha$ in the second factor and $\alpha^{-1}$ in the first. The integral coordinate theorem says that the ratio of the components of $C_{\rm tame}$ and $B_{\rm tame}$ is $F(\alpha-1)$ on an $\alpha$ eigenspace. Every reference component is nonzero by cyclicity of the unit frame and $D_B(0)=r\in\mathcal O^\times$. Thus, writing $\iota(\tau)=\tau^{-1}$, one has at every finite level the true group-ring identities
$$
       b_h^{C,B}=F(\tau^{-1}-1)b_h^{B,B},\qquad
       b_h^{C,C}=F(\tau-1)F(\tau^{-1}-1)b_h^{B,B}.                 \tag{4}
$$
They hold on the missing characters also, where all rows vanish. The ratio on the trivial eigenspace is $C(O)/B(O)=0$.

For $h\ge2$, projection of $b_h$ to the level $p^{2h-3}$ group gives $p b_{h-1}$. Indeed summing the $p^2$ lifts of the index annihilates the highest primitive stratum of order $p^{2h-1}$. The contribution from the points of the form $p x'$ is the same as the earlier grid with its own frames, and the factor is $p^2/p$ from the normalized pairings. At level one the augmentation of $b_1^{B,B}$ is $r$: summing over the $p$ powers annihilates the nontrivial stratum and reads $p\,r/N$ at the origin. Hence the augmentation of $b_h^{B,B}$ is $p^{h-1}r$.

Set $Y=\tau-1$ and put
$$
 P_h(Y)=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(1+Y),\qquad
 \Psi_h(Y)=Y\prod_{i=1}^h \Phi_{p^{2i-1}}(1+Y).
$$
The vanishing on the absent characters gives $b_h=P_h a_h$, with $a_h$ integral modulo $\Psi_h$. Indeed exact division of a polynomial representative by the monic product $P_h$ has zero remainder in characteristic zero and uses only integral operations. Changing the representative adds a multiple of $P_h\Psi_h$. Projection sends $P_h$ to $pP_{h-1}$, so the classes $a_h$ are compatible modulo the $\Psi_h$. These distinguished moduli tend to zero in the $(p,Y)$-adic topology. Completeness gives a unique $a(Y)$ in the integral power-series ring: every lift of successive classes gives a Cauchy sequence, and the principal ideals are closed. By the augmentation and (4) we obtain
$$
             a^{B,B}(0)=r,\qquad
             a^{C,B}(Y)=F\bigl((1+Y)^{-1}-1\bigr)a^{B,B}(Y).
                                                                    \tag{5}
$$
In particular the exact signed division for the mixed row is a unit times the single original $F$. This argument uses its marked reference, rather than a comparison only of two squared periods.

## One integer-label moment

For each $j$ choose any integer lift of the cyclic index. In the marking of (4), (5) gives for all $h\ge1$
$$
         -r F'(0)\ \equiv\
               p^{1-h}\sum_{j\bmod p^{2h-1}}j\, b_h^{C,B}(j)
                                                  \pmod {p^h}.        \tag{6}
$$
To check precision, the constant term of $a_h^{C,B}$ is zero, $P_h(0)=p^{h-1}$ and $\Psi_h'(0)=p^h$. Differentiation of an arbitrary group-ring lift may add a multiple of $p^{2h-1}$ before division by $p^{h-1}$. These two errors give exactly the displayed modulus. Replacing the lifts of $j$ has the same harmless cost. All the numbers on the right side have one fixed allowable old denominator and can be made algebraic integers by clearing it everywhere. For the two original sections they belong to $K$, and reality of the rigid data gives $\overline{b_h^{C,B}(j)}=b_h^{C,B}(-j)$: conjugation inverts the principal norm-one direction and changes the norm-$(-1)$ Teichmüller base by a tame factor. With symmetric integer lifts the sum in (6) is therefore purely imaginary.

It follows that infinitude of the usual $p$-primary group at a retained prime is equivalent to the divisibility of the raw first moment by $p^{2h-1}$ for every $h$; if any one of these divisibilities fails, that primary group is finite. Formula (6) has uniformly bounded individual old coefficients across all depths for a fixed $p$. It does not assert that the strengthened divisibility fails for infinitely many primes.


## 补证：Balanced lifting, the exact first-last-digit increment, and nonrationality

完整补证原稿见 [来源笔记](../notes/2026-12-10-balanced-lifting-of-the-definite-rows-and-the-first-and-last-wild-digits.md)。以下保留全部证明正文。

# Balanced lifting of the definite rows, the first and last wild digits, and the failure of periodicity

Keep the single primitive integral $182$-coordinate definite table $f$ for $E:y^2=x^3+225$ and the inert prime $p>5$ of [the integral quadratic moment theorem](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md). Let $N_m=p^{2m-1}$, $I_n=[-(n-1)/2,(n-1)/2]\cap\mathbf Z$ for odd $n$, and set
$$
 P_m(X)=\sum_{k\in I_{N_m}}h_m(k)X^k,\qquad S=X+X^{-1}-2 .
$$
All congruences for $\Theta(S)$ use its original even-sphere sign, with $P_1=U_1$. We show that its reduction modulo $p$ recovers its full integral lift. For every generator of the wild group this reduction is nonrational as a power series in $X-1$. We also give a formula for the next digit of the usual Selmer test that involves only the first and last wild digits. The nonrationality concerns arbitrarily large angular orders and holds independently of the order of the original series at the augmentation.

## Exact lifting and a two-digit correlation

Put $\phi_j(X)=\sum_{a\in I_p}X^{a p^{j-1}}$, $C_m=\prod_{j=1}^{m-1}\phi_{2j}$. In the cyclic group algebra of order $N_m$ one has the integral equality
$$
   P_m(X)=(-1)^{m-1}C_m(X)\Theta(S).                                \tag{1}
$$
Indeed the difference $\Theta-U_m$ in the signed construction is divisible by $S\prod_{a=1}^m\phi_{2a-1}$. Multiplying by $C_m$ gives a multiple, up to a unit monomial, of $(X-1)(X^{N_m}-1)$. The substitution in the finite group algebra converges $p$-adically.

The normalized tame orbit contains $(p+1)/6$ weights, each of absolute value at most two, as certified by the [primitive integral table](../notes/2026-12-10-gaussian-reflections-of-the-original-first-wild-rows-and-the-integral-comparison-at-thirteen.md). Thus $|h_m(k)|\le(p+1)/3<p/2$. Reduce (1) modulo $p$ and take the balanced integer lift of each of its cyclic coefficients. This recovers $P_m$ exactly. Division by $C_m$ in the Laurent polynomial ring and the signed inverse limit now recover $\Theta$. In particular the characteristic-zero lift is unique among signed rows satisfying this same size bound. The corresponding lifting operation is nonlinear.

For $m\ge2$ put $n=p^{2m-3}$ and write the centered integer representatives uniquely as $k=r+ns+npt$ with $r\in I_n$ and $s,t\in I_p$. The last child sum is exactly
$$
       \sum_{t\in I_p} h_m(r+ns+npt)=-h_{m-1}(r)
$$
by the one-step spherical recursion at a vertex of depth $2m-1$: all its forward children sum to the negative of its parent because $a_p=0$. Let $M_m=\frac12\sum_k k^2h_m(k)$ and $a_m=(-1)^{m-1}p^{1-m}M_m$. Expanding the square and using $\sum_{s\in I_p}s=0$ and $\sum_r h_{m-1}(r)=0$ gives exactly
$$
 M_m+pM_{m-1}
 =np\sum_{r,s,t}(r+ns)t h_m(r+ns+npt)
   +\frac{n^2p^2}{2}\sum_{r,s,t}t^2 h_m(r+ns+npt).
$$
Consequently the increment of the integral moment has digit
$$
 \frac{a_m-a_{m-1}}{p^{m-1}}
    \equiv (-1)^{m-1}\sum_{r,s,t}(r\bmod p)t\,h_m(r+ns+npt)\pmod p. \tag{2}
$$
All intermediate digits in the sum are unweighted. If $p^{m-1}\mid a_{m-1}$, the new test $p^m\mid a_m$ requires the right side of (2) to cancel $a_{m-1}/p^{m-1}$ modulo $p$. This retains the carry from the preceding sphere.

## No fixed displacement is an asymptotic period

Fix $p$ and any wild generator $\gamma$. For every nonzero integer $L$ the proportion of $k\in\mathbf Z/N_m$ for which
$$
                       h_m(k+L)\ne h_m(k)                              \tag{3}
$$
has positive lower limit as $m\to\infty$. The bound may depend on $p,L$ and $\gamma$.

We use [Cornut–Vatsal, *CM Points and Quaternion Algebras*, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). Take $P=p$, the totally definite discriminant-three algebra, and the collection with single member $S_0=\varnothing$. The finite adelic test is our actual class function, with the other finite places fixed and a compact open subgroup fixing it. On the Galois side take the image of an open subgroup of the finite ideles of $K$ with wild local units at $p$ and other unit components sufficiently small to fix the tests. Its image is an open compact subgroup by class field theory. At the CM points used here the progress through the $p$-isogeny class has local conductor exponent $2m\to\infty$, so it escapes compact subsets at fixed level. Haar average over this Galois subgroup is precisely the uniform average in the wild coordinate: away from $p$ the base marks are the identity and the chosen local units fix the tests. At the finitely many places of any further fixed translate the subgroup may be shrunk in advance. Centering the orbit by a tame or wild element in the source just permutes uniform coordinates. The $p$-rationality criterion in Definition 2.8 is precisely membership of the local projective representative in $K^\times\mathbf Q_p^\times/\mathbf Q_p^\times$.

The tame group $D$ at $p$ has order $p+1$. Its projectively rational torsion is the order-six subgroup $D_0$ generated by $\omega,\delta$. Indeed $z\mapsto z/\bar z$ on rational representatives lands in $K^\times$, whose torsion is $\mu_6$; the indicated elements realize all six. Write $D/D_0$ using any lifts. Each $h_m(k)$ is the sum of the values of $f$ at the corresponding translates. The joint limiting law for any set of distinct classes modulo $p$-rationality is the product of the invariant laws on the norm fibers, by Theorem 2.9. More explicitly one may use the norm-one adelic fiber as a compact probability space $X_0$ after passage to right stabilizers. All component labels in these averages have the same image at the test level as the identity: determinants $p^{2m}$ are squares and can be removed by the local center, and the local norms of units at $p$ are absorbed by the spherical stabilizer. Right translates supported away from $p$ used below can be tested on this same fiber, shrinking the right stabilizer if necessary. Locally constant nonempty open sets in the fiber have positive measure.

The restriction of $f$ to this fiber is nonconstant. Its root value is zero. One of the radius-two vertices at $17$ has nonzero value by the [complete first-circle certificate](../notes/2026-12-10-an-all-prime-order-comparison-and-three-complete-first-wild-spheres.md). The determinant at $17$ is $17^2$ up to a unit in the spherical stabilizer, so this vertex also has a representative in the identity norm fiber. This supplies a fixed nonzero value for the fiber test at every study prime.

If $\gamma^L$ is not in the product of the rational projective subgroup with $D$, the two lists of tame translates are disjoint modulo $p$-rationality. Their component variables are independent in the limit. Since $f$ is nonconstant on $X_0$, the two independent identically distributed sums differ with positive probability. This proves (3) in this case.

In the remaining case write $\gamma^L=d z$ projectively, with $d\in D$ and $z\in K^\times$. The tame shift only permutes the summands. Rational translation trades $z$ at $p$ for $g=(z^{-1})^{(p)}$ away from $p$ (with component $1$ at $p$). Hence in the limiting product the difference in (3) is the sum of independent copies of $f(xg)-f(x)$ for $x$ on $X_0$. The right translation stays in the identity component up to a right stabilizer at $p$ and central scalings: the rational norm of $z^{-1}$ removes the away-from-$p$ norm and its component at $p$ is a norm of a local unit times a rational square. One may choose a representative $z$ of $p$-adic valuation zero. A correcting spherical unit at $p$ restores exact determinant after left rational translation by an element of that rational norm; these corrections do not change the test. The resulting transformation on the norm fiber preserves its invariant probability measure. Thus if the difference were zero almost surely, $f(xg)=f(x)$ on $X_0$. Independence forces each summand to be constant, and its mean is zero. Equivalently, all tame components can be set to the same point by full support of the limiting product, giving the same conclusion.

We verify that this invariance is impossible. At some split rational prime $\ell$ the valuations of $z$ at the two primes over $\ell$ are distinct. Otherwise the fractional ideal of $z$ would have equal conjugate exponents at every split prime, hence would be rational up to the ramified prime generated by $\delta$, and $z$ would be a rational scalar times a unit times a power of $\delta$. Its $p$-adic projective class would then be tame, contrary to the nonzero wild element $\gamma^L$. This $\ell$ is outside $2,3,5,p$, so the original test is right spherical there. The invariance by $g$ on the component may be iterated in either direction there; central, rational-left and right $p$-unit choices give the same componentwise identity. More explicitly, adjoining the full right center and $\mathrm{GL}_2(\mathbf Z_p)$, the orbit of the exact identity norm fiber under these groups is preserved by $g$ up to rational left translation. Both $f$ and $x\mapsto f(xg)$ are invariant under these right groups. The equality on this enlarged locus therefore gives equality there for all powers of $g$. Conjugating the right $\mathrm{SL}_2(\mathbf Z_\ell)$ by these powers gives invariance under the group they generate in $\mathrm{SL}_2(\mathbf Q_\ell)$. It is the whole group: in an integral split-Cartan basis at $\ell$, the two elementary unipotent groups are expanded without bound in opposite directions by the ratio of the two diagonal entries of $g_\ell$. The other local components cancel in this conjugation. Finally $\mathrm{SL}_1(B)$ is simply connected and split at $\ell$. Strong approximation away from $\ell$ now makes $f$ constant on the identity norm fiber. This contradicts the two certified values there. The locally constant inequality has positive probability and proves (3).

## A consequence for the original signed series

Suppose that the reduction of $\Theta$ in $\mathbf F_p[[X-1]]$ were rational in $X$. In lowest terms its denominator is nonzero at $X=1$. Over a finite field the nonzero roots of this denominator are roots of unity. Allowing a Laurent monomial and taking a sufficiently divisible $L>0$ (including a power of $p$ for multiplicities) shows that $(X^L-1)\Theta$ is a Laurent polynomial modulo $p$. Equation (1) then gives $(X^L-1)P_m$ modulo $p$ supported at $O_L(p^{m-1})$ cyclic indices: $C_m$ has $p^{m-1}$ monomials and the other polynomial is fixed. Since $N_m=p^{2m-1}$, this proportion tends to zero. The balanced bound implies equality of the two integer values everywhere outside that support. This contradicts (3). Therefore $\Theta(S(X))$ modulo $p$ is nonrational in every generator.

This rules out eventual constant-coefficient finite recurrences over $\mathbf F_p$ for the Taylor coefficients of the entire original series. It does not rule out divisibility by $S^2$. Determining whether the initial signed coefficient is nonzero at infinitely many varying primes still requires information about the actual correlation and carries in (2), beyond the nonperiodicity of the unweighted rows.


## 补证：A fixed split-divisor series and holomorphic coefficients for the original derivative

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md)。以下保留全部证明正文。

# A fixed split-prime divisor series and holomorphic theta coefficients for the original first derivative

Put $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\mathcal O=\mathcal O_K$, and $d=90$. The coordinate elliptic curve is $E_1$, with the two real, even, $\mu _6$-invariant, rigidified sections $C,B$ of $\mathcal O(90[O])$ specifying the original $E_{225}$. We use the integral angular quotient $F=D_C/D_B$ at a good inert prime $p$. We retain the fixed old exclusions in the [all-depth primitive graph and first-moment formula](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md) and the [exact finite action at level 180](../notes/2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). Write $g_p=(1+p\delta)/(1-p\delta)$ and $r=p+1$. In this marking $F(0)=0$ and $F'(0)\ne0$ is equivalent to finiteness of the usual $p$-primary group of $E_{225}/\mathbf Q$.

We give finitely many fixed power series with coefficients in a free abelian divisor group. A specified coefficient difference, evaluated by a single additive local character, reads the original derivative to every precision. We also give a characteristic-zero test using coefficients of holomorphic cusp forms of one fixed level. At the first layer the coefficient is at $q^{p^2}$ in weight $2p^2$.

## Fixed old weights and split-prime symbols

Let $S_0$ and $\rho$ be the finite group of reductions of rational special unitary quaternion matrices and its signed pullback action from the level-180 result. For $s\in S_0$ define
$$
 w(s)=\frac{D}{\delta}
       \big[\rho(s)(C\otimes B-B\otimes C)\big](O,O).
$$
Here $D>0$ is one fixed integer chosen to make all $w(s)$ integral. Indeed the correspondence giving $\rho(s)$ is algebraic over $K$ with its rigidified normalization: both finite covering maps are given by matrices over $\mathcal O$ after a common integral denominator, and trace along the covering is defined over $K$. The unitary formula is the same rigidified pullback and trace divided by its rational normalization. Complex conjugation on this space, followed by $(z_1,z_2)\mapsto(-z_2,z_1)$, commutes with every quaternion correspondence. This follows either from its two covering maps or termwise from the unitary formula: its antilinear map commutes with the quaternion matrix and conjugates the exponential of the area form. It exchanges $C\otimes B$ and $B\otimes C$ and fixes the evaluation point. The displayed difference is consequently purely imaginary in $K$. The fixed group is finite.

For a unit $c$ modulo $180$ and $\alpha,\beta\in\mathcal O$ write
$$
 Q(\alpha,\beta)=
 \begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad t(\alpha,\beta)=N_K\alpha+N_K\beta .
$$
Define the integer array $w_c(\alpha,\beta)$ on $(\mathcal O/180)^2$ to equal $w((Q/c)^{-1}\bmod180)$ when $t(\alpha,\beta)=c^2\bmod180$ and that inverse belongs to $S_0$. Give it value zero elsewhere. We use the literal conjugation and unit relations
$$
 w_c(\bar\alpha,\bar\beta)=-w_c(\alpha,\beta),\qquad
 w_c(e\alpha,e'\beta)=w_c(\alpha,\beta)
 \quad(e,e'\in\mu_6).
                                                               \tag{1}
$$
Conjugating the rational correspondence gives the first assertion since the tensor difference has purely imaginary evaluation. For the second, scaling the first coordinate of the pair by $e$ replaces $Q$ by $\operatorname{diag}(e,1)Q\operatorname{diag}(1,\bar e)$. Scaling the second by $e'$ replaces it by $\operatorname{diag}(1,e')Q\operatorname{diag}(1,\bar e')$. Both end factors preserve the integral lattice and their pullbacks commute through the correspondence with no scalar. Their rigidified actions fix the test and the evaluation. For a rational lift of an old class these changes preserve the least denominator, hence also its quadratic normalization sign. The products of the determinants of the two end factors are one, so the conditions on membership in $S_0$ are preserved in both directions. This proves (1) even for classes on which we extended the weight by zero.

For every split rational prime $\ell$ choose one of the two ideals above it and denote that ideal by $\mathfrak l$. Let $\mathscr D$ be the free abelian group on these choices. For $x\ne0$ put
$$
 d^-(x)=\sum_{\ell\ {\rm split}}
       (v_{\mathfrak l}x-v_{\bar{\mathfrak l}}x)[\mathfrak l].
$$
Since $K$ has class number one we may choose $\lambda$ generating $\mathfrak l$. The homomorphism $L_p:\mathscr D\to K_p^-$ sending $[\mathfrak l]$ to $\log_p(\lambda/\bar\lambda)$ is independent of generators. The divisor of $x/\bar x$ proves $L_p(d^-(x))=\log_p(x/\bar x)$, since the residual factor is a sixth root of unity. In particular the simultaneous symbol and evaluation are independent of the convention for which ideal over $\ell$ comes first.

Define the fixed series and its shell difference
$$
 \mathcal C_c(q)=\sum_{\alpha\beta\ne0}w_c(\alpha,\beta)
                      d^-(\alpha\beta)\,q^{t(\alpha,\beta)},\qquad
 D_{p,h}=[q^{p^{2h}}]\mathcal C_{p^h}
         -[q^{p^{2h-2}}]\mathcal C_{p^{h-1}} .                  \tag{2}
$$
All subscripts specifying $c$ are read modulo $180$. Each coefficient is a finite integral divisor. The whole split-ideal coordinate has an explicit old theta formula. Set $\theta_a(q)=\sum_{0\ne z\equiv a\ (180)}q^{N_Kz}$. Its contributions in the first variable are
$$
 \sum_{k\ge1}\sum_{a,b\bmod180}
 \big(w_c(\lambda^ka,b)-w_c(\bar\lambda^ka,b)\big)
                  \theta_a(q^{\ell^k})\theta_b(q).
                                                               \tag{3}
$$
Add the analogous sum in the second variable, with $w_c(a,\lambda^kb)-w_c(a,\bar\lambda^kb)$ and dilation on $\theta_b$. This counts each divisibility by an ideal power exactly once. Every split $\ell$ is prime to $180$. By (1) every individual $k$ for which $(\lambda/\bar\lambda)^k\in\mu_6\bmod180$ disappears identically from (3) and its second-variable partner. Thus both the surviving classes and the complete vanishing for a trivial class are governed by a fixed finite ray group. The multiplicities at the other ray classes still involve the actual divisors.

## The marked first derivative

For $h\ge1$ and $p\nmid 6D$ in the range of the preceding graph results,
$$
 -(p+1)F'(0)\equiv
       \frac{(-1)^h\delta}{48D\,p^{h-1}\log_p g_p}
                              L_p(D_{p,h})\pmod {p^h}.           \tag{4}
$$
To check the precision, the lower coefficient in (2) removes exactly the representations with both coordinates divisible by $p$, since $d^-(p^2x)=d^-(x)$ and the residue of the normalized matrix is unchanged. Every surviving pair has both entries $p$-units, by inertness and its norm equation. Its kernel modulo $p^{2h}$ has slope $\vartheta=-\beta/\bar\alpha$. Each such norm-minus-one graph is obtained, and is represented by exactly twelve pairs. In fact the kernel determines the lattice $Q^{-1}(p^{2h}\mathcal O^2)$, equivalently the row lattice of $Q$ modulo $p^{2h}$. Two matrices with this kernel have $Q'Q^{-1}$ integral by their local elementary divisors $(1,p^{2h})$ at $p$, and by invertibility elsewhere. This is an integral unitary quaternion, hence one of the twelve norm-one integral quaternions. Conversely left multiplication by each of these units preserves the kernel, the signed old evaluation and $d^-(\alpha\beta)$, since the two coordinates are changed by units and possibly interchanged. The existence of a matrix for every slope is the primitive graph construction in the linked all-depth proof.

Write $\vartheta=\theta_0\epsilon g_p^j\bmod p^{2h}$ with $\theta_0$ Teichmüller of norm $-1$ and $\epsilon\in\mu_{p+1}$. Exact congruence of the marked slope gives
$$
 L_p(d^-(\alpha\beta))=\log_p(\alpha\beta/\overline{\alpha\beta})
       \equiv 2j\log_p g_p\pmod{p^{2h}} .
$$
The factor two comes from $\vartheta/\bar\vartheta$. As $v_p(\log_p g_p)=1$, division determines $j\bmod p^{2h-1}$. Take symmetric integer lifts of these indices. The two evaluations in the definition of $w$ give complex conjugate rows, and conjugation of the complete row sends $j$ to $-j$. Hence (2) gives
$$
 \frac{L_p(D_{p,h})}{24\log_p g_p}
   \equiv \frac{2D}{\delta}(-1)^h
                 \sum_{j\bmod p^{2h-1}} j\,b_h^{C,B}(j)
                                         \pmod {p^{2h-1}} .
$$
The signed first-moment identity gives (4). In particular the infinite usual-primary case at a retained $p$ requires $L_p(D_{p,h})\in p^{2h}\mathcal O_{K,p}$ for every $h$, and these simultaneous conditions suffice.

## A holomorphic Fourier coefficient of fixed level

For each $n>0$ consider
$$
 T_{c,n}(q)=\sum_{\alpha,\beta}
                 w_c(\alpha,\beta)(\alpha\beta)^n
                                  q^{t(\alpha,\beta)} .
$$
It is an integral linear combination of products of the unary coset theta functions with numerator $z^n$ in each variable. The polynomial $z^n$ is harmonic on the two-dimensional real lattice. Poisson summation on $180\mathcal O$ transforms the coset functions by the finite Fourier matrix of the dual lattice quotient and contributes the weight $n+1$ for each factor. The zero vector contributes zero at every cusp, also after the finite Fourier transformation. These give theta cusp forms of weight $2n+2$ on a common congruence subgroup determined by the even lattice with quadratic form $N_K$ on $180\mathcal O$. For instance one may pass to a principal subgroup in the kernel of its finite Weil representation. The same subgroup works for all $n$ divisible by six used here; the harmonic factors only change the integer weight. The coefficients of $T_{c,n}$ lie in $\delta\mathbf Q\cap\mathcal O$ by (1).

Take
$$
                  n=(p^2-1)p^{2h-2},\qquad
                  A_{p,h}=[q^{p^{2h}}]T_{p^h,n}.
$$
Then
$$
                 \frac{2}{n} A_{p,h}\equiv
                         L_p(D_{p,h})\pmod {p^{2h}}.             \tag{5}
$$
For every primitive term put $x=\alpha\beta$. The Teichmüller part of $x$ is killed by $n$. Both $n\log_p x$ and $n\log_p\bar x$ have valuation at least $2h-1$. The exponential series consequently gives
$$
 (x^n-\bar x^n)/n\equiv\log_p(x/\bar x)\pmod {p^{2h}};
$$
the quadratic-error valuation after division is at least $2(2h-1)-(2h-2)=2h$. The nonprimitive terms in $A_{p,h}$ contain $p^{2n}$, and still vanish after division by $n$ to this precision. Applying (1) to the sum of the conjugate monomials gives exactly (5). At *every* Fourier index the same conjugation argument shows that $T_{c,n}$ has coefficients divisible by $p^{2h-1}$: on unit terms the difference of powers has this valuation, and on nonunits both powers have valuation at least $n$.

It follows at each retained inert prime that
$$
 \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty
 \quad\Longleftrightarrow\quad
              v_p(A_{p,h})\ge4h-2\quad\hbox{for every }h\ge1.   \tag{6}
$$
Already at $h=1$ this asks for an extra factor $p$ in the $q^{p^2}$ coefficient of the integral form $T_{p,p^2-1}/p$. Both its old weights and its harmonic tests have been specified over $K$.

At any fixed depth there is also a formula with linearly many weights of smaller size. Put $m=p^2-1$ and $P_h(X)=\sum_{j=1}^{4h}(-1)^{j-1}(X-1)^j/j$. On $X=1+pz$ its difference from $\log_p X$ is in $p^{2h}\mathcal O_{K,p}$, since $j-v_p j\ge 2h$ for $j>4h$ and $p>3$. Write $P_h(X)-P_h(0)=\sum_{i=1}^{4h}d_i X^i$. The subtracted rational constant cancels termwise in the difference at $x^m,\bar x^m$. In the primitive coefficient this gives
$$
 L_p(D_{p,h})\equiv\frac{2}{m}\sum_{i=1}^{4h}d_i
 \left([q^{p^{2h}}]T_{p^h,im}
       -p^{2im}[q^{p^{2h-2}}]T_{p^{h-1},im}\right)\pmod {p^{2h}} .
$$
The subtraction retains the exact lower shell for arbitrarily large $h$, even when a low weight by itself would not remove it to the required precision. Thus one may use the single coefficient (5), or an explicit finite combination of weights at most $8h(p^2-1)+2$. Neither formula supplies the failure of (6) for infinitely many study primes.


## 补证：A fixed rational scalar with the arithmetic reference retained

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md)。以下保留全部证明正文。

# A rational scalar in the full convolution of the original quaternionic and theta rows

Keep the original comparison pair $T=E_{225}$, $R=E_{5625}$ and a sufficiently large inert study prime $p$. Write $P_{T,h},P_{R,h}$ for the raw centered Laurent rows of the [definite table](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), and $b_h^{C,B},b_h^{C,C},b_h^{B,B}$ for the actual ordered pairs of [the full old theta graphs](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). The section $C$ is the spherical degree-$90$ numerator. The original graph reference $B=(x\sigma^2)^{45}$ has $B(0)=1$. The arithmetic reference is the different section
$
 R_0=a_{5625}/a_{5625}(0),\qquad R_0(0)=1,
$
on the same degree-$90$ line; its actual vectors, including the opposite cubic at five, are given in [the scalar-five comparison](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). In a common invariant frame set
$
 F=D_C/D_B,\qquad F_0=D_C/D_{R_0},\qquad U=D_{R_0}/D_B .
$
Here all $D$ are coordinates of the tame sums. The two denominators have augmentation $r=p+1$, so $U$ is an integral Iwasawa unit with $U(0)=1$, $F=UF_0$, and $F'(0)=F_0'(0)$.

The generator is the same pro-$p$ unit $g=(1+p\delta)/(1-p\delta)$ in the norm-one coordinate using local Hilbert 90, and the centered quaternionic coordinate is taken in that generator. Reversing the Artin marking consistently gives the same comparison. Neither list of rows is being identified pointwise with the other.

There is a fixed $\kappa\in\mathbf Q^\times$ such that for each retained $p$ one choice $\kappa_p\in\{\kappa,-\kappa\}$ works at every depth $h\ge1$ in the identity
$
      P_{T,h}*b_h^{R_0,R_0}=\kappa_p P_{R,h}*b_h^{C,C}
      \quad\hbox{in }\mathbf Q[\mathbf Z/p^{2h-1}].                \tag{1}
$
The product is cyclic convolution on the entire wild group. In particular opposite frequencies, absent even-order-exponent characters and the augmentation are all treated in the same group ring. A change of the fixed relative section normalization changes the scalar in the indicated formulas. For the original graph reference the corresponding identity is
$
 (U U^\iota)_h*P_{T,h}*b_h^{B,B}
       =\kappa_p P_{R,h}*b_h^{C,C},                                 \tag{1a}
$
where the subscript is the image in the finite group ring over the coefficient ring.

## Comparing the two complex period formulas before signed interpolation

Use the actual trivial old toric lines in both definite representations, a common circle base with $j$ acting by inversion in the wild coordinate, and the same tame orbit divided by six. Write $\Theta_i(S)$ for the signed limits, where $S=X+X^{-1}-2$ and $Y=X-1$. If $\xi$ is a character of exact order $p^{2h-1}$ then the ratio of the two squared quaternionic periods is given by the complex ratio
$
 c_1\ \frac{L(1,\bar\psi_T\xi)L(1,\bar\psi_T\xi^{-1})}
               {L(1,\bar\psi_R\xi)L(1,\bar\psi_R\xi^{-1})}.        \tag{2}
$
Here and below ratios at a zero stand for their cross-multiplied identities. The constant $c_1$ is independent of $p,h,\xi$. The norm of the finite period vector, the local volume at $p$, the local primitive test matrix coefficient and the signed cyclotomic divisor are identical in both rows: at an inert good prime their spherical representations coincide and $a_p=0$. At the remaining good places the usual spherical factors are precisely the factors of the primitive numerator and denominator in (2). The actual toric test at each old nonsplit place is unchanged by $\xi$, including the order-two class of the uniformizer at three, and the archimedean test is fixed once. The automorphic norms and old local pairings left in the ratio are fixed nonzero scalars of the two representations. The base change of the CM induction has the two inverse-character factors displayed. The centered inversion symmetry and real old tests identify the squared absolute orbit readings with the literal squares of their real centered readings. These are the period formula and the cycle normalizations in [Burungale–He–Kobayashi–Ota, §3, Proposition 4.3 and Theorem 4.9](https://arxiv.org/pdf/2408.13932).

Independently use the complex one-variable Yang formula on the two scalar-five rows. With the real arithmetic normalization, use the quotient $F_0=D_C/D_{R_0}$ in the degree-ninety rigid frame. At $\alpha=\xi(g)$ the ratio of the true local/global unary theta readings is $F_0(\alpha-1)$, with inversion if both Artin conventions are reversed. This follows from the marked eigenfunctional and cancellation of its common frame in [the complete integral comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). The dilation $[2]^*$ used on both sections in degree $360$ transports their common frame, and hence cancels exactly in this ratio. A global scalar chosen for $C$ is absorbed into the fixed normalization. We use the sections before applying any first-slot-only angular cutoff; an independently inserted cutoff would change the identity.

Each primitive Yang squared reading gives one central Hecke value. At $p$ the positive scalar-five Weil model, the vector norm $(p+1)p^{h-1}$, its stabilizer with its actual character, and the local correction are the same for both sections. At $2,3,5$ the original two fixed old vectors enter their respective old constants. At good split places the $\xi$-dependent Euler factors are kept, and the archimedean Gaussian is common. Complex conjugation on the two orbit readings has a common phase: on the selected displacement it sends $v$ to $-\bar v$, and on $t$ in its norm-one orbit it sends $t$ to $t^{-1}$. Reindexing by $-\bar v/v$ gives the same stabilizer multiplier for each section. Thus the quotient of absolute squares equals the square of the algebraic quotient up to a fixed normalization. These are precisely (4)–(8) and the paragraph before (9) of [the primitive wild comparison](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), using [Yang, Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). In particular the *complex* ratio of single central values is
$
   L(1,\bar\psi_T\xi)/L(1,\bar\psi_R\xi)=c_2 F_0(\alpha-1)^2.           \tag{3}
$
Both sides here denote their matched algebraic specializations with fixed archimedean periods in $c_2$. One can equivalently use both copies of (3) before choosing embeddings. The two root displacement phases cancel separately at each character, and a common change of Artin convention interchanges the factors in their product. No Coates–Wiles evaluation occurs in (2) or (3).

Combining (2) and the two copies of (3) makes the ratio
$
 \frac{\Theta_T(S)^2}
      {\Theta_R(S)^2\,F_0(Y)^2 F_0(\iota Y)^2},\qquad \iota Y=X^{-1}-1,
$
the constant $c=c_1c_2^2$ on the primitive characters of this parity, independently of the study prime. One common nonzero specialization shows the combined constant is algebraic (all matched readings there are algebraic); the period formulas fix its same complex value before changing $p$. For each retained $p$ the functions are bounded after a scalar change and the reference theta reading has nonzero augmentation. Weierstrass preparation gives the cross-multiplied square identity in the power series ring. Since its fraction field is a field, after extending constants it gives
$
 \Theta_T(S)=\kappa_p\Theta_R(S)F_0(Y)F_0(\iota Y)
   =\kappa_p\Theta_R(S)\frac{F(Y)F(\iota Y)}{U(Y)U(\iota Y)},
                 \qquad \kappa_p^2=c .                              \tag{4}
$
The sign in (4) is common to all depths and frequencies at this $p$.

## Full cyclic convolution and descent of the scalar

The integral projection formula for both definite rows is
$P_{i,h}=(-1)^{h-1}C_h\Theta_i$ in the cyclic group algebra, with the same centered cyclotomic divisor $C_h$. For any two sections the graph identity uses their own angular coordinates, as shown by evaluation on every primitive eigenspace, its inverse, and the augmentation in [the all-depth graph calculation](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). In particular $b_h^{C,C}=F_0F_0^\iota b_h^{R_0,R_0}=FF^\iota b_h^{B,B}$ and $b_h^{R_0,R_0}=UU^\iota b_h^{B,B}$ in the finite group ring. Formula (4) now gives (1) and (1a) without inverting a finite cyclotomic divisor. In particular the choice between centered and ordinary monomials in the cyclotomic divisor has canceled on the two sides.

The normalized section $R_0$ is defined over $\mathbf Q$ in this frame. Here are the descent details. For a rational norm-one scalar $a$ integral with inverse at $2,3,5$, take the raw pullback and fiber trace of its polarization-preserving isogeny correspondence. Its two maps and its line identification, rigidified at the origin, are defined over $K$, since the CM endomorphisms are defined there. Use the unnormalized fiber sum for this assertion: a common normalization by the square root of the lattice index has no bearing on eigenspaces or ratios. The scalar acts in the old local Schrödinger spaces by the norm-one rotations, up to the same scalar in every line. This follows from covariance with every old Heisenberg translation; the auxiliary lattice scalar is nonzero for the norm-one rotation (equivalently take the split auxiliary denominators and the common unramified spherical factor). The eigenvalue on $C$ belongs to $K$ since $C$ is the rational six-sigma section. The ratio of the eigenvalues on $R_0$ and $C$ lies in $\mu_3\subset K$: their true local torus characters differ by the cubic Kummer character of $5$, up to inversion, with the common oscillator splitting and common outside-old factors removed. These raw operators therefore specify eigenvalues over $K$ on $R_0$. At each of $2,3,5$ the two norm-one tori in the local $U(1)\times U(1)$ correspondence are nonsplit. A character that occurs has a one-dimensional eigenspace on the oscillator: the commuting partner is itself a torus and local theta correspondence has multiplicity one. One can equally use the low dyadic line, the unique conductor-four orbit at three with its specified coefficients, and the opposite cubic line at five in the displayed scalar-five calculation. Rational norm-one scalars are dense in the product of these local tori by the rational parametrization, and a finite set suffices to separate the prescribed characters on the finite old space. The resulting common eigenline is thus defined over $K$. Its vector with value one at zero is defined over $K$. The conjugation calculation in the scalar-five comparison fixes the real normalized section: the high coefficients at $3$ obey $\gamma(\bar k)=\overline{\gamma(k)}$, and the finite waves at $2$ and $5$ are real. This proves the asserted descent.

Both same-slot graph rows are rational coefficient by coefficient. They initially lie in $K$ and satisfy $\overline{b_h^{A,A}(j)}=b_h^{A,A}(-j)$ for $A=C,R_0$ (also for $A=B$), by conjugating the two rigidified sections. They are even as well: in the complete sum with graph slope $\vartheta$ the swap of the two coordinates gives the sum with slope $\vartheta^{-1}$, by the bijection $x\mapsto\vartheta x$ on $\mathcal O_K/p^h$. One may take the old lifted value $\vartheta x$ as lift of the new first coordinate: changing $\vartheta^{-1}\vartheta$ by a multiple of $p^{2h}$ gives no extra fiber phase, by the slope and lift invariance in (1) of the full old graph proof. Inversion sends $\theta_0\epsilon g^j$ to another slope of index $-j$, since $N\theta_0=-1$ and $\theta_0^{-2}\in\mu_{p+1}$. Thus conjugation fixes every coefficient. Both definite rows have rational integer coefficients. At sufficiently deep primitive characters at least one coefficient of $P_{R,h}*b_h^{C,C}$ is nonzero, since the bounded nonzero signed series of both rows have only finitely many zeros and the common primitive cyclotomic divisors do not vanish. Equation (1) therefore gives $\kappa_p\in\mathbf Q^\times$ by division of two rational coefficients. This proves that $c$ itself is the square of a rational number and establishes the fixed two-element set in the statement, independently of the selected embeddings.

## A fixed square class for the two different raw moments

Write $f_R(1)$ for the rational root value in the chosen definite reference, $r=p+1$ and
$
 A_{p,h}=(-1)^{h-1}p^{1-h}\sum_{k=1}^{(p^{2h-1}-1)/2} k^2 h_h(k),
 \qquad B_{p,h}=p^{1-h}\sum_{j\in I_{p^{2h-1}}}j\,b_h^{C,B}(j).
$
Here $I_n$ denotes the symmetric set of integer representatives modulo odd $n$, and $h_h$ is the original normalized tame row of the target definite table. The first signed congruence gives $A_{p,h}\equiv[S]\Theta_T\bmod p^h$. The directed graph congruence gives $B_{p,h}\equiv-rF'(0)\bmod p^h$. Also $B_{p,h}\in\delta\mathbf Q$ by conjugation with this symmetric lift; all fixed old denominators are allowed as in the graph formula. Since $\Theta_R(0)=-r f_R(1)/6$, taking the $S$-linear coefficient in (4) yields, for sufficiently large retained primes,
$
          A_{p,h}\equiv
                \frac{\kappa_p f_R(1)}{6(p+1)}\,B_{p,h}^{\,2}
                                                       \pmod{p^h}.   \tag{5}
$
Indeed $F_0(Y)F_0(\iota Y)=-F_0'(0)^2S+O(S^2)$ and $F_0'(0)=F'(0)$. Thus the $B_{p,h}$ in (5) still uses the original $b_h^{C,B}$, at every depth and the stated precision. No identification of the two full reference spectra is needed at first order. Exclude the finitely many prime divisors of the fixed rational constants when reading square classes. For $p\equiv5\bmod12$ the sign of $\kappa_p$ is itself a square modulo $p$, while $\delta^2=-3$ is a nonsquare. Thus all nonzero first moments $A_{p,1}\bmod p$ are in the quadratic coset determined by the one fixed rational number $-3\kappa f_R(1)/6$. Formula (5) allows either side to vanish. It does not imply that a nonzero first moment occurs for infinitely many study primes.

**Correction to the original version.** The original full-spectrum comparison used the frame $B$ in the arithmetic-reference slot in (1), (3) and (4). The primitive Yang period in that slot uses $R_0$. Equations (1), (1a), (3) and (4) above give the two full-spectrum identities with their actual references. The identity $U(0)=1$ supplies the original first-moment consequence (5).


## 补证：The arithmetic reference and the unit frame in the complete convolution

完整补证原稿见 [来源笔记](../notes/2026-12-10-keeping-the-arithmetic-reference-separate-from-the-unit-theta-frame.md)。以下保留全部证明正文。

# Keep the arithmetic toric reference separate from the unit theta frame

This corrects the full-spectrum assertion in the first version of [the rational-scalar convolution](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The original first-moment conclusions are unchanged.

On the common degree-$90$ line let $C$ be the fixed original target section and let
$$
 B=(x\sigma^2)^{45},\qquad
 R_0=a_{5625}/a_{5625}(0).
$$
Both references have value one at the origin. They have different divisors and must not be identified as toric test vectors. The primitive Yang ratio for the arithmetic reference curve uses $R_0$.

Write $D_A$ for the coordinate of the tame sum of a section $A$ in one common invariant frame and $r=p+1$. Since $D_B(0)=D_{R_0}(0)=r$ is a unit, the two original quotients and their change of reference satisfy
$$
 F=D_C/D_B,\qquad F_0=D_C/D_{R_0},\qquad
 U=D_{R_0}/D_B\in\Lambda^\times,\qquad
 U(0)=1,\quad F=UF_0.
$$
In particular $F(0)=F_0(0)=0$ and $F'(0)=F_0'(0)$, although the two full power series need not agree.

For the complete graph pairings, evaluation on each permitted character, the inverse character, and the augmentation gives
$$
 b_h^{C,C}=F_0F_0^\iota b_h^{R_0,R_0}
          =FF^\iota b_h^{B,B},\qquad
 b_h^{R_0,R_0}=UU^\iota b_h^{B,B}.
$$
These are identities in the actual finite group rings; the absent characters vanish on every side. The complex period comparison with the arithmetic reference gives
$$
 \Theta_T=\kappa_p\Theta_R F_0F_0^\iota
         =\kappa_p\Theta_R\frac{FF^\iota}{UU^\iota}.
$$
The corrected full comparison proves that $\kappa_p$ belongs to a fixed pair of nonzero rational numbers $\{\kappa,-\kappa\}$, using the rational descent of the normalized arithmetic reference. Thus the two correct full convolution identities are
$$
 P_{T,h}*b_h^{R_0,R_0}
       =\kappa_p P_{R,h}*b_h^{C,C},
$$
$$
 (UU^\iota)_h*P_{T,h}*b_h^{B,B}
       =\kappa_p P_{R,h}*b_h^{C,C}.
$$
The factor $UU^\iota$ cannot be suppressed from the second identity.

Nevertheless, its augmentation is one. With $S=X+X^{-1}-2$,
$$
 F_0(Y)F_0(\iota Y)=-F'(0)^2S+O(S^2).
$$
The original symmetric first moment
$$
 B_{p,h}=p^{1-h}\sum_jj\,b_h^{C,B}(j)
       \equiv-rF'(0)\pmod{p^h}
$$
therefore still gives
$$
 (-1)^{h-1}p^{1-h}\sum_{k>0}k^2h_h(k)
       \equiv\frac{\kappa_p f_R(1)}{6(p+1)}B_{p,h}^2\pmod{p^h}.
$$
No replacement of $B$ is required in this first moment. The original usual-primary order comparison, the three complete sphere checks at $17,29,41$, and the fixed weight-two construction for the actual $C,B$ rows use either orders, units, or these first derivatives, and do not use the erroneous identification of the two full reference spectra.

The source and its reproduced proof in R1568 must be read with the arithmetic reference and the displayed unit retained. This correction supplies no infinite-prime nonvanishing result.
