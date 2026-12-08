# R1316 — 原普通 Heegner 比与固定 Serre–Tate 矩

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md)。以下保留全部证明正文。

# The ordinary cubic Heegner quotient for the same two marked modular maps

Put $K=\mathbf Q(\sqrt{-3})$, $D=K(\sqrt[3]3)$, $E:y^2=x^3-648$, $B:y^2=x^3-8$ and $A:y^2=x^3-72$. Both maps, physical CM projectors, old torus weights, and the real transports to $A$ are exactly those in [R1290](R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md); in particular $\xi_B=\eta$, $\xi_E=\eta^{-1}$ with $\eta(g)=g(\sqrt[3]3)/\sqrt[3]3$. The rational ranks needed below are respectively at least two, zero and one. The signs are $+,+,-$, and $L(B,1)L'(A,1)\ne0$. These fixed inputs were proved there. We prove a rational, at augmentation, comparison at every sufficiently large split research prime. The numerator and reference are made from the same old maps as at inert primes. At split primes ordinary stabilization is essential.

Write $p=\mathfrak p\bar{\mathfrak p}$, choose one of its two embeddings, and let $D_\infty/K$ denote the anticyclotomic $\mathbf Z_p$-extension. In this note $K_n$ is its degree-$p^n$ layer. Fix the same local reciprocity choice for every CM character and point; a simultaneous inversion of the anticyclotomic variable will have no effect on the orders or derivative nonvanishing. Put $\Lambda=\mathbf Z_p[[\mathrm{Gal}(D_\infty/K)]]$, $t=\gamma-1$. For $i=B,E$ let $\alpha_i$ be the ordinary unit root of $X^2-a_p(i)X+p$, in the chosen copy of $K$ in $\mathbf Q_p$. Both unit roots come from the same CM prime above $p$; thus $\alpha_B/\alpha_E\in\mu_3$ since the two Hecke characters differ by the cubic twist. Use the ordinary compact Selmer module $\mathscr S_A=\mathrm{Sel}(D_\infty,T_{\mathfrak p}A)$ with the usual local conditions at both split primes. The other physical component is obtained by reversing the embedding. No sign decomposition of a height-two formal group is used.

## The actual norm-compatible classes

On the split Bruhat–Tits tree, the split torus fixes its apartment. Choose the center $x_0$ corresponding to $\mathcal O_{K,p}$ and the path $x_m$ of lattices $\mathbf Z_p+p^m\mathcal O_{K,p}$, $m\ge1$. It leaves the apartment at $x_0$. Its stabilizer in $\mathcal O_{K,p}^\times/\mathbf Z_p^\times$ at depth $m$ is $1+p^m\mathbf Z_p$ under the ratio-of-components identification. Use the marked degree-zero CM divisors on the fixed modular curves, before transporting by the fixed real isomorphisms to $A$. Trace out the tame compact factor, with the entire old toric projector kept, to the $p$-power ring-class quotient. This gives points $y_{i,m}$ over $K_{m-1}$ for $m\ge1$. One can work at the full auxiliary tame level and divide by common fixed unit group stabilizers. Because the old conductors distinguish the six global units, there is no relative loss of a $p$-power. More explicitly one can normalize the tame trace by using every element of $(\mathbf Z/p)^\times$ on the ray with the old data still attached, including repetitions if present. We use this unnormalized trace. Let $P_i$ denote the old projected point at $x_0$.

The two apartment neighbors are the reciprocity translates of $x_0$ under $\mathfrak p,\bar{\mathfrak p}$. The remaining $p-1$ neighbors are exactly the tame translates of $x_1$. In the old projection their sum is consequently
$$
 y_{i,1}=(a_p(i)-u_i-u_i^{-1})P_i,\qquad u_i=\xi_i(\mathfrak p).
$$
This is an equality on $A$ in the chosen physical component; the Hecke eigenvalue belongs to the original source $i$, while the old Galois phases are the actual $\xi_i$. The $p$ children of any depth-$m$ vertex give the recurrence after tracing to depth $m$,
$$
 \mathrm{Cor}\, y_{i,m+1}=a_p(i)y_{i,m}-y_{i,m-1}\quad(m\ge2).
