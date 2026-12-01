# The entire relative Weil–Châtelet kernel on the specified split pencil

**已证明。** 固定同一条真实分裂短圆 $L$。对原曲线任一指定非零通常类，取与它对应的惯性最终域 $C$。则从 $K$ 到 $CL$ 的整个 $p$ 初 Weil–Châtelet 限制核，恰为单独到 $C$ 与 $L$ 两个限制核的和，所有元素均为原通常类。若两个域杀掉独立的通常类，则每个图的原点范数恰为 $pE(K)_p$。在另一方向，从 $CL$ 到 $L$ 的整个点范数由旧惯素数的完整分裂纤维上的局部范数检测。

Use $E,K,C,L,D=CL,M,J,d,s,t$ from [the prescribed split circle and all its whole norms](R1082-the-original-mordell-weil-norm-line-on-every-graph-of-a-short-split-circle.md). Retain the same genuine short inert initial mark and split prime; private old conductors can vary with the prescribed class $\xi$. Let $M_0=E(K)_p$, $M_L=E(L)_p$, $M_D=E(D)_p$. Thus $\ker(N_t:M_L\to M_0)=\mathcal O T_L$. Let $x=\kappa_{z_s}T_C$ represent the prescribed nonzero $\xi$, and $y=\kappa_{z_t}T_L$. Define $K_C,K_L,K_D$ to be the full $p$-primary kernels of restriction in $H^1(K,E)$ to $C,L,D$ respectively. $K_C=k\xi$: cyclic cohomology is a quotient of $\mathcal O T_C/z_s\mathcal O T_C$, and contains $\xi$. The same argument for $L$ gives $K_L=0$ if $y$ is a point and $K_L=k\operatorname{im}(y)$ otherwise. In the latter case $M_L=M_0\oplus\mathcal O T_L$.

If $K_L=K_C$, normalize $y$ to have image $\xi$ and take $x=y+\kappa_p(P)$ with $P$ nonzero in $M_0/p$ as proved in the whole-norm construction. If $K_L\ne K_C$, choose any admissible original strict representative $x$ in the final-vertex construction. In every case the actual point module $M=\ker N_s$ satisfies (2) of the whole-norm result. In particular its reduction $M/z_sM$ is a uniserial $k[t]$-module, with socle the class of $T_C$.

## All classes in the restriction kernel

We claim
$$
                         K_D=K_C+K_L.
 \tag{1}
$$
Inflation–restriction identifies $K_D$ with $H^1(G,M_D)$, $G=\langle s,t\rangle$, and gives an exact sequence
$$
 0\longrightarrow K_L\longrightarrow K_D
 \longrightarrow H^1(\langle s\rangle,M_D)^{\langle t\rangle}.
$$
The last module is the invariant subspace of $M/(s-1)M_D$; this quotient of $M/z_sM$ is uniserial. Thus its dimension over $k$ is at most one. If $K_L$ and $K_C$ are distinct, the lower bound supplied by $K_C+K_L$ realizes the whole order bound, including when $K_L=0$. This proves (1) in these cases, and does not assume that an extension of elementary groups is elementary.

Suppose $K_L=K_C$. The integral gluing is $M_D=M+M_L+\mathbf Z_p Q$ with
$$
         Q=T_C/z_s-T_L/z_t-P/p,\qquad P\notin pM_0 .
$$
For any cocycle $f:G\to M_D$ write $B=f(s)\in M$, $V=f(t)\in\ker N_t$. Write $V=M_1+V_L+bQ$. The rational projection of $N_tV$ onto $M_0\otimes\mathbf Q_p$ belongs to $-bP+pM_0$, since $t$ keeps the old faithful component inside $M$, and $M_L=M_0\oplus\mathcal O T_L$. Therefore $p\mid b$, so $V\in M+M_L$. The equality $st=ts$ gives
$$
                (t-1)B=(s-1)V\in z_sM .
$$
Hence the residue of $B$ is in $kT_C$, the socle of $M/z_sM$. Since $(s-1)Q=s^{1/2}T_C$, this line is killed in $M/(s-1)M_D$. The cocycle comes from $K_L$. This proves (1), including the case $J=\varnothing$.

