# R2814 — One known division point bounds every elementary divisor of the usual primary group at all large primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-known-division-point-bounds-every-elementary-divisor-of-the-usual-primary-group-at-all-large-primes.md)。以下保留全部证明正文。

# One known division point bounds every elementary divisor of the usual primary group at all large primes

Let $E/\mathbf Q$ be a fixed non-CM curve of Mordell-Weil rank at least two. Fix the first point $P$ of a basis for its free Mordell-Weil group. Let $p$ be sufficiently large depending only on $E$, $n=p^m$, $m\ge1$. Choose any one $D$ with $nD=P$ and form
$$
          J_m=\mathbf Q(D),\qquad K_m=J_m(\mu_n).
$$
Write $A_m=\Sha(E/\mathbf Q)[p^m]$ for the entire truncation of the usual group, and $C_m$ for the ordinary ideal class group of $K_m$ divided by all primes above $p$ and all primes of bad reduction. If $E(\mathbf Q_p)[p]=0$, there is a surjection of finite abelian groups
$$
                             C_m\twoheadrightarrow A_m.              \tag{1}
$$
At every sufficiently large good $p$, including anomalous primes, there is a surjection
$$
                             C_m\twoheadrightarrow p A_m .           \tag{2}
$$
These are statements about all elementary divisors, with no parity requirement. In particular (1) holds at **every** sufficiently large prime for the rank-two curve $y^2=x^3+5x^2-12x$ of R2733. Its rational two-torsion and Hasse's estimate give $p\nmid\#E(\mathbf F_p)$ for all sufficiently large $p$. At any single level $m\ge2$, exponent strictly less than $p^m$ in (1), or strictly less than $p^{m-1}$ in (2), implies finiteness of the whole usual primary group.

Write $V_n^0(J_m)$ for virtual $n$-units modulo $n$th powers in $J_m$ that are local $n$th powers at the primes above $p$ and all bad primes. The same dominance of elementary divisors holds with $V_n^0(J_m)$ in place of $C_m$, over the degree-at-most-$n^2$ field that omits the roots of unity. The ground fields in both bounds involve only the fixed rational point.

The fixed-depth estimate in R2806 depended on the index of $P$ in the local points. Here $P$ may be arbitrarily divisible locally. The group defining the small field is always the stabilizer of the same $D$, while the comparisons in the local proof may use **any** of the marks.

## Mixed precisions in one linear Galois module

Put $R=\mathbf Z/n$, $V=E[n]$, and let $v(g)=gD-D$. Use the additive Weil pairing $e$ and the cyclotomic character $\chi$ modulo $n$. On $N_P=V\oplus\mu_n$ use the action
$$
                 g(u,b)=(gu,\chi(g)b+e(v(g),gu)).                   \tag{3}
$$
The cocycle identity for $v$ proves this is a linear action.

Choose two independent primitive Mordell-Weil basis directions, the first being $P$. For each elementary factor of $A_m$ of order $p^{a_i}$ lift a generator to a usual Selmer class at its **own** level $n_i=p^{a_i}$. Give the two known points levels $n_1=n_2=n$. Take as marks these lifts and the two rational points, numbering them from $1$ through $s$ and calling their respective classes $x_i$. Over $F_m=\mathbf Q(V)$ the joint translations surject onto $\bigoplus_i E[n_i]$. Indeed the reductions $[p^{a_i-1}]x_i$ at level $p$ are independent: projecting to the usual group first detects the independent socle generators, and the remaining two classes are independent in the Mordell-Weil quotient. The full-image theorem and the scalar lemma keep them independent on $G_{F_m}$. The residual translation image is all of $E[p]^s$ since this is semisimple and its simple constituent has endomorphism ring $\mathbf F_p$. Finally apply Nakayama to the finite product of modules of **different** lengths. Reduction of its $i$th component modulo $p$ is identified with $E[p]$ by the same displayed multiplication.

