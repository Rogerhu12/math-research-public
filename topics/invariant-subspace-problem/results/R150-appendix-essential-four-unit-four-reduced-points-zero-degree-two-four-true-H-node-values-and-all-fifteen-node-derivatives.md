# R150：degree2 两参数图的四个真正 H 节点值与全部十五节点偏导

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

本文加入四个来自原十一条 $H$ 的同点必要条件。它们在已成两参数图中不含平方根符号，并与全部十五个普通节点偏导有完整的三角转换。这里没有执行消元或数学程序；四个新值的联合零集尚未判定，完整物理系数条件继续保留。

## 1. 同一原图及归一化

沿用 [degree2 两参数完整四 mean、四三次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-three-mean-factors-and-two-parameter-four-original-cubics.md)。权和零行是

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\qquad K(w,u_C)=K(w,u_D)=0.
$$

用已付原边 $s=K(u_A,u_B)$ 归一化全部 Gram。记

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad n=\delta^2=1-4\pi,
$$

$$
\mathscr L=X-T-\delta Z,\quad
\mathscr K=M-3\alpha-2\pi Z,\quad
F=2\alpha+\pi Z,\quad \gamma=g/s.
\tag{1}
$$

所有原 weight、rank、物理位置及已付单位像仍保留。特别 $a,\delta,\alpha,n,s$ 都是同一原商里的单位。以下 $G$ 指归一化四点 Gram；其对角为零，$G_{AB}=1$。

四个实际行和为

$$
d_A=M+a/2,\quad d_B=M-a/2,\quad
d_C=3\alpha+d(T+Z),\quad d_D=3\alpha+c(Z-T).
$$

原 $H(w)=0$ 给

$$
c(G_{AC}-G_{BC})+d(G_{AD}-G_{BD})=3a.
\tag{2}
$$

记 $\tau f=\sum_i a_i f_i$，$\mathsf D=G\operatorname{diag}(a_i)$。真正原活动二次式为

$$
N_B(z)=\frac12\tau((d-F)z^2)
-\tau z\,\tau(dz)+F(\tau z)^2+\frac14\tau(z\mathsf Dz).
\tag{3}
$$

本支 $m=\tau(\gamma,\gamma,0,0)=0$，因此完整原二次式就是 $N_B$，没有被删去的零点平方项。

## 2. 十五个普通节点偏导的完整三角桥

先在独立的普通节点矩中微分，再施加活动点的真实矩值

$$
\Lambda(X_i)=a_i,\quad
\Lambda(X_i^2)=b_i=a_i(a_i-\tfrac12),\quad
\Lambda(X_i^3)=a_i(a_i-\tfrac12)(a_i-1).
$$

零点的三个普通矩是 $(0,0,1)$。令完整归一化 graph quadratic 为

$$
\mathcal E=\sum_{i<j}G_{ij}X_iX_j+
\gamma X_w(X_A+X_B).
$$

对任一活动节点 $i$，写

$$
\mathcal E=\mathcal E_i+X_i L_i,\qquad
L_i=\sum_{j\ne i}G_{ij}X_j+U_iX_w,\quad
(U_A,U_B,U_C,U_D)=(\gamma,\gamma,0,0).
$$

于是三个真正普通偏导为

$$
\mathcal A_i=3\Lambda(L_i\mathcal E_i^2),\quad
\mathcal B_i=3\Lambda(L_i^2\mathcal E_i),\quad
\mathcal C_i=\Lambda(L_i^3).
\tag{4}
$$

由 $\mathcal E=\mathcal E_i+X_iL_i$ 直接展开得两个普通多项式身份：

$$
\boxed{\mathcal B_i+3a_i\mathcal C_i=3\Lambda(L_i^2\mathcal E),}
\tag{5}
$$

$$
\boxed{\mathcal A_i+2a_i\mathcal B_i+3b_i\mathcal C_i
=3\Lambda(L_i\mathcal E^2).}
\tag{6}
$$

它们没有使用未知参数方向的偏导，也没有在微分前把第二、第三矩当作第一矩的函数。

设 $G_i=(G_{iA},G_{iB},G_{iC},G_{iD})$。完整矩展开给

$$
\Lambda(L_i^2\mathcal E)=N_B(G_i)+mU_i^2=N_B(G_i).
\tag{7}
$$

例如活动部分的五项恰为

$$
F d_i^2-\frac F2e_i-d_i(\mathsf Dd)_i+
\frac12\sum_j a_jd_jG_{ij}^2+
\frac14\sum_{j,k}a_ja_kG_{ij}G_{jk}G_{ik}.
$$

这是 (3) 在同一行的直接值。零点第三矩贡献精确为 $mU_i^2$，在当前权关系中为零；不是忽略零点。

令

$$
E_j=e_j-2(\mathsf Dd)_j-2d_j^2+4Fd_j,\qquad
E_w=\tau U^2-2m^2,
$$

$$
Q_2=F^2-\frac12\tau d^2+\frac18\operatorname{tr}\mathsf D^2.
$$

相同完整矩展开得到

$$
\Lambda(L_i\mathcal E^2)
=\sum_j a_j(Q_2-E_j/4)G_{ij}-\frac12E_wU_i.
\tag{8}
$$

