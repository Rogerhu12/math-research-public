# W/b0 的整个 f 零剩余图：原均值单位二次头、首一 S 二次环境与六原十二列

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 范围与结论

本文根据完整原 Gram 定义重新写成独立纸面证明。它不是失联本地草稿的字节恢复，不包含新的数学执行，也不宣称已经排除整个 $f=0$ 剩余图。

沿已刊[全部归一化原 Gram 坐标整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)，当前 W/b0 的坐标均在所取 $1009$ 赋值环内。若 $v(f)>0$，其剩余点满足 $f=0$。以下在特征 $1009$ 的这个完整剩余图工作，保留全部 $\mu=2\lambda-3$ 零点和全部新首项零点。

取已付纯权单位的系数环 $A$；本证明实际只需下列原权量及原分母为单位：
$$
u,\ e=u-1,\ k,\ Q,\ \delta,\ \overline V,\ \ell,\ M,\ m,\
\Phi,\ P_{02},\ A_* .                                      \tag{1}
$$
没有使用 $G_{36}$ 的模 $1009$ 单位性，也没有反演 $1-\ell$、$\mu$、$S$ 或下文新线性系数 $H$。

结论是：在先消去原 $E_0,N_0,P_{\rm jet},b_0$ 的准确仿射图上，存在
$$
q(S)=S^2+q_1S+q_0\in A[S]                                  \tag{2}
$$
作为三条真正原均值的纯权线性组合。原六式商由真正自由二元环境 $A[S]/(q)$ 中的完整十二列精确呈示。每个固定权重的原六式纤维长度至多为 $2$；其后追加原关系或取已经定义的几何开集，不增大这个固定纤维长度。本文不给权重支持的有限性或空性，也不给未知矩阵轨道的计数。

## 2. 权量、完整二次代数与原 Gram

全部权量仍采用当前 W 定义：
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad
\overline V=uk+2,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
bc=\frac{M}{4\delta},\quad a=1-\ell,
$$
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,
$$
$$
\Phi=T_0+4u-4+Q,\qquad
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,
$$
$$
\kappa=\frac{uQ\ell}{A_*}.                                  \tag{3}
$$

在完整二次代数 $A_\rho=A[\rho]/(\rho^2-\delta)$ 中，令
$$
b=\frac{\ell}{2}+\frac{m\rho}{2\delta},\quad
c=\frac{\ell}{2}-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q_{\rm s}=1-\rho .
$$
为避免与首一多项式 $q(S)$ 混淆，下文用 $q_{\rm s}$ 表示第二 singleton 的原 $q$ 值。于是
$$
b+c=\ell,\quad bp+cq_{\rm s}=u,\quad
bc=\frac{M}{4\delta},\quad pq_{\rm s}=Q,\quad p+q_{\rm s}=2.
$$
$\rho,b,c,p,q_{\rm s}$ 都是 $A_\rho$ 中的单位；这只用 (1)，不选取 $\rho$ 的一个根。共轭记为 $\iota$，它交换 $b,c$ 及 $p,q_{\rm s}$。

原四行写成
$$
g_0=(0,0,p,q_{\rm s}),\qquad
g_1=(0,A_1,r_B,r_C),
$$
$$
g_B=(p,r_B,0,t),\qquad
g_C=(q_{\rm s},r_C,t,0),
$$
$$
r_B=X-ap-ct,\qquad r_C=Y-aq_{\rm s}-bt .
$$
完整 germ 乘法和迹是
$$
z\cdot z'=(z_0z'_0,\ z_0z'_1+z_1z'_0,\ z_Bz'_B,\ z_Cz'_C),
\qquad
\tau(z)=az_0+z_1+bz_B+cz_C.
$$
令 $\mathbf{1}=(1,0,1,1)$，$DK(z)_j=\tau(g_j\cdot z)$，
$d=DK(\mathbf{1})$，$F_2=\tau(d)$。完整原函数为
$$
N_4(z)=2\tau(d\cdot z^2)-F_2\tau(z^2)
 -4\tau(z)\tau(d\cdot z)+2F_2\tau(z)^2+\tau(z\cdot DK(z)),
$$
$$
P_2(z)=\tau\bigl((z-\tau(z)\mathbf{1})^3\bigr).                \tag{4}
$$
均值 $E_j$ 的平方项对 $j=1$ 必须取 $2\tau(g_0g_1)$，其余取 $\tau(g_j^2)$，再减 $2DK(d)_j+2(d^2)_j$、加 $2F_2d_j$。特别 $(d^2)_1=2d_0d_1$；本文没有使用旧错误 compact 平方。

