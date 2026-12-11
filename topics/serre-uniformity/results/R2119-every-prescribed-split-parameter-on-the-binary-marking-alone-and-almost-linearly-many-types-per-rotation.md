# Every prescribed split parameter on the binary marking alone, and almost linearly many types per rotation

**Proved.** For any non-CM $E/\mathbf Q$ at an exceptional prime $p>37$, let $G,T,N$, $n=p+1$, $L$ and $\delta$ be as in [the full ternary theorem](R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking.md). Use the full projective $p$-marking and the binary sign marking only. Denote the original marked point by $x$, the binary involution by $b$, and the field of $\delta$ by $F_2$ (possibly trivial). No assumption on a pole or on any actual quadratic field is required.

Prescribe a rotation character $\nu$ of order $m$ which is trivial on $T[3]$. The latter restriction can be dropped when inertia of $L$ at two does not have order three. Then:

1. At least $\gg p/(2^{\omega(m)}\log(2p))$ distinct regular complex $G$-types support a nonzero projection of $(1-b)[x]$ in the rationalized Mordell–Weil group at this rotation. One can insist on non-CM weight-two newforms of trivial character and exact level $4p^2$, with inducing parameter at $p$ of order $p^{1-o(1)}$.
2. For **every** character $\alpha$ of the split diagonal ratio of order $r>2$, the specific principal series induced by it has such an actual non-CM component whenever
$$
                    \frac{rm}{2^{\omega(r)+\omega(m)}}>C
$$
for an absolute constant $C$. For $r=1,2$ and the same inequality, the Steinberg constituent occurs with exact level $4p$ and $4p^2$, respectively.
3. One may replace $\nu$ by any sign $\rho$ of $N$, setting $m=1$, in the first and in the regular part of the second assertion. In the second assertion one requires exactly the reflection compatibility $\rho(w)=\alpha(-1)$, where $w$ is the nonidentity element in the intersection of the Borel with $N$. In particular **each** sufficiently large even split parameter gives a non-CM component over $\mathbf Q$ after twisting by $\delta$, for the original $N$-invariant label. Here even means $\alpha(-1)=1$.

## The dyadic torsion estimate

On the full curve $X$ with these two markings, put $\mathscr A=(1-b)\operatorname{Jac}X$ with all Weil-pairing components included as before. Its local type at two is the sign of $\mathrm{GL}_2(\mathbf F_2)$, cuspidal because an order-two unipotent has no invariants. Consequently inertia at two on the prime-to-two Tate modules is tame of order three with the two primitive cubic eigenvalues, by the depth-zero local description. This argument applies on the entire image, regardless of the type at $p$.

Since the original $J$ is integral at two, projective inertia at two is a subgroup of the special-fibre elliptic automorphisms modulo sign, hence embeds into $A_4$ (including the ordinary trivial case). It is at the same time a subgroup of the dihedral $N$. Thus it is cyclic of order three or has order dividing four: there is no $S_3$ subgroup in $A_4$, and $A_4$ itself is not dihedral or cyclic. In the former case inertia lies in the unique $T[3]$.

Write $H=T[3]$ in that case and $H=1$ otherwise. Then $L^H F_2$ has absolute ramification index at most eight, a power of two. Pass also to a tame good-reduction extension of ramification index three. An inertia element fixing $L^H F_2$ still acts on the good special fibre by an operator $\tau$ with $1+\tau+\tau^2=0$, by faithfulness on the Tate module. Hence multiplication by three kills the reduction of every point rational over $L^H F_2$. In the formal group, the initial valuation is at least $1/24$. Doubling increases $v$ to at least $\min(2v,1+v)$, so five doublings give valuation strictly above one, where the logarithm is injective. In particular
$$
                  96\ \mathscr A(L^H F_2)_{\rm tors}=0 .          \tag{1}
$$

All polynomials $u$ used below have the factor $1-b$ and are invariant by **right** multiplication by $H$. Their divisor classes belong to $\mathscr A$ since $b$ fixes cusps on every component by the coprime cusp widths. These classes are rational over $L^H F_2$: the deck action is rational, and the Galois image on $x$ over this field is in $H$ on the $p$-marking and trivial at two. Thus $u[h x]=u[x]$ for $h$ in this image, even when the left translates defining $u$ do not commute with $H$.

Each geometric component has index $p(p^2-1)$ in the modular group. The gonality estimate used in §1 of the full ternary theorem now gives
$$
        0\ne u\in\mathbf Z[G\times C_2],\quad [u x]=0
                      \text{ after rationalization}
                     \quad\Longrightarrow\quad
             96\|u\|_1\gg p^3                                  \tag{2}
$$
under the preceding invariance and binary conditions. Indeed the formal orbit is free and the divisor after multiplication by 96 is principal on each component.

## Applying the selectors

For the first assertion use $a_m(T)(1-b)$ or the signed sum on $N$ times $1-b$. These and all their left translates are right $H$-invariant by the hypothesis on $\nu$ or the odd order of $H$ for the signs. The disjoint-coset construction of §3 of the full ternary theorem gives $\gg p^2\varphi(m)$ independent formal translates of norm $\ll(n/m)2^{\omega(m)}$. Choose a sufficiently small absolute multiple of $p^2\varphi(m)/2^{\omega(m)}$ of them, rounding down. By (2) all their subset sums are distinct after rationalization. In the rational support count of §4 of that theorem omit the factor at three and use the identity instead of $T_5$. The sum of hit projectors has denominator dividing $4n|G|$, and its left ideal has dimension at most $(p+1)\varphi(m) k$ for $k$ hit types per fixed character. The same coordinate count proves the first bound.

For the second and third assertions use
$$
        \left(\sum_{u\in U}u\right)a_r(S)a_m(T)(1-b),
$$
with the indicated replacement on $N$, exactly as in [the two-sided principal-series theorem](R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md). The required right invariance persists. The norm, the disjoint factorization of $G$ and the single orbit of the pair of characters give the same conclusion via (2), now without a ternary label. For the Steinberg claims the old space and its determinant twist are absent since the level-four space is zero.

The only possible CM inducing field at level $4p^2$ is $\mathbf Q(\sqrt{-p})$ with $p\equiv3\bmod4$: ramification at two is impossible by the conductor and scalar-unit argument of §5 of the full ternary theorem. The parameter at $p$ would have inertia of order four (the index-two inertia subgroup acts through the nontrivial quadratic of the residue field). In particular this excludes any regular split parameter, since $4\nmid p-1$ then, and costs only boundedly many types in the first assertion. The divisor count in that same section supplies the high-order condition. Lastly, for the invariant $N$-label the Galois action on the binary difference factors through $\delta$; finite deck actions are rational and the Hecke decomposition up to isogeny is defined over $\mathbf Q$. Thus a nonzero coefficient component gives positive rational rank on the corresponding quadratic twist.
