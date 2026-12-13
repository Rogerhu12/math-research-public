# R2856 — The exact integral last-augmentation filtration on the cubic Brandt reading and a linear-degree realization of its last primitive step

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-integral-last-augmentation-filtration-on-the-cubic-brandt-reading-and-a-linear-degree-realization-of-its-last-primitive-step.md)。以下保留全部证明正文。

# The exact integral last-augmentation filtration on the cubic Brandt reading and a linear-degree realization of its last primitive step

Keep $K=\mathbf Q(\sqrt{-3})$, $B:y^2=x^3+2025$, the integral cubic Brandt vector $f$, the switched inert prime $l$, the projectively neat compact curve $X$, and the finite set $\mathcal E$ of its old $l$-midpoints. Use the actual second-CM points of [the last ring-class construction](../notes/2026-12-12-bounded-degree-cm-functions-in-an-exact-last-ring-class-character-with-the-entire-original-angular-field-retained.md). The second field $D$ is ramified at $l$. Choose a good study prime $p$ inert in $D$, split in $K$, and disjoint from the fixed old conductors. At depth $a\ge2$ write $C=\langle\tau\rangle$ for the last cyclic group of order $p$ at $p$. Let $I=(\tau-1)\mathbf Z[C]$. On the free group on the permitted $D$-CM points of depth $a$, write $\operatorname{sp}$ for the marked $l$-midpoint map on divisors and set
$$
                 L_j=\operatorname{sp}(I^j\mathbf Z[\mathrm{CM}_a]),
                 \qquad j\ge1.
$$
Here one may take just the union of the $C$-orbits obtained by taking the local nonbacktracking paths of length $a$ from one chosen CM lift at each midpoint. Including additional allowed starting lifts gives the same $L_j$. No equivariant action of $C$ on the finite set of midpoints is assumed.

## Exact filtration

For every $j\ge1$ and $a\ge2$ one has the integral equality
$$
                        L_j=p^{\lfloor(j-1)/(p-1)\rfloor}L_1.          \tag{1}
$$
In particular any $p$-primitive marking in $L_1$ has a genuine integral $(p-1)$st last difference and has no $p$th last difference. For $j=(k+1)(p-1)$ the marking $p^k f_+$, where $f_+(e)=f(v_+(e))$, is realized with horizontal positive degree $O(p^k(p-1))$ before a fixed good Hecke correspondence. The implicit constant depends just on the fixed midpoint set and the old integral vector. If $f_+$ has a coefficient prime to $p$, this order of degree is necessary up to the fixed constant. These bounds are uniform in $a$.

