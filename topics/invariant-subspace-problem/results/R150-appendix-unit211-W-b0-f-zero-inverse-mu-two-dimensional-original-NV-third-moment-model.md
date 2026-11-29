# R150：整 f0 的倒数 mu 二维原模型、完整 NV 与三矩的同根双一次式

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，无数学源执行。** 在当前 W/b0/f0 原图中，以
$v=1/\mu,\ \xi=\sigma/\mu$ 作完整同点换元。原二矩成为 v 的首一二次；完整 NV 与原中心三矩都准确降为同一个 v 的一次式。本文给这些式子的完整普通原来源，以及保全部头下降和幂零的二乘四模呈示。

所用 mu 单位在特征零由[旧整 W 的 lambda=3/2 排除](R150-appendix-unit211-W-lambda-three-halves-complete-original-exclusion.md)支付；
在特征1009的整个真 f0 剩余图由[新的 f–mu 赋值分离](R150-appendix-unit211-W-b0-mu-1009-valuation-separation-and-f-zero-two-units.md)支付。
不重复旧特征零结论，不把它自动当1009单位，不重执行任何旧泛域或冻结尾。

## 1. 原系数环、方向与唯一几何恢复

系数域可取 $\mathbb Q$ 或 $\mathbb F_{1009}$。纯权环 $\mathcal A$ 只把当前 W/b0 已付的十八纯权单位及其实际分母局部化。记
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
$$
$$
bc=\frac{M}{4\delta},\quad
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad W=T_0/2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad\kappa=\frac{uQ\ell}{A_*}.
\tag{1}
$$
十八单位为
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
$$
采用同一个已付 mu 单位，置
$$
v=\mu^{-1},\quad \xi=\sigma/\mu,\quad
\lambda=\frac{\mu+3}{2},\quad T=\kappa\mu,\quad
w=\lambda-1-T.
\tag{2}
$$
故 $\mu=v^{-1}$、$\sigma=\xi/v$、$\lambda=(1+3v)/(2v)$。
这个换元在完整原局部化商中双向成立，未选取任何根。

谱方向固定为
$$
\rho^2=\delta,\quad
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma .
\tag{3}
$$
原 E0/N0/Pjet 在 f0 给
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
t=-\frac{P(T+\ell)+T_0S}{bc\Phi},\qquad
V=S+bct.
\tag{4}
$$
其余 Gram 量由同一点的
$$
x=\frac{(u-\ell Q)V-mW}{M},\quad
y=\frac{\ell W-uV}{M},\quad A_1=-2S
$$
唯一恢复。这里使用旧 $bc\Phi$，没有反演任何新几何斜率。

定义以下纯权系数：
$$
s_0=-\frac{P}{2Q},\qquad
s_1=\frac{(1-u)T_0-\frac32P}{Q},
$$
$$
\tau_0=-\frac{P\kappa+T_0s_0}{bc\Phi},\qquad
\tau_1=-\frac{P\ell+T_0s_1}{bc\Phi},\qquad
V_i=s_i+bc\tau_i,\qquad w_0=\frac12-\kappa.
\tag{5}
$$
由 (2)、(4) 直接有
$$
S/\mu=s_0+s_1v=:s(v),\quad
t/\mu=\tau_0+\tau_1v,\quad
V/\mu=V_0+V_1v,\quad w/\mu=w_0+v/2.
\tag{6}
$$
所有分母都在旧纯权支持内；没有利用 NV 或二、三矩作这一步恢复。

## 2. 原二矩给固定非零头的首一二次

