# 真 W / b0 / f0：自由 ξ 的四个完整 N/P、二十列原呈示与显式单位三次头

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，无数学执行。** 本篇把四个完整 singleton N/P 保留在自由 $\xi=\sigma/\mu$ 上，加入真三个均值、真 N1、完整 NV 和原中心三矩。所有十个值在同一个首一二次环境中成为一次式，给精确 $2\times20$ 模呈示；每一原行及其基倍均有普通原多项式回返。

新增结果还包括完整 N 偶、奇部余式的显式 $\xi^3$ 单位头。因此可在原系数环上写一条真正首一 $\xi^3$ 关系，不需新的权或几何头逆。本文不据此把两变量联立商称为自由或全权有限，不预记矩阵秩或原支排空。

共同的完整 Gram 和四 N/P 定义引用[整 Gν 纯稿](R150-appendix-unit211-W-b0-f-zero-entire-Gnu-zero-four-complete-singleton-NP-and-twelve-column-original-model.md) §4–7（原对象 0e577f618d6084b79df45f8b1ab647a18cf008f4）的**未施加 Gν 的部分**。原二、三矩与完整 NV 引用[倒数 mu 原模型](R150-appendix-unit211-W-b0-f-zero-inverse-mu-two-dimensional-original-NV-third-moment-model.md)。本篇不施加 $G_\nu=0$，不重复该分支的已定义六行目标。

## 1. 原坐标、单位层次与同点 Pjet

系数域取 $\mathbb Q$ 或 $\mathbb F_{1009}$。令
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u[(k+2)^2-2ek]}{kV_b},\quad m=u-\ell,\quad \delta=1-Q,
$$
$$
M=\delta\ell^2-m^2=4bc\delta,\quad
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad W=T_0/2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
P=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad \kappa=\frac{uQ\ell}{A_*}.
\tag{1}
$$
纯权环 $\mathcal A$ 只局部化十八原单位
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P
\tag{2}
$$
及定义中已有的实际分母。本文没有加入新的未知权范数。

$\mu=2\lambda-3$ 在特征零由[旧整 W 的 lambda=3/2 原排除](R150-appendix-unit211-W-lambda-three-halves-complete-original-exclusion.md)支付；在特征1009只于真 f0 剩余图使用[新的 f–mu 赋值分离](R150-appendix-unit211-W-b0-mu-1009-valuation-separation-and-f-zero-two-units.md)。定义
$$
\nu=\mu^{-1},\quad \xi=\sigma/\mu,\quad
T=\kappa\mu,\quad w=\lambda-1-T,\quad
n=1+3\nu=2\lambda\nu.
\tag{3}
$$
这是原 mu 单位上的双向换元。当前原 $\lambda$ 单位还给 n 单位，但下面自由二元环境先不倒 n 或 $\nu$。

固定 T 的原 N0/Pjet 保持
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
P_{\rm err}=3L_P,\quad
L_P=P(T+\ell)+T_0S+bc\Phi t.
\tag{4}
$$
所以
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi},\qquad
P_{\rm err}=3bc\Phi(t-t_P).
\tag{5}
$$
定义纯权系数
$$
s_0=-\frac P{2Q},\quad s_1=\frac{(1-u)T_0-\frac32P}{Q},\quad
\omega_0=\frac12-\kappa,
$$
$$
\tau_0=-\frac{P\kappa+T_0s_0}{bc\Phi},\quad
\tau_1=-\frac{P\ell+T_0s_1}{bc\Phi},\quad
V_i=s_i+bc\tau_i.
\tag{6}
$$
则 $S=\mu s_0+s_1,\ t_P=\mu\tau_0+\tau_1,\ w/\mu=\omega_0+\nu/2$。这些恢复没有使用 NV、N1 或新增 N/P 关系。

## 2. 全部 Gram 行同缩放与十个完整值

