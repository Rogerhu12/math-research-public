# 正确 Phi / beta 零面：完整 singleton N/P 的四条中心三次与整 Hmix 十原值模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：已证明，纯代数推导，无新执行。**
本篇加入当前七原理想没有包含的四条完整 singleton 谱误差：N、P 各自的偶部和奇部。
在正确 beta 中心图上，四误差的总 $(\zeta,t)$ 次数均至多三。
经真正均值的两步普通回代，在整个 $H_{\rm mix}=0$ 上，每条都可替为至多三次的同一 $\zeta$ 多项式。
这给原七式加四条完整 singleton 条件的准确十值单变量模型，保全部头退化和重数。

本篇不宣称新三次非零、互素或给单位，不执行旧 cofactor、同 Q gcd 或整 Hmix 的冻结尾。
新内容是完整 even/odd 四原来源及其同点三次压缩；不是重报旧低 D 次 N/P 或第二头 odd 八列。

## 1. 登记对比与准确原范围

已刊[完整个别 N/P 与 I10](R150-appendix-unit211-Phi-zero-corrected-individual-NP-full-NV-I10-and-two-decics.md)在一般正确 Phi 图给 $D$ 正乘的 $N_{\rm low},P_{\rm low}$。
[两个直接奇部范数](R150-appendix-unit211-general-original-odd-NP-two-direct-sextic-norms.md)给无 $D$ 逆的必要范数，但保持其同根限制。
[第二 NV 头 odd N/P 八列](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-complete-odd-NP-eight-columns-and-two-original-sextics.md)只加入两个完整误差的奇部，使用当时的四元环境及固定四列 cofactor。

本篇继续[中心化真实三均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)和[整 Hmix 六值精确商](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)。
它同时保留 singleton 偶、奇四原式，在当前 beta 零图上先作 ordinary $t$ 降次，再进入整个 $H_{\rm mix}=0$；没有使用上述旧 cofactor 输出或其系数。

系数环取这两篇相同的已付权环 $\mathcal A$。明确记号为
$$
s=u-1,\quad \delta=1-Q,\quad
L=Q-2s(s-1),\quad \ell=L/Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,
$$
$$
bc=M/(4\delta),\quad J=Q-4s^2,\quad
T_0=-Q-4s,\quad P_{02}=2sL,\quad
P_\Delta=JL-2s(2u-3)T_0.
$$
仅使用已刊原权单位，包含已证的 $u$、$P_\Delta$、$Q+2s^2$。
物理 $D$、$t$、$\lambda$、$H$、所有新三次头均不反演。

当前七原理想是
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})
\subset\mathcal A[\zeta,t].
                                                                    \tag{1}
$$
$E_1$ 始终是真 dual 交叉均值，不是普通 mean(row1)。

## 2. 同一点的完整 Gram 与五条 singleton 迹

设 $\rho^2=\delta$，
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad
c=\frac\ell2-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho,\quad a=1-\ell.
$$
于是 $p+q=2$、$pq=Q$、$bp+cq=u$。
记 $X=x+\rho y$、$Y=x-\rho y$，完整四行是
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad
g_C=(q,r_C,t,0),
$$
$$
r_B=X-ap-ct,\qquad r_C=Y-aq-bt.
                                                                    \tag{2}
$$
乘法的 dual 一次坐标是 $(vw)_1=v_0w_1+v_1w_0$。
以
$$
\tau(v)=av_0+v_1+bv_B+cv_C,\quad
DK(v)_i=\tau(g_iv),\quad d=DK\mathbf1=(u,d_1,X,Y),
$$
为原迹与原 Gram 算子，其中 $\tau(d)=2f$、$\tau(g_B)=X$、$\tau(\mathbf1)=1$。

以下五条都是直接普通乘法身份：
$$
B_2:=\tau(g_B^2)=ap^2+2pr_B+ct^2,
$$
$$
B_3:=\tau(g_B^3)=ap^3+3p^2r_B+ct^3,
$$
$$
D_B:=\tau(dg_B)=(au+d_1)p+ur_B+cYt,
$$
$$
D_{B,2}:=\tau(dg_B^2)=(au+d_1)p^2+2upr_B+cYt^2,
$$
$$
K_B:=\tau(g_BDK(g_B))
=A_1p^2+2ct\{pY+qX-aQ-ut\}.                               \tag{3}
$$
最后一式可完全从三个实际分量核出：
$$
(DK(g_B))_0=cqt,\quad
(DK(g_B))_1=A_1p+cr_Ct,\quad
(DK(g_B))_C=aQ+qr_B+pr_C.
$$
因此
$$
K_B=A_1p^2+2ct(aQ+pr_C+qr_B).
$$
代入 (2)，括号化为 $pY+qX-aQ-ut$，因为 $bp+cq=u$。
这里没有用任何均值为零，也没有省略所谓低阶 DK 项。

