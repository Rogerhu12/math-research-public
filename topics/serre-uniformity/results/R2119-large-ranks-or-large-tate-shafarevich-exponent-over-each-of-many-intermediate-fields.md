# Large ranks or large Tate–Shafarevich exponent over each of many intermediate fields

Keep the good-twist hypotheses of [the exact invariant theorem](R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level.md), with any admissible receiver $t$ of infinite-order projective Frobenius. Keep the cyclic rational divisible line $\mathscr L$, and let $V(m)$ denote the localized rational Mordell–Weil representation over $K_m$, with coefficients in $\mathbf Q_p$. Use the global principal index $h$, the first principal Frobenius index $e$ of $t$ and the principal subgroups $P_i$ as in that theorem.

Take $m=2j$ with $j\ge\max(2,h,e+1)$. Use the abelian group
$$
              A=\operatorname{Gal}(K_{2j}/K_j)
                    =P_j/P_{2j}\simeq\mathfrak{sl}_2(\mathbf Z/p^j)
$$
via the first matrix difference divided by $p^j$ and the trace-zero representative. Choose the nonsplit axis matrix $J$ in the local Cartan at a fixed place above $p$, primitive and trace zero. In the parameter module dual to $A$ by the trace pairing, take
$$
       \mathcal X_j=\{X:\operatorname{tr}(XJ)=1,\quad
                                      \det X\in(\mathbf Z/p^j)^\times\},
       \qquad
       L_X=K_{2j}^{\ker(\operatorname{tr}(X\cdot))}.
$$
There are $(p^2-p-1)p^{2j-2}$ such fields, distinct and cyclic of degree $p^j$ over $K_j$.

**Theorem.** For every $X\in\mathcal X_j$, restriction of $\mathscr L[p^{j-1}]$ gives a cyclic subgroup of order $p^{j-1}$ in the localized $p^\infty$ Selmer group over $L_X$. Let $p^{d_X}$ be the order of its image in the localized Tate–Shafarevich group there.

For any integer $D\ge0$ with $s=j-2D>h$, if even one $X\in\mathcal X_j$ has $d_X\le D$, then
$$
                   \dim V(2j)\ \ge\
                            p^{2(s-h)}\varphi(p^{j+s-h}).                  \tag{1}
$$
In fact the dimensions counted in this bound come from constituents nontrivial on $P_{j+s-1}/P_{2j}$. There is also a counting bound
$$
                \#\{X\in\mathcal X_j:d_X\le D\}
                        \ \le\ p^{2(j-s)}
                                     \frac{\dim V(2j)}{\varphi(p^{j+s-h})}.
                                                                            \tag{2}
$$
Here $\varphi$ is Euler's totient. The cyclic subgroup giving $d_X$ is invariant under every automorphism over $\mathbf Q$ of the indicated intermediate field.

In particular if $\dim V(2j)=o(p^{4j})$ along an infinite sequence, the orders in the Tate–Shafarevich groups tend to infinity **uniformly in all** these fields along that sequence. A bound $\dim V(2j)\ll p^{(4-\varepsilon)j}$ for some $0<\varepsilon\le2$ gives
$$
                             d_X\ge\varepsilon j/6-O(1)
$$
for every $X$ there. The results concern the intermediate fields themselves, allowing Tate–Shafarevich classes to become trivial after further restriction.

## 1. Local degrees and the rational classes

The $X$ are representatives of primitive parameter lines with unit axis pairing, normalized uniquely. In the residual decomposition $\mathfrak{sl}_2=\mathbf F_p J\oplus P$ into axis and semilinear plane, the axis coefficient is fixed and nonzero. Writing elements of the plane as $z\mapsto b z^p$ on $\mathbf F_{p^2}$, their determinant is $-\operatorname{Norm}(b)$. The trace pairing with the axis is zero, so the determinant on this affine plane vanishes for exactly $p+1$ choices, by a nonzero norm equation. This gives the count by lifting the two plane coordinates. Since a surjective linear functional over $\mathbf Z/p^j$ is determined up to a unit by its kernel, the fields are distinct.

Use the local description in §1 of [the good lower-limit theorem](R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md). The local decomposition subgroup inside $A$ at a place above $p$ is a cyclic Cartan line of order $p^j$. All these lines reduce modulo $p$ to the same axis since conjugation by the residual normalizer preserves it. Thus the functional of every indicated $X$ restricts to an isomorphism on each local line. Consequently the extension $K_{2j}/L_X$ splits completely at $p$, so every completion of $L_X$ above $p$ is the full local field at level $2j$. The rational classes $\mathscr L[p^{j-1}]$ are Kummer there by the exact invariant theorem. At $t$ they already become Kummer over $K_j$ by §3 of [the descent theorem](R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels.md), and they are unramified at all other finite places. They stay independent in the sense of the asserted cyclic order since their restriction to $K_{2j}$ is injective. This proves the first part of the theorem, including invariance by rationality.

