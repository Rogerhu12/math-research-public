# R3226 — The exact usual and unrestricted capitulation on every native layer in each point direction, with a single elementary extension killing the entire native socle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-usual-and-unrestricted-capitulation-on-every-native-layer-in-each-point-direction-with-a-single-elementary-extension-killing-the-entire-native-socle.md)。以下保留全部证明正文。

# The exact usual and unrestricted capitulation on every native layer in each point direction, with a single elementary extension killing the entire native socle

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $p\equiv1\bmod360$ be sufficiently large. Denote the native anticyclotomic layers by $K_l$ and their reflection fields by $F_l$. Use both coordinates of each original paired positive Smith block separately, writing $b_1,\ldots,b_s$ for their lengths with repetitions. Put $D_j=\mathbf F_p[T]/T^j$ for $j>0$, and $D_0=0$.

Take the fixed tame pencil $U/K$ of group $C_p^2$, the mixed cyclic fields $L_{n,i}/K$, and their common $C_{p^n}\times C_p$ field $M_n$ in the [primitive global point realization](../notes/2026-12-13-every-original-selmer-line-becomes-a-primitive-global-point-on-all-deep-wild-layers-and-adds-at-most-one-dimension-to-the-entire-capitulation-kernel.md). Choose its $s$ inert primes to read the $s$ *Smith* coordinates through precision $H>\max b_i$ as in the [integral wild coefficient construction](../notes/2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md). This is a single positive successive density choice. For $1\le l<n$ put $m=p^l$. On a single original CM slot over $K_l$ let $C_{n,i,l}$ denote the kernel of restriction on the entire $p$-primary Weil–Châtelet group from $K_l$ to $L_{n,i}$ and let $A_{n,i,l}$ denote its subgroup in the entire usual $p$-primary Tate–Shafarevich group.

**Theorem.** There are integers $0\le d_i\le\min(b_i,p)$, independent of $n$ and $l$, for which, simultaneously for all sufficiently large $n$ and every $1\le l<n$,
$$
       C_{n,i,l}\simeq D_{m-d_i},\qquad
       A_{n,i,l}\simeq D_{\min(b_i,m)-d_i},\qquad
       C_{n,i,l}/A_{n,i,l}\simeq D_{(m-b_i)_+}.                    \tag{1}
$$
These are full rotation-module assertions, up to inversion of its generator. In particular both capitulation kernels are killed by $p$. Their additive group orders and inclusion are the same on the reflection fields $F_l\subset L_{n,i}^{\langle c\rangle}$ at the rational study prime.

The integer $d_i$ is the dimension of an actual point subgroup over a fixed finite field. Take the chosen CM component of $E(K_1)/p$, and require its evaluation in $E(\kappa(v))/p$ to vanish at **all** places $v$ above the designated inert primes $q_j$, $j\ne i$. The resulting subspace is cyclic over $D_p$, of length $d_i$. Equivalently it is the image modulo $p$ of the actual last-step point trace from $L_{n,i}$ to $K_{n-1}$ on this component, identifying the latter point lattice with the one over $K_1$.

The $s$ individual axes together principalize the full usual socle at the preceding layer:
$$
 \operatorname{res}_{M_n/K_l}\Sha(E/K_l)[p]=0,\qquad
 \operatorname{res}_{M_n^{\langle c\rangle}/F_l}\Sha(E/F_l)[p]=0
                         \qquad(1\le l<n).                           \tag{2}
$$
In particular $M_n/K_{n-1}$ is elementary of degree $p^2$ and the same fixed tame $U$ works for every sufficiently large $n$. Over the whole native tower the fixed extension $UK_\infty/K_\infty$ of degree $p^2$ principalizes the full native usual $p$-socle. The formulas also identify precisely which part of the very large unrestricted restriction kernels is locally soluble.

## The cyclic cohomology of the actual point lattice

Fix $n$ large enough for rank one at all the specified negative primitive labels and their conjugates, and write $L=L_{n,i}$, $G=\langle g\rangle=\operatorname{Gal}(L/K)$. Choose $g$ compatible with a native generator on $K_{n-1}$, up to a unit change of variable. Put $\sigma=g^m$, $J=\operatorname{Gal}(L/K_l)=\langle\sigma\rangle$ and $I=\operatorname{Gal}(L/K_{n-1})$. On the chosen CM slot let $P$ be the completed point lattice of $L$ and $P_0$ the predecessor lattice. They are torsion-free, the latter is saturated, and
$$
        P_0=(E(K_1)\otimes\mathbf Z_p)_{\pi},\qquad
                       Q=P/P_0\simeq\mathcal O_n .
$$
Indeed the lower layers are pure native, with integral point stabilization from layer one, while the unique primitive quotient is torsion-free of multiplicity one over $\mathbf Z_p[\zeta_{p^n}]$, by the point realization theorem. The action of $g$ on $Q$ is a primitive cyclotomic rotation. There is no global $p$-torsion in these fields.