记 $a_w=1-\ell$，取整个 $\rho^2=\delta$ 代数
$$
b_w=\ell/2+m\rho/(2\delta),\quad
c_w=\ell/2-m\rho/(2\delta),\quad p=1+\rho,\quad q=1-\rho .
$$
这里 $b_wc_w=bc$。双数乘法和原迹是
$$
(z_0,z_1,z_B,z_C)(y_0,y_1,y_B,y_C)
=(z_0y_0,z_0y_1+z_1y_0,z_By_B,z_Cy_C),
$$
$$
\tau(z)=a_wz_0+z_1+b_wz_B+c_wz_C,\qquad \mathbf1=(1,0,1,1).
\tag{7}
$$
在 $t=t_P$ 之后，置
$$
\bar t=\tau_0+\tau_1\nu,\quad \bar S=s_0+s_1\nu,\quad
\bar V=V_0+V_1\nu,
$$
$$
\bar x=\frac{(u-\ell Q)\bar V-mW\nu}{M},\quad
\bar y=\frac{\ell W\nu-u\bar V}{M},\quad
\bar X=\bar x+\rho\bar y,\quad \bar Y=\bar x-\rho\bar y,
$$
$$
\bar r_B=\bar X-a_wp\nu-c_w\bar t,\qquad
\bar r_C=\bar Y-a_wq\nu-b_w\bar t.
$$
四行全部除同一 $\mu$：
$$
\bar g_0=(0,0,\nu p,\nu q),\quad
\bar g_1=(0,-2\bar S,\bar r_B,\bar r_C),
$$
$$
\bar g_B=(\nu p,\bar r_B,0,\bar t),\quad
\bar g_C=(\nu q,\bar r_C,\bar t,0).
\tag{8}
$$
尤其 $\bar g_0=\nu g_0$，不是原 $g_0$。令
$\bar{\mathcal D}z=(\tau(\bar g_jz))_j$、
$\bar d=\bar{\mathcal D}\mathbf1$、
$\bar F_2=\tau(\bar d)=0$。

真 dual 均值的缩放是
$$
\bar E_1=2\tau(\bar g_0\bar g_1)-2\tau(\bar d\bar g_1)
-4\bar d_0\bar d_1+2\bar F_2\bar d_1.
\tag{9}
$$
两个 singleton 使用各自完整平方式
$\tau(\bar g_j^2)-2\tau(\bar d\bar g_j)-2\bar d_j^2+2\bar F_2\bar d_j$，
其共轭偶奇部为 $\bar E_{B,e},\bar E_{B,o}$。
三式都是原值除 $\mu^2$ 后的精确表达，独立于 $\xi$，对 $\nu$ 次数至多2。绝不把 (9) 替成普通 mean(1)。

使用完整
$$
\mathscr N_{\bar{\mathcal D}}(z)=
2\tau(\bar dz^2)-\bar F_2\tau(z^2)-4\tau(z)\tau(\bar dz)
+2\bar F_2\tau(z)^2+\tau(z\bar{\mathcal D}z).
$$
设 $\operatorname{Pol}_{\mathscr N}(x,y)=\mathscr N(x+y)-\mathscr N(x)-\mathscr N(y)$。固定 T 的原 N1 恰为
$$
\boxed{\bar N_1=
\operatorname{Pol}_{\mathscr N}(\bar g_0,\bar g_1)
-2P\nu(1+3\nu)(\omega_0+\nu/2).}
\tag{10}
$$
它是 $N_1|_{t_P}/\mu^3$，独立于 $\xi$，$\nu$ 次数至多3。目标项保留了固定谱 $w$；没有丢掉其它坐标中出现的 $+4\lambda L_P$ 桥。

原完整 N/P 的裸偶奇值由
$$
\mathscr N_{\bar{\mathcal D}}(\bar g_B)=N_e+\rho N_o,\quad
\mathscr P(\bar g_B)=P_e+\rho P_o,\quad
\mathscr P(z)=\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3
$$
定义。它们全在 $\mathcal A[\nu]$ 中，次数至多3。置
$$
h_0=\nu+\kappa/\ell,\qquad \gamma=m/\ell,\qquad
\alpha=h_0+\gamma\xi .
$$
四个完整原误差除 $\mu^3$ 后是
$$
\begin{aligned}
\bar F_{Ne}&=N_e-nP(\alpha^2+\delta\xi^2),&
\bar F_{No}&=N_o+2nP\alpha\xi,\\
\bar F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\xi^2),&
\bar F_{Po}&=P_o+P(3\alpha^2\xi+\delta\xi^3).
\end{aligned}
\tag{11}
$$
全部四式对 $(\nu,\xi)$ 总次数至多3。它们保同一 $\sigma$、同一 $\rho$ 双代数和同一 t，未选取彼此无关的根。

## 3. 原二、三矩和完整 NV 的自由 ξ 系数

原二矩给
$$
\boxed{
q_\nu=\nu^2+a\nu+\beta(\xi),\quad
a=\frac45,\quad
\beta=\frac15-\frac{2(\kappa^2+M\xi^2)}{5\ell},\quad
\mu^2q_\nu=-\frac25E_2.
}
\tag{12}
$$
因此
$$
\mathcal B=\mathcal A[\xi,\nu]/q_\nu
$$
确为 $\mathcal A[\xi]$ 上自由二生成代数，基 $1,\nu$。这里没有反演 $\beta$ 或其任意因子。

