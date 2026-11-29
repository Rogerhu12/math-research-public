# R150：W/b0 固定 T 的 N1 斜率之 1009 赋值分离、特征零单位与完整原运输

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，无新增数学执行。** 新的整斜率零支 C88 原排除与已有的同点整性、全部旧单位及两个 NV 头的赋值分离相结合，给任意当前特征零 W/b0 原点及任一1009延拓赋值：
$$
\boxed{\min\{\nu(f),\nu(\widehat B_N)\}=0.}
\tag{1}
$$
约定 $\nu(0)=+\infty$。固定 T 的完整 N1 斜率、对应谱仿射坐标以及 N1 常数项都因此在整个 f0 原商中成为单位。本文逐项核对 C88 输入的条件单位像，并给同一原 N1 的普通消 t 公式；不将一般多元模空性直接提升为特征零空性。整个 f0、W 及普通 Hilbert ISP 仍未关闭。

## 1. 原坐标、斜率与已付普通恒等式

固定原 $p+q=2$ 规范及方向
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
$$
$$
\rho^2=\delta,\qquad
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma .
\tag{2}
$$
纯权定义与此前完全相同：
$$
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
bc=\frac{M}{4\delta},\quad V_2=2u-\ell Q,\quad T_0=V_2-2u^2,
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
\Phi=T_0+4u-4+Q,\qquad
\kappa=\frac{uQ\ell}{A_*},\quad
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T .
\tag{3}
$$
在 f0 恢复环中置
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad W=T_0/2,\quad
g_P=P(T+\ell)+T_0S,\quad L_P=g_P+bc\Phi t .
\tag{4}
$$
[固定 T 的完整 N1/NV 原身份](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)已给
$$
P_{\rm err}=3L_P,\qquad
\boxed{N_1-2eE_1=\widehat A_N+\widehat B_Nt,}
\tag{5}
$$
其中 $E_1$ 是真正 dual 交叉均值。其完整 $4\lambda L_P$ 桥已吸收到固定 T 的 $\widehat A_N,\widehat B_N$，不能换成消去 P-jet 后的另一斜率 $B_N$。

为锁定完整原定义，令 $a=1-\ell$，
$$
U_{20}=\frac{V_2S^2-2uWS+\ell W^2}{M},\quad
S_{20}=\frac{uQS^2-2\ell QWS+(2\ell-u)W^2}{M},
$$
$$
c_E=\ell T_0+8uS-2U_{20},
$$
$$
\widehat A_N=
4(S_{20}-uU_{20}+aQS-SW+aeT_0-\lambda wP)-2ec_E.
\tag{6}
$$
本篇的仿射原量为
$$
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M,\qquad
\mathcal B=mP\lambda+C_N=\delta\widehat B_N ,
$$
$$
z_N=\frac{\mathcal B}{mP}=\lambda+\frac{C_N}{mP}.
\tag{7}
$$
所有这些式子在任意 W/b0 整点都可按 (3)、(4)、(6) 取值；只有将它们与完整原 N1 识别时才使用 f0 的恢复。$\widehat A_N$ 对 $\lambda$ 至多二次，$\widehat B_N$ 至多一次。

## 2. 新模排除及实际用了哪些单位

[整个固定 T–N1 斜率零支的 C88 九原排除](R150-appendix-unit211-W-b0-f-zero-entire-fixed-T-N1-slope-zero-C88-nine-original-exclusion.md)来自唯一源
87d8cf0f6effcbc5af8dac3b2742923dbbb10e8f，
SHA256 为 8cf9681487d4a3deffb2183f1a2df461441d8e435a062aa39d4630ad9c99c784。
源码先登记于4fb6c3b3c62c9fd01fb7e90178ceb4654d59146a；实际执行读取03926577022bb87633cb0639bacd590bb4bd725d，
UTC 06:05:31.355135—06:05:51.877353，20.522187962000316秒，exit0。
本文不重算任何阶段。

该次完整九原为
$$
E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,\mathcal B .
\tag{8}
$$
P-jet 已用旧 $bc\Phi$ 恢复同一个 t；$H$ 是原二、三矩的普通组合。泛域最终九原乘子给必要式 $C_{88}(e)$，其完整因子次数及原重数为
$$
1^2,\ 1,\ 1^3,\ 1^3,\ 1,\ 3^2,\ 4^2,\ 4,\ 60.
\tag{9}
$$
九个完整常数域全部返回普通九原加 $\phi_i$。按源码索引，2、3、6域分别返回完整已付支撑的 $S^2,S,S$，其余六域返回1。最终左边仍含实际普通分母 $D_*$；不能将这些回执都误称为裸目标1。

