# R1746 — The actual Heegner point is a unit times the integral Pfaffian over every acyclic split field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)。以下保留全部证明正文。

# The actual Heegner point is a unit times the integral Pfaffian over every acyclic split field

Use the fixed curve $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and change the auxiliary field to $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$. Take **all sufficiently large** $p$ splitting in $K$ and $F$. Write
$$
  S=\operatorname{Sel}_p(E/\mathbf Q),\qquad d=\dim S,\qquad
  W=\operatorname{Sel}_p(E/F)=S\oplus\mathbf F_p T_-.
$$
Here $d\ge2$ is even without any upper bound relative to $p$. The negative twists have analytic rank one and finite usual group by [the negative-row calculation](R1633-two-forced-zero-rows-and-two-rank-one-negative-rows.md), giving the negative point generator and vanishing negative primary at these $p$. All bad primes $2,3,5$ split in both fields, by the discriminants modulo $8,3,5$. Thus we can use results under the classical Heegner hypothesis here.

Let $D/F$ be any finite abelian $p$-subextension of ring class fields of squarefree conductor $c$ on good primes $q$ split in $F$, with $q\ne p$, $p\mid q-1$, $p\nmid a_q-2$. Include $D=F$. Write $F_m$ for the anticyclotomic layer of degree $p^m$, $L_m=DF_m$, $G=\operatorname{Gal}(D/F)$, and $R_D=\mathbf Z_p[G][[X]]$ for $X=\gamma-1$ with $\gamma$ a wild generator. Use the [compatible alternating presentation](../notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md) of the inverse limit by trace of the ordinary compact Selmer groups of $L_m$. Write $A_D$ for its matrix of size $d+1$ and $f_D$ for the signed column of submaximal Pfaffians.

There is a simultaneous choice of presentations for all $D$, compatible under passage to subfields, such that the unit-root Heegner system $Z_D$ and the conductor-$c$ Heegner point $P_D$ traced to $D$ have parameters
$$
 \boxed{\qquad
       Z_D=u_D f_D,\qquad P_D=v_D f_D(0),\qquad
       u_D\in R_D^\times,\quad v_D\in\mathbf Z_p[G]^\times .
       \qquad}                                                       \tag{1}
$$
Thus the Pfaffian itself is represented by completed points. Its image at a characteristic-zero character is nonzero exactly when the specialized matrix has kernel dimension one, by the rank test on Pfaffians. This applies also to the actual trace at its exact positive wild level since the old term of the regularization disappears. The argument uses a rational theorem in one variable and proves the integral divisibility by adjoining fresh split conductors, without a surjectivity requirement on the residual representation.

## Heegner systems and one-variable inputs

Choose a fixed parametrization from $X_0(24300)$ taking infinity to zero. Omit primes dividing fixed isogeny and parametrization factors. Use an ideal of the maximal order of norm $24300$ with cyclic quotient and compatible CM markings. The units are $\{\pm1\}$ and the class number is prime to $p$ after fixed exclusions. By the ring class exact sequence the $p$-parts at distinct primes give independent factors including the wild limit. On adding a new split prime $q$ the trace relation has operator
$$
                         a_q-\Phi_q-\Phi_q^{-1},                    \tag{2}
$$
for either horizontal Frobenius $\Phi_q$. Indeed the two horizontal neighbors are removed from the Hecke correspondence, and the remaining $q-1$ neighbors form the kernel orbit. The descending paths at the different primes may be chosen independently by taking the quotient by the product of the coprime kernels. The relations hold on degree-zero divisors based at infinity. Changes by translates are units, as is (2) by augmentation modulo $p$.

Let $\alpha$ be the unit root of $t^2-a_p t+p$. Write $Y_j$ for the point of conductor $cp^{j+1}$ traced to $L_j$ for $j\ge0$, and $Y_{-1}=P_D$. At $j\ge1$ take $\alpha^{-j}(Y_j-\alpha^{-1}Y_{j-1})$. Above level one the trace of $Y_j$ to the preceding level is $a_pY_{j-1}-Y_{j-2}$ by the unique upward neighbor. At level one it is $a_pY_0-(p-1)Y_{-1}$ since the first orbit from $c$ to $cp$ has size $p-1$. Thus these regularizations give a compatible $Z_D$ with
$$
                   Z_D(0)=(\alpha+\alpha^{-1}-\Phi_p-\Phi_p^{-1})P_D.      \tag{3}
$$
The multiplier is a unit since $a_p\not\equiv1\bmod p$. Indeed the Hasse interval and rational three-torsion exclude $\#E(\mathbf F_p)=p$ for large $p$. A further fixed power of $\alpha$ throughout is harmless. Relation (2) applies also to the regularizations.

For $D=F$ put $\Lambda=\mathbf Z_p[[X]]$, let $\mathcal H$ be the compact inverse limit and $\mathcal X$ the Pontryagin dual of usual discrete Selmer in the tower. We use
$$
 \begin{split}
 &\operatorname{rank}_\Lambda\mathcal H=\operatorname{rank}_\Lambda\mathcal X=1,\quad
 \operatorname{char}(\mathcal X_{\rm tor})=
    \operatorname{char}(\mathcal H/\Lambda Z_F)^2
                              \quad\text{in }\Lambda[1/p],\\
 &Z_F\notin p\mathcal H .                                           \tag{4}
 \end{split}