## 3. f=0 上原 E0、N0、Pjet、b0 的单位仿射消元

记
$$
V=bX+cY,\qquad S=V-bc\,t .
$$
$f=0$ 时完整线性恢复给
$$
A_1=-2S,\qquad d=(u,-V-au,X,Y),\qquad F_2=0.
$$
原第一均值为
$$
E_0=T_0-2(bpX+cq_{\rm s}Y).
$$
因 $cq_{\rm s}$ 是单位，可精确消去 $Y$：
$$
Y=h_0-hX,\qquad
h=\frac{bp}{cq_{\rm s}},\qquad h_0=\frac{T_0}{2cq_{\rm s}}.   \tag{5}
$$
这是原 $E_0$ 的双向消元，不是只取一个必要分量。

在 (5) 上，令 $W_1=bpX+cq_{\rm s}Y=T_0/2$，
$W_2=bp^2X+cq_{\rm s}^2Y=2W_1-QV$。
从 (4) 直接得到
$$
N_4(g_0)=2W_2-4uW_1+2bcQt
        =2[(1-u)T_0-QS].                                   \tag{6}
$$
所以原 $N_0=N_4(g_0)=2\lambda P_{02}$ 恰等价于
$$
\lambda(S)=\frac{(1-u)T_0-QS}{P_{02}}.                      \tag{7}
$$
这里常数是 $(1-u)T_0$，不是 $(1-\ell)T_0$。

设 $P_{\rm jet}=3\tau((g_0-u\mathbf{1})^2(g_1-\tau(g_1)\mathbf{1}))$。
完整原极化给
$$
2P_{\rm jet}-3N_4(g_0)+6aP_{02}+3A_1T_0=6bc\,t\Phi .
$$
这也可由 (5) 后的直接展开
$$
\frac{P_{\rm jet}}3
=(1-u)T_0+(T_0-Q)V-aP_{02}+bc\,t(4u-4+2Q)
$$
以及 (6) 相减取得。将原目标 $P_{\rm jet}=3wP_{02}$、
$w=\lambda-1-T$ 和 (7) 代入，得到准确等价式
$$
(\ell+T)P_{02}=-T_0S-bc\,\Phi t.                           \tag{8}
$$

当前原 $b_0$ 为
$$
b_0=2m[A_*T+uQ\ell(3-2\lambda)]
   =2mA_*[T-\kappa(2\lambda-3)] .
$$
因 $2mA_*$ 已付，它恰等价于 $T=\kappa(2\lambda-3)$。置
$$
H=T_0-2\kappa Q,\qquad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
则 (7)、(8)、$b_0=0$ 合成
$$
t(S)=-\frac{HS+L_0}{bc\,\Phi},\qquad
T(S)=\kappa(2\lambda(S)-3),\qquad V(S)=S+bc\,t(S).           \tag{9}
$$
分母 $bc\Phi$ 已付；$H$ 和 $L_0$ 可任意为零，整个零面都保留。

最后由 (5) 得
$$
V=rX+V_0,\qquad
r=\frac{b(q_{\rm s}-p)}{q_{\rm s}}\in A_\rho^\times,\qquad
V_0=\frac{T_0}{2q_{\rm s}},
$$
故
$$
X(S)=\frac{S+bc\,t(S)-V_0}{r},\qquad Y(S)=h_0-hX(S).         \tag{10}
$$
(7)、(9)、(10) 把全部所需 Gram 坐标恢复为 $S$ 的仿射函数。
反向取 $S=bX+cY-bct$，即回 (5)–(10) 和原
$E_0,N_0,P_{\rm jet},b_0$；每一步都只消去一个旧单位系数。
特别没有假定 $\mu$ 为单位，也没有以 (9) 除 $H$。

## 4. 三条真均值的二次头是整个图的单位矩阵

先只作 (5)，把 $E_1,E_B,E_C$ 看作 $A_\rho[X,t]$ 中的普通多项式，尚不代 (9)。用
$$
d_1=-V-au,\quad A_1=-2V+2bct,\quad
r_B=X-ap-ct,\quad r_C=Y-aq_{\rm s}-bt
$$
可直接把完整均值写为
$$
E_1=2bp r_B+2cq_{\rm s}r_C-2uA_1
       -2br_BX-2cr_CY-4ud_1,
