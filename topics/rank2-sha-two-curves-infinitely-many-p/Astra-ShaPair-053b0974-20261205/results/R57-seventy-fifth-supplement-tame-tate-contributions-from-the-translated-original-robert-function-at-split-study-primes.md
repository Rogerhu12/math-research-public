# Tame Tate contributions from the translated original Robert function at split study primes

Let $E=E_d$ be either original congruent-number curve, $d=137,219$, over $K=\mathbf Q(i)$. Fix the actual positive function $g=g_{d,F}$ of R57.12, with its full old conductor, $g(O)=1$ and $g(-X)=g(X)^{-1}$. Write $H=(dg/g)/\omega_d$ for $\omega_d=dx/(2y)$. Its polar divisor is nonempty. All zeros and poles of $g$ are fixed prime-to-study torsion after omitting finitely many primes. Its divisor and normalization descend to $K$. For a split good $p$ choose the two CM Frobenius generators $\pi,\bar\pi$, normalized by the actual Grossencharacter of $E$, with $\pi\bar\pi=p$. At the place above $\bar\pi$, $[\bar\pi]$ reduces to arithmetic $p$-power Frobenius on points of $E$.

For either $c=\pi,\bar\pi$ one has the rational identity
$$
                 \prod_{V\in E[c]} g(X+V)=g([c]X).                    \tag{1}
$$
Indeed multiplication by $c$ permutes each signed old divisor, by the CM Galois action on the primitive old marking used to define $g$. Comparing the two divisors gives a constant. Pairing $V$ and $-V$ at $O$ gives constant one. This also fixes the scale at both study places in all the formulas below.

Fix a nontorsion point $A\in E(\mathbf Q)$ with $g(A)$ finite and nonzero and $H(A)\ne0$. Such a point exists among the multiples of either fixed nontorsion point, since the excluded locus is finite. Fix a second nontorsion point $Z\in E(\mathbf Q)$, which may equal $A$. We exclude finitely many split $p$ depending on the fixed data, including the denominators and prime divisors of $g(A)$ and $H(A)$. At every sufficiently large good $p$, the Hasse interval and the rational two-torsion imply $p\nmid\#E(\mathbf F_p)$: a multiple of $p$ in the interval would be the odd number $p$. In particular the unit Frobenius root is not $1\bmod p$. For the local logarithm of $Z$, multiply by the prime-to-$p$ reduction order and divide its logarithm by that same integer. Put $b_p=v_p(\log_d Z/p)$. This is a finite nonnegative integer. Fix any $a\ge1$ and put $m=p^a$.

## A primitive local class in the original representation

Pick a generator $T_a$ of $E[\bar\pi^a]$ and give the generators compatible labels $T_{h-1}=[\bar\pi]T_h$. Let $L_a=K(T_a)$. The inertia at $\bar\pi$ acts through the whole $(\mathcal O_K/\bar\pi^a)^\times$ on $T_a$: the connected group is the height-one Lubin–Tate group for $\bar\pi$. It acts trivially on $E[\pi^a]$, which is étale there. The conjugate assertions hold at $\pi$. Consequently the two full scalar images occur independently in $K(E[m])/K$. For the dual used with the Kummer map it is important to use a compatible **additive** basis, not to identify reduction of dual bases with application of $[\bar\pi]$. Equivalently take generators with $[p]T_a=T_{a-1}$ as bases of the Tate module. This is obtained from the displayed division sequence by multiplying each generator by a scalar unit. All primitive assertions and all Tate orders below are unchanged. Define $T_a^\vee\in\operatorname{Hom}(E[\bar\pi^a],\mathbf Z/m)$ by $T_a^\vee(T_a)=1$. The Weil pairing identifies $\mu_m\otimes T_a^\vee$ inside $E[\pi^a]$, using the polarized dual and keeping this convention at every place. Define
$$
 X_a(A)=\operatorname{Cor}_{L_a/K}
       \big(\kappa_m(g(A+T_a))\otimes T_a^\vee\big)
                  \ \in H^1(K,E[\pi^a]).                              \tag{2}
$$
All evaluations are defined since $A$ is nontorsion and the old divisor and $T_a$ are torsion. Changing the choice of $T_a$ together with its dual leaves the corestriction unchanged, by Galois conjugacy.

