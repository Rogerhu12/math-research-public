# Strict Selmer classes through every prescribed integral depth on the original plane

**已证明（原 bad-prime 假设下）。** 先固定精度 $B$，再选原两块域。该域 $U$ 上在全部旧标处严格为零的通常 $p^b$-Selmer 群，在每个 $1\le b\le B$ 都由原 Heegner 点的完整平移、两个轴的紧类与原负号点生成，系数格是自由的。

Keep $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, the two-block plane $G=\operatorname{Gal}(U/K)=\langle s,t\rangle\simeq C_p^2$, the two old blocks $R=R_0\sqcup R_1$, and the hypotheses of [the strict residual calculation](R1084-the-full-ordinary-selmer-subgroup-strict-at-every-original-mark-of-the-plane.md). Fix $B\ge1$ before choosing the auxiliary blocks. Put $k_b=\mathbf Z/p^b$ and
$$
 \mathcal S_b=\ker\left(\operatorname{Sel}_{p^b}(E/U)
        \longrightarrow\bigoplus_{w\mid R}H^1(U_w,E[p^b])\right).
$$
The underlying global cohomology is continuous. The place conditions at the study prime, at the bad primes and away from $R$ are the usual ones.

Let $v$ be the negative [whole original integrated point](R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md). Its translates generate $Q=\mathbf Z_p[G]v\simeq\mathbf Z_p[G]/\mathbf Z_p\mathcal N_G$ as a direct summand of the completed point group, with exact $\mathcal N_Gv=0$. Choose the original working depths to recover this point to the desired precision, with the one old-local place, three faithful-projection places and two final norm-correction places specified there. Arrange the compact axis zero rows below through at least $B+1$.

For an entirely upper-field check on these actual point rows, $\mathcal N_t v\in M_{C_0}$ is killed by $\mathcal N_s$. The latter kernel is exactly $\mathbf Z_p[s](s-1)v_0$. Indeed $(s-1)v_0$ is a point, its residual orbit has length $p-1$ because $(s-1)^{p-1}v_0=\mathcal N_s v_0=\operatorname{res}X_{1,p}\ne0$ in finite cohomology modulo $p$, and the rational norm kernel has dimension $p-1$ by the faithful multiplicity one. The residual unit minor gives saturation in the actual point lattice. Invariants in $M_U$ are the actual completed points in the fixed field because completion is flat on the finitely generated groups and there is no elliptic $p$-torsion. Hence the norm inclusion is integral. Similarly $\mathcal N_s v\in\mathbf Z_p[t](t-1)v_1$. At every $R_1$ place the first norm is strictly zero through $B+1$ by the $v_0$ freeze, and at every $R_0$ place the second is strictly zero through $B+1$ by the deep $v_1$ theorem. The full local inertia action over $U$ is trivial at that prescribed depth, as in the whole-point theorem, so the respective local norm is $p$ times the actual local Kummer of $v$ at that individual prime. On the constant tame two-coordinate cohomology the coefficient reduction is ordinary reduction. Thus $v$ and all its translates are strictly zero through $B$. This argument uses both finite coordinates of the genuine local class and the extra depth before division by $p$.

Take the positive compact generators $v_0,v_1$ on $C_0=U^{\langle t\rangle}$ and $C_1=U^{\langle s\rangle}$ and restrict them to $U$. They satisfy $\mathcal N_s v_0=\operatorname{res}X_1$ and $\mathcal N_t v_1=\operatorname{res}X_2$, with the fixed true unit normalizations. On their own inertia block the norm acts by the scalar $p$ on the full finite local group, since conjugation there fixes the two chosen local coordinates at the preliminary depth (the tame conjugation contribution of Frobenius is zero at that depth). The protected $X_i$ have zero localization one full coefficient place above $B$. Thus the compact classes have zero localization at depth $B$ there. On the opposite block $v_0$ has its original full freeze. For $v_1$, use the [integral early-row theorem](R1084-the-complete-earlier-local-rows-at-every-prescribed-finite-depth.md) with its margins. Its integral early-zero cyclic generator and the two protected constants give $p+2$ independent residual classes at the vertex finite at the early marks and transverse at the late marks. Their lifts are early-zero through $B$. The coefficient filtration bounds the length of that vertex by $B(p+2)$ (the local conditions are cartesian, with the transverse Frobenius literally zero at all the relevant levels). Those lifts attain the bound by global coefficient injectivity. The compact $v_1$ lies in the vertex by its own norm, with the one-place margin just described. Therefore the whole $v_1$ is early-zero through $B$ as well. The initial protected point $Z$ also has all rows zero through $B$. All these are the same choices as in the residual theorem. Only their original preliminary depth has been increased.

For $1\le b\le B$ choose a $\mathbf Z_p$-basis of $Q$, append $v_0,v_1,Z$, and take the finite Kummers and finite cohomology classes just described. Denote their span by $L_b\subset\mathcal S_b$. These $p^2+2$ elements give a basis of $\mathcal S_1$ at $b=1$. Since $E(U)[p^\infty]=0$, the global coefficient map
$$
 H^1(U,E[p])\longrightarrow H^1(U,E[p^b])
$$
is injective. The $p^{b-1}$ multiples of the lifts reduce to precisely this image of their residual basis. Any relation in $k_b^{p^2+2}$ has a nonzero socle multiple if it generates a nonzero submodule. There is no such relation. In particular $L_b\simeq k_b^{p^2+2}$.

For the upper bound filter by $0\to E[p^{b-1}]\hookrightarrow E[p^b]\xrightarrow{p^{b-1}}E[p]\to 0$. In the kernel of reduction, the preimage at level $b-1$ is unique globally. At every old $w$ the coefficient inclusion on $H^1$ is injective since all $E[p^b]$ are locally constant and the map on local invariants to $E[p]$ is onto. Thus the preimage is still strictly zero. At all other places an element at level $b-1$ mapping to a usual class has zero image in the local Weil–Châtelet group, because both coefficient maps to the geometric elliptic curve are the literal inclusions. So the entire kernel comes from $\mathcal S_{b-1}$, and reduction lands in $\mathcal S_1$. This gives
$$
 \operatorname{length}_{\mathbf Z_p}\mathcal S_b
       \le \operatorname{length}_{\mathbf Z_p}\mathcal S_{b-1}+p^2+2 .
$$
The lower bound from $L_b$ is equality. Consequently, as an equality in true cohomology and a direct sum of $k_b$-modules,
$$
 \mathcal S_b=(Q/p^b)\oplus k_b v_0\oplus k_b v_1\oplus k_b Z
                   \qquad(1\le b\le B).
$$
This does not assert that a single previously chosen finite plane has infinitely deep zero old rows. The range in the displayed formula concerns the one plane selected for the prescribed $B$.
