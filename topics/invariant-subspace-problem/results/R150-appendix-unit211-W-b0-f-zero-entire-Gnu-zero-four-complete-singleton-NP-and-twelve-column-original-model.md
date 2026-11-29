# R150：整 f0 新 Gν 头零面上的四个完整 singleton N/P、普通原回返与十二列同根模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，无数学源执行。** 本文处理当前 W/b0/f0 图上
$G_\nu=M\sigma-u\mu(\kappa-\ell)=0$ 的整个新原分支，加入此前倒数模型未使用的四个完整 singleton N/P 误差。它们不是 NV 的两个头、不是彼此独立选择根的范数，也不来自旧泛域或冻结尾的续算。

结论是：在该分支，完整 NV 本身成为倒数参数的一次式；原中心三矩和四个新增 N/P 原值都能在同一个首一二次环境中写成一次式。六条一次式及其一次基倍给完整 $2\times12$ 模呈示。所有转换都有普通原多项式身份；未知一次头、二次重根、$\kappa-\ell=0$ 和全部系数同时消失的面都保留。本文没有执行这些新列，没有宣布它们满秩或整分支排空。

## 1. 同一个原图与已付单位

沿用[倒数 mu 的完整 NV、三矩原模型](R150-appendix-unit211-W-b0-f-zero-inverse-mu-two-dimensional-original-NV-third-moment-model.md)的原方向和系数环。该来源的完整正文对象为 e6c45a237171801b03f2c492813acf70191680f4；本篇已全文静读其 (1)–(26)。

系数域可取 $\mathbb Q$ 或 $\mathbb F_{1009}$。纯权环 $\mathcal A$ 由同一个 W 权图给出：
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},
\quad m=u-\ell,\quad\delta=1-Q,
$$
$$
M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},
\quad V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad W=T_0/2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=\frac{uQ\ell}{A_*},
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\qquad
\Phi=T_0+4u-4+Q.
\tag{1}
$$
只局部化以下十八个已付纯权单位及定义中已有的分母：
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{2}
$$
分母中的常数 $2,3,5$ 在两个系数域中均为单位。

令
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
w=\lambda-1-T,\quad \nu=\mu^{-1},\quad \xi=\sigma/\mu .
\tag{3}
$$
特征零的 mu 单位沿用[旧整 W 的 lambda=3/2 排除](R150-appendix-unit211-W-lambda-three-halves-complete-original-exclusion.md)；特征1009只在真 f0 剩余图使用[新的 f–mu 赋值分离](R150-appendix-unit211-W-b0-mu-1009-valuation-separation-and-f-zero-two-units.md)。不把后一个许可外推到一般 W 的 f 非零图。

原谱方向和二、三矩是
$$
\rho^2=\delta,\qquad
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,
$$
$$
E_2=\frac{T^2+M\sigma^2}{\ell}-(2\lambda^2-2\lambda+1),
$$
$$
E_{3,c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}
 -(4\lambda^3-6\lambda^2+3\lambda-1).
\tag{4}
$$
特别保留中心三矩的正号 $2mM\sigma^3$。

在固定谱 $T=\kappa\mu$ 的原坐标中，
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
L_P=P(T+\ell)+T_0S+bc\Phi t=P_{\rm err}/3.
\tag{5}
$$
故仅用旧 $bc\Phi$ 即有同点恢复
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi},\qquad
L_P=bc\Phi(t-t_P).
\tag{6}
$$
本文先保留普通变量 $t$，在有原差商来源以后才代 $t=t_P$。

## 2. 整 Gν 零面与 NV 的实际一次化

定义真正原线性式
$$
G_\nu=M\sigma-u\mu(\kappa-\ell),\qquad
\xi_0=\frac{u(\kappa-\ell)}M.
\tag{7}
$$
由于 $M$ 已付，$G_\nu=0$ 与 $\sigma=\mu\xi_0$ 完全等价。这里不反演 $\kappa-\ell$，也不以另一原单位的像提前删除其零面。