At the place $\bar\pi$, the reduction of (2) modulo $p$ is a unit multiple of $X_1([\bar\pi]^{a-1}A)$ with its bottom generator. To see this without dividing by a degree, reduce the tensor before corestricting. With $[p]$-compatible bases the reduced coefficient is the bottom dual. The $p^{a-1}$ conjugates over the bottom field are exactly the translations of $T_a$ by $E[\bar\pi^{a-1}]$. Their product is $g([\bar\pi]^{a-1} A+[\bar\pi]^{a-1}T_a)$ by (1). The new bottom generator is a unit times $[p]^{a-1}T_a$, explaining the common invertible scalar. The point $B=[\bar\pi]^{a-1}A$ reduces to $\bar A$ in $\mathbf F_p$.

Over the bottom division field at $\bar\pi$, use $t=-x/y$ as formal parameter, with $dt/\omega_d=1$ at $O$. Then $v_p(t(T_1))=1/(p-1)$. Restricting $X_1(B)$ gives the Kummer class of
$$
        U(B)=\prod_{j\in\mathbf F_p^\times}g(B+[j]T_1)^{e_j},
        \qquad e_j\equiv j^{-1}\pmod p,
$$
times the fixed bottom dual. Choose opposite centered integer lifts so that $\sum e_j=0$. Taylor expansion gives
$$
 U(B)\equiv 1-H(B)t(T_1)\pmod {t(T_1)^2},
$$
since $\sum j e_j\equiv-1$. A unit whose residue is $1$ and whose first term has this nonzero coefficient cannot be a $p$th power: a $p$th root must reduce to $1$, and its $p$th power is $1$ modulo $t^2$. Thus (2) is primitive at $\bar\pi$ for every $a$.

At $\pi$ the field $L_a$ is unramified locally. The reduction of $A$ has prime-to-$p$ order, the old zero and pole support has prime-to-$p$ order, and the reduction of $T_a$ has exact order $m$. Their sum avoids this support. The Kummer unit over the unramified extension, tensored by the unramified dual, defines a finite-flat class on the connected $\pi$ line. So does its corestriction. At $\bar\pi$ the étale $\pi$ line has no unramified cohomology, since its Frobenius minus one is invertible. Its Cartier dual, the connected $\bar\pi$ line, has finite subgroup $E(K_{\bar\pi})/\bar\pi^a$ of order $m$, cyclic by the formal logarithm and the prime-to-$p$ reduction group. Local Tate duality and the annihilator property of the finite subgroups give a perfect cyclic pairing of the full étale cohomology with this connected finite group. For clarity, the full étale cohomology has order $m$ by the local Euler characteristic formula: both the étale module and its connected Cartier dual have no rational invariants modulo $p$. Reduction from level $a$ to level one is compatible with this cyclic structure, also by local duality, or by the exact sequences and the vanishing of $H^2$ for the étale-quotient kernels. Thus the local invariant of $X_a(A)\cup\kappa_{\bar\pi^a}Z$ at $\bar\pi$ has exact order
$$
                          p^{\max(0,a-b_p)}.                           \tag{3}
$$
This class uses the original elliptic Weil pairing, with target $H^2(K,\mu_m)$. The contribution at $\pi$ vanishes by the two finite local conditions.

## Forced split contributions

Away from $p$ and a fixed finite set of primes of bad reduction or old support, the division field is unramified and the original function has good horizontal zero and pole sections. Kummer classes of units there are unramified. At the fixed exceptional primes the local elliptic cohomology $H^1(K_v,E[\pi^a])$ is zero for every sufficiently large study prime and every $a$: after a fixed finite extension of degree prime to $p$ giving good reduction, Frobenius minus one on $E[p]$ and its Cartier dual is invertible once the fixed residue group order is prime to $p$. Local duality and the local Euler characteristic away from $p$ give the assertion; restriction is injective. There is no complex-place contribution.

If $a>b_p$, global Brauer reciprocity and (3) therefore give a good nonstudy prime $\mathfrak q$ at which the same actual local Tate pairing has order **at least** $p^{a-b_p}$. Indeed the sum of elements of any smaller order still has smaller order. Necessarily $g(A+T_a)$ has nonzero valuation above $\mathfrak q$ for some division label, so in good reduction
$$
                   A+[u]T_a=S                                         \tag{4}