$$
At the first transition the last term is $(p-1)P_i$ instead of $y_{i,0}$. Set $y_{i,0}^{\rm rep}=(p-1)P_i$ and use this value in the depth-one normalization. Then
$$
 z_{i,m}=\alpha_i^{-m}\big(y_{i,m}-\alpha_i^{-1}y_{i,m-1}\big)
$$
is norm-compatible for all $m\ge1$, where $y_{i,0}=y_{i,0}^{\rm rep}$. This follows by substituting the recurrence and $a_p(i)=\alpha_i+p/\alpha_i$. Its base specialization is
$$
 z_{i,1}=(1-u_i/\alpha_i)(1-u_i^{-1}/\alpha_i)P_i .
$$
Both Euler factors are nonzero even at an anomalous ordinary prime: $\alpha_i$ has complex absolute value $\sqrt p$ under both embeddings and $u_i$ is a root of unity. We require no assertion that the factors are units. By the fixed old Gross–Zagier calculation $P_B=0$ and $P_E$ is a nonzero multiple of $(6,12)$ on $A$. Thus the classes $z_i$ of the two coherent point systems lie in the very same $\mathscr S_A$ and $z_E$ has nonzero base specialization.

Agboola–Howard, [Thm. 2.4.17(2)](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf), gives $\mathscr S_A$ torsion-free of rank one. Its localization at $(t)$ is free of rank one. There $z_E$ generates, as $t$ kills the specialization whereas $z_E$ specializes nontrivially. Therefore
$$
 F_p=z_B/z_E\in\Lambda_{(t)},\qquad F_p(0)=0 .
$$
All these statements allow rational $p$-denominators. In particular the construction does not assert integral freeness at individual layers.

## The comparison on primitive finite characters

Here are the projection details that permit the complex Gross–Zagier comparison over both split embeddings. In a fully marked torus character, the Rankin factors for $i=B,E$ are respectively $L(\varphi_E\theta,1)L'(\varphi_A\theta^{-1},1)$ and $L(\varphi_B\theta,1)L'(\varphi_A\theta^{-1},1)$. Their signs are independent of the wild twist by Agboola–Howard Prop. 2.1.7. The old projections are unchanged. At all sufficiently large primitive conductors the reference physical component is nonzero: insert the nonzero $z_E$ into the finitely generated global $H^1_{\rm Iw}$ module, pass to its torsion-free quotient, and take a nonzero coordinate over the fraction field. One may clear one fixed Iwasawa denominator. At most finitely many cyclotomic polynomials divide its nonzero numerator or denominator. Specialization of the ambient $H^1_{\rm Iw}/(\Phi_{p^j})$ into the corresponding finite-character $H^1$ is injective by derived base change, as the kernel of multiplication by $\Phi_{p^j}$ in degree two occurs on the other side of the exact sequence. For this argument the nonzero point $z_E$ cannot be torsion in the ambient $H^1_{\rm Iw}$, since a copy of $\mathscr S_A$ embeds there and is torsion-free. Ordinary stabilization on a primitive character multiplies the raw point by exactly $\alpha_i^{-m}$ because the predecessor lies in the preceding field. Here and below we use conductor $p^m$ and order $p^{m-1}$.

For completeness, at every sufficiently high conductor the $A$ physical component of the point space has dimension at most one and the two positive-sign complementary components have dimension zero. Indeed AH Thm. 2.4.17 gives ranks one, zero, zero respectively for the duals of the three usual Selmer groups over $D_\infty$. Restriction from each finite layer is injective on the physical Selmer groups: $i[p](../notes/D_\infty)=0$ on either CM line since the connected line has tame inertia of order $p-1$ at its own prime, and $D_\infty/K$ is pro-$p$. Dualizing restriction, the dimension at a primitive character over a finite layer is bounded by the specialization of the dual infinite module, which equals its generic rank away from finitely many cyclotomic factors. The same bound applies to Kummer images. Thus for each sufficiently high $\theta$, the entire toric Gross–Zagier point lies on its chosen $A$ component, and the unnormalized projected numerator equals $a(\theta)$ times the projected reference for a scalar in $K(\mu_{p^{m-1}})$. This assertion uses algebraic point lattices: tensor the relevant finite-rank CM Mordell–Weil group first with $K(\mu_{p^{m-1}})$, and only then complete. The previous $p$-adic dimension bound and reference nonvanishing bound the algebraic eigenspace by the same one. The fixed semilinear normalizer of R1290 makes $a(\theta)$ real. Its proof before stabilization works at split $p$: the common order lattices $\mathbf Z_p+p^m\mathcal O_{K,p}$ are invariant under conjugation, the tame group being traced is invariant, and the real old maps are exactly those already chosen. Simultaneously conjugating the physical and external CM coefficients preserves the physical projector. No action of complex conjugation on a single $p$-adic completion of $K$ is required.

