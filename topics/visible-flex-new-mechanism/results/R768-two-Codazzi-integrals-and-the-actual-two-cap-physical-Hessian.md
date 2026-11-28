# R768　由两条 Codazzi 残差到两帽同一实体的度量、曲率和离散发展误差

固定 R764 的完整材料圆环 $a\le r\le b$、$g=m(r)^2dr^2+r^2d\phi^2$ 及 R766 的周期全角系数 $a_0,k,\ell$。以下 $a$ 是内半径，$a_0$ 是标架系数。令 $h=1/m,\ B=m/r$，要求真 Gauss 等式 $a_0 k=B\ell^2-h'$。取所积分的系数及角导连续到所用阶数，所列径导可逐胞存在、可积，各径接点保留原初始值。沿真深两端，R766 有 $m=1,\ m'=a_0=k=\ell=0$，所有这些恒定端迹的角导为零。取指定外帽的完整标准径向标架为外端数据。所有数值上界须逐个覆盖完整材料胞及周角。下文先指连续常微分方程所定义的单一曲面。

## 1　两个积分给出真实周向导数

用叉乘矩阵 $[v]p=v\times p$，定义真正的 $R=(P,T,n)\in SO(3)$ 和外锚位置 $Z$，
$$
 R_r=R[\omega],\quad \omega=(B\ell,-a_0,0),\quad
 \gamma=(k,-\ell,h),\qquad Z_r=mP,\quad Z(b,\phi)=b P_b(\phi).
$$
外端 $R(b,\phi)$ 同整圈材料角周期，所以 $R,Z$ 由唯一性周期。两条原始残差是
$$
 C_1=k_r-ha_0-B\ell_\phi,\qquad C_2=\ell_r-a_{0,\phi}+\ell/r.
$$
定义空间向量 $e=(R_\phi R^t)^\vee-R\gamma$、$d=Z_\phi-rT$。真实恒等式为
$$
 e_r=R(-C_1,C_2,0)^t,\qquad d_r=m e\times P,\qquad e(b)=d(b)=0. \tag{1}