令
$$
A_\lambda=2\lambda^2-2\lambda+1,\qquad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1.
$$
由 (2) 展开，
$$
\frac{A_\lambda}{\mu^2}=\frac{1+4v+5v^2}{2},\qquad
\frac{B_\lambda}{\mu^3}=\frac{1+6v+12v^2+7v^3}{2}.
\tag{7}
$$
原二矩是
$$
E_2=\frac{T^2+M\sigma^2}{\ell}-A_\lambda.
$$
写 $\chi(\xi)=M\xi^2+\kappa^2$、$\beta(\xi)=1/5-2\chi/(5\ell)$，得到
$$
\overline E_2:=E_2/\mu^2
=\frac{\chi}{\ell}-\frac{1+4v+5v^2}{2},
$$
$$
\boxed{q_v=v^2+\frac45v+\beta(\xi)
=-\frac25\overline E_2.}
\tag{8}
$$
这里首一化仅除常数5；1009不除5。它对所有权点和所有 $\xi$ 同时成立，不需任何新头非零。

在尚未作 v 的局部化以前，
$$
\mathcal B=\mathcal A[\xi,v]/(q_v)
$$
确为 $\mathcal A[\xi]$ 上自由二生成代数，基为 $1,v$。v 为原单位后的实际模型是在适当局部化中取商。不能由这个自由环境直接断言该局部化仍为整个正维权基上的有限模；特别，本文没有把 $\beta$ 当单位。对每个固定合法权点及固定 $\xi$ 的域纤维，环境维数至多2，而其商与局部化不增长这个纤维长度。

## 3. 完整 NV 的准确二次式

使用[固定 T 的完整 NV 恒等式](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)。
它由真实 N4 的全部项得到，未在推导中施加 E2，未把 NV 替成两个头的乘积：
$$
NV=c_vt+d_v,\quad c_v=\frac{2bc}{\ell^2}A_vB_v,
$$
$$
A_v=T+u\sigma,\quad B_v=2T+2m\sigma-\ell\mu,
$$
$$
d_v=2\left[-\mathcal R S+w\mathcal G+
\frac{B_v}{\ell}\left(uw-W\sigma+\frac{A_vS}{\ell}\right)\right],
$$
$$
\mathcal R=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\qquad
\mathcal G=-\frac{uT+(u^2-\ell^2Q)\sigma}{\ell}.
\tag{9}
$$
令 $U_2=u^2-\ell^2Q=M+2um$，并定义
$$
A(\xi)=\kappa+u\xi,\quad B(\xi)=2\kappa+2m\xi-\ell,
$$
$$
r(\xi)=\frac{\kappa^2+2m\kappa\xi-M\xi^2}{\ell^2},\qquad
g(\xi)=-\frac{u\kappa+U_2\xi}{\ell}.
\tag{10}
$$
则 $A_v=\mu A$、$B_v=\mu B$、$\mathcal R=\mu^2r$、$\mathcal G=\mu g$。
两个真 NV 头和 mu 已付为原单位，所以 A、B 在整个当前 f0 商中也为单位；
下面展开式本身不使用 A 或 B 的逆。

把 (6)、(10) 逐项代入 (9) 并除以 $2\mu^3$，得到完整普通有理恒等式
$$
\frac{NV}{2\mu^3}
=\frac{bcAB}{\ell^2}(\tau_0+\tau_1v)-rs(v)
+v(w_0+v/2)g
+\frac B\ell\left[v\bigl(u(w_0+v/2)-W\xi\bigr)
+\frac{As(v)}{\ell}\right].
\tag{11}
$$
尤其
$$
\boxed{\overline N:=NV/\mu^3=n_2(\xi)v^2+n_1(\xi)v+n_0(\xi),}
\tag{12}
$$
其中显式系数为
$$
n_0=2\left(\frac{ABV_0}{\ell^2}-rs_0\right),
$$
$$
n_1=2\left(\frac{ABV_1}{\ell^2}-rs_1+w_0g+
\frac B\ell(uw_0-W\xi)\right),
$$
$$
\boxed{n_2=g+\frac{uB}{\ell}
=\frac{u\kappa-M\xi-u\ell}{\ell}.}
\tag{13}
$$
最后一式使用 $U_2=M+2um$，所以不是未知高次头。
$n_0,n_1$ 的 $\xi$ 次数至多2，$n_2$ 的次数至多1。
这些次数是完整原式的上界；任何实际首项消失都保留。

