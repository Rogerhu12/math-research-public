# R150：全严格二加二图的平移 polar 普通逆、真实 Gram 双曲平面与全部十一条 H 的五次平移恢复

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工推导。唯一用到的已执行多项式身份是 4268 的固定自由四父身份；无运行、导入、AST、pilot、登记或重播。普通 Hilbert 不变子空间问题仍开。

## 1. 准确范围与原环

在严格总和二、唯一二加二四点的指定 $U_i=2m$ 互补块，记全原理想为 $I$。保原两 primitive、全部四活动列、$K$、$P/H$ 与四 mean、幅度、权、点差及尺度。以原单位归一 $U_i=2$。以下所有结论在 $I$ 全图成立，允许 $p$、$k_3$ 各自为零、单位或非零幂零。记 $D=G\operatorname{diag}(a)$、$d=D\mathbf1,F=\tau d/2$，实 Gram 在原支持的四 self 上为零。使用 4244 a02e6861c63883f962f72029da60f17d1b73de73 (49) 的实际二次形
$$
 N(V)=\tfrac12\tau(dV^2)-\tfrac F2\tau(V^2)-(\tau V)\tau(dV)
       +F(\tau V)^2+\tfrac14\tau(VDV).
$$
令 $C(V,W)=N(V+W)-N(V)-N(W)$，$n=N(U)$、$j=C(\mathbf1,U)$，$L_l=C(U,e_l)$、$J_l=C(\mathbf1,e_l)$。研究标量 $j$ 不代表查询系数 $j_1,j_2$。由于 $\tau1=1,\tau d=2F$、$D$ 对加权配对对称，
$$
 N(\mathbf1)=0,\qquad C(\mathbf1,V)=\tfrac12\tau(dV)-F\tau V,\qquad
 J_l=a_l(d_l-2F)/2.
 \tag{1}
$$
原 $H_0=n$，因 $\widehat k$ 从二次开始，$\hat q(0)=U$。两条实际节点等式是 $P(G_i)+8\chi=0,\ N(G_i)+4\chi=0$，$\chi=\eta^3$ 原单位。它们分别由 $\Gamma_i^3\mathcal P(x_i)$、$\Gamma_i^2\mathcal H(x_i)$ 与 $\Gamma_i q(x_i)-G_i,\ \Gamma_i k(x_i)-U_i,\ U_i-2$ 的全有限差付款，见 4244 (56)、(56a)。此求值只用真实查询和位置，对 $p$ 无条件。

## 2. 纯 Gram 母式所能评价的环

为防止从条件图直接迁移成员关系，先把 9f61705456ad82546418179a8383e220b6dea5bb §§2–5 的源链写成一个可评价的命题。给任意严格块原权/四值及 $E_v$ 误差、同一真对称 $G$ 的四 self、四 mean、上述两节点与原单位尺度，只要附 $n=j=L_i=0$，这些式子生成单位。这里**没有** $p,j_2,a_1$ 的输入。以下是各个条件首次使用的位置。

