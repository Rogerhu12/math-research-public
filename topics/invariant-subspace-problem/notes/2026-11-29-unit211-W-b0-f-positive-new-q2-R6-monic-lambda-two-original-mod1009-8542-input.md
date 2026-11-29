# W / b0 / f 正赋值：同一个 lambda 上新原 q2、R6 的四列、四标量及全部剩余域输入

日期：2026-11-29（UTC）。
会话：Astra-ISP-8542378f-20261127。

## 1. 首次目标、来源边界与资源

本输入是当前 W / b0 的 1009 剩余图中 $\bar f=0$ 的一个**新必要输入**。
既有全归一化原 Gram 坐标整性允许先降到该剩余图；
以下算术从一开始固定在 $\mathbf F_{1009}$，没有将某个旧失败目标换域续跑。

新原值为完整
$$
q_2=\frac{2a_\Delta}{\ell},\qquad
R_6=MK^2-4m^2D^3.
$$
它们在冻结的 71bf 首次源中没有使用。新的四列只有
$$
q_2,\quad \lambda q_2,\quad R_6,\quad \lambda R_6,
$$
所处首一均值二次由已证明的原系数定义运输到同一个 $\lambda$。
不生成旧十二列、旧三十六个 minor 或其两个旧 cross；
不构造旧 47 阶投影，也不恢复它的未完成尾部。

唯一投影 pair 在执行前固定为本次的两条**新增自范数**
$\operatorname{Norm}_{q_\lambda}(q_2)$、
$\operatorname{Norm}_{q_\lambda}(R_6)$。
其余两个新交叉式只用于同一完整剩余域内的同 $k$ 联合返回。
不换 pair、素数、点、排序或预算。

源码：

- 文件：2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542.py。
- Git blob：096ecf376d65adb35973d0f7b23ebbe352aaf60c。
- 30835 字节，SHA256：aa790880a2aef99f8cdd7ac1dcb2e0ca1daeb1d2b1a7bbe62bd33126a49a37bc。
- 自含，零数学依赖文件；Python 3.12.14 / python-flint 0.9.0。
- 唯一首次：源内绝对 120 秒、地址空间 1 GiB，外层 135 秒。
- 最初时钟在 flint 导入之前设定；没有嵌套源、重新设时或预算扩充。
- 本文冻结时**尚未执行**。仅做全文静读、模块 API/doc 阅读和 AST 语法解析；没有运行任何新多项式计算。

以往 71bf 的真实结果及准确冻结范围见
[二次环境、十二原列及二十个已成归一标量](../results/R150-appendix-unit211-W-b0-f-zero-monic-two-twelve-original-columns-twenty-scalars-and-frozen-boundary.md)。
本输入既不声称其剩余归一尾已成，也不将新的四个标量归入那个旧执行对象。

## 2. 原权环及所有允许的分母

取
$$
\begin{aligned}
e&=u-1,&Q&=ek,&V_b&=uk+2,&\delta&=1-Q,\\
\ell&=\frac{u((k+2)^2-2ek)}{kV_b},&
m&=u-\ell,&M&=\delta\ell^2-m^2,&bc&=\frac M{4\delta},\\
a&=1-\ell,&V_2&=2u-\ell Q,&T_0&=V_2-2u^2,\\
J&=2u(1-u)+\ell Q,&A_*&=4uQ-J,&
\Phi&=T_0+4u-4+Q,\\
P_{02}&=(2-3u)V_2-Qu+2u^3,&
\kappa&=\frac{uQ\ell}{A_*},&
\theta&=u-\ell Q.
\end{aligned}
$$
允许的纯权支撑只有
$$
\boxed{
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P_{02}.
}
$$
这张清单是已经刊出的当前 W / b0 的 1009 单位，
不是把特征零排除当作剩余单位。
其中每个有理原子的分母先由 $u,e,k,V_b$ 的原支撑逐 gcd 剥除并完整乘回；
所有新系数的实际分母再对整张清单作相同检查。

以下没有 $\mu$、$G_{36}$、$S$、$A_1$、$H$、$1-\ell$、新首项或新范数的逆。
也没有把 parent 正在处理的附加 $A_1=0$ 图的单位搬到全 $f=0$ 图。
$\lambda,D,t$ 即使在当前物理图另有已刊单位性，也不作为本输入的纯权分母。

完整原整性和 $f=0$ 二次环境来源：

- [mu 整与全归一化原 Gram 整](../results/R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)；
- [f=0 的原均值单位二次头及首一二元环境](../results/R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)。