为给全部系数的固定定义，置
$$
s_0=-\frac{P}{2Q},\qquad
s_1=\frac{(1-u)T_0-\frac32P}{Q},\qquad
\omega_0=\frac12-\kappa,
$$
$$
\tau_0=-\frac{P\kappa+T_0s_0}{bc\Phi},\qquad
\tau_1=-\frac{P\ell+T_0s_1}{bc\Phi},\qquad
V_i=s_i+bc\tau_i.
\tag{8}
$$
于是
$$
S=\mu s_0+s_1,\quad t_P=\mu\tau_0+\tau_1,\quad
S/\mu=s_0+s_1\nu,\quad w/\mu=\omega_0+\nu/2.
$$
再设
$$
U_2=u^2-\ell^2Q=M+2um,
$$
$$
\mathsf a(\xi)=\kappa+u\xi,\quad
\mathsf b(\xi)=2\kappa+2m\xi-\ell,\quad
r(\xi)=\frac{\kappa^2+2m\kappa\xi-M\xi^2}{\ell^2},
$$
$$
g(\xi)=-\frac{u\kappa+U_2\xi}{\ell}.
\tag{9}
$$
完整 NV 在 $t=t_P$ 时的实际恒等式是
$$
\begin{aligned}
\frac{NV|_{t_P}}{2\mu^3}
={}&\frac{bc\,\mathsf a\mathsf b}{\ell^2}(\tau_0+\tau_1\nu)
-r(s_0+s_1\nu)
+\nu(\omega_0+\nu/2)g\\
&+\frac{\mathsf b}{\ell}
 \left\{\nu[u(\omega_0+\nu/2)-W\xi]
       +\frac{\mathsf a(s_0+s_1\nu)}{\ell}\right\}.
\end{aligned}
\tag{10}
$$
这是完整原 N4 的展开，未施加 $E_2=0$。

写星号表示 $\xi=\xi_0$。直接用
$M=2u\ell-\ell^2Q-u^2$ 得
$$
g_*=-\frac{u\mathsf b_*}{\ell},\quad
r_*=\frac{-Q\kappa^2+2u\kappa-u^2}{M},
$$
$$
\mathsf a_*=\frac{\ell(\kappa V_2-u^2)}M,\qquad
\mathsf b_*=\frac{\ell(2\kappa(u-\ell Q)-U_2)}M.
\tag{11}
$$
(10) 的二次系数是 $g+u\mathsf b/\ell$，故在整 $G_\nu=0$ 面恒为零。其一次系数中
$\omega_0(g_*+u\mathsf b_*/\ell)$ 也精确消失。因此
$$
\boxed{\frac{NV|_{t_P,\sigma=\mu\xi_0}}{\mu^3}
=L_0=n_0+n_1\nu,}
$$
$$
n_0=2\left(\frac{\mathsf a_*\mathsf b_*V_0}{\ell^2}-r_*s_0\right),
$$
$$
n_1=2\left(\frac{\mathsf a_*\mathsf b_*V_1}{\ell^2}-r_*s_1
             -\frac{\mathsf b_*W\xi_0}{\ell}\right).
\tag{12}
$$
全式只用 (2) 的分母。没有除 $n_1,n_0,\mathsf a_*,\mathsf b_*$，也没有把 NV 的头乘积替代完整 NV。

## 3. 首一二次及中心三矩的同一一次余式

令
$$
a=\frac45,\qquad
\beta_0=\frac15-\frac{2(M\xi_0^2+\kappa^2)}{5\ell},\qquad
q_0(\nu)=\nu^2+a\nu+\beta_0 .
\tag{13}
$$
由 (4)、(7) 直接得到普通原身份
$$
\boxed{\mu^2q_0
=-\frac25E_2+\frac{2(\sigma+\mu\xi_0)}{5\ell}G_\nu.}
\tag{14}
$$
所以该首一二次在整分支成立；$\beta_0=0$ 不被删去。

设
$$
K_*=\frac{\kappa^3+3\kappa M\xi_0^2+2mM\xi_0^3}{\ell^2}.
$$
对原三矩作普通首一除法：
$$
L_1=B_3+A_3\nu,\quad
A_3=\frac72\beta_0-\frac{11}{25},\quad
B_3=K_*-\frac12+\frac{16}{5}\beta_0,
$$
$$
L_1=\left.\frac{E_{3,c}}{\mu^3}\right|_{\sigma=\mu\xi_0}
       +\left(\frac72\nu+\frac{16}{5}\right)q_0.
\tag{15}
$$
完整 $\sigma$ 差商为
$$
Q_3(\xi)=
\frac{3\kappa M(\xi+\xi_0)
      +2mM(\xi^2+\xi\xi_0+\xi_0^2)}{\ell^2}.
