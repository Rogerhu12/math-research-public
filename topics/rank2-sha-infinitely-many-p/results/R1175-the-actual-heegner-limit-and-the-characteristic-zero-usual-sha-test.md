# R1175 — 真环类 Heegner 逆极限在固定 CM 曲线的一条双严格通常 Selmer 线上的特征零测试

沿用 [R1174 两惰素下降](R1174-two-inert-primes-and-the-prescribed-cm-heegner-descent.md)、[R1172 指定 Miller 范数](R1172-the-prescribed-heegner-component-as-a-miller-norm.md) 及 [R1168 真实点](R1168-fixed-curve-heegner-points-and-faithful-residual-support.md)的固定 $E=E_{137}$、$K=\mathbf Q(i)$、$T_1=T_\pi E,\ T_2=T_{\bar\pi}E$、$a,b$ 和充分大良好分裂 $p$。此处以完整 $p$-进特征 $\rho=\psi_\pi/\psi_{\bar\pi}$ 取代其有限 Teichmüller 部分，故 $T_2\otimes\rho=T_1$ 是**同一固定曲线**的整 Tate 线。定义一个实际整体类 $Z_p\in H^1(K,T_1)$，使得
$$
 \begin{gathered}
 \operatorname{loc}_{\pi} Z_p= \operatorname{loc}_{\bar\pi} Z_p=0,\qquad
 Z_p\bmod p \ =\ (p-1)u_p^{-1}\,c_P,\\
 Z_p\ne0\ \Longrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty .
 \end{gathered}                                                     \tag{1}
$$
这里 $u_p$ 是 $X^2-a_p(E)X+p$ 的普通单位根，$c_P$ 是先作 $e_{\bar\chi^{-1}}e_{\bar\pi}$ 的真正 Heegner 点的扭转 Kummer 类，按给定 $\rho$ 格的基作识别；若沿用相反互反规范则相应交换两个基。结论允许 $Z_p$ 非零而模 $p$ 为零；这种情形所得是通常初级群有限。没有证明 $Z_p\ne0$ 在无穷多个 $p$ 发生。

## 1. 整类的实际构造

写 $H_j=H_{2p^j}$（$j\ge1$），$H_0=H_2=K$。选同一固定 adelic 参数化、旧 torus 迹、及有向 $p$-邻树的相容 CM 点 $P_j\in E(H_j)$，使 $P_1=P$。可一开始以旧紧子平均映射；用固定 Hodge 度一类清分母给 Hecke 特征映射。也可先在 $H_j$ 共同的非平凡 tame 分量作整 $p'$ 幂等投影，消去可能的常点。对 $j\ge1$，全部 $p$ 个子边与唯一父边构成 $T_p$，因此
$$
 \operatorname{Tr}_{H_{j+1}/H_j}P_{j+1}=a_p(E)P_j-P_{j-1}.
$$
这是 split torus 距离 $j\ge1$ 的树形状，只有父层 $j=0$ 本身有两条水平边；本文不需要 $H_1/H_0$ 的同一公式。定义
$$
 X_j=u_p^{-j}(P_j-u_p^{-1}P_{j-1})\in E(H_j)\otimes\mathbf Z_p .
$$
因 $a_p(E)-p/u_p=u_p$，这些点在 $j\ge1$ 严格迹相容。

对 $M\ge1$，$\rho\bmod p^M$ 在 $H_j$ 上平凡，只须 $j\ge M$。在旧二处 $\psi_\pi/\psi_{\bar\pi}$ 的单位有限部分是模二的二次号，在有理中心平凡，在 $p$ 的主单位按比取值；这直接给所述环类因子分解。把 $e_{\bar\pi} X_j\bmod p^M$ 的点 Kummer 类乘此有限模扭转的平凡基，从 $H_j$ corestrict 到 $K$。得
$$
  Z_{p,M}\in H^1(K,T_2\otimes\rho/p^M).
