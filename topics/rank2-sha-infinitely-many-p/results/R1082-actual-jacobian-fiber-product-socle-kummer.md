# The integral negative Mordell line of the localized Jacobian and the socle class of the CM divisor

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条在同一原J的真实整格与通常各处Kummer条件内定位原CM除子，保留局部H⁰连接类以及正号未知Sha余秩。首Kummer的待证非零被精确定位到子模；没有把它当成已付结论。

Use the proper $J=J_0(Np^2)$ at the good-Hecke residual system from the eight-dimensional full-spectrum theorem, G1--G4 and H1--H3. Work up to the integral $p$-adic projectors; all lattices and local conditions in this proof are direct summands of those of the indicated actual abelian varieties. The two endpoint old factors have a unimodular pairing at $p$. Their orthogonal complement inside $T_pJ_{\mathfrak m}$ is a rank-four lattice $L$. Write $T_0=T_pE$ and $T_1=T_\lambda A_g$. We use the residual identification furnished by the common quotient of G3 and write $W$ for that identified module.

**J1. The lattice.** Under $(b_1,v)=(q_0\delta_{1,*},J\to A_g)$, $L$ is exactly
$$
              T_0\times_W T_1
    =\{(x_0,x_1)\in T_0\oplus T_1:\bar x_0=\bar x_1\}.
    \tag{J1}
$$
Indeed the map is an isomorphism rationally. The saturated middle old sublattice and complementary new sublattice map onto $pT_0$ and $pT_1$ respectively by (G1) and (G3). The remaining quotient has order $p^2$ and maps isomorphically onto each residual component. This proves (J1) integrally. Put $R=\mathbb Z_p\times_{\mathbb F_p}\mathbb Z_p$, and write $\varepsilon=(0,p)$, so $R=\mathbb Z_p[\varepsilon]/(\varepsilon^2-p\varepsilon)$. We can equally twist (J1) by $\chi_{-7}$ over $\mathbb Q$. In the following assertions the negative line denotes this twist. Over $k=\mathbb Q(\sqrt{-7})$ the same statement uses the genuine eigensplitting by $(1\pm c)/2$.

**J2. Local and global finite conditions.** For each finite place $v$ and abelian variety $A$, the local Kummer exact sequence identifies the image of $A(K_v)^\wedge_p$ in $H^1(K_v,T_pA)$ as a saturated subgroup: the quotient is the Tate module $T_p H^1(K_v,A)$, and multiplication by $p$ is injective on a Tate module. Its rational span is the usual rational Kummer condition. It follows that its full inverse image in $H^1(K_v,T_pA)$ is precisely the integral Kummer group, including its local torsion classes. At $v\nmid p$ the rational Kummer group is zero and this inverse image is all the local torsion. At $v\mid p$ one uses the rational local Mordell subspace with this same saturated inverse image. At archimedean places the positive-degree local $p$-cohomology is zero since $p$ is odd. These statements commute with integral Hecke product idempotents. The rational isogeny in J1 identifies the rational Kummer conditions via the two true maps of abelian varieties, so on $H^1(K_v,L)$ the actual integral condition is the full inverse image of the product of the two integral conditions. In particular the possibly nonzero connecting classes from $H^0(K_v,W)$ are included: they are in the kernel of the map to the product and vanish rationally. This argument asserts no such inverse-image equality for arbitrary finite-level local Kummer quotients.

For $K=\mathbb Q$ or $k$, in either twist, $H^0(K,W)=0$, already at a place above the varying prime $p$ by the nontrivial supersingular inertia characters (and $p$ splits in $k$). The exact coefficient sequence $0\to L\to T_0\oplus T_1\to W\to0$ on the common $G_{K,S}$ therefore gives injection on $H^1$, with image the pairs whose reductions are equal in $H^1(K,W)$. By the preceding local verification the same statement, with usual compact groups on both components, holds for the Selmer group of $L$.

In the negative component the two compact groups are actual Mordell $\mathbb Z_p$-lines, each surjecting to the previously identified one-dimensional usual residual Selmer group. On each side this is Kummer for the Mordell generator and the proved zero $\lambda$-primary Sha. The points $Q_\chi$ of H2 and $\chi(\mathfrak p)Q_0$ give a pair of matched primitive generators. It follows from the integral equality condition above that
$$
            \operatorname{Sel}(L)^-=R e,\qquad
          e=(\chi(\mathfrak p)Q_0,Q_\chi).
    \tag{J2}
$$
The finite Mordell torsion makes no difference at these primes. In the positive component $\operatorname{Sel}(T_1)=0$ by the companion rank-zero theorem. The kernel of reduction on the compact old group is $p\operatorname{Sel}(T_0)$: the kernel on global $H^1$ is $pH^1$, and the integral local conditions are saturated as proved above. Hence the positive compact group of $L$ is $(p\operatorname{Sel}(T_0),0)$. It retains every as yet unknown old positive corank.

**J3. The actual first Kummer class.** Let $D_p=[x_{-7}]-[\infty]\in J(k)$. The $p$-completion of each of its three old images is zero by G4, so its integral Hecke projection belongs to $L$ and is the pair $(0,P)$ of J1. The two endpoint summands have zero component since their Gram is unimodular. Using $P=t_pQ_\chi$, this class in J2 is
$$
             D_{p,\mathfrak m}
                =\varepsilon(t_p/p)e .
    \tag{J3}
$$
In particular, for every $a\ge0$ it is in $p^a\operatorname{Sel}(L)^-$ precisely when $v_\lambda(t_p)\ge a+1$. This is equally divisibility in the actual completed Mordell group of the localized Jacobian: both rank-one factors have zero Tate module of Sha in the negative sign, and an isogeny preserves vanishing of the rational Tate module. Alternatively the saturated global Mordell subgroup of compact Selmer has torsion-free quotient $T_p\Sha$, and the rational negative spaces agree. All projections here are on $p$-completed groups.

The reduction $L/pL$ has a submodule $W_{\rm sub}$ given by $\varepsilon L/p\varepsilon L$, isomorphic to $W$, and quotient $W$. In particular $p\varepsilon L=\varepsilon L\cap pL$ in the chosen free $R$-lattice (choose matched $\mathbb Z_p$-bases of $T_0,T_1$). The inclusion $W_{\rm sub}\to L/pL$ injects on global $H^1$ by the just-proved quotient $H^0=0$. Consequently the actual first Kummer class of the Heegner divisor in $H^1(k,L/pL)$ is the image of
$$
       \overline{t_p/p}\,\kappa_W(\chi(\mathfrak p)Q_0).
    \tag{J4}
$$
In (J4) the fixed old point is viewed through the negative twist and the common residual identification. Its residual class is nonzero, while the projection of the CM divisor to the quotient $W$ is always zero. By I4--I6 the original bad hypothesis forces this *submodule* class to vanish. Nonvanishing for infinitely many remaining $p$ would exclude the bad hypothesis for those primes. The argument supplies the integral lattice, the exact scalar and the true Kummer target; an upper bound on the order of $t_p$ is still required.

Sources: the [proper-Jacobian spectrum](R1082-full-localized-proper-jacobian-spectrum.md), the [actual middle congruence G1--G4](R1082-proper-jacobian-exact-middle-congruence.md), the [genus comparison H1--H3](R1082-primitive-genus-heegner-comparison.md), and the [original CW index-square identity I1--I6](R1082-original-cw-heegner-index-square.md). The local lattice assertion uses the multiplication-by-$p^r$ Kummer exact sequence and the inverse limit; the finite restriction kernels are Mittag--Leffler.