设
$$
K(\xi)=\frac{\kappa^3+3\kappa M\xi^2+2mM\xi^3}{\ell^2}.
$$
原中心三矩的全式为
$$
\bar E_3=\frac{E_{3,c}}{\mu^3}
=K(\xi)-\frac{1+6\nu+12\nu^2+7\nu^3}{2}.
\tag{13}
$$

完整 NV 可由倒数原模型的显示式直接定义。记
$$
U_2=u^2-\ell^2Q=M+2um,\quad
A(\xi)=\kappa+u\xi,\quad B(\xi)=2\kappa+2m\xi-\ell,
$$
$$
r(\xi)=\frac{\kappa^2+2m\kappa\xi-M\xi^2}{\ell^2},\qquad
g(\xi)=-\frac{u\kappa+U_2\xi}{\ell}.
$$
则
$$
\bar N_V=\frac{NV|_{t_P}}{\mu^3}=n_0+n_1\nu+n_2\nu^2,
$$
$$
n_0=2(ABV_0/\ell^2-rs_0),\quad
n_1=2[ABV_1/\ell^2-rs_1+\omega_0g+
(B/\ell)(u\omega_0-W\xi)],
$$
$$
n_2=g+uB/\ell=\frac{u(\kappa-\ell)-M\xi}{\ell}.
\tag{14}
$$
$n_0,n_1$ 对 $\xi$ 至多二次，$n_2$ 至多一次，故总次数至多3。特别整 $n_2=0$ 即 peer 的 $G_\nu=0$ 仍全部包含在本篇自由 $\xi$ 模型内；本篇不作该特化，也不反演 $n_2$。

## 4. 十个余式和全部系数的固定普通定义

十个值按以下顺序固定：
$$
\bar E_1,\bar E_{B,e},\bar E_{B,o},\bar N_1,
\bar E_3,\bar N_V,
\bar F_{Ne},\bar F_{No},\bar F_{Pe},\bar F_{Po}.
\tag{15}
$$
每个写成
$$
\bar F=c_3(\xi)\nu^3+c_2(\xi)\nu^2+c_1(\xi)\nu+c_0(\xi).
$$
三个均值取 $c_3=0$。所有 $c_j$ 由 (7)–(15) 有限定义，不含任意选根或解未知首项。

普通首一短除给
$$
Q_F=c_3\nu+c_2-ac_3,
$$
$$
A_F=c_0-\beta c_2+a\beta c_3,\qquad
B_F=c_1-ac_2+(a^2-\beta)c_3,
$$
$$
\boxed{\bar F=Q_Fq_\nu+L_F,\qquad L_F=A_F+B_F\nu.}
\tag{16}
$$
对所有三次值，$\deg_\xi A_F\le3,\ \deg_\xi B_F\le2$；
三个均值更有 $\deg_\xi A_F\le2$ 且 $B_F$ 为纯权式。
N1 的两个系数对 $\xi$ 都至多二次。任意实际降次均自动保持。

中心三矩的两个系数明确是
$$
A_3=K-\frac12+\frac{16}{5}\beta,\qquad
B_3^{\rm rem}=\frac72\beta-\frac{11}{25};
$$
完整 NV 的两个系数为
$$
A_V=n_0-\beta n_2,\qquad B_V=n_1-a n_2.
\tag{17}
$$
这些 A/B 标签只是余式的常数、一次系数，不与原 NV 两头 $A_v,B_v$ 混同。

## 5. 每个余式和基倍的普通原回返

以 F 表示未代 $t_P$ 的对应原值。三个均值取 $d=2$，其它七式取 $d=3$。按普通幂差取
$$
F(t,\sigma)-F(t_P,\sigma)=(t-t_P)D_tF.
$$
结合 (5)、(12)、(16)，得到
$$
\boxed{
\mu^dL_F=
F-\frac{D_tF}{3bc\Phi}P_{\rm err}
+\frac25\mu^{d-2}Q_FE_2.
}
\tag{18}
$$
没有 $G_\nu$ 项，因为本篇的 $\xi$ 始终自由。每个 $Q_F$ 和 $D_tF$ 都是普通差商或首一除法商，不除新头。