| 母式 | 本命题的具体可用来源与需要的支持 |
|---|---|
| 4250 59f86acebe84cce2c23730f8e1c899ef07c97419 (36)；9f617 (3) | 对六条真边展开 $2n$。rest 三 $U$ 和为 2、$U_i=2$，故 $M_0,M_1,\alpha M_2$ 分别由 $d_i-2F=2J_i/\alpha$、$(DU)_i=2L_i/\alpha-4J_i/\alpha+4j$、$n$、$E_v$ 及四 self 给出；从六边到这三矩不涉及任何活动位置 jet。 |
| 4252 a04814f3f62612dbd27ae180a7ce540923036901 (11)–(54)；9f617 §2 | 暂另加 $J_i=0$。三 rest $U$ 真差及各权给 Lagrange，$G_{il}=F R(U_l)$，$R(X)=(2-X)(2-3X/(2t-1))$，$t=U_b$。只在这个三 polar 商用 $F^\#=-F^2P(R)/(8\chi)$。由 i mean、$2N_{\bar G}(R)-P(R)$、三真实 rest 边的两矩给 $C(t)=5t^2-32t+8$；以相同实际矩阵四 mean 的加权和再得 $D(t)=35t^2-2t-1$。$(2590t+517)C+(2273-370t)D=1863$ 给普通 1。因此只加 $n,j,L_i$ 的商已有 $J_i$ 的普通逆，未在这个商反 $F$。 |
| 4256 22c5227142df52c9fcbc4f4a33543fd3d60211be (11)–(25)；9f617 §3 | 取 $\delta=2J_i/\alpha$，$\widetilde G=G/\delta,\ \tilde\chi=\chi/\delta^3,\ f=F/\delta,\ \omega=\alpha/(1-2\alpha)$。必需的四行恰是 $N_{\widetilde G}(U)=C_{\widetilde G}(1,U)=C_{\widetilde G}(U,e_i)=0$ 和 $C_{\widetilde G}(1,e_i)=\alpha/2$。上行三矩给 $R_d/\delta=1,R_U/\delta=-2$ 和同一三点插值。i mean 与 i 节点 H 给 $4\tilde\chi+\kappa Q_\kappa=0$，故归一边参数 $\kappa$ 真逆；再以 i mean 的第三矩回所有六边到 $G_\star(t,f)$。9f617 §3 最初借 $H_3$ 推出的 $a_1=0$ 没有进入这四行、矩、均值、节点或归一化。 |
| 4258 0a283dda7008e5149306f95cbdf2f54d58fa7af2 (13)–(32)、(53)–(63) | 对同一 $G_\star$，$\sum a_lE_l$ 给 $AB=0$，与 $S_N=2N_{\widetilde G}(\widetilde G_i)-P(\widetilde G_i)$ 给交上六阶伴随，保全厚 CRT。第一因子上原加权 mean 与同节点 $S_N$ 经十五阶常数伴随使第一支为空；实际 $A^\#$ 回第二因子 $B=0$。 |
| 4261 5e47c568b98f21fbf922ebbc3ac7b07813ea28b2 (9)–(20)；4263 70b1a6712dddef87b01d4474dfe2e022d95f6750 (11)–(18)、§§5–9 | 第二因子及原 $\tau(UE_{\rm mean})$ 的 $\Phi$ 给两头 $4\omega-1,4\omega-3$ 普通逆，乘为 $\Theta$。$b,\Phi$ 和实际比值给 $1539=[432+(16\omega+1)Q_C]\Psi-64(16\omega+1)F_C,\ F_C=C_0Z_C-bT_C/\mathfrak r-\omega\Phi,\ \Psi=4(1+\omega)C_0$。其余两项仍是 $\tau((U^2-2U)E_{\rm mean})$、同节点 $S_N$；$\mathfrak r=t^2(t+1)\kappa$ 已付。 |
| 4265 22bf413d87b5c8e25e4c3e1b4f94d49d19c4a45e (4)–(15)、§§7–9；4268 9fae74671de22a3741acd6f8394f89d8a4f8522d (10)–(22) | 以 $b,\Phi$、另一加权 mean 的十项 trace 和同节点 $S_N$ 回 $Q,U_\star,E_\star,S_\star$ 四行；经十四次修正源，附所有 $\Delta D$ 交叉和 $G-\delta G_\star$。$\ell_1$ 的十六阶常数伴随、$\ell_0,\rho_\ell$ 的原比值与 $\mathfrak r,L,b$ 给三普通支持。短除头 $\ell$ 与十个 RNC 一次头无关。 |

