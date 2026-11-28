# R1252：原二挠交比的全局 Artin 专化及相对三次 Kummer 约束

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 给定附原非分裂 Cartan 正规化子标记的 $E/\mathbf Q$，令 $L=\mathbf Q(E[2])$。R1250 的全体二核交比在 $FL$ 的每个非 $p$ 素位的估值都是 $p$ 倍，包括 $L$ 自身的分歧素位。若 $L$ 在 $p$ 未分歧，非平凡原角色的交比在 $p$ 上的估值也都是 $p$ 倍。若三个非零二挠点共轭，选其中单点的三次定义域 $H$，这一完整标准系数专化等价于 $FH/F$ 的一个相对范数零 Kummer 类。对每个非平凡原角色，相对 ordinary unit 部分的维数在复三次情形为一、全实三次情形为二，而半局部目标维数恒为二。实际相对 $p$ 类群与单位的模 $p$ 局部像随 $H$ 变化。

## 1. 原同一有理点及全部非 p 素位

固定 $p>37$，$F=\mathbf Q(\zeta_p)^+$，$m=(p-1)/2$，$\Delta=\operatorname{Gal}(F/\mathbf Q)$，并取 R1070 的实际非平凡角色 $\chi=\omega^R$、单位 $\kappa_\chi$ 与同一 $M=M_{c,\chi}$。设 $x$ 为完整 $X=X_{\rm ns}^+(p)$ 上来自实际 $E/\mathbf Q$ 的带标记非 cusp 有理点。置
$$
 K=FL,\qquad G=\operatorname{Gal}(L/\mathbf Q)\subseteq S_3.
$$
对 $\mathcal J=E[2]\setminus\{O\}$ 中每个 $Q_j$，$q_j:E\to E_j$ 定义在 $\mathbf Q(Q_j)$，它在 $p$ 挠上是同构，运输 $x$ 的标记给同一原模曲线的 $\mathbf Q(Q_j)$ 点 $x_j$。三商的 Weil 根统一为原根的平方；若用该根重写 $M$，三处同作这一个圆分自同构，下文不将它逐支改变。记 $M_j=M(x_j)$；在共有扩域上的实际 Kummer 类由 R1250 给
$$
  2([M_j]-[M_k])=-\kappa_\chi[U_{jk}(x)] .                   \tag{AS.1}
$$

对 $\mathfrak q\nmid p$ 为 $F$ 的任意素位，R1067 §§2–4 给原 $X_{\mathcal O_{F,\mathfrak q}}$ 的 proper smooth 模型，特殊纤维几何不可约，全部 $m$ 个 cusp sections 互不相交。对 $v\mid\mathfrak q$ 为 $K$ 的任意素位，将该模型直接基变换到 $\mathcal O_{K,v}$；smooth、proper、几何不可约纤维、互不相交 sections 均保持，不要求 $K_v/F_{\mathfrak q}$ 未分歧。水平除子仍为 $p$ 倍。若 $b$ 是原 $M$ 的垂直重数，则拉回重数为 $e(v/\mathfrak q)b$，独立于 $j$。确切地写 $A(M)$ 为 R1067 原全部 cusp 首系数乘积，$f_M=M^m/A(M)$。每个 section $x_j$ 与各 cusp 的总加权交数记为 $I_j\in\mathbf Z$。对任一 $j$ 有
$$
 v(M_j)=e(v/\mathfrak q)b+pI_j,\qquad
 v(A(M))\equiv me(v/\mathfrak q)b\pmod p.                      \tag{AS.2}
$$
后一个同余来自各 cusp 的整参数；任何原全局参数与其之比使估值仅改 $p$ 倍。若三商同时用 Weil 平方后的根作圆分重表达，应在同一 $\mathfrak q$ 对相同变换后的 $M$、$A(M)$ 使用本论证。于是 $f_M(x_j)/f_M(x_k)=(M_j/M_k)^m$ 中的常数严格相消；个别原 $[A(M)]=0$ 也由 R1070 (1070.30) 给出。这里无需 $Y$ 的 full two-level 模型在 $2$ 光滑，亦无需 $E$ 在 $v$ 好约化。由 (AS.1)、$p\nmid m\kappa_\chi$ 得
$$
 v(U_{jk}(x))\equiv0\pmod p\qquad(v\nmid p).                 \tag{AS.3}
$$
即使原非尖点或其商在 $v$ 减到 cusp，(AS.2) 已保留相交项。以上对 $p$ 处未作限制。

## 2. p 处的域与各角色

