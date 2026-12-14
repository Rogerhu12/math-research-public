# R4268 — A one-factor bound for actual anticyclotomic point norms and the exact dichotomy for capitulation of the original usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-one-factor-bound-for-actual-anticyclotomic-point-norms-and-the-exact-dichotomy-for-capitulation-of-the-original-usual-primary.md)。以下保留全部证明正文。

# A one-factor bound for actual anticyclotomic point norms and the exact dichotomy for capitulation of the original usual primary

Let $E:y^2=x^3+225$, let $M/\mathbf Q$ be one of the split Heegner fields of the [anticyclotomic Beilinson–Flach comparison](../notes/2026-12-14-the-genuine-beilinson-flach-tangent-vanishes-on-the-pure-anticyclotomic-axis-and-its-first-possible-longitudinal-term-loses-one-pole.md), and assume that $E^d$ has analytic rank one for its quadratic character $d$. Fix a sufficiently large good ordinary prime $p$ split in $M$. Write $M_n$ for the degree-$p^n$ layer of the anticyclotomic $\mathbf Z_p$-extension of $M$, $\Gamma=\langle\gamma\rangle$, $\Lambda=\mathbf Z_p[[\Gamma]]$, $Y=\gamma-1$, $\omega_n=\gamma^{p^n}-1$ and $R=\Lambda_{(Y)}$. All point lattices below use actual Mordell–Weil groups completed at $p$. Define
$$
 W_n=E(M_n)\otimes\mathbf Z_p,\qquad
 S_n=\varprojlim_b\operatorname{Sel}_{p^b}(E/M_n),\qquad
 A_n=T_p\Sha(E/M_n).
$$
Write $W=\varprojlim_{\rm Tr} W_n$, $S=\varprojlim_{\rm cor} S_n$ and let $r=\operatorname{rank} W_0$. Write $K_n$ for the kernel of restriction from $\Sha(E/M)[p^\infty]$ to $\Sha(E/M_n)[p^\infty]$, and $K_\infty=\bigcup_n K_n$.

There exists $N=N(E,M,p)$ such that
$$
             \omega_N S\subset W\subset S,\qquad
             YS_R\subset W_R\subset S_R,\qquad S_R\simeq R.            \tag{1}
$$
Thus an actual compatible point family realizes any primitive element of the ordinary Selmer line after multiplication by at most one augmentation factor in this local ring. Over the full ring the annihilator $\omega_N$ has only simple characteristic-zero roots, including the roots at every exceptional finite character. The integer $N$ can depend on $p$.

There are exactly two possibilities at the trivial character.

* If $W_R=S_R$, then the image of $S_R/YS_R$ at the bottom lies in $W_0\otimes\mathbf Q_p$. An integral line $L\subset W_0$ of universal norms spans it. For every $n$, the sum $p^n W_0+L$ lies in $\operatorname{Tr}_{n/0}W_n$ with bounded index independent of $n$. The whole group $K_\infty$ is finite.
* If $W_R=YS_R$, the bottom image of the primitive Selmer line projects nontrivially to $A_0\otimes\mathbf Q_p$. There are a fixed divisible line $D\simeq\mathbf Q_p/\mathbf Z_p$ in the usual $\Sha(E/M)[p^\infty]$ and a constant $C$ such that for every $n\ge C$,
$$
 D[p^{n-C}]\subset K_n,\qquad
 p^n W_0\subset\operatorname{Tr}_{n/0} W_n\subset p^{n-C}W_0,\qquad
          |K_\infty/D|<\infty.                                         \tag{2}
$$
In particular every actual point has almost maximally divisible trace in **every** rational bottom direction in the second case. Unbounded growth of $\operatorname{Tr}_{n/0}W_n/p^nW_0$ alone forces the first case.

