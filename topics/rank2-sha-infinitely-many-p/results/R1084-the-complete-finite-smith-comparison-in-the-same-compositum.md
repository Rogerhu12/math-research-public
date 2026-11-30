# The complete finite Smith comparison on all cyclic upper branches of the same small compositum

**已证明（原 bad-prime 假设下）。** 同一合成域中，每个上层循环分支都使固定对角下域的有限 Sha 商的每个非零 Smith 指数增加一，且不增添任何阶 $p$ 的块。相对于原旧平面的完整合成域也将每个已有指数增加一；其全部生成元数由原标记数和原可除余秩精确给出。这里的有限商是实际通常 Sha 除以可除子群。

Use the genuine fields of [the single cyclic splitting construction](R1084-one-cyclic-field-capitulating-both-original-protected-usual-directions.md) and [the unequal-depth compositum](R1084-the-actual-usual-root-and-complete-unequal-depth-original-sha-kernel.md), with the strong earliest-orbit freeze there. Write $F/K$ for the old diagonal degree-$p$ field, $M/U$ for the upper degree-$p$ step, and $D_i/F$, $1\le i\le p$, for all the other degree-$p$ intermediate branches of $M/F$. Each $D_i/K$ is cyclic of order $p^2$, with old weights units and new inertia of order $p$. Put $R=\#\{\ell:\ell\mid R_0R_1\}$; each is an inert rational prime and thus a single prime of $K$. Let $d$ be the $\mathbf Z_p$-corank of the divisible subgroup of $\Sha(E/K)[p^\infty]$. For any of these fields let $S_V$ denote the finite quotient of $\Sha(E/V)[p^\infty]$ by its maximal divisible subgroup. The use of this quotient matters when applying Cassels--Tate duality. Cofinite generation gives its finiteness. The residual ordinary $p$-Selmer rank may also include $S_K[p]$, which does not enter the definition of $d$.

## The actual upper residual groups

For the upper cyclic extensions $T/V=D_i/F$ and $M/U$ let $B_T$ be the kernel of the actual degree-$p$ norm $\operatorname{Res}_{T/V}E\to E$, with $\pi=g-1$ for a generator $g$. For $D_i/F$, transitivity of Weil restriction identifies the restriction of $B_T$ to scalars over $K$ exactly with the faithful norm kernel of the cyclic degree-$p^2$ field. Its whole usual $p$-primary Sha is zero by the actual character point and $\pi$-Selmer calculation. Thus $\Sha(B_T/V)[p^\infty]=0$. For $M/U$ this vanishing is [the relative Shapiro and point calculation](R1084-actual-order-p-squared-root-in-the-compositum-of-the-two-splitting-fields.md). For $T=D_i$ the rank of the relative point lattice over $\mathbf Z_p[\zeta_p]$ is $p$, by the known rational multiplicities, while for $T=M$ it is $p^2$. The ranks of $E(F),E(U)$ are respectively $p+2,p^2+2$ from the original rank-three base and multiplicity one at every nontrivial old character.

We spell out the remaining relative cap input for **each** $D_i/F$. Its $\pi$-Selmer on the diagonal $E[p]$ has dimension $p$, from the preceding point rank and zero Sha. On $F$ specialize the original complete split derivative $\mathcal A_r$ to the old diagonal: this is the genuine core from the old plane to $F$, reducing to coefficient $p$. It is transverse at the two new places and finite at the unmarked places. At each old prime of $F$ the deck generator is represented by full inertia at the old working depth. Its norm equals the restriction of the usual protected core, which is zero at that mark. Thus its complete localization is zero after first keeping one extra coefficient place and using that the norm acts as $p$ on the same upper local group. The class belongs to the actual $\pi$-Selmer: the extension $D_i/F$ is totally ramified at every old mark and at all primes over $r$, with the same transverse local condition at the latter. The Frobenius at $r$ can be taken to fix the full old and new fields as in the single-field construction. Off the marks the conditions are the original ones. The total norm of this class in finite cohomology over $F/K$ is the restriction of the nonzero $W_p$, so its orbit is free of rank one over $k[\operatorname{Gal}(F/K)]$, $k=\mathbf F_p$, by the cyclic socle test and absence of elliptic $p$-invariants. It exhausts the dimension $p$.