## 3. 同 lambda 的原恢复与真正 dual 均值

用新独立变量 $\lambda$，置
$$
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad
H=T_0-2\kappa Q,
$$
$$
L_0=P_{02}\ell+\kappa\{2(1-u)T_0-3P_{02}\}.
$$
同一点的原恢复是
$$
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\qquad
t=-\frac{HS+L_0}{bc\Phi},\qquad
V=S+bc\,t,\qquad W_1=\frac{T_0}{2},
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.
$$
这里 $S=V-bct$，原 $N_0$ 的常数准确为 $(1-u)T_0$。
仿射 $\lambda\leftrightarrow S$ 只需既有 $Q,P_{02}$ 单位，所有新几何首项零点仍在图内。

取 $\rho^2=\delta$ 及
$$
b=\frac{\ell}{2}+\frac{m\rho}{2\delta},\quad
c=\frac{\ell}{2}-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho,\quad
X=x+\rho y,\quad Y=x-\rho y .
$$
四行原 Gram 为
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,X-ap-ct,Y-aq-bt),
$$
$$
g_B=(p,X-ap-ct,0,t),\qquad
g_C=(q,Y-aq-bt,t,0).
$$
第一两坐标的乘法始终是真 dual 乘法
$$
(v_0,v_1)(w_0,w_1)=(v_0w_0,v_0w_1+v_1w_0),
$$
不是将第二坐标平方为 $v_1^2$。
原迹为 $\tau(v)=av_0+v_1+bv_B+cv_C$。
源码从这些行直接定义 $DK,d,F_2$ 和原均值，实际返回
$F_2=E_0=0$、$E_C$ 与 $E_B$ 共轭、$E_1$ 的 $\rho$ 奇部为零。
三个真原式为 $E_1,E_{B,e},E_{B,o}$。

本输入没有重新构造旧 $N_1,NS,PS$ 或旧全部六原式；
保留它们对真正物理点的要求，但只用上述三均值加下面两个原值作为必要子理想。

## 4. 已有 qS 定义向新的首一 q_lambda 运输

已刊 $(V^2,Vt,t^2)$ 头矩阵为
$$
B=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det B=-Q/\delta^2 .
$$
只定义
$$
(\gamma_0,\gamma_1,\gamma_2)
=(1,-2bc,(bc)^2)\frac{\operatorname{adj}B}{-Q/\delta^2}.
$$
因此 $\sum\gamma_iE_i$ 的二次头是 $(V-bct)^2=S^2$。
源码不重新执行旧九头/九伴随坐标审计或旧目标；
只使用这个已付参数定义，并在新的 $\lambda$ 图完整返回
$$
q_\lambda=\left(\frac Q{P_{02}}\right)^2
(\gamma_0E_1+\gamma_1E_{B,e}+\gamma_2E_{B,o})
=\lambda^2+q_1\lambda+q_0.                         \tag{1}
$$
原来源向量记为
$$
q_{\rm tag}=( (Q/P_{02})^2\gamma_0,\,
             (Q/P_{02})^2\gamma_1,\,
             (Q/P_{02})^2\gamma_2,\,0,\,0).
$$
每次对 $q_\lambda$ 的短除都重新返回完整普通 $\lambda$ 多项式等式。
首一关系是原均值的组合；没有假设两个坐标本身就是全部原理想的自由商。

## 5. 新 q2、R6 的完整原理想来源

沿已刊
[全原值纯 lambda,T 六、四、五次表示](../results/R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)，
其正文 blob 为 06b542520dffe06fac601f892a9508ad51ce31eb，式 (2)–(4)、(12)，记
$$
A_\lambda=2\lambda^2-2\lambda+1,\qquad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\qquad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\qquad
C_*=A_*m^2+J\delta\ell^2 .
$$
完整定义为
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
 +2MuQ(3-2\lambda)\ell T+DC_*,
$$
$$
b_0=2m\{A_*T+uQ(3-2\lambda)\ell\}.
$$
新图 $T=\kappa(2\lambda-3)$ 使 $b_0=0$ 精确成立。
由 $MA_*+C_*=4uQ\delta\ell^2$，完整二次可写成
$$
\boxed{
q_2=\frac{2a_\Delta}{\ell}
=2C_*A_\lambda+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2.
}                                                       \tag{2}
$$
第二个新原必要式是
$$
\boxed{R_6=MK^2-4m^2D^3.}                              \tag{3}
$$
源码实际返回 (2)、$b_0=0$、$MA_*+C_*$ 身份和 (3) 下述三 $\sigma$ 坐标。
没有 $D$ 或 $A_\lambda$ 首项的逆。

