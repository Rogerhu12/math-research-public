# R1245：原 Gaussian 三条二同源的完整标签 trace 与非对称分裂节点

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 对 R1135 的实际分裂节点 $Z\ne Z'$，若 $R=4$ 实际 good、两点的该行相等且 $S=Z+Z'\ne0$，则原三个二同源商的标记局部标签将这两个点分开。其 Gaussian 商与另外两商平均值的差向量为同一非零标量的 $(1,-1/2,-1/2)$ 倍。三个完整读数的线性 trace 仍为零，不能将一个商上的非零反推为原行不相等。

## 1. 真实同源、完整除法函数与 Weil 尺度

保持 $p>37$、$p\equiv3\bmod4$，原 $E:y^2=x^3+ax$、$\omega=dx/(2y)$、$e^2=-a$。R1135 (1135.19)–(1135.23) 的三个核由 $Q_j=(j,0)$ 给出，$j=0,e,-e$。记 $q_j:E\to E_j$ 为归一商，$q_j^*\omega_j=\omega$；$E_0$ 的系数为 $(-4a,0)$，$E_{\pm e}$ 为 $(11a,\pm14ae)$。取原 tangent-one 加法参数 $T$，则
$$
 \sigma_j(T)=\exp(jT^2/2)\sigma(T)^2\sqrt{x(T)-j}.
$$
三个平方根均由首项 $T^{-1}$ 固定。因 $y=x'/2\sim-T^{-3}$，三根之积为 $-y$。标准二倍式 $\sigma(2T)=-2y(T)\sigma(T)^4$ 也由两边除以 $\sigma(T)^4$ 后的除子与 $O$ 主部固定。因此在 CM 参考上有
$$
 \prod_j\sigma_j(T)=\tfrac12\sigma(T)^2\sigma(2T),\qquad
 \prod_j\psi_c^{E_j}(q_jP)=2^{c^2-1}\psi_c^E(P)^2\psi_c^E(2P).
\tag{QT.1}
$$
第二式用同一个 R1070/R1071 原除法函数 $\psi_c=\sigma(cT)/\sigma(T)^{c^2}$。它亦对一般光滑短模型的归一三商成立：每个非零二挠点横坐标 $j$ 的 sigma 商式同样由其二挠加法律、留数与归一首项给出（R1135 (1135.19)–(1135.21) 的证明只用 $j$ 是该立方的根）；三根之和为零、三平方根之积仍为 $-y$。亦可直接核第二式的除子：$c$ 奇使 $[c]$ 在 $E[2]$ 上为同构，三个核除子之和为 $[2]^*(O)+2(O)$。两边除子相同，而在 $O$ 的首项左边为 $c^3T^{3(1-c^2)}$，正好给所示 $2^{c^2-1}$。这个除子证明无需把一般变形上的单个 sigma 模 $p$。

在同一原实际 $p$-level 上令 $P_v^{(j)}=q_j(P_v)$。对 (QT.1) 作 R1071 (1071.4) 的同一个 $-n_{[Nv]}$ 加权乘积。augmentation 为零，常数消失。$2P_v=P_{2v}$，$N(2v)=4Nv$；按真实字符权约化模 $p$，重标给 $4^R$。故在实际局部 Kummer 商内，三个 $[M_\chi^{E_j}]$ 之和等于 $(2+4^R)[M_\chi^E]$，$\chi=\omega^R$。需要时先在包含三核的不分歧二次扩张计算。目标 Weil 根为 $e_p(q_jP,q_jQ)=\zeta_p^2$；R1071 (1071.24) 给 $b_\chi'=2^R b_\chi$，原 $m/\kappa_\chi$ 相同。故对 good 行，每个商按自己的真实 Weil 分母归一后，准确未平均 trace 为
$$
 \sum_j c_{\chi,E_j}(q_j P)=(2^R+2^{1-R})c_{\chi,E}(P).