其普通来源也可由
$\Lambda(X_jf)=a_j\Lambda f-\frac12\Lambda(X_j\partial_jf)$
对 $\mathcal E^2$ 直接推出：$\Lambda(X_jL_j\mathcal E)=a_jE_j/4$。零点则给
$\Lambda(X_w\mathcal E^2)=-E_w/2$。因此 (8) 保留全部原六 mean 的来源。

由于 $\sum_j a_jE_j=8Q_2$，右端 (8) 属于完整 mean 理想。记其右端为 $M_i$，并记 $H_i=N_B(G_i)$。反向恢复完整为

$$
\mathcal B_i=3H_i-3a_i\mathcal C_i,
$$

$$
\mathcal A_i=3M_i-6a_iH_i+(6a_i^2-3b_i)\mathcal C_i.
\tag{9}
$$

故在保留完整 mean 的同一原图上，全部十二个活动节点偏导精确等价于四个 $\mathcal C_i$ 和四个 $H_i$。

零节点的三式已经有 [普通原身份](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)：

$$
\mathcal C_w=0,\qquad
\mathcal B_w=3N_B(U),\qquad
\mathcal A_w=-\frac{3a\gamma}{4}(E_A-E_B).
\tag{10}
$$

$N_B(U)=0$ 正是 (2) 的原 $H(w)$ 来源。这样，保留完整 mean 与 (2) 后，(9)–(10) 覆盖全部十五节点偏导，既不漏活动 $\mathcal A_i,\mathcal B_i$，也不把四个 $\mathcal C_i$ 误当全部节点条件。

## 3. 一个完全纯权的真 N 二次形式

活动四坐标改写为

$$
U=(z_A+z_B)/2,\quad D=z_A-z_B,\quad
W=cz_C+dz_D,\quad V=z_C-z_D.
$$

由 (3) 及 (2) 的真实 Gram 展开，

$$
\begin{aligned}
N_B={}&U[a(\mathscr K+\pi Z)D+\alpha W/2+\pi TV/2]\\
&+\alpha(1/4-M+F)D^2+a(\alpha-M/2)DW\\
&+\frac{a\pi}{2}(\mathscr L-T-\delta Z)DV
-\frac\alpha2W^2+\frac{\pi\delta Z}{2}WV\\
&+\frac\pi2(\alpha+\delta T+nZ)V^2.
\end{aligned}
\tag{11}
$$

这是已刊 [原平面四次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-unique-smooth-projection-and-original-plane-quartic.md) 的同一原二次式。

现在仅作单位线性变换

$$
Y=aD,\quad \bar V=\delta V,\quad
\bar T=\delta T,\quad \bar L=\delta\mathscr L,\quad
\bar X=\delta X,\quad \chi=\pi/n.
$$

定义

$$
\begin{aligned}
\mathcal N(U,Y,W,\bar V)={}&
U[(\mathscr K+\pi Z)Y+\alpha W/2+\chi\bar T\bar V/2]\\
&+(1/4-M+F)Y^2+(\alpha-M/2)YW\\
&+\frac\chi2(\bar L-\bar T-nZ)Y\bar V
-\frac\alpha2W^2+\frac{\pi Z}{2}W\bar V\\
&+\frac\chi2(\alpha+\bar T+nZ)\bar V^2.
\end{aligned}
\tag{12}
$$

则 $N_B(U,D,W,V)=\mathcal N(U,aD,W,\delta V)$ 是完整普通身份。没有约去任何新首项。

在两参数图中，(12) 的全部系数不含 $a,\delta$ 的符号。准确输入是

$$
\bar T=\alpha(\nu-2),\quad nZ=2\alpha x,\quad
\bar L=\alpha r/\chi,\quad
\bar X=\alpha[r/\chi+\nu-2+2x].
\tag{13}
$$

$\alpha,n,\pi,r,\mathscr K,M,F$ 则采用同一已刊有理恢复。其所有分母的支付保持原等式，不以分母 norm 代替。

## 4. 四行的两个对称分解

记 $\mathcal N(p,q)$ 为 (12) 的对称双线性极化，即

$$
\mathcal N(p,q)=\frac{\mathcal N(p+q)-\mathcal N(p)-\mathcal N(q)}2.
$$

邻点 $A,B$ 的真实 Gram 行在 $(U,Y,W,\bar V)$ 坐标中是

$$
p_{AB}+a h_{AB},\qquad p_{AB}-a h_{AB},
$$

$$
p_{AB}=(1/2,0,M,\bar X),\qquad
h_{AB}=(0,-1,3/2,\bar T/(2\alpha)).
\tag{14}
$$

例如 $A$ 行的原活动坐标为 $(0,1,G_{AC},G_{AD})$，故其 $D=-1$、$Y=-a$、$W=M+3a/2$、$\bar V=\bar X+\bar T/(2a)$，逐项就是 (14)。没有交换两个节点的尺度。

外围 $C,D$ 两行则是

$$
p_{CD}+\delta h_{CD},\qquad p_{CD}-\delta h_{CD},
$$