With the same variable convention in both numerator and reference we consequently have
$$
 F_p(\theta)=(\alpha_E/\alpha_B)^m a(\theta).
$$
To compare the complex heights, give the units of the split torus $\mathbf Q_p^\times$ volume one. On the translate of the spherical vector at distance $m$ from its apartment, the primitive-character integral equals
$$
 \frac{1-\phi_i(2)}{(p-1)p^{m-1}},\qquad
 \phi_i(2)=\frac{a_p(i)^2-(p+1)}{p(p+1)} .
$$
Indeed on $p^k\mathbf Z_p^\times$, $k\ne0$, the endpoints of the two paths on the apartment are distinct; their distance is $2m+|k|$, independent of the unit. Hence its character integral is zero. On the units, shells up through $1+p^{m-2}\mathbf Z_p$ integrate to zero, and on the last two shells the distances are respectively two and zero. Orthogonality of the primitive character gives precisely the stated difference. The elementary eigenvalue recurrence for the sphere gives $\phi_i(2)$, and $1-\phi_i(2)\ne0$ by the Weil bound. Normalizing local toric factors with adjoint and zeta factors changes the ratio only by nonzero constants depending on $p$ and $i$: the twisted local standard Rankin factors are both one at primitive conductor. The remaining bad support is $2,3$, where $\theta$ is unramified and evaluates trivially on the uniformizer because the prime ideal is rational or square-rational in the anticyclotomic quotient. Thus the exact ratio of Gross–Zagier heights gives
$$
 a(\theta)^2=c_p\,\frac{L(\varphi_E\theta,1)}{L(\varphi_B\theta,1)},\qquad c_p\ne0 ,
$$
with $c_p$ independent of $m,\theta$. The denominator and common derivative are nonzero because their reference height is nonzero. Either side may vanish for the numerator.

## Katz interpolation and the usual group

