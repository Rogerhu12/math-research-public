# R2262 — The entire saturated Kummer lattice on close cyclic directions and unequal orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-entire-saturated-kummer-lattice-on-close-cyclic-directions-and-unequal-orders.md)。以下保留全部证明正文。

# The entire saturated Kummer lattice on close cyclic directions and unequal orders

Take $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, $p$ sufficiently large split in $F$ and the CM field, and use the tridiagonal full-spectrum fields $D/F$ of group $G=C_{p^B}^2$ at any $B\ge1$. Put
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\qquad
 \delta=\operatorname{corank}T,\qquad w=\tfrac12\ell(T/T_{\rm div}),
 \qquad r=1+\delta .
$$
Let $V$ be the positive compact Selmer lattice at the origin of rank $r+1$. Its reduction $V/p^B$ is the positive divisible finite Selmer packet in the original group. This includes both rational point directions. A set $\mathcal S$ of $k$ distinct cyclic degree-$p^B$ subfields is specified by projective quotient rows modulo $p^B$. Use
$$
 L_{\mathcal S}=E(D)^\wedge_p\ \cap\
 \sum_{C\in\mathcal S}\ker\big(\operatorname{Tr}_{C/F}:
                    E(C)\otimes\mathbf Q_p\to E(F)\otimes\mathbf Q_p\big)
$$
in the rational point space. It is the entire saturated trace-zero point lattice with nontrivial characters supported in that union. By full spectrum it is also obtained from the rational orbits of the traces of the one conductor point. Define
$$
             Y_{\mathcal S}=\{v\in V/p^B:
              \operatorname{res}_{D/\mathbf Q}v\in\kappa_B(L_{\mathcal S})\}.
$$
Here $\kappa_B$ is the finite Kummer map modulo $p^B$. Completed points give the same finite classes as actual points.

For $1\le m\le B$ let $k_m$ be the number of distinct reductions of the rows modulo $p^m$. For $1\le i\le\min(k,r+1)$ set
$$
                  c_i=\min\{m:k_m\ge i\}-1 .                       \tag{1}
$$

**Theorem.** Suppose $k\le r+1$, or that the rows omit at least one projective residue modulo $p$. In the second case $k$ can be arbitrarily large. In suitable coordinates of $V$ there is a subgroup
$$
         Y^0_{\mathcal S}=\bigoplus_{i=1}^{\min(k,r+1)}
                  p^{c_i}\,(\mathbf Z/p^B)e_i
$$
such that, for a constant $e=e(p)\ge w$ independent of $B$ and of the directions,
$$
           p^w Y^0_{\mathcal S}\ \subseteq\ Y_{\mathcal S},\qquad
           p^{e-w} Y_{\mathcal S}\ \subseteq\ Y^0_{\mathcal S}.      \tag{2}
$$
In particular when $w=0$,
$$
               Y_{\mathcal S}\simeq
                    \bigoplus_{i\le\min(k,r+1)}
                                   \mathbf Z/p^{B-c_i}.             \tag{3}
$$
The integral coordinates are given below. The losses in (3) are the individual levels of first separation. In contrast, interpolation using only a sum of cyclic lattices can lose sums of pairwise contact orders. For example if $k\le\min(p,r+1)$ rows coincide through depth $c>0$ but separate completely at the next level, the lengths in (3) are $B$ once and $B-c$ with multiplicity $k-1$.

## Duality before restriction to the old block

Use the [full-spectrum calculation](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md). In the formal ring $\mathcal R=\mathbf Z_p[[X,Y]]$ take the group parameters $\sigma-1,\tau-1$ and $\mathfrak m=(X,Y)$. Passing from the odd parameters leaves all initial forms unchanged. For $f$ the integral Pfaffian column we have
$$
         p^e\mathfrak m^r\subseteq(f_j)_j\subseteq\mathfrak m^r,\qquad
                         [f]_r=p^w H .
$$
Here $[\,]_r$ is the part homogeneous of degree $r$. The vector $H$ lives in $V$ and its coordinates form a basis of $W_r=\mathbf Z_p[X,Y]_r$. Take $e=0$ if $w=0$. Identify $V^\vee$ with $W_r$ by $\theta:a\mapsto aH$. These statements also follow from the setup of the [saturated norm calculation](../notes/2026-12-12-how-many-cyclic-subfields-are-needed-for-the-first-two-old-point-norms.md).

Let $\mathcal E_{\mathcal S}$ be the lattice of all $[g]_r$ for $g\in\mathfrak m^r$ vanishing on every nontrivial character belonging to the selected fields. Let $\mathcal A$ be the image under $\theta$ of the restrictions to $V$ of the rows $A(0)$ as $A$ ranges over integral formal rows for which $Af$ vanishes at those characters. Taking initial terms, and conversely expressing $p^e g$ as a row times $f$, gives
$$
               p^{e-w}\mathcal E_{\mathcal S}\subseteq\mathcal A,
                    \qquad p^w\mathcal A\subseteq\mathcal E_{\mathcal S}.
                                                                    \tag{4}