At each $n_i$ take the rational two-mark Heisenberg lift for $(P,x_i)$ as in R2802. No independence is needed for existence or for its unramified local choices. Normalize the first translation there to be $g((n/n_i)D)-(n/n_i)D$. In mixed coordinates $(v_i,u_i,z_i,b_i)$ of R2806 the pair
$$
                   (u_i,b_i-e(u_i,v_i)/2)
$$
is a genuine abelian cocycle for (3) at that level, by dividing the lift on the right by its first projection embedded with other coordinates zero. For the diagonal label $P$ use $(v,2z_1)$ from its one-mark lift; the diagonal multiplication has the half-pairing, so this is again an abelian cocycle for (3). Include the lower-level modules in $N_P$ using $E[n_i]\subset E[n]$ and $\mu_{n_i}\subset\mu_n$. Compatibility of the Weil pairings under multiplication and inclusion makes these equivariant. Write $f_i=(u_i,t_i)$ for the resulting global cocycles in the **one** module $N_P$ at depth $m$.

They are unramified at good primes other than $p$, and locally coboundaries at every bad prime. For the latter assertion the two-mark and one-mark lifts can be taken cohomologically trivial there. Factoring the trivializing element by its first projection gives a twisted-module coboundary, as in R2806. For the diagonal cocycle this also follows directly: if the one-mark lift is a coboundary by $(t,b)$ and $v=t-gt$, then twice its central part is $2(1-\chi)b-e(t,gt)$, the central coordinate of $(1-g)(t,2b)$ under (3).

On $G_{K_m}$ all the central coordinates $t_i$ are homomorphisms by (3); on $G_{J_m}$ they are $\mu_n$-valued cocycles. The image of the joint homomorphism on $G_{K_m}$ contains
$$
                   B=\mu_n^2\oplus\bigoplus_{i>2}\mu_{n_i}
                       \subset\mu_n^s .                              \tag{4}
$$
To see this, work over $F_m$, with translations as above. For $g,h$ in that group the central evaluation on $[g,h]$ in coordinate $i$ is $e(v(g),u_i(h))-e(v(h),u_i(g))$. For $i=1$ this is twice the ordinary alternating form. Taking pure translations in label $1$ and label $i$ generates the full $\mu_{n_i}$ in coordinate $i$ alone; using two self-directions gives $\mu_n$ in the first coordinate. The commutators fix $D$ and $\mu_n$. Central rational twists of any individual $f_i$ preserve (4).

## The rank loss takes place only in the local marks

At a chosen $p$-adic decomposition subgroup let $M$ be the group spanned in $E(\mathbf Q_p)/n$ by the embedded translation classes. The inclusion from level $n_i$ sends a local Kummer point to the class of $(n/n_i)$ times that point, so all these are still usual local classes. Let $r$ be the number of generators of $M$. Choose $r$ of the marks generating it by Nakayama and express every mark as an $R$-linear combination of those selected, with the identity on the selected rows. Subtract the same linear combination of the **global** $f_j$ from $f_i$. Every difference is locally cohomologous to a central Kummer class by the exact sequence $\mu_n\to N_P\to V$. In the nonselected rows a twist by suitable rational powers of $p$ makes these local central classes units. This does not affect any selected row. At good primes outside $p$ it introduces no inertia; at the old bad primes the local unit $n$-power quotient is trivial for all sufficiently large $p$.

All the remaining local unit classes are multiples of one generator of $\mathbf Z_p^*/(\mathbf Z_p^*)^n$. Hence, after restriction to $G_{K_m}$, the entire joint central evaluation at $p$ lies in a subgroup $L\subset\mu_n^s$ on at most $r+1$ generators: the $r$ columns of the relation matrix and the one unit column. The same $L$ works at **all** places above $p$. A global twisted-module cocycle on a conjugate subgroup is cohomologous to the transport of its original restriction. Relation coefficients are rational scalars. The transport on its remaining central submodule is a single cyclotomic scalar, and on $G_{K_m}$ a twisted-module coboundary has zero central coordinate by (3). On $G_{J_m}$ its central coordinate is a $\mu_n$-coboundary, which suffices for the Kummer-class assertion. At bad primes the classes are locally coboundaries. Consequently the homomorphism on $G_{K_m}$ into $\mu_n^s/L$ factors through $C_m$.