按 (8) 作首一短除，定义
$$
L_N:=\overline N-n_2q_v=A_N(\xi)v+B_N(\xi),
$$
$$
A_N=n_1-\frac45n_2,\qquad B_N=n_0-\beta n_2.
\tag{14}
$$
则 $\deg_\xi A_N\le2$、$\deg_\xi B_N\le3$，并有
$$
\boxed{\mu^3L_N=NV+\frac{2\mu n_2}{5}E_2.}
\tag{15}
$$
右系数 $\mu n_2=(uT-M\sigma-u\ell\mu)/\ell$ 有直接原表达。
所以 (14) 是完整 NV/E2 的普通来源，并非只在某个 qv 根上的数值相等。

## 4. 原中心三矩的另一条同 v 一次式

在 (3) 的方向，直接展开两个 singleton 的中心三次，得到
$$
E_{3,c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}-B_\lambda.
\tag{16}
$$
这里三次项是正号 $2mM\sigma^3$。这与
$H=K_3-2mD\sigma=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}$
完全相容，没有用另一中心方向的三矩。

令
$$
K(\xi)=\frac{\kappa^3+3\kappa M\xi^2+2mM\xi^3}{\ell^2}.
$$
由 (7)，
$$
\overline E_3:=E_{3,c}/\mu^3
=K(\xi)-\frac{1+6v+12v^2+7v^3}{2}.
$$
普通长除的准确等式是
$$
1+6v+12v^2+7v^3
=\left(7v+\frac{32}{5}\right)q_v
+\left(\frac{22}{25}-7\beta\right)v+1-\frac{32}{5}\beta.
$$
故定义
$$
L_3:=\overline E_3+\left(\frac72v+\frac{16}{5}\right)q_v
=A_3(\xi)v+B_3(\xi),
$$
$$
\boxed{
A_3=\frac72\beta-\frac{11}{25},\qquad
B_3=K-\frac12+\frac{16}{5}\beta.
}
\tag{17}
$$
它同样满足 $\deg_\xi A_3\le2,\deg_\xi B_3\le3$，并有完整原返回
$$
\boxed{\mu^3L_3
=E_{3,c}-\left(\frac75+\frac{32}{25}\mu\right)E_2.}
\tag{18}
$$
(8)、(15)、(18) 都可直接移项反向恢复原式。因此在相同 mu 单位环中，
$$
\boxed{(E_2,NV,E_{3,c})=(q_v,L_N,L_3).}
\tag{19}
$$
(19) 只指这三个必要原式的精确理想转换，其它原 N1、均值、q2 和 singleton N/P 仍要保留。

## 5. 二乘四模呈示保所有零头和厚度

令 $a=4/5$。在自由环境 $\mathcal B$ 中，一个一次式 $L=Av+B$ 乘 v 后的准确代表为
$$
vL=-\beta A+(B-aA)v,
$$
因为被减去的普通商恰为 $Aq_v$。所以
$\mathcal B/(L_N,L_3)$ 作为 $\mathcal A[\xi]$ 模，准确由矩阵
$$
\boxed{
\begin{pmatrix}
B_N&-\beta A_N&B_3&-\beta A_3\\
A_N&B_N-aA_N&A_3&B_3-aA_3
\end{pmatrix}
}
\tag{20}
$$
的 cokernel 呈示。

证明不需要任何秩假设：每个 $\mathcal B$ 元素都唯一写为 $c_0+c_1v$；
因此理想的所有倍数正由 $L_N,vL_N,L_3,vL_3$ 四列生成。
每列的普通 qv 商已经明列，(8)、(15)、(18) 又回到真正原方程。
这给模层面的相等，包括一切头同时为零、二次重根及几何幂零情形。