$$
$$
E_B=ap^2+2pr_B+ct^2-2apu-2pd_1-2ur_B-2ctY-2X^2,
$$
$$
E_C=aq_{\rm s}^2+2q_{\rm s}r_C+bt^2
       -2aq_{\rm s}u-2q_{\rm s}d_1-2ur_C-2btX-2Y^2 .
$$
于是它们关于 $(X^2,Xt,t^2)$ 的真实系数阵为
$$
B=
\begin{pmatrix}
-2(b+ch^2)&2bc(1-h)&0\\
-2&2ch&c\\
-2h^2&-2b&b
\end{pmatrix}.                                             \tag{11}
$$
其它各项对 $X,t$ 总次至多为 $1$。这里没有删去任何原式的低次项。

沿首行展开并合并，完整行列式为
$$
\det B=-8bc\,h(b+ch).
$$
再用 $h=bp/(cq_{\rm s})$ 和 $p+q_{\rm s}=2$ 得
$$
\det B=-\frac{16b^3p}{q_{\rm s}^2}\in A_\rho^\times.         \tag{12}
$$
因此这个头阵在整个命名图可逆；既不要求 $1-\ell\ne0$，也不增加新的权曲线开集。

定义三条完整原组合
$$
\begin{pmatrix}Q_{XX}\\Q_{Xt}\\Q_{tt}\end{pmatrix}
=B^{-1}\begin{pmatrix}E_1\\E_B\\E_C\end{pmatrix}.             \tag{13}
$$
它们分别为 $X^2,Xt,t^2$ 加上总次至多为 $1$ 的项，且反向
$(E_1,E_B,E_C)^t=B(Q_{XX},Q_{Xt},Q_{tt})^t$。
这是同一普通多项式环中的双向原身份。$B^{-1}=\operatorname{adj}(B)/\det B$ 只用 (12) 的旧单位，没有使用未验证的首项逆。

## 5. 首一 S 二次及共轭平均的纯权原来源

形成完整原组合
$$
Q_\rho=r^2Q_{XX}-2rbc\,Q_{Xt}+(bc)^2Q_{tt}.
$$
它的总二次部分严格为
$$
(rX-bct)^2=(S-V_0)^2.
$$
现在才代入 (9)、(10)。所有低次项仍至多为 $S$ 的一次项，因而得到
$$
q_\rho(S)=S^2+\alpha_1S+\alpha_0\in A_\rho[S].               \tag{14}
$$
其首项系数恰为 $1$，不涉及 $H$ 的首值。并且
$$
q_\rho=\Gamma_1E_1+\Gamma_BE_B+\Gamma_CE_C,\qquad
(\Gamma_1,\Gamma_B,\Gamma_C)
=(r^2,-2rbc,(bc)^2)B^{-1},                                  \tag{15}
$$
其中原式均指完成同一仿射恢复后的原式，三个 $\Gamma$ 只依权量，不依 $S$。

共轭 $\iota$ 固定 $S,t,\lambda,T,V$，交换 $X,Y$ 与两 singleton 标签。
它将 (15) 运输到同一个原均值理想，$\iota(q_\rho)$ 仍为首一 $S^2$。
因为 $2$ 可逆，令
$$
q(S)=\frac{q_\rho(S)+\iota(q_\rho(S))}{2}.                   \tag{16}
$$
$A_\rho=A\oplus A\rho$，共轭不变量恰为 $A$；所以 (16) 正是 (2) 的纯权首一二次。

令
$$
E_{B,e}=(E_B+E_C)/2,\qquad E_{B,o}=(E_B-E_C)/(2\rho).
$$
平均 (15) 等价于某个明确的纯权向量 $\gamma\in A^6$：
$$
q=\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o},\qquad
\gamma_4=\gamma_5=\gamma_6=0.                               \tag{17}
$$
例如 $\gamma_1$ 是 $\Gamma_1$ 的共轭平均，
$\gamma_2$ 是 $\Gamma_B+\Gamma_C$ 的共轭平均，
$\gamma_3$ 是 $\rho(\Gamma_B-\Gamma_C)$ 的共轭平均。
这些定义保留完整原乘子，全部分母只来自 (1)、(12) 和 $2$；
没有用“头阵可逆”省略原理想来源。

## 6. 六条完整原值、真正自由二元环境与十二列