$$
故 (15) 的准确普通回返为
$$
\begin{aligned}
\boxed{\mu^3L_1={}&E_{3,c}
-\left(\frac75+\frac{32}{25}\mu\right)E_2\\
&+\left[
\left(\frac75+\frac{32}{25}\mu\right)
 \frac{\sigma+\mu\xi_0}{\ell}
-\frac{\mu^2Q_3(\xi)}M\right]G_\nu .}
\end{aligned}
\tag{16}
$$
这里 $\mu^2Q_3(\sigma/\mu)$ 是普通多项式，未新增 mu 分母。式 (14)、(16) 都能反向恢复原二、三矩。

## 4. 完整真实 Gram：缩放全部四行

为避免把双数第一行的平方误当真实 dual 系数，以下直接给出本篇使用的完整乘法和 N4。令
$$
a_w=1-\ell,\quad
b_w=\frac\ell2+\frac{m\rho}{2\delta},\quad
c_w=\frac\ell2-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho .
$$
此处 $b_wc_w=bc$，且下标 $w$ 区分纯权与 (9) 的 NV 头。
在双数与两个 singleton 的代数中，
$$
(z_0,z_1,z_B,z_C)(y_0,y_1,y_B,y_C)
=(z_0y_0,z_0y_1+z_1y_0,z_By_B,z_Cy_C),
$$
$$
\tau(z)=a_wz_0+z_1+b_wz_B+c_wz_C,\qquad
\mathbf1=(1,0,1,1).
\tag{17}
$$
仍先保留 $t$，定义
$$
V=S+bct,\quad
x=\frac{(u-\ell Q)V-mW}{M},\quad
y=\frac{\ell W-uV}{M},\quad X=x+\rho y,\quad Y=x-\rho y,
$$
$$
r_B=X-a_wp-c_wt,\qquad r_C=Y-a_wq-b_wt,\qquad A_1=-2S.
$$
四个 Gram 行是
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
\tag{18}
$$
令
$$
\mathcal D z=(\tau(g_0z),\tau(g_1z),\tau(g_Bz),\tau(g_Cz)),
\quad d=\mathcal D\mathbf1,\quad F_2=\tau(d)=0.
$$
完整原函数为
$$
\mathscr N_{\mathcal D}(z)
=2\tau(dz^2)-F_2\tau(z^2)-4\tau(z)\tau(dz)
 +2F_2\tau(z)^2+\tau(z\,\mathcal Dz),
$$
$$
\mathscr P(z)=\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3.
\tag{19}
$$
这里保留了两个 $F_2$ 项的准确系数；本 f0 图才令 $F_2=0$。

在 $t=t_P$ 后，**四行全部除以同一个 $\mu$**：
$$
\bar g_j=g_j/\mu,\qquad
\bar{\mathcal D}=\mathcal D/\mu,\qquad\bar d=d/\mu .
\tag{20}
$$
尤其 $\bar g_0=(0,0,\nu p,\nu q)$，不能把它误留为原 $g_0$。
显式写
$$
\bar t=\tau_0+\tau_1\nu,\quad
\bar S=s_0+s_1\nu,\quad
\bar V=V_0+V_1\nu,
$$
$$
\bar x=\frac{(u-\ell Q)\bar V-mW\nu}{M},\qquad
\bar y=\frac{\ell W\nu-u\bar V}{M},\qquad
\bar X=\bar x+\rho\bar y,\quad\bar Y=\bar x-\rho\bar y.
$$
则
$$
\bar r_B=\bar X-a_wp\nu-c_w\bar t,\quad
\bar r_C=\bar Y-a_wq\nu-b_w\bar t,
$$
$$
\bar g_1=(0,-2\bar S,\bar r_B,\bar r_C),\quad
\bar g_B=(\nu p,\bar r_B,0,\bar t),\quad
\bar g_C=(\nu q,\bar r_C,\bar t,0).
\tag{21}
$$
所有条目对 $\nu$ 仿射。由 (19) 每项的实际齐次次数，
$$
\mathscr N_{\bar{\mathcal D}}(\bar g_B)
=\mu^{-3}\mathscr N_{\mathcal D}(g_B)|_{t_P},\qquad
\mathscr P(\bar g_B)=\mu^{-3}\mathscr P(g_B)|_{t_P}.
\tag{22}
$$
因此两者都是 $\nu$ 次数至多3的普通多项式。该结论来自完整乘法和逐项缩放，不预设均值、N1 或 E2 已为零。

## 5. 四个新增 singleton 原误差与全部系数定义