实际物理图再局部化原单位的像；这个操作保持上述精确来源，
但本文不把未局部化的二阶自由环境当成整个物理商的自由基。
也不根据“二乘四”预记秩为2或某个原目标已经可达。

## 6. 两个普通消元身份与未知六次头

对任意 $L=Av+B$，有
$$
\boxed{
A^2q_v-(Av+aA-B)L
=B^2-aAB+\beta A^2.
}
\tag{21}
$$
同时
$$
\boxed{A_NL_3-A_3L_N=A_NB_3-A_3B_N.}
\tag{22}
$$
因此可以得到原必要的两条同根标量，但不需要除 $A_N$、$A_3$ 或任意行列式。
若两头都消失，(20) 和 (21)–(22) 仍保留该完整分支，不换成任意一条单根关系。

为明确一个不能预付的头，考虑 (21) 取 $A=A_3,B=B_3$。
由 (17)，
$$
[\xi^2]\beta=-\frac{2M}{5\ell},\quad
[\xi^2]A_3=-\frac{7M}{5\ell},\quad
[\xi^3]B_3=\frac{2mM}{\ell^2}.
$$
交叉项 $aA_3B_3$ 的次数至多5。因此其六次头恰为
$$
\begin{aligned}
[\xi^6]\bigl(B_3^2-aA_3B_3+\beta A_3^2\bigr)
&=\frac{4m^2M^2}{\ell^4}-\frac{98M^3}{125\ell^3}\\
&=\boxed{-\frac{2M^2}{125\ell^4}(49M\ell-250m^2).}
\end{aligned}
\tag{23}
$$
$R_\mu=49M\ell-250m^2$ 在 mu0 谱矩图出现，并不因此在当前一般 mu 非零图成为单位。
本篇没有将 (23) 首一化；$R_\mu=0$ 的整个权零面必须保留。
这正区分已付的 mu 单位与未付的纯权头。

## 7. 新二次头零面的原定义

(13) 的唯一头零面可直接写成一个真正原线性条件
$$
G_\nu=M\sigma-u\mu(\kappa-\ell),\qquad
n_2=-\frac{G_\nu}{\ell\mu}.
\tag{24}
$$
由于 $M,\ell,\mu$ 都有明确原单位来源，整 $G_\nu=0$ 等价于
$$
\xi=\xi_0:=\frac{u(\kappa-\ell)}M .
\tag{25}
$$
这没有要求 $\kappa-\ell$ 非零。若另使用原 $\xi$ 单位，则其非零的同点像须由 (25) 支付，不能先把 $\kappa-\ell$ 移入裸权支持。

对任意 $F\in\mathcal A[\xi,v]$，普通幂差给
$$
F(\xi,v)-F(\xi_0,v)=(\xi-\xi_0)Q_F(\xi,v),
$$
从而
$$
F(\xi_0,v)=F(\xi,v)-\frac{G_\nu}{M\mu}Q_F(\xi,v).
\tag{26}
$$
与 (8)、(15)、(18) 合并，就保持完整原 $E_2,NV,E_{3,c},G_\nu$ 来源。
这个新增整头零面与旧 JN 曲线、固定 T 的另一 $\widehat B_N=0$ 面不同。
本篇没有对它执行矩阵或 gcd；新增 singleton N/P 须在这个同一点按真原定义加入。

## 8. 已付与未付的界限

本文的新增结果是整个真 f0 倒数图上的 (11)–(20)，以及 (21)–(26) 的普通原来源。
它以新的1009 mu 单位补齐剩余图的换元许可；特征零许可只引用旧结论。
没有把某个替代范数当原谱矩，没有倒未付头，没有选择一个 v 根。

它不宣布权基有限、不宣布任何新矩阵满秩，也不宣布整个 f0 排空。
旧泛域失败目标、JN 的29次冻结尾及旧自由 f/mu0 失败路线均不恢复；
后继只有确实新增的原限制和原方程可进入新的完整首次输入。
