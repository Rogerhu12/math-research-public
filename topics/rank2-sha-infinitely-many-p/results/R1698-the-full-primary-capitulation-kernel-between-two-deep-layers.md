# R1698 — The full primary capitulation kernel between two deep layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-primary-capitulation-kernel-between-two-deep-layers-from-the-actual-mordell-weil-components.md)。以下保留全部证明正文。

# The full primary capitulation kernel between two deep layers from the actual Mordell–Weil components

Retain $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, the cyclic pure deep extension $B_a/F$ with odd study prime $p$, its layers $B_j$, their norm kernels $H_j$, and the compatible cyclic lines $L_j\subset S_F$ of [the interlayer reduced-group theorem](../notes/2026-12-10-every-kernel-of-restriction-between-two-pure-deep-layers-comes-from-the-original-cyclic-subgroup.md). All Selmer and Tate–Shafarevich groups below are the usual $p$-primary groups. In particular the Tate–Shafarevich group in the first formula includes its maximal divisible subgroup. We use the hypotheses there, including the nonzero first obstruction and free rank-one Selmer lattice dual for the full $H_j$ at every layer under discussion.

For an abelian variety put $M=A(k)\otimes\mathbf Q_p/\mathbf Z_p$, as a subgroup of its Selmer group by the Kummer map. Let $D$ denote the maximal divisible Selmer subgroup. Then $D/M$ is the maximal divisible subgroup of $\Sha$. Write $M_F$ and $D_F$ for the base groups of $E$. In the top line $L_a$ put
$$
                 \#(L_a\cap M_F)=p^s,\qquad
                 \#(L_a\cap D_F)=p^j.
$$
Thus $0\le s\le j\le a$; in particular $s$ uses the actual Mordell–Weil group. Fix $1\le t<a$. In the rational Mordell–Weil representation of the top norm kernel each nontrivial cyclotomic character orbit can occur either once or zero times, since it embeds in the rational rank-one full Selmer representation. Let $I\subset\{1,\ldots,a\}$ be the set of exponents of the orbits actually occurring. Define
$$
 l=\#(I\cap[1,t]),\qquad v=\#(I\cap(t,a]),\qquad
 d_T=\sum_{\substack{1\le i\le t\\i\notin I}}\varphi(p^i).
$$
Both $v$ and $d_T$ are defined by the actual points. In particular $v$ counts components, even though those components can have very different rational dimensions. The lower Mordell–Weil representation uses exactly $I\cap[1,t]$: points fixed by the subgroup defining $B_t$ are points over $B_t$, and rationally the old trace-zero condition differs on this subspace just by the nonzero relative degree.

Let $\mathcal K$ be the kernel of restriction from $\Sha(E/B_t)[p^\infty]$ to $\Sha(E/B_a)[p^\infty]$ and $\mathcal K_{\mathrm{div}}$ its intersection with the lower maximal divisible subgroup. Then
$$
 \begin{split}
 \log_p\#\mathcal K
   &=v d_T+v-\min(s,l+v)+\min(s,l),\\
 \log_p\#\mathcal K_{\mathrm{div}}
   &=v d_T+\min(j,t+v)-\min(j,t)-\min(s,l+v)+\min(s,l).              \tag{1}
 \end{split}
$$
Here $\mathcal K_{\mathrm{div}}$ is finite and records the capitulation of elements in the divisible group. In both lines the negative part is canonically the full $p^v$-torsion of the negative divisible Tate–Shafarevich group of $H_t$, of length $v d_T/2$. The remaining contributions are positive. The image of the full kernel in the lower reduced group is the unique subgroup of the old cyclic line $i_t(K_a)$ of length
$$
                    v-\min\bigl(v,\max(0,j-t)\bigr),                  \tag{2}
$$
where $K_a$ is the image of $L_a$ in the base reduced group. In particular the passage from lower reduced capitulation to genuine full capitulation is measured without assuming any finiteness for the original primary group.

For one adjacent step with a new Mordell–Weil component, the full kernel is killed by $p$ and its two dimensions are
$$
        \dim\mathcal K^- = d_T/2,\qquad
        \dim\mathcal K^+ = d_T/2+\boldsymbol 1_{s\le l}.              \tag{3}
