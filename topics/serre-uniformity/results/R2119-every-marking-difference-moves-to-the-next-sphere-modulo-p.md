# Every marking difference moves to the next sphere modulo p

Let $(E,p),r,N,l_0,n,w_N,\mathcal A,\mathcal L_m$ be as in [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md). We write $A_m$ for the image of $\mathcal L_m$ in $\mathcal A/p\mathcal A$. Allow also $A_0$ from the original vertex with all markings. The non-CM $p$-isogeny tree is rooted at $E$. For $m\ge1$ let $B_m\subset A_m$ be spanned by the last translation derivatives at its vertices using the reverse lines as fixed lines. Let $K_m\subset A_m$ be spanned by the differences between any two markings over the same vertex with the same sibling data. Include $K_0$ with this convention.

**Theorem.** For $m<M$,
$$
        K_m\ \subset\ B_{m+1},\qquad
        \dim K_m=\begin{cases}
           (p-2)w_N & m=0,\\
           n p^{m-1}(p-2)w_N & m\ge1.
        \end{cases}                                                        \tag{1}
$$
Thus for adjacent distances $m,m+1$, $1\le m<M$, the elementary abelian saturation quotient has dimension at least $n p^{m-1}(p-2)w_N$. The deficit for all the positive distances through $M$ is at least
$$
                     n(p-2)\frac{p^{M-1}-1}{p-1}\,w_N .                     \tag{2}
$$
In particular all marking differences through distance $M-1$, including at the root, are contained in the **single** space $B_M$.

We prove the assertion by keeping the translation orientations when reversing an edge. All identities below denote maps on the same sibling spaces, with prime-to-$p$ data identified along the tree. On a fixed sibling pair the initial auxiliary isogeny may always be applied first. This keeps the incidence calculations identical, using the pairing root transported to its power by the auxiliary degree.

## 1. An identity at every directed edge

For an edge from a vertex $v$ to a neighbor $z$, choose a generator $P$ of the corresponding line on $E_v[p]$. Use $\zeta$ to measure determinants and complete to a basis $(P,Q)$ of determinant one. Define $L(v,P)$ to be the order-$p-2$ marking derivative on the **target** $z$ normalized as in [the rooted identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md). Thus for $\phi:E_v\to E_z$ the translation is $R\mapsto R+\phi Q$ where $\widehat\phi R=P$. This derivative is independent of marking and satisfies $L(v,aP)=a^2 L(v,P)$. At any vertex use the same primitive pairing root. Formula (1) of the rooted identity is valid after a change of starting curve since it is universal.

For a vertex $v$ and each line $x$ on $E_v[p]$, let $v_x$ be the corresponding neighbor. Choose generators $P_x$ on $E_v$ and use $L_x=L(v,P_x)$. On the edge from $v_x$ back to $v$, start with $\phi_x Q_x$ where $\det(P_x,Q_x)=1$. The rooted identity for lengths one and two gives
$$
              L(v_x,\phi_x Q_x)
                  =\sum_{y\ne x}\det(P_y,P_x)^{p-3}L_y .                    \tag{3}
$$
Indeed the returning isogeny is $\widehat\phi_x$. Its transported second vector on $E_v$ is $-P_x$: one may take the second vector on $E_{v_x}$ to be $-R$ if $\widehat\phi_x R=P_x$. The continuations use precisely the generators $S$ satisfying $\phi_x S=\phi_x Q_x$, i.e. $\det(S,-P_x)=1$. The unique such generator of $y$ is $P_y/\det(P_y,-P_x)$, giving (3) by the square scaling. Equivalently one can use the value zero for the diagonal term. This formula uses equality of the rooted constants for the two lengths.

All formulas may be taken over the common projective field: any missing frames at the indicated vertices can be adjoined by a prime-to-$p$ scalar extension. For (3) only the markings at $v$ and its immediate neighbors, with the specified lines on the sources, are needed. Even when $v_x$ is outward, the second edge after returning goes to a neighbor of $v$ and all these frames occur through distance $m+1$ if $v$ has distance $m$. One can alternatively apply the universal rooted formula with the individual frames at those endpoints. The translation operator only permutes markings and the resulting identities descend by prime-to-$p$ corestriction.

## 2. The independent columns

At any fixed positive distance $j$ the forward-edge derivatives ending there are a direct sum of $n p^{j-1}$ copies of the sibling spaces, by §3 of maximal fixed-distance rank. They span $B_j$. Each incoming forward derivative is the sum of its outgoing continuations by the same length-one versus length-two identity. This proves $B_j\subset B_{j+1}$ for $j<M$, with nonzero coefficients for every continuation. In particular throughout the tree each such expansion is supported on precisely the indicated descendant subtree.

For a vertex $v$ at distance $m<M$ all $n$ maps $L_y$ in (3) are independent and take values in $B_{m+1}$. At the root this is the forward assertion. At positive distance $p$ of the maps are forward. The reverse map to the parent is, by (3) at that parent, a sum with nonzero coefficients of the other outgoing maps there, including the further reverse map when the parent is not the root. Inductively this expression is nonzero and is supported outside the subtree of $v$ in the independent forward columns of $B_{m+1}$. The forward maps from the parent to the siblings of $v$ have disjoint nonempty supports there and the further reverse map is supported outside the parent's subtree. This proves the assertion. Independence here and below refers to the full sum of copies of the sibling spaces, so it includes all auxiliary multiplicities.

## 3. All marking differences at a vertex

The matrix in (3) has rank $p-2$ over $\mathbf F_p$. Indeed the powers of the linear forms $\det(Z,P_x)^{p-3}$ span the degree-$(p-3)$ binary forms by Vandermonde on affine slopes and nonvanishing of the binomial coefficients. Evaluation on the $P_y$ is injective since a form of degree $p-3$ cannot have $p+1$ projective zeros unless zero.

Consequently the left sides of (3) at $v$ span $p-2$ copies of the sibling spaces, by §2. Each is a marking difference combination on $v$, since the order of the derivative is positive. Conversely all marking differences at $v$ have rank at most $p-2$ per sibling modulo $p$. Indeed the universal marking lattice of §1 of the rooted identity is free of rank one over $\mathbf Z_p[\zeta_p]$, and every marking has the same nonzero image in its quotient by $\sigma-1$. Differences therefore lie in $(\sigma-1)\mathcal T$, of image dimension $p-2$ in $\mathcal T/p$. These are identities in the universal maps before evaluation, so the upper bound holds even at the original vertex. This proves equality and containment in $B_{m+1}$.

For positive $m$ the different vertices in $A_m$ contribute independently. To see this integrally modulo $p$, at each vertex the maps generated by all markings factor through the same free rank-$(p-1)$ marking lattice for each sibling basis element. Their combined dimension bound is attained by the fixed-distance theorem, so the sum is direct. This proves (1). Finally $B_m\subset K_m$ for $m\ge1$. Applying the adjacent elementary-divisor assertion and the smallest-distance argument of §3 of maximal fixed-distance rank gives (2).

The step from one derivative to all marking differences uses the $p+1$ different possible reverse lines at a vertex. Their span still misses the common multiplicative projection of the markings.
