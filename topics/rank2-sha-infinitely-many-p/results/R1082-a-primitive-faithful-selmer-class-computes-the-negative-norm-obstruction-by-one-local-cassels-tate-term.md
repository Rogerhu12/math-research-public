# A primitive faithful Selmer class computes the negative norm obstruction by a single local Cassels–Tate term

**已证明。** 对同一强惯辅助素数的全部混合层和斜率，固定负点的范数障碍在辅助范数核的通常群中连一个分圆素元也不能除。其对偶可以指定为同一混合方向的本原紧 Selmer 类。只要该方向有非挠 Heegner 点，对偶便来自把真实完整点除去其准确分圆阶所得的点。配对只剩辅助素数处一个非零的局部项，最上层也成立。

Retain the fields, markers and local evaluations of [the complete strong-inert lattice](R1082-the-integral-strong-inert-lattice-the-complete-mixed-norm-and-a-uniform-zero-budget.md). Put $F=L_{i-1}$, $L=L_i$, $D=D_{i,c}$, and $U=DL$ for any $1\le i\le a$ and nonzero slope $c$. Over $F$, both $D$ and $L$ are cyclic of degree $p$, they are linearly disjoint, and $L/F$ ramifies only at the unique place over $t$. Both extensions are totally ramified there and have the same completion in $U$ on each branch. Thus $U/D$ splits there and is unramified everywhere. Write
$$
 A_1=\ker(N:\operatorname{Res}_{D/F}E\to E),\qquad
 A_2=\ker(N:\operatorname{Res}_{L/F}E\to E),\qquad B=(A_2)_D.
$$
The last variety is the actual norm kernel for $U/D$. In the notation for that extension fix $h$ generating $\operatorname{Gal}(U/D)$, corresponding to a generator of $\operatorname{Gal}(L/F)$, and put $\pi=h-1$. Write $V=E[p]$ and $k=\mathbf F_p$. The boundary of a point $Z$ for the norm of $U/D$ is represented on the diagonal $B[\pi]=V$ by $\kappa_p(Z)$: a diagonal $p$-division of $Z$ is a norm-preimage. We use the given negative point $Z\in E(K)$, whose $t$-adic finite Kummer value is nonzero in the negative Frobenius line.

## Choice of the other argument

The restriction of scalars of $A_1$ from $F$ to $K$ is the physical top faithful kernel for $D/K$. Its compact usual Selmer group is free of rank one over $\mathcal O_i=\mathbf Z_p[\zeta_{p^i}]$. Under the diagonal residual identification its reduction is the known negative line $k\beta$ with nonzero transverse evaluation at $t$. Take a generator in the compact group and use Shapiro. Its reduction at $p$ gives
$$
 c_0\in\operatorname{Sel}_p(A_1/F),\qquad
 y\in\operatorname{Sel}_p(E/D)
$$
where the second class is its image in $H^1(F,\operatorname{Res}_{D/F}E[p])$. If the slope is present the generator is a genuine faithful point. If the complete Hall point is nonzero, choose the generator by dividing that point by its exact faithful uniformizer power. On a missing slope only the true compact class is used.

At $t$ the class $c_0$ is the Kummer of a local point $P_v\in A_1(F_v)$. Its residue, viewed on $E$ over the unique place of $D$, is a point $T_v\in E(\mathbf F_{t^2})[p]$. This group describes the whole local $p$-completion of $A_1$: reduction kills a uniquely $p$-divisible formal group, total ramification leaves the residue field unchanged, and the relative norm on the $p$-primary residue group is multiplication by $p$. In particular $P_v$ may be taken to be the unramified torsion lift of $T_v$ in the appropriate point coordinate.

Here $T_v$ is nonzero in the positive rational-Frobenius line. Indeed the reduction of the same compact element at a uniformizer $g-1$ of the top faithful field, for $g$ a generator of $\operatorname{Gal}(D/K)$, is a nonzero multiple of $\beta$. In the $p^i$ split geometric coordinates the constant array $T_v$ can be divided by $g-1$ using entries $jT_v$, up to orientation. The sum on each top fiber of $p$ entries is zero, so this is a division inside the physical top kernel. Its Kummer at a generator of the inertia quotient is $T_v$ up to a nonzero scalar. The ramified $\beta$ is negative as a cohomology class; conjugation by the rational Frobenius acts on the tame order-$p$ quotient by $t\equiv-1\pmod p$. Its value on inertia is therefore in the positive Frobenius line of $V$. This identifies the local point even if its elliptic $p$-Kummer over $D_v$ itself vanishes.