The divisible line in (2) belongs to the original $\Sha(E/\mathbf Q)[p^\infty]$ under restriction, since the other eigenspace over $M$ is finite. Moreover, whenever the strict mixed height $s_M$ in the [transverse boundary construction](../notes/2026-12-14-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md) is nonzero, in **both** cases
$$
         (1-c)\operatorname{Tr}_{n/0}W_n\subset p^{n-C} W_0^-,        \tag{3}
$$
where $c$ is complex conjugation. This holds for all points of the growing fields, independently of the finiteness of the original usual primary.

## All sufficiently high characters and the point submodule

The Kummer exact sequences read $0\to W_n\to S_n\to A_n\to0$. The $A_n$ are free finite-rank $\mathbf Z_p$-modules. All sufficiently large $p$ have $E(M)[p]=0$ by finite generation. The same holds on every layer: any nonzero $p$-torsion over $M_n$ would have a nonzero fixed vector under its finite $p$-group. Consequently finite $p$-power torsion of points does not affect the cohomology of the point lattices.

For all sufficiently deep characters $\chi$ of $\Gamma$ the $\chi$ component of $S_n\otimes\overline{\mathbf Q}_p$ is an actual one-dimensional point line. This is [Castella–Hsieh, Theorem 6.1(1),(2)](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf), applied with initial character $1$, auxiliary conductor $1$ and modular weight two. In Section 6 the level conditions are $p\nmid 2N_f\varphi(N_f)$ and the strong split Heegner condition, allowing arbitrary powers of the split old primes. The condition (can) in Section 4.1 only concerns weights greater than two. Formula (6.1) gives the negative sign for the finite anticyclotomic twists. Part (2) gives a nonzero Heegner class for all but finitely many such characters, and part (1) gives the entire usual rational Selmer line. In weight two these are projections of Mordell–Weil points. Descent in the finite group algebra over $\mathbf Q_p$ commutes with the usual Selmer conditions by restriction and corestriction. In particular the multiplicity $m_j$ of $\mathbf Q_p(\mu_{p^j})$ in $W_j\otimes\mathbf Q_p$ is exactly one for all sufficiently large $j$. Its multiplicity stays fixed at all subsequent layers, since rational finite-layer invariants descend.

Choose $N$ containing every exceptional character conductor in layer numbering. For all $n$, $\omega_N A_n=0$: after rational scalar extension each constituent is old and $A_n$ has no $\mathbf Z_p$-torsion. The Kummer sequences give an injection
$$
                   S/W\ \longrightarrow\ \varprojlim_{\rm cor} A_n.
$$
Only left exactness of the inverse limit is used. This proves the global inclusion in (1). The zero of $\omega_N$ at $Y=0$ is simple in characteristic zero. [Matar–Nekovář, Section 0.14](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf) gives generic rank one, and the coefficient sequence with $H^0(M,V_pE)=0$ gives torsion-freeness at $Y$. Hence (1) gives the two possibilities. The specialization of $S_R/YS_R$ is injective in $S_0\otimes\mathbf Q_p$ by the coefficient sequence and saturation of the ordinary condition, as in the anticyclotomic comparison. For a localized vector its specialized value is the bottom value of a global numerator divided by the augmentation of a denominator with nonzero augmentation.

## The trace and the area available for capitulation

For $G_n=\operatorname{Gal}(M_n/M)$ put $I_n=[W_0:\operatorname{Tr}_{n/0}W_n]$. Since $W_n^{G_n}=W_0$, the Herbrand quotient for the cyclic group gives
$$
   \log_p |H^1(G_n,W_n)|=\log_p I_n-rn+\sum_{j=1}^n m_j
                         =\log_p I_n-(r-1)n+O(1).                      \tag{4}
$$
For clarity the quotient $|\widehat H^0|/|H^1|$ of a trivial rank-one lattice is $p^n$. A cyclotomic constituent with generator acting by a primitive $p^j$-th root has quotient $1/p$, since the group norm vanishes and the index of $\zeta_{p^j}-1$ is $p$. A finite commensurability quotient has Herbrand quotient one; thus the computation applies to the actual lattice with all its possible integral gluings. The bounded error in (4) comes from finitely many exceptional $m_j$. The elementary inclusions $p^nW_0\subset\operatorname{Tr}_{n/0}W_n\subset W_0$ give
$$
                |K_n|\le |H^1(G_n,W_n)|\le p^{n+C_0}.                  \tag{5}
