# R2106 — The same global classes on one fixed elliptic curve in all angular division fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md)。以下保留全部证明正文。

# The same global classes on one fixed elliptic curve in all angular division fields

Write $K=\mathbf Q(\sqrt{-3})$, $E=E_{225}$ and $C=E_{1/225}$, where $E_b:y^2=x^3+b$. The single rational curve $C$ is isomorphic to $E_{50625}$ by scaling with $15$. Fix a sufficiently large good prime $p$, split or inert. Let $\mathcal O$ be $\mathbf Z_p$ in the split case and $\mathcal O_{K_p}$ in the inert case. A unit of $\mathcal O$ is allowed in choosing either of the two CM bases below. All lengths are $\mathcal O$-lengths. Put
$$
 \vartheta=\Psi(E_1)/\Psi^c(E_1),\quad
 L_m=\overline K^{\ker(\vartheta\bmod p^m)},\quad
 G_m=\Delta\times\Gamma_m,\qquad m\ge1 .
$$
Here $\Delta$ is the Teichmüller image (order $p-1$ or $p+1$) and $\Gamma_m$ has order $p^{m-1}$. They are the factors of the **image of the ratio**, without passing to an entire division field with a scalar center. Local CM reciprocity at $p$ gives the full unit or norm-one-unit image, respectively: on local units it is an automorphism up to inversion at the chosen split slot, and in the unramified quadratic case it is $u\mapsto u/\bar u$ up to inversion, surjective also on principal units. Old CM units do not affect this assertion for a good study prime. Choose a topological generator $\gamma$ of the principal group with $\vartheta(\gamma)=a$, so $v_p(a-1)=1$. We use the same notation for $\gamma$ acting through $G_m$. At $m=1$ its image is the identity. All characters and congruences at $p$ refer to the actual norm-one ratio on $G_K$.

Define $T_c=T(\Psi^c(E))$, $T_0=T(\Psi(C))$ in the chosen CM embedding. Section 1 of [the residual Selmer comparison](../notes/2026-12-11-one-residual-selmer-space-in-entire-families-of-finite-tate-shafarevich-groups-of-analytic-ranks-zero-and-one.md) gives an isomorphism
$$
                  T_0=T_c\otimes\vartheta.                     \tag{1}
$$
At an inert prime these one-dimensional $\mathcal O$-modules can be read either by the CM action itself in the chosen embedding or by taking the corresponding direct summand of $T_pE\otimes_{\mathbf Z_p}\mathcal O$ and $T_p C\otimes_{\mathbf Z_p}\mathcal O$. The unramified CM algebra splits integrally after this scalar extension. A change of generator of the rank-one twisting lattice in (1) multiplies every transfer by one common unit. We use the Galois action on cohomology in arithmetic convention. We use the same convention on groups of points in all fields. In particular the transported class in $H^1(L_m,T_0/p^m)$ has $\Delta$-character $\omega$ and $\gamma$-eigenvalue $a$, rather than the inverse of either. In the character formula for the newform that reads this slot one must **untwist** by that eigencharacter.

Let $U$ be the compact usual global Selmer lattice for $T_c$ over $K$, with localization at all places over $p$ required to be zero in integral cohomology. Put
$$
 t=\operatorname{rank}_{\mathcal O}U
          =1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
 \qquad
 k_m=
 \begin{cases}
 m & p\ \text{split},\\
 \lfloor m/2\rfloor & p\ \text{inert}.
 \end{cases}                                                     \tag{2}
$$
There is a single comparison for all $m$
$$
       U/p^mU \ \longrightarrow\
       \big(e_\omega\Sha(C/L_m)[p^m]_{T_0}\big)^{\gamma=a},       \tag{3}
$$
in which the target denotes the chosen CM component (with the unramified coefficient extension when used). The image is the projection of the indicated **strict global classes** into the actual usual group. Its length lies between $tm-k_m$ and $tm$. The full $p$-primary $\omega$-component in this orientation is finite at every $m$. In particular every sufficiently large study prime with infinite original primary gives the lower bounds
$$
 \operatorname{length}_{\mathcal O}
       \big(e_\omega\Sha(C/L_m)[p^m]_{T_0}\big)^{\gamma=a}
 \ \ge\
 \begin{cases}2m & p\text{ split},\\ 3m-\lfloor m/2\rfloor & p\text{ inert}.\end{cases}       \tag{4}
