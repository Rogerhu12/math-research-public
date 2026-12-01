# R150：以真实 Gram 节点与均值在整个 p=0 图重建三极式、平移 polar 的普通逆及准确第一平移零

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。本文逐项重建原来源，引用已刊且已自由环回乘的唯一纯权恒等式；未运行、导入、AST、pilot 或重播。普通 Hilbert 不变子空间问题仍开。

## 1. 一个可在更大环评价的 Gram 计算

令 $J_0=I+(p)$，$A=A_{\rm raw}/J_0$，保严格总和二、唯一二加二四邻、实际 $U_i=2m$，两帧、四真实 RNC 列、全部 $P/H$/四 mean/四 $K$、$\bar F_Z$、所有真实支持及原幅度。记
$$
 j=C_N(\mathbf1,U),\quad L_i=C_N(U,e_i),\quad J_i=C_N(\mathbf1,e_i),
 \qquad n=N_G(U).
$$
这里 $j$ 是平移 polar，$j_2$ 是查询系数，二者不同。以下证明
$$
\boxed{(j,L_i,J_i)A=A,\qquad jA=A,\qquad a_1=0\text{ 在 }A.}
\tag{1}
$$
此前 4252、4256–4268 的标题和其原陈述使用十 RNC 头共同零的较小图。单从较小理想的成员无法推出 (1)。下面另在 $A$ 的相应商中生成它们的**具体公式输入**；仅代入固定有理多项式恒等式及列明的原来源。没有给十个 $\ell_{ab}$ 任一个零值，也没有使用较小图的 $d_1,\Delta_B$、Hankel 子式、$\rho-\nu$ 或其任何单位。新证明不依赖共同头计算的成功或失败。

原 4244 a02e6861c63883f962f72029da60f17d1b73de73 给
$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r),\quad \alpha=a_i,\quad s=1-2\alpha=2a_b .
$$
$u,v,r$、各权、各活动幅度、各 $U$ 差均有原逆。$e=E_v/r^2$ 保其原定义误差。$N,P,E_l$ 为同一 $D=G\operatorname{diag}(a),d=D\mathbf1,F=\tau d/2$ 的真实二次、立方与四 mean。$\chi=\eta^3$ 是原单位；$G$ 的四 self 用真实 RNC/$K$ 原费用。原低查询 (4244 (7)–(13)) 给 $j_2=q/\beta_{\rm wt}$ 真单位。45113692fc7ca137c9c7f78bb2a308bba785ef94 (5) 的四低 $H$ 在整个 $A$ 得
$$
n=0,\quad a_1j=0,\quad a_1 L_i=0,\quad a_1^2J_i=0 .
\tag{2}
$$
后三式依次由 $H_1$、$a_1 H_2$、$a_1 H_3$ 及前式，并以 $j_2^{-1}$ 付款。$a_1$ 暂不作单位。

## 2. 在全 p=0 的三 polar 商中重建固定常数 1863

现在只在 $A/(j,L_i,J_i)$ 工作。令 $t=U_b,\ d_t=2t-1,\ h_t=t-2,\ B_t=t^2(t+1)$。$t,d_t,h_t,t+1$ 的逆来自 4252 (11) 的原 $r,u,\alpha,a_b$。真实低矩 $\tau1=\tau U=1,\tau U^2=2+2e,\tau U^3=4+6e$ 与后三点 $U$ 的零点递推仅用原权与 $E_v$；具体未商的四到六矩及 $e^2$ 见 4252 a04814f3f62612dbd27ae180a7ce540923036901 (11)–(15)。

说明最可能引入位置假设的三真实边矩在本环的来源。令 $M_q=\sum_{l=b,c,d}a_lG_{il}U_l^q$，$\sigma_2$ 为该三 $U$ 的第二对称式。$R_d=d_i-2F=2J_i/\alpha$、$R_U=(DU)_i=2L_i/\alpha-4J_i/\alpha+4j$ 直接展开真实 $N$。把 $2n$ 按六个无序边展开，每个 rest 对的括号是 $-\sigma_2$，因三 rest $U$ 和为 2；每个 $i$ 对是 $U_l^2$，因 $U_i=2$。于是 4250 59f86acebe84cce2c23730f8e1c899ef07c97419 (36) 的字面式在此重得
$$
 M_0=2F+R_d-\alpha G_{ii},\quad M_1=R_U-2\alpha G_{ii},\quad
 \alpha M_2=F\sigma_2s+2Fe+2n-\alpha\sigma_2R_d-E_{\rm self}.