完整 N/P 值因而有紧凑普通表示
$$
\boxed{
N_B:=N_4(g_B)
=2D_{B,2}-2fB_2-4XD_B+4fX^2+K_B,
}
$$
$$
\boxed{
P_B:=P_2(g_B)=B_3-3XB_2+2X^3.
}                                                                   \tag{4}
$$
它们分别来自
$$
N_4(v)=2\tau(dv^2)-2f\tau(v^2)-4\tau(v)\tau(dv)
       +4f\tau(v)^2+\tau(vDK(v)),
$$
$$
P_2(v)=\tau((v-\tau(v)\mathbf1)^3).
$$
完整 $N_C,P_C$ 由 $\rho\mapsto-\rho$ 共轭得到。公式 (3)、(4) 保真 dual 乘法，尤其保留 $-2fB_2$ 与 $+4fX^2$ 两项。

## 3. 四条完整 singleton 误差，不只取奇部

正确第二 NV 头上，同一点 singleton 值为
$$
h=\alpha-\rho\sigma,\qquad
k=\alpha+\rho\sigma,\qquad \alpha=\lambda-\frac12 .
                                                                    \tag{5}
$$
完整四个原谱误差是
$$
\mathcal E_{N,B}=N_B-2\lambda P_{02}h^2,\qquad
\mathcal E_{N,C}=N_C-2\lambda P_{02}k^2,
$$
$$
\mathcal E_{P,B}=P_B-P_{02}h^3,\qquad
\mathcal E_{P,C}=P_C-P_{02}k^3.                              \tag{6}
$$
把 $N_B=N_e^0+\rho N_o^0$、$P_B=P_e^0+\rho P_o^0$ 按完整二次代数分量写出，定义
$$
\begin{aligned}
F_{N,e}&=N_e^0-2\lambda P_{02}(\alpha^2+\delta\sigma^2),\\
F_{N,o}&=N_o^0+4\lambda P_{02}\alpha\sigma,\\
F_{P,e}&=P_e^0-P_{02}(\alpha^3+3\alpha\delta\sigma^2),\\
F_{P,o}&=P_o^0+P_{02}(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}                                                       \tag{7}
$$
准确恢复为
$$
\mathcal E_{N,B}=F_{N,e}+\rho F_{N,o},\quad
\mathcal E_{N,C}=F_{N,e}-\rho F_{N,o},
$$
$$
\mathcal E_{P,B}=F_{P,e}+\rho F_{P,o},\quad
\mathcal E_{P,C}=F_{P,e}-\rho F_{P,o}.                       \tag{8}
$$
$2$、$\rho$ 都是当前二次扩张中的单位，$\rho^{-1}=\rho/\delta$。
故 (6) 与 (7) 在整个扩张上双向等价，保两个嵌入和非约化原权纤维。
本篇加入的是这四条完整条件；没有把奇部为零当作 singleton 两值充分性。

定义
$$
I_{11}=I_7+(F_{N,e},F_{N,o},F_{P,e},F_{P,o}).
                                                                    \tag{9}
$$
原完整物理解满足 $I_{11}$，但本篇不声称它已经充分描述全部物理系统。

## 4. 正确 beta 中心下的真实三次上界

令 $K_q=Q+2s-2$、$\theta=u-\ell Q$。已刊中心恢复为
$$
f=u-\frac12-\frac{K_q}{2u}\zeta,\qquad
x=u-\frac12-(2u-3)\zeta+\frac{\theta}{4\delta}t,
$$
$$
y=\frac12+\zeta-\frac{u}{4\delta}t,\qquad
\lambda=\frac{J}{4\ell Q}-\frac{J}{4us}\zeta .
                                                                    \tag{10}
$$
并有
$$
V=\ell x+my,\quad E=f-V+bct,\quad
A_1=2E,\quad d_1=2f-(1-\ell)u-V,
$$
$$
T=T_0E/P_{02}-\ell,\qquad
\sigma=\frac{\ell(\lambda-3/2)-T}{m}.
$$
$f,E,T,\sigma,\lambda$ 不含 $t$，且对 $\zeta$ 仿射；$x,y,d_1,r_B,r_C$ 对 $(\zeta,t)$ 仿射。