$$
If at some prime and some $m$ the actual group on the left has length strictly less than $3m-k_m$, the original usual primary is finite at that prime. The same conclusion follows from a liminf of the normalized lengths strictly below $2$ or $5/2$, respectively. These are one-sided detection bounds on one fixed elliptic curve, with a fixed Galois eigenvalue along each tower.

### Restriction of the original integral lattice

Induction of $T_c$ to $\mathbf Q$ gives $T_pE$ after the indicated coefficient extension. Shapiro's lemma is compatible with the usual finite local conditions. The original global characteristic-zero Selmer dimension is $2+\operatorname{corank}\Sha(E/\mathbf Q)[p^\infty]$. The usual local finite dimension over $\mathbf Q_p$ is one and the localization has rank one: a nontorsion rational point has nonzero elliptic logarithm over $\mathbf Q_p$, since a multiple belongs to the open formal subgroup on which the logarithm is injective. This proves (2), including the equality at supersingular primes. The lattice $U$ is saturated in the finite-ramification global $H^1$: the local zero condition at $p$ is saturated, using the vanishing of residual local invariants, and elsewhere the finite integral conditions are saturated. More explicitly, at primes of good reduction away from $p$ the compact finite condition is the unramified cohomology, which contains the torsion of the local integral cohomology; the quotient embeds in the torsion-free cohomology on tame $p$-inertia. At the old bad primes finite inertia has order prime to $p$ for the study primes here and gives the same assertion on inertia invariants. At complex places there is no further condition. The integral global cohomology is torsion-free by residual irreducibility after induction, or by the nontriviality of the residual character over $K$. Thus $U/p^mU$ embeds in global $H^1(K,T_c/p^m)$.

Restriction to $L_m$ is injective. In fact $H^0(L_m,T_c/p)=0$ also after killing the tame ratio. For an explicit check choose a positive rational integer $b$ prime to all conductors, $b\equiv1$ modulo the old CM conductors, and $b\not\equiv0,1\bmod p$. The Artin symbol of the principal ideal $(b)$ is trivial on every $L_m$ since its CM ratio is one, and acts on the residual CM character as $b$ (or $b^{-1}$ in the opposite reciprocity convention). The same argument kills all higher invariant groups. Inflation–restriction now applies at every thickness. After restriction (1) identifies the actual coefficients modulo $p^m$. Conjugating a restricted cocycle and comparing the two coefficient actions gives precisely the eigencharacters in (3). This identification is compatible with restriction in field and reduction in coefficient as $m$ grows.

At $p$ the transported classes are locally zero. At other good places restriction preserves the unramified condition, and over the finite residue field the unramified classes modulo $p^m$ are exactly the propagated finite condition. At old primes the two restricted modules are isomorphic modulo $p^m$, their inertia is prime to $p$, and the same finite-field Frobenius argument on inertia invariants gives the propagated finite condition. Consequently these are actual elements of the ordinary Kummer Selmer group of $C/L_m$. There is no averaging denominator from $\Delta$, since its order is prime to $p$. Global noninvariance just established implies $C(L_m)[p]_{T_0}=0$. In particular the free Mordell–Weil lattice in the chosen local coefficient component, reduced modulo $p^m$, injects as exactly the Mordell–Weil term of the corresponding Kummer sequence. This proves that (3) is defined. If $s_m(u)$ denotes the image, the precise compatibility is the equality of $\operatorname{res}_{L_{m+1}/L_m}s_m(u)$ with $p\,s_{m+1}(u)$ in the component of $\Sha(C/L_{m+1})[p^m]$. Multiplication by $p$ on the coefficient torsion realizes reduction of the corresponding Tate lattice. At finite level the stricter local condition is imposed on representatives before taking the Kummer quotient.

### The full Mordell–Weil determinant in the actual eigenspace

Consider the free lattice
$$
              W_m=e_\omega\big(C(L_m)\otimes\mathcal O\big)_{T_0}
$$
with the CM factor taken in the same convention as (1). The idempotents come from the prime-to-$p$ tame group and the good split CM algebra in the chosen embedding. They act also on the Kummer sequence. When using $T_p C\otimes\mathcal O$ one takes the corresponding single summand throughout. The action of $\Gamma_m$ on this lattice is the usual action on points. With $D_0(X)=X-1$ and $D_i(X)=\Phi_{p^i}(X)$ for $i>0$, its characteristic polynomial is
$$
       Q_m(X)=
        \begin{cases}
         \prod_{0\le i<m} D_i(X) & p\text{ split},\\
         \prod_{0\le i<m,\ i\ {\rm odd}}D_i(X)&p\text{ inert}.
        \end{cases}                                                \tag{5}
