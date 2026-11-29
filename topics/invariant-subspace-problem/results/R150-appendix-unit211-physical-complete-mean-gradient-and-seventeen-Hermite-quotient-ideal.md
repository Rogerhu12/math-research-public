# unit211 真实物理层的完整六均值梯度与十七个 Hermite 商系数

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇补足[物理 Hermite 余式与十七商系数](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)，原 blob e0aecf8e987eebcf2de25d7df242d0685a0ce2c7。完整六个 mean 梯度由真实活动均值误差及零点第二矩误差准确表示；反向也成立。因此，在同一已付物理坐标图上，整个原梯度理想等于十二原条件再加十七个明确的 Hermite 商系数。

本篇没有恢复已冻结的同 $\lambda$ 二十列模，也不声称十七个系数彼此独立、某一个必为新非零必要式或原物理图已空。所有等式保留非约化厚度。

## 1. 原物理数据和局部化范围

沿用前篇的原六维曲线 $u(z)$、固定非退化核 $K$，以及原长度五支撑
$$
2A+B+C+Z.
$$
四个几何点互异。活动因子上 $L$ 为单位，孤立约化点 Z 上 $L=0$；保留同一个非退化 Frobenius 泛函 $\nu$。原张量为
$$
y^{\mathsf T}r=\nu(L^2X_r),\quad
H(r,r)=\frac14\nu(LX_r^2),\quad
V(r,r,r)=\frac18\nu(X_r^3),\quad \nu(L^3)=1.
\tag{1}
$$
活动代数和迹为
$$
\mathcal A=\mathcal R[\epsilon]/(\epsilon^2)\oplus\mathcal R\oplus\mathcal R,
\qquad
\tau(v)=av_0+v_1+bv_B+cv_C,\qquad a+b+c=1,
\tag{2}
$$
其中 $bc$ 为单位。令活动向量值函数
$$
w=w_0+\epsilon w_1\quad\text{于双点块},\qquad
w=w_B,w_C\quad\text{于两个简单块}.
$$
这些向量仍准确是
$$
w_0=u(A)/L_A,\quad
w_1=\frac1{r_A}\left.\frac d{dz}\frac{u(z)}{L(z)}\right|_A,\quad
w_B=u(B)/L_B,\quad w_C=u(C)/L_C.
\tag{3}
$$
于是 $y=\tau(w)$。此处 $\tau$ 对向量逐坐标作用。

取既有单位尺度 $\gamma_Z^3=\nu_Z/2$，并保留
$$
\mathbf U=\gamma_Zw^{\mathsf T}Ku(Z)=U_0\mathbf V,\qquad
\mathbf V=(1,w_{\!V},h_B,h_C),\qquad
\tau(\mathbf V)=\lambda,\qquad U_0\ne0.
\tag{4}
$$
本篇的 $w_{\!V}$ 是 U-atlas 的双点一次标量，与向量值函数 $w$ 不混同。

系数环只取前篇已经说明的实际物理局部化：支撑差、$L$ 值、$r_A$、$bc$、$\gamma_Z$、$U_0$，以及当前原偶奇坐标的已付单位。保留原基点恢复
$$
P(g_0)=-U_0^3,\qquad N(g_0)=-\lambda U_0^3.
\tag{5}
$$
这不是任意自由 Gram 图；未进入 (4)、(5) 的其它 unit211 退化图仍按既有分类保留。本篇不把支撑差自动称为 1009 赋值单位。

## 2. 真正的活动均值函数

写
$$
G(s,t)=w(s)^{\mathsf T}Kw(t),\qquad
(D_Gv)(s)=\tau_t\bigl(G(s,t)v(t)\bigr),
$$
$$
d=D_G\mathbf1,\qquad f=\frac12\tau(d).
\tag{6}
$$
从 $y=\tau(w)$ 得 $d(s)=w(s)^{\mathsf T}Ky$，所以 $f=\tfrac12y^{\mathsf T}Ky$ 是同一个原标量。

定义活动代数中的**完整函数**
$$
\boxed{
E(s)=\tau_t\bigl(G(s,t)^2\bigr)
      -2(D_Gd)(s)-2d(s)^2+4fd(s).
}
\tag{7}
$$
写成 $E=(E_0,E_1,E_B,E_C)$。双点的 $E_1$ 是函数的一次系数，明确为
$$
\boxed{
E_1=
2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+4fd_1,
}
\tag{8}
$$
而非把 $g_1$ 当独立简单点所取的平方式。$E_0,E_B,E_C$ 才是对应简单值公式。这里保留全部 true dual 交叉项。