\tag{QT.2}
$$
这里 $P$ 在标签记号中代表原有 level 的变形点。系数 $2^{1-R}$ 在余域读取。本式对每个点成立，亦可先减去同一参考常数再比较两个点；不假设任一单支保持 Gaussian 共纤维。

## 2. Gaussian 商位置与完整核 trace

在同一个 prime-to-$p$ 同源的形式群同构下，可将原 universal eigenparameter 直接由 $T_j=T\circ q_j^{-1}$ 运输。其微分归一保持 $q_j^*\omega_j=\omega$，同源运输原 CM framing；在指数所需的 reference 窗 $T_j$ 与原 invariant logarithm 的比较沿 R1071 (1071.32)。在 $p$-close 变形也可直接用运输的形式坐标，原点 $T_j(q_jP_v)=T(P_v)$，所以 $\beta_0$ 与 $\lambda_{\rm src}t_*$ 的实际展开相同，$[T^p][p](T)$ 的 source 读数不变。未先把 $\beta_0$ 或 $\lambda_{\rm src}$ 设为一。

Gaussian 商有 $\delta_0=2\delta$（归一微分及 CM 第二类拉回见 R1135 (1135.22)）。所以在运输的标记中其 gauge 为 $2\eta$，$\eta=\delta\lambda_{\rm src}\beta_0^{1-p}t_*$，且
$$
 N_{R,0}=\frac{(\beta_0^{p+1})^R(2\delta)^{R-1}}{2(2^Rb_\chi)R!}=N_R/2.
$$
令 $\alpha_0=1+i$；则 $\widehat K_0=\alpha_0 K(\alpha_0 T,\alpha_0 U)$，$\alpha_0^2=2i$，$\alpha_0^{p+1}=2\bmod p$。R1116 (1116.37) 给 Gaussian 商的实际 centered 行恰为 $N_R\mathcal A_R(-Z)$，$Z=\eta^2$。此处 $2\eta/\alpha_0^2=-i\eta$。对另一 fine 线保 R1135 §10 的 homothety、同根和 Cartan norm 标记；其 $Z$ 仍是同一原 coarse 分量上的 $\mathbf F_p$ 值。额外 Cartan 重标时 $\beta_0^{p+1}$ 的 norm 与 $b_\chi$ 的 norm 同步相消。上述换元只表示该实际商的位置，不表示 $Z\mapsto-Z$ 保持原标签。