$$
第一式由 $\partial_r(R_\phi R^t)=R[\omega_\phi]R^t$ 及 $\omega\times\gamma=(-ha_0,-\ell/r,-h')$ 给出。第二式使用 $P_\phi=hT+\ell n+e\times P$、$T_r=B\ell n$ 与 $mh=1$。它保留残差向量的两分量、方向和符号，导数与积分基于同一材料点。特别 $r\lvert\operatorname{mean}_\phi T\rvert\le\sup_\phi|d|$。

设 $c,c_p,g_0$ 为各半径全角的 $|(C_1,C_2)|, |(C_{1,\phi},C_{2,\phi})|,|\gamma|$ 上界。用 $I f(r)=\int_r^b f(s)ds$ 定义
$$
 E_0=Ic,\quad E_1=I[c_p+(g_0+E_0)c],\quad
 D_0=I(mE_0),\quad D_1=I[m\{E_1+(g_0+E_0)E_0\}]. \tag{2}
$$
则逐角 $|e|\le E_0, |e_\phi|\le E_1, |d|\le D_0, |d_\phi|\le D_1$。这是直接微分 (1) 的结果，以 $\|R_\phi\|_2\le g_0+E_0$ 控两次被积项。等式也允许保存向量抵消。未认证的角采样极值不能充当这些输入。

## 2　内帽整周六迹、三维中心及真实拼接

固定目标内帽的三个有向单位场 $(p,t,n_i)$，取实际三维常中心 $C$。记 $J=\sup_\phi\|R(a,\phi)-(p,t,n_i)(\phi)\|_2$。只用一个真角也足够上包 $J$。两标架角生成子在该端都为 $(0,0,1)$，相对空间旋转 $U$ 满足 $U_\phi=[e]U$，所以
$$
 J\le\min(2,\|U(0)-I\|_2+\pi E_0(a)).
$$
若已直接支付整圈端框更紧上界即可使用。记 $z=C+ap-Z(a,\phi), v=p-P(a,\phi)$。取内端集中的五次 $C^2$ 截止 $\chi=1$ 在 $r\le.105$，$\chi=0$ 在 $r\ge.175$，中间用 R766 同一光滑阶跃。于是实际两帽嵌入候选是
$$
 F=Z+L,\qquad L=\chi(r)\{z+(r-a)v\}. \tag{3}
$$
连续方程使外端的全部二阶补量等于零，内端未修正 $Z_{rr}=m'P+ma_0n=0$，所以 (3) 是 R766 通用双边二次端补在此连续代表上的严格化简。其两端六迹分别是 $(C+ap,p,at,0,t,-ap)$ 和 $(bp_b,p_b,bt_b,0,t_b,-bp_b)$，按 $F,F_r,F_\phi,F_{rr},F_{r\phi},F_{\phi\phi}$ 排列。端帽与材料角一一对应。内端三维中心可以直接比较 $\bar Z=\operatorname{mean}_\phi Z(a,\phi)$，包括全部平移分量。

在 $a$ 处简记 $E=E_0(a), E'=E_1(a),D=D_0(a),D'=D_1(a)$；此处的撇号仅记已包围的角导。以下均为完整范围上界，
$$
 v_0=J,\quad v_1=J+E,\quad v_2=J+2E+E'+E^2,\\
 z_1=aJ+D,\quad z_2=a(J+E)+D',\quad
 z_0=|C-\bar Z|+\tfrac\pi2 z_1. \tag{4}
$$
因为 $P_\phi=T+e\times P$、$T_\phi=-P+e\times T$，再求一次角导给 $v_2$。另 $z_\phi=a(t-T)-d$，且圆上至均匀角的最短角距均值为 $\pi/2$。取 $x=r-a$，$j=0,1,2$，可用下式量得 $L$ 所需六迹及位置包络，
$$
 L_{0j}=|\chi|(z_j+xv_j),\quad
 L_{1j}=|\chi'|(z_j+xv_j)+|\chi|v_j,\quad
 L_{2j}=|\chi''|(z_j+xv_j)+2|\chi'|v_j. \tag{5}
$$
若 $C_1=C_2=0$，外锚发展已经有真实正交度量。若同时内端在一角的完整标架和真实平均中心均匹配，(1),(4) 使 $z=v=0$，不需修补；此时两真实刚帽均严格接合。所得全壳仍需既有实形、抓持、位移及可达半径条件。

## 3　同一实体的三 Gram 与形算子

令
$$
 U=\sqrt{(L_{10}/m)^2+[(D_0+L_{01})/r]^2}.
$$
实际正则化切向矩阵 $A=(F_r/m,F_\phi/r)$ 满足 $\|A-(P,T)\|_2\le U$。故 $\|A^tA-I\|_2\le2U+U^2$；$U<1$ 保浸入并给奇异值下界 $1-U$。取同材料取向的真单位法向 $n_F$。$A^t n_F=0$ 给 $\sin\angle(n,n_F)\le U$；同向性由将 $(P,T)$ 线性变到 $A$ 时投影行列式始终为正推出。因此 $|n_F-n|\le\sqrt2 U$。

对实际 $F$ 的二导减去 **目标 $g$** 的切向 Christoffel 项。该操作对 $n_F\cdot F_{ij}$ 无影响，同时消去 $m'$、$r/m$ 的大切向项。逐项精确到下列有界余量，
$$
 (\nabla_g^2 F)_{\rm orth}
 =n\begin{pmatrix}a_0/m&\ell/r\\\ell/r&k/r\end{pmatrix}+\mathcal E,\\
 |\mathcal E_{11}|\le H_{11}=\{L_{20}+|m'|L_{10}/m\}/m^2,\\
 |\mathcal E_{12}|\le H_{12}=\{mE_0+L_{11}+(D_0+L_{01})/r\}/(mr),\\
 |\mathcal E_{22}|\le H_{22}=\{rE_0+D_1+L_{02}+rL_{10}/m^2\}/r^2 .\tag{6}
$$
这里使用 $Z_{r\phi}=m(hT+\ell n+e\times P)$ 及 $Z_{\phi\phi}=r(-hP+kn+e\times T)+d_\phi$。由真实 $G_F=A^tA$ 与 (6)，
$$
 \max|\kappa_i(F)|\le
 \frac{\|(a_0/m,\ell/r;\ell/r,k/r)\|_2+
 \|(H_{11},H_{12};H_{12},H_{22})\|_2}{(1-U)^2}. \tag{7}
$$
可以直接以非负对称余项矩阵最大行和替代其谱范数。在两定向投影中分别检查 $n\cdot v>\sqrt2 U$，或直接支付 $n_F\cdot v$，即得相应真图条件。还需整张曲面和硬件的连续位置包围、各混对净空及既有 R662 法管条件；局部弯曲上界本身不会验证这些额外几何量。相位共轭使用已闭的两端刚姿和真实相同 $g$。残差非零时 (2)–(7) 只给量化近等距。

## 4　把连续方程的结论转给实际有限 Hermite 实体

令 $\widetilde R$ 为 R766 在各真实时间步由原端框及端径导确定的三次 Hermite **矩阵**；它在步内未必正交。令 $V_h$ 为源码独立指定的三次 Hermite 速度，通过 $mP$ 的真有限端值及源码所指定的端斜率。定义
$$
 S=\widetilde R_r-\widetilde R[\omega],\qquad
 Y=V_h-m\widetilde R e_1 .
$$
在同一胞上须包围 $s_j=\|\partial_\phi^j S\|_2$、$y_j=|\partial_\phi^jY|,y'_j=|\partial_r\partial_\phi^jY|$ 及 $w_j=|\partial_\phi^j\omega|$，$0\le j\le2$；设计角、中心、径结和真实有限系数身份都要匹配。设 $T_j$ 上包 $\|\partial_\phi^j(\widetilde R-R)\|_2$，$t_j$ 包外端值误差。有
$$
 T_j=t_j+I\left[s_j+\sum_{i<j}{j\choose i}T_iw_{j-i}\right].
$$
右乘真实反对称生成子的传播是正交右乘，所以此处没有指数放大，$j=0$ 的和为空。在端返回已存的真有限矩阵与全域相符的情况下 $t_j$ 可取零；实际浮点帽轨迹和计算舍入须用原精确对象包住。原位置与连续 $Z$ 的 $\partial_r^p\partial_\phi^j$ 误差可分别用
$$
 A_{1j}=y_j+mT_j,\quad
 A_{0j}=b_j+I A_{1j},\quad
 A_{2j}=y'_j+|m'|T_j+
 m\left(s_j+\sum_{i\le j}{j\choose i}T_iw_{j-i}\right). \tag{8}
$$
$b_j$ 为外端实际位置及角导误差。若将已付浮点速度积分存为系数或结点位置，还须另包住各步实际累加与帽修补算术；(8) 适用于同一真实 Hermite 多项式精确积分。将 (8) 在 $a,b$ 处的三行误差作为端多项式的系数误差，上包两端原二次修补并对其求径导 0/1/2 阶，即得同一**有限实体**六迹相对 (3) 的误差 $J_{pq}$。在 (3)–(6) 将 $L_{pq}$ 增加这些 $J_{pq}$，(7) 对该有限实体仍成立。基于已包围的实际有限 $F_h$ 直接计算其 Gram/曲率也可以。R766 已登记的中点缺陷与双半步读数保留其采样身份。

随文消费者对完整材料胞的已证上界用有理数执行 (2)–(7)。它能保存原双积分在每个胞上的一阶矩，不把切缘首胞因子一概取两倍。输入可指定六迹的额外 $J_{pq}$；有限代表没有这六项或缺同源证据时，不授有限实体界。该消费者及当前 R766 输入均未在本结果中运行，连续解、宏观资格和原运算费用没有新增收据。