在上述同一点恢复中定义
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad
w=\lambda-1-T,
$$
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02},
$$
$$
NS=bN_4(g_B)+cN_4(g_C)
       -2\lambda P_{02}(\ell+2T+A_\lambda),
$$
$$
PS=bP_2(g_B)+cP_2(g_C)
       -P_{02}(\ell+3T+3A_\lambda+B_\lambda).
$$
全六式固定为
$$
F=(E_1,E_{B,e},E_{B,o},N_1,NS,PS)\in A[S]^6,\qquad
I_6=(F_1,\ldots,F_6).                                      \tag{18}
$$
它们来自完整 (4)，不以个别 norm 或不同根的值代替原式。
由仿射恢复可直接知其 $S$ 次数上界为 $(2,2,2,2,3,3)$；
以下精确呈示并不依赖这些次数恰取到上界。

由 (17)，$q\in I_6$。逐条作普通首一除法：
$$
F_i=Q_iq+a_i+b_iS,\qquad Q_i\in A[S],\quad a_i,b_i\in A.
$$
令 $R_i=a_i+b_iS$，则
$$
I_6=(q,R_1,\ldots,R_6).                                    \tag{19}
$$
两向来源明确为 $R_i=F_i-Q_iq$、$F_i=R_i+Q_iq$ 及 (17)。

现在 $\mathcal E=A[S]/(q)$ 确实是以 $(1,S)$ 为基的自由二元 $A$ 代数；此处的自由性仅指首一多项式环境，绝不指原六式商自由。
乘 $S$ 的真实矩阵为
$$
M_S=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix},\qquad
M_S^2+q_1M_S+q_0I=0.
$$
因此原理想像由六对列完整生成：
$$
c_i=\binom{a_i}{b_i},\qquad
M_Sc_i=\binom{-q_0b_i}{a_i-q_1b_i},\qquad 1\le i\le6.       \tag{20}
$$
这是十二列，不能只取其中一列或六个 norm 代替完整呈示。

具体地，若把 (17) 的六原标签记为 $\gamma$，第一列的普通原标签为
$$
e_i-Q_i\gamma,
$$
第二列的普通原标签为
$$
S(e_i-Q_i\gamma)-b_i\gamma,
$$
因为完整身份为
$$
S R_i-b_iq=-q_0b_i+(a_i-q_1b_i)S.
$$
更高 $S$ 倍由 $M_S^2+q_1M_S+q_0I=0$ 自动进入同一列模。
故有准确的 $A$ 模同构
$$
A[S]/I_6\ \cong\
\operatorname{coker}\!
\begin{pmatrix}
a_1&-q_0b_1&\cdots&a_6&-q_0b_6\\
b_1&a_1-q_1b_1&\cdots&b_6&a_6-q_1b_6
\end{pmatrix}.                                             \tag{21}
$$
没有额外的交换、结合或 confluence 假设；所有运算在真实首一一元商中进行。

## 7. 固定纤维长度与后续边界

对任一符合 (1) 的固定剩余权点，将 $A$ 映到其剩余域 $K$。
$\mathcal E\otimes_AK$ 的维数恰为 $2$，故 (21) 的固定权商满足
$$
\dim_K K[S]/(F_1,\ldots,F_6)\le2.                            \tag{22}
$$
这个结论保留双根与全部非约化结构。随后追加完整个别 N/P、NV 或其它同点原关系，只给这个有限代数的商；在固定纤维内局部化到原几何单位，也只删去 Artin 直和分量，所以长度不增。

(22) 是已经明确定义的 $S$ 比值坐标纤维界。若显式保留两个 $\rho$ 标签分支，其代数扩张另有至多 $2$ 的因子；恢复 $U_0$ 三次尺度也必须单独说明。本文不将这些坐标自动识别为完整矩阵轨道，不声称未知第五列或相似类的全局点数。

在权环尚有两个自由参数时，首一二次只给相对有限环境，不排除权曲线或更大权支持。本文既未计算十二列的新 minor，也未证明其生成单位理想；因此不能据此宣布 $v(f)>0$ 不可能。任何后续固定同 $S$ 的原 minor、原正目标或整常数域返回，均须作为真正新的输入，保持 (18) 的完整来源与全部头零。

本证明无需重新执行旧 $f=0$ 特征零消元、旧 $G_{36}$ 门、任何旧投影或 $\mu$ 正阶输入。它在当前已付权图上独立提供可直接引用的首一二次和完整十二列接口。