Use the nonzero root-positive branch $\mathcal K_i$ of the Katz measure for $i=E,B$, with common imprimitive support $2,3$, as in AH Thm. 2.1.1, formula (2.4), Cor. 2.1.5 and Thm. 2.4.17(1). For one choice of embedding this is $\mu_{\mathfrak p^*}(D_\infty;\psi_{\mathfrak p^*})$. Choose $\theta$ or $\theta^{-1}$ simultaneously throughout to match the Rankin positive factor: $L(\theta\psi_i^{-1},0)=L(\bar\psi_i\theta,1)=L(\psi_i\theta^{-1},1)$ by conjugating ideals. At primitive conductor the wild Euler factors are one. Both Hecke characters have the same infinity type, and the same fixed field periods can be used. The only local wild multiplier remaining in their ratio is constant on the subsequence $3\mid m$. To verify this with the normalization, use the Katz–Hida–Tilouine interpolation with its local epsilon factor [HT, Thm. II, (0.10), also displayed in Eq. (16)](https://arxiv.org/pdf/2006.02264). At a prescribed split $p$-adic place the two local characters differ by an unramified cubic character. For conductor $m$, write the Gauss sum over $(\mathbf Z/p^m)^\times$ with uniformizer power $p^{m+n(\mathbf e)}$ for the fixed additive character $\mathbf e$. The two sums over units agree term by term; the ratio of the uniformizer factors is the cubic value raised to $\pm(m+n(\mathbf e))$. Additive-character conventions invert this phase or add a fixed exponent, immaterial on $3\mid m$. Old Euler factors remain absent for both genuinely ramified $2,3$, and factors from changing to a common full modulus would in any case be constant in these anticyclotomic layers. The other local factors and the common periods are independent of $\theta$. At $\theta=1$, the complex rank-zero value and weight-one Weil absolute values make $\mathcal K_B(1)\ne0$.

It follows on the unbounded subsequence $3\mid m$ that $F_p(\theta)^2$ is one fixed nonzero scalar times $\mathcal K_E(\theta)/\mathcal K_B(\theta)$, up to the common variable inversion. The scalar may be defined using any character in this subsequence with nonzero numerator: $\mathcal K_E$ is a nonzero bounded series by AH and so excludes only finitely many wild characters. This also fixes it in a finite extension of the fraction field of the coefficient discrete valuation ring after allowing the common unramified coefficient ring of the Katz measures. Multiply through by both denominators to get an identity of bounded series by Weierstrass preparation. Consequently
$$
 \operatorname{ord}_{t=0}\mathcal K_E=2\operatorname{ord}_{t=0}F_p .
$$
The dual of the ordinary CM Selmer group on this same branch is torsion with characteristic ideal generated by $\mathcal K_E$, by AH Thm. 2.4.17(1). Restriction at the base has zero kernel by the same tame-inertia argument. Quadratic descent and the rational CM-discriminant isogeny identify the base physical Selmer corank with $\mathrm{rank}\,E(\mathbf Q)+\mathrm{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Hence this sum is at most $2\operatorname{ord}_t F_p$. In particular
$$
 F'_p(0)\ne0\ \Longrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty .
$$
This is the ordinary analogue of the inert first-derivative sufficient test for the same fixed curve and the same two original old Heegner maps. Neither uniform nonvanishing nor an identification of the ordinary and inert functionals with a common fixed algebraic connection follows from the separate local constructions.

## A fixed ordinary Serre–Tate disk and its primitive Mellin moment

Here is a local analytic form that keeps the same fixed modular-curve maps. Work with the common tame-level CM point $x$ used to define both original systems, its fixed canonical lift, and one ordinary Igusa frame on its connected and étale Tate modules. The finitely many old torus translates may equivalently be applied to the modular maps as finite correspondences before completing; all points in any remaining old sum are then given the frames transported by those isogenies. Write $q=1+T$ for the Serre–Tate parameter and $g_i(q)=\log_A(P_i(x(q)))$ for the primitive of the pullback of the original Néron differential, including the fixed cubic transports and old projections. A compatible locally analytic logarithm on the residue disk exists by translating into the formal group; its values at algebraic points agree with the canonical group logarithm after adding the corresponding constant. Define $\mu_i$ by
$$
 D_{\rm ST} g_i(q)=q\,dg_i/dq=\int_{\mathbf Z_p}q^x\,d\mu_i(x).
$$
The differential on the left is the pullback of an algebraic regular differential in an integral smooth ordinary chart; its coefficients are bounded, after one fixed rational clearing for the old maps. Hence Amice's correspondence gives a bounded measure. The letter $x$ under a measure denotes its integration variable.

At each primitive layer the graph of a cyclic subgroup in the canonical split $p$-divisible group is $C_v=\langle(\zeta_{p^m}^v,1/p^m)\rangle$ for $v\in(\mathbf Z/p^m)^\times$: these are exactly the paths of length $m$ leaving the apartment at a given vertex. The quotient induces the identity on the connected axis and multiplication by $p^m$ after identifying the étale quotient. In the quotient group $(1,1/p^m)=(\zeta_{p^m}^{-v},0)$; Kummer's description of the extension of $\mathbf Q_p/\mathbf Z_p$ by $\mu_{p^\infty}$ therefore gives its Serre–Tate parameter $\zeta_{p^m}^{-v}$ in the induced frames (one common inversion is harmless). The underlying special point is the quotient by the purely étale cyclic subgroup. Its canonical lift is the horizontal CM ideal translate of the original one. By class number one this move on the fixed tame marked point has finite period. Restrict $m$ to multiples of that period and of three. Identifying the induced frame with the initially fixed frame replaces $v$ by $u_mv$ for one $u_m\in\mathbf Z_p^\times$ depending solely on the domain. For old isogeny translates, their common CM action commutes with the horizontal move; using transported frames before the fixed projections introduces the very same $u_m$. Equivalently put the fixed old torus projections inside each modular parametrization before evaluating the two maps on exactly one domain disk. In this formulation every isogeny and frame calculation precedes either of the two maps.

Put
$$
 V_i(q)=g_i(q)-p^{-1}\sum_{\epsilon\in\mu_p}g_i(\epsilon q)
       =\int_{\mathbf Z_p^\times}q^x x^{-1}\,d\mu_i(x).
$$
The derivatives agree because translations through $\mu_p$ keep precisely the terms at $x\in p\mathbf Z_p$ in the full measure; both sides have zero $\mu_p$ average, which fixes the integration constant. For every primitive multiplicative character $\theta$ of conductor $p^m$, its complete sum of $g_i(\zeta_{p^m}^{u_mv})$ against $\theta(v)$ equals the sum of $V_i$ at those same points, since the removed term factors through level $m-1$. The finite Gauss sum now yields, up to the same nonzero Gauss sum and the same $\theta(u_m)^{\pm1}$ for both maps, the value
$$
 \int_{\mathbf Z_p^\times} x^{-1}\theta^{-1}(x)\,d\mu_i(x).
$$
These are the elliptic logarithms of the genuine primitive projected points above. At a primitive character at which the reference physical point is nonzero, its algebraic elliptic-logarithm projection is nonzero by the $p$-adic analytic subgroup theorem: in a Mordell–Weil basis independent over the CM field, the elliptic logarithms are linearly independent over the algebraic numbers in the chosen embedding. Thus the ratio again gives exactly the raw point scalar. In passing to this infinite subsequence the stabilization factor $(\alpha_E/\alpha_B)^m$ is one, and the common Gauss sum and frame phase cancel.

It remains to check the reference at augmentation after this logarithmic operation. Computing at $q=1$, its $p-1$ nontrivial $\mu_p$ translates are the complete vertical neighbors of the preceding canonical CM center, which is one horizontal move from $x$. Let $w_i=\xi_i(\mathfrak p)$ or its inverse according to that horizontal orientation, i.e. the original value at the preceding center equals $w_iP_i$. Then the horizontal neighbor sum there equals $(w_i+w_i^{-1})w_iP_i$ and the complete adjacency sum equals $a_p(i)w_iP_i$. The term $\epsilon=1$ is the center $x$ itself. This proves
$$
 V_i(1)=\big(1-a_p(i)w_i/p+w_i^2/p\big)\log_A(P_i)
       =(1-w_i\alpha_i/p)(1-w_i/\alpha_i)\log_A(P_i).
$$
The factors are nonzero by the Weil absolute values, so $V_B(1)=0$ and $V_E(1)\ne0$. Define the bounded Mellin series on the trivial tame branch by
$$
 \mathcal M_i(t)=\int_{\mathbf Z_p^\times}
       x^{-1}(1+t)^{\log_p\langle x\rangle/\log_p\langle b\rangle}\,d\mu_i(x)
$$
for a chosen topological generator $\langle b\rangle$ of $1+p\mathbf Z_p$. Local ring class reciprocity identifies its wild character variable with $\Gamma$, up to inversion and a common unit power. Class number one realizes the ring class pro-$p$ quotient as this group after its tame part is removed. The primitive comparisons and the nonzero augmentation of the reference give, up to this common power, $F_p=\mathcal M_B/\mathcal M_E$ by bounded cross multiplication. In particular infinite usual $p$-primary $\Sha$ at a split prime forces the specific complete integral
$$
 \int_{\mathbf Z_p^\times} x^{-1}\log_p\langle x\rangle\,d\mu_B(x)=0 .
$$
It involves the fixed algebraic differential of the original numerator, its canonical lift and the ordinary multiplicative formal group. The inert height-two coefficient has a different integral presentation. No assertion identifying the two with an everywhere-defined algebraic $p$-curvature is used here.


## The complete fixed positive-weight coefficients in the ordinary period frame

Choose the same algebraic CM eigenspace basis at the canonical lift of the source elliptic curve as in the characteristic-zero period expansion of the two fixed maps. Let $\tau$ be its projective Hodge coordinate, vanishing at this lift, and let $h_{i,m}$ be defined by $g_i=g_i(1)+\sum_{m\ge1}h_{i,m}\tau^m$. Only the initial constants are $p$-adic elliptic logarithms; differentiating the fixed maps in the fixed Gauss–Manin coordinate specifies the remaining coefficients algebraically. In the ordinary Igusa frame Dwork–Katz gives $\tau_{\rm Ig}=\pm\log q$ in the completed divided-power germ. See [Howe, §3](https://www.ams.org/btran/2020-07-06/S2330-0000-2020-00052-1/S2330-0000-2020-00052-1.pdf). At the CM canonical lift the Hodge and unit-root lines are precisely the two different CM eigenspaces. Thus changing from the Igusa horizontal basis at that point to the fixed horizontal CM eigenbasis scales each line, and $\tau=c_p\log q$ with $c_p$ a unit for all sufficiently large $p$. Indeed the fixed algebraic bases generate these two integral lines outside finitely many primes, and the ordinary split $p$-divisible group gives integral bases of those very lines through its two factors. We only use the divided-power germ of the equality at $q=1$. It does not permit substituting $\log\epsilon=0$ in a characteristic-zero inverse period series at a nontrivial $p$-power root of unity.

The split projectors have an exact expression on this germ, including the part discarded at $p$. Fix a generator $\pi$ of the CM prime at which the connected axis has positive valuation; changing by a global CM unit changes the deck action as well as the frame, leaving the following description equivariant. The connected-kernel cyclic $p$-isogeny out of the canonical source has target the next horizontal translate. In integral Tate bases its connected and étale scalar coordinates at the canonical lifts are $\pi,\bar\pi$ up to the simultaneous marking change. Functoriality of extensions of $\mathbf Q_p/\mathbf Z_p$ by $\mu_{p^\infty}$ gives $q_{\rm target}^{\bar\pi}=q_{\rm source}^{\pi}$. Accordingly this isogeny moves the parameter by $q\mapsto q^\rho$ with $\rho=\pi/\bar\pi$ in compatible marked bases, $v_p(\rho)=1$. Alternatively define $\rho$ as the parameter multiplier for the chosen connected isogeny followed by the fixed change of marking at the canonical lift. In this convention the tame old deck action supplies the same scalar $w_i$ as in the preceding section. Its square supplies $w_i^2$: the split torus is abelian and the frame transports compose. Cyclic degree-$p$ isogenies backwards from the next center have parameters $\epsilon q$, $\epsilon\in\mu_p$; the remaining connected quotient has parameter $q^{\rho^2}$. In particular, ordinary elliptic-curve group addition and Hecke equivariance of the two projected maps give the identity of logarithms on a neighborhood of $q=1$,
$$
 \sum_{\epsilon\in\mu_p}g_i(\epsilon q)
   =a_p(i)w_i\,g_i(q^\rho)-w_i^2\,g_i(q^{\rho^2}).
$$
This can also be checked before identifying the three centers: at the middle center the full Hecke orbit consists of the $p$ roots above the previous center plus the one connected quotient. Common coordinate changes before the fixed original maps introduce no additional branch weights. A change of degree-zero cusp normalization contributes torsion and has zero logarithm.

For each $m>0$ divisible by $p-1$, differentiation at $q=1$ now gives, with $D=q\,d/dq$,
$$
 \begin{aligned}
  \int_{\mathbf Z_p^\times}x^{m-1}\,d\mu_i(x)
     &=D^m V_i(1)\\
     &=\left(1-\frac{a_p(i)w_i}{p}\rho^m
                     +\frac{w_i^2}{p}\rho^{2m}\right)c_p^m m!\,h_{i,m}.
 \end{aligned}
$$
The factor in parentheses is a unit for $m\ge2$. Its two terms are the complete connected and étale corrections; the formula substitutes differentiated germs only after taking the $p$ translated points together via the Hecke orbit. The left side equals $\mathcal M_i(\langle b\rangle^m-1)$. If the original usual primary group is infinite then $\mathcal M_B(0)=\mathcal M_B'(0)=0$, and $\mathcal M_B(t)$ is an integral bounded series outside a fixed finite set of primes because $\mu_B$ is integral and $x$ is restricted to units. Thus
$$
                 v_p(m!\,h_{B,m})\ge 2+2v_p(m)
                    \qquad (m>0,\ p-1\mid m)
$$
under this assumption, at every sufficiently large split $p$. An independent verification of this last bound uses only the first two moments: $x^m\equiv1+m\log_p\langle x\rangle\bmod p^{2+2v_p(m)}$ on the units, and on $p\mathbf Z_p$ the integral of $x^{m-1}$ already has at least this valuation. This independent proof avoids any use of terms at moving torsion in differentiating the fixed period series.

## Integral generation of the ordinary universal norms, including anomalous split primes

There is also an integral comparison on the ordinary side at every sufficiently large split prime. On this particular fixed cubic packet
$$
                  \mathscr S_A=\Lambda z_E,\qquad F_p\in\Lambda.
$$
Indeed AH Proposition 2.4.4 gives $\mathscr S_A=\mathscr S_{A,\rm rel}$ integrally when the sign is negative, and AH Lemma 1.1.9 identifies the latter with $\operatorname{Hom}_\Lambda(X_{A,\rm rel},\Lambda)$. This is a free module of rank one since $\Lambda=\mathbf Z_p[[t]]$ is a unique factorization domain. To see the last assertion directly, discard torsion in $X_{A,\rm rel}$ and embed its rank-one quotient as a finitely generated fractional ideal. A fraction carrying this ideal into $\Lambda$ has its denominator bounded prime by prime by the greatest common divisor of finitely many generators after clearing denominators. Thus its inverse fractional ideal is principal.

Choose a generator $g$ and write $z_E=e(t)g$. At the base $g_0$ is an integral multiple of $P_0$ in the physical lattice: the known finiteness of $\Sha(A/K)$ gives $T_{\mathfrak p}\Sha=0$, and $P_0$ has fixed index in this lattice. All fixed index and normalization divisors are excluded. Let $\alpha_A,\alpha_B$ be the unit roots of the two other twists. As an unordered pair,
$$
 \{\alpha_E/u_E,\alpha_E u_E\}=\{\alpha_A,\alpha_B\}.
$$
It follows that $v_p(z_E(0)/P_0)$ is the sum of $v_p(1-\alpha_A^{-1})$ and $v_p(1-\alpha_B^{-1})$. For $B$ the rational two-torsion point $(2,0)$ and Hasse's bound exclude anomaly at every large $p$. For $A$ an anomalous prime has $a_p(A)=1$ and $\#A(\mathbf F_p)=p$, so $v_p(1-\alpha_A^{-1})=1$ since the other Frobenius root has positive valuation. At all nonanomalous primes $e(0)g_0=z_E(0)$ is already primitive, hence $e(0)$ is a unit.

At an anomalous prime use the place $\bar{\mathfrak p}$ where the specified physical $T_{\mathfrak p}$ is étale. The entire order-$p$ reduction group there belongs to the étale eigenline: the geometric points of the connected finite group scheme have no nontrivial $p$-torsion over the residue field. Reduction of the rational integral point $P_0=(6,12)$ at this place is nonzero for all sufficiently large good $p$ and generates the reduction group. In particular the kernel of reduction on the physical base lattice equals $pM_0$. The anticyclotomic tower is totally ramified at this place: since $K$ has class number one, the pro-$p$ ray group at the two split primes is the product of their two principal-unit groups, and either inertia factor surjects onto its anticyclotomic quotient. The localizations of every compatible usual compact Selmer class lie in the local point lattices and commute with norm. Reduction of a norm from the first layer is multiplication by $p$ on the base residue field, hence is zero. Thus $g_0\in pM_0$ even though $g$ need not be represented by global points at each finite layer. We have just seen that $v_p(z_E(0)/P_0)=1$ in this case. Consequently $e(0)$ is again a unit and $e(t)\in\Lambda^\times$. In particular $\operatorname{ord}_t F_p\ge2$ implies $F_p\in t^2\Lambda$ integrally at anomalous primes as well.

Combined with the complete Hecke correction at positive weights, this gives, whenever $m>0$, $p-1\mid m$ and $h_{E,m}\ne0$,
$$
 v_p(h_{B,m}/h_{E,m})\ \ge\ 2+2v_p(m)
$$
if the target usual primary group is infinite. If $h_{E,m}=0$, both sides of the actual cross-multiplied comparison give $h_{B,m}=0$. The two Euler multipliers at index $m$ are units and the factors $m!c_p^m$ cancel. A single $p$-adic input common to source and reference is essential in this division. These bounds concern the coefficients of the original marked maps in the common fixed coordinate; they do not provide a horizontal lower bound for their ratio or assert generation of every finite-layer Mordell–Weil lattice at an anomalous prime.