因此模结论准确是当前原单位图上
$$
\boxed{(I_{\rm phys},f,\mathcal B)=(1).}
\tag{10}
$$
其纯权单位清单为
$$
\mathcal S=\{u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P\}.
\tag{11}
$$
此外该输入确实保留 $D,\sigma,K_3,\lambda,t$ 以及
$$
\mathfrak a=T+u\sigma,\qquad
\mathfrak b=2T+2m\sigma-\ell\mu
\tag{12}
$$
的原单位。由于本次有三个正支撑目标，本文不将 (10) 扩称为只局部化十八个权量的更大环结论，也不省略条件单位像的付款。

(10) 是完整理想身份：每域返回使 $\phi_i$ 在原商中为单位，泛终端使 $\prod\phi_i^{m_i}=0$；保留 (9) 的全部重数后，一个单位为零，故商为零。任意特征1009扩域都保持这个身份。

## 3. 同点整性与全部剩余单位

固定 $\nu(1009)>0$ 的延拓赋值，记其赋值环为 $\mathcal O_\nu$、剩余域为 $\mathbf k_\nu$。

[一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)和[完整归一 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)已经使同一点的全部所用归一坐标整，包含 $f,\lambda,T,\sigma,t,w$ 及完整 Gram 各项。整个[原 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)支付 (11)、$D,\sigma,K_3$ 的1009单位性。这里
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\quad
K_3=\ell^2B_\lambda-3\ell TA_\lambda+2T^3,\quad
H=K_3-2mD\sigma .
\tag{13}
$$
[lambda 正阶排除](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)给 $\nu(\lambda)=0$，[t 正阶的完整原均值与 jet 排除](R150-appendix-unit211-W-b0-entire-t-positive-exclusion-and-original-t-1009-unit.md)给 $\nu(t)=0$。这些是剩余单位结论，不是从特征零非零性猜出的保持。

若 $\nu(f)>0$，[第一 NV 头](R150-appendix-unit211-W-b0-first-NV-head-1009-valuation-separation-and-characteristic-zero-exclusion.md)及[第二 NV 头的赋值分离](R150-appendix-unit211-W-b0-Bv-head-1009-valuation-separation-and-characteristic-zero-exclusion.md)进一步给
$$
\nu(\mathfrak a)=\nu(\mathfrak b)=0.
\tag{14}
$$
两条来源均使用正确的 dual 均值及真原 N1；不恢复已撤回的 e207 结论。

由 $\rho^2=\delta$、$pq=Q$、$bc=M/(4\delta)$，原 $\rho,p,q,b,c$ 亦各为单位。所有原迹、dual 乘法、N/P 与 jet 身份可在同一个剩余域中取值。所有 (6)、(7) 的分母属于 (11)，所以 $\mathcal B,\widehat B_N,\widehat A_N,z_N$ 都整。本篇无需使用 $\mu$ 的新单位结论。

## 4. 假设斜率正阶时，条件单位像全部由原点支付

反设
$$
\nu(f)>0,\qquad \nu(\mathcal B)>0.
\tag{15}
$$
取同一点的剩余，省略横线。此时 $f=\mathcal B=0$，(11)、(13)、$\lambda,t$ 与 (12) 都非零。

旧单位 $mP$ 给同一点的唯一恢复
$$
\lambda=\lambda_N=-\frac{C_N}{mP}.
\tag{16}
$$
所以源中的 $D_N=D(\lambda_N)$ 就是此原点的 $D$，必非零。其原差商
$$
D-D_N=\frac{\mathcal B}{mP}
\big[(2\ell-4\kappa^2)(\lambda+\lambda_N)-2\ell+12\kappa^2\big]
\tag{17}
$$
没有引入新的全图单位。源先用 (17) 支付该分支的实际 $D_N$ 分子，才使用它的逆；这与本点的旧 D 单位完全相容。

原 $H=0$ 随后给
$$
\sigma=\sigma_N=\frac{K_3(\lambda_N)}{2mD_N}.
\tag{18}
$$
原 P-jet 同时给
$$
t=t_N=-\frac{P(T+\ell)+T_0S}{bc\Phi}\bigg|_{\lambda_N}.
\tag{19}
$$
(16)—(19) 全来自同一个原点，故其 $\lambda_N,t_N,\sigma_N,K_N,\mathfrak a_N,\mathfrak b_N$ 都正好是第3节已经支付的原单位。源中各像的实际分母只含 (11) 及已由 (17) 支付的 $D_N$，因此这些像的分子亦非零。这里没有反演未知范数，也没有从“非零多项式”推断其在当前根非零。

完整原均值、N1、NV、q2、二三矩取剩余后给 (8) 同时为零。特别第一个纯权种子的原倍
$$
\widehat A_N(\lambda_N)=
N_1-2eE_1-\mathcal B
\left(\frac{t}{\delta}+\frac{Q_A}{mP}\right)
\tag{20}
$$
使用普通 $\lambda$ 差商 $Q_A$，正是新源中的同点恢复。其余六个种子的 $\lambda,\sigma$ 双差商也使用 (17)、(18) 的同一个点。