在尚未施加 $G_\nu=0$ 时置
$$
\alpha=\nu+\frac{\kappa+m\xi}{\ell}.
$$
把 (22) 分别写成
$$
\mathscr N_{\bar{\mathcal D}}(\bar g_B)=N_e+\rho N_o,\qquad
\mathscr P(\bar g_B)=P_e+\rho P_o.
$$
其中 $N_e,N_o,P_e,P_o\in\mathcal A[\nu]$，由 (17)–(21) 唯一确定，不依赖 $\xi$。定义四个完整新原值：
$$
\begin{aligned}
\bar F_{Ne}&=N_e-(1+3\nu)P(\alpha^2+\delta\xi^2),\\
\bar F_{No}&=N_o+2(1+3\nu)P\alpha\xi,\\
\bar F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\xi^2),\\
\bar F_{Po}&=P_o+P(3\alpha^2\xi+\delta\xi^3).
\end{aligned}
\tag{23}
$$
它们分别是原
$$
\mathscr N_{\mathcal D}(g_B)-2\lambda P h_B^2,\qquad
\mathscr P(g_B)-P h_B^3
$$
的偶、奇系数在 $t=t_P$ 后除以 $\mu^3$。共轭行给同一个完整 pair；因为2可逆，保留偶、奇两系数与保留两条共轭 singleton 原误差等价，不选择一个 $\rho$ 根。

(23) 对 $(\nu,\xi)$ 的总次数至多3。特化 $\xi=\xi_0$ 后写
$$
\bar F_{F,0}=c_{F,3}\nu^3+c_{F,2}\nu^2+c_{F,1}\nu+c_{F,0},
\qquad F\in\{Ne,No,Pe,Po\}.
\tag{24}
$$
式 (17)–(24) 是全部 $c_{F,j}$ 的有限普通定义；没有省略待选头、隐含根或解线性方程的选择。

对 (13) 首一短除，显式得到
$$
Q_F=c_{F,3}\nu+c_{F,2}-a c_{F,3},
$$
$$
A_F=c_{F,0}-\beta_0c_{F,2}+a\beta_0c_{F,3},
$$
$$
B_F=c_{F,1}-a c_{F,2}+(a^2-\beta_0)c_{F,3}.
$$
于是
$$
\boxed{\bar F_{F,0}=Q_Fq_0+L_F,\qquad L_F=A_F+B_F\nu.}
\tag{25}
$$
每个系数都在同一个纯权环 $\mathcal A$ 内；特别不除 $c_{F,3}$、$A_F$ 或 $B_F$。任意降次都自动进入同一恒等式。

## 6. 四条 xi 差商的显式普通系数

记 $h_0=\nu+\kappa/\ell$、$\gamma=m/\ell$，所以 $\alpha=h_0+\gamma\xi$。
Gram 部分与 $\xi$ 无关，故四个差商只来自 (23) 的实际谱目标。直接幂差展开给
$$
\bar F_F(\nu,\xi)-\bar F_F(\nu,\xi_0)
=(\xi-\xi_0)Q_{\xi,F},
$$
$$
\begin{aligned}
Q_{\xi,Ne}
&=-(1+3\nu)P[2h_0\gamma+(\gamma^2+\delta)(\xi+\xi_0)],\\
Q_{\xi,No}
&=2(1+3\nu)P[h_0+\gamma(\xi+\xi_0)],\\
Q_{\xi,Pe}
&=-P[3h_0^2\gamma+3h_0(\gamma^2+\delta)(\xi+\xi_0)
 +\gamma(\gamma^2+3\delta)(\xi^2+\xi\xi_0+\xi_0^2)],\\
Q_{\xi,Po}
&=P[3h_0^2+6h_0\gamma(\xi+\xi_0)
 +(3\gamma^2+\delta)(\xi^2+\xi\xi_0+\xi_0^2)].
\end{aligned}
\tag{26}
$$
每一个 $Q_{\xi,F}$ 对 $(\nu,\xi)$ 总次至多2。由 (7)，
$$
\mu^3\bar F_{F,0}
=\mu^3\bar F_F-\frac{\mu^2Q_{\xi,F}}M G_\nu.
\tag{27}
$$
所以这里保持的是同一个 $\sigma$ 的原误差，不是把四个各自范数的根拼在一起。

## 7. 每个新余式回到完整原多项式

