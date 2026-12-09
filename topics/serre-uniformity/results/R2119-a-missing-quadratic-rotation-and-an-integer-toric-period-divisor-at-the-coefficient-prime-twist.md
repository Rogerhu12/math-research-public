# A missing quadratic rotation and an integer toric-period divisor at the coefficient-prime twist

Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM elliptic curve $E/\mathbf Q$, with $p\equiv1\pmod6$ and rotation field $K\ne M=\mathbf Q(\sqrt{-3})$. Write

$$
 n=p+1,\qquad d=\tfrac12\gcd(12,n)\in\{1,2\},\qquad t=n/d,\qquad
 D_E=\mathbf Q(\mathbf P E[p]).

$$
The rotations $C_n=\operatorname{Gal}(D_E/K)$ act simply transitively on the original $p+1$ labels. For this congruence class the original auxiliary target is $B:y^2=x^3+b$, $b=-1728\Delta_E$ up to a rational sixth power. Use the actual Mordell points $Y_U\in B(D_E)$ indexed by the cyclic lines $U$. Ranks and rational projections below are taken in $B(D_E)\otimes\mathbf Q$. The test also works on replacing $B$ by any elliptic curve $A/\mathbf Q$ which is isogenous to $B$ over $K$. The isogeny need not be defined over $\mathbf Q$. Fix one such $K$-isogeny for the transfer. In particular $A$ has CM by $M$.

Let ${\cal P}$ consist of the prime powers $\ell^j>1$ dividing $t$ such that the rational order-$\ell^j$ projection of the actual orbit is nonzero. Put