$$
corestriction 的投影公式与 $X_j$ 的迹相容说明不依所用 $j\ge M$，也在 $M$ 间兼容。所得逆极限给 $Z_p\in H^1(K,T_1)$；有限模的全局不变元为零，故没有 $\lim^1 H^0$ 项。$M=1$ 时可用 $j=1$；$P_0$ 的非平凡 tame 投影为零，$H_1/K$ 有 $p-1$ 个元素，得到 (1) 的剩余恒等式。

在 $\pi$，$T_2$ 是普通 étale 线；所有 $H_j/H_1$ 及其后辅助纯 $p$ 部分的剩余次数均为 $p$ 次幂，非异常的原 étale 特征无不变元，而 formal 点群全属另一个 CM 槽。故 $e_{\bar\pi}X_j$ 在这里的 Kummer 类为零，twist 与 corestriction 给 $\operatorname{loc}_\pi Z_p=0$。远离 $p$ 为 usual 未分歧条件，固定加性处余同调为零。在 $\bar\pi$ 暂保留满条件。选一个固定非挠 $Q\in E(\mathbf Q)$，在其 $K$-Kummer 类取 $V_2=T_2\otimes\mathbf Q_p$ 坐标，$\bar\pi$ 为其 formal 处，局部点的有理形式对数非零：乘某个整数入 formal 盘，核仅挠点，另一 étale 坐标有理点群为零。故其局部类张成一维 $H^1(K_{\bar\pi},V_2)$。Tate 对偶的另一边是 $H^1(K_{\bar\pi},V_1)$；在 $\pi$ 处前一段的 $Z_p$ 为零，所有其余处条件互正交。全局互反即迫 $Z_p$ 在 $\bar\pi$ 的有理局部化亦为零。$H^1(K_{\bar\pi},T_1)$ 无 $p$ 挠，因为 $H^0(K_{\bar\pi},T_1/p)=0$，遂有整零。

## 2. 任意整深度的两辅助素数

给定 $M$，只取惰性好素数 $q$ 使 $v_p(q+1)=M$。在水平 $H_j$ 的 $m=q,r,qr$ 辅助环类域，先取各 $C_{q+1}$ 的素于 $p$ 部分迹，留下 $C_{p^M}$ 商，记点 $P_j(m)$。所有算子在不同素处交换，故按上一节同一单位根有
$X_j(m)=u_p^{-j}(P_j(m)-u_p^{-1}P_{j-1}(m))$。
对 $q\mid m$ 满足
$$
 N_q X_j(m)=0,\qquad
 \widetilde X_j(m)=\frac{q+1}{p^M}\operatorname{Fr}_q\widetilde X_j(m/q).
$$
这是两惰素稿 (4) 的同一树、同一旧测试及同一 supersingular Frobenius；$K$ 中惰有理主理想 $(q)$ 在整条 $p$ 射线及余下 ring class 域完全分裂。辅助扩张与 $H_j$ 上均没有 $E[p]$-点，可由 $H_1$ 上剩余非平凡标量群经纯 $p$-扩张保持不变得到。

用 $D_q=\sum_{h=0}^{p^M-1}h\sigma_q^h$ 得
$(\sigma_q-1)D_q=p^M-N_q$。$D_m X_j(m)$ 是 $p$-进完成中的点，取模 $p^M$ 即实际 $E(H_j(m))/p^M$ 中的点。其 Kummer 类唯一降到 $H_j$。两个 CM 坐标皆乘 $\rho\bmod p^M$，再 corestrict 到 $K$（固定用任一 $j\ge M$），得全局类
$$
 k_{m,M}^1\in H^1(K,T_1\rho/p^M),\qquad
 k_{m,M}^2\in H^1(K,T_2\rho/p^M).
$$
其在 $m$ 外只取原槽 formal 满、étale 零的局部条件；在固定坏处同原 tame 惯性计算。此处用于 étale 下降的局部模 $p^M$ 不变元由其模 $p$ 已无不变元得零。固定 $m=1$ 时 $k_{1,M}^2=Z_{p,M}$。