$$
In the ambient free group-ring parameter module use the perfect pairing given by the identity coefficient of the product of a row and a column. The integral orthogonal of $L_{\mathcal S}$ consists exactly of the images of rows used to define $\mathcal A$. Indeed, rationally each allowed nontrivial component is the line spanned by $f$, with no trivial component in the trace-zero lattice. Pairing against every multiple on each component tests the indicated vanishing. The integral intersection of that rational space with the ambient module is $L_{\mathcal S}$: an integral graph kernel with trace zero is a point by full spectrum and compact Kummer saturation. A rational vector supported in the indicated union is a sum of rational trace-zero subfield vectors by character decomposition. All integral rows lift formally.

Restriction of an old parameter $v$ at precision $B$ is represented by $N_Gv$ with $N_G=\sum_{g\in G}g$. Its pairing with each such row is $A(0)v$ modulo $p^B$. Since $L_{\mathcal S}$ is saturated, orthogonality modulo $p^B$ to its integral orthogonal is **equivalent** to lying in its reduction. This follows by extending a basis of the saturated summand to a basis of the ambient free $\mathbf Z_p$-module and using the dual basis. The compatible finite graph identifies this reduction with the indicated finite Kummer parameters. Thus $Y_{\mathcal S}$ is exactly the annihilator of $\mathcal A$ modulo $p^B$. Taking $Y^0_{\mathcal S}$ to be the annihilator of $\mathcal E_{\mathcal S}$ proves (2). It remains to calculate this latter lattice.

## The computation in a single affine chart

Choose generators so all the rows have the form $[1:t_i]$ with integral lifts of the $t_i$. Order these so that for each $m$ the first $k_m$ are a complete set of representatives of their distinct residues modulo $p^m$. This is done by successively extending the previous list of representatives through each level. Put
$$
     h_i(X)=(1+X)^{t_i}-1,\qquad
     D_j(X,Y)=\prod_{i=1}^j\big(Y-h_i(X)\big),\qquad D_0=1 .
$$
Division by the monic distinguished polynomial $D_k$, or successive subtraction of the evaluation at $Y=h_i(X)$ and division by $Y-h_i(X)$, writes
$$
               g=\sum_{j=0}^{k-1} a_j(X)D_j+D_k Q .
$$
If $g\in\mathfrak m^r$ then $a_j(X)$ has order at least $\max(0,r-j)$ and $Q$ has order at least $\max(0,r-k)$. This follows at each subtraction since $h_i(0)=0$ and division by the linear initial form lowers the order by exactly one for a nonzero multiple.

At any primitive $p^m$-th root $\zeta$ put $X=\zeta-1$. The first $k_m$ arguments $h_i(X)$ are distinct, and every further one repeats one of them. All terms $D_j$ with $j\ge k_m$ vanish at all these arguments. The earlier terms give an invertible triangular evaluation matrix over the field, without any need for an integral inverse. Thus vanishing of $g$ on this entire level says exactly $a_j(\zeta-1)=0$ for all $j<k_m$. As $m$ varies this is equivalent to
$$
        a_j(X)\ \in\ N_{B,c_{j+1}}(X)\mathbf Z_p[[X]],\qquad
        N_{B,c}(X)=\frac{(1+X)^{p^B}-1}{(1+X)^{p^c}-1}.
                                                                    \tag{5}
$$
Here for $j\ge r+1$ use the same first-separation definition through $i=k$. For (5), divide by the distinguished product of the required cyclotomic polynomials; its remainder vanishes on all its distinct roots, hence is zero. The constant of $N_{B,c}$ is $p^{B-c}$ and its order in $X$ is zero.

Consequently in degree $r$ the lattice $\mathcal E_{\mathcal S}$ has a diagonal basis. For $j<k$, $0\le j\le r$, it has the generator
$$
              p^{B-c_{j+1}} X^{r-j}\prod_{i=1}^j (Y-t_i X).
                                                                    \tag{6}
$$
Indeed take $a_j=X^{r-j}N_{B,c_{j+1}}$ and all other terms zero. For $k\le r$ the remaining forms are all multiples of $\prod_{i\le k}(Y-t_i X)$ in degree $r$, with no $p$-factor. Together the underlying forms without the displayed $p$-powers are an integral basis by triangularity in $Y$. Dual coordinates give exactly (3), and the lattice $Y^0_{\mathcal S}$ as specified even when $w>0$.

## Combining all the residue disks

Assume $k\le r+1$. Divide the rows into nonempty sets $\mathcal S_\alpha$ by their residual direction, of sizes $n_\alpha$. In each disk take a chart as above, and let $D_\alpha$ be the full product $D_{n_\alpha}$ in that chart, written back in the common formal parameters by the group-basis change. Its initial homogeneous polynomial $d_\alpha$ reduces to a unit times the $n_\alpha$-th power of the linear form of that direction.