$$
             Q_E=\prod_{\ell}\ell^{\#\{j:\ell^j\in{\cal P}\}}.            \tag{1}

$$
The exponent counts the actual levels, including nonconsecutive ones.

**Integer period theorem.** At a good prime $p$ of $A$, take a definite quaternion algebra over $\mathbf Q$ containing $K$, with quaternionic transfer of the weight-two newform of $A$. Let $f$ be an integer-valued finite-level vector of that transfer, spherical at $p$, with trivial central character. Take a conductor-one toric point $x_0$ with the full finite group $\widehat{\mathcal O}_K^\times$ fixing its level coset, and at $p$ with maximal stabilizer and the lattice $\mathcal O_{K,p}$. Define its unweighted integer period

$$
          P_0(f,K)=\sum_{a\in\operatorname{Pic}(\mathcal O_K)}f(a x_0).

$$
One and the same integer satisfies

$$
          Q_E\ \bigm|\ \frac{a_p(A)P_0(f,K)}{u_K},
       \qquad u_K=[\mathcal O_K^\times:\{\pm1\}].                     \tag{2}

$$
In particular the quotient on the right is integral. For $P_0\ne0$, complete visibility of the prime-power orders in $t$ implies

$$
              p+1\le 2d\sqrt p\, |P_0|,\qquad
              p<4d^2 |P_0|^2.                                        \tag{3}

$$
Here $a_p(A)\ne0$: $A$ is good, $p$ splits in its CM field and hence $A$ is ordinary. These conclusions concern a single original rotation quotient for any number of prime factors of $p+1$.

**A translated quadratic component.** Suppose $B^{(p^*)}$ is $K$-isogenous to a rational CM target $A$ good at $p$, and suppose independently that $A(K)\otimes\mathbf Q=0$. The unique quadratic rotation character $\beta$ is then missing from the original star. Every nonintegral input under these hypotheses has Cartan depth exactly one, and the full-height estimate of §4 holds at $m=2$, $s=n$. A matched nonzero trivial toric period can establish the required rank-zero hypothesis. The translated integer divisibility test in §5 also holds with the same actual twist.

**Original-input scope correction.** The explicit level-$27$ calculation below is an independent automorphic calculation. No original $B$, or rational quadratic twist of it, can be $K$-isogenous to $A_{16m^3}$ for any rational $m$: the original dyadic coefficient valuation is zero modulo three, whereas the target valuation is one. See [the full correction](R2119-the-dyadic-cube-class-and-the-actual-level-cost-of-the-mordell-target.md). Thus the former $A_{16}$ example does not instantiate the missing-quadratic conclusion, and its positive-period formula does not add original exceptional inputs. The general divisibility theorem, character translation and independently established rank-zero applications remain valid.

The general applications do not assume complete support on the initial curve. Section 3 computes an independent nonzero period, section 4 specifies the support tests and section 5 proves the character translation. In contrast, in the *untwisted* application of (2)–(3) any nonzero $P_0$ already forces $A(K)$ to have rank zero. The rational point $R=(c_4,c_6)$ lies on $B$ since $c_6^2=c_4^3-1728\Delta_E$. If $R$ is nontorsion then a $K$-isogeny $B\to A$ rules out $P_0\ne0$ at once. Thus (2) is a mechanism for integral comparison, and a nonzero untwisted period is not claimed as a new bound on that branch. The $p^*$-twist puts the trivial target component at a different actual source character.

## 1. The original field and the vanishing that the marks force

The full residual normalizer theorem of Furio and Lombardo gives $C_n$ on the original line labels. At $p$ the projection of inertia has order $n/e$ with $e\mid3$; since $3\nmid n$ it is the entire $C_n$, and $K$ is unramified inert at $p$. The ring-class inclusion proved using the full-depth inertia and principal-ideal formula is

$$
              F=D_E^{C_n[d]}\ \subset H_p(K).

$$
Consequently every character of $T=\operatorname{Gal}(F/K)=C_t$ is a ring-class character of conductor dividing $p$, trivial on the rational ideles. The order of the local units does not require using all of $\operatorname{Pic}(\mathcal O_p)$ as a rotation group. The inclusion gives its surjection onto $T$. Here and below $\mathcal O_p=\mathbf Z+p\mathcal O_K$. The extension $F/K$, and each nontrivial subextension, is totally ramified at its prime above $p$. The quadratic extension $KM/K$ is unramified there, so $M$ does not lie in the kernel field $K_\chi$ of any character of $T$, including those of even order.

If an order $m\mid t$ occurs in the rational cyclic module of the actual marks, every faithful complex character of order $m$ occurs after scalar extension, by rationality of the cyclic $\mathbf Q$-representation. Equivalently one can work over $K_\chi$ by tracing across the kernel, since in that constituent the trace just multiplies by the kernel order. The fixed $K$-isogeny to $A$ preserves this assertion and commutes with every rotation in $G_K$. A nonzero constituent then forces $L(A/K,\chi,1)=0$. Indeed Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Theorem A', gives finiteness of the relevant Mordell–Weil eigenspace when the central value is nonzero. Apply it over the totally real base $\mathbf Q$, with trivial nebentypus, the actual anticyclotomic finite-order $\chi$ and the weight-two eigenform of $A$. Its CM exclusion is exactly $M\not\subset K_\chi$, verified above. For (A1')–(A3') the theorem supplies a positive-density set of auxiliary coefficient places with a suitable element; one is enough for finiteness in characteristic zero. This auxiliary place is independent of both $p$ and the order of $\chi$. The theorem treats $\chi^{-1}$ as well. This argument only applies to the constituent proved to occur.

Sources for these inputs are [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3), [full-depth inertia and principal ideals](R2118-full-depth-inertia-and-principal-ideals.md), [whole Hecke orbit, §§2–5](R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli.md), and [Nekovář, Theorem A' and its auxiliary-prime assertion, pp. 3–4](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## 2. A conductor step in the definite quaternion algebra

Use $K^\times\hookrightarrow{\cal B}^\times$ in the prescribed quaternion algebra. Its toric values on the finite Shimura set can be computed by finite ideles. At all finite places different from $p$ retain the column representing $x_0$. At $p$ choose one index-$p$ sublattice of $\mathcal O_{K,p}$; up to an $\mathcal O_{K,p}^\times$-translate it is $\mathbf Z_p+p\mathcal O_{K,p}$. This specifies $x_1$. In the Bruhat–Tits tree the $p+1$ neighbors of $x_0$ are exactly one orbit of $\mathcal O_{K,p}^\times$; their stabilizer is $\mathbf Z_p^\times(1+p\mathcal O_{K,p})$. Indeed this is multiplication by $\mathbf F_{p^2}^\times$ on the $\mathbf F_p$-lines. Thus $f(a x_1)$ descends to $\operatorname{Pic}(\mathcal O_p)$. Use the unnormalized $T_p$ which counts $p+1$ neighbors with multiplicity. Its eigenvalue on $f$ is the weight-two trace $a_p(A)$.

The map $\operatorname{Pic}(\mathcal O_p)\to\operatorname{Pic}(\mathcal O_K)$ has kernel the just described unit orbit divided by the image of the global units. The latter image has order $u_K$, because the only units of the nonmaximal order at $p>37$ are $\pm1$. For each parent the complete list of its $p+1$ local directions therefore gives $u_K$ copies of the toric sum over its ideal-class fiber. Repetitions on the finite Shimura set carry their full multiplicities. In particular

$$
       u_K\sum_{a\in\operatorname{Pic}(\mathcal O_p)} f(a x_1)
                    =a_p(A)P_0(f,K).                                 \tag{5}

$$
There is no division by the unit group of the right order of an ideal in this sum of function values.

Push the coefficients $f(a x_1)$ forward under $\operatorname{Pic}(\mathcal O_p)\twoheadrightarrow T$. Choosing a generator, the result is a polynomial $F(X)\in\mathbf Z[X]$ of degree less than $t$. At a root of unity belonging to a character $\chi$ it evaluates to $\sum_a\chi(a) f(a x_1)$, with either consistent Artin convention. This finite sum is a nonzero scalar multiple of the ordinary adelic toric period of the translated $f$: the imaginary archimedean torus modulo its real scalars is compact, the weight-two transfer there is trivial, and at finite level the equal-measure cosets are precisely the ideal classes. The scalar measures do not affect vanishing. Waldspurger's formula for a vector and its Hermitian dual gives zero for this period whenever the central value vanishes. No test-vector nonvanishing at the varying $p$ is needed for this direction. If the local quaternion choice fails a toric epsilon condition, its local toric Hom is zero by Tunnell–Saito and the global period vanishes already. For matching local conditions one may decompose any finite-level vector into pure tensors and apply the formula to each. See [Cai–Shu–Tian, §2, formula (2-1) and Lemma 2.3](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=23).

For each $\ell^j\in{\cal P}$, §1 shows that $F$ vanishes on a primitive $\ell^j$-th root, so $\Phi_{\ell^j}\mid F$ in $\mathbf Z[X]$. These distinct polynomials are relatively prime in $\mathbf Q[X]$, and their product is monic. Hence their product divides the *same* $F$ in $\mathbf Z[X]$, also when $F=0$. Evaluating at $1$ uses $\Phi_{\ell^j}(1)=\ell$ once for each detected $j$. Equation (5) gives (2); $|a_p(A)|\le2\sqrt p$ proves (3). If desired the extra factor $u_K$ in (2) can be retained throughout (3).

## 3. An independent discriminant-27 toric-period calculation

The calculations in this section hold for the indicated CM forms. Their $A_{16m^3}$ specializations cannot satisfy the original exceptional-curve hypotheses, by [the dyadic correction](R2119-the-dyadic-cube-class-and-the-actual-level-cost-of-the-mordell-target.md). They are not examples proving that those original hypotheses occur.

Take $A=A_{16}$. It belongs to the rational isogeny class of $y^2+y=x^3-7$: minimal $y^2+y=x^3$ is $A_{16}$ after $X=4x,\ Y=8y+4$; quotient by its rational order-three point gives the curve with coefficient $-432=-27\cdot16$, equivalently $y^2+y=x^3-7$. The Hecke traces are thus those of $27\mathrm A$. In the definite quaternion algebra of discriminant three, Pacetti–Tornaría compute a Pizer order $R$ of reduced discriminant $27$. Its left ideal class set has two elements, and the class-module cusp eigenvector for this newform is $(1,-1)$ of height three. These are exact data from [Pacetti–Tornaría, §2, pp. 2–3](https://www.cmat.edu.uy/~tornaria/pub/Pacetti-Tornaria-CompositeLevels.pdf#page=2).

Pass from ideal vectors to functions by the integral diagonal Brandt height pairing. If $w_i$ is the number of units of the corresponding right order modulo $\{\pm1\}$, this pairing has diagonal entries $w_i$; it makes the unnormalized correspondences self-adjoint. Indeed the units of $R$ itself are $\pm1,\ \pm(i+ij)/2$: a general element of the displayed basis has coordinates $a+c/2,\,3b'+d'/2,\,3c/2,\,d'/2$ on $1,i,j,ij$. Its positive norm is the sum of the first two squares and three times each of the last two, so norm one forces $c=0,\,|d'|\le1$, giving precisely these units. The height gives $w_1+w_2=3$, so $\{w_1,w_2\}=\{1,2\}$. The function representing the linear functional pairing with $(1,-1)$ has values $w_1,-w_2$. Equivalently this is the unique nonconstant eigenfunction orthogonal to constants in the counting measure with masses $1/w_i$. It counts the directions in a $T_p$ fiber with their actual multiplicities. Hence both function values are congruent to the same nonzero residue modulo $3$, and their absolute values are at most two.

To construct $x_0$, use the quadratic-field embedding criterion for quaternion algebras: the imaginary field $K$, inert at $3$, embeds into the algebra ramified at $3$ and infinity. This is the quadratic case of the Albert–Brauer–Hasse–Noether embedding theorem, equivalently that tensoring by $K$ kills both local invariants. We may choose the conjugated local lattices separately as an adelic coset. At a split quaternion place use the regular action on $\mathcal O_{K,q}$ in a maximal matrix order. This works also if the quadratic algebra is split or ramified. At $3$, use the authors' presentation $i^2=-1,\ j^2=-3,\ ij=-ji$. The element $(i+ij)/2\in R$ squares to $-1$ because $ij$ anticommutes with $i$ and $(ij)^2=-3$. It generates the full integer ring of the unramified quadratic extension of $\mathbf Q_3$, so Skolem–Noether identifies the given embedding locally with one whose units belong to $R_3^\times$. At all but finitely many places the original embedding is already integral. The resulting class sum over the $h_K$ ideal classes therefore uses exactly $h_K$ function evaluations, without any sign weights or stabilizer denominators. If $3\nmid h_K$, its reduction modulo three is nonzero and

$$
                   0< |P_0|\le2h_K.                                   \tag{6}

$$
No nonvanishing hypothesis on a varying quadratic twist is needed. For $b=16D_K^3 c^6$ the change of variables using $c\sqrt{D_K}$ identifies the given $B$ with $A_{16}$ over $K$, so (5) always uses $a_p(A_{16})$ computed over $\mathbf Q$.

The three-division polynomial of $A_{16}$ is $3x(x^3+64)$. The points with $x=0$ have $y=\pm4$, and the other six have $x=-4\zeta_3^j,\ y=\pm4\sqrt{-3}$. Thus its full three-torsion is defined over $M$ and reduces injectively over every $p>37$ split in $M$. It follows that

$$
                     a_p(A_{16})\equiv p+1\pmod9.                     \tag{7}

$$
As a check on normalization in the untwisted period theorem, for $h_K=1$ let $v=d|P_0|$; the two ideal weights give $v\in\{1,2,4\}$. If $Q_E=t$, (2) makes $k=v a_p(A_{16})/(p+1)$ an integer. Since $3\nmid p+1$, (7) gives $k\equiv v\bmod9$. The strict inequality $2\sqrt p<p+1$ yields $|k|<v$, impossible for each $1\le v\le4$. For any class number in (6), inequality (3) gives the formal bound $p<16d^2h_K^2$ under complete visibility. As noted above the underlying rank-zero obstruction already applies to the untwisted rational point. Finally the ordinary $p$-Frobenius of $A_{16}$ is an algebraic integer in $M$ of norm $p$; writing its difference from its conjugate as $y\sqrt{-3}$ gives $4p=a_p^2+3y^2$. If $\ell\ge5$ divides $p+1$ and $a_p$, reduction gives $3y^2\equiv-4\bmod\ell$, which requires $\ell\equiv1\bmod3$. Together with the Hasse bound this shows that either of these restrictions on $\ell$ makes any divisor $\ell\mid a_pP_0$ a divisor of $P_0$.

## 4. Which projections are supplied by the original curve

Use the original orbit throughout. In particular a faithful character of $C_n$ on its own gives no information on pure prime-power orders in a proper quotient.

* **Large height or a second attained layer.** Absence of a rational order $m=\ell^j\mid t$, $m>1$, annihilates the operator on $Y_U$ obtained by summing over $C_n[n/m]$ and subtracting its translate by a lift of an element of order $\ell$ in the quotient of order $m$. This has $s=2n/m\le n$ distinct labels and coefficients $\pm1$. The common cyclotomic norm bound in the original sparse-height theorem applies to this missing *whole rational orbit*. In particular at a nonintegral $J=j(E)$ it gives

$$
          \log\operatorname{den}J\ \le\
              \frac{p(p-1)}{4}\log\!\left(\frac{p(n-1)}{p-1}\right).   \tag{8}

$$
This uses $e=1$ for a missing whole rational orbit; over $K\ne M$ no half-orbit projection is needed. At general $J$, the same theorem bounds $h(J)$ by $Cp^2(1+\log p)$ for a missing prime-power order, by substituting $s\le n$ in its height estimate. Thus heights above that absolute bound force every order in (1). If the true nonsplit-normalizer depth at $p$ is at least two and $J$ has a pole $q$, the actual Tate assertion gives $p^2\mid -v_q(J)$ and $q\equiv\pm1\bmod p^2$. Since $q$ and $p$ are odd, $q\ge2p^2-1$; neither 2 nor $p$ is a pole in this situation. Hence $\log\operatorname{den}J\ge p^2\log(2p^2-1)$, contradicting (8) for all $p>37$. The second-depth corollary uses this true pole. The height version also covers integral $J$ once its height clears the bound.
* **A pure level at a bounded index.** Suppose $n=s\ell^a$, $(s,\ell)=1,\ell\ge5,\ d\mid s$. Sum the original $Y_U$ over $C_n[s]$, then subtract the translate by a lift of an element of order $\ell$ of $C_n/C_n[s]$. This is a signed sum of $2s$ distinct labels: the two cosets are disjoint. Its only potentially nonzero rational component is of order $\ell^a$, since the quotient is cyclic of order $\ell^a$. The original theorem on large fields of fixed short sums gives a non-torsion sum for all $p$ sufficiently large in terms of $s$, including at integral $J$. This invocation uses a fixed number of original labels and the original theorem's absolute torsion bound for the Mordell marks, or directly its stated primary-support conclusion. It does not assign a variable length a fixed threshold.
* **Two labels at a true pole.** If $s=2$, the top level occurs without an asymptotic threshold for every nonintegral input here. Suppose it does not occur. Each difference of a two-point trace and its order-$\ell$ translate is then torsion, as are all its conjugates. At a true Tate pole use the common cusp chart of the original $p$-neighbors, in which the finite labels have first formal coefficients $\xi\zeta_p^j$, $j\in\mathbf F_p$, and the exceptional label $\infty$ contributes zero at that depth. The fixed scalar $\xi$ and the common denominator in the affine exponent are absorbed in the chart. Reduction preserves the exact order $p$ of $\zeta_p$, since $q\ne p$. The original torsion annihilator $720$ is a unit at $q\ge2p-1$. Thus any torsion relation gives zero sum of its first coefficients. Pick the pair containing $\infty$; its other member gives $\zeta_p^w$ after common scaling. Its order-$\ell$ translate is disjoint and gives $\zeta_p^u+\zeta_p^v$. Both are equal. The nonidentity element of the full projective normalizer fixing $\infty$ is an affine reflection $x\mapsto c-x$: it is a nontrivial involution of the affine group in odd characteristic. Applying this Galois symmetry to the relation before using the same cusp chart gives equality of the inverse sums. With $x=\zeta_p^{u-w},y=\zeta_p^{v-w}$ one has $x+y=x^{-1}+y^{-1}=1$ in the residue field, so $xy=1$, hence $x^2-x+1=0$. This is incompatible with $x^p=1$ since $q>5$ and $p>37$. The two-point trace therefore supplies its pure top character.

The local chart and the height estimate are the previously established results on the entire original orbit; the new input is the integral period constraining their prime-power constituents simultaneously. See the [original finite- and infinite-place sparse-height estimate](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md) and [fixed short sums and simultaneous primary support](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md).

No first-layer assertion here covers an unseen prime-power projection. A zero base period gives no upper bound in (3). The quadratic-twist application below leaves targets outside its prescribed twist class, rotation fields outside its local and class-number hypotheses, and ordinary first layers without the required visibility.

## 5. One translated spectrum when the original target has a quadratic twist at $p$

Keep all original $p,K,n,d,t,D_E,B$ and put $p^*=(-1)^{(p-1)/2}p$, a fundamental discriminant. Suppose $B^{(p^*)}$ over $K$ is isogenous to a rational CM elliptic curve $A$ good at $p$. The $A_{16}$ specialization previously displayed here is excluded by the dyadic argument above. Use the same general $A$, quaternionic $f,P_0,u_K$ as in §§1–2. Let $\beta$ be the quadratic character of $G_K$ given by $K(\sqrt{p^*})/K$. In (1) now count the prime powers $\ell^j>1$ dividing $t$ for which $\chi\beta$ occurs in the **original** rational star for a character $\chi$ of $T$ of exact order $\ell^j$. The resulting integer $Q_E^\beta$ satisfies (2) in place of $Q_E$.

Indeed the Legendre symbol of the cyclotomic determinant of $E[p]$ is the quadratic character of the indicated discriminant, and it factors through the projective representation since scalar determinants are squares. On the full linear nonsplit Cartan its determinant is the finite-field norm, whose composite with the Legendre symbol induces the unique nontrivial quadratic character of $C_n=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The actual projective rotation group here is the **full** $C_n=\operatorname{Gal}(D_E/K)$. Its inertia is the full $C_n$ for $p\equiv1\bmod6$ by §1, also for additive $E$ at $p$; potential supersingularity of $E$ was the input in the inertia theorem. The ring-class group used here is its **quotient** $T=C_n/C_n[d]$. If $d=2$, then $p\equiv7\bmod12$ so $4\mid n$ and the unique order-two element of $C_n$ is a square. Thus $\beta$ factors through $T$ in both cases, remains nontrivial there, and its field is contained in $F$. In particular a twist which is quadratic at $p$ introduces no new base extension for the point comparison inside $D_E$. Under the twist isomorphism over $K(\sqrt{p^*})$ the $G_K$-action on Mordell–Weil points is tensored by this one $\beta$. Applying the $K$-isogeny from $B^{(p^*)}$ to $A$, the nonzero original $\chi\beta$ projection therefore gives a nonzero $\chi$ constituent on $A(K_\chi)\otimes\mathbf C$. The argument of §§1–2 applies with $a_p(A)$, even when $B$ has bad reduction at $p$.

For any matched transfer with $P_0\ne0$, one gets more than an integer bound from the trivial character. The period $P_0$ is the trivial toric period up to a nonzero Haar scalar. Waldspurger and Nekovář A' give

$$
                         L(A/K,1)\ne0,\qquad
                         A(K)\otimes\mathbf Q=0.

$$
Here $\chi=1,\ K_\chi=K$ and $K\ne M$, exactly as required by A'. The original $\beta$-projection would become a nonzero trivial constituent under the twist, in $A(K)\otimes\mathbf Q$. Hence $\beta$ is absent. Applying §4 at $m=2$, $s=n$, proves the denominator bound (8), the full-height bound and the exclusion of every nonintegral second attained layer under this general rank-zero hypothesis. The argument does not infer a rank-zero statement for the original untwisted $B(K)$; its rational $R$ transfers to the quadratic, not the trivial, constituent. No computation over possible original coefficients enters.

At bounded index the translated test does not require a height assumption: if $n=s\ell^a$, $\ell\ge5,\ (\ell,s)=1,\ d\mid s$, then $2d\mid s$ since $t$ is even. Project the *original* array onto exact order $2\ell^a$ by tracing over $C_n[s/2]$ and applying the two differences for elements of orders two and $\ell$ in the quotient of size $2\ell^a$. There are $2s$ distinct labels. The published large-fields theorem forces a nonzero projected point for $p$ sufficiently large depending only on this fixed $s$. That original order contains every faithful character of order $2\ell^a$; twisting by $\beta$ supplies the required order $\ell^a$ on $A$. The resulting integer divisibility is $\ell\mid a_p(A)P_0/u_K$. Since $A$ has CM by $M$ and is good at this split $p$, its Frobenius satisfies $4p=a_p(A)^2+3y^2$ for an integer $y$. Thus $\ell>2\sqrt p$ or $\ell\equiv2\bmod3$ forces $\ell\mid P_0$. The explicit bound $|P_0|\le2h_K$ from §3 belongs to the excluded $A_{16}$ specialization and is not imposed on a general target. The proof uses the actual raw points before taking the bounded trace and makes no claim for a varying number of labels.