以下另设 $L/\mathbf Q$ 在 $p$ 未分歧。$E$ 若在 $p$ 有 good model，该条件由有限 étale 的 $E[2]$ 得出；其任意二次扭的 $E[2]$ 是同一 Galois 模。取 R1071 Gaussian fine good deformation 并作 R1135 §10 的不分歧参考运输时也满足这一局部条件。$\mathbf Q(\zeta_p)$ 在 $p$ 全分歧，故
$$
 L\cap\mathbf Q(\zeta_p)=\mathbf Q,\qquad
 \operatorname{Gal}(K/\mathbf Q)=G\times\Delta .               \tag{AS.4}
$$
在 $L$ 的每个 $p$ 素位上方，$K/L$ 的对应局部扩张全分歧。因而 $\Delta$ **逐个固定** $K$ 的全部 $p$ 素位。原 $\chi$ 投影适用于每个 $[M_j]$，由 R1070 全相位与完整 cusp 规范 $[M_j]=(\kappa_\chi/m)\Phi_{x_j}(u_\chi)$；$\Delta$ 固定 $x_j$，有 $\sigma[M_j]=\chi(\sigma)[M_j]$。也可在 (AS.1) 直接随原 exponent 权重重标而得。$\chi\ne1$，所以 $p$ 素位的估值向量模 $p$ 为零。对数域 $B$ 定义
$$
 D(B)=\{a\in B^\times:v(a)\in p\mathbf Z\text{ 对全部有限 }v\}/B^{\times p}.
$$
(AS.3)–(AS.4) 给实际映射
$$
 \operatorname{Std}_{\mathcal J}\longrightarrow D(K)_\chi,\qquad
 \mathbf e_j-\mathbf e_k\longmapsto[U_{jk}(x)] ,              \tag{AS.5}
$$
其对 $G$ 等变；$\operatorname{Std}_{\mathcal J}$ 是三坐标和为零的子空间。Bernoulli-good 只在 R1250 (UR.5) 的归一数值比较中需要，(AS.1)–(AS.5) 保留所有实际 $\kappa_\chi$ 单位角色。几何上 R1250 的二维标准模在 $R=p-3$ 单射，不要求 (AS.5) 对每个算术点单射。没有假设 $L$ 在 $p$ 外不分歧。

## 3. 相对三次域的一个真实范数约束

若 $G$ 在 $\mathcal J$ 传递，则 $G=S_3$ 或 $C_3$。选一个 $j$，$H=L^{G_j}=\mathbf Q(Q_j)$ 为对应的三次数域，$B=FH$。为准确给出 (AS.5) 的三次坐标，令
$$
 c_j=\tfrac13\sum_{k\in\mathcal J}[U_{jk}(x)]\in D(K)_\chi .
$$
于是 $c_j-c_k=[U_{jk}(x)]$、$\sum_j c_j=0$。$c_j$ 在 $G_j$ 下不变，故唯一来自 $\xi_\chi(x)\in D(B)_\chi$。证明下降时可用 restriction/norm：$[K:B]=|G_j|$ 互素于 $p$，取 $|G_j|^{-1}\operatorname{Nm}_{K/B}c_j$，其 restriction 就是 $c_j$，而 restriction 的核由该次数杀。对 $D$ 成立是因为 norm 保 $p$ 倍估值，restriction 同样保它。完整三个坐标为 $c_j$ 的三个共轭，并有
$$
 \operatorname{Nm}_{B/F}\xi_\chi(x)=0\quad\text{于 }D(F)_\chi. \tag{AS.6}
$$
这里用 Kummer 加法记号，即范数在 $F^\times$ 中为 $p$ 次幂。反向任意这样的相对类，经三个嵌入给和零的三坐标，从而唯一重建一个 $G$ 等变标准系数映射。故有完整等价
$$
 \operatorname{Hom}_G(\operatorname{Std}_{\mathcal J},D(K)_\chi)
 \simeq \ker\{\operatorname{Nm}_{B/F}:D(B)_\chi\to D(F)_\chi\}. \tag{AS.7}
$$
此处核元素的共轭差与 (AS.1) 定标，两支标签差不需另外任意选一个常数。

对任意 $C$ 写 $E_C=\mathcal O_C^\times$。完整确切列
$$
 0\longrightarrow E_C/E_C^p\longrightarrow D(C)
 \longrightarrow\operatorname{Cl}(C)[p]\longrightarrow0