在 $q\mid m$，仍有两条交叉公式
$$
 \partial_q k_{m,M}^1=\operatorname{Fr}_q \alpha_q k_{m/q,M}^2,\qquad
 \partial_q k_{m,M}^2=\operatorname{Fr}_q \alpha_q k_{m/q,M}^1          \tag{2}
$$
至多差两个整单位基选择。验证和模 $p$ 稿完全一样，若用模 $p^M$ 的实际整数点代表，先把 $u_p^{-1}$ 与其幂提升为精度任意高的整数，对应 cocycle/lift 的所需等式再作 $\mathbf Z_p$-线性延拓；也可对 $P_j(m),P_{j-1}(m)$ 各作点层的 $p^M$ 计算后组合。若 $p^M R=D_mP_j(m)$，惯性生成元的下降 cocycle 约化即 $-D_{m/q}\widetilde P_j(m)$；$q^2$ Frobenius 作用为 $[-q]$，底层有限值是 $-((q+1)/p^M)D_{m/q}\widetilde P_j(m/q)$。故公式中已保留 $q+1$ 的真实倍数。最后 corestrict 在这个完全分裂的素理想只是各个上方素位求和；按同一 toric 标记，$\rho(\sigma)$ 的有限 $\mathbf Z/p^M$ 标量与 $q$-Frobenius 对真实约化点的作用交换，(2) 保持。

## 3. 不依 $M$ 的 Chebotarev 饱和

记 $L_\infty=K(E[p^\infty])$，$\Delta=(\mu_{p-1})^2$ 是分裂 CM 像的 Teichmüller 子群。两个 split 惯性群分别给完整单边 $\mathbf Z_p^\times$，所以 $\operatorname{Gal}(L_\infty/K)=(\mathbf Z_p^\times)^2$。本文的四种一维特征 $T_1\rho,T_2\rho$ 与各自 Tate 对偶在 $\Delta$ 上属于两惰素稿的互异四型；尤其每个都有标量 $s-1$ 可逆的群元。Sah 的中心元论证（对 $1$-cocycle 比较 $xs=sx$）给这些特征在 $\operatorname{Gal}(L_\infty/K)$ 的 $H^1=0$，整、模 $p^M$、有理版本皆同；限制到 $G_{L_\infty}$ 单射，成为普通同态。

对于同一个固定 Tate 特征的两个在 $H^1(K,V)$ 有理独立的整类 $z,w$，其在 $G_{L_\infty}$ 上的联合像是 $\mathbf Z_p^2$ 的紧闭、秩二子群，故含 $p^C\mathbf Z_p^2$ 某个固定 $C$。这是使用**同两个固定全局类**所得对全部 $M$ 的界。不同 tame 特征类在任意有限层可由 $\Delta$ 的整幂等元独立分开；例如将全体限制及共轭的联合平移像作为 $\Delta$-稳定 $\mathbf Z_p$ 或 $\mathbf Z/p^M$ 子模即可。在不同方向交换的共轭两系中，惰有理 Frobenius 取一个复共轭提升，其平方在各系与共轭系的联合平移模走遍自固定对角，投到每一单侧为满。这个结论在 $p^M$ 阶亦成立，因 $2$ 为单位，且两侧特征不同。

为同时要求 $v_p(q+1)=M$，在 $L_{M+1}=K(E[p^{M+1}])$ 先指定 $g_0=(1,1-p^M)c$，其中 $c$ 是交换两 CM 坐标的复共轭；其行列式为 $-1+p^M\bmod p^{M+1}$，平方在 $L_M$ 为一。对 cocycle 平移而言不必把 $g_0$ 误当在 $L_{M+1}$ 的真对合。具体构造为：先取 $h\in G_K$ 映到 $G_{L_M/K}$ 的恒等而在 $L_{M+1}$ 的指定近恒等元。在 $G_{L_M}$ 上所有模 $p^M$ cocycle 都是同态；其联合像连同 $L_{M+1}/L_M$ 坐标对 $\Delta$ 稳定，后者为平凡型、前者全非平凡型。以平凡幂等元保留 $h$ 的 $L_{M+1}$ 值并清零全部所用平移坐标，故可取 $hc$ 为起始 Frobenius 提升，其平方平移为零。用 $G_{L_\infty}$ 中的平移修正，平方变化为 $v+c v$，满足上述逐侧及饱和要求。仅须最终在有限多个模 $p^M$ 类和 $L_{M+1}$ 截出的有限 Galois 扩张上用 Chebotarev 即可；没有在无穷扩张指定单个 Frobenius。这个构造同样可用于在已选 $q$ 分歧的 $k_{q,M}^1$，避开有限分歧素数即可。