由 (3)，$B_2,D_B,K_B$ 至多二次，$B_3,D_{B,2}$ 至多三次。
所以 (4) 的 $N_B,P_B$ 总 $(\zeta,t)$ 次数至多三。
(7) 中所减的物理谱目标只含 $\zeta$，次数也至多三。因此四条新原式均满足
$$
\deg_{(\zeta,t)}F_{\bullet}\le3.                            \tag{11}
$$
该上界直接来自完整原公式，不是假设只保最高项或在某个样点得到的次数。

## 5. 第一次普通降次：真首一 t²

沿同一中心三均值，写
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d(\zeta),\qquad
d=d_{E,0}+d_{E,1}\zeta+d_{E,2}\zeta^2,
$$
$$
a_E=-\frac{bc\ell Q}{2\delta}\in\mathcal A^\times,\qquad
\gamma=\frac{4\delta T_0}{u\ell Q}.
                                                                    \tag{12}
$$
这里 $d_{E,i}$ 只表示首一式的系数，与原 $d_1=\tau(g_1)$ 分开记号。

对 (7) 中任一完整 $F$，写
$$
F=a_3t^3+a_2(\zeta)t^2+a_1(\zeta)t+a_0(\zeta),\qquad
\deg_\zeta a_i\le3-i.
$$
其唯一普通短除商和余式可以直接显示：
$$
\mathcal Q_F=a_3t+a_2-a_3\gamma\zeta,
$$
$$
A_F=a_0-a_2d+a_3\gamma\zeta d,
$$
$$
B_F=a_1-a_2\gamma\zeta+a_3\gamma^2\zeta^2-a_3d .
                                                                    \tag{13}
$$
逐项展开给
$$
\boxed{F=\mathcal Q_Fq_E+A_F+B_Ft,}
\qquad
\deg_\zeta A_F\le3,\quad \deg_\zeta B_F\le2.                \tag{14}
$$
这里未除 $a_3$ 或任一新首项。若原式降次、$a_3=0$ 或整个式子为零，(13)、(14) 原样成立。

## 6. 第二次普通回代：整 H 上的至多三次新原值

沿已刊完整系数，记
$$
\mathcal L=(1-\mathfrak h\zeta)t+p(\zeta),\qquad
\mathcal M=\zeta t+q(\zeta),\qquad
\deg p,\deg q\le2,
$$
$$
\mathfrak h=H/\mathsf d,\quad \mathsf d=2uL^2s^2,
$$
其中 $H=QH_{\rm mix}$ 是完整三次权多项式：
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
-16s^3(s-1)(s^2+2s-1).
\end{aligned}
$$
$Q,\mathsf d$ 都是旧单位；不反演 $H$。

写
$$
B_F=b_{F,0}+b_{F,1}\zeta+b_{F,2}\zeta^2,\qquad
\widehat B_F=b_{F,1}+b_{F,2}\zeta.
$$
定义本篇四个新的单变量原值
$$
\boxed{
S_F=A_F-b_{F,0}p-\widehat B_Fq,\qquad
F\in\{F_{N,e},F_{N,o},F_{P,e},F_{P,o}\}.
}                                                                   \tag{15}
$$
由 (13) 的上界，立即得
$$
\deg_\zeta S_F\le3.
                                                                    \tag{16}
$$
完整 ordinary 身份是
$$
\boxed{
S_F=F-\mathcal Q_Fq_E-b_{F,0}\mathcal L
-\widehat B_F\mathcal M
-\frac{b_{F,0}\zeta t}{\mathsf d}H.
}                                                                   \tag{17}
$$
证明只需把 $\mathcal L,\mathcal M$ 代入：前四项留下
$A_F-b_{F,0}p-\widehat B_Fq+b_{F,0}\mathfrak h\zeta t$，
最后一项恰消去它。特别是 H 乘子的符号为负。

(17) 及其直接反向等式证明
$$
\boxed{(I_7,H,F)=(I_7,H,S_F).}                              \tag{18}
$$
它在整个普通多项式系数环中成立，不只是 generic 或点集同余。
没有反演三次头、$\lambda$、$t$、$D$、$H$ 或 $\zeta$。

## 7. 十二原标签的完整显示

把原源按
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},H,
 F_{N,e},F_{N,o},F_{P,e},F_{P,o})
                                                                    \tag{19}
