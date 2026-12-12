# R2241 — A fixed division-point field bounds the whole usual primary by its virtual units and true capitulation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-division-point-field-bounds-the-whole-usual-primary-by-its-virtual-units-and-true-capitulation.md)。以下保留全部证明正文。

# A fixed division-point field bounds the whole usual primary by its virtual units and true capitulation

Let $E:y^2=x^3+225$, $P=(-6,3)$, $K=\mathbf Q(\sqrt{-3})$, let $p=\pi\bar\pi$ be a sufficiently large good split prime, and put $N=p^m$, $R=\mathbf Z/N$. Write $T_m,T'_m$ for the first and opposite CM lines in $E[N]$, $S$ for the places over $2,3,5,p,\infty$, and $D_m=B_m^\vee$ for the original integral strict group in the first slot, as in [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). All finite duals below use $R$. Fix a division point and the two fields
$$
       [\bar\pi^m]U=P,\qquad J=K(U),\qquad
       F'=K(T'_m),\quad M=JF'.                                    \tag{1}
$$
Here $[J:K]=N$, $M$ is its affine Galois closure, and $M/F'$ is cyclic of degree $N$. For a number field $k$, let $V_N(k)$ be its virtual units modulo $N$th powers, i.e. the classes in $k^\times/k^{\times N}$ of valuation divisible by $N$ at every finite place. Let $V_N^0(k)$ be the subgroup of virtual units which are local $N$th powers at all places over $p$. Write $\mathcal V_S^0(k)$ for the subgroup which is a local $N$th power also over the old finite places in $S$.