$$
We explain both the direction and the multiplicities. Upon extension to a splitting field for $\Gamma_m$, the eigenspace of character $\chi$ in this actual $\omega$-component corresponds by descent to the CM character $\Psi(C)\big((\omega\chi)\circ\vartheta\big)^{-1}$. To see the inverse directly, identify $\operatorname{Res}_{L_m/K} T_0$ with the regular representation tensored with $T_0$ by Shapiro. Left Galois translation of the *values at the field points* gives the right inverse on the regular Galois factor in this representation. A cocycle transported from a downstairs character multiplied by a finite $\xi$ has eigenvalue $\xi$ on points precisely when the downstairs character is $T_0\xi^{-1}$, the same check as (1).

A geometric way to read the multiplicity is to take the rational isotypic part of the Weil restriction for the entire conjugate pair and its coefficient orbit. Its $l$-adic summands after induction to $\mathbf Q$ are the actual CM newform representations $\operatorname{Ind}_K^{\mathbf Q}(\Psi(C)\xi^{-1})$ and their coefficient conjugates; use any auxiliary $l$ and its compatible CM character here. This follows from the regular decomposition into finite characters together with induction in stages. More formally, over a coefficient field splitting the tame and wild characters take the indicated idempotents on $\operatorname{Res}_{L_m/K} C$ and on $A|_K$. The two one-dimensional Tate factors are both $T_0\xi^{-1}$ rationally. Full faithfulness in Faltings' isogeny theorem, applied to the product and extended to this coefficient field, carries their mutually inverse intertwining maps to mutually inverse morphisms of the isotypic objects. This identifies their rational spaces of points and rational Tate modules of the primary groups. Such comparisons of rational objects are sufficient here since each number-field Tate–Shafarevich primary group is cofinitely generated. The integral lattices for (6) and (7) below always come from $C(L_m)$ itself. Faltings' isogeny theorem identifies these rational isotypic parts with the corresponding newform varieties up to isogeny. Restriction from $\mathbf Q$ to $K$ splits each CM newform into the two conjugate characters. Equivalently for a single newform $A$ its rank over $K$, with its rank-two CM coefficient algebra, per selected CM embedding equals the real coefficient rank of $A(\mathbf Q)$: its quadratic twist by $K$ is isogenous to itself, conjugation interchanges the two CM embeddings, and the $+$ and $-$ rational eigenspaces account for the two equal contributions. For a non-real finite $\xi$ the two orientations are kept before grouping by the rational coefficient orbit; one must not assign multiplicity two to each of them. More explicitly the coefficient-extended, oriented Weil-restriction lattice is represented over $K$ by the direct sum of the characters $T_0\xi^{-1}$ with multiplicity one. Pairing such a summand with its conjugate and using Shapiro gives precisely a single $\operatorname{Ind}_K^{\mathbf Q}(T_0\xi^{-1})$ in the cohomology used for that orientation. The two procedures give the same ranks.

For every primitive $\chi$ of order $p^i$, [the maximal tame nonvanishing theorem](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md) and the sign calculation in the residual comparison give coefficient rank one at split $p$ for all $i$. At inert $p$ they give one for $i$ odd and zero for $i$ even. The same inputs give finiteness of the primary groups of each constituent via Gross–Zagier and Kolyvagin–Logachev in rank one and the rank-zero theorem in the complementary sign. Passing through the finite isogeny or its dual preserves finiteness; this argument only uses finiteness and characteristic-zero ranks. All following **integral** computations use $W_m$ itself. In particular they do not decompose it using a wild group-ring idempotent.

Since $a$ is not a root of unity the endomorphism $\gamma-a$ of $W_m$ is nonsingular. The determinant valuation is
$$
 v_p\det(a-\gamma\mid W_m)=v_p Q_m(a)=k_m.                          \tag{6}
$$
Indeed $v_p(a-1)=1$ and $v_p(a^{p^i}-1)=i+1$, giving $v_p D_i(a)=1$ for every $i$. The integral Cayley–Hamilton identity and division of $Q_m(X)-Q_m(a)$ by $X-a$ show that the cokernel of $\gamma-a$ is killed by $Q_m(a)$. In particular every elementary divisor has $p$-valuation at most $k_m\le m$. Diagonalization over the coefficient DVR now gives the exact collective budget
$$
      \operatorname{length}_{\mathcal O}
          \ker\big(\gamma-a:W_m/p^m\longrightarrow W_m/p^m\big)
                          =k_m.                                      \tag{7}