There is also an integral norm conclusion in the newly included case of two independent lines. The socle of $\kappa_{z_s}(M/z_sM)$ is $\mathrm{res}_Lx$, whose Weil–Châtelet image is then nonzero. Its intersection with the point Kummer subspace over $L$ is therefore zero. The integral gluing rule gives $M_D=M\oplus M_L$ and $N_sM_D=pM_L$. Since $N_tM_L=pM_0$, every graph $C_a$ satisfies
$$
 N_{D/C_a}M_D=z_s^d\ker(N_{C_a/K})_p\oplus pM_0 .
$$
Together with the previous whole-norm result this covers every prescribed original $\xi$ for each specified pure short $L$. In particular $K_D$ has exponent $p$, and the entire $p$-primary kernel belongs to the usual Tate–Shafarevich group over $K$.

## Detecting the reverse whole norm at the old places

Write $n$ for the conductor of $C$ and $n_-$ for its original inert marks. Each such $v$ splits completely in $L$, since the Artin symbol of the principal rational ideal $(v)$ in the ring class group of $L$ is trivial. The extension at $v$ in $C/K$ is totally ramified of degree $p$ and the curve has good reduction at $v\nmid p$. The norm on the $p$-completed local points has image $pE(K_v)_p$: it is multiplication by $p$ on the reduction over the unchanged residue field, the kernel of reduction has trivial $p$-completion, and the norm always contains multiplication by $p$. Thus the full split fibers define a $k[\langle t\rangle]$-linear localization
$$
 \mathcal L:M_L/pM_L\longrightarrow
       \bigoplus_{v\mid n_-}\bigoplus_{w\mid v} E(K_v)_p/p.
$$
The embedding $M_0/p\to M_L/p$ is injective by absence of $E[p](L)$. On $M_0/p$, $\mathcal L$ is injective: a point class strict at every old inert mark belongs to the final transverse Selmer group $kx$, while $\operatorname{im}(x)=\xi\ne0$ in Weil–Châtelet. The regular marks, if present, have zero local group; at every other place an original point is finite.

If $K_L=0$, the completed decomposition is $M_L=\mathbf Z_p[\langle t\rangle]R_L\oplus M_0'$ with $N_tR_L=-P_y$, $z_tR_L=T_L$, and $M_0=\mathbf Z_pP_y\oplus M_0'$. Indeed those generators give the full faithful kernel, surject onto $N_tM_L=pM_0+\mathbf Z_p P_y$, and have zero rational intersection with $M_0'$. Consequently the invariants of $M_L/p$ are precisely $M_0/p$. Injectivity on invariants implies injectivity everywhere, because any nonzero module over $k[\langle t\rangle]$ has nonzero invariants. The whole-norm computation gives $N_sM_D=pM_L$ in this case.

If $K_L\ne0$ use $M_L=M_0\oplus\mathcal O T_L$. On the faithful summand modulo $p$ the unique socle is generated by $(p/z_t)T_L$; its localization agrees with that of $y$ on all the split old fibers. When $K_L=K_C$, this equals $-\mathcal L(P)$ since $x=y+\kappa_p(P)$ is old-strict. It is nonzero by injectivity on $M_0/p$ and the choice of $P$. The faithful summand thus maps injectively. Its image meets the image of $M_0/p$ in exactly the common socle line: the latter image consists of invariant arrays, and the former has invariant dimension one. The entire localization kernel is consequently $k(P+(p/z_t)T_L)$, exactly the known whole norm modulo $p$.

When $K_C,K_L$ are independent, $y$ cannot be strict at all old marks, since the final strict usual group is contained in $kx$. Thus the faithful summand maps injectively again. If its socle lay in the image of $M_0/p$, then $y-\kappa_p(P')$ would be strict at all old marks for some $P'\in M_0/p$. It would belong to $kx$, which on passage to Weil–Châtelet contradicts the independence of the two lines. Hence the images have zero intersection and $\mathcal L$ is injective. This gives $N_sM_D=pM_L$ as above. In all cases
$$
   N_{D/L}M_D/pM_L=\ker\mathcal L .
$$
This detects the complete reverse norm by actual local conditions on the prescribed old fibers. The other maps $D/C_a$ are locally norm-surjective on $p$-completions: the old inert places split, the new ramified split prime has zero residual local group, and unramified good and fixed bad places have the norm property on $p$-completions used in the regular-circle construction. Thus the global norm indices in the graph direction and the old-fiber detection in the pure direction concern different arithmetic maps in this very same field diagram.