故 (15) 确实给出 (10) 所排图的一个点，其所有实际正支撑均非零。代 (10) 的完整原身份得到 $1=0$，矛盾。

由于 $\nu(f),\nu(\mathcal B)\ge0$ 且 $\delta$ 是单位，得到
$$
\boxed{\min\{\nu(f),\nu(\mathcal B)\}
=\min\{\nu(f),\nu(\widehat B_N)\}=0.}
\tag{21}
$$
这涵盖原量恰等于零、赋值为正无穷的情形。

## 5. 特征零原商及另两个准确单位

若特征零规范原点满足 $f=\mathcal B=0$，[整 b0 的规范 Artin 包络](R150-appendix-unit211-W-entire-b0-23088-normalized-Artin-length.md)使所用归一比值、Gram 和值坐标定义于有限数域；$\rho$ 与原尺度只再需已列首一恢复。取任一1009上的素理想就违反 (21)。

于是特征零当前有限生成有理原单位环的商加 $(f,\mathcal B)$ 后没有复点。弱 Nullstellensatz 与忠实平坦基变换给
$$
\boxed{(I_{\rm phys},f,\mathcal B)=(1).}
\tag{22}
$$
因此整个特征零 f0 原商中，$\mathcal B,\widehat B_N,z_N$ 都是单位。该陈述保全部幂零厚度，没有声称打印出新 QQ 单位乘子。特征1009的相同单位结论直接来自 (10)。

在两个特征的完整 f0 原商中，(5) 给
$$
\widehat A_N=-\widehat B_Nt.
\tag{23}
$$
$t$ 及 $\widehat B_N$ 均已支付，所以 $\widehat A_N$ 也为单位。对赋值点有更准确的同点版本：只要 $\nu(f)>0$，先由 (21) 得斜率单位，再将 (5) 在 f0 剩余中使用，得到
$$
\boxed{\nu(\widehat B_N)=\nu(\mathcal B)
=\nu(z_N)=\nu(\widehat A_N)=0.}
\tag{24}
$$
$\widehat A_N$、$z_N$ 本来整，因此还分别有
$\min\{\nu(f),\nu(\widehat A_N)\}=
\min\{\nu(f),\nu(z_N)\}=0$。

这些结论不使 $C_N$、消 P-jet 后的 $B_N$ 或 $J_N=mP-M\Phi$ 成为单位。原 $J_N$ 的29次未完成域仍冻结；(24) 不恢复它的任何计算。

## 6. 已付 N1 斜率的同点双向原运输

现在可以在完整 f0 原商中使用
$$
t=-\widehat A_N/\widehat B_N .
\tag{25}
$$
令 $\mathcal E=N_1-2eE_1=\widehat B_Nt+\widehat A_N$。对于任一原条件
$G(t)=\sum_{j=0}^dG_jt^j$，固定
$$
G^\natural=\sum_{j=0}^dG_j\widehat B_N^{d-j}(-\widehat A_N)^j.
$$
普通幂差直接给
$$
\boxed{
\widehat B_N^dG-G^\natural
=\mathcal E
\sum_{j=1}^dG_j\widehat B_N^{d-j}
\sum_{r=0}^{j-1}(\widehat B_Nt)^{j-1-r}(-\widehat A_N)^r .
}
\tag{26}
$$
在除斜率之前这已经是普通恒等式。现在用 (21)、(22) 的完整单位来源，(26) 给原条件族的双向理想消元，所有零头及非约化结构保留。选择 $\mathcal E,E_1$ 与选择 $N_1,E_1$ 等价，因为它们只差普通行运算。

例如同一原 P-jet 的新剩余条件为
$$
L_P^\natural=\widehat B_N g_P-bc\Phi\widehat A_N
=\widehat B_NL_P-bc\Phi(N_1-2eE_1).
\tag{27}
$$
它对 $\lambda$ 至多二次，保原 P-jet 行。其它真均值及全部完整 N/P 都仍须按 (26) 加入；本文不以必要子族的呈示宣称物理充分性。

原 $t$ 的单位像在 (25) 后由 (23) 的 $\widehat A_N$ 支付。其余旧几何单位同样按同点像运输；它们不是裸纯权环上的新全局单位。本文完成的是这一个实际原斜率及其准确单位后果，不是一般 f0 排空。

## 7. 执行边界

本文仅组合已经完成的原证明与 C88 的唯一实际返回。没有执行投影、gcd、矩阵、域因子、单位逆或任何数学源码，也没有重跑已完成的 hatBN、mu0 或冻结 JN/beta-g0 尾。

新的可用单位是当前 f0 的 $\widehat B_N,\mathcal B,z_N,\widehat A_N$，以及任意 $\nu(f)>0$ 原点的准确剩余版本 (24)。其它原条件与 ordinary ISP 完成标准继续保留。