## 4. 特征零下降及通常维数

现在假设 $Z_p\ne0$。设 $S_{\rm tr}(V_1)$ 只在 $\pi$ 取零、在 $\bar\pi$ 取满，外取通常条件；其共轭 $S_{\rm tr}^c(V_2)$ 是对应的正交局部条件。若在后者存在与 $Z_p^c$ 有理独立的 $y$，缩放使 $y$ 为整类，且在严格处的整局部像为零（此处 $H^1(T)$ 无挠）。令 $w=y^c$，选上节联合饱和常数 $C$ 使 $Z_p,w$ 的像含 $p^C\mathbf Z_p^2$。取 $M>2C+2$。选择惰性 $q$ 使 $\alpha_q Z_p\bmod p^M$ 恰有赋值 $C$，$\alpha_q y=0\bmod p^M$。由 (2)，$\partial_q k_{q,M}^1$ 赋值恰 $C$。特别是这个**随 $M,q$ 改变**的类在 $G_{L_\infty}$ 上的平移像含一个赋值至多 $C$ 的元素：可直接取 $q$ 的惯性，因为 $L_\infty/K$ 在该良好非 $p$ 处未分歧。这里不对它滥用固定类的格指数。

再选惰性 $r\ne q$，使得 $\alpha_r k_{q,M}^1$ 有赋值至多 $C$，并使 $\alpha_r y$ 有赋值至多 $C$。这是上一节不同 $\Delta$ 分量分离的两个可同时选择的值。于是 $\partial_r k_{qr,M}^2$ 赋值至多 $C$。用 $k_{qr,M}^2$ 与 $y\bmod p^M$ 作全局 Tate 配对。$q$ 处 $y$ 为零，$qr$ 外所取条件互正交。在 $r$ 二者分别有非零的奇异与有限读数，其局部完美配对为一个单位乘两读数的积，赋值至多 $2C<M$，故非零，违反全局互反。因此 $S_{\rm tr}^c(V_2)=\mathbf Q_p Z_p^c$，共轭得 $S_{\rm tr}(V_1)=\mathbf Q_p Z_p$。

用第 1 节固定对偶非挠点的互反论证，对 $S_{\rm tr}(V_1)$ 的**每个**类得 $\bar\pi$ 处严格零。另一方面原 usual $\mathrm{Sel}(K,V_1)$ 在 $\pi$ 为满、在 $\bar\pi$ 为零；其 $\pi$ 局部化满射到一维 $H^1(K_\pi,V_1)$，因为固定有理非挠点在该 formal 处的有理类非零。其核正是前述双严格群。因此 $\dim_{\mathbf Q_p}\mathrm{Sel}(K,V_1)=1+\dim S_{\rm tr}(V_1)=2$。Shapiro 及 $V_pE/\mathbf Q=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}V_1$ 给原 $\mathbf Q$ 上通常 Selmer 维数等于二。由 $E/\mathbf Q$ 通常 Mordell–Weil 秩恰二，得 (1)。

即使当前真实 tame 及充分深的野权二 Heegner 投影本身在特征零皆非零，那些也只是同一 Iwasawa 对象在别的角色的取值；这里需要的是 $Z_p$ 自身。原 rank 二仅保证双严格空间至少一维，没有迫使所构造元素填满该线。