$$
This holds for every integral structure on the indicated rational module, including all integral gluing among the $\Phi_{p^i}$. The kernel of (3) maps injectively to the kernel in (7): before projection to the Tate–Shafarevich group the transfer was injective and every representative in the Mordell–Weil term must obey the two actual eigenconditions. Thus all $t$ global directions together lose at most $k_m$ in length. This proves (3)–(4). The parity criterion uses the even original divisible corank, as in the residual comparison. When the original primary is infinite $t\ge3$; when it is finite $t=1$.

For one unconditional comparison at each inert prime, the one strict direction furnished by the two original Mordell–Weil generators already gives a length at least $\lceil m/2\rceil$ in (3), even when the original primary is finite. If the original group is infinite, the change in slope concerns genuine additional original strict classes. For all split primes the presence of every rational character in (5) consumes the full $m$ for a single strict direction, but still only $m$ for any number of independent directions. These counts differ from the single-prime-power trace kernels of the original curve: (3) takes place on $C$ in every field layer, with its displaced tame eigencharacter and a principal-unit eigenvalue of infinite order. They also differ from a comparison between the orders of unrelated finite groups: the classes have the common restriction and coefficient maps described above.

### One class, or a fixed subspace, simultaneously in all high layers

The collective bound also gives a statement about **one and the same primitive class** over the original coefficient ring. Put $q_0=|\mathcal O/p|$ and let $1\le u\le t$. For a fixed $p$ there exists a rank-$u$ direct summand $V\subset U$ for which, simultaneously for every primitive $v\in V$ and all sufficiently large $m$, the order of the image of $v$ in the true group (3) is at least $p^{b_m}$, where one may take
$$
 b_m=\max\left(0,\ m-
          \left\lceil\frac{k_m+3\log_{q_0}(m+1)}{t-u+1}\right\rceil\right).
                                                                    \tag{8}
$$
For $u=1$ Haar-almost every primitive vector gives this lower bound. For all $u$ the same conclusion holds with probability one in the compact Grassmannian. The logarithmic allowance controls a single choice for the entire infinite sequence of levels.

Here are details of the simultaneous statement. Write $I_m$ for the kernel in $U/p^m$, so $|I_m|\le q_0^{k_m}$. For $0\le b<m$ the condition that a fixed primitive vector $v$ have image killed by $p^b$ is $p^b v\in I_m$. It depends only on the reduction of $v$ modulo $p^{m-b}$. Among uniformly distributed primitive vectors its probability is at most $(1-q_0^{-t})^{-1}q_0^{k_m-t(m-b)}$, since multiplication by $p^b$ identifies that reduction with its multiples in $U/p^m$. Translate a fixed rank-$u$ direct summand by Haar probability on $\operatorname{GL}_t(\mathcal O)$. Primitive directions in it modulo $p^{m-b}$, counted up to units, number at most $(1-q_0^{-1})^{-1}q_0^{(u-1)(m-b)}$. The union bound gives probability at most $O_{q_0,t}(q_0^{k_m-(t-u+1)(m-b)})$ that some primitive direction is killed. Taking $b=b_m>0$ makes this summable in $m$; the first Borel–Cantelli lemma needs no independence across depths. When $b_m=0$ the claimed bound is automatic. This proves (8). In particular when $t\ge3$ a **fixed** rank-$(t-1)$ direct summand gives all its primitive vectors order at least $p^{m/2-O(\log m)}$ in the split towers and $p^{3m/4-O(\log m)}$ in the inert towers. These large orders occur for the actual images of the original classes, even though these images are killed by $p^m$.

One can keep a simple algebraic class instead of a generic choice if an unramified coefficient extension is acceptable. Choose an integral basis $1,\alpha,\ldots,\alpha^{t-1}$ of the unramified extension of $\mathcal O$ of degree $t$ and a basis $u_1,\ldots,u_t$ of $U$. For every $m$ the image of $\sum_{i=1}^t\alpha^{i-1}u_i$ has order at least $p^{m-\lfloor k_m/t\rfloor}$ after this **one fixed** scalar extension. Otherwise all $t$ independent coefficient entries would be killed by a power strictly below this bound, contrary to (7). This last class packages all directions; the unextended assertions (3), (7) and (8) give the actual integral estimates before that packaging.

The argument bounds the loss to Mordell–Weil uniformly across fields. It does not yet give the upper bound in (4) needed to settle the question at infinitely many study primes. Analytic rank zero or one for the finite characters controls the multiplicities in (5); the orders of the finite Tate–Shafarevich eigenspaces require an additional arithmetic estimate.