For each $j\ge k-1$ there is a simultaneous surjection
$$
 W_j\longrightarrow
     \bigoplus_\alpha W_j/(d_\alpha W_{j-n_\alpha}),
                                                                    \tag{7}
$$
where $W_j$ denotes binary homogeneous forms of degree $j$ and is zero in negative degrees. The quotients are free of ranks $n_\alpha$ by the respective triangular bases. Modulo $p$ the kernel is divisibility by the full product of the pairwise coprime powers of the distinct linear factors. Its dimension is $j+1-k$, so the map is onto by counting dimensions and then Nakayama.

It follows that a form $P\in W_r$ is in $\mathcal E_{\mathcal S}$ if it is in $\mathcal E_{\mathcal S_\alpha}$ for every $\alpha$. To see sufficiency choose for each disk a vanishing series $g_\alpha$ with common degree-$r$ term $P$ and order at least $r$. Seek a formal series $g$ with that same initial term which agrees with $g_\alpha$ modulo $D_\alpha$ simultaneously. Starting at $P$, at each degree $j>r$ choose the correction by (7) to agree with the residual errors modulo the $d_\alpha$. Subtract appropriate multiples of $D_\alpha$ from those errors to pass to degree $j+1$. The corrections and the multipliers converge in the degree filtration, giving the required congruences. Each $D_\alpha$ vanishes identically on its disk's selected lines. This proves the assertion.

Now apply (7) in degree $r$. In the independent summands the conditions are precisely (6) for each disk, since the unrestricted directions in the affine calculation form the submodule of multiples of $d_\alpha$. Splitting the surjection gives an integral basis with all these elementary factors and the unrestricted kernel. The multiset of separation levels for the disks together is the global multiset in (1), since the number separated at every level is additive over disks. This proves the theorem, including when every projective residue occurs.

## Two unequal orders at the sharp degree when the reduced part vanishes

Suppose $\delta>0$ and fix any two divisible usual classes $z_1,z_2$ generating a subgroup of type $(p^a,p^b)$, of respective orders $p^a,p^b$ with $a\ge b\ge1$. There is a field $L/F$ with
$$
                  \operatorname{Gal}(L/F)
                     \simeq C_{p^{a+w}}\times C_{p^{b+w}}            \tag{8}
$$
where both classes die, by points in the saturated rational orbit of **one** conductor trace. When $w=0$ this attains the [two-class degree lower bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md) exactly for arbitrary unequal orders. In particular this uses no estimate of $\delta$ in terms of $p$.

Set $B=a+w$, $c=a-b$ and take the rows $[1:0],[1:p^c]$. The duals to the first two unscaled polynomials of (6), in the coordinates $\theta$, are
$$
                    H(1,0),\qquad
            \frac{H(1,p^c)-H(1,0)}{p^c}.
$$
They vanish on the remaining unrestricted polynomial multiples. The two vectors form a primitive independent pair even for $c>0$, by the integral triangular basis. Choose the placement of the free block so that they project in the quotient of $V$ by the old point plane to chosen lifts of $z_1,z_2$ at levels $a,b$ respectively, up to a common unit. The two lifts are independent modulo $p$ because the top order-$p$ multiples of the given classes are independent. This placement is possible by the [integral prescription](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md), since the tridiagonal minors give a fixed integral basis of the degree-$r$ forms in the chosen free basis. The common determinant unit can be removed by scaling the representatives. No plane avoidance condition is needed here.

By (2) multiplying those vectors respectively by $p^w,p^{w+c}$ places both in $Y_{\mathcal S}$ at precision $B$. Their usual images at that precision are exactly the prescribed classes, after removal of the unit. The two cyclic fields generate the field $L$ of (8), by the two indicated rows. The points in $L_{\mathcal S}$ descend to completed points of $L$ because the rational support is fixed over $L$ and taking invariants commutes with flat completion of the finitely generated point group. Finite Kummer descent from $D$ to $L$ is injective on cohomology by $E(D)[p]=0$. This vanishing follows from $E(F)[p]=0$ and the $p$-group fixed-vector property. Thus both usual classes die over $L$. All required rational eigenspaces occur in the one trace to $L$ by full spectrum. If the original coefficient precisions $a,b$ are desired for the representatives, the two level-$B$ point classes are killed by $p^a,p^b$ respectively. Divide the points in the saturated lattice by $p^{B-a},p^{B-b}$ respectively and use injectivity on cohomology for the finite coefficient inclusions, again by absence of $p$-torsion. Finally a saturated rational character subspace in the point group commutes with completion, so actual integral representatives at these finite precisions may be chosen there.

The statement concerns restriction to varying auxiliary fields. It does not imply that the original divisible subgroup is zero for any new study prime.