There is an injective homomorphism $D_m\longrightarrow V_N(J)$, made from the actual point of (1). It gives the two unconditional upper bounds
$$
 \begin{split}
 |\Sha(E/\mathbf Q)[N]| &\le
 |\mathrm{Cl}(J)[N]|\,
 \big|\ker\big(\mathrm{Cl}(F')\to\mathrm{Cl}(M)\big)
                       \cap A'_m[Z']\big|,                          \tag{2}\\
 |\Sha(E/\mathbf Q)[N]| &\le N\,|V_N^0(J)|.                        \tag{3}
 \end{split}
$$
Here $A'_m,Z'$ are the reflected ordinary class-group component and scalar operator of R2152. The kernel in (2) is **ordinary principalization**, without inverting places and without reducing extended classes modulo $N$. The cyclic extension $M/F'$ can ramify at just the single prime over $\bar\pi$. Neither bound contains a moving conductor. For the full rational division point field $J_0=\mathbf Q(U_0)$ with $[N]U_0=P$, of degree $N^2$, there is the sharper comparison
$$
                       |\Sha(E/\mathbf Q)[N]|\le |V_N^0(J_0)|.      \tag{4}
$$

At $m=1$ vanishing of $V_p^0(J)$ forces the entire usual $p$-primary group to be zero. A sufficient condition is $p$-rationality of the degree-$p$ field $J$. For the rational division field in (4), it suffices that $\dim_{\mathbf F_p}V_p^0(J_0)\le1$. Alternatively the first bound proves vanishing if the product in (2) is strictly smaller than $p^2$. We give the full character quotient behind (3) below.

## Normalization over the quadratic base

Put $x=x_m(P)$, the opposite projection of the finite $N$-Kummer class of $P$. One can use a representative $x(g)=a(gU-U)$ with a unit $a\in R^\times$. Indeed applying $[\pi^m]$ to a full $[N]$-division point gives a $[\bar\pi^m]$-division point, and $[\pi^m]$ acts by a unit on $T'_m$ and kills the first component. Choose the division points compatibly for this identity at the given precision. In particular $x$ is identically zero on $G_J$ for this choice. The joint Kummer evaluation of the finite rational Selmer group over $\mathbf Q(E[N])$ is the entire $\operatorname{Hom}_R(\operatorname{Sel}_N(E/\mathbf Q),E[N])$ by [R2236](../notes/2026-12-12-one-fixed-old-point-represents-every-ordinary-class-group-quotient-element-by-a-single-tame-cup.md). The point $P$ is primitive at all the study primes. Thus the translations of its opposite division point fill $T'_m$ even over the full division field. This proves the degrees in (1), the full affine action over $K$, and the degree assertion about $J_0$ by using both slots. The normal closure statement follows from faithfulness of the affine permutation action. Over $F'$ the torsor is split at places over the étale prime $\pi$ and the old primes, since the finite local Kummer class in this slot is already zero at their base places. At good places away from $p$ it is unramified. The remaining prime $\bar\pi$ has just one prime in $F'$ by total ramification of that division field there.

Use additive notation for $\mu_N$ and the Weil pairing $e:T_m\otimes T'_m\to\mu_N$. Consider the extension module $H_x$ with underlying group $\mu_N\oplus T_m$ and action
$$
        g(z,v)=\big(gz+e(gv,x(g)),\,gv\big).                       \tag{5}
$$
The cocycle identity for $x$ gives the group action. For $y\in D_m$ the obstruction to a lift to $H^1(G_{K,S},H_x)$ is the cup of $x$ and $y$ contracted by the Weil pairing, up to sign. It is zero. At $S$ the class $y$ is locally zero and at the other places the cocycles are unramified. The global Brauer class vanishes by local-global injectivity, and the intervening $\operatorname{Pic}(\mathcal O_K[1/S])/N$ is zero since $h_K=1$. The same reasoning works with $N$ replaced by any of its $p$-power divisors.

For a chosen lift $\widetilde y$, its local class at each finite $v\in S$ is the image of a unique
$$
                       r_v\in H^1(K_v,\mu_N).
$$
Existence follows from the strictness of $y$ and uniqueness from $H^0(K_v,T_m)=0$ at the old and $p$-places. Changing the global lift adds a class in $H^1(G_{K,S},\mu_N)$, acting on all the $r_v$ by the local Kummer maps. Each lift has a unique adjustment such that each $r_v$ has valuation zero modulo $N$. In fact the global adjustment classes are $S$-units modulo $N$th powers, and the map given by their valuations at the finite members of $S$ is an isomorphism onto $\bigoplus_{v\in S_{\rm fin}}R$: the class number of $K$ is one and $\mathcal O_K^\times$ has order six. The adjusted cohomology class is therefore unique, is additive in $y$, and still unramified at every place away from $S$. At finite old places it has $r_v=0$, since the units there are $N$th powers for our sufficiently large $p$ (including $v$ of residue degree two).

Over $J$ the module (5) splits in the specified coordinates. Restrict the normalized lift and project to $\mu_N$, obtaining
$$
                        a_J(y)\in H^1(J,\mu_N)=J^\times/J^{\times N}.
$$
At any place above a finite $v\in S$ this class is precisely the restriction of $r_v$. Indeed the original local cohomology class actually belongs to the image of $\mu_N$, and the projection after any splitting is the identity on this submodule. This argument applies to every embedding of the root field at that place. Outside $S$ the class is unramified, since all the representations and the normalized global lift are unramified. At residue characteristic different from $p$ its Kummer valuation is consequently zero modulo $N$. At $p$ use the normalized $r_v$ instead. We have proved $a_J(y)\in V_N(J)$.

## Faithfulness and an ordinary unramified field for all characters

Even after restriction to the one field
$$
                         J^*=J(\mu_N,(1+p)^{1/N})                   \tag{6}
$$
the map on $D_m$ is injective, now with values in everywhere unramified characters which split at $S$. Its degree is at most $N^2\varphi(N)$ over $K$. At the two places over $p$ each $r_v$ is a unit of $\mathbf Q_p$ modulo powers. The class of $1+p$ generates that entire cyclic unit quotient, so both become zero in (6). At all old places the classes were already zero. Away from $p$, a virtual unit is unramified as a Kummer class. On (6) the roots of unity are constant, giving the ordinary class field assertion.

For faithfulness use the finite evaluation calculation of R2236, including its scalar disjointness argument after adding the roots of $1+p$. Over $D_0=\mathbf Q(E[N],(1+p)^{1/N})$ all finite Selmer translation maps are still attained. More explicitly the Galois closure of the extra radical over $K(\mu_N)$ is a $p$-extension, and the scalar $-I$ acts trivially on $K(\mu_N,(1+p)^{1/N})$ under a suitable lift. Any lost quotient of the joint translation module would have both actions $+1$ and $-1$. Let $\lambda:D_m\to R$ be arbitrary, extend it to the rational finite Selmer group $S_N$, and choose $\mu:S_N\to R$ with $\mu(P)=1$. Over $D_0$ take elements $g_1,g_2$ whose rational Selmer evaluations are respectively $\lambda(s)t_m$ in the first line and $\mu(s)t'_m$ in the opposite line, with $e(t_m,t'_m)$ a generator. Their commutator kills all elliptic translations and fixes (6). The first coordinate of a cocycle of (5) on this commutator is, up to the common Weil sign, $\lambda(y)$: expand the cocycle law, getting the two cross terms pairing $y(g_i)$ with $x(g_j)$, of which just the $i=1,j=2$ term survives. On this commutator the first coordinate is the Kummer character $a_J(y)$. Changing a lift by a multiplicative Kummer class changes no commutator value because the two elements fix $\mu_N$. The computation attains every functional on $D_m$ and proves injectivity, also before extending $J$. By finite duality, the $S$-inverted ordinary class group of $J^*$ modulo $N$ surjects onto $B_m$. This gives a fixed root-field realization of all the evaluations for which R2236 used varying tame conductors.