$$
for a point $S$ of the genuine old divisor and $u$ a scalar unit. At an inert rational prime $q$, rational Frobenius preserves $A$ and interchanges the two distinct CM axes. Applying it to (4) and separating prime-to-$p$ and $p$ parts gives $S^q=S$ and $([u]T_a)^q=[u]T_a$, impossible for a nonzero vector on a single axis. Hence $q$ splits in $K$. At the degree-one prime $\mathfrak q$ Frobenius fixes the old point and the primitive $\bar\pi^a$ label, so
$$
              \psi_d(\mathfrak q)\equiv1\pmod{\bar\pi^a}.
$$
In particular the two roots of the local Hecke polynomial are $1$ and $q$ modulo $m$ at the chosen $\bar\pi$-embedding, and $a_q(E_d)\equiv q+1\bmod m$. The single-axis argument imposes no congruence $q\equiv1\bmod m$. Semisimple level-raising hypotheses can require further conditions such as $q\not\equiv\pm1\bmod p$, a specified inertness in a Heegner field and compatible old signs. This trace computation alone does not check them.

When $Z=A$ and $r=v_{\bar\pi}(\psi_d(\mathfrak q)-1)$, the $\bar\pi$-primary part of $\bar A$ in the residue group has exact order $p^a$ by (4). That primary group is cyclic of order $p^r$, since the Tate module on this CM line has rank one. Its image modulo $\bar\pi^a$ has order $p^{\max(0,2a-r)}$. Consequently the detected pairing forces $a\le r\le a+b_p$. With fixed $A$, (4) also implies $[\bar\pi^a]A=[\bar\pi^a]S$ after reduction. Multiplying by the fixed order of the old support, the resulting nonzero rational-over-$K$ point reduces to $O$. The logarithmic norm of the denominator ideal of its $x$-coordinate is bounded by $O_{E,A,F}(p^a)$, from $\widehat h([\bar\pi^a]A)=p^a\widehat h(A)$, so $\log q=O_{E,A,F}(p^a)$. This is not a polynomial bound on $q$.

Formula (1) supplies the full transfer from one layer to the next with center changed from $A$ to $[\bar\pi]A$. A single fixed nontorsion center therefore does not furnish the norm-compatible Robert system at $O$. The primitive $\bar\pi$ component of (2) is locally relaxed. Equation (3) uses the given Mordell–Weil point; neither (2) nor its detected tame residue has been identified with the original Kolyvagin class or a nonzero original angular sum. The registered [R189 theorem and its density-tail corollary](R189-bounded-local-logarithmic-depth-for-fixed-points-on-the-square-cm-curves.md), applied to the fixed original points on a prescribed positive-density split ray after a density loss, also give a uniform admissible $a$ there. That theorem bounds depth by a sufficiently large fixed integer; it does not assert a unit elliptic logarithm.

The local duality used here is Tate duality for finite modules, the Kummer finite-subgroup annihilator theorem and the sum of local Brauer invariants; see J. S. Milne, *Arithmetic Duality Theorems*, second edition, I.2.3 (finite local duality), I.2.8 (local Euler characteristic), and III.1.4 (the exact finite-flat annihilators). The usual Kummer image at good reduction equals the finite-flat image by the integral Kummer sequence and Lang's theorem for the special fiber. The sum of local invariants is the global class-field-theory reciprocity map. Primary text: https://www.jmilne.org/math/Books/adt.html . The analytic and study-uniformizer conventions for the positive function are those of R57.12 and the connected-division calculation for the original angular row.

## Two primitive division axes and the auxiliary determinant

One can impose the determinant condition on the tame support by a second genuine division label. The center in this assertion is a multiple of one fixed rational point. It may vary with $p,a$. Fix a nontorsion $A_0\in E(\mathbf Q)$ and now take the pairing point $Z=A_0$ throughout. Let $W_a$ generate $E[\pi^a]$ and use the **same** original function, old marks and $\bar\pi$-dual as before. Put
$$
 Y_a(A)=\operatorname{Cor}_{K(E[m])/K}
       \big(\kappa_m(g(A+T_a+W_a))\otimes T_a^\vee\big)
                        \in H^1(K,E[\pi^a]).                          \tag{5}