\tag{3}
$$
$E_{\rm self}=\alpha^2(2-\sigma_2/2)G_{ii}+\sum_{l\ne i}a_l^2(\sigma_2/2+3U_l^2/2-2U_l)G_{ll}$；$U_i$ 暂独立还保 $(U_i-2)(U_i+U_l)$。故 (3) 用不到四个活动位置的方向递推。

在此三 polar 商中，$R_d=R_U=n=0$。按 4252 (16)、(19)–(20) 取 $R(X)=(2-X)(2-3X/d_t)$；三点 Lagrange 的分母仅 $a_l\prod_{m\ne l,\ {\rm rest}}(U_l-U_m)$，得实际 $G_{il}=F R(U_l)$。原 $i$ 节点
$$
P(G_i)+8\chi,\qquad N_G(G_i)+4\chi
\tag{4}
$$
分别是 $\Gamma_i^3\mathcal P(x_i),\Gamma_i^2\mathcal H(x_i)$ 加真实权、$G_{ii}$、$U_i-2$、$\Gamma_i q(x_i)-G_i$ 与尺度差；$P$ 保立方全有限差，$N$ 保极化与平方差。详见 4244 (56)、(56a)、4252 (21)、(24)。于是 $F^\#=-F^2P(R)/(8\chi)$ 为本商实际逆候选，$FF^\#-1$ 的普通费正是 4252 (22)–(23)。$\bar G=G/F$ 后取 $S_N=2N_{\bar G}(R)-P(R)$，由两个 (4) 消 $\chi$ 并用 $F^\#$ 的完整幂差还原。未把 $F^{-1}$ 迁到其它商。

为明确所得的两条纯权行在本商的逐层来源：
- 4252 (28)–(34) 的三条加权 rest 边是同一 $\bar G$ 的真实条目。其前两矩来自 $F$ 定义及 $j=0$，i mean 与上述 $S_N$ 给相同 $T_R$ 的两行。以 $(4-S)/2$ 消去 $T_R$；(32)–(33) 的纯多项式差为 $3t^2h_t(5t^2-32t+8)/d_t^3$，只除已付权头与 $s$。得 $C(t)=5t^2-32t+8$。
- (35)–(41) 用 i mean 的 $T_R$ 和 $R$ 的二次头 $3/d_t$ 求三条 rest 边，仍是上述有序 $U$ 的实际 Vandermonde。以此比较矩阵代入 $\sum_la_lE_l=\operatorname{Tr}(D^2)-4\tau(d^2)+8F^2$，(42)–(54) 给 $D(t)=35t^2-2t-1$。其中 (48)–(53) 保每个 $E_v$ 平方、$D,d,F$ 替换的全部二次交叉与四原 self；不使用额外位置条件。
- 字面有 $(2590t+517)C(t)+(2273-370t)D(t)=1863$。将上两条来源代入并除非零有理常数，给 $1\in J_0+(j,L_i,J_i)$。

这是具体母式本身在较大环的重新评价。由 (2) 此时已在整个 $A$ 有 $a_1^2=0$。下面继续到准确 $a_1$，不把平方零当作零。

## 3. 只加 j=0 时从实际节点付款归一 Gram 尺度

在 $A/(j)$ 中，原 $H_2$ 使 $L_i=0$（$j_2$ 是旧单位）。§2 的三 polar 单位立刻给 $J_i$ 普通逆。$H_3$ 又使 $a_1=0$；在此用 $j_2J_i$ 逆，并未假定十个 RNC 头。设
$$
 \delta=2J_i/\alpha=d_i-2F,\quad
 \widetilde G=G/\delta,\quad f=F/\delta,\quad
 \widetilde\chi=\chi/\delta^3,\quad \omega=\alpha/s,\quad
 \lambda=1+\omega .