以 $F(t,\sigma)$ 表示 (23) 对应的未代 $t_P$ 的完整原偶或奇误差。由真实 Gram (18)、N4 和中心三次 (19)，其 $t$ 次数至多3。若
$F=f_3t^3+f_2t^2+f_1t+f_0$，固定普通差商
$$
D_tF=f_3(t^2+tt_P+t_P^2)+f_2(t+t_P)+f_1
$$
给
$$
F|_{t_P}=F-\frac{D_tF}{bc\Phi}L_P
=F-\frac{D_tF}{3bc\Phi}P_{\rm err}.
\tag{28}
$$
把 (14)、(25)、(27)、(28) 合并，得到每个新增一次余式的完整原身份：
$$
\begin{aligned}
\boxed{\mu^3L_F={}&
F-\frac{D_tF}{3bc\Phi}P_{\rm err}
+\frac{2\mu}{5}Q_FE_2\\
&-\left[
\frac{\mu^2Q_{\xi,F}}M+
\frac{2\mu(\sigma+\mu\xi_0)}{5\ell}Q_F
\right]G_\nu .}
\end{aligned}
\tag{29}
$$

(29) 不仅是倒数局部化中的有理等式。因为
$Q_{\xi,F}$ 总次至多2、$Q_F$ 的 $\nu$ 次数至多1，
$$
\mu^2Q_{\xi,F}(\mu^{-1},\sigma/\mu),\qquad
\mu Q_F(\mu^{-1}),\qquad
\mu^3L_F=\mu^3A_F+\mu^2B_F
$$
都是普通 $(\mu,\sigma,t)$ 多项式。再用 $t_P=\mu\tau_0+\tau_1$，右端全部系数只含旧纯权分母。一次清这些真实分母即可得到普通原分子身份；不产生新的 mu、谱头或几何分母。

这项普通延拓只描述恒等式。把原值商与倒数坐标商相互识别仍使用已有的 mu 单位，不能用这种延拓重开已经排除的 mu0 分支。

完整 NV 的回返也同样准确。令 $\bar N(\nu,\xi)$ 为 (10) 的两倍，取普通差商
$$
Q_{\xi,N}=\frac{\bar N(\nu,\xi)-\bar N(\nu,\xi_0)}{\xi-\xi_0}.
$$
(10) 的总次至多3，故该商总次至多2。对未代 $t_P$ 的 NV 取其普通 $t$ 差商 $D_tNV$，有
$$
\boxed{\mu^3L_0
=NV-\frac{D_tNV}{3bc\Phi}P_{\rm err}
-\frac{\mu^2Q_{\xi,N}}M G_\nu.}
\tag{30}
$$
式 (16)、(29)、(30) 因而把六条一次式同时运回真正原式。所有回返都是普通幂差或首一除法的固定结果，不假定商自由，也没有数值选根。

## 8. 九个原条件与六条同根一次式的精确转换

考虑当前固定 W/b0/f0 坐标中的以下九个必要原条件：
$$
G_\nu,\ P_{\rm err},\ E_2,\ E_{3,c},\ NV,\
F_{Ne},F_{No},F_{Pe},F_{Po}.
\tag{31}
$$
其它物理条件如真 dual E1、N1、两个 singleton 均值仍要保留；本文没有宣称 (31) 对全部原问题充分。

先用旧单位 $M$ 消 $G_\nu$，再用旧 $3bc\Phi$ 消 $P_{\rm err}$，得到
$\sigma=\mu\xi_0,t=t_P$。这是两个普通线性条件的双向消元。随后作同一 mu 单位换元 $\nu=\mu^{-1}$，由 (14) 和首一除法，(31) 的准确值商是
$$
\boxed{
\left(
\mathcal A[\nu]/(q_0,L_0,L_1,L_{Ne},L_{No},L_{Pe},L_{Po})
\right)[\nu^{-1}].
}
\tag{32}
$$
反向来源如下：先由 $q_0$ 恢复 $E_2$；由 $L_0,L_1$ 恢复 NV 和中心三矩；最后用 (25) 和 (29) 恢复四个完整 N/P 原值。所有步骤使用的标量均已列明且已付，故 (32) 包含全部幂零厚度。

在尚未局部化 $\nu$ 的环境
$$
\mathcal B_0=\mathcal A[\nu]/(q_0)
$$
中，$1,\nu$ 的确是自由基。这个“自由二元”只指环境，不指加入六条关系以后的商。

## 9. 十二列的完整乘法闭合

