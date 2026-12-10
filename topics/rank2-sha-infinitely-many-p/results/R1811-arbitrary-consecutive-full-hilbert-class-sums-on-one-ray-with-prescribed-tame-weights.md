# R1811 — Arbitrary consecutive full Hilbert class sums on one ray with prescribed tame weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-arbitrary-consecutive-full-hilbert-class-sums-on-one-ray-with-prescribed-tame-weights.md)。以下保留全部证明正文。

# Arbitrary consecutive full Hilbert class sums on one ray with prescribed tame weights

We prove a simultaneous assertion for the [even horizontal logarithm](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md). One may sum over the **whole Hilbert class group** and all descending lines at a split prime $q$, with their actual additive weights. On a single common path at a second prime $r$ the two consecutive totals can be prescribed arbitrarily. A path can in particular be chosen so the sum over **all** its continuations of any given length is nonzero simultaneously for every length. We specify exactly the section used to compare paths in different Hilbert classes.

Use the same $E,N,\phi$ and sufficiently large prime $p\equiv2\bmod3$. Let $F$ have fundamental discriminant $-pb$ with $p\nmid b$, with $2,3,5$ split and $p\nmid h_F$. Put $H=\operatorname{Cl}(F)$ and $k=\mathbf F_{p^2}$. Take a prime $q\nmid pN$ split in $F$ with $p\mid q-1$ and $p\nmid a_q(E)-2$. Choose a prime $r$ split in $F$ satisfying
$$
                    r\equiv1\bmod pq,\qquad
                    \operatorname{Frob}_r(E[p])=-I .                 \tag{1}
$$
There are infinitely many such $r$. The scalar $-I$ is a square in the large nonsplit CM Cartan and hence can act trivially on $F$. It fixes $\mu_p$. The additional field $\mathbf Q(\mu_q)$ is disjoint from $F(E[p])$ by ramification at $q$. Thus Chebotarev gives (1). Fix additive characters $s_q,s_r$ on the respective ring class groups of conductors $q,r$ onto $\mathbf F_p$, nonzero on the respective conductor kernels. These exist by $p\nmid h_F$ and the local cyclic groups of orders $q-1,r-1$.

## The common path and the sum

Fix a marked CM point $X_0$ of conductor one with the chosen Heegner marking. The $q-1$ downward lines at $q$ give conductor-$q$ points indexed by the corresponding coset of the local conductor group. Write their $s_q$ values as $w(L)$. Put $w=0$ at the two horizontal lines. Then $w$ is a nonzero function of sum zero on the $q+1$ lines, since the values on the downward lines run uniformly over $\mathbf F_p$. Choose a projective basis $\beta_0$ of the $q$-torsion so that these are weights on an abstract $\mathbf P^1(\mathbf F_q)$.

A common $r$-path starts at $X_0$ and takes only downward $r$-edges. At its endpoint $X_n$ of conductor $r^n$ take the transported $q$-basis. For a line $L$ of nonzero weight, or any downward $q$-line, let $X_{n,L}$ be the conductor-$qr^n$ quotient by that transported line. For each $h\in H$ choose once and for all an integral ideal $\mathfrak a_h$ of class $h$ prime to $pqrN$ with both additive characters zero on its contractions. Use $\mathfrak a_1=(1)$. The ideals are specified further below and are independent of $n$ and the common path. Define
$$
                 S_n=\sum_{h\in H}\sum_{L\ {\rm down}}
                      w(L)\,\varepsilon(\mathfrak a_h X_{n,L})
                         \quad\in k.                                 \tag{2}
$$
Here $\mathfrak a_h$ acts by the ideal isogeny and $\varepsilon$ is the even horizontal logarithm divided by $p$ and reduced, as in the harmonic calculation. All these values may be taken in $k$. Indeed every supersingular curve has a model over $k$ with Frobenius $-p$, on which the markings and endomorphisms are defined. One can also see the residue degree bound directly since the ramified prime's class in each preceding ring class group has order dividing two.

The weights $w(L)$ are the true $s_q$ values for the terms of (2). Projection from conductor $qr^n$ to conductor $q$ undoes the $r$-path and the chosen ideals have $s_q=0$. Likewise all terms in (2) have the same $s_r$ value determined by the first $r$-edge. The entire prescription is therefore available inside any desired $s_r$ value. The section $h\mapsto\mathfrak a_h$ need not be multiplicative. At any fixed positive length, summing also over **every** common $r$-path gives the whole ring class fiber over the indicated choices at $q$ and $r$. This follows from the separate local conductor kernels, or by undoing the chosen ideals over each Hilbert class.