$$
排列。沿原三均值标签
$$
q_E=E_1/a_E,\quad
\mathcal L=(E_{B,o}+r_*E_1)/o_*,
$$
$$
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1
+\frac{\ell}{2c_R}E_{B,e}
+\frac m{2c_R}E_{B,o},
$$
其中所有显示权系数均已确定：
$$
r_*=-\frac{k_O}{a_E}=\frac{m(Q+2s^2)}{2bc\delta\ell Q},\quad
k_O=\frac{m(Q+2s^2)}{4\delta^2},\quad
o_*=\frac{\ell s^2}{\delta},\quad
r_R=\frac{2s(2u-3)}{\ell Q},\quad
c_R=-\frac{2bcP_\Delta}{u\ell Q}.
$$
$k_O$ 或 $r_*$ 可以为零；这里只有 $a_E,o_*,c_R$ 的旧单位倒数。
式 (17) 的全部非零位置明确为：

| 原源 | 对应 $S_F$ 的乘子 |
|---|---|
| 当前完整 $F$ | $1$ |
| $E_1$ | $-\mathcal Q_F/a_E-b_{F,0}r_*/o_*+\widehat B_F(1+2r_R)/(2c_R)$ |
| $E_{B,e}$ | $-\ell\widehat B_F/(2c_R)$ |
| $E_{B,o}$ | $-b_{F,0}/o_*-m\widehat B_F/(2c_R)$ |
| $H$ | $-b_{F,0}\zeta t/\mathsf d$ |

其余七个位置为零；零乘子不表示删除相应原条件。
所有表中分母只有既有权支持，特别
$$
c_R=-\frac{2bcP_\Delta}{u\ell Q}
$$
来自已刊正确原均值头四次曲线的排除。
因此将 (19) 各原有理式转为普通分子后，可从这些实际乘子直接清旧权分母，得到完整普通十二源身份。不存在先删除未知首项再返回的步骤。

## 8. 整 Hmix 的十原值精确模型

令 $\mathcal A_H=\mathcal A/(H)$。
已有六值模型用
$$
C_3=q-\zeta p,\qquad C_4=p^2-\gamma\zeta p+d,\qquad
a_N=N_1-2sE_1
$$
给
$$
\mathcal A[\zeta,t]/(I_7,H)
\simeq
\mathcal A_H[\zeta]/(C_4,C_3,E_2,a_N,E_3,NV),
$$
并由 $t=-p(\zeta)$ 唯一恢复 t。
逐条应用 (18)，得到本篇新的精确同构
$$
\boxed{
\frac{\mathcal A[\zeta,t]}{(I_{11},H)}
\simeq
\frac{\mathcal A_H[\zeta]}
 {(C_4,C_3,E_2,a_N,E_3,NV,
   S_{N,e},S_{N,o},S_{P,e},S_{P,o})}.
}                                                                   \tag{20}
$$
十式的统一次数上界依次为
$$
4,\ 3,\ 2,\ 2,\ 3,\ 3,\ 3,\ 3,\ 3,\ 3 .
$$
没有把这个商当成自由三元模，也没有把某个 Fitting 支持当作原理想。

直接把一个三次 $F$ 代入 $t=-p$ 会得到粗六次，但它与本篇三次有显示差式
$$
\boxed{
F(\zeta,-p)
=S_F+(a_2-a_3\gamma\zeta-a_3p)C_4+\widehat B_FC_3.
}                                                                   \tag{21}
$$
因此三次压缩保完整原值，没有用某个新首项作约除。
又因 $\lambda=\lambda_*-\kappa_\lambda\zeta$ 的斜率
$\kappa_\lambda=J/(4us)$ 是旧单位，(16) 等价于当前同点变量 $\lambda$ 中的至多三次上界。

(20) 保 H 的完整 Q 三次、$3s+1=0$ 的二次降头以及所有非约化权分量。已刊该特例的独立纸面排除可另外引用，但本篇没有重复其矩阵或机器终端。

## 9. 新输入可用范围与未付部分

本篇已付的是四个完整 singleton 误差的新中心三次、全部 ordinary 标签，以及 (20) 的准确理想替换。
它们可以作为整 Hmix 的真正新增原来源；任何后续计算都必须在首次前固定目标和预算，并保全部未知权首项。

本篇没有展开巨大权系数、没有计算四三次的范数、resultant、gcd 或任何有限域矩阵。
尤其没有继续 373436 的泛 H 尾、ab032d 的同 Q Euclid，或重跑旧 odd N/P 八列和两六次式。
现有七原图的有限长度与全部未闭权曲线保持原范围；完整 Phi 及普通 ISP 仍未因此完成。