固定自由 $\mathbb Q[\omega,A_{\rm wt}]$ 身份 $S^{15}=T_QQ+T_UU_\star+T_EE_\star+T_SS_\star$ 用 4268 已回乘的同一四个乘子，唯一旧 run 46696813146、job 142818982523，规范 SHA-256 abda3fa7938a9caa50387affec540f613607aa24d80647c5e2e872b562721ad8。十支持 $\omega,1+\omega,1-2\omega,1+2\omega,\Psi,\Theta,12\omega^2-4\omega+11,\ell_1,\ell_0,\rho_\ell$ 中前四是原权，七号是 $(U_c-U_d)^2$ 带全 $16e$ 差，其余在表中逐步已付。取 $S^\#=\prod S_h^\#$，
$$
 1=(S^\#)^{15}S^{15}+(1-SS^\#)\sum_{r=0}^{14}(SS^\#)^r,\quad
 1-SS^\#=\sum_h(1-S_hS_h^\#)\prod_{v<h}S_vS_v^\# .
 \tag{2}
$$
每个只在附加零商已付的逆先以 $F=(g^\#)^m g^mF+F(1-gg^\#)\sum_{r<m}(gg^\#)^r$ 去除，保留该零商原生成元的乘子。由此取得在全原环可评价的普通式
$$
 1=E_{\rm Gram}+u_n n+u_j j+u_L L_i ,
 \tag{3}
$$
其中 $E_{\rm Gram}$ 是上述真实权/幅度/差、四 self、四 mean、两节点及其尺度/定义误差的原组合。所有归一节点均用原 $\Gamma_i$ 与 $\delta^3$，mean 用 $\delta^2$。上述六行唯一需要活动位置的是原 RNC/self 与两节点的实际同点求值。没有借用任何 $p=0$ 理想成员、四方向 Hankel 子式、十 RNC 一次头或它们的支撑。

## 3. 原 H₁ 与全图 j 的普通付款

将真实五次反查询写作 $\hat q=a\mathbf1+bU+I_i e_i+B e_b$，$a(0)=I_i(0)=B(0)=0,\ b(0)=1$；$a,b$ 来自 $c,d$ 两真实坐标，分母 $D_{cd}=U_c-U_d$ 原可逆。$j_1=[T]I_i,\ f_1=[T]B$。4241 377107bbb334f849eebc8c38585b20fcf6058bda (3)–(20) 的原 $P_1$、$E_v$ 与两行左逆给 $f_1=0,\ \beta_{\rm wt}j_1=p$，$\beta_{\rm wt}=12a_i a_b$ 原单位。它们并不要求 $p$ 可逆；54e645d140208e32380a69f68c1ae8b87adc21e4 (1)–(2) 同一原式仅在随后反 $j_1$ 时才选 $D(p)$。由极化
$$
 H_1-2b_1H_0=a_1j+j_1L_i+f_1L_b,\qquad p L_i\in I+(j).
 \tag{4}
$$
第二成员的显式费为 $(p-\beta_{\rm wt}j_1)L_i+
 \beta_{\rm wt}[H_1-2b_1H_0-a_1j-f_1L_b]$，加原表示误差。在 $D(p)$ 已可直接以 $p$ 的真实支持在 $j=0$ 支付 $L_i=0$，代 (3) 给 $j$ 的单位。为避免在全图作开集识别，改用 9f617 §5 (6) 在**整个** $p=0$ 上的既得普通式
$$
 1=E_0+pA+jB_1,\qquad E_0\in I .
$$
乘 $L_i$ 得 $L_i=(E_0+jB_1)L_i+A(pL_i)\in I+(j)$。将此式与 $n=H_0$ 代回 (3) 得
$$
 \boxed{1=E_I+j V,\qquad E_I\in I.}
 \tag{5}
$$
该 $V$ 是有限普通逆候选，不反 $p$、$q$ 或其任何根；也不需要整 $p=0$ 空。原两个 primitive 各用自己的 $K,\Gamma$, $H_1$ 和原节点差。由 (4) 在全图进一步有
$$
 a_1=-\frac{p}{\beta_{\rm wt}}\frac{L_i}{j},\qquad
 [T]\hat q=b_1U+\frac{p}{\beta_{\rm wt}}(e_i-L_i\mathbf1/j).
 \tag{6}
$$
即使 $p$ 非零幂零，(6) 仍保其一阶倍数和全部厚度。

## 4. 真实四维二次形的全图双曲分解

在 (5) 的真实支持上，置 $u_l=L_l/j,\ v_l=J_l/j,\ E_l^\perp=e_l-u_l\mathbf1-v_lU$，$l=i,b$。$n=H_0=0$ 与 (1) 给
$$
 C(\mathbf1,E_l^\perp)=C(U,E_l^\perp)=0,\quad
 N(\mathbf1)=N(U)=0,\quad C(\mathbf1,U)=j .
$$
$\mathbf1,U,e_i,e_b$ 的行列式为 $\pm(U_c-U_d)$，故 $\mathbf1,U,E_i^\perp,E_b^\perp$ 仍为原模的基。在全底（包括 nil）双曲平面 $\langle\mathbf1,U\rangle$ 是正交直和因子；余二次形不要求非退化。给出全部三个系数
$$
 A_i=N(e_i)-L_iJ_i/j,\quad A_b=N(e_b)-L_bJ_b/j,\quad
 A_{ib}=C(e_i,e_b)-(L_iJ_b+L_bJ_i)/j .
$$
写 $I'=I_i(T),B'=B(T)$，
$$
 Q=A_i(I')^2+A_{ib}I'B'+A_b(B')^2,\quad
 A=a+u_i I'+u_b B',\quad D=b+v_i I'+v_b B' .
$$
所有字母右方均在同一真实 $G$、权和查询处取值。于是整个原十次多项式有
$$
 \widehat{\mathcal H}(T)=jA(T)D(T)+Q(T)+\chi\hat k(T)^2,\qquad
 A(0)=0,\quad D(0)=1 .
 \tag{7}
$$
在独立呈示时先保 $H_0=n$；(7) 是模该行及原定义成立。可直接以 $U$ 的平方项回付：将 $\hat q=a\mathbf1+bU+I'e_i+B'e_b$ 原六个极化项展开，用 $j u_l=L_l,\ j v_l=J_l$ 后，原 $N(\hat q)$ 与 $jAD+Q$ 的差恰为 $b^2n$。若以候选 $V$ 代 $j^{-1}$，每项再带 (5) 的 $1-jV$ 与其有限幂差。故没有把完整 $H_0$ 或原真 Gram 换掉。

## 5. 低五 H 的精确恢复与高五 H 的普通回返

写 $G_0(T)=Q(T)+\chi\hat k(T)^2$，其常/一次项均为零。记 $[\,]_{\le5}$ 为截到五次，定义
$$
 D^\natural(T)=\sum_{h=0}^5(1-D(T))^h,\qquad
 A_*(T)=-j^{-1}[D^\natural(T)G_0(T)]_{\le5},\qquad
 a_*(T)=A_*(T)-u_i I'(T)-u_b B'(T).
 \tag{8}
$$
$DD^\natural=1-(1-D)^6\equiv1\bmod T^6$。所以 $[T^m](jAD+G_0)$，$1\le m\le5$，与 $[T^m](a-a_*)$ 的五个普通理想相等（附第 §4 的 $H_0$、原定义及 $j$ 候选费用）。正向是截取 $j^{-1}D^\natural(jAD+G_0)$；反向是乘 $jD$ 后截取。常项为零，令
$$
 C_m=[T^m](jA_*D+G_0),\qquad 6\le m\le10 .
 \tag{9}
$$
对每个剩余高系数，完整差为 $[T^m]jD(a-a_*)$ 与 $[T^m]b^2n$，加 (5) 及原查询/尺度误差。因此十一行精确等价于一条 $n$、五条原真实平移比较 $[T^m](a-a_*)$ 及五条 (9)。反向全部十一行保留原次数及其普通乘子。若保留坐标已由 $c,d$ 的位置定义了 $a$，这五条是必须施加的同点比较；仅当 $a$ 是独立坐标才可用 (8) 消去它，并将原 $c,d$ 定义改写为相应比较。没有减少真实余源的计数。

若取整张 $D(p)$ 的四参数、24/72 环境 54e645…，先恢复同一 $G,\chi,I',B',a,b$，其九条 $P$、四 mean、四 RNC 与尺度 $pz_*+2k_3^3\chi_*$ 均保持原值，十一条 $H$ 则由本篇 (8)–(9) 普通等价替换。整图 (5) 的普通来源使用了两节点，其中含原高 $H$；在改写模型时须先正向添加已由**全原理想**证明的 $jV=1$ 支持，再作 (7)–(9) 的双向替换。反向恢复全部原 $H$ 后该支持可按 (5) 撤除，故不是仅凭低 $H$ 先验认定 $j$ 是自由载体上的单位。没有将 $p=0$ 上的八次、$k_3$ 或任何有限长度结论迁到 $D(p)$。