$$
The first assertion is Burungale–Castella–Skinner, [*Base change and Iwasawa main conjectures for GL2*](https://web.math.ucsb.edu/~castella/BCS.pdf), Theorem 1.2.2(a). For the second, the regularized Heegner class maps after ordinary localization and unramified scalar extension under the **integral** logarithm to the square-root BDP function times a unit by Burungale–Castella–Kim, [*A proof of Perrin-Riou's Heegner point main conjecture*](https://arxiv.org/pdf/1908.09512), Theorem 4.4, equation (14). Here $N^-=1$, so this is the weight-two case of Castella–Hsieh, [*Heegner cycles and $p$-adic $L$-functions*](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf), Theorem 5.7. The BDP function has $\mu=0$ by Burungale–Castella–Skinner, Proposition 4.2.2, applying [Hsieh, Theorem B](https://www.math.ntu.edu.tw/~mlhsieh/research/VBDP.pdf). Squaring the function in the full-function convention preserves this assertion. Global divisibility by $p$ would imply divisibility of the logarithm, a contradiction.

Indeed the discriminant is odd and different from $-3$, all bad primes and $p$ split in $F$, and good reduction is ordinary since $p$ splits in $K$. Absolute irreducibility holds even over $F$. Over $FK$ the two CM lines are distinct by ordinary inertia over $p$, with characters cyclotomic and trivial. An element of $G_F$ outside $G_{FK}$ interchanges them. We use no stronger main-conjecture statement assuming surjectivity. For the class identifications work on the optimal quotient with differential normalized by the newform, since the fixed isogeny, modular degree and differential comparison factors are units for sufficiently large $p$. The weight-two stabilization uses the downward point minus $\alpha^{-1}$ times the preceding point with a unit-root power, followed by trace to the anticyclotomic layer. The entire class group part and torsion part at $p$ are traced in both descriptions and have orders prime to $p$. Replacing averages by traces also preserves primitivity.

## Simultaneous graph and the fresh conductors

At each finite precision $p^b$ use the [integral graph](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) with the [ordinary condition above $p$](../notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md). The residual division group is the full CM normalizer for large $p$ by the two inertia factors over $FK$ and interchange. Hence there are no coefficient invariants and the auxiliary translations are available by the scalar-weight argument. The bad primes are unramified in the extensions and we exclude the fixed component primes. At $p$ the residual étale eigenvalue differs from one. At $q\mid c$ both the module and its dual have no invariants and thus zero local cohomology through degree two, also after the allowed $p$-extensions. Coefficient projections preserve all finite conditions. The signed graph matrix is alternating with positive block even and mixed column odd for simultaneous inversion.

Take the countable collection of finite fields, wild layers and precisions here. For each finite subcollection pass to a common compositum and the maximum precision, make the graph there and project it. All smaller relaxed parameters lift and projecting their solutions gives the unique relaxed solutions with the projected parameters. Thus the matrices project and the identifications of their kernels with the finite Selmer groups commute with trace and with lowering the coefficient precision. Restriction inserts the subgroup norm and inclusion of coefficients inserts the corresponding power of $p$, as seen on split local coordinates. All choices of finite matrices and kernel identifications at a fixed level and precision form a finite set. A diagonal subsequence gives compatible choices everywhere. This gives $A_D,f_D$ by inverse limit with $\ker A_D$ the compact inverse limit. The first two terms of projections to any set of fresh conductors are the intrinsic first and second lifting obstructions in each projected graph, by [the alternating matrix proof](../notes/2026-12-10-an-alternating-matrix-over-the-full-split-group-algebra-with-the-prescribed-first-two-blocks.md).

Fix $D,m,b$. Put
$$
       R=(\mathbf Z/p^b)[\operatorname{Gal}(L_m/F)],\qquad
       \mathfrak n=\operatorname{rad}R,\qquad \mathfrak n^t=0.
$$
Choose $N>2t$ and $B$ so large that $p^b\mid {p^B\choose j}$ for all $1\le j<N$. Choose finitely many fresh acyclic split primes giving degree-$p^B$ factors as in [the codimension-three construction](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md). We use just the following property. With $Y_i=(\sigma_i-\sigma_i^{-1})/2$ for the new generators, reduce the enlarged matrix modulo $\mathfrak n$. Retain the terms of degree two in the positive block, degree one in the last column and row, and zero on the bottom diagonal. The resulting matrix $A_0$ over $\mathbf F_p[\mathbf Y]$ has submaximal Pfaffians without a common nonunit factor.

Here are the class-number details. The first rows on $S$ are arbitrary by [the split functional prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md), and [the mixed second obstruction](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md) is onto alternating forms on the first-row kernel at every nonzero geometric direction after adding sufficiently many fresh coordinates. In those proofs replace a generator of each specified split prime ideal by a generator of its class-number power. In a $p$-quotient the class-number power vanishes exactly when the class vanishes. The $p$-parts of the ring class groups are precisely the independent local unit quotients as above. Thus the fixed splitting conditions use radicals of these new ratios of generators to conjugates. They retain scalar weight two, whereas elliptic translations have weight one and the old abelian fields weight zero. One may take Frobenius $-1$ on $E[p^B]$ splitting the old abelian fields as needed. The prime-to-$p$ scalar lifts with trivial image in any $p$-quotient, and radical corrections have distinct scalar weight. The commutators prescribing first rows and triple commutators prescribing mixed forms fix those conditions. This proves the same prescriptions. For $d\ge4$ the projective intersection argument of the codimension-three construction gives the property. For $d=2$ two independent first rows suffice, since the two positive Pfaffian entries are independent linear forms.

## Integral divisibility before using the rational equality

In the enlarged graph truncate the new variables in total degree $N$, permitted over $R$ by the binomial choice of $B$ and the formal changes of variables with linear coefficient one. Take a formal alternating lift $\mathcal A$ over $R[[\mathbf Y]]$ of this truncation and its signed Pfaffian column $f$. Then
$$
   \mathcal A x=0\bmod(\mathbf Y)^N
   \quad\Longrightarrow\quad x\in fR[[\mathbf Y]]+((\mathbf Y)^{N-2t})^{d+1}.
                                                                    \tag{5}
$$
Indeed modulo $\mathfrak n$ the degrees of the initial entries of $\mathcal A$ are bounded below by $w_i+w_j$ with $w_i=1$ on positive indices and $w_{d+1}=0$. The initial matrix in these weights is $A_0$. Its polynomial kernel is generated by its Pfaffian vector by unique factorization and absence of a common factor. Comparing the least order $\min_i(\deg_{\rm initial}x_i+w_i)$ below $N-1$, subtract an appropriate homogeneous multiple of $f$ to raise that order. Iteration leaves a remainder of degree at least $N-2$. This works with coefficients in any vector space over the residue field. Inductively if the current remainder is in $\mathfrak n^j$ up to terms of degree $N-2j$, work in $\mathfrak n^j/\mathfrak n^{j+1}$ at that precision. The kernel equation holds since earlier subtractions are multiples of $f$ and $\mathcal A f=0$. Lift the successive multipliers in $\mathfrak n^j$ to leave a remainder in $\mathfrak n^{j+1}$ up to terms of degree $N-2j-2$. This proves (5).

Use $x$ from the actual enlarged Heegner system. Specialization at $\mathbf Y=0$ is trace to $L_m$, hence gives the old point system times a unit by (2), while the Pfaffian specializes exactly. Thus $Z_D\in R f_D$ in every finite projection. Compactness gives
$$
                           Z_D=c_D f_D,\qquad c_D\in R_D,             \tag{6}
$$
since any finite set of such congruences can be solved at a common higher precision and level.

## The one-variable comparison and return to every finite group ring

For $D=F$, the dual $\mathcal X$ has presentation by $A_F$ up to transpose and inversion. Indeed at finite precision and level dualize the finite kernel by the perfect group-algebra pairing given by extracting the identity coefficient after multiplication and dividing by $p^b$ in $\mathbf Q/\mathbf Z$. This gives the cokernel of the transpose, with inversion for contragredient action. The duals of restriction and coefficient inclusion are group-ring projection and coefficient reduction by the norm and coefficient insertions above. Their inverse limit is the asserted cokernel by compactness. The direct limit on the Selmer side is ordinary discrete Selmer since local conditions are point conditions and there is no global $p$-torsion. Transpose and inversion preserve the isomorphism type here by alternation and the reflection sign matrix conjugating $A_F$ to its inversion.

Let $g$ be the greatest common divisor of the entries of $f_F$ in $\Lambda$. The column is nonzero by (4) and (6), and $\mathcal H=\Lambda(f_F/g)$ by rank and unique factorization. Moreover $\operatorname{char}(\mathcal X_{\rm tor})=(g^2)$. Indeed localize at each height-one prime and use the order of the maximal nonzero minors for the torsion length over that discrete valuation ring. The minors of size $d$ are the pairwise products of the signed Pfaffians up to signs, by the odd alternating adjugate identity. By (6) the characteristic ideal of $\mathcal H/\Lambda Z_F$ is $(c_F g)$. The first equality of (4) makes $c_F$ a unit in $\Lambda[1/p]$. Since it is integral and $Z_F\notin p\mathcal H$, it is a unit in $\Lambda$ and $p\nmid g$. This also gives the integral characteristic equality over $\Lambda$.

Now project (6) for any $D$ to $\Lambda$ by tame augmentation. The left side becomes $Z_F$ times a product of units (2), and $f_D$ becomes $f_F$. Cancelling a nonzero coordinate shows that the image of $c_D$ is a unit. The ring $R_D$ is local with maximal ideal generated by $p,X$ and tame augmentation, so $c_D$ is itself a unit. Equation (3) proves (1) for $P_D$.

This identifies actual Heegner orbits with the compact Pfaffian orbits. It still allows a higher-order zero at full augmentation. The first possible integral degree in tame variables is one plus the corank of the original usual primary.