## 2. A character of large order in the prescribed direction

Suppose $d_X\le D$ and put $b=j-1-D$. The class $z$ of a generator of $\mathscr L[p^b]$ comes from the localized point term over $L_X$. Lift that point term to a rationalized Mordell–Weil vector there and restrict to $K_{2j}$, obtaining $v\in V(2j)$ fixed by the kernel defining $L_X$. We show that the $A$-span of $v$ must contain a character of order at least $p^s$ over a splitting field.

Suppose otherwise. Then $P_{j+s-1}/P_{2j}$ fixes $v$, since this is $p^{s-1}A$. Put $i=j+s-1=2b+1$. The vector descends to $K_i$ by averaging over the indicated subgroup in the rationalized space. Its image in the point term at a completion $F_i$ above $p$ therefore gives a Kummer class restricting to the same class as $z$ over $F_{2j}$. The difference over $F_i$ is inflated from
$$
                           H^1(\operatorname{Gal}(F_{2j}/F_i),C),
$$
where $C$ is the rational torsion of order $p$ by §2 of the descent theorem. A local reflection acts by negation on this group since it inverts the principal Cartan. Modulo the local Kummer subgroup the difference is also fixed by the reflection, being the image of the rational class. Hence it is zero in this quotient. This would make $z$ locally Kummer at level $i$, whereas the exact local threshold there only allows order $p^{\lfloor i/2\rfloor-1}=p^{b-1}$ on $\mathscr L$. This contradiction proves the assertion.

Every character in the $A$-span of $v$ is a multiple of $X$ under the parameter identification. Thus there is an occurring parameter $p^{j-l}uX$ with $s\le l\le j$ and $u$ a unit. All these parameters are understood through
$$
              Y\longmapsto\zeta_{p^j}^{\,p^{j-l}u\operatorname{tr}(XY)}
                              \qquad(Y\in A).
$$
In particular this character determines the line of $X$ modulo $p^s$.

## 3. A longer cyclic action and conjugate directions

Lift $X$ to an integral trace-zero matrix $\widetilde X$ with unit determinant. The projective class of $g=1+p^h\widetilde X$ belongs to $P_h$, hence occurs globally by §1 of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). The power $g^{p^{j-h}}$ belongs to $A$ at level $2j$ and its first matrix digit modulo $p$ in that group is $X\bmod p$. This follows by iterating the principal power rule. Since $\operatorname{tr}(X^2)=-2\det X$ is a unit, the indicated character takes a primitive $p^l$-th root on this power.

The $A$-character space for the indicated parameter is stable under $g$, since $g$ centralizes $X$. Thus an eigenvector in it for $g$ has eigenvalue of order $p^{j-h+l}$. All its conjugates over $\mathbf Q_p$ occur in the Mordell–Weil representation and have the same parameter line modulo $p^s$, since the character parameters are multiplied by units. Their independent dimension is at least $\varphi(p^{j-h+l})$ by the degree of that cyclotomic extension. This gives at least $\varphi(p^{j+s-h})$ dimensions supported on the line of $X$ modulo $p^s$. For different lines these subspaces have disjoint character support on $A$, hence add their dimensions. Each line has at most $p^{2(j-s)}$ lifts in $\mathcal X_j$, which proves (2).

For (1) use the orbit under $P_h$ of even one such line modulo $p^s$. The stabilizer is the centralizer of its parameter there. Indeed conjugation preserves the unit determinant, so a proportional parameter must differ by a sign, and the negative sign is excluded by reduction modulo $p$. The centralizer in the principal group modulo $p^s$ has order $p^{s-h}$. For clarity $\widetilde X$ is regular semisimple modulo $p$ and has a cyclic vector, so its matrix centralizer modulo $p^s$ is the quadratic algebra it generates. The units congruent to one modulo $p^h$ have order $p^{2(s-h)}$ before dividing by scalar units of order $p^{s-h}$. The ambient principal group has order $p^{3(s-h)}$. This gives $p^{2(s-h)}$ distinct lines, with the same lower bound for dimension by conjugation. Each counted character is nontrivial on $p^{s-1}A$, proving (1) with the stated level restriction.

Finally the right hand side of (1) is $(1-1/p)p^{4j-6D-3h}$. Taking $D=d_X$ if $j-2d_X>h$, and otherwise using $d_X\ge(j-h)/2$, yields both growth consequences.