完整分析核也有精确核对。对 R1135 (1135.24) 乘 $\cosh(2\eta TU)-\cosh(2\eta'TU)$ 再取总 $p$ 的指定列。两个非 Gaussian 商必须用 $\widehat K_j=e^{-jTU}K_{E_j}$。因 $\widehat K_{-e}(T,U)=i\widehat K_e(iT,iU)$，这两个 centered 读数相同。若 $D_+=\mathcal A_R(Z)-\mathcal A_R(Z')$、$D_-=\mathcal A_R(-Z)-\mathcal A_R(-Z')$，三项 raw 核读数依次为
$$
 2D_-,\qquad (2^R+2^{p-R})D_+-D_-,\qquad (2^R+2^{p-R})D_+-D_- .
\tag{QT.3}
$$
所需各正 gauge 指数均偶且至少二，故仅用严格低核及若落入目标的原 $T^{-1}+U^{-1}$。没有逐项约化总 $p$ 的裸非整端点。这个核证明完整保留所有低卷积。算术式 (QT.2) 则直接由实际除法函数证明，不依赖对另外两商作未经证明的一般 Appell 认同。

## 3. 非对称节点上实际两商平均的非零

保持同一分支的两个实际点，记同一 $\chi$ 的三个归一差为 $D_0^{\rm ar},D_e^{\rm ar},D_{-e}^{\rm ar}$。比较两条 fine 线时，按 R1135 的既定同标记运输到公共几何模型。若对每个 coarse 值选择相反 fine 符号，两个非 Gaussian 核被 $i$ 交换；两商和不依赖此选择。设 $C=(D_e^{\rm ar}+D_{-e}^{\rm ar})/2$。由 (QT.2) 与 Gaussian 商本身的读取，准确有
$$
 (D_0^{\rm ar},C,C)=N_R\left(D_-,\tfrac12((2^R+2^{1-R})D_+-D_-),\tfrac12((2^R+2^{1-R})D_+-D_-)\right).
\tag{QT.4}
$$
它记录一个实际商与另外两商的平均，不把两条未平均读数逐个赋为 $C$。

在 R1135 的 $R=4$ 实际 good 分支，$\mathcal A_4(Z)=c_2Z/2-G_{p-7}Z^2/24$。若 $Z\ne Z'$ 且 $D_+=0$，则 $c_2=G_{p-7}S/12$。所以
$$
 D_-=-\frac{G_{p-7}}{12}S(Z-Z'),\qquad
 (D_0^{\rm ar},C,C)=N_4D_-\,(1,-1/2,-1/2).
\tag{QT.5}
$$
$G_{p-7}$ 和 $N_4$ 都是原单位。若 $S\ne0$，实际 Gaussian 商与非 Gaussian 两商的平均都已分离这两个输入。其投影后平方和为 $3(N_4D_-)^2/2\ne0$；未平均的三项平方和另含 $(D_e^{\rm ar}-D_{-e}^{\rm ar})^2/2$，此处不删去该项。线性 trace 为零完全与 (QT.2) 一致。$S=0$ 时 (QT.5) 正好全零，须另读目标的奇 fine 项。原 good 标签中未证明有该二次同源统计量，故未据此宣布原节点本身已排除。

## 4. 跨两条下降线的目标尺度核对

为显式核对 (QT.4) 中公共几何坐标的意义，记 R1135 (1135.29) 的 $h=\alpha^{p+1}$、$\iota=\alpha^{p-1}=i$，以 $w=\gamma t_*$ 表示本篇节点参数。原同构 $\varphi$ 将 $Q_j$ 送到 $Q'_{j'}$，$j'=\alpha^2j$。二商的归一 Vélu 图满足 $q'_{j'}\varphi=\varphi_jq_j$，其中 $\varphi_j(x_j,y_j)=(\alpha^2x_j,\alpha^3y_j)$；因根和源系数同次变换，目标系数分别乘 $\alpha^4,\alpha^6$。故在对应的有标记两商上，目标 Weil 根同为 $\zeta_p^2$，$T'_{j'}=\alpha^{-1}T_j$，$F'_{c,j'}(T')=F_{c,j}(\alpha T')$，进而 $A'^{(j')}_d=\alpha^d A_d^{(j)}$。此处 $F'$ 左端的撇号标记 twist。原 $\beta'_0=\alpha^{-1}\beta_0$ 及 $\lambda'_{\rm src}t'_* =\lambda_{\rm src}t_*$ 使每个实际标签项 $\beta_0^d A_d^{(j)}(\lambda_{\rm src}t_*)^n$ 分别相等，亦包括 $n=0$ 的参考常数。

特别 $w'=h\iota w$，$Z'_{\rm phys}=(w')^2=\alpha^4 Z$，而 $N'_R=h^{-1}N_R$。由 (1135.33)，$N'_R\mathcal A_R^{a'}(-Z'_{\rm phys})=h^{-1}N_R\,h\mathcal A_R^a(-Z)$。这正是 (QT.4) Gaussian 商在公共坐标中的系数；额外 Cartan 重标的 $N(b)^R$ 按 R1135 §10.2 与同一 Weil 分母抵消。没有直接认定两个物理 frame 的 $N_R$ 数值相同。

来源为 [R1071](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1116](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1135 §§8–11](R1135-original-Gaussian-low-row-fiber-constraint.md) 与 [R1161 (1161.58)](R1161-original-Gaussian-all-row-Bol-Legendre-transport.md)。本篇全为纸面推导，无数学程序执行。