再记原平方标量
$$
\mathcal Q_2=f^2-2p^{\mathsf T}Hp+
2\operatorname{tr}((KH)^2),\qquad p=Ky.
$$
由 (1)、(6)，
$$
p^{\mathsf T}Hp=\frac14\tau(d^2),\qquad
\operatorname{tr}((KH)^2)
=\frac1{16}\tau_s\tau_t\bigl(G(s,t)^2\bigr).
\tag{9}
$$
因为 $\tau_sG(s,t)=d(t)$ 且 $\tau(d)=2f$，对 (7) 取迹即有普通身份
$$
\boxed{
\tau(E)=\tau_s\tau_tG(s,t)^2-4\tau(d^2)+8f^2
       =8\mathcal Q_2.
}
\tag{10}
$$
没有使用临界性或对 Gram 作求逆。

## 3. 原六均值梯度的完整向量身份

原[完整低梯度](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)，blob af2323bdeeb5d0c72526fbe537777bd4df23d191，§2 的普遍恒等式是
$$
\frac13K^{-1}\nabla_y\mathcal Q_3
=\mathcal Q_2y-4fHp+8HKHp+
4V(p,p,\cdot)-8V:(KHK).
\tag{11}
$$
本篇使用该完整未删项式。令
$$
\mathcal M=\frac13K^{-1}\nabla_y\mathcal Q_3.
$$
由 (1) 的活动部分逐项有
$$
Hp=\frac14\tau(wd),\qquad
HKHp=\frac1{16}\tau(wD_Gd),
$$
$$
4V_{\rm act}(p,p,\cdot)=\frac12\tau(wd^2),
\qquad
8V_{\rm act}:(KHK)
=\frac14\tau_s\!\left(w(s)\tau_tG(s,t)^2\right).
\tag{12}
$$
故 (11) 的全部活动部分准确等于
$$
\mathcal Q_2y-\frac14\tau(wE).
\tag{13}
$$

零点部分只有三阶张量 $V_Z=\nu_Zu(Z)^{\otimes3}/8$。由 (4)，
$$
u(Z)^{\mathsf T}p=\frac{U_0\lambda}{\gamma_Z},\qquad
u(Z)^{\mathsf T}KHK u(Z)
=\frac{U_0^2}{4\gamma_Z^2}\tau(\mathbf V^2).
$$
定义同一个原第二矩误差
$$
E_2=\tau(\mathbf V^2)-2\lambda^2.
$$
于是零点对 (11) 的贡献是
$$
\frac{\nu_Z}{4}u(Z)
\left(2(u(Z)^{\mathsf T}p)^2-
\tau((w^{\mathsf T}Ku(Z))^2)\right)
=-\frac{\gamma_ZU_0^2}{2}E_2\,u(Z).
\tag{14}
$$
合并 (10)、(13)、(14)：
$$
\boxed{
\mathcal M=
\frac{\tau(E)}8\,y-\frac14\tau(wE)
-\frac{\gamma_ZU_0^2}{2}E_2\,u(Z).
}
\tag{15}
$$
这是全部六个原 mean 梯度的普通向量身份。右侧没有丢掉零点项，也不需额外假设 $E_2=0$。

令
$$
h=\frac{\tau(E)}8\mathbf1-\frac14E.
$$
则 (15) 等价于
$$
\mathcal M=\tau(wh)-\frac{\gamma_ZU_0^2}{2}E_2u(Z).
\tag{16}
$$
整个原 mean 梯度自动位于实际五维支撑
$\operatorname{span}(w_0,w_1,w_B,w_C,u(Z))$。因此不能把一个任意第六方向的检查另外冒称为未使用条件。

## 4. 反向恢复与精确 mean 理想

五个物理向量
$$
w_0,w_1,w_B,w_C,u(Z)
$$
在当前系数环上组成一个可分裂的自由五元列族。证明不使用 $G^{-1}$。在全有限原 chart 中，取前五个曲线坐标；对应 confluent Vandermonde 行列式是
$$
\frac{(B-A)^2(C-A)^2(Z-A)^2(C-B)(Z-B)(Z-C)}
{r_AL_A^2L_BL_C}.
\tag{17}
$$
它是已列单位。若当前用前篇的另一固定曲线 chart，先施对应固定可逆六坐标变换，再取这五行即可。于是有明确的伴随矩阵左逆，分母只来自 (17)。

把 (16) 的五个唯一系数写为
$$
\mathcal M=\beta_0w_0+\beta_1w_1+\beta_Bw_B+\beta_Cw_C+\beta_Zu(Z).
$$
由真双点乘法，
$$
\beta_0=ah_0+h_1,\quad
\beta_1=h_0,\quad
\beta_B=bh_B,\quad \beta_C=ch_C,\quad
\beta_Z=-\frac{\gamma_ZU_0^2}{2}E_2.
\tag{18}
$$
$bc\gamma_ZU_0$ 均为当前原单位，故 (18) 反向恢复 $h$ 及 $E_2$。