$$
The independence of the two inertia images proved above means that the norm over the $W_a$-labels is an exact product over all primitive points of $E[\pi^a]$, once each. By (1) this replaces $g(A+T_a+W_a)$ by
$$
   \frac{g([\pi^a](A+T_a))}
        {g([\pi^{a-1}](A+T_a))}.                                     \tag{6}
$$
In particular the denominator corresponds precisely to the omitted imprimitive points. When changing the argument from $T_a$ to $cT_a$ with $c$ a scalar unit on that line while keeping the input dual fixed, the resulting corestriction is $c$ times the one using the matching generator and dual. Hence (5) equals the difference of (2) at centers $[\pi^a]A$ and $[\pi^{a-1}]A$, weighted by the respective scalars $\pi^a,\pi^{a-1}$ on $E[\bar\pi^a]$.

Write $\alpha$ for the image of $\pi$ in the $\bar\pi$-adic completion. Using (6) before the bottom transfer shows that the coefficient of the bottom formal parameter governing primitivity at $\bar\pi$, up to a common scalar unit and sign, is
$$
        \bar\alpha H([p]X)-H(X),\qquad
               X=[p^{a-1}]\bar A\in E(\mathbf F_p).                    \tag{7}
$$
Indeed $[\bar\pi]$ fixes all rational points in characteristic $p$ and $[\pi]$ there acts as integer multiplication by $p$. The reduction of $\alpha$ equals $a_p(E)\bmod p$. Formula (7) applies when both centers avoid the reduced old divisor. At the other study place $L_a$ is unramified locally, and (6) is a unit there if $A$ is rational: both numerator and denominator points have a nonzero étale $T_a$-component and a prime-to-$p$ component, because $\pi$ acts invertibly on the étale $\bar\pi$-line. Equivalently the original point reduces to $\bar A+\bar T_a$, since $W_a$ is connected there. This proves the finite condition at $\pi$ even though the full two-axis field may itself be ramified.

Here (7) can be made nonzero for all $a$ and a density-one subset of split study primes. The fixed map
$$
        \Phi:E\longrightarrow\mathbf P^1,\qquad
                     \Phi=[H:H\circ[2]]
$$
is nonconstant. Otherwise $H\circ[2]$ would be a scalar multiple of $H$, whereas the pullback polar divisor has quadruple the positive degree. Remove finitely many study primes so that the reduced map has degree at most the fixed $D=\deg\Phi$ and is nonconstant. Let $C=\langle\bar A_0\rangle\subset E(\mathbf F_p)$. Its order tends to infinity as $p$ tends to infinity, since bounded order forces the reduction of one fixed nonzero multiple of $A_0$ to be $O$. Multiplication by $p$ permutes $C$ and multiplication by $2$ on $C$ has kernel of size at most two.

Choose $X_0\in C$ so that $[p]^jX_0$ and $[2][p]^j X_0$ all avoid the fixed old support and the zero and pole loci of $H$ for $0\le j\le D$. This removes only a fixed number of points from $C$, by the two fiber bounds just given. If the difference in (7) were zero for all the admissible arguments $[p]^jX_0$ and $[2][p]^j X_0$ for $0\le j<D$, the $D+1$ points $[p]^jX_0$ would all have the same $\Phi$-value, with both coordinates defined and nonzero. Two of them would be equal, and iteration of (7) on their intervening segment would give $\bar\alpha^h=1$ for some $1\le h\le D$.

The exceptional primes up to $x$ for which this last congruence holds are $O_{D}(\sqrt x\log(2x))$. Indeed $|a_p|\le2\sqrt x$, and $a_p$ is even, so $a_p^h-1$ never vanishes. For each integer in the trace range the number of prime divisors of their product over $1\le h\le D$ is $O_D(\log(2x))$. The union for the two fixed curves has the same density-zero bound. For every other large split $p$ an $X$ with nonzero (7) exists for each curve. For any $a$ choose $A=[k]A_0$ with $[p^{a-1}]\bar A=X$. One may take $p\nmid k$ and $0<k\le 2\#C$ by changing a representative by $\#C$ when necessary. Thus (5) is primitive at $\bar\pi$ at every chosen precision, even with the pairing point $A_0$ fixed. No choice of independent point on the full reduction of $E$ entered the argument.