## A cochain with zero norm before localization

Write $\chi:G_F\to k$ for the character of $L/F$ in the chosen generator and $V_\varepsilon=V\otimes k[\varepsilon]/\varepsilon^2$, with label action $1+\chi\varepsilon$. Reversing a permutation convention replaces $\chi$ by its negative and changes the final scalar by a unit. This is the genuine finite module $A_2[\pi^2]$. Indeed in the split permutation label write $X=h-1$. The kernel label on $p$-torsion is $Xk[X]/X^p$, and its $\pi^2$-torsion has basis $X^{p-2},X^{p-1}$. The last element is the diagonal norm element, and multiplication by $\pi$ sends the first element to the last. Thus the exact isogeny sequence is
$$
 0\longrightarrow V\xrightarrow{\varepsilon}V_\varepsilon\longrightarrow V\longrightarrow0 .
$$
We use its actual local Kummer conditions, also after base change to $D$.

Over $D$ the $\pi$-Kummer condition, in the diagonal $V$, is the elliptic finite condition. This is literal at split places. At unramified good places away from $p$ both conditions are unramified. At fixed bad places the geometric component groups have prime-to-$p$ order and the same proof uses connected reduction; the circle is unramified. At $p$ use the unramified finite descent on the full integral label, as in [the integral local comparison](https://github.com/Rogerhu12/math-research-public/commit/8868453811b957f745e954113b090532baf1eb02). These arguments also identify the residual finite condition for $A_2$ over $F$ away from $t$. The local $\pi^2$-Kummer classes always surject onto the local $\pi$-Kummer classes, by dividing the same local point twice.

Choose a cocycle $c$ for $c_0$ with values in $A_1[p]\subset\operatorname{Ind}_{D/F}V$. Its coordinate sum $Nc$ is **zero as a cochain**. The class $y$ has a global cohomological lift to $V_\varepsilon$ over $D$. It lifts locally by the Kummer observation. The obstruction in $\Sha^2(D,V)$ is zero by Poitou–Tate: its dual $\Sha^1(D,V^\vee)$ is zero. For the latter assertion restrict an everywhere locally trivial cocycle to the splitting field of $V^\vee$. There it is a homomorphism and vanishes by Chebotarev. On the remaining residual image Sah's lemma applies to the central scalar $-1$. The CM normalizer image over $K$ has order prime to $p$ and contains that scalar for the study primes here, so its image is unchanged upon passing to the $p$-extension $D/K$.

By Shapiro and tensor induction represent a lift by a cocycle $\widetilde c$ over $F$ in $(\operatorname{Ind}_{D/F}V)\otimes k[\varepsilon]/\varepsilon^2$, with the indicated second label. Adjust by a coboundary to have projection literally $c$. The coordinate-sum map on the first label is a homomorphism into $V_\varepsilon$ over $F$. Thus $N\widetilde c=\varepsilon g$ for a global $V$-cocycle $g$. At each place of $F$ choose a local cocycle $l_v$ with the same projection $c_v$, representing genuine finite lifts at all places of $D$ above $v$. Put
$$
 Nl_v=\varepsilon e_v,\qquad
 \widetilde c_v-l_v=\varepsilon d_v,\qquad Nd_v=g_v-e_v .
$$
The class of $d_v$ uses the full induced local array.

The finite isogeny Cassels–Tate pairing on the arguments $y$ and $\kappa_p(Z)|_D$, with $V^\vee$ identified via the elliptic Weil pairing, is consequently
$$
 \sum_v \operatorname{inv}_v\bigl(Nd_v\cup\kappa_p(Z)_v\bigr)
 =-\sum_v\operatorname{inv}_v\bigl(e_v\cup\kappa_p(Z)_v\bigr).
 \tag{1}
$$
For the first equality with the pairing, use the global-lift case of Morgan–Smith, Definition 3.2 and the proof of Proposition 3.5; it takes the global lift minus the finite local one. Local Shapiro and the projection formula give exactly the coordinate sum, with all branches and no division by their number. Global reciprocity removes $g$. Their Proposition 6.1 and §6.1 identify this isogeny pairing with the ordinary Cassels–Tate pairing on the images in the usual groups. [Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, §§3.1 and 6.1](https://arxiv.org/pdf/2103.08530).

If $v\nmid t$, the class of $Nl_v$ is finite for $A_2[\pi^2]$: this is corestriction of local point Kummers for the same variety after base change. Its preimage $e_v$ is finite for $A_2[\pi]$, because mapping into $H^1(F_v,A_2)$ through either coefficient inclusion gives the same zero class. This is elliptic finite since $L/F$ is unramified at $v$. Its pairing with the finite $\kappa_p(Z)_v$ is zero.

## The missing local norm of a division point

At the unique $v\mid t$ work over the maximal unramified extension of $F_v$ and denote absolute inertia by $I_v$. Write $W=\operatorname{Res}_{D/F}E$. Represent $c_v=dR_v$ with $R_v\in A_1(\overline F_v)$ a $p$-division of $P_v$, absorbing a coboundary in $A_1[p]$ as necessary. In particular $NR_v=0$. Choose $Q_v\in W(F_v^{\rm nr})$ with $pQ_v=P_v$. Such a division exists over the maximal unramified extension of the corresponding completion of $D$, by good reduction and residue characteristic prime to $p$. Then $NQ_v\in V$ and its reduction is $T_v$: the degree-$p$ extension remains totally ramified after unramified base change, so the norm of $Q_v$ reduces to $p\widetilde Q_v=\widetilde P_v$. Write $M_v=R_v-Q_v\in W[p]$. On inertia, $c_v=dM_v$, and $NM_v=-NQ_v$.

The local lift $l_v$ restricts to a coboundary $dL_v$ on $I_v$. Under Shapiro the extension over $D$ at this place is split and the finite point division for the product of good elliptic curves is available over the unramified closure. If $L_{v,0}$ denotes reduction of $L_v$ modulo $\varepsilon$, then $L_{v,0}-M_v\in W[p]^{I_v}$. Here inertia acts trivially on $V$ and transitively on the $p$ coordinates, so every invariant array is constant and has coordinate sum zero in $V$. Therefore $NL_{v,0}=-NQ_v$. Because $I_v$ acts trivially on $V$, the coefficient of $\varepsilon$ in $d(NL_v)$ on $I_v$ is precisely $\chi\,NL_{v,0}$. We have proved
$$
 e_v|_{I_v}=-\chi|_{I_v}\,NQ_v .
$$
The unramified part of $e_v$ pairs to zero in (1). The character $\chi$ is nonzero on inertia; $NQ_v$ is the positive unit $T_v$, and the finite Frobenius value of $\kappa_p(Z)$ is a negative unit. These two lines are complementary in $E[p]$ and the elliptic Weil pairing on their nonzero vectors is nontrivial. The usual tame-unramified local Tate formula now shows that (1) is a nonzero element of $(1/p)\mathbf Z/\mathbf Z$. This uses no division inside $E(D_v)$ and no extra $p$-power in the residue field at the top.

Under the Cartier-dual endpoint in (1), the input $\kappa_p(Z)$ maps, up to a nonzero residual scalar, to the classical dual of the marked norm-boundary argument: multiplication by $h^{1/2}-h^{-1/2}$ identifies the coinvariant lattice of $B^\vee$ integrally with the augmentation lattice of $B$, intertwining $\pi^\vee=h^{-1}-1$ with an associate of $\pi$. On the two residual diagonal modules this identification and the dual Weil frame differ only by a scalar in $k^\times$, by absolute irreducibility of $V$ over $D$. Thus its image in $\Sha(B/D)$ under this isomorphism is a unit multiple of $\delta_D Z$. The other argument is the image of the specified faithful $y$ in $\Sha(B/D)[\pi]$; in a point direction it is exactly the norm boundary of the primitive point. Interchanging the two varieties by Cassels–Tate duality gives an order-$\pi^\vee$ detector for $\delta_D Z$. In particular $\delta_D Z\notin\pi\Sha(B/D)$ on every branch. The computation concerns the auxiliary norm kernel and the first-order lift of these two *elliptic* Selmer inputs. It does not imply nondivisibility of $\xi$ in the usual elliptic group over $K$.
