# Vanishing of the whole elliptic Selmer corestriction and integral descent on every mixed branch

**已证明。** 从任一混合域到其纯辅助父层，原椭圆曲线的模 $p$ 通常 Selmer 余限制恒为零，整紧 Selmer 格的余限制像恰为父层格的 $p$ 倍。父层的整个通常 $\Sha[p^\infty]$在每一条斜率上都忠实限制。若该斜率的忠实点分量非零，两域的最大可除通常子群经限制同构。

Use $E=E_{137}$ over $K=\mathbf Q(\sqrt{-7})$ and all choices of [the integral strong-inert lattice](R1082-the-integral-strong-inert-lattice-the-complete-mixed-norm-and-a-uniform-zero-budget.md). Let $1\le i\le a$, put $F=L_{i-1}$, and let $D=D_{i,c}$ for any nonzero slope $c$. Then $D/F$ is cyclic of degree $p$, with a generator denoted $h$. Write $V=E[p]$, $S_F=\varprojlim_b\operatorname{Sel}_{p^b}(E/F)$, and $M_F=E(F)\otimes\mathbf Z_p$, and similarly over $D$. There is no rational $p$-torsion in these abelian ring fields over $K$.

At each old marked prime the field $F/K$ splits completely. The extension $D/F$ is totally ramified of degree $p$ on every one of its branches: the old inertia projects to the order-$p$ top subgroup of $\operatorname{Gal}(D/K)$. At the unique prime over $t$, the lower and upper absolute ramification degrees relative to $K_t$ are $p^{i-1}$ and $p^i$, so this step is again totally ramified of degree $p$. At each displayed place $E$ has good reduction and residue characteristic different from $p$. Its local finite Kummer group modulo $p$ is the residue-point group modulo $p$, and a point norm reduces to $p$ times a residue point.

Consequently $g=\operatorname{cor}_{D/F} f$ for any $f\in\operatorname{Sel}_p(E/D)$ is usual everywhere and zero on every old branch and at $t$. The [whole old-strict result](R1082-the-only-usual-class-lost-from-each-pure-deep-layer-is-the-prescribed-class.md) says that imposing all the old zero conditions in the usual Selmer group of $F$ leaves exactly $k\operatorname{res}_F x$, for $k=\mathbf F_p$. For $F=K$ this is the old final-vertex statement. The finite value of $\operatorname{res}_F x$ at $t$ is nonzero since the residue field is unchanged. Hence
$$
 \operatorname{cor}_{D/F}\operatorname{Sel}_p(E/D)=0.
$$

The kernel of $S_F\to\operatorname{Sel}_p(E/F)$ is $pS_F$. Indeed, view finite levels inside the usual $p$-primary discrete Selmer group. There is no rational $p$-power torsion, so the coefficient inclusions are injective and the $p^b$-Selmer group is exactly the subgroup killed by $p^b$. A compatible sequence with first term zero can be divided by $p$ in the inverse limit by taking its $(b+1)$st entry at level $b$. This gives actual divisibility in the compact Selmer group. These compact groups are torsion-free. Restriction is injective by inflation–restriction with $E[p^b](D)=0$. Norms of restrictions show the reverse inclusion in
$$
 \operatorname{cor}_{D/F} S_D=pS_F .
$$
In particular every $v\in S_D$ has a unique decomposition $v=\operatorname{res}u+v_0$ with $\operatorname{cor}v_0=0$: take $u=(\operatorname{cor}v)/p$ in $S_F$. An invariant $v$ satisfies $pv=\operatorname{res}\operatorname{cor}v=p\operatorname{res}u$, so $S_D^{\langle h\rangle}=\operatorname{res}S_F$ integrally. This also makes the invariant summand saturated.

We next show
$$
 \ker\bigl(\Sha(E/F)[p^\infty]\longrightarrow\Sha(E/D)[p^\infty]\bigr)=0
$$
on every slope. Set $A'=\ker(N:\operatorname{Res}_{D/F}E\to E)$. Every class split in $D$ is killed by $p$ and is the boundary of a point $T'\in A'(F)$ in the exact sequence with quotient $h-1:\operatorname{Res}_{D/F}E\to A'$. Its boundary in $H^1(F,E)$ is the image of its $(h-1)$-Kummer class $b\in H^1(F,A'[h-1])=H^1(F,V)$, using the actual diagonal subgroup. If the Weil–Châtelet class is usual, $b$ is elliptic finite everywhere by the local Kummer exact sequence.

At each old branch and at $t$ this same $b$ has zero value on a Frobenius lift fixing the local ring extension. Here are the point coordinates. For a totally ramified degree-$p$ step of good reduction away from $p$, reduction identifies the local $p$-completed norm kernel with diagonal residues $T_v\in E(\mathbf F_v)[p]$. Indeed the inertia conjugates have the same reduction, the norm reduces to multiplication by $p$, and the uniquely $p$-divisible formal kernel makes reduction an isomorphism on $p$-primary point groups. One can lift $T_v$ as the unique unramified torsion point with that residue. In the split geometric label the array
$$
 (0,T_v,2T_v,\ldots,(p-1)T_v)
$$
has sum zero since $p$ is odd. Up to the orientation of the indexing it is a division of the diagonal point by $h-1$. The chosen Frobenius fixes each entry and fixes all labels. Thus the finite class $b$ vanishes at that whole place, since evaluation on Frobenius detects an unramified class. The argument requires no global stability of a chosen transverse space at the very top. We have put $b$ in the same simultaneous old-and-$t$ strict group shown above to be zero. This proves the asserted injection without a lower bound on the length of the visible Hall class.

Finally suppose the top faithful component has positive point rank, as holds in particular for every nonzero complete Hall branch. The restriction of scalars $\operatorname{Res}_{F/K}A'$ is precisely the top kernel of $\operatorname{Res}_{D/K}E\to\operatorname{Res}_{F/K}E$. Its actual rank-one point lattice and vanishing whole $p$-primary $\Sha$ are proved in the integral strong-inert result. By Shapiro, $S_p(A'/F)=A'(F)\otimes\mathbf Z_p$. Over $\mathbf Q_p$, the decomposition by the idempotents for $\operatorname{Gal}(D/F)$ identifies the kernel of compact corestriction with this faithful point space. The completed point lattice $M_D$ is saturated in $S_D$, because their quotient $T_p\Sha(E/D)$ is torsion-free. Hence the integral kernel of corestriction is exactly $J_c=A'(F)\otimes\mathbf Z_p$. Since the invariant part of $M_D$ is $M_F$ (flat completion commutes with the finite invariant equations), we obtain
$$
 S_D=\operatorname{res}S_F\oplus J_c,\qquad
 M_D=\operatorname{res}M_F\oplus J_c.
$$
Restriction is an isomorphism on the two Tate modules of usual $\Sha$ and therefore on the divisible subgroups themselves, by the natural identification $T_p\Sha\otimes\mathbf Q_p/\mathbf Z_p=\Sha[p^\infty]_{\rm div}$. For a prescribed divisible base class this describes its persistence on the mixed branch; it does not assert its vanishing over the original curve.