The Tate pairing with $A_0$ has exact order (3) at $\bar\pi$ and vanishes at $\pi$. The same conclusion on the rational study completion holds for the class obtained by including $E[\pi^a]$ in $E[m]$ and then corestricting to $\mathbf Q$. At split $p$ the two local corestriction terms come from the two places. The finite term pairs to zero with a rational Kummer point, and the other has order (3). Replacing the $\bar\pi^a$-division Kummer point by the $\bar\pi$-component of its $[m]$-division class multiplies it by $\pi^{-a}$, a unit on that component. Therefore the rational computation preserves the order. The same rational descent statement applies to (2).

For $a>b_p$ rational reciprocity now forces a good nonstudy rational prime $q$ with a local contribution of order at least $p^{a-b_p}$. The contribution requires nonunit valuation for some true term at a prime of the full division field, so the good reduction satisfies
$$
                      A+[u]T_a+[v]W_a=S,\qquad u,v\ \mathrm{units},   \tag{8}
$$
for an actual old zero or pole. The rational point $A$ and uniqueness of the primary decomposition imply that rational Frobenius fixes separately $S$ and $[u]T_a+[v]W_a$. In fact the full dyadic old marking rules out every inert $q$, even though the primitivity of both $p$-axes alone would permit $q\equiv-1\bmod m$. Indeed $F$ has dyadic part $(1+i)^3$. The dyadic part $S_2$ of any primitive $F$-point has order four and $[2]S_2=(0,0)$, the unique nonzero point of $E[1+i]$. Rational Frobenius fixes $S_2$ since it fixes $S$. At an inert $q$ this is impossible. The doubling formula is
$$
                  x([2]P)=\left(\frac{x(P)^2+d^2}{2y(P)}\right)^2 .
$$
Thus halving $(0,0)$ over $\mathbf F_q$ requires a square root of $-1$. This argument uses $q\nmid 2d$ and the actual native twist.

It follows that every genuine contributing prime $q$ splits in $K$. Frobenius there preserves both CM axes, and (8) forces it to fix a primitive generator of each. It is the identity on $E[m]$, so $q\equiv1\bmod m$ and $a_q(E)\equiv2\bmod m$. In fact it acts trivially on $E[F]$ since it fixes the primitive old $F$-label $S$. Both $p$-primary CM components of the rational reduction of $A$, and hence of $A_0$ since $p\nmid k$, have exact order $p^a$. The same cyclic calculation as for (4), now in each of the two axes, bounds the minimum of the two valuations $v_\pi(\psi_d(\mathfrak q)-1),v_{\bar\pi}(\psi_d(\mathfrak q)-1)$ between $a$ and $a+b_p$. Their product condition does not determine $v_p(q-1)$. With rational descent, the detected order implies at least one of the two local summands has that order. For either summand the finite order is bounded by that of the indicated residue-group Kummer of $A_0$.

All these witnesses arise from the original marked elliptic function evaluated on a translated divisor. They give nonzero local Tate invariants of explicitly constructed relaxed classes. The residual Frobenius in (8) is scalar on the full study-level representation, so the distinct-root hypothesis in a semisimple signed level-raising argument cannot be obtained from this witness. No identification with a normalized global raised Euler class, or nonvanishing of an original two-angle moment, has been established.

## The fixed 311 filter on the original full old marking

One can enforce the fixed integer $1244$ in the determinant alternatives above with no change to the original double-angle test up to a specified unit. Use the precise common R57.12 modulus $F$, a generator of $((1+i)^3\cdot137\cdot219)$, and take
$$
    g_{311}(X)=\prod_{0\ne V\in E[311]}g(X+V)
           =\frac{g([-311]X)}{g(X)},\qquad
    H_{311}(X)=-311H([-311]X)-H(X).                                  \tag{9}
$$
The equality follows by the same divisor and $O$-normalization argument as (1): $311$ is inert and its CM Frobenius over $K$ is $[-311]$, so this generator preserves the positive and negative old packets. The fixed function has value one at $O$ and is inverted by $[-1]$. Its zeros and poles are exactly $S-V$, with $S$ running over the original signed supports and $0\ne V\in E[311]$. All these pairs are disjoint because their orders are coprime. In particular its logarithmic derivative is nonconstant and the two study norm identities hold, either by (1) and commutation or directly by the permutation of 311-labels.