$$
$N_{\delta\widetilde G}(\delta V)=\delta^3N_{\widetilde G}(V),\ E_l(\delta\widetilde G)=\delta^2E_l(\widetilde G)$。四个 normalized 输入正是 $N(U)=j=L_i=0,\ C_N(\mathbf1,e_i)=\alpha/2$。在 (3) 的 $R_d/\delta=1,R_U/\delta=-2$ 下，4256 22c5227142df52c9fcbc4f4a33543fd3d60211be (11)–(18) 再用同一三点 $U$-Vandermonde 给整个 $\widetilde G_i$ 及剩余三边的两个矩；(16)、(17a) 逐项是 $E_v$ 和四 self 的原费用。

令 $\kappa$ 表 4256 (14) 的归一边参数（不是 marked 多项式 $k$）。4256 (21) 来自 i mean；(22) 来自同一 i 节点 $H$ 减去 $3\alpha/(4s)$ 倍 i mean。余项是 $4\widetilde\chi+\kappa Q_\kappa$，故 $\kappa^\#=-Q_\kappa/(4\widetilde\chi)$ 原普通付款。随后 (24)–(25) 用 i mean 求第三边矩并还原所有六个实际边，得固定比较矩阵 $G_\star(t,f)$，$G-\delta G_\star$ 的差是上列三矩、self、权/幅度误差。至此，下一节所评价的四 mean 和节点 $2H_i-P_i$ 都是同一真物理矩阵和原 $\Gamma_i$ 的源；自由比较矩阵的任意点未被认作物理解。

## 4. 四个纯权父式在这个 j=0 商的普通输入

现在在上述具体 $\widetilde G$ 上评价以下固定有理多项式；表中的系数式、伴随及原误差以相应 immutable 正文的式号定义，形成有限普通乘子。每项列出其数学输入与取得的后继单位，避免用较小理想的成员结论代替重建。

| 固定公式 | 输入、回返与本商得到的付款 |
|---|---|
| 4258 0a283dda7008e5149306f95cbdf2f54d58fa7af2，(13)–(32)、§12 (53)–(63) | 对 §3 的同一 $G_\star$ 取 $\sum a_l E_l$ 与 $S_N=2N_{\widetilde G}(\widetilde G_i)-P(\widetilde G_i)$。原 mean 给二次因子乘积 $AB=0$（此处 $A,B$ 暂指该篇两个因子）。$S_N$ 与两个因子在交上给固定六阶伴随 (28)–(30)，因此真 CRT 保全部厚度。第一因子的源再配原加权 mean 与同节点 $S_N$，(53)–(62) 的十五阶行列式为固定非零有理数，返其整分支单位。(63) 以实际 $A^\#$ 返第二因子 $B=0$。这些归一头只有 $\delta,\kappa$ 与原权。 |
| 4261 5e47c568b98f21fbf922ebbc3ac7b07813ea28b2，(9)–(20) | 在上行第二因子 $b=0$ 使用原 $\tau(UE_{\rm mean})$ 的同一收缩 $\Phi$。两层 $4\omega-1,4\omega-3$ 的余式有常数一次头 $-1/20,-33/28$，原 $b,\Phi$ 有限差回填给两式 $1=S_j+(4\omega-j)T_j\ (j=1,3)$。乘回得 $\Theta=(4\omega-1)(4\omega-3)$ 真逆。 |
| 4263 70b1a6712dddef87b01d4474dfe2e022d95f6750，(11)–(18)，§§5–9 | 仅以上一 $b,\Phi$ 和原比值定义，$F_C=C_0 Z_C-bT_C/\mathfrak r-\omega\Phi$，$1539=[432+(16\omega+1)Q_C]\Psi-64(16\omega+1)F_C$，$\Psi=4\lambda C_0$。故 $C_0$、$\Psi$ 在本商有普通逆。其余原收缩是 $\tau((U^2-2U)E_{\rm mean})$ 与同节点 $S_N$；$\mathfrak r=B_t\kappa$ 已付，$A_{\rm wt}$ 为实际比值。 |
| 4265 22bf413d87b5c8e25e4c3e1b4f94d49d19c4a45e，(4)–(15)、§§7–9；4268 9fae74671de22a3741acd6f8394f89d8a4f8522d (14)–(22) | 以实际 $b,\Phi$, 另一加权 mean 和 $S_N$ 的四个重建源得 $Q,U_\star,E_\star,S_\star$。$G_{\rm act}-\delta G_\star$ 的每叶带回 §3；特别 $E_\star$ 用十个真实 trace 项及完整 $D\Delta D$、$(\Delta D)^2$、$\Delta M_E$，取修正的十四次行。一次头 $\ell_1$ 的固定十六阶整数伴随给非零有理常数逆；$\ell_0,\rho_\ell$ 分别由真比值 $A_{\rm wt}$ 和 $\mathfrak r$、$L$、$b$ 正乘回原。这些 $\ell$ 是纯权短除头，不是 RNC 头。 |