## A true principalization bound in the affine closure

Let $i_J:V_N(J)\to\mathrm{Cl}(J)[N]$ take the class of the $N$th root ideal of a virtual unit. On $M$ the split projection defining $a_J(y)$ has a useful translation difference. Take $\sigma\in\operatorname{Gal}(M/F')$ a generator; then $x(\sigma)$ is a generator of $T'_m$. One has in $H^1(M,\mu_N)$
$$
       (\sigma-1)\operatorname{res}_{M/J}a_J(y)
          =\pm e\big(\operatorname{res}_{M/K}y,x(\sigma)\big).      \tag{7}
$$
To verify this choose any lift of $\sigma$ to $G_{F'}$. Conjugating a global cohomology class restricted to the normal subgroup $G_M$ leaves its class invariant when the full action (5) is used. Over $G_M$, projection is the split first coordinate. Transport of that projection by the lift differs from the original projection by contraction of the second coordinate with $x(\sigma)$, by (5). In the second coordinate one is precisely restricting $y$. This gives (7), with sign depending on whether projections or coefficient vectors are transported. It also shows independence of the lift.

Suppose $i_J(a_J(y))=0$. The left side of (7) is represented by a global unit of $M$. The right side is the restriction of the opposite-field radical obtained from $y$ by contraction over $F'$ with the chosen generator of $T'_m$. Its root ideal class in $F'$ is, up to a unit scalar and sign, $\kappa'_m(y)$ of the reflected R2152, an element of $A'_m[Z']$. When its restriction is a global unit modulo $N$th powers, this ordinary ideal becomes principal in $M$: writing the radical downstairs as $(a)=\mathfrak a^N$, and upstairs as $a=u b^N$ with $u$ a unit, gives $\mathfrak a\mathcal O_M=(b)$ by the equality of valuations. The kernel of $\kappa'_m$ on the full unrestricted first-slot cohomology has length $m$ by R2152, so the kernel on $D_m$ has length at most $m$. Consequently
$$
 |D_m|\le
    |\mathrm{Cl}(J)[N]|\,N\,
    |\ker(\mathrm{Cl}(F')\to\mathrm{Cl}(M))\cap A'_m[Z']| .
$$
Since $|D_m|=|B_m|\ge N|\Sha(E/\mathbf Q)[N]|$ by [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md), this proves (2). The cap term is retained. A single possible ramified place does not by itself bound the dimension of the true capitulation kernel.

## The two normalized local units and the two original ideals

Put $z_m=z_m(P)$ for the projection to $B_m$ of the ordinary positive denominator class of R2155, and $w_m=w_m(P)$ for the anticyclotomic norm-ideal class of [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). The normalized lift gives a precise subgroup
$$
 D_m^{\,0}=\{y\in D_m:r_\pi=r_{\bar\pi}=0\}
            =\big(B_m/\langle z_m,w_m\rangle\big)^\vee .           \tag{8}
$$
To see this, a compact cup trace $\operatorname{tr}_{K,c}(y_c\cup d\cup x)$ for any of the base additive characters $d=L_\psi,L_{\psi'}$ is, up to a common sign, the sum of the local invariants of $d\cup r_v$. One verification is to take the Bockstein cochain for (5): the global cup has a primitive supplied by the lifted first coordinate, while at $v$ subtracting the trivialization of the strict $y$ cupped with $x$ leaves exactly the local lift class $r_v$. In cochain order with $x$ first the two cups are related by graded commutativity together with the alternating Weil contraction; this changes at most the common convention sign. The localization sequence for compact cohomology gives the stated sum. Equivalently, apply the compatibility of the connecting morphism of (5) with the compact trace on $d$; the strict local component of the connecting class is the actual preimage $r_v$. Adding a global multiplicative Kummer class to the lift leaves the sum unchanged by global reciprocity.

An unramified local character pairs trivially with unit Kummer classes. At $\pi$ the character $L_\psi=\log_p\langle\psi\rangle/p$ induces an isomorphism from local units modulo $N$th powers to $R$ by local Artin and Tate pairing, because the connected character on inertia agrees with the cyclotomic one times an unramified character and $\mathbf Q_p$ has degree one. It is unramified at $\bar\pi$. The roles are exchanged for $L_{\psi'}$. The old $r_v$ are zero. Hence the two cup traces vanish exactly when both local units vanish. R2152 gives $Y_y(z_m)$ as the trace in the $L_\psi$ direction times $\pm(p-1)$, since the opposite point class is integral and its coefficient Bockstein vanishes. R2232 gives $Y_y(w_m)$ as the trace in direction $L_\psi-L_{\psi'}$. These two characters span the required directions over $R$, proving (8).

Every $a_J(y)$ for $y\in D_m^{\,0}$ lies in $\mathcal V_S^0(J)$ by the local restriction just proved. This gives an injection of the complete left side of (8) into this group. It also gives an injection into $\operatorname{Hom}(\mathrm{Cl}(\mathcal O_{J(\mu_N)}[1/S]),\mu_N)$ by restriction; faithfulness already holds in the larger field (6). On this class group one may take the quotient by $N$ and by $g-\chi_{\rm cyc}(g)$ for all $g\in\operatorname{Gal}(J(\mu_N)/J)$. In fact these characters are the restrictions of multiplicative Kummer classes on $J$ and transform by the indicated cyclotomic character. Thus the specified **ordinary cyclotomic class-group quotient** surjects onto $B_m/\langle z_m,w_m\rangle$. Since the two removed factors have order at most $N$ and $|B_m|\ge N|\Sha[N]|$, this proves (3).

At fixed $p$ let $b$ be the rank of the finite-type $\mathbf Z_p$-module $C/\langle z(P),w(P)\rangle_{\mathbf Z_p}$ with $C=X/ZX$. The classes are compatible by R2155 and R2232. The truncated quotients in (8) are exactly its quotients modulo $p^m$, of length $mb+O_p(1)$. R2232 gives rank $1+r_p$ for $C$, where $r_p$ is the usual divisible corank, and $w(P)$ is nontorsion there. Removing the two point-derived classes therefore gives $b=r_p$ or $r_p-1$. Since $r_p$ is even,
$$
                              r_p=2\lceil b/2\rceil.                \tag{9}
$$
In particular bounded order of the indicated ordinary cyclotomic class-group quotients of $J(\mu_N)$ at unbounded levels would imply finiteness.

## The full rational division point and a one-place bound

Perform the same normalization over $\mathbf Q$ with $E[N]$ in place of $T_m$, the full Weil pairing and the full point cocycle $x(g)=gU_0-U_0$. A rational strict class corresponds to an element of $D_m$, since both its projections over $K$ are strict and quadratic restriction is injective at odd $p$. The global obstruction vanishes by local isotropy and $\operatorname{Pic}(\mathbf Z[1/S])=0$. The unique lift with local multiplicative unit classes exists by the valuation isomorphism for rational $S$-units and trivial $H^0$ of $E[N]$ at the finite old and $p$-places. Over $J_0$ its first coordinate is a virtual unit. Only one local unit in $\mathbf Q_p^\times/\mathbf Q_p^{\times N}$ can remain; the old-place units are already powers. The subgroup of $D_m$ on which this unit vanishes consequently has index at most $N$.

The virtual-unit map remains injective. For a desired functional on the finite Selmer group choose $\mu$ with $\mu(P)=1$ as above. Prescribe evaluations $\mu(s)v$ and $\nu(s)w$ in two independent Tate directions over the full division field, with $e(v,w)$ a generator. The commutator lies over $J_0(\mu_N)$ and the induced first-coordinate functional is $\mu(s)\nu(P)+\nu(s)\mu(P)$ up to sign. Taking $\nu=\lambda-\lambda(P)\mu/2$ gives $\lambda$, as in R2236. Thus the subgroup with vanishing local unit injects into $\mathcal V_S^0(J_0)$. Using $|D_m|/N\ge|\Sha(E/\mathbf Q)[N]|$ proves (4).

At $m=1$ the ranks of these local virtual-unit groups have a usual interpretation via the maximal $p$-ramified extension. If $k$ is a number field without $\mu_p$, put $g_p(k)=\dim_{\mathbf F_p} H^1(G_{k,S_p},\mathbf F_p)$, where $S_p$ contains just the $p$-places and infinity. Global duality for the unrestricted local condition at $p$ and its strict Kummer dual gives
$$
 \dim V_p^0(k)=g_p(k)-(r_2(k)+1)
                         -\sum_{v\mid p}\dim_{\mathbf F_p}\mu_p(k_v).
$$
Indeed the local contribution at $v\mid p$ is $[k_v:\mathbf Q_p]+\dim\mu_p(k_v)$ by local duality, and the archimedean subtraction is $r_1+r_2$. The global invariant contributions are $1,0$ for the two coefficients. Unramified Kummer classes away from $p$ are exactly the valuation-divisible classes. This is the finite Selmer-dimension formula from Poitou–Tate; see [Milne, *Arithmetic Duality Theorems*, I §§4–5](https://www.jmilne.org/math/Books/ADTnot.pdf). Neither degree-$p$ field over $K$ nor the rational degree-$p^2$ field contains $\mu_p$ at the large primes considered. If $k$ is $p$-rational one has $g_p(k)=r_2(k)+1$, so $V_p^0(k)=0$; see [Gras, Definition 1.1 and the equivalent criteria](https://pmb.centre-mersenne.org/article/PMB_2019___2_29_0.pdf). From (3), if this strict radical vanishes on $J$ then $|\Sha[p]|\le p$ and the established parity forces $\Sha[p]=0$. Formula (4) and parity give the stated one-dimensional allowance on $J_0$. The comparison supplies these fixed-field bounds for each study prime. Proving that the required small defect or class-group bound occurs infinitely often remains open here.