The group $J$ acts trivially on $P_0$ since $l\ge1$. Hence $H^1(J,P_0)=0$ and the cyclic resolution gives the exact sequence
$$
  0\longrightarrow H^1(J,P)\longrightarrow
     Q/(\sigma-1)Q \ \xrightarrow{\ \partial\ }\ P_0/p^{n-l}P_0 .
                                                                    \tag{3}
$$
The middle module is $D_m$, since the uniformizer valuation of $\zeta_{p^n}^{m}-1$ is $m<\varphi(p^n)$. Inflation–restriction identifies the first term with $C_{n,i,l}$. Completion preserves this finite group cohomology on the $p$-part. The boundary sends a residue class to $N_J z$ modulo $p^{n-l}P_0$ for a lift $z\in P$. Since $N_I z\in P_0$ is $J$-invariant, $N_J z=p^{n-l-1}N_I z$. It follows that its image is naturally isomorphic to
$$
                          Y_{n,i}=N_I P/pP_0.                        \tag{4}
$$
This is a cyclic quotient of $D_m$. Also $T^pY_{n,i}=0$ since $P_0/p$ has rotation of order dividing $p$. Write $d_{n,i}$ for its length. Then (3) proves $C_{n,i,l}\simeq D_{m-d_{n,i}}$, as submodules of a cyclic finite chain module are its unique ideals. No local solubility assumption has entered.

## Identifying exactly the locally soluble submodule

Over $K_l$ let $V$ be the relative last-step kernel
$$
 V=\ker\!\left(\operatorname{Res}_{L/K_l}E
       \longrightarrow \operatorname{Res}_{K_{n-1}/K_l}E\right).
$$
The isogeny $\sigma-1$ on $V$ has diagonal kernel $E[p]$. Over an algebraic closure its fixed tuples are constant, and summing a degree-$p$ fiber tests multiplication by $p$. The map on cohomology taking the $(\sigma-1)$-Kummer class of $z\in V(K_l)$ to $H^1(K_l,E)$ is the cyclic connecting image of $z$. Indeed the difference $\sigma-1$ induces an isomorphism from the quotient of the full restriction of scalars by the constant diagonal $E$ to its full norm kernel. The point $z$ is also in that full norm kernel. A preimage under $\sigma-1$ taken in $V(\overline K_l)$ therefore computes the same connecting cocycle via the diagonal inclusion.

On the $p$-completed slot, $V(K_l)$ gives $\ker(N_I:P\to P_0)$. This equals $\ker N_J$ because $P_0$ is torsion-free. Consequently the complete $(\sigma-1)$-Kummer group of these points surjects onto $H^1(J,P)=\ker N_J/(\sigma-1)P$. Its kernel maps, under the identification $V[\sigma-1]=E[p]$, exactly to the old point Kummer subgroup (4), up to sign. To check the last assertion, a representative in this kernel is $(\sigma-1)z$ with $z\in P$. Subtract from $z$ a diagonal $p$-division point of $N_Iz$, which belongs to the old point lattice over $K_l$. The result lies in the relative last-step kernel and has the same difference. Its Kummer cocycle is minus the diagonal Kummer cocycle of $N_Iz$. Conversely this construction works on every point of the norm image. One can first do the construction with actual points, ignoring prime-to-$p$ torsion by multiplication by a fixed prime-to-$p$ integer, and then project to the completed slot.

At this precision **every** finite Selmer class of $V[\sigma-1]$ is an actual point class. In fact the last-step kernel over $K$ is $\operatorname{Res}_{K_l/K}V$ by transitivity. On the chosen slot its entire discrete Selmer group is a single divisible $\mathcal O_n$ line with zero $\Sha$, by analytic rank one and the one-dimensional socle. Its $(g^m-1)$-kernel has length $m$, and Shapiro identifies it with the displayed finite point Kummer group over $K_l$. This identification also follows from the rank of $\ker N_I$, a rank-one $\mathcal O_n$-lattice on which $g^m-1$ has valuation $m$.

Now compare inside the actual old $H^1(K_l,E[p])$ on the same slot. The preimage under the point-Kummer-to-Weil–Châtelet map of the *usual* capitulation group must satisfy precisely the old Kummer conditions: an $E[p]$-class is in the old usual group if and only if its image in $H^1(E)$ is locally trivial. In particular
$$
 0\longrightarrow Y_{n,i}\longrightarrow
     \operatorname{Sel}_{\rm old}\cap\operatorname{Sel}_{\rm mixed}
           \longrightarrow A_{n,i,l}\longrightarrow0 .              \tag{5}
$$
Every group here is taken on the specified slot. The intersection uses the two genuine finite conditions on $E[p]$ over $K_l$, not a semisimple decomposition of characters.