式 (18) 可以清成普通 $(\mu,\sigma,t)$ 多项式身份。对 $d=3$，$\deg_\xi c_2\le1,c_3\in\mathcal A$，所以 $\mu Q_F(\mu^{-1},\sigma/\mu)$ 普通；对三个均值，$d=2$ 且 $Q_F=c_2\in\mathcal A$。同时
$\mu^dA_F(\sigma/\mu)$ 与
$\mu^{d-1}B_F(\sigma/\mu)$ 都普通。最后只需乘原已付纯权分母，不新增 mu、xi 或谱头分母。

乘法基倍也明确记账。定义
$$
L_F^{[1]}=-\beta B_F+(A_F-aB_F)\nu.
$$
则
$$
\nu L_F=L_F^{[1]}+B_Fq_\nu,
$$
$$
\boxed{
\mu^{d+1}L_F^{[1]}
=\mu^dL_F+\frac25\mu^{d-1}B_FE_2.
}
\tag{19}
$$
由于 $\deg_\xi B_F\le d-1$，右端同样是普通原式。故二十列中的每列都能回到 F、$P_{\rm err}$、$E_2$ 的原分子，而非只在 qν 商中验证一个形式向量。

(18)–(19) 的普通延拓描述恒等式；在原商之间作倒数换元仍需已经支付的 mu 单位，不能据这些清幂式重开 mu0 图。

## 6. 精确二十列呈示与原支持局部化

以下 $R$ 指 §1 已固定 W / b0 / f0 坐标中的普通原环，在已付 $\mu$ 及全部原几何单位处局部化，但尚未施加 (20) 中的条件。明确取以下十二个原条件族：
$$
\mathcal J_{NP}=
(P_{\rm err},E_2,E_{3,c},NV,N_1,E_1,E_{B,e},E_{B,o},
F_{Ne},F_{No},F_{Pe},F_{Po}).
\tag{20}
$$
先用 $3bc\Phi$ 单位消 Pjet，再作 (3) 的 mu 单位换元。由 (12)、(16)、(18) 及其移项反向，
$$
\boxed{
R/\mathcal J_{NP}\simeq
\left(\mathcal A[\xi,\nu]/(q_\nu,L_1,\ldots,L_{10})\right)
[\text{全部原单位像}^{-1}].
}
\tag{21}
$$
其中右端特别保留 $\nu$ 的局部化，$\mu=\nu^{-1}$、$\sigma=\xi/\nu$。原 $\lambda,t,D,\sigma$、NV 两头等单位的像必须按原图保持；不将其未知范数加到裸 $\mathcal A$ 的单位表。

在未作这些几何局部化的自由二元环境中，完整模呈示是
$$
\boxed{
\mathcal M_{NP}=
\left[(A_i,B_i)^{\mathsf T},
(-\beta B_i,A_i-aB_i)^{\mathsf T}\right]_{i=1}^{10},
\qquad 2\times20.
}
\tag{22}
$$
任意环境元素唯一为 $c_0+c_1\nu$，因此理想的全部倍数由每个余式的两个基倍生成；(19) 同时记录其普通 qν 商。故 (22) 的 cokernel 精确等于未局部化的原值商，包含全部二次重根与幂零。

(20) 仅是准确列明的原条件族。当前完整物理系统若还保留原 $q_2$ 或其它必要式，应在同一点加入它的余式和基倍；本文不将 (20) 说成全部原问题的充分描述，也没有删除那些额外原条件。

每个固定合法权点与固定 $\xi$ 的域纤维，未局部化环境维数为2，所以其商和随后局部化的长度至多2。本文不因此断言整个正维权基上的物理商是有限或自由模。

## 7. 两个明确单位三次头及其适用含义

令
$$
c_M=\frac{2M}{5\ell},\qquad [\xi^2]\beta=-c_M.
$$
对任意总次数至多3的原值，(16) 给
$$
[\xi^3]A_F=[\xi^3]c_0+c_M[\xi]c_2,\qquad
[\xi^2]B_F=[\xi^2]c_1+c_Mc_3.
\tag{23}
$$
高于这些次数的系数严格为零。这里没有把未知的实际最高系数当作单位。

对两个完整 N 误差，裸 $N_e,N_o$ 独立于 $\xi$。直接由 (11) 得
$$
[\xi^3]c_{0,Ne}=[\xi^3]c_{0,No}=0,\qquad
[\xi]c_{2,Ne}=-6P\gamma,\quad [\xi]c_{2,No}=6P.
$$
因此
$$
\boxed{
[\xi^3]A_{Ne}=-\frac{12mMP}{5\ell^2},\qquad
[\xi^3]A_{No}=\frac{12MP}{5\ell}.
}
\tag{24}
$$
两式都是 (2) 中旧单位的乘积。$B_{Ne},B_{No}$ 的 $\xi$ 次数至多2，所以 (24) 同时是**完整** $L_{Ne},L_{No}$ 作为 $\mathcal A[\nu][\xi]$ 多项式的三次头，不只是一个分量的局部测试。