$$
If no new Mordell–Weil component occurs, the full kernel is zero. These conclusions apply without a rank assumption over an individual pure field.

## The integral cyclotomic lattice

Use the common cyclic parameter $X=\sigma$. For $J\subset[1,a]$ put $P_J=\prod_{i\in J}\Phi_{p^i}(X)$ and $R_J=\mathbf Z_p[X]/(P_J)$, with $R_\varnothing=0$. The Pontryagin dual of $D_{H_a}$ is a free rank-one $R_{[1,a]}$-module. We may identify it with that ring. The annihilator of $P_J$ in the discrete group is a divisible subgroup with dual $R_J$. It is the unique divisible subgroup having the indicated rational components. Indeed a divisible subgroup has torsion-free dual quotient, whose kernel is the intersection of its rational span with the original lattice. The integral polynomial factors are monic and distinct, so this saturated kernel is precisely the ideal $(P_J)$. The inverse convention for the Galois action on the dual gives the same ideal, by reciprocity of each cyclotomic polynomial.

The diagonal inclusion identifies $D_{H_t}$ with $\operatorname{Ann}P_{[1,t]}$ upstairs. It is injective on full Selmer groups since it agrees after the norm-kernel inclusions with restriction for $E$ and the relevant rational $p$-primary torsion upstairs is zero. Its rational components are exactly the indicated ones and the image is divisible. Likewise the embedded $M_{H_a}$ is $\operatorname{Ann}P_I$. Write $U=I\cap[1,t]$, $T=[1,t]\setminus I$, and $V=I\cap(t,a]$. Then $M_{H_t}=\operatorname{Ann}P_U$.

Set $V_t=D_{H_t}/M_{H_t}$ and $V_a=D_{H_a}/M_{H_a}$. These are the genuine divisible Tate–Shafarevich groups. Under their dual descriptions the restriction $V_t\to V_a$ is particularly simple. The dual of $V_a$ is the ideal $(P_I)$ in $R_{[1,a]}$, identified with $R_{[1,a]\setminus I}$ by multiplication by $P_I$. The dual of $V_t$ is similarly the ideal $(P_U)$ identified with $R_T$. The natural map of the ideals is reduction at the lower level. Since $P_I=P_U P_V$, on the identified quotient rings it is reduction to $R_T$ followed by multiplication by $P_V$. For every $i>t$,
$$
        \Phi_{p^i}(X)=\sum_{h=0}^{p-1}X^{h p^{i-1}}
                       \equiv p\pmod {X^{p^t}-1} .
$$
Consequently $P_V=p^v$ in $R_T$, with the equality also interpreted on the zero module when $T$ is empty. If $\varrho:V_t\to V_a$ denotes the map, then
$$
                 \ker\varrho=V_t[p^v],\qquad
        \operatorname{im}\varrho=\operatorname{Ann}_{V_a}P_T .       \tag{4}
$$
The kernel assertion follows from the exact dual image $p^vR_T$. The image assertion follows by taking the kernel on duals, since $R_T$ is $\mathbf Z_p$-free. In particular this proves directly, already on the norm kernels, that the entire lower divisible group loses one digit for each new actual Mordell–Weil orbit.