$$
p_{CD}=(M+\bar X/2,\,3\alpha+\bar T/2,\,Z/2,\,0),
$$

$$
h_{CD}=(\bar X/(2n),\,\bar T/(2n),\,Z/2,\,-Z).
\tag{15}
$$

例如 $C$ 行是 $(G_{AC},G_{BC},0,Z)$，其
$U=M+dX$、$Y=3\alpha+dT$、$W=dZ$、$\bar V=-\delta Z$。利用 $\delta^2=n$ 便逐项返回 (15)。$D$ 行是同一共轭，未任选 $\delta$ 的根。

因此以下四式全为纯 $(\nu,x)$ 有理式：

$$
\boxed{
H_{AB}^{-}=4\mathcal N(p_{AB},h_{AB})
=\frac{H_A-H_B}{a},
}
$$

$$
\boxed{
H_{AB}^{+}=2\mathcal N(p_{AB})+2\alpha\mathcal N(h_{AB})
=H_A+H_B,
}
\tag{16}
$$

$$
\boxed{
H_{CD}^{+}=2\mathcal N(p_{CD})+2n\mathcal N(h_{CD})
=H_C+H_D,
}
$$

$$
\boxed{
H_{CD}^{-}=4n\mathcal N(p_{CD},h_{CD})
=\delta(H_C-H_D).
}
\tag{17}
$$

反向完整为

$$
H_A=(H_{AB}^{+}+aH_{AB}^{-})/2,\quad
H_B=(H_{AB}^{+}-aH_{AB}^{-})/2,
$$

$$
H_C=(H_{CD}^{+}+H_{CD}^{-}/\delta)/2,\quad
H_D=(H_{CD}^{+}-H_{CD}^{-}/\delta)/2.
\tag{18}
$$

(16)–(18) 是普通局部化理想等式，不是仅集合上的平方根对称论证；全部逆都是原 $a,\delta$ 和有理常数。

作为显式核对，第一条差式在未约掉四 mean 前就是

$$
\begin{aligned}
H_{AB}^{-}={}&M^2-(5\alpha+1)M+15\alpha/4+\pi Z
+\frac{\pi T^2}{4\alpha}
+\frac{\pi\delta ZTM}{2\alpha}\\
&+\pi X\left[
-\mathscr L+2T+\frac52\delta Z+
\frac{\delta T^2}{\alpha}+\frac{nZT}{\alpha}
\right].
\end{aligned}
\tag{19}
$$

其来源只是 (14) 的完整二次极化，未引入新消元分母。其它三式可直接使用 (12)、(14)、(15) 保持短的普通表示。

## 5. 四 H 的真实物理来源

令 $u_i=\gamma_i v_{\rm hom}(z_i)$ 为同一实际物理代表，在相应 projective 参数图上 $\gamma_i$ 是单位。设 $q_j(z)=K(u_j,v_{\rm hom}(z))$。原十一条 $H$ 系数给完整 binary decic

$$
\mathcal H(z)=N_{\rm raw}(q(z))=0.
$$

因为 $q(z_i)=sG_i/\gamma_i$，且 $N_{\rm raw}=sN_B$，准确尺度为

$$
\boxed{H_i=\frac{\gamma_i^2}{s^3}\mathcal H(z_i).}
\tag{20}
$$

因此每个 $H_i$ 是同一原十一系数的普通评价组合，乘子包括原 $\gamma_i^2/s^3$ 和节点的十次齐次单项式。在含无穷点的另一个 projective 图中用相同 homogeneous 评价，不能把有限坐标分母当新单位。

式 (20) 和 (5) 是两条相容的原来源：一条来自全部 $H$ 系数，另一条来自真实普通节点偏导。两者都没有把任意自由 Gram 参数的偏导误称原必要条件。

## 6. 精确的新增七式接口及保留范围

沿用四三次的已刊纯式

$$
\langle\mathcal C_A,\mathcal C_B,\mathcal C_C,\mathcal C_D\rangle
=\langle F_A,F_S,F_D,\gamma^3-G\rangle.
$$

于是，在完整原 mean 参数图及 (2) 上，全部十五节点条件精确替换为

$$
H_{AB}^{-},\ H_{AB}^{+},\ H_{CD}^{+},\ H_{CD}^{-},\
F_A,\ F_S,\ F_D,\ \gamma^3-G.
\tag{21}
$$

前七式都是同一两参数环里的纯有理式，最后一式保留真实零点尺度。清分母时须乘回已刊的普通原单位身份以及实际分母；不得任选平方根、删某个新头或省略 $\gamma^3$。

四个值 (16)–(17) 只是完整十一条 $H$ 的必要部分，不能反向宣称它们保证整个 binary decic 为零。相同地，四个 $\mathcal C_i$ 只是原最高式在四个活动点的值；完整十六最高系数、物理位置、五列 rank、三阶接触及已保二次除子的 $V=0$ 例外继续施加。

本文没有执行上述七式的联合 gcd、结果式、因式分解或有限域计算；没有声明其必要曲线、有限点或空性。它提供的是一个来自完整原始条件的新增低参数输入，保留此前所有冻结执行边界，也不涉及 unit211 的旧目标。