For every original auxiliary pair $s,\ell$ different from 311 and every choice of the actual two projective angles, rational $-311$ permutes each punctured torsion grid and leaves its weight unchanged. The two-angle sum of $H_{311}$ on $P_x+Q_y$ is therefore exactly $-312$ times the two-angle sum of $H$. This is an equality for integer lifts taken as functions of the respective angle; it holds modulo $p^a$ without making such choices. It preserves the positive old projector on each native curve, and the fixed factor is a unit for $p\nmid312$.

Apply (5)–(8) with (9), using its own fixed map $\Phi$. At every contributing $q$ rational Frobenius fixes $S-V$ and hence separately fixes $S$ and the nonzero $311$-torsion point $V$. Each $S$ from an original primitive $F$-label has additive order $4\cdot137\cdot219$. In particular the same dyadic halving obstruction still forces $q$ split in $K$. Its Frobenius scalar $\psi_d(\mathfrak q)$ fixes a primitive $F$-label and a nonzero $311$-label; because $311$ is inert in $K$, the latter generates the free module of rank one over $\mathcal O_K/311$. Consequently
$$
                \psi_d(\mathfrak q)\equiv 1\pmod{311F},\qquad
                q\equiv1\pmod {1244\cdot137\cdot219},\qquad
                q\equiv1\pmod {p^a}.
$$
For the factor $4$ in the rational congruence one can simply use that the good odd prime splits in $\mathbf Q(i)$. The single-axis version can likewise use $g_{311}$, retaining only its single study-axis Frobenius congruence. In particular inserting the prime 311 preserves the full mixed angular test but cannot produce a witness on its inert auxiliary ray from this rational-center construction.

There is a further sign obstruction to shifting the center by the dyadic half alone. Put $C_0=(0,0)$ and choose a primitive $P_2\in E[(1+i)^3]$ with $2P_2=C_0$. Translation of the old index $t$ by the unique nonzero $1+i$-torsion changes its dyadic residue modulo $(1+i)^3$ to $-t$ and leaves every odd component unchanged. Its old character is multiplied by $-1$, so the actual old divisor changes sign and $g(X+C_0)$ is a constant divided by $g(X)$. On $E_1:y^2=x^3-x$ the dyadic points over $C_0$ have $x=\pm i$, $y^2=\mp2i$, and are defined over $K$. Scaling to $E_d$ puts them over $K(\sqrt d)$, with the nontrivial automorphism carrying $P_2$ to $-P_2=P_2+C_0$. Over $K(E[m])$ that automorphism can be chosen to fix the full $p$-torsion: the two independent study inertia groups already generate its Galois group over $K$ and the old quadratic extension is unramified at $p$. Thus the norm of $g(X+P_2)$ at a rational center is constant in $X$. A constant contributes zero after the sum over the primitive study label against its additive dual ($-1$ negates that dual). Retaining the antisymmetric trace instead changes the original target by the quadratic character of $K(\sqrt d)/K$.

Finally, choosing different tame division centers does not formally repair the missing Euler norm relation on the original ray field. For instance, take a sufficiently large inert Gaussian auxiliary $q$, prime to the index of a fixed nontorsion $A$ in its saturated cyclic $\mathcal O_K$-line. Over $K(E[q])$ the translation subgroup on $[q]^{-1}A$ is all of $E[q]$. The CM inertia is the full nonsplit Cartan at this good inert prime; in particular it contains the central scalar $-1$, which kills $H^1$ of its image on $E[q]$, and the module is irreducible. Kummer injectivity shows that the translation subgroup is nonzero, since $A\notin[q]E(K)$, and irreducibility makes it full. Consequently the product over translations of the value at $A_q+T$, for $[q]A_q=A$ and $T\in E[q]$, is independent of $T$. Every summand is merely permuted when $T$ changes. Thus taking the plain norm back to that ray field loses this labelled angular dependence. This observation concerns the single multiplicative factor and gives no cancellation claim for nonlinear couplings with other moving labels.