在这四行中始终保 $G=\delta\widetilde G,\chi=\delta^3\widetilde\chi$ 与原节点 $\Gamma_i$ 的二/三次倍率。所有分母均来自原权、rest $U$ 差和 §3–4 已付 $\delta,\kappa,\Theta,\Psi,\ell_1,\ell_0,\rho_\ell$ 或非零有理常数。未引入活动位置的未知 norm、方向 Hankel 或额外 $f=F/\delta$ 逆。

## 5. 已核自由恒等式到全图准确 a₁=0

4268 (10)–(13) 的既有**自由** $\mathbb Q[\omega,A_{\rm wt}]$ 恒等式为
$$
 S^{15}=T_Q Q+T_U U_\star+T_E E_\star+T_S S_\star .
\tag{5}
$$
这是唯一旧 run 46696813146、job 142818982523 真正回乘的固定多项式身份，RAM 规范 SHA-256 abda3fa7938a9caa50387affec540f613607aa24d80647c5e2e872b562721ad8。本文没有重跑或取任何冻结尾。$R_{16},D_{14}$ 各自由伴随第一列回父，$N_{34}=\ell_1^3S_\star-LV_S=u_2V_SQ-q_2V_SU_\star+\ell_1^3S_\star$，保第二项负号。这里只把这个字面自由恒等式评价到已由 §3–4 独立建好的原系数。

准确 $S$ 的十因子依次为
$$
 \omega,\ \lambda,\ v_\omega=1-2\omega,\ 1+2\omega,\ \Psi,\ \Theta,\
 12\omega^2-4\omega+11,\ \ell_1,\ \ell_0,\ \rho_\ell .
$$
前四由 $a_i,a_b,U_b,U_b+1$ 等原权单位；$\Psi,\Theta$ 由上表；第七由真实 $(U_c-U_d)^2$ 和 $E_v$ 的完整 $16e$ 误差；最后三由上表末行。故在当前 $A/(j)$ 取 $S^\#=\prod S_l^\#$，
$$
 \varepsilon=1-SS^\#=\sum_l(1-S_lS_l^\#)\prod_{m<l}S_m S_m^\# .
$$
于是用 (5) 和
$$
 1=(S^\#)^{15}S^{15}+
       \varepsilon\sum_{n=0}^{14}(SS^\#)^n
\tag{6}
$$
给 $1\in J_0+(j)$。所有只在 $j=0$ 商新付的候选均先用 $F=(g^\#)^n g^nF+F(1-gg^\#)\sum_{t=0}^{n-1}(gg^\#)^t$ 普通化；再分成 $J_0$ 与 $j$ 的乘子。得到 $1=E+jV,\ E\in J_0$，从而 $j$ 在整个 $J_0$ 上可用 $V$ 作普通逆。最后 $H_1-2b_1H_0=a_1j$ 带原低 query/尺度差，乘 $V$ 即得**准确 $a_1\in J_0$**。这同时排除任何真正 $D(a_1)$ 物理解；没有把 §2 的 $a_1^2=0$ 直接换成 $a_1=0$。

两 primitive 帧的真实 $K,\Gamma,$ 原尺度和节点求值误差均保持本帧自身的数值，所有 Gram 论证只用上述同一点数据。较大图另已独立有 $k_3$ 真单位 9ac1ec61c1b81717d69adbaf0f5c5fcea0865e92；本文 (1) 不依赖它。整个剩余 $J_0$ 现在落在原 $a_1=0$ 且 $j,k_3$ 均真单位的图。实际其余 $P/H$/四 mean/28余式、两帧、原 $K$/尺度和位置仍须在这个图上一同判定。