$$
Indeed inflation–restriction embeds $K_n$ in $H^1(G_n,E(M_n))[p^\infty]$. This last group is $H^1(G_n,W_n)$, by finite generation and flat extension to $\mathbf Z_p$ in the finite-group cochain complex.

Suppose $W_R=S_R$. Choose an element of $W$ which generates after localization. Its bottom value spans a nonzero integral line $L$ by injective specialization. Every finite point norm image contains $p^nW_0+L$. The index of this latter lattice in $W_0$ is $p^{(r-1)n+O(1)}$, also for a nonsaturated choice of $L$. The nonnegativity of the left side of (4) gives the opposite estimate for $I_n$, proving the bounded-index assertion. Equations (4) and (5) bound $|K_n|$ uniformly. The kernels are increasing, hence their union is finite.

Now suppose $W_R=YS_R$. Choose $s\in S$ with nonzero class in $(S/W)_R$. On $S/W$ the action already factors through $G_N$. Over $\mathbf Q_p$ projection to its trivial part is $p^{-N}h_N$, where $h_N=\sum_{i=0}^{p^N-1}\gamma^i$. Localization at $(Y)$ selects exactly this part. The image of $s'=h_Ns$ in the inverse limit of the $A_n$ is therefore nonzero and is fixed by the entire $\Gamma$. Write this image $(a_n)_n$. Corestriction is compatible, so for every $n$,
$$
               \operatorname{res}_{n/0}a_0
                 =\sum_{\sigma\in G_n}\sigma a_n=p^n a_n.              \tag{6}
$$
Torsion-freeness implies $a_0\ne0$, and $h_N(0)=p^N$ shows that this is the image of the primitive central Selmer direction up to nonzero scalar. Write $a_0=p^c u$ with $u$ primitive in $A_0$. The Tate-module element $u$ defines an embedding of $\mathbf Q_p/\mathbf Z_p$ into $\Sha(E/M)[p^\infty]$: its value at $1/p$ is nonzero by primitivity, using the elementary Tate module of a cofinitely generated $p$-primary group. Let $D$ be its image. From (6), $\operatorname{res}_{n/0}u=p^{n-c}a_n$ for $n\ge c$, as an equality of Tate modules. Evaluation at $1/p^{n-c}$ gives $D[p^{n-c}]\subset K_n$.

Consequently the lower bound for $|K_n|$ is $p^{n-c}$. Equations (4) and (5) force $I_n\ge p^{rn-O(1)}$. Hence $\operatorname{Tr}_{n/0}W_n/p^nW_0$ has uniformly bounded order. This gives the point inclusion in (2), by enlarging $C$. Also the image of $K_n$ in $K_\infty/D$ has order at most $p^{C_0+c}$ by (5). These finite images increase, proving finiteness of the quotient. This proves the entire dichotomy.

For odd $p$ the usual base-change eigenspaces over $M$ are those of $E$ and $E^d$ over $\mathbf Q$. Gross–Zagier and Kolyvagin give finite usual primary on $E^d$. A divisible group maps trivially to that finite component. For (3), in the first case the primitive central line belongs to the positive eigenspace when $s_M\ne0$, by the final argument of the anticyclotomic comparison. Thus $(1-c)L=0$. The bounded index over $p^nW_0+L$ then gives (3). In the second case (3) follows directly from (2).

The test for which alternative occurs uses the trace of the full Mordell–Weil group. The ordinary stabilized conductor-one Heegner point has zero Kummer class here by Gross–Zagier, so its own traces alone do not select a case. Even the first alternative establishes a genuine point direction in the bottom Selmer group while permitting other directions in $T_p\Sha(E/\mathbf Q)$.