把六行统一记成
$$
L_i=A_i+B_i\nu,\quad 0\le i\le5,
$$
其中 $(A_0,B_0)=(n_0,n_1)$、
$(A_1,B_1)=(B_3,A_3)$，其余四行为 (25)。
普通乘法给
$$
\nu L_i=-\beta_0B_i+(A_i-aB_i)\nu+B_iq_0.
\tag{33}
$$
因此 $\mathcal B_0/(L_0,\ldots,L_5)$ 作为 $\mathcal A$ 模，准确由
$$
\boxed{
\mathcal M=
\bigl[(A_i,B_i)^{\mathsf T},
(-\beta_0B_i,A_i-aB_i)^{\mathsf T}\bigr]_{i=0}^{5}
}
\tag{34}
$$
这个 $2\times12$ 矩阵的 cokernel 呈示。证明是：任意环境元素唯一写成 $c_0+c_1\nu$，所以原理想的所有倍数正由每行的两个基倍生成。式 (33) 给每个乘法列的准确普通 $q_0$ 商，(14)、(16)、(29)、(30) 再把所有列同时回到 (31)。

这不是把六条一次式各自取一个根。两个根、重复根、所有 $B_i=0$、全部行消失，以及 $\beta_0=0$ 都在同一完整模型内。

对固定合法权点的域纤维，环境维数为2，其任意商及 $\nu$ 局部化维数至多2；后续其它物理单位的局部化也不增大这个纤维长度。由于 $\beta_0$ 没有被支付，不能据此把整个正维权基上已局部化的物理商称为有限或自由 $\mathcal A$ 模。

## 10. 三十六类新同根纯权必要式及完整来源

仅为清楚列明全部头零，令
$$
\omega=\nu+\frac25,\quad
d_0=\frac4{25}-\beta_0,\quad q_\omega=\omega^2-d_0=q_0,
\quad C_i=A_i-\frac25B_i .
$$
则 $L_i=C_i+B_i\omega$。矩阵 (34) 经幺模换基后为
$$
[(C_i,B_i)^{\mathsf T},(d_0B_i,C_i)^{\mathsf T}]_{i=0}^{5}.
$$
其66个二阶子式由以下36类生成：
$$
N_i=C_i^2-d_0B_i^2\quad(6\text{项}),
$$
$$
X_{ij}=C_iB_j-C_jB_i,\quad
Y_{ij}=C_iC_j-d_0B_iB_j\quad(0\le i<j\le5).
\tag{35}
$$
另外的子式只是这些式子的正负号或 $d_0$ 倍，不用反演 $d_0$。每个必要式有固定普通来源：
$$
N_i=(C_i-B_i\omega)L_i+B_i^2q_\omega,
$$
$$
X_{ij}=B_jL_i-B_iL_j,
$$
$$
Y_{ij}=C_iL_j-B_j\omega L_i+B_iB_jq_\omega .
\tag{36}
$$
特别，任何至少含一个新 N/P 行的 (35) 都来自新加入的完整原条件；不能把只含 $L_0,L_1$ 的旧倒数二行目标重新命名为新计算。

设 $J=\operatorname{Ann}_{\mathcal A}(\mathcal B_0/(L_i))$，$F$ 为 (34) 的最大子式理想。由于这个商是有单位代数，$J=(L_i)\mathcal B_0\cap\mathcal A$，且
$$
J^2\subseteq F\subseteq J.
\tag{37}
$$
右包含由 (36)，左包含由两生成元的标准行列式展开：若 $x,y\in J$，把 $x$ 倍第一基向量和 $y$ 倍第二基向量写成 (34) 的列组合，再取二阶行列式得到 $xy\in F$。本文没有把 $F$ 当成 $J$ 本身。

在固定域纤维，全部最大子式零等价于未局部化的二元值商非零。对已局部化的物理图，必须进一步检查同一个 $\nu$ 的单位像；特别不能把只存于 $\nu=0$ 的纤维误当物理解。这正是保留 (32) 与 (34) 两个层次的原因。

## 11. 新输入的边界

本篇完成的是新的整 $G_\nu=0$ 分支、四个完整 N/P 原误差及全部普通来源。它不需要新的权或几何头逆；四个 $Q_{\xi,F}$、四个首一余式和十二列都已给出固定有限定义。

本文没有执行任何规范化、gcd、resultant、矩阵或因式分解，没有借用旧 JN 的29次尾、旧 Hmix、旧同Q gcd 或已空 mu0 的计算。若后继选择计算目标，必须让真正新增 N/P 原行进入固定目标，并在首次输入中保所有普通原乘子、实际分母、全部权因子和同一二次环境的重数。未知规范头是否为单位、整 Gν 分支是否为空，仍由后继新原返回决定。