$$
由 $\operatorname{div}(a)=pD\mapsto[D]$ 给出，保 Galois 方向。$\operatorname{Nm}_{B/F}\mathrm{res}=3$ 是单位，故上述列按 $1-\tfrac13\mathrm{res}\operatorname{Nm}$ 与 $\chi$ 同时投影仍正合。特别 (AS.7) 的标准专化包含一个相对 ordinary-unit 部分，其商为
$$
 \ker\{\operatorname{Nm}:\operatorname{Cl}(B)[p]_\chi
                           \to\operatorname{Cl}(F)[p]_\chi\}.  \tag{AS.8}
$$
在原 good 行，R1069 支付 $F$ 的对应类群消失；(AS.8) 此时仍保留 $B$ 的整个相应类群，不可随之置零。

## 4. 实际全局与 p 局部维数的准确差异

$B$ 不含 $\mu_p$：其在 $p$ 的绝对分歧度为 $m<p-1$。在 $B/F$ 的 $\Delta$ 作用下，上方无穷素位是 $H$ 的每一个无穷素位配上 $F$ 的全部实嵌入；对每个所选位，这给恰一个 $\Delta$ 正则置换模。Dirichlet 对数表示给单位有理表示等于这个置换表示去掉一份平凡表示。由于没有 $p$ 次根单位且 $p\nmid|\Delta|$，Teichmüller 幂等元在整格上，模 $p$ 与特征零的 $\chi$ 重数相同。$F$ 的对应单位分量为一维。因此
$$
 \dim_{\mathbf F_p}\ker\{\operatorname{Nm}:(E_B/E_B^p)_\chi\to
                        (E_F/E_F^p)_\chi\}=r_1(H)+r_2(H)-1.  \tag{AS.9}
$$
即判别式负的三次域给一维，全实三次域给二维；$C_3$ 情形必全实。此处未对其在 $p$ 局部的约化 regulator 作单射假设。

写 $F_p^+=\mathbf Q_p(\zeta_p)^+$，$B_p^\times=\prod_{v\mid p}B_v^\times$。若 $u$ 是 $H$ 的一个 $p$ 素位，$H_u/\mathbf Q_p$ 未分歧，次数记 $f_u$。对应 $B_v=H_u F_p^+$ 的分歧度 $m<p-1$；故 $p$ 进对数与指数在整个 $1+\mathfrak p_v$ 和 $\mathfrak p_v$ 上互逆，剩余根单位的阶与 $p$ 互素。valuation 在 $\Delta$ 下平凡，仅对非平凡 $\chi$ 待算 principal units。正常基定理给 $B_v$ 作为 $\mathbf Q_p[\Delta]$ 模是 $f_u$ 份正则表示；将这个分解在 $\mathfrak p_v$ 上取整角色幂等元，约化 $\mathfrak p_v/p\mathfrak p_v$ 后各 $\chi$ 仍有 $f_u$ 维。$\sum_u f_u=3$，$F_p^+$ 的对应局部线一维，重新以 $3^{-1}\mathrm{res}$ 分裂 norm，得到
$$
 \dim_{\mathbf F_p}\ker\{\operatorname{Nm}:
 (B_p^\times/B_p^{\times p})_\chi\longrightarrow
 ((F_p^+)^\times/((F_p^+)^\times)^p)_\chi\}=2.             \tag{AS.10}
$$
实际局部三商差给 (AS.7) 在该二维空间中的一个特定向量。比如 $H$ 为复三次域且 (AS.8) 为零，则任何两个**同一 $H$、同一 $\chi$** 的全局相对三次类，其相对局部向量必线性相关。若该单位线的模 $p$ 局部像为零，则所有这些向量都须为零。这个必要条件包含真实 (UR.5) 归一尺度；不同 $H$ 不共享这样一条全局单位线。一般 (AS.8) 及实际模 $p$ regulator 都尚未确定。因而还不能据 R1246 的非零方差断言原 Gaussian 共纤维无点，也未排除一般原有理点。

来源为 [R1067 §§3–4](R1067-original-cuspidal-labels-supported-only-at-p.md)、[R1069 §§2–3](R1069-all-prime-good-cuspidal-characters-and-unique-global-labels.md)、[R1070 §§6、10](R1070-original-cuspidal-labels-by-division-polynomial-values.md)、[R1071 §§2、8](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1135 §10](R1135-original-Gaussian-low-row-fiber-constraint.md) 与 [R1250](R1250-original-unsmoothed-two-torsion-cross-ratio-and-standard-cusp-module.md)。全篇为纸面证明，无数学程序执行。