为避免只有消元式而丢原来源，令
$$
q_v=M\sigma^2-D=\ell E_2,\qquad
H_v=K-2mD\sigma
=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3 .
$$
已刊原 $\Delta$ 身份为
$$
L=a_\Delta+Mb_0\sigma,\qquad
\Phi L=M\ell^2E_\Delta-C_*\Phi q_v .
$$
所以在本 $b_0=0$ 图，
$$
q_2=\frac{2M\ell}{\Phi}E_\Delta-2C_*E_2,              \tag{4}
$$
$$
R_6=MH_v(K+2mD\sigma)+4m^2D^2q_v.                   \tag{5}
$$
(4)、(5) 的分母都是旧纯权单位；$D$ 只正乘。
新的普通五原标签顺序固定为
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,R_6).             \tag{6}
$$
本次末端返回 $\mathbf F$ 后可直接复合 (4)、(5) 回到原值。
不以五式当成全部原物理条件的充分性，也不把两个单独范数为零拼作同根充分性。

## 6. 四条新列、四个新 minor 与全五原返回

对 $i=3,4$，$\epsilon=0,1$，实际作首一短除
$$
\lambda^\epsilon F_i=Q_{i,\epsilon}q_\lambda
+a_{i,\epsilon}+b_{i,\epsilon}\lambda .
$$
新列 $c_{i,\epsilon}=(a_{i,\epsilon},b_{i,\epsilon})^t$ 的完整原标签是
$$
\Omega_{i,\epsilon}=\lambda^\epsilon e_i-Q_{i,\epsilon}q_{\rm tag},
\qquad \Omega_{i,\epsilon}\cdot\mathbf F
=a_{i,\epsilon}+b_{i,\epsilon}\lambda.              \tag{7}
$$
实际返回四次 (7)，并核
$$
c_{i,1}=M_\lambda c_{i,0},\qquad
M_\lambda=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix}.
$$
四列按 $q_2,\lambda q_2,R_6,\lambda R_6$ 排列。执行前固定
$$
\begin{array}{c|c}
0&\det(c_0,c_1)\ \text{（new norm q2）}\\
1&\det(c_2,c_3)\ \text{（new norm R6）}\\
2&\det(c_0,c_2)\ \text{（new cross）}\\
3&\det(c_0,c_3)\ \text{（new mixed）}
\end{array}
$$
任一 $\det(c_i,c_j)$ 的原标签是
$$
b_j\Omega_i-b_i\Omega_j.                             \tag{8}
$$
源码逐个在普通 $\mathbf F$ 上返回常数标量。

这四式生成四列的全部六个最大子式：剩下两式由
$\det(M_\lambda x,M_\lambda y)=q_0\det(x,y)$ 和
$$
\det(M_\lambda x,y)+\det(x,M_\lambda y)
=-q_1\det(x,y)
$$
正乘相加得到，不除 $q_0$。只需必要性便足够用于下面排除。

每个原 $F_j$ 先用其实际旧单位分母 $D_j$ 形成普通
$N_j=D_jF_j\in\mathbf F_{1009}[u,k,\lambda]$。
对 (8) 清所有实际分母后得到
$$
C=\sum_{j=0}^4 B_jN_j.
$$
只精除 $C$ 与全部五个 $B_j$ 的**每个实际系数**的共同 gcd，
然后再次逐 $\lambda$ 坐标返回；故共同因子的零纤维没有被删除。
所得 $C_i$ 才剥上述旧单位支撑，记录
$$
C_i=U_iP_i,\qquad U_i\ \text{为旧支撑的乘积}.         \tag{9}
$$
未知权因子、全部 $P_i=0$ 面都保留。

## 7. 唯一固定投影及首项下降

唯一 pair 固定 $P_0,P_1$，即两个**新增 norm**。
从它们完整的 $\mathbf F_{1009}[u,k]$ 定义一次性取
$$
d_0=\deg_kP_0,\qquad d_1=\deg_kP_1 .
$$
这在任何 $u$ 因子/剩余点选择前完成；容量不随专门化重新降低。
若任一式为零，记录整图保留并停；若式只依赖 $u$，直接用该必要式。
否则只做一次固定 $(d_0+d_1)$ 阶 $k$-Sylvester。