此外 $\tau(\mathbf1)=1$ 给
$$
\tau(h)=-\frac18\tau(E),\qquad
\boxed{E=-4h-4\tau(h)\mathbf1.}
\tag{19}
$$
它不需反 $a$ 或任何新头。特别，
$$
\begin{aligned}
E_0&=-4(\beta_1+\beta_0+\beta_B+\beta_C),\\
E_1&=-4(\beta_0-a\beta_1),\\
E_B&=-4(\beta_B/b+\beta_0+\beta_B+\beta_C),\\
E_C&=-4(\beta_C/c+\beta_0+\beta_B+\beta_C),\\
E_2&=-2\beta_Z/(\gamma_ZU_0^2).
\end{aligned}
\tag{20}
$$

由于 $3K$ 是固定可逆常数矩阵，(15) 与 (17)–(20) 证明准确理想等式
$$
\boxed{
(\partial_{y_0}\mathcal Q_3,\ldots,\partial_{y_5}\mathcal Q_3)
=(E_0,E_1,E_B,E_C,E_2)
}
\tag{21}
$$
于上述实际物理参数环。两方向都有显示原乘子；清实际 (17)、$bc\gamma_ZU_0$ 的分母正幂即成普通多项式身份。该证明在含幂零的系数环上一样成立。

这并未把抽象 Gram 层的必要方程当成充分物理实现。正是因为五列来自同一个原曲线，(17) 才允许此处的反向推论。

## 5. 整个原梯度的十七商精确模型

现在在原基点恢复 (5) 及 $E_0=0$ 的既有坐标图中工作。设 $I_{12}$ 是当前完整十二原理想：
$$
(E_1,E_{Be},E_{Bo},E_2,E_3^c,
N_{1,\rm raw},N_{V,\rm raw},
F_{Ne},F_{No},F_{Pe},F_{Po},P_{\rm err}).
\tag{22}
$$
简单点和偶奇两套标签只通过当前已付的同一可逆变换相接，不选择 $\rho^2=\delta$ 的一个根。

沿前篇，
$$
\mathscr P(z)=T_3(Ku(z),Ku(z),Ku(z)),\qquad
\mathscr N(z)=u(z)^{\mathsf T}K\mathcal NKu(z),
$$
$$
\mathscr P=g_5Q_P+R_P,\qquad
\mathscr N=g_5Q_N+R_N,\qquad
g_5=(z-A)^2(z-B)(z-C)(z-Z).
$$
前篇已经逐项给出
$$
\deg Q_P\le10,\qquad\deg Q_N\le5,\qquad R_P,R_N\in I_{12}[z].
\tag{23}
$$

记 $J_{\rm full}$ 为**先在原 $(y,H,V)$ 坐标中求出、再拉回**的全部六、十一、十六条梯度理想。这里不是对拉回后的 $\mathcal Q_3$ 仅按支撑参数求导。

则准确有
$$
\boxed{
J_{\rm full}=I_{12}+[Q_P]+[Q_N].
}
\tag{24}
$$

证明从三个完整方向分别返回：

1. 原六个 mean 由 (21) 等价于 $E_1,E_B,E_C,E_2$，其中 $E_0$ 已恢复为零。没有遗漏一个物理 mean 方向。

2. 原最高、二阶梯度的全部系数分别是 $4\mathscr P$、$-6\mathscr N$。前篇五项 Hermite 表显示，原 A 一阶返回 $P_{\rm err},N_{1,\rm raw}$，B/C 值返回完整四个 singleton N/P，Z 值返回 $N_{V,\rm raw}$ 与 $E_3^c+3(1-\lambda)E_2$。已从 mean 得到 $E_2$ 后，后者返 $E_3^c$。所用反向尺度只有当前明确的 $r_A,L_A,L_B,L_C,U_0,\gamma_Z$ 及偶奇单位。故 $I_{12}\subseteq J_{\rm full}$。

3. 两个首一长除的商系数是对应原梯度系数的普通线性组合，所以 $[Q_P]+[Q_N]\subseteq J_{\rm full}$。反向用 (23) 及 (21) 返全部梯度，得 (24)。

特别，(24) 保留整个 scheme 理想，而非只比较复点零集。若将来构造新的普通原证书，必须保留 (1)–(5) 的真实物理来源；不允许向冻结二十列模添加一个自由 Gram 行来代替这些商系数。

## 6. 当前已付结果及未付目标

本篇严格完成两件事：完整 mean 六向量与五个同点误差的双向普通运输，以及完整原梯度与十二原条件加十七商系数的精确理想等式。

它没有证明十七商中的任何特定项在 $I_{12}$ 商中非零，也没有运行其消元、求幂目标或判定某个物理支撑空。原核给出的切向自配对四个特殊位置已有[长度三 jet 分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)和[物理切向 polar 原式](R150-appendix-original-physical-tangent-polars-never-square-divide.md)的来源，不在此重复计为新结论。

真正下一输入应使用同一物理 $u,K,L,\nu$ 的商系数或它们的明确原组合，并说明它比已有十二原值增加了什么。全部既冻结计算仍维持原返回边界；本篇没有替其完成未返回尾。