Under the strong freeze the actual old-plane singular polynomial at $r$ is $P_\lambda=(t-1)$ times a unit. On $F$ its specialization sends both old letters to the same generator, giving precisely an augmentation generator times a unit. The full singular-zero subspace of this actual $\pi$-Selmer is therefore at most one-dimensional. At the old marks the generator is already zero. The full upper usual restriction kernel is a quotient of this subspace: the WC kernel is $\ker N_g/(g-1)M_T$, and the relative point $\pi$-Kummer maps onto it, as in [the reverse Kummer diagram](R1084-the-reverse-kummer-map-and-the-invariant-usual-class.md). The nonzero class $\operatorname{res}_F X_{1,p}$ actually splits in every $D_i$ by the protected cyclic construction. Hence the relative usual kernel has order $p$ and is in the divisible subgroup. Further, $N_gM_T/p M_V$ injects in that one-dimensional subspace by $N_g P\mapsto(g-1)P$ in $\ker N_g/(g-1)\ker N_g$; the quotient is the just computed usual kernel. This proves $N_gM_{D_i}=p M_F$. For $M/U$ the two corresponding quantities are already calculated: its relative usual kernel is the divisible element $\langle\operatorname{res}_U X_{1,p^2}\rangle$ of order $p$, and $N_gM_M/pM_U$ has dimension $p-1$.

In each of these extensions $(g-1)$ on the full upstairs Sha factors through the zero Sha of $B_T$, so $g$ acts as the identity and $\operatorname{res}\operatorname{cor}=p$. Restriction maps the downstairs divisible group onto the upstairs divisible group: divide an upstairs divisible element by $p$ within that group and take its norm. Since the whole relative restriction kernel belongs to the divisible subgroup, restriction on the finite quotients is injective. The perfect Cassels--Tate pairing on the finite quotients of the elliptic curves identifies the adjoint with corestriction, which is consequently surjective. Corestriction on divisible groups is surjective as well, by $\operatorname{cor}\operatorname{res}=p$ downstairs. It follows that
$$             p S_{D_i}\simeq S_F\quad(1\le i\le p),
                    \qquad p S_M\simeq S_U .                    \tag{1}
$$
Here the isomorphisms are literal restriction onto $p$ times the upstairs finite quotient. All divisible coranks on these extensions agree. The original abelian isogeny decomposition and rational point-generation of all nontrivial original components imply that their common value is $d$.

## Counting the additional elementary blocks

For any one of these upper steps let $r_V=\operatorname{rank}E(V)$, $r_A=\operatorname{rank}_{\mathbf Z_p[\zeta_p]} B_T(V)$ and $d_0=\dim_k N_gM_T/pM_V$. Write $c=1$ for the dimension of its usual restriction kernel. Consider the actual isogeny
$$
 \phi:B_T\times E\longrightarrow \operatorname{Res}_{T/V} E,
                  \qquad (i,Q)\longmapsto i+\operatorname{diag}Q .
$$
Its kernel is $E[p]$ through $Q\mapsto(-\operatorname{diag}Q,Q)$. Its local Kummer image in $H^1(V_v,E[p])$ is exactly the ordinary Kummer of $N E(T_w)/p E(V_v)$ (with the complete product of local fields used at split places). Indeed a preimage of $P$ has second coordinate $Q$ with $pQ=NP$. At a totally ramified marked prime of good reduction the local norm image is $p E(V_v)$ on $p$-completions: the residue field is unchanged, reduction of the norm is $p$ times the reduction, and the formal group is uniquely $p$-divisible. All other good unramified norms are surjective, by the norm on the connected reduction and the successive formal traces; the study and fixed bad primes split. Thus the $\phi$ condition is strict at these ramified marks and usual elsewhere. Its dual is relaxed at these marks and usual elsewhere by local Tate duality. The elliptic coefficient pairing identifying the dual residual representation with $E[p]$ is the Weil pairing up to a nonzero scalar. The standard Poitou--Tate comparison through the self-dual usual condition gives
$$
 \dim\operatorname{Sel}_{\phi^\vee}-\dim\operatorname{Sel}_\phi
   =\delta=\sum_{\rm ramified\ marks}\dim_k E(V_v)/pE(V_v).
 \tag{2}
$$
Taking first the exact sequence from strict to usual and then its orthogonal sequence gives (2) without a global Euler characteristic correction.

