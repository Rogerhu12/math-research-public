# A virtual-unit criterion for one further literal own-prime depth, with finitely many local reference curves for each prime

**Status.** Proved. The test is conditional on a concrete nonzero local evaluation on a virtual unit of the actual projective field. It does not assert that every such field supplies that unit.

Use [the own-prime type-tangent quotient](R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit.md). Let $E_0,p,h,F,G,W,K$ be its original data, with nonquadratic own-prime potentially good reduction of defect $e\in\{3,4,6\}$. Fix $S$ containing every shallow pole. Put
$$
 V_S=\{\alpha\in F^\times:\ v_{\mathfrak l}(\alpha)\in p\mathbf Z
    \text{ for every finite }\mathfrak l,\quad
    \alpha\in F_w^{\times p}\text{ for }w\mid S\}/F^{\times p}.
$$
Write $M_p=\bigoplus_{w\mid p}\mathcal O_{F_w}^{\times}/(\mathcal O_{F_w}^{\times})^p$ and $\operatorname{loc}_p V_S\subseteq M_p$ for its localization. Unit classes at $p$ are unambiguously the kernel of the valuation map on local multiplicative groups modulo $p$th powers.

There is a nonzero $G$-equivariant local unit map $\ell:M_p\to W$, depending up to $\mathbf F_p^\times$ on the marked residual representation at $p$ and its tame type. It can be obtained from the $p^2$-torsion of one of at most twelve rational reference curves specified below for the given $p$. Then the kernel of $C_S^{W,\tau}\to e_WC_S$ is one $W$ if and only if
$$
                             \ell(\operatorname{loc}_p V_S)=0.          \tag{1}
$$
In particular, if any $\alpha\in V_S$ has nonzero evaluation, the actual first exit splits at every $p$ place and
$$
 \begin{cases}
 v_p(j(E_0))\ge 3(h+1),& e=3,6,\\
 v_p(j(E_0)-1728)\ge 2(h+1),& e=4 .
 \end{cases}                                                          \tag{2}
$$
Failure of the applicable divisibility in (2) therefore forces (1) for **all** such virtual units. When (1) holds, the one-copy enlargement is available whether or not the particular first exit uses it.

## The local reference

Write a $p$-minimal short Weierstrass equation $y^2=x^3+A x+B$ for $E_0$ over $\mathbf Q_p$. Let $\delta=v_p(\Delta)$. For $e=3,6$ one has $\delta\in\{2,4,8,10\}$, $v_p(B)=\delta/2$ and $v_p(j)>0$; for $e=4$ one has $\delta\in\{3,9\}$, $v_p(A)=\delta/3$ and $v_p(j-1728)>0$. This is the tame potentially good minimal-discriminant classification at $p>37$ with the indicated defect; the valuation claims follow also from $j=c_4^3/\Delta$ and $j-1728=c_6^2/\Delta$. Write $u_0$ for the least positive nonsquare modulo $p$. Choose $u\in\{1,u_0\}$ by matching the class of $B/p^{\delta/2}$ modulo sixth powers of $\mathbf F_p^\times$ in the first case, and of $A/p^{\delta/3}$ modulo fourth powers in the second. Such a choice exists since $p\equiv-1\bmod e$ here and the respective power quotients have order two.

Use the following reference $E_*$:
$$
 \begin{array}{c|c|c}
    &A_*&B_*\\ \hline
 e=3,6 & p^{\lceil\delta/3\rceil+1} & u p^{\delta/2}\\
 e=4   & u p^{\delta/3}             & p^{(\delta+3)/2}.
 \end{array}
$$
It is minimal with discriminant valuation $\delta$ by the unique smaller term in $4A_*^3+27B_*^2$. It has the same tame defect. The exact own-prime depth theorem [R1743, §§1–3](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md) gives $\nu_p(E_*)=1$, since in the first case $3\le3v_p(A_*)-\delta<6$, and in the other $2v_p(B_*)-\delta=3$. In applying R1743 the potentially good special fibre is supersingular as $j$ reduces to zero with $p=2\bmod3$, or to $1728$ with $p=3\bmod4$.

We check the actual residual representation and type, beyond just their conductor exponents. Take the same $\pi_e^e=-p$ and $c=e\delta/12$. After $x=\pi_e^{2c}X$, $y=\pi_e^{3c}Y$, the two short models have good reduction over $\mathbf Q_p(\pi_e)$; their special fibres have only the $B$ coefficient in the first case and only the $A$ coefficient in the second. The surviving coefficients have the same sixth- or fourth-power class by construction (the common sign from the scaling cancels). Scaling $X,Y$ by square and cube powers of an element of $\mathbf F_p^\times$ identifies their special fibres over $\mathbf F_p$. It commutes with the descent inertia which acts through the same powers of $\zeta_e$ on $X,Y$, and with residue Frobenius. This identifies the geometric finite inertia types, in particular the unordered pairs of nontrivial tame characters at $p$.