For a suitable fixed section as above, given **any** nonempty finite initial downward $r$-path, for every sufficiently large $n$ its continuation can be chosen to give
$$
                       (S_{n-1},S_n)=(a,b')                          \tag{3}
$$
for **any** prescribed pair in $k^2$. For this continuation let $T_j$ be the sum of (2) over all $r^j$ further continuations to length $n+j$. Then
$$
                      T_j=(-1)^j\big((j+1)b'+j a\big)
                            \quad(j\ge0).                            \tag{4}
$$
In particular $(a,b')=(-1,1)$ gives $T_j=(-1)^j$ for all $j$. This strengthens nonvanishing at just one length and throughout one weight. The initial prefix in (3) may be arbitrary. The additional choice of continuation to length $n$ is essential in this assertion.

## The orientation and its linear variation

We use the prime-to-$p$ transport graph and the even walk argument of [the fixed-weight count](../notes/2026-12-10-almost-all-horizontal-terms-are-nonzero-even-inside-one-fixed-tame-weight-and-one-common-conductor.md). At a supersingular marked vertex $x$ write $\Lambda_x,Q$ for the ternary lattice and $P_x$ for the harmonic weight. Use a label $v\in\Lambda_x/p\Lambda_x$ with $Q(v)=b$ and a nonzero vector $t$ in the radical of this reduced form. They start with the orientation $\sqrt{-pb}$ and any such $t$ at the initial point and are transported by conjugation along prime-to-$p$ isogenies. Put
$$
             f_x(v)=\overline{P_x}(v)/b,\qquad
             G_x(v,t)=h_{1,x} A_x(t)C_x(v)/b .
$$
The functions $A_x,C_x$ and coefficient $h_{1,x}$ here are those of the crystalline matrix and the local expansion in the harmonic calculation. That calculation gives
$$
                f_x(v+i t)=f_x(v)+i G_x(v,t),
                           \qquad i\in\mathbf F_p .                  \tag{5}
$$
The value of $\varepsilon$ after any descending conductor factors is $f_x(v)$ since the discriminant generator and the square denominator scale together.

We recall two local actions preserving the norm-one walk component. First, at a fixed vertex all $v\mapsto v+i t$ can be realized by conjugation by local norm-one units fixing $t$, by the radical calculation of the fixed-weight count. Second, conjugation by a norm-one unit $\eta$ of an unramified quadratic subfield at $p$ fixes $t$ and multiplies $G_x$ by a scalar running over the squares in the norm-one residue group. Indeed in the crystal basis the reduction of $\eta^*$ is upper triangular with diagonal $u,u^p$ for $u\in k^\times$, $u^{p+1}=1$. These are the two residue embeddings, by the norm and trace on that quadratic subfield. For $\eta v\eta^{-1}$ the matrix is $(\eta^*)^{-1}v^*\eta^*$, so $C$ changes by $u/u^p$ and the radical coordinate $A(t)$ is fixed. This follows directly from the entries of (3) of the harmonic calculation, since the lower left entry of $\eta^*$ is divisible by $p$. The same scalar works after transport along **every** prime-to-$p$ edge by conjugating $\eta$ along that edge. Its two diagonal entries on the special Hodge line and quotient are unchanged. In particular this set of scalars contains an element outside $\mathbf F_p$ since $(p+1)/2>2$.

## The exact span of the split weights

For $X=\mathbf P^1(\mathbf F_q)$ the orbit of $w$ under $\operatorname{PSL}_2(\mathbf F_q)$ spans the full sum-zero space over $k$, including when $p\mid q-1$. Indeed move a nonzero coordinate to infinity and average over all $q$ translations. Their number is invertible in $k$. This gives a nonzero multiple of
$$
                   e_\infty-q^{-1}\sum_{a\in\mathbf F_q}e_a .
$$
Transitivity and differences give all $e_i-e_j$, since $1+q^{-1}\ne0$ in $k$. This proof also shows that if $w$ is paired with a nonconstant vector on $X$, the resulting function of the projective basis is nonconstant. For detail, constancy would give an invariant functional on the span of $w$. There is no such nonzero functional, since the permutation space splits as constants and sum-zero vectors by $p\nmid q+1$, and every invariant functional on the permutation space is a multiple of summation.

For a state $z=(x,v,t,\beta)$ with projective $q$-basis $\beta$, define
$$
          D(z)=\sum_{L\in X}w(L)\,G_{x_L}(v_L,t_L),                 \tag{6}
$$
where the subscript denotes transport through the $q$-isogeny along $\beta(L)$. The zero weights on the original two horizontal labels are kept in this definition. On arbitrary residual states no CM splitting at $q$ is needed to evaluate the sum. Define $J(z)$ by the same formula with $f$ instead of $G$. Thus replacing $v$ by $v+i t$ changes $J$ by $iD$.

## All slopes on an ordered pair of neighboring states

The following transport argument uses a fresh auxiliary prime $\ell\nmid pqrN$. Fix a starting state with its $q$-basis. Consider the set $\mathcal Z$ of states reachable by even $\ell$-walks, and first allow reversals. The base graph on the marked curves has an even walk between any two vertices. At the endpoint of an even walk one may independently change the $p$-labels by any local norm-one conjugation and the $q$-basis by any projective special linear change. If a cyclic $r$-line is also tracked it may be changed arbitrarily independently. Indeed strong approximation away from $\ell$ for the norm-one group, as in the fixed-weight count, gives a rational norm-one element in $\mathcal R_x[1/\ell]$ with the desired approximations at $p,q,r$. Clear its denominator by an $\ell$-power to give an even closed walk. At split primes the integral special linear group acts transitively on cyclic subgroups of each fixed prime-power order. This argument permits additional independent level markings at finitely many other primes.

The set $\mathcal Z$ is stable under $r$-edges, transporting the $q$-basis and $p$-labels. Indeed reach the target marked point by an even $\ell$-walk. Relative to that walk the desired map at $p$ has square norm, by $r\equiv1\bmod p$, so after a central scalar its conjugation is realized by a norm-one unit. The analogous change on the $q$-basis has square determinant class by $r\equiv1\bmod q$, and is thus projectively special linear. These adjustments are simultaneous. The projection forgetting $\beta$ is likewise stable under $q$-edges by $q\equiv1\bmod p$. These comparisons can be made by composing the desired prime-to-level maps with the inverses of the walk maps locally. The local determinants are the degrees at the split primes by the Weil pairing.

Some $z\in\mathcal Z$ has a nonconstant vector $(G_{x_L}(v_L,t_L))_L$. Otherwise in the projected graph every vertex would have all its $q$-neighbors equal in $G$, so $G$ would be constant along even $q$-walks. Reach a vertex where $h_{1,x}\ne0$ by an even $q$-walk, and then use an even $q$-loop realizing a norm-one rotation at $p$. At this vertex $G\ne0$ by $Q(v)=b\ne0$, and the rotation changes it, a contradiction. By the split weight span, $D$ therefore varies under the projective special linear changes of some $q$-basis in $\mathcal Z$. Those changes can themselves be made by even $r$-loops, using strong approximation away from $r$ with the $p$-labels fixed.

It follows that
$$
        \big\{ (D(z),D(z')):\ z\in\mathcal Z,\quad
                           z\longrightarrow z'\text{ an }r\text{-edge}\big\}
                      \quad\text{spans } k^2\ \text{over }\mathbf F_p .
                                                                         \tag{7}
$$
First the span over $k$ is all of $k^2$. Otherwise one linear relation holds on all edges. If one coefficient vanishes this forces $D=0$. If both are nonzero, reversing edges shows constancy of $D$ on even walks, again impossible. Next, simultaneous norm-one rotation at the source and transport to the target multiply both entries by a common scalar outside $\mathbf F_p$, as proved after (5). The rotated edge is available since the $r$-line at the source may be kept fixed independently. Thus the $\mathbf F_p$-span contains the $k$-line of each pair, proving (7).

Every such edge pair can be obtained by transporting **one fixed initial $r$-line** along an even $\ell$-walk. After reaching its source adjust the transported line by the independent local action at $r$. Moreover all $v+i t$ changes can be made simultaneously at the source and along that edge without disturbing the other markings. For any finite list of these possibilities a common sufficiently long even length suffices, with no immediate reversals. This is the directed-edge connectivity and period-at-most-two result of the fixed-weight count, applied to the finite cover tracking the $p$-labels, projective $q$-basis and $r$-line. Equivalently on a bipartite component all the specified endpoint states are in the even part. The first edge is free to be chosen for these $\ell$-walks.

## Choosing the section and synchronizing the Hilbert classes

There are at least four nonidentity Hilbert classes for sufficiently large $p$. In fact if a prime over $2$ has class order $d$, a generator of its $d$-th power is nonrational, since $2$ splits. Its norm $2^d$ is at least $pb/4$ by the imaginary quadratic norm formula. This lower bound on $d$ suffices.

For every $h\ne1$ choose a representative prime ideal $\mathfrak m_h$ of distinct rational prime norm $m_h$ away from all previous levels with $s_q=s_r=0$ on its contractions. The local conductor groups at $q,r$ allow any Hilbert class to be lifted with these two values, and Chebotarev in the ring class field of conductor $qr$ supplies the primes. Use the appropriate ideal or its inverse class according to the action convention. Select four different nonidentity classes. For each of those four take a further distinct rational prime $\ell_h$ splitting completely in $F[qr]$ and an ideal $\mathfrak l_h$ over it, so its contraction at conductor $qr$ is principal. Avoid all other chosen primes.

Fix a common reference state at the initial supersingular point, with the starting $p$-labels, the initial $q$-basis and one chosen outgoing $r$-line. At this state fix the kernels for the $\mathfrak m_h$-isogenies. For each selected $h$ take its starting state in (7) to be the transport by this $\mathfrak m_h$-isogeny, use the transported outgoing $r$-line and take $\ell=\ell_h$. Each of the four sets in (7) spans the four-dimensional $\mathbf F_p$-space $k^2$, so we can successively select one pair from each set forming a basis. For each selected pair take also the $p$ simultaneous radical shifts of its source and target, and realize all those options at one sufficiently large even length $L_h$ of $\ell_h$-walks as above.

Now use the fixed ideals
$$
       \mathfrak a_h=\mathfrak m_h\mathfrak l_h^{L_h}
                        \quad\text{for the four selected classes},
                 \qquad
       \mathfrak a_h=\mathfrak m_h
                        \quad\text{for other }h\ne1 .
$$
All have the stated class and character values. Each additional ideal power gives one cyclic kernel of order $\ell_h^{L_h}$ on the original marked curve. Track these four kernels, the $m_h$ kernels, the projective $q$-basis and the $p$-labels along the **common** $r$-path. At the reference state each $\ell_h^{L_h}$ kernel can be set independently to any cyclic subgroup of that order by an even $r$-loop. The preceding $\mathfrak m_h$-isogeny identifies the $\ell_h$-torsion towers isomorphically. Thus prescribing a cyclic kernel is exactly prescribing the desired walk with no immediate reversal of length $L_h$ on its target. All the other fixed markings can be kept as prescribed. The outgoing $r$-edge of the reference state is chosen after the common walk, so it can be the one used in constructing the four pairs.

For each $h$ the contribution to (2) at the two ends of this final $r$-edge is the pair of $J$ values of its transported states. This is because the prime-to-$qr$ kernels commute with taking the $q$ and $r$ quotients, and their chosen ideal classes have zero character values. For the four selected $h$ the independent shifts $i_h\in\mathbf F_p$ add the selected basis pairs multiplied by $i_h$, by (5) and (6). The remaining contributions, including the identity class, are fixed. This gives every element of $k^2$ on the indicated final edges.

To see the required lengths, use the connected component of the finite $r$-cover retaining all these independent labels. It contains an odd closed walk. Indeed an odd closed walk in the base exists by nonbipartiteness. Its action at $p$ can be undone by a norm-one unit up to scalar by (1), and the change at $q$ is projectively special linear by (1). All cyclic kernels at the other primes can be restored by independent special linear actions. Realize these corrections by an even $r$-loop. Consequently the directed graph without immediate reversals is strongly connected and aperiodic, by the same incoming-edge argument as in the fixed-weight count. From **any** fixed downward prefix every one of the finitely many prescribed terminal edges is reached at every sufficiently large length. The initial downward condition and absence of immediate reversals ensure that all subsequent CM steps really are downward. This proves (3).

## Descendant sums

At a nonempty path the Hecke relation at $r$ sums the $r$ downward neighbors and the unique upward neighbor to $a_r$ times the present point on $E$, up to fixed cusp torsion. It commutes with the transported $q$-lines and all the fixed ideals. The reverse edge restores the preceding labels because the dual composition is scalar. Taking logarithms, the even part, division by $p$ and reduction therefore gives
$$
       T_0=S_n,\qquad T_1=a_r S_n-S_{n-1},\qquad
       T_j=a_r T_{j-1}-r T_{j-2}\quad(j\ge2).
$$
Here each parent two steps back is counted $r$ times. Equation (1) reduces this to (4). For a prefix fixed without further choice the same formula states exactly which later lengths have nonzero descendant sum. The proof makes no claim that summing over **all** initial $r$-branches, or over the entire ring class group at $r^n$, retains nonvanishing. That additional cancellation remains to be controlled.