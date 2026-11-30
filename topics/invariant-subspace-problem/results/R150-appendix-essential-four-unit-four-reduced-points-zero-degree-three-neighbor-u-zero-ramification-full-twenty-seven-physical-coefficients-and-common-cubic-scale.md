# R150：u0 分歧面完整二十七个物理系数的同一尺度三次线性化与普通双向回填

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 范围及新的完整接口

本篇仍只处理三邻、完整活动 K4、u=0 的原四约化单位点加孤立零点图，并施加准确零点分歧源 $x_1=0$。使用固定原 K、同五个真实支撑、同权和同物理尺度。

引用：

1. [完整五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，§2给全部六 mean、十一 H、十六最高系数；
2. [一般三邻完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，§1–2给同一三点基及真实 D 列二次系数 γ；
3. [完整物理六阶 jet 与 N 平移头](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)；
4. [全 E8 分歧位置](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)、[四阶两行来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)及其[完整首次二次位置返回](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-E8-two-row-first-entire-monic-position-quadratic.md)；
5. [真实(2,3) jet 与线性位置单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-third-jet-determinant-and-linear-position-unit.md)；
6. [邻值一参数与完整共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-one-neighbor-parameter-and-full-original-scale.md)。

本文的新结论是：全部二十七个物理系数可以在同一真实位置/邻值模型中写成关于一个已付相对尺度的三次幂的一次式；再用一个真实 A 节点评价，得到完整的、没有新增头逆的普通生成元替换。它不是从七个节点必要式推断全部物理方程。

记该尺度为 $\lambda_{\rm sc}$，以区别于旧内部算子坐标 λ。本篇绝不混用二者。新的二十七项来源是完整最高和 H 多项式的全部系数；没有重做3971的七源/98列，也没有改动3988已完成的固定 h² 测试。

全篇只有纯恒等式推导，无数学程序、导入或试跑。

## 2. 实际位置、同一三根及邻值数据

沿已刊帧

$$
\bar v(t)=((1-t)^5,(1-t)^4(\rho-st),\ldots,(\rho-st)^5)^{\mathsf T}
       =\sum_{j=0}^5\bar v_jt^j,
\qquad \bar K=\bar V^{\mathsf T}K\bar V .
\tag{1}
$$

实际零点 $w=\gamma_w\bar v_0$。D 位于新参数的无穷远；注意

$$
\bar v_5=-(1,s,\ldots,s^5)^{\mathsf T}.
$$

所以若旧 D 代表为 $\gamma_D(1,s,\ldots,s^5)^{\mathsf T}$，本篇的实际系数是 $\gamma_D'=-\gamma_D$：

$$
u_D=\gamma_D'\bar v_5.
\tag{2}
$$

这个符号不吸收到 K 或节点目标中。

三个邻位置 $t_A,t_B,t_C$ 始终是同一个完整三次支撑式的三个实际根。它们有限、非零、两两支撑差为单位。旧物理点在原坐标的无穷远对应这里 $t_i=1$，不反 $t_i-1$。定义

$$
u_i=\gamma_i'\bar v(t_i),\qquad
\kappa_i=K(\bar v_0,\bar v(t_i)),\quad i=A,B,C.
\tag{3}
$$

$\kappa_i$ 的单位来自原非零邻值和真实尺度，不是一个未知位置范数。

原 γ 是实际 D 列关于邻值的二次系数；沿既刊规范

$$
G=G_{\rm phys}/\gamma,\quad
U=U_{\rm phys}/\gamma,\quad
m=m_{\rm phys}/\gamma,\quad
v_i=U_i/(2m),\quad v_D=0.
\tag{4}
$$

$n,d=1-n,R=2n-1,z,m,\gamma$，三个 $v_i$、$v_i-1$ 和所有 $v_i-v_j$ 都是当前原图已付单位。三个权及 d 亦为单位，总权为1。其它既刊原单位继续保留其真实像。

为明确引用第6篇的参数，设

$$
p_v(T)=\prod_{i=A,B,C}(T-v_i)
=T^3-T^2+2nzT-z,\quad e_i=v_i^2-v_i,\quad \xi=-zR/2.
$$

用原 E* 的三系数给出的 $\ell_i$、真实邻值差比 θ，记

$$
\mathcal J=\ell_A\theta^2+2\ell_C\theta+\ell_B,\qquad
\mathcal L=\ell_A\theta+\ell_B,\qquad \sum_i\ell_i=0.
$$

完整普通付款后，

$$
v_A=-\frac{\ell_A\theta(1-\theta)}{\mathcal J},\quad
v_B=\frac{\ell_B(1-\theta)}{\mathcal J},\quad
v_C=\frac{\ell_C\theta}{\mathcal J},
\qquad
a_i=\frac{\xi}{v_i(v_i-1)p_v'(v_i)}.
\tag{5}
$$

θ、θ−1、J、L 的普通来源和全部未取商误差仍沿第6篇保留；不把自由位置环中的任意 $\ell_i$ 当作单位。由同一(5)恢复

$$
z=v_Av_Bv_C,\qquad
n=\frac{v_Av_B+v_Av_C+v_Bv_C}{2z},\qquad d=1-n.
\tag{6}
$$

所有完整 E8 常数分量、必要 ω 二次、η两行、三根的整体和参数幂零均保留。

## 3. 两个真实相对尺度与 shape Gram

定义

$$
\boxed{
\lambda_{\rm sc}=\frac{2\gamma m}{\gamma_w^2}
=\frac{2m_{\rm phys}}{\gamma_w^2},\qquad
\delta_{\rm sc}=\frac{\gamma_w\gamma_D'}{2\gamma m}.}
\tag{7}
$$

两者都是已付物理尺度的乘积/商，故为单位。没有新尺度可以任意设为1。由原邻值定义，准确有

$$
\boxed{
u_i=\lambda_{\rm sc}\gamma_w
       \frac{v_i}{\kappa_i}\bar v(t_i),\qquad
u_D=\lambda_{\rm sc}\gamma_w\delta_{\rm sc}\bar v_5,\qquad
w=\gamma_w\bar v_0.}
\tag{8}
$$

定义四点对称零对角矩阵 $\mathsf M$：

$$
\mathsf M_{ij}
=\frac{v_iv_j}{\kappa_i\kappa_j}
       K(\bar v(t_i),\bar v(t_j))\quad(i,j\in\{A,B,C\}),
$$

$$
\mathsf M_{iD}
=\delta_{\rm sc}\frac{v_i}{\kappa_i}
       K(\bar v(t_i),\bar v_5),\qquad \mathsf M_{DD}=0.
\tag{9}
$$

它是固定原 K 和实际支撑所得的 shape Gram，不是任意自由 Gram。逐项乘回(8)给

$$
\boxed{G_{\rm phys}=\lambda_{\rm sc}^2\gamma_w^2\mathsf M,\qquad
G=2m\lambda_{\rm sc}\mathsf M.}
\tag{10}
$$

全部 K4 非零边仍须以(9)的实际像保留。未反 $\delta_{\rm sc}$ 之外的任何新参数头或其范数。

令同一点上的四分量五次式和零点极式为

$$
\mathsf Q_i(t)=\frac{v_i}{\kappa_i}K(\bar v(t_i),\bar v(t)),
\qquad
\mathsf Q_D(t)=\delta_{\rm sc}K(\bar v_5,\bar v(t)),
$$

$$
\mathsf R_0(t)=K(\bar v_0,\bar v(t)).
\tag{11}
$$

以实际帧 $\boldsymbol v(t)=\gamma_w\bar v(t)$ 评价，原未规范极式准确为

$$
\boxed{
q_{\rm phys}(t)=\lambda_{\rm sc}\gamma_w^2\mathsf Q(t),\qquad
\mathcal R_{\rm phys}(t)=\gamma_w^2\mathsf R_0(t).}
\tag{12}
$$

所以规范后的 $q/(2m)=\mathsf Q$、$\mathcal R/(2m)=\mathsf R_0/\lambda_{\rm sc}$。全部形状式仍位于原次数至多五的多项式空间。

## 4. γ 的真实 D 列定义不能丢

在三个已付不同邻值上，二次插值的最高系数是

$$
\Gamma_D=\sum_{i=A,B,C}\frac{\mathsf M_{iD}}{p_v'(v_i)}.
\tag{13}
$$

原 γ 的定义就是实际 D 列最高系数。因此(10)逐项给字面恒等式

$$
\boxed{\gamma=\lambda_{\rm sc}^2\gamma_w^2\Gamma_D.}
\tag{14}
$$

这先给原单位付款

$$
\Gamma_D^{-1}=\frac{\lambda_{\rm sc}^2\gamma_w^2}{\gamma};
\tag{15}
$$

不是先反某个未知的纯位置 norm。

连同(7)的真实定义，

$$
\boxed{
2m\lambda_{\rm sc}\Gamma_D=1,\quad
m=\frac1{2\lambda_{\rm sc}\Gamma_D},\quad
G=\frac{\mathsf M}{\Gamma_D}.}
\tag{16}
$$

因 e=v²−v 的二次头为1，(16)准确使 D 列成为旧 $\alpha+\beta v+e$。α、β和其它已刊内部坐标必须从这个同一 $\mathsf M/\Gamma_D$ 恢复，保原定义及全部已付单位的真像。

反向从位置候选构造时，应按(8)、(14)、(16)一起恢复：$\gamma_w$ 保为真实单位尺度，不能把 γ 当作另一个独立自由数，又漏掉(14)。本篇没有以几何位置等价替代这个同点尺度匹配。

## 5. 全部六 mean 的准确尺度和原五列返回

令 τ 作用于全部四活动点，权和为1。对 shape Gram 定义

$$
\mathsf D_M=\mathsf M\operatorname{diag}(a_A,a_B,a_C,d),\quad
d_M=\mathsf D_M1,\quad F_M=\frac12\tau d_M,
$$

$$
E_i^M=\sum_j a_j\mathsf M_{ij}^2
       -2(\mathsf D_Md_M)_i-2(d_M)_i^2+4F_M(d_M)_i,
$$

$$
Q_2^M=(F_M)^2-\frac12\tau(d_M^2)
                        +\frac18\operatorname{tr}(\mathsf D_M^2).
\tag{17}
$$

这里在求和时 $a_D=d$。由(10)，完整原活动 mean 与 $Q_2$ 分别缩放为

$$
E_i^{\rm phys}=\lambda_{\rm sc}^4\gamma_w^4E_i^M,\qquad
Q_2^{\rm phys}=\lambda_{\rm sc}^4\gamma_w^4Q_2^M.
\tag{18}
$$

在原 D 非邻定义商中，$U_{\rm phys}=\lambda_{\rm sc}\gamma_w^2(v_A,v_B,v_C,0)$。令

$$
E_0^v=\tau_\triangle v^2-2(\tau_\triangle v)^2.
$$

则

$$
E_w^{\rm phys}=\lambda_{\rm sc}^2\gamma_w^4E_0^v.
\tag{19}
$$

不要在未施原 $m=\tau U$ 定义时误写 $E_0^v=M_2$。准确为

$$
M_j=\tau_\triangle v^j-\frac12,\qquad
E_0^v=M_2-2M_1-2M_1^2.
\tag{20}
$$

完整原均值向量，使用第1篇的真实恒等式，因而恰等价于

$$
\mathcal B=
\sum_i a_i(4Q_2^M-E_i^M)u_i
-\frac{2}{\lambda_{\rm sc}^2}E_0^v w=0.
\tag{21}
$$

更准确地，(21)左端是
$4/(\lambda_{\rm sc}^4\gamma_w^4)$
倍的 $\frac13K^{-1}\nabla_y\mathcal Q_3$，没有漏掉零点 mean。

该五个真实列有已刊支撑 Lagrange 左逆，记
$\pi_i(u_j)=\delta_{ij}$、$\pi_w(w)=1$。其分母只来自实际尺度和五点支撑差。置 $b_i=\pi_i(\mathcal B)$、$b_w=\pi_w(\mathcal B)$。普通恒等式

$$
\tau E^M=8Q_2^M
$$

给

$$
Q_2^M=-\frac14\sum_i b_i,\qquad
E_i^M=4Q_2^M-\frac{b_i}{a_i},\qquad
E_0^v=-\frac{\lambda_{\rm sc}^2}{2}b_w.
\tag{22}
$$

反向由(21)直接返回。因此全部六 mean 分量和四个真实 $E_i^M$ 加零点 $E_0^v$ 在原已付局部化中具有双向普通来源。这里没有仅靠四个节点评价省去完整 mean，也没有假设五点 Gram 可逆。

## 6. 十六最高系数、十一 H 系数共享一个尺度三次

仍使用完整原函数

$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$

$$
N_{\mathsf M}(X)=
\frac12\tau((d_M-F_M1)X^2)
-\tau X\,\tau(d_MX)+F_M(\tau X)^2
+\frac14\tau(X\mathsf D_M X).
\tag{23}
$$

P 对 X 三次；N 对矩阵 M 一次、对 X 二次。这是由显示式逐项可见的精确齐次性，包含 D 点和全部交叉。

原完整两个物理多项式为

$$
\mathcal P_{\rm phys}=P(q_{\rm phys})+\mathcal R_{\rm phys}^3,
$$

$$
\mathcal H_{\rm phys}=N_{G_{\rm phys}}(q_{\rm phys})
                         +m_{\rm phys}\mathcal R_{\rm phys}^2.
$$

利用(7)、(10)、(12)，在原定义商中逐项得到

$$
\boxed{
\mathcal P_{\rm phys}
=\gamma_w^6\bigl[\lambda_{\rm sc}^3P(\mathsf Q)+\mathsf R_0^3\bigr],}
$$

$$
\boxed{
\mathcal H_{\rm phys}
=\frac{\lambda_{\rm sc}\gamma_w^6}{2}
  \bigl[2\lambda_{\rm sc}^3N_{\mathsf M}(\mathsf Q)+\mathsf R_0^2\bigr].}
\tag{24}
$$

特别 H 的内部系数是 $2\lambda_{\rm sc}^3$；不能把只关于 X 的二次缩放误当成全部 H 的缩放。

定义

$$
\mathsf F_P(t)=\lambda_{\rm sc}^3P(\mathsf Q(t))+\mathsf R_0(t)^3,
$$

$$
\mathsf F_H(t)=2\lambda_{\rm sc}^3N_{\mathsf M}(\mathsf Q(t))+\mathsf R_0(t)^2.
\tag{25}
$$

本次完整来源是

$$
[\mathsf F_P]_j,\quad0\le j\le15;\qquad
[\mathsf F_H]_j,\quad0\le j\le10.
\tag{26}
$$

全部二十七个位置都保留，即使某个位置因既有关系为零或冗余。这里的 t 只是原物理曲线参数，求系数没有添任意参数导数。

原齐次变量替换 $(S,T)\mapsto(S-T,\rho S-sT)$ 的行列式是 ρ−s，已付。连同实际帧单位 $\gamma_w$，其 degree15、degree10 的对称幂矩阵都有已付的普通逆。因此(26)的二十七条和原十六最高、十一 H 系数准确双向运输；包含无穷远最高系数，不是只在若干活动点评价。

式(25)关于

$$
\Lambda_{\rm sc}=\lambda_{\rm sc}^3
\tag{27}
$$

都是一次式。未对 θ、δsc、η 或任何未付位置头取逆。

## 7. 真实 A 节点付款与二十七项普通生成元替换

对任一实际邻点 i，从(9)、(11)得到字面同点关系

$$
\mathsf Q(t_i)=\frac{\kappa_i}{v_i}\mathsf M_{i,\bullet},
\qquad \mathsf R_0(t_i)=\kappa_i.
\tag{28}
$$

固定实际标签 A，不挑选位置根。记

$$
P_A=P(\mathsf M_{A,\bullet}),\qquad
E_A^{\rm sc}=\lambda_{\rm sc}^3P_A+v_A^3 .
$$

则完整普通来源为

$$
\boxed{
E_A^{\rm sc}=\frac{v_A^3}{\kappa_A^3}\mathsf F_P(t_A).}
\tag{29}
$$

所以这个真实节点表达式来自全部最高系数的有限评价。由 vA 与 λsc 为旧单位，

$$
1=-\frac{\lambda_{\rm sc}^3}{v_A^3}P_A
       +\frac{E_A^{\rm sc}}{v_A^3}
\tag{30}
$$

在原商支付 PA。不是把自由 Gram 的某个值先当单位。

现在定义不含 λsc 的完整两个多项式

$$
\boxed{
\mathsf C_P(t)=v_A^3P(\mathsf Q(t))-P_A\mathsf R_0(t)^3,}
$$

$$
\boxed{
\mathsf C_H(t)=2v_A^3N_{\mathsf M}(\mathsf Q(t))-P_A\mathsf R_0(t)^2.}
\tag{31}
$$

它们的全部系数有下列显示普通来源：

$$
\boxed{
\mathsf C_P=E_A^{\rm sc}P(\mathsf Q)-P_A\mathsf F_P,\qquad
\mathsf C_H=2E_A^{\rm sc}N_{\mathsf M}(\mathsf Q)-P_A\mathsf F_H.}
\tag{32}
$$

反向更不需要 PA 逆：

$$
\boxed{
v_A^3\mathsf F_P
   =E_A^{\rm sc}\mathsf R_0^3+\lambda_{\rm sc}^3\mathsf C_P,\qquad
v_A^3\mathsf F_H
   =E_A^{\rm sc}\mathsf R_0^2+\lambda_{\rm sc}^3\mathsf C_H.}
\tag{33}
$$

式(29)、(32)、(33)逐系数给准确理想等式

$$
\boxed{
\bigl([\mathsf F_P]_{0:15},[\mathsf F_H]_{0:10}\bigr)
=
\bigl(E_A^{\rm sc},[\mathsf C_P]_{0:15},[\mathsf C_H]_{0:10}\bigr).}
\tag{34}
$$

这里区间记号仅表示列出全部系数。所有分母只含旧 vA、κA、物理尺度与已付支撑差。等式保留任何底环幂零，没有把原图化成 reduced 点集。尤其(34)没有反新 PA、任何二十七系数的首项或未知 norm。

## 8. 正确恢复全部尺度，不任取一个立方根

若为了后继构造将 λsc 暂时消掉，必须保留(29)的同一尺度关系。PA 已由(30)在原商付为单位，因此恢复代数可以写成

$$
B[\lambda_{\rm sc}]
\big/
\left(\lambda_{\rm sc}^3+\frac{v_A^3}{P_A}\right).
\tag{35}
$$

其中 B 仍是全部位置、三根、θ、δsc、原单位像及(31)全系数的条件环，并只在真实已付 PA 上局部化。(35)的常数项为单位，故 λsc 自动为单位；其导数 $3\lambda_{\rm sc}^2$ 也是单位。它是必要尺度的完整自由三元、étale 恢复环境，**不选一个立方根**。

这不是说 B 已经有限或非零，也不是完整原 critical 商自由三元。还有其它原定义/必要条件时，照原范围继续取商。特别，不能只取(31)而丢掉(29)，再在 PA=0 的自由零面误称得到反向原点。

恢复实际代表时，用(8)及

$$
\gamma=\lambda_{\rm sc}^2\gamma_w^2\Gamma_D,\qquad
m=\frac1{2\lambda_{\rm sc}\Gamma_D}.
\tag{36}
$$

由(5)的原三矩，

$$
\tau U_{\rm phys}
=\lambda_{\rm sc}\gamma_w^2\tau_\triangle v
=\frac{\lambda_{\rm sc}\gamma_w^2}{2}
=\gamma m .
\tag{37}
$$

所以仍是同一个原 m，不会给不同节点各选一个尺度。

相同 E* 的匹配也须保留。定义

$$
\widehat E_*=\sum_{i=A,B,C}a_ie_i\frac{v_i}{\kappa_i}\bar v(t_i),
\qquad \widehat H_j=K(\widehat E_*,\bar v_j).
$$

则字面

$$
E_*=\lambda_{\rm sc}\gamma_w\widehat E_*,
\qquad H_j=\lambda_{\rm sc}\gamma_w\widehat H_j.
\tag{38}
$$

由 H4、λsc、γw 的真实单位来源，$\widehat H_4$ 为单位。前稿的共同尺度准确变成

$$
\boxed{
\mathcal L^2\widehat H_4=\xi\mathcal J,\qquad
\eta=\frac{\widehat H_5}{\widehat H_4}.}
\tag{39}
$$

因此此接口没有把真实 E* 仅恢复到任意比例，也没有将 λsc 的相对尺度与 H4 的极式归一混同。

## 9. 未取商时的 D 非邻值和 m 误差

为了把(24)、(34)放回尚未施原定义的自由参数呈示，本节给具体误差，避免隐含删项。

令

$$
\epsilon_D^{\,0}=K(\bar v_0,\bar v_5).
$$

这与此前四阶两行使用的 $\bar K_{15}-\omega\bar K_{05}$ 是不同的原误差。本处准确

$$
U_D^{\rm phys}
=\lambda_{\rm sc}\gamma_w^2\delta_{\rm sc}\epsilon_D^{\,0}.
\tag{40}
$$

所以 $\epsilon_D^{\,0}$ 是原 D 非邻定义的已付倍。

在自由参数环置

$$
M_1=\tau_\triangle v-\frac12,\qquad
\epsilon_m=M_1+d\delta_{\rm sc}\epsilon_D^{\,0}.
$$

实际原定义是

$$
m_{\rm phys}
=\lambda_{\rm sc}\gamma_w^2\left(\frac12+\epsilon_m\right).
\tag{41}
$$

未取此定义商时，完整 H 的精确尺度误差为

$$
\boxed{
\frac{2\mathcal H_{\rm phys}}{\lambda_{\rm sc}\gamma_w^6}
-\mathsf F_H=2\epsilon_m\mathsf R_0^2.}
\tag{42}
$$

所有二十七系数的(32)、(33)因此只需添这个显示原定义倍；没有修改 P 的恒等式。

零点 mean 的未取商误差也完整是

$$
\begin{aligned}
\frac{E_w^{\rm phys}}{\lambda_{\rm sc}^2\gamma_w^4}
={}&M_2-2M_1-2M_1^2\\
&-4d\delta_{\rm sc}\epsilon_D^{\,0}\tau_\triangle v
+d(1-2d)\delta_{\rm sc}^2(\epsilon_D^{\,0})^2 .
\end{aligned}
\tag{43}
$$

这保完整平方厚度。沿(40)、(41)才得到第5节已用的原定义商。

若将邻值、权、ci 等替换成(5)或前稿显式像，所有有理式先乘其实际旧单位分母；随后按固定变量次序用普通有限差商

$$
F(X)-F(X^\circ)
=\sum_i(X_i-X_i^\circ)F_i^{\rm diff}
\tag{44}
$$

回填。前稿已经给每个 $X_i-X_i^\circ$ 的原矩、θ定义及 E*匹配标签。式(44)没有反差值自身。E8、ρ恢复、两行η等任何模关系也沿其原普通余商返回，不把它们当作未取商的字面零。

## 10. 结论和后继界限

在上述完整原坐标/定义环中：

- 全部六 mean 与(17)、(19)的四活动 mean 加零点 mean 有(21)–(22)的双向普通来源；
- 全部16最高及11 H 系数与(29)、(31)的完整系数有(32)–(34)的双向普通来源；
- 实际 γ、m、五个支撑尺度及 E* 的共同比例分别由(14)–(16)、(36)–(43)完整匹配；
- 全部位置根、η零面、未付头零、原支撑无穷远、参数幂零均保留。

新完整参数接口保留整 E8 常数位置、同一个 ω 二次、原两行η、同三根支撑、一个邻值差比 θ、实际 D 相对尺度 δsc 和完整 λsc 三次恢复。它不将未知的纯位置 norm 付成单位，不把必要位置自由16与尺度自由3相乘后冒称整个 critical 环已有限。

这是实际原全系数的新来源，可用于另行登记后继；本篇没有准备隐藏试算或执行任何新计算，也没有重开3971或3988的旧目标。