To retain the full residual $p$-module use the **finite** Honda systems with descent of R1743 (1743.5)–(1743.9) and its §3 depth computation. At $\nu\ge1$ the parameter $\alpha$ there is divisible by $p$, hence the coefficient $\beta$ of the Honda line vanishes modulo $p$ for either allowed descent shape. The residual Honda line is the distinguished $e_1$ line in the same closed-fibre Dieudonné module with descent. More explicitly the two descent eigencharacters on that module over the unramified quadratic scalar extension are distinct; the order of the basis in (1743.5)–(1743.7) is the one adapted to the closed-fibre Hodge direction and $Fe_1=e_2$. The special-fibre isomorphism with descent just obtained identifies this direction and its eigenline, independently of unit changes of the eigenbasis. Thus the finite Honda matrices, line and descent at level $p$ agree. The original curve has $\nu\ge h\ge1$ and the reference has $\nu=1$. The low-ramification finite Honda equivalence and descent give $E_*[p]\simeq E_0[p]$ locally. Its local endomorphism ring is scalar, since the CM comparison in R1743 (1743.13), (1743.22) makes projective inertia contain a rotation of order at least $(p+1)/3>2$ and Frobenius interchanges its two eigenlines. An intertwiner is consequently unique up to a scalar; the induced map on adjoints is independent of that ambiguity. The residual local rotation subgroup singles out the same embedded Cartan after this identification.

On $E_*[p^2]$ take the divided difference with its unramified quadratic self-twist, using the trace-zero Cartan marking as in the own-prime type-tangent theorem, now dividing by $p$. Its class $d_*/2\in H^1(\mathbf Q_p,W)$ is nonzero: a zero class would make its first off-diagonal cocycle a coboundary and permit conjugating the local image back into the lifted normalizer modulo $p^2$, contradicting $\nu_p(E_*)=1$. Indeed changing the chosen lift of the Cartan by $1+pX$ subtracts the coboundary of its off-diagonal coordinate. This divided difference lies in the type tangent since both actual lattices are of that same type. It spans the entire available $W$-line, of dimension at most one by Savitt as used in the preceding theorem. Restriction to $G_{F_w}$, followed by local reciprocity, and transport to the other places over $p$ give $\ell$. The restriction is injective on classes by $p'$ inflation–restriction. On local multiplicative groups passing to units loses no $W$ information: the valuation quotient is trivial under the local decomposition group whereas $W$ has zero invariants under its order-greater-than-two rotation. Semisimplicity shows restriction to the units is an isomorphism on equivariant $W$ maps. Equivalently take $\operatorname{Ind}_{G_w}^G$ across all places and apply Frobenius reciprocity. This also shows $\ell\ne0$. The possible ambiguity in normalization is a nonzero scalar and does not change (1).

## The complete global relation

Let $i:M_p\to C_S^+$ be the map of exponent-$p$ groups induced by idèles supported at the places above $p$, for the full local modulus of the type-tangent theorem. One has the exact identity
$$
                              \ker i=\operatorname{loc}_p V_S.           \tag{3}
$$
Indeed a local unit tuple maps to zero precisely when its idèle is a principal idèle times a $p$th power idèle times units of the defining ray subgroup. The principal element $\alpha$ then has all finite valuations divisible by $p$. Above $S$ it is a local $p$th power since the tuple is trivial there and the depth-one principal units are uniquely $p$-divisible in residue characteristic different from $p$. At $p$ the modulus units $1+\mathfrak m_w^{n_w}$ are $p$th powers, so the given tuple equals the localization of $\alpha$ in $M_p$. Conversely, given $\alpha$ with these properties, outside $pS$ remove its valuations by suitable local $p$th powers, leaving ordinary units; at $S$ remove its whole local class by its required $p$th root, and at $p$ use its indicated unit class. These choices form an idèle and give the reverse containment. The infinite places cause no obstruction for odd $p$.

If a global type-compatible ray map is nonzero locally, its composite with $i$ is a nonzero scalar multiple of $\ell$. Thus it kills (3). Conversely if (1) holds, $\ell$ factors through $i(M_p)$. Since $p\nmid|G|$, extend the resulting equivariant map from this submodule to the whole $C_S^+$ by a $G$-stable complement. The extension has the required type at the own prime: on units it is the chosen type line, and by the preceding local valuation observation this determines its full local class. It therefore gives a type-compatible global ray map not in the strict subspace. The preceding theorem's codimension bound proves the equivalence with one extra $W$. If (1) fails, every type-compatible global map splits at the $p$ places; the actual first exit belongs to this space since $S$ contains all its shallow poles. Vanishing of its local off-diagonal cocycle class gives $\nu_p(E_0)>h$ by the same local conjugation criterion, or by [R1740 and its local supplements](R1740-original-all-local-Cartan-types-Tate-depths-and-maximal-unramified-division-quotient.md). Applying the exact literal depth formula of R1743 gives (2).