If $E(\mathbf Q_p)[p]=0$ then $M$ is cyclic, since the pro-$p$ completion of the local points is free of rank one. Thus $B\cap L$ needs at most two generators. If a finite abelian $p$-group with decreasing elementary exponents $a_1,\ldots,a_s$ is divided by a subgroup on at most $k$ generators, its $i$th elementary exponent is at least $a_{i+k}$. For instance apply the induced map on $p^{j-1}B/p^jB$ at each $j$: the drop in dimension is at most $k$ because the relevant subgroup is generated by a quotient of a subgroup of the $k$-generated kernel. The image in $\mu_n^s/L$ contains $B/(B\cap L)$. Elementary divisors of a subgroup are dominated by those of its ambient finite abelian group, by the usual structure theorem. Removing two largest exponents from (4) leaves exactly those of $A_m$, proving (1).

For all sufficiently large good $p$, the $p$-primary torsion in $E(\mathbf Q_p)$ is killed by $p$. Indeed the reduction kernel is torsion-free at these odd primes and $\#E(\mathbf F_p)<p^2$. Apply the local argument instead to the scaled cocycles $p f_i$ in the **same fixed module** (3) and on the same fixed base $K_m$. The local translations now span a cyclic group, because $p$ times the pro-$p$ completion is procyclic. The permitted central twists take values in $\mu_n$; the commutator subgroup still contains $pB$, enough for the same two-generator argument. Removing the two length-$(m-1)$ factors of $pB$ proves (2), uniformly in $p$. In contrast, simply using $r\le2$ without this scaling gives the full unshortened exponents after omitting the three largest entries of (4).

Finally on $G_{J_m}$ the projected central cocycle has values in $\mu_n^s/L$ with scalar cyclotomic action. Project by any $R$-linear functional of this coefficient module into $\mu_n$. The resulting Kummer class is unramified at good primes outside $p$ and locally trivial at $p$ and the old bad primes. At residue characteristic prime to $n$, unramified Kummer classes have valuation divisible by $n$. Thus these are elements of $V_n^0(J_m)$. On $G_{K_m}$ the coefficient action is trivial and their restrictions realize the full character group of the evaluation image: each homomorphism of a subgroup of a finite exponent-$n$ group into $\mu_n$ extends to the ambient group, by divisibility of $\mathbf Q/\mathbf Z$ and the exponent bound. This proves the claimed dominance for $V_n^0(J_m)$ as well.

R2241 gives a virtual-unit order bound over the rational division-point field for a specific CM curve at split primes, with several finer one-sided conclusions over its CM base. R2806 gives a one-point class-group bound for free compatible directions with a depth loss depending on the local index of $P$. Here linear comparison in (3) yields all elementary divisors of the original usual truncation, a full-depth result at all large primes of the specified non-CM curve, and an index-independent one-step loss at all remaining large primes. An upper bound on the marked class groups or virtual units at infinitely many primes remains needed.

## Sources

- [R2802, rational lifts and the joint translation criterion](../notes/2026-12-13-a-marked-unramified-cyclotomic-square-for-all-rational-usual-selmer-classes-on-their-joint-division-field.md).
- [R2806, mixed coordinates and localization at all conjugate places in the one-point field](../notes/2026-12-13-the-ordinary-class-group-on-one-division-point-and-roots-of-unity-detects-every-extra-rational-selmer-direction.md).
- [R2733, the fixed rank-two non-CM curve with rational two-torsion](../notes/2026-12-12-the-full-prime-conductor-rank-bound-and-an-untrimmed-integral-tensor-at-every-good-prime.md).
- [R2241, the earlier CM virtual-unit bounds](../notes/2026-12-12-a-fixed-division-point-field-bounds-the-whole-usual-primary-by-its-virtual-units-and-true-capitulation.md).