For detail about the coefficient identification, the genuine fixed subgroup of $g^m-1$ in the last-step kernel over $K$ consists of tuples constant on residue classes of the index modulo $m$, killed by $p$ in each such class. It is the full permutation coefficient $\operatorname{Res}_{K_l/K}E[p]$. On a slot this is $E[\pi]\otimes D_m$, with $1+T$ acting by cyclic translation. These blockwise diagonals give the same Shapiro identification as above. Up to a unit change of coordinate the kernel is also the $\varpi_n^m$-coefficient; $m\le p^{n-1}$ ensures characteristic $p$. At the two study places the unramified residual character is nontrivial and the connected line has nontrivial inertia. The ordinary full and zero complexes therefore commute with this base change. At old bad places cohomology vanishes; at remaining good places the ordinary finite condition is unramified. The $q_j$ are completely split in every native extension over $K$. At each of their primes the old condition is unramified. For $j\ne i$ the tame order-$p$ character has inertia difference of valuation $p^{n-1}\ge m$ in $\mathcal O_n$, and the rational-uniformizer scalar is $-q_j$. The actual finite connecting condition through order $m$ is the transverse line with zero Frobenius coordinate, by the local computation in the integral wild coefficient theorem. At $q_i$ it stays unramified. This gives two complementary lines at every changed prime, separately at each of its translates over $K_l$. Thus the intersection in (5) is exactly the subgroup of the old finite Selmer group whose finite evaluations at all these changed primes vanish.

In the reference coordinates over $D_m$ the old group is the kernel of the alternating Smith differential. On its $j$th coordinate the possible entries form $T^{(m-b_j)_+}D_m$. The $s-1$ changed inert rows are the coordinate rows other than $i$, up to independent units, on reduction through $T^H$. For $m\le H$ this determines their action directly. For $m>H$ every old coordinate is divisible by $T^{m-\max b_j}$, so the errors divisible by $T^H$ annihilate the entire old kernel in $D_m$. This argument works for the same chosen primes at every $m$. A single $D_m$-valued row in these coordinates encodes finite evaluation at all $m$ translates above the inert prime, by the permutation identification. We conclude that
$$
 \operatorname{Sel}_{\rm old}\cap\operatorname{Sel}_{\rm mixed}
            =T^{(m-b_i)_+}D_m\ e_i\simeq D_{\min(m,b_i)}.            \tag{6}
$$

Inside this group the kernel in (5) is the intersection with the old global point Kummer group. By native point stabilization, $E(K_l)/p$ comes entirely from $E(K_1)/p$, with the same completed point lattice for every $l\ge1$. Its localization at an inert prime is unchanged when passing to the further native layers: the place splits completely and the full list just repeats the old list. It follows that this kernel is precisely the subspace of the fixed point plane or lattice over $K_1$ specified in the theorem. In particular $d_{n,i}=d_i$ is independent of $n$ as well as of $l$, and $d_i\le \min(b_i,p)$ by (6) at $l=1$. Taking the quotient of (6) in (5) proves the second formula of (1). Both kernels in (1) sit in a cyclic $D_m$-module, so the asserted last quotient follows as well.

## Simultaneous and infinite-layer capitulation

As $i$ varies, the strict subgroups in (6) are the individual coordinate summands of the entire old finite Selmer group over $K_l$ on the chosen slot. Every such summand principalizes in Weil–Châtelet over its own $L_{n,i}$ by (5). Their sum consequently principalizes over $M_n$. Conjugation exchanges the two slots, giving the assertion for the complete group over $K_l$. On $p$-primary groups invariants for the order-two reflection are exact, and restriction from a reflection field to its quadratic extension detects vanishing. This proves (2) and the reflection-field forms of (1).

Let $K_\infty=\bigcup_l K_l$. The same result applies to its usual $p$-socle, with the usual algebraic local extensions. Indeed a $p$-torsion Weil–Châtelet class lifts to a finite $E[p]$ cocycle and descends to a finite layer. If the class is everywhere locally trivial upstairs, it is already locally trivial downstairs on the native tower. At each study prime local restriction in $H^1(E)[p^\infty]$ is injective by surjectivity of the ordinary nonanomalous local point norm in the totally ramified extension. At other finite places the tower is unramified, and local point norms are onto on the $p$-part by the formal group, connected reduction and prime-to-$p$ component calculations. These are the [native local norm calculations](../notes/2026-12-13-the-entire-native-selmer-group-in-a-self-adjoint-isogeny-kernel-of-a-rank-zero-reflection-variety.md). Local cohomological vanishing at the algebraic infinite layer descends to a finite local step. Thus the usual class descends to the usual finite socle, to which (2) applies. Since every $M_n\subset UK_\infty$, the asserted fixed-extension principalization follows. Its degree is $p^2$; restriction–corestriction alone bounds its kernel by that exponent. The full original higher primary and its divisible corank are still undetermined.