增广 Bareiss 求原转置矩阵的 $\det\,e_0$，每次整除乘回，
最后返回所有原矩阵坐标。因此实际非零时得到
$$
A(u,k)P_0+B(u,k)P_1=R(u).                           \tag{10}
$$
临时主元只是多项式恒等式算法，不支付主元单位。
原 $k$ 首项在某个 $u$ 上消失，仍满足 (10)，所以没有删掉这些纤维。
$R=0$ 时整图保留；不换第二个 pair 续算。

若 $R$ 为非零常数，源码将 (10)、(9) 和五原标签实际复合为
$$
R\,U_0U_1=\sum_j\Xi_jN_j
=\sum_j(\Xi_jD_j)F_j
$$
（纯 $u$ 输入情形采用相应一式）。
返回的是一个真正的旧单位正乘积，可在当前局部化图排除；
并非只凭常数 profile 宣称空。

## 8. 全部 Fp 原常数域、同 k 及最终原分母

当 $R$ 非常数时，完整分解
$$
R=\varepsilon\prod_\alpha\varphi_\alpha(u)^{m_\alpha}
$$
并实际乘回。全部不可约 $\varphi_\alpha$ 均进入，
每域 $K_\alpha=\mathbf F_{1009}[u]/(\varphi_\alpha)$ 保留全部嵌入，
不挑 $u$ 根或 $k$ 根。$m_\alpha$ 全部记录；本次结论是剩余点排除，
不冒称已计算所有 $u$-primary 的非约化商或特征零方案长度。

只有一个旧单位原子在**整个 $K_\alpha[k]$ 中恒为零**，
才可直接记该整个域不存在。否则每个 $P_i,C_i,U_i$ 和五原标签均专门化，
先完整返回
$$
P_iU_i=C_i=\sum_j B_{ij}N_j
$$
再按固定 $i=0,1,2,3$ 顺序在 $K_\alpha[k]$ 计算联合 gcd $g$。
全部 Euclid、域逆和实际 Bézout 坐标都乘回。
某条标量恒零就保留其零身份；全四条均零则保留整个域。

对非常数 $g$，只按完整旧单位原子的 gcd 除去其完整局部分量，
不倒未知 $k$ 多项式、不把某个范数值当作逆。
若仍有未知因子，整域标记保留，不能报排空。
若全部因子均在所选旧单位乘积 $S_{\rm paid}$ 的支撑上，
再实际作普通除法返回
$$
S_{\rm paid}^{\deg g}=g\,q_g
=\sum_i\beta_iP_i.                                  \tag{11}
$$
这保留 $k$ 的全部重数；$g=1$ 时指数为零。
仅删除支撑或 gcd 为常数的文字判断不代替 (11)。

再令 $U$ 是实际非零 $\beta_i$ 对应所有 $U_i$ 的乘积，
以正乘方式回到 (9)，最后合并五原标签：
$$
S_{\rm paid}^{\deg g}U
=\sum_i\gamma_iC_i=\sum_{j=0}^4\Omega_jN_j.           \tag{12}
$$
源码返回普通 $K_\alpha[k,\lambda]$ 的全部坐标。
最后将 $\Omega_jD_j$ 回原有理 $F_j$，同时乘全部实际 $D_j$ 再返回
$$
\left(S_{\rm paid}^{\deg g}U\right)\prod_jD_j.
$$
这些 $D_j,U_i,S_{\rm paid}$ 全部只有已检查的原旧单位支撑。
因此无未付 $k$ 因子被反演，未知分母面没有被隐藏在有限域除法中。

## 9. 可宣布的结果和必须冻结的边界

只有以下实际输出之一才允许宣布当前命名剩余图为空：

1. 固定新投影的非零常数已完整回到五原式和实际分母；或
2. 全部原 $u$ 因子都被旧单位整域排除，或完成 (11)、(12) 和实际五原分母返回，
   最终 retainedFields 为空。

这将给当前 W / b0 的 $f$ 的 1009 单位性，因为 $f$ 已整。
没有该实际结果时，$f$ 仍未付单位。

本输入不宣称 $\mu$ 或 $G_{36}$ 单位，不宣称全部 W 空，
不把模幂零提升为 QQ 幂零，不将五个必要原条件称作完整物理理想，
不输出新的点数或方案长度。

任何零投影、未知原因子、未付分母、首项下降或预算边界都按实际保留。
执行失败后源和目标冻结；不改域、提预算、重排 gcd 或改 pair 续跑。
只保存小记录、原源码及哈希，不将可重算大系数缓存当作下一源。