特别
$$
q_\xi^{(N)}=\frac{5\ell}{12MP}L_{No}
$$
是 $\xi$ 的真正首一三次，且 (18) 给其完整 N 奇部、原 Pjet、原二矩来源。原 $\mu^3q_\xi^{(N)}$ 的来源也已清成普通式。它给 $\mathcal A[\nu][\xi]/q_\xi^{(N)}$ 的自由三元环境，基 $1,\xi,\xi^2$；加入 qν 和其余原式后只称商，不假交换规则消元已成一组自由基，也不宣整个纯权基上已经有限。

因此全部常数列三次头的系数理想包含单位。但这**不等价于**两变量最高齐次理想为单位，不能用它删除在 $(\xi,\nu)$ 的其它方向上出现的头零。

为保留其余原头，若 $n_{e,3},n_{o,3},p_{e,3},p_{o,3}$ 是裸四值的 $\nu^3$ 系数，则
$$
\begin{aligned}
[\xi^2]B_{Ne}&=-3P(\gamma^2+\delta)+c_M(n_{e,3}-3P),\\
[\xi^2]B_{No}&=6P\gamma+c_M n_{o,3},\\
[\xi^3]A_{Pe}&=-P\gamma(\gamma^2+3\delta)-3c_MP\gamma,\\
[\xi^2]B_{Pe}&=-3P(\gamma^2+\delta)+c_M(p_{e,3}-P),\\
[\xi^3]A_{Po}&=P(3\gamma^2+\delta)+3c_MP,\\
[\xi^2]B_{Po}&=6P\gamma+c_M p_{o,3}.
\end{aligned}
\tag{25}
$$
这些均是完整定义系数，本文不反演其中任何未知式。尤其两矩阵列的任意共同头、范数头或结式头仍保全部零面。

## 8. 固定同根必要式与尚未付的头

令 $\omega=\nu+a/2$、$d_\omega=a^2/4-\beta$、
$C_i=A_i-aB_i/2$，则
$q_\omega=\omega^2-d_\omega$，$L_i=C_i+B_i\omega$。
矩阵 (22) 的190个二阶子式由以下100类生成：
$$
N_i=C_i^2-d_\omega B_i^2\ (10\text{项}),
$$
$$
X_{ij}=C_iB_j-C_jB_i,\qquad
Y_{ij}=C_iC_j-d_\omega B_iB_j\quad(i<j).
\tag{26}
$$
全部来源为
$$
N_i=(C_i-B_i\omega)L_i+B_i^2q_\omega,
$$
$$
X_{ij}=B_jL_i-B_iL_j,\qquad
Y_{ij}=C_iL_j-B_j\omega L_i+B_iB_jq_\omega .
\tag{27}
$$
其它子式只是正负号或 $d_\omega$ 倍，整个过程只乘而不除 $d_\omega$。结合 (18)–(19) 就是普通原来源；十行必须保持同一个二次代数，不能把范数各自的根拼接。

这些式子只是原必要式和完整模呈示的候选算术接口。本文没有实际构造这些行列式或计算其 gcd。只有包含新增完整 N/P 原行的目标才是本篇的新来源，原 NV/E3 两行的既有目标不因扩表而成为新门。

## 9. 与 σ-free 四次身份的衔接

另篇[五原 σ 消去与四次条件](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)已从完整 $F_{Pe},F_{Po},F_{No},E_2,E_{3,c}$ 给出不含 $\sigma$ 的普通恒等式 $C_{NP}$。原 Pjet 差商把它运为同点 $\lambda$ 次数至多四式，所有实际四次头零保留。

它可以与本篇的全自由 $\xi$ 模型同时使用；两者保持相同原 N/P 和矩来源。当前原 $\lambda$ 单位图上可用该四次精确替换 P 偶部，但不能只保单个四次而删掉其它 N/P 误差。本篇没有把四次非零、最高系数单位或完整原图空性作为已知。

本篇全部内容为纯证明，未执行新的系数生成、矩阵、投影、因式分解或整域目标。不施 Gν、JN、hatBN、Hmix 等额外支条件，不续任何冻结域；所有新实际输入须另行固定其原来源、目标及边界。