For a predecessor $x$ in the good $p$-Hecke graph on $\mathcal E$, let $z,z'$ be the endpoints of two distinct outgoing local edges at $x$. Edges and endpoints are counted with multiplicity. In the local tree a last sibling set based at $x$ ranges over its $p$ forward edges after one incoming edge has been excluded. We can realize the exclusion $z$ by extending that edge backwards to a nonbacktracking path of length $a-1$ ending at $x$. At its starting state there is an actual chosen $D$-CM lift. The unramified local $D_p$-torus acts transitively on the sphere of primitive lines at distance $a$ from this lift and its last group cycles these $p$ siblings. The same argument realizes the exclusion $z'$ from another starting lift or path. Choose a common outgoing edge other than these two, and actual CM points $P,P'$ in the respective sibling orbits projecting to this same endpoint. Write $\mathcal N=\sum_{i=0}^{p-1}\tau^i$. Then
$$
 \begin{aligned}
 \operatorname{sp}(\mathcal NP)&=T_p[x]-[z],&
 \operatorname{sp}(\mathcal NP')&=T_p[x]-[z'],\\
 \operatorname{sp}(P-P')&=0,&
 \operatorname{sp}((\mathcal N-p)(P-P'))&=[z']-[z].                   \tag{2}
 \end{aligned}
$$
This realizes each difference at integral cost at most $2(p-1)$ in positive degree. Its divisor before applying $\mathcal N-p$ has positive degree at most one. The operator $\mathcal N-p$ belongs to $I^{p-1}$. Indeed evaluation at $\zeta_p$ identifies $I$ injectively with $(\zeta_p-1)\mathbf Z[\zeta_p]$ and $I^j$ with $(\zeta_p-1)^j\mathbf Z[\zeta_p]$ for $j\ge1$. Injectivity follows because a multiple of the group norm with augmentation zero is zero. Surjectivity on the indicated ideals follows from the surjection of the group ring onto $\mathbf Z[\zeta_p]$. The augmentation of $\mathcal N-p$ is zero and its value at $\zeta_p$ is $-p$, a unit times $(\zeta_p-1)^{p-1}$.

Every generator of $L_1$ is a difference of endpoints of two siblings of a common predecessor. Conversely the neighbors of any common predecessor are connected by rotations after another incoming edge is selected, so their differences generate $L_1$ integrally. Formula (2) gives the stronger equality
$$
               L_1=\operatorname{sp}((\mathcal N-p)\mathbf Z[\mathrm{CM}_a])
                    =L_{p-1}.
$$
The same cyclotomic identification gives $I^{j+p-1}=pI^j$ integrally for all $j\ge1$. Together these equalities prove (1).

The graph of neighbor differences has at most $|\mathcal E|$ vertices. Its edge differences generate the full lattice of vectors of sum zero on each connected component. A spanning tree in each component realizes any such vector with coefficient sum in absolute value at most $|\mathcal E|\|f_+\|_1$ for our fixed target. The function $f_+$ has the required zero sums: each component-constant function on this graph is a $(p+1)^2$-eigenvector of the symmetric $T_p^2$, whereas $f_+$ has eigenvalue $a_p(B)^2<(p+1)^2$. Thus by adding the pairs in (2) one can take a divisor $A_0$ of bounded degree depending only on this old data, with
$$
              \operatorname{sp}(A_0)=0,\qquad
              \operatorname{sp}((\mathcal N-p)A_0)=f_+.               \tag{3}
$$
Divisor degree bounds here concern both positive and negative parts. Multiplication by $p^k$ realizes the specified higher markings.

For the lower bound, reduce $I^{p-1}$ modulo $p$: it is spanned by $\mathcal N$ in $\mathbf F_p[C]$. On each free orbit, the coefficients of an integral $I^{p-1}$-divisor are all congruent modulo $p$, and they sum to zero on that orbit. Fixed orbits contribute zero. If a marked coefficient is a $p$-unit, some free orbit has a nonzero common residue $1\le i<p$. If $s$ coefficients are positive, their sum is at least both $si$ and $(p-s)(p-i)$, hence at least $i(p-i)\ge p-1$. Apply $I^{(k+1)(p-1)}=p^k I^{p-1}$ to get the factor $p^k$ for a marking divisible by exactly $p^k$.

## Functions, simultaneous norms, and the size of the study-prime congruence

Apply a good Hecke correspondence $T$ which kills geometric Picard groups and has nonzero integral eigenvalue on the old spherical system. For fixed old level one such $T$ works for all sufficiently large $p$. Given a fixed finite set $R$ of original split angles, choose $D$ inert at $R$ and $T$ killing also the entire integral supersingular divisor modules at $R$, as in [the simultaneous global norm construction](../notes/2026-12-12-one-global-norm-from-an-entire-original-angular-compositum-for-a-study-unit-multiple-of-the-cubic-brandt-reading.md). For fixed $R$ take one such $T$ and exclude the finitely many prime divisors of its nonzero spherical eigenvalue. Alternatively at any allowed $p\nmid l+1$ one can choose the study-unit $T$ of that construction. Its degree then enters the degree constant. All supports remain on $D$-CM points.

Take $G$ with $\operatorname{div}G=TA_0$ over the indicated ring-class and original fields after fixing the geometric components, and $F=G^{\mathcal N-p}=(\prod_{\sigma\in C}\sigma G)/G^p$. A common fixed square and, if necessary, inversion allow the marked positive potential of the subdivided $l$-graph to be read with a positive integral multiplier $h$ prime to $p$. For $P_1,P_2$ any two original packet points on one component, write $z=G(P_1)/G(P_2)$ and $u=F(P_1)/F(P_2)$. Their definition field includes the full original angular coordinates unramified at $p$. Then
$$
 \begin{aligned}
          &v_l(z)=0,\qquad v_l(u)=h(f(v_{P_1})-f(v_{P_2})),\\
          &u=N_C(z)/z^p,\qquad N_C(u)=1.                              \tag{4}
 \end{aligned}
$$
The first formula holds because $\operatorname{sp}(TA_0)=0$ on the marked graph, giving a constant vertical potential per component. For $F$ it is the old potential with midpoint Laplacian $Tf_+$. The $K$-CM points avoid the horizontal support at $l$. The degrees of $G$ and $F$ are respectively $O(1)$ and $O(p)$ for fixed $T$, uniformly in $a$. If $Tf_+$ is primitive at $p$, the lower bound above applies to the actual divisor of $F$. The Kummer class of $u$ modulo $p$ is the restriction of the class of $N_C(z)$ from the preceding auxiliary layer.

There is an integral $V\in\mathbf Z[C]$ with $\mathcal N-p=(\tau-1)^{p-1}V$. For a multiplicative element $x$ set $\partial x=\tau(x)/x$. Thus $u=\partial^{p-1}(z^V)$. At any study place use the integer valuation $\operatorname{ord}$ on the full local field. Its ramification index over the maximal unramified subfield is $e=t_0 p^{a-1}$, with $t_0\mid p+1$ the actual tame inertia order. Its last lower break is $b=t_0(1+p+\cdots+p^{a-2})$, by local reciprocity and the Herbrand change of numbering as in the last ring-class construction. The original point fields and starting fields are unramified there. Both $z$ and $z^V$ are units because $p$ splits in $K$ and is inert in $D$.

For an integral unit $v$, $\operatorname{ord}(\partial v-1)\ge b+1$. If $\operatorname{ord}(y-1)\ge s\ge1$, then $\operatorname{ord}(\partial y-1)\ge s+b$. Indeed expand $y-1$ from degree $s$ in a uniformizer with coefficients chosen from the maximal unramified field. Inertia fixes those coefficients and sends the uniformizer to itself times an element of $1+\mathfrak m^b$. Taking the difference gains at least $b$ in every term. Division by $y$ preserves its valuation. Hence
$$
            v_p(u-1)\ \ge\ \frac{1+(p-1)b}{e}
               =1-p^{1-a}+\frac{1}{t_0p^{a-1}},\qquad v_p(p)=1.        \tag{5}
$$
This is compatible with a nonzero exact marked $l$-valuation. The bound tends to one at fixed $p$ as $a$ tends to infinity. For $p^k f_+$ use $F^{p^k}$ with depth $(k+1)(p-1)$ and the corresponding iterative lower bound.

Finally take $A/K$ any allowed original anticyclotomic angular $p$-extension from the simultaneous norm construction. Put $N=MA$ over the composite evaluation field $M$ of that construction, and lift $\tau$ fixing $A$. It centralizes $\operatorname{Gal}(N/M)$. The bounded-degree comparison $z$, and hence $z^V$, is everywhere a local norm. It is congruent to one at every $R$-place by the supersingular annihilator. The argument using the knot group of the norm-one torus proves that $\partial(z^V)$ is a global norm from $N/M$. Choose $x\in N^\times$ with $N_{N/M}x=\partial(z^V)$. Commuting the norm and the lifted $\tau$ gives
$$
                       u=N_{N/M}\big(\partial^{p-2}x\big).
$$
The displayed upstairs witness has trivial auxiliary norm for $p>2$ and is itself a genuine $(p-2)$nd last coboundary. There is no degree or height bound on $x$. These exact norm and filtration results preserve the full original marked angular field. An independent arithmetic bound on the original angular derivative remains necessary for the primary finiteness problem.