The global point quotient for $\phi$ has dimension $d_0$. Its WC kernel on domain Sha has dimension $c$, since the relative variety has zero $p$-primary Sha. Thus $\dim\operatorname{Sel}_\phi=d_0+c$. For the dual map identify $B_T^\vee=(\operatorname{Res}E)/\operatorname{diag}E$ with $B_T$ via the actual coordinate difference $g-1$ (consistent orientation changes it by a unit). The two point coordinates of $\phi^\vee$ are $(g-1,N)$. Their total point cokernel has dimension $r_A+r_V-d_0$: the sublattice $\ker N\oplus M_V$ maps to $(g-1)\ker N\oplus pM_V$ of index $p^{r_A+r_V}$ in the target, and $M_T/(\ker N+M_V)$ has order $p^{d_0}$. The map has no kernel on completed point lattices since elliptic $p$-torsion vanishes. The cokernel is killed by $p$, as is also clear from the residual isogeny kernel. The dual WC kernel on Sha is therefore the kernel of ordinary corestriction, of dimension
$$ \dim_k\ker(\operatorname{cor}:\Sha_T\to\Sha_V)
           =2d_0+c+\delta-r_A-r_V . $$
This kernel is killed by $p$, by $\operatorname{res}\operatorname{cor}=p$. On divisible groups the norm kernel has dimension $d-c$ because the restriction is onto divisible groups with kernel of dimension $c$ and its composite with the norm is $p$. Exactness on the finite quotients, and their injective restriction, now give
$$           \dim_k S_T[p]=2d_0+2c+\delta-r_A-r_V-d .            \tag{3}
$$

Over $F$ every old mark has one prime, of local dimension two, and each of the two new split places has $p$ primes of local dimension one. Thus $\delta_F=2R+2p$. Over $U$ there are $p$ primes at each old mark and $p^2$ above each new split place, so $\delta_U=2pR+2p^2$. The preceding values $d_0=0,p-1$ yield
$$     \dim_k S_{D_i}[p]=2R-d,\qquad
             \dim_k S_M[p]=2p(R+1)-2-d .                       \tag{4}
$$

## The old diagonal and the exact Smith multisets

For the old $F/K$ step its faithful genus variety $A$ has $\Sha(A/K)[p^\infty]$ killed by $\pi$ and generated by the images of the three protected classes in $\operatorname{Sel}_\pi(A/K)$, as in the original two-block character theorem at its true full conductor. Under the inclusion $A\hookrightarrow\operatorname{Res}_{F/K}E$ the images in elliptic Sha are restrictions of the same two divisible $X_{i,p}$ and zero from the actual point $Z$. Consequently this map induces zero on finite Sha quotients. By functoriality and the perfect Cassels--Tate pairings modulo divisibles, the dual projection kills **all** elliptic $\Sha(E/F)[p^\infty]$ in the dual faithful variety: its target is finite, since $A^\vee\simeq A$ by the coordinate difference. In particular $(\sigma-1)\Sha(E/F)[p^\infty]=0$, and the ordinary corestriction is the only nonzero component on Sha of $\phi^\vee$. The exact old cyclic capitulation line lies in the divisible base group. The preceding duality argument thus gives $p S_F\simeq S_K$ as well.

For this old step $\operatorname{Sel}_\phi$ is exactly the strict group at all $R$ old marks. It equals the three-dimensional protected group there, since the protected members vanish at every mark and the strict group is contained in the transverse group already computed. Its dual has dimension $3+2R$ by (2). For the dual point cokernel, $d_0=0$ by the original exact point norm, $r_A=1$ and $r_K=3$, so its dimension is four. Hence the *full* norm kernel on Sha has dimension $2R-1$. Subtracting $d-1$ for its divisible part gives
$$                      \dim_k S_F[p]=2R-d .                     \tag{5}
$$
This step used the true finite faithful Sha and its zero image modulo divisibles; setting that faithful Sha equal to zero would change the argument.

Combining (1), (4) and (5), if $S_F$ has exponents $a_1,\ldots,a_k>0$ in its $p$-primary Smith decomposition, then $k=2R-d$ and **each** $S_{D_i}$ has exponents precisely $a_1+1,\ldots,a_k+1$. For $S_M$, increase by one every exponent of $S_U$ and append exactly $2p(R+1)-2-d-\dim_kS_U[p]$ exponents equal to one. This includes all $p$ distinct $D_i$ and the actual $U$ in the same compositum. In particular
$$
 \frac{|S_M|\,|S_F|^p}{|S_U|\,\prod_i|S_{D_i}|}
        =p^{(p-1)(d+2)} .
$$
The formula retains $d$ even though the displayed groups are finite quotients. A comparison using an isogeny formula stated with finite Sha everywhere would lose exactly the contribution from the divisible groups.