Write $z=X-1$. The $z$-torsion of a module whose dual is $R_J$ is cyclic of order $p^{\#J}$, by evaluation $P_J(1)=p^{\#J}$. This gives
$$
 \#(\operatorname{im}\varrho)[z]=p^{t-l},\qquad
       \#(M_{H_t}\cap L_t)=p^l,\qquad
       \#(M_{H_a}\cap L_a)=p^{l+v}.                                 \tag{5}
$$
For the last two assertions use $D_{H_i}[z]=L_i$. Every group occurring inside $L_a$ is a subgroup of a cyclic group, so their intersections have order equal to the smaller order. The group $V_t$ has corank $d_T$. Each nontrivial cyclotomic orbit in it has equal positive and negative rational dimensions, since the reflection interchanges the distinct characters $\chi,\chi^{-1}$. Equivalently on its rational cyclotomic field the semilinear reflection fixes a subfield of index two, and multiplication by $\zeta-\zeta^{-1}$ switches its signs. As $p$ is odd, the two integral divisible summands therefore have coranks $d_T/2$ each.

## Passing to the whole curve over the two fields

Let $i_b,\alpha_b$ denote the maps from $E$ and $H_b$ to $\operatorname{Res}_{B_b/F}E$ at level $b$. The full Selmer maps are injective. At each level the Mordell–Weil divisible group is $i_b M_F+\alpha_b M_{H_b}$, since the addition map is an isogeny; a finite cokernel of rational points causes no cokernel after passing to tensor with $\mathbf Q_p/\mathbf Z_p$. Likewise $D_{B_b}=i_bD_F+\alpha_bD_{H_b}$. The common subgroup $i_b S_F\cap\alpha_b D_{H_b}$ is $L_b$, with both maps identifying the same base line before taking the quotient by rational points.

The interlayer reduced theorem implies that every class in the ordinary group that dies upstairs has reduced image in $i_t(K_a)$. Its Selmer representative thus belongs to
$$
             S'_t=i_t S_F+\alpha_t D_{H_t};
$$
indeed one can first subtract a lift from the base finite group, leaving the lower divisible Selmer subgroup. This gives a complete set of representatives for computing the full kernel. In the top group use the analogous $S'_a$, which embeds after quotienting by the full Mordell–Weil divisible group in the usual upper Tate–Shafarevich group. The two corresponding quotients are
$$
 \frac{S'_b}{M_{B_b}}
   =\frac{\Sha(E/F)[p^\infty]\oplus V_b}{\widehat\Gamma_b},\qquad
 \frac{D_{B_b}}{M_{B_b}}
   =\frac{(D_F/M_F)\oplus V_b}{\Gamma_b}.                            \tag{6}
$$
Here $\widehat\Gamma_b$ is the antidiagonal image of $L_b$, and $\Gamma_b$ that of $L_b\cap D_F$, in the displayed groups. The two maps from lower to upper direct sums are the identity on the base coordinate and $\varrho$ on the other. All subgroups denoted by $\Gamma$ are positive. In either case the kernel size on the quotients equals the kernel size on the direct sums, multiplied by the order of the intersection of the upper antidiagonal with the direct-sum image, and divided by the order of the lower antidiagonal. This follows by taking the inverse image of the indicated upper subgroup and then dividing by the whole lower subgroup.

By (4) the first size is $p^{v d_T}$. To compute the intersection, a point $b\in L_a$ in the upper antidiagonal has allowable second coordinate precisely when its image in $V_a$ belongs to $\operatorname{im}\varrho$. That coordinate lies in $V_a[z]$, which is cyclic. By (5) the condition is equivalent to its order dividing $p^{t-l}$ and hence to $b\in L_a[p^{t+v}]$, since the map $L_a\to V_a$ has kernel of order $p^{l+v}$. Inside that subgroup the kernel of the antidiagonal map has order $p^{\min(s,l+v)}$. For the divisible version additionally restrict $b$ to the subgroup of order $p^j$. Thus the two upper intersection lengths, in the order in (6), are
$$
            t+v-\min(s,l+v),\qquad
            \min(j,t+v)-\min(s,l+v).
$$
At the lower level $L_t=L_a[p^t]$. The two lower antidiagonals have lengths $t-\min(s,l)$ and $\min(j,t)-\min(s,l)$. Substitution proves both equalities in (1). Since the antidiagonals have only positive sign, the negative kernels are the negative part of (4). The difference of the two lengths in (1) gives (2), with subgroup uniqueness from cyclicity. In an adjacent extension norm after restriction is $p$ on the full cohomology, giving (3).

The formulas retain the actual Mordell–Weil choices through the set $I$ and the single base intersection $s$. In particular a positive rank for a mixed-conductor quotient gives a conclusion for a pure layer here only after identifying the corresponding genuine Mordell–Weil component of that layer.
