# unit211 的 simple-B 真六列：三条额外物理 jet 与 B–A 混合 P/N 极式的完整恢复

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学程序执行。** 本篇在当前真实 simple-B 分歧、a=h=0 图上，把完整最高梯度的 B 二、三阶 jet 和完整第二梯度的 B 二阶 jet，精确运输为三条同点混合 P/N 数值条件。真实六列使用 2A+2B+C+Z；其 confluent 行列式仅含旧支撑单位。所有 jet 都回到原活动列与原 U 向量，没有四个自由新配对。

三条新条件的一个 2×2 行列式及另一个一次系数都是明确旧单位。因此两个 B–A 的混合 P 极式和一个 B–A jet 的混合 N 极式可逐项恢复。它们不是原 A 节点的 P1/N1，也不是对既有九个节点值换序。原 Hcal 的任何零面或非零面均未因此排空；全部既有执行的未返回尾保持冻结。

## 1. 原完整梯度，及一个必须区分的冗余结论

原来源：

- [真实物理 Hermite 余式与完整梯度系数](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)；
- [完整 P/N 同点碰撞的普通来源](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)，当前 blob 05dabc6a0c4805ddd8a9f1581c1f3d748c24f5d2，§1；
- [simple-B 原 A1/t 单位与准确二重值层](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)，blob 4df85bc659fe9bdda640340fc45ac3b6f4e6e9da；
- [原 U 值图](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [完整原 Theta 单位](R150-appendix-unit211-h-zero-a-zero-complete-means-original-Theta-unit.md)，blob 9cd9030e09a8f1278e30cba49714df41fe8bbf9f。

固定原六模式 K 核与真实曲线 v(s)=(1,s,...,s^5)^T。原活动 polars q、孤立零点 polar U 及同一个 m=m_Z 满足
$$
\mathscr P(s)=P_{\rm a}(q(s))+U(s)^3,\qquad
\mathscr N(s)=N_{\rm a}(q(s))+mU(s)^2,
$$
$$
4\mathscr P(s)=\sum_{j=0}^{15}s^j\,\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N(s)=\sum_{j=0}^{10}s^j\,\partial_{H_j}\mathcal Q_3.
\tag{1}
$$
这是原物理系数梯度先求出再作支撑恢复的身份，不是只在参数 A、B、C、Z 上求导。

本篇不将以下旧后果重新计为新增。令 x=r+ct、y=s+bt、F=A+2br+2cs+2bct、u=bp+cq、d=c-b，并设
$$
Q_B=2x^2-2pr-ct^2=-\Theta_B/d,
$$
$$
\mathfrak A_B=(2u-F)p-2ux+cqt+Q_B,\qquad
\mathfrak C_B=(2y-F)t-2xy+rq+ps+Q_B.
$$
固定 Gram、对 N 的值变量微分，已有普通式
$$
2\partial_1N(g_B)=\mathfrak A_B+E_B,\quad
2\partial_CN(g_B)/c=\mathfrak C_B+E_B,\quad
2\partial_BN(g_B)/b=E_B.
$$
单位平移极化与 Euler 给
$$
\boxed{
-2dr\,\mathfrak A_B+2dc(p-t)\mathfrak C_B
=p\Theta_B-8dN_B-d(3p-2r-2ct)E_B.
}
\tag{2}
$$
所以两极式的单位覆盖早已由 Theta、p 单位和 EB/NB 支付，不能把它作为本篇新增排除。下面保留的是 B 二、三阶物理 jet 的**具体数值**，包括不可删去的 ma_B^2 与 a_B^3，而非仅有秩或非零结论。

## 2. 同一原活动框架与尺度

当前原 trace 和 Gram 为
$$
\tau(z)=z_1+bz_B+cz_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
\quad
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),
$$
$$
g_B=(p,r,0,t),\qquad g_C=(q,s,t,0).
\tag{3}
$$
双数乘法始终是真实乘法；g1 不是一个独立简单节点。

设同一个物理活动框架的六向量为
$$
w_0=c_0v(A),\qquad w_1=c_1v'(A)+c_{10}v(A),
$$
$$
w_B=c_Bv(B),\qquad w_C=c_Cv(C),\qquad w_Z=c_Zv(Z).
\tag{4}
$$
c0、c1、cB、cC、cZ 均为原归一图的旧单位；c10 可以为零，本文从不反演它。原基变换保持同一点的完整 Gram。A 或 C 的无穷远情形在 §8 覆盖。

取
$$
\Gamma(s)=c_B\bigl(K(v(s),w_0),K(v(s),w_1),
                       K(v(s),w_B),K(v(s),w_C)\bigr),
$$
$$
\mathcal U(s)=c_BK(w_Z,v(s)).
\tag{5}
$$
于是 Gamma(B)=gB。由原 U-atlas，
$$
\bigl(K(w_Z,w_0),K(w_Z,w_1),K(w_Z,w_B),K(w_Z,w_C)\bigr)
=U_0V,\qquad V=(1,w,0,k).
\tag{6}
$$
U0、m、lambda=m/U0 均为原已付单位。没有把 U0 与 Gram 分别规范为一。

定义四个实际数据向量
$$
D_0=\Gamma(A)=\frac{c_B}{c_0}g_0,
$$
$$
D_1=\Gamma'(A)
=\frac{c_B}{c_1}g_1-\frac{c_{10}c_B}{c_1c_0}g_0,
$$
$$
D_C=\Gamma(C)=\frac{c_B}{c_C}g_C,\qquad
D_Z=\Gamma(Z)=\frac{c_BU_0}{c_Z}V.
\tag{7}
$$
(7) 的 A 两列变换为三角可逆变换，行列式只用 cB、c0、c1。DC、DZ 的尺度也都是旧单位。

原 simple-B 分歧为
$$
\epsilon:=\Gamma'(B)-\beta g_B=0.
\tag{8}
$$
在当前两个原位置图，(Z,B)=(0,5) 或 (infinity,-1)。U 的真实除子为 4Z+B，故
$$
\mathcal U(B)=0,\qquad a_B:=\mathcal U'(B)\text{ 为旧单位}.
\tag{9}
$$
具体在原有限坐标中，mathcal U 分别为旧单位 epsilon_B 倍的 s^4(5-s) 与 -(1+s)，所以 aB 分别是 -625epsilon_B 与 -epsilon_B。这项付款来自固定 K，不来自未知 norm。

## 3. 真六列的 Hermite 普通逆

先在 A、B、C、Z 全有限且互异的图上证明。取
$$
M(s)=(s-A)^2(s-B)^2(s-C)(s-Z).
$$
六列
$$
v(A),\ v'(A),\ v(B),\ v'(B),\ v(C),\ v(Z)
$$
的 confluent 行列式，按这个列序准确为
$$
(B-A)^4(C-A)^2(Z-A)^2(C-B)^2(Z-B)^2(Z-C).
\tag{10}
$$
所有因子是旧支撑单位。这个实际六列族因而是原六维空间的基；没有使用未知活动 Gram 行列式。

置
$$
L_A(s)=(s-B)^2(s-C)(s-Z),\quad
a_A=L_A(A),\quad
d_A=\frac{2}{A-B}+\frac1{A-C}+\frac1{A-Z}.
$$
A 的两条 Hermite 基为
$$
H_{A0}(s)=\frac{[1-d_A(s-A)]L_A(s)}{a_A},
\qquad
H_{A1}(s)=\frac{(s-A)L_A(s)}{a_A}.
\tag{11}
$$
同样令
$$
L_B(s)=(s-A)^2(s-C)(s-Z),\quad
a_B^{\rm H}=L_B(B),\quad
d_B^{\rm H}=\frac2{B-A}+\frac1{B-C}+\frac1{B-Z},
$$
$$
H_{B0}(s)=\frac{[1-d_B^{\rm H}(s-B)]L_B(s)}{a_B^{\rm H}},
\qquad
H_{B1}(s)=\frac{(s-B)L_B(s)}{a_B^{\rm H}}.
\tag{12}
$$
aB^H 与原 aB=mathcal U'(B) 不是同一个量；两个都只有已付支撑分母，本稿始终用上标区分。

简单节点基为
$$
H_C(s)=\frac{(s-A)^2(s-B)^2(s-Z)}
                 {(C-A)^2(C-B)^2(C-Z)},
$$
$$
H_Z(s)=\frac{(s-A)^2(s-B)^2(s-C)}
                 {(Z-A)^2(Z-B)^2(Z-C)}.
\tag{13}
$$
它们均为次数至多五的普通多项式，其系数只反旧支撑单位。值与一阶 jet 条件逐项给 Hermite 左逆；无需执行矩阵逆。

因此对于实际四个五次 polars，下面是精确普通恒等式：
$$
\boxed{\begin{aligned}
\Gamma(s)={}&H_{A0}(s)D_0+H_{A1}(s)D_1
 +[H_{B0}(s)+\beta H_{B1}(s)]g_B\\
&+H_C(s)D_C+H_Z(s)D_Z+H_{B1}(s)\epsilon .
\end{aligned}}
\tag{14}
$$
(14) 在尚未施加 epsilon=0 时也成立。全部二十一项 Gram 配对仍是 (4) 的真实 K 配对；这里没有用六列的形式独立性放弃其具体 K 值。

## 4. 两个真实高 jet 的完整五数据表达

对 e=0,1,C,Z 定义
$$
R_0(s)=H_{A0}(s)/(s-B)^2
 =\frac{[1-d_A(s-A)](s-C)(s-Z)}{a_A},
$$
$$
R_1(s)=H_{A1}(s)/(s-B)^2
 =\frac{(s-A)(s-C)(s-Z)}{a_A},
$$
$$
R_C(s)=\frac{(s-A)^2(s-Z)}{(C-A)^2(C-B)^2(C-Z)},
$$
$$
R_Z(s)=\frac{(s-A)^2(s-C)}{(Z-A)^2(Z-B)^2(Z-C)}.
\tag{15}
$$
商 (15) 是已明列的普通多项式，不是反演 s-B。写
$$
r_e=R_e(B),\qquad s_e=R'_e(B)-\beta R_e(B).
\tag{16}
$$
另置
$$
\theta=\beta-d_B^{\rm H},
$$
$$
\ell_2=-\frac2{(B-A)^2}-\frac1{(B-C)^2}-\frac1{(B-Z)^2},
$$
$$
\ell_3=\frac4{(B-A)^3}+\frac2{(B-C)^3}+\frac2{(B-Z)^3}.
\tag{17}
$$
theta 无需非零，本文不反演它。

真实规范二、三 jet 定义为
$$
Z_2=\Gamma''(B)-2\beta\Gamma'(B)+\beta^2g_B,
$$
$$
Z_3=\Gamma'''(B)-3\beta\Gamma''(B)
                  +3\beta^2\Gamma'(B)-\beta^3g_B.
\tag{18}
$$
逐项微分 (14)，精确得到
$$
\boxed{
Z_2=2\sum_{e=0,1,C,Z}r_eD_e
       +(\ell_2-\theta^2)g_B-2\theta\epsilon,
}
\tag{19}
$$
$$
\boxed{
Z_3=6\sum_{e=0,1,C,Z}s_eD_e
       +(\ell_3+2\theta^3)g_B
       +3(\ell_2+\theta^2)\epsilon.
}
\tag{20}
$$

这里给出 B 列系数的独立短推导。令 h=s-B，
L_B(s)/aB^H 的前三导数为
1、d、d^2+ell2、d^3+3d ell2+ell3，其中 d=dB^H。
HB0+beta HB1=(1+theta h)L_B/aB^H。
把这些导数代入 (18)，B 列二阶系数化为 ell2-theta^2，三阶系数化为 ell3+2theta^3。HB1 的误差系数分别是 -2theta 与 3(ell2+theta^2)。其余各列含 (s-B)^2，故准确给 2R_e(B) 及 6(R'_e(B)-beta R_e(B))。

这证明所有系数、低次项与分歧误差均保留，并没有只在约化 cusp 点上使用展开。

## 5. 三条完整物理 jet 的普通原返回

在原活动基中固定 Gram、trace 与 m。P 对值变量齐次三次，N 齐次二次。令
$$
\mathcal P(s)=P(\Gamma(s))+\mathcal U(s)^3,\qquad
\mathcal N(s)=N(\Gamma(s))+m\mathcal U(s)^2.
$$
如 (1)，这两式仍是全部原物理梯度的线性组合；选定局部 lift 仅乘已付的共同尺度。

定义
$$
J_{P,2}=(\partial_s-3\beta)^2\mathcal P(B),\qquad
J_{P,3}=(\partial_s-3\beta)^3\mathcal P(B),
$$
$$
J_{N,2}=(\partial_s-2\beta)^2\mathcal N(B).
\tag{21}
$$
beta 在求参数导数时固定。若 eta_B 是从 (1) 的原 polars 到当前 Gamma 的同一个旧单位尺度，则它们的全部物理标签是
$$
\boxed{
J_{P,r}=\frac{\eta_B^3}{4}
 \sum_{j=0}^{15}\left[
 \sum_{h=0}^{\min(r,j)}\binom rh
 (-3\beta)^{r-h}(j)_hB^{j-h}\right]\partial_{V_j}\mathcal Q_3,
\quad r=2,3,
}
$$
$$
\boxed{
J_{N,2}=-\frac{\eta_B^2}{6}
 \sum_{j=0}^{10}
 [j(j-1)B^{j-2}-4\beta jB^{j-1}+4\beta^2B^j]
 \partial_{H_j}\mathcal Q_3 .
}
\tag{22}
$$
下降乘积为零的项按零解释；没有负幂分母。在 §8 改换参数图时，同样用齐次梯度系数的固定可逆换基。

有限三阶乘积求导给准确式
$$
J_{P,2}=DP(g_B)[Z_2]+D^2P(g_B)[\epsilon,\epsilon],
$$
$$
J_{P,3}=DP(g_B)[Z_3]
 +3D^2P(g_B)[\epsilon,Z_2]
 +D^3P[\epsilon,\epsilon,\epsilon]+6a_B^3,
$$
$$
J_{N,2}=DN(g_B)[Z_2]+2N(\epsilon)+2ma_B^2.
\tag{23}
$$
这里 DP、DN 只是既定值多项式的极化。没有将其任意坐标偏导添作原临界方程。

定义同点混合数值
$$
\mathsf P_e=DP(g_B)[D_e],\qquad
\mathsf N_e=DN(g_B)[D_e],\qquad e=0,1,C,Z,
\tag{24}
$$
以及三个残差
$$
\Phi_R=\sum_er_e\mathsf P_e,\qquad
\Phi_S=\sum_es_e\mathsf P_e+a_B^3,\qquad
\Psi_R=\sum_er_e\mathsf N_e+ma_B^2.
\tag{25}
$$
由 Euler 的 DP(gB)[gB]=3PB、DN(gB)[gB]=2NB，将 (19)–(20) 代入 (23)，得到全部普通返回：
$$
\boxed{\begin{aligned}
2\Phi_R={}&J_{P,2}-3(\ell_2-\theta^2)P_B
 +2\theta DP(g_B)[\epsilon]
 -D^2P(g_B)[\epsilon,\epsilon],\\
6\Phi_S={}&J_{P,3}-3(\ell_3+2\theta^3)P_B
 -3(\ell_2+\theta^2)DP(g_B)[\epsilon]\\
&-3D^2P(g_B)[\epsilon,Z_2]
 -D^3P[\epsilon,\epsilon,\epsilon],\\
2\Psi_R={}&J_{N,2}-2(\ell_2-\theta^2)N_B
 +2\theta DN(g_B)[\epsilon]-2N(\epsilon).
\end{aligned}}
\tag{26}
$$
每个含 epsilon 的项已经是其四个分量的显示多线性组合；例如 2N(epsilon)=sum epsilon_i partial_i N(epsilon)。因而 (26) 给普通原理想身份，不只是“模分歧”后的等式。

反向也直接由 (26) 解回三个 J。故在原单位环中
$$
\boxed{
(P_B,N_B,\epsilon,J_{P,2},J_{P,3},J_{N,2})
=(P_B,N_B,\epsilon,\Phi_R,\Phi_S,\Psi_R).
}
\tag{27}
$$
所有理想生成元均来自同一物理点；两边保相同非约化厚度。

## 6. 两条混合 P 极式与一条混合 N 极式的单位头

设
$$
S_B=(B-C)(B-Z).
$$
从 (15) 直接手展，
$$
R_0R'_1-R_1R'_0=\frac{(s-C)^2(s-Z)^2}{a_A^2}.
$$
因此
$$
\boxed{
\Delta_B:=r_0s_1-r_1s_0=\frac{S_B^2}{a_A^2}\in\mathcal O^\times.
}
\tag{28}
$$
beta 倍的同一行相减不改变这个行列式。没有把某个未知 P/N 系数当作头。

另有
$$
\boxed{
r_1=\frac{(B-A)(B-C)(B-Z)}{a_A}\in\mathcal O^\times.
}
\tag{29}
$$
(28)、(29) 只反不同支撑点的旧单位，完整包含 theta=0 或任何其他显示导数系数的零面。

令
$$
R_C^P=r_C\mathsf P_C+r_Z\mathsf P_Z,\qquad
S_C^P=s_C\mathsf P_C+s_Z\mathsf P_Z.
$$
不施加原方程时，由 (25) 和实际 adjugate 已有
$$
\boxed{
\begin{aligned}
\mathsf P_0={}&
 \frac{-s_1R_C^P+r_1(S_C^P+a_B^3)}{\Delta_B}
 +\frac{s_1\Phi_R-r_1\Phi_S}{\Delta_B},\\
\mathsf P_1={}&
 \frac{s_0R_C^P-r_0(S_C^P+a_B^3)}{\Delta_B}
 +\frac{-s_0\Phi_R+r_0\Phi_S}{\Delta_B}.
\end{aligned}}
\tag{30}
$$
本节的 mathsf P0、mathsf P1 是 (24) 的混合数值标签；它们与原 P(g0) 及 A 节点的 P1 始终用不同字体和来源区分。§7 再将其精确运输回实际 g0、g1。

同样，
$$
\boxed{
\mathsf N_1=-\frac{ma_B^2+r_0\mathsf N_0+r_C\mathsf N_C+r_Z\mathsf N_Z}{r_1}
                +\frac{\Psi_R}{r_1}.
}
\tag{31}
$$
在完整物理商中，(30)–(31) 的最后误差项为零。反之，将三个混合数值减去各自显示恢复式，利用单位矩阵 (28)、(29) 即回到 PhiR、PhiS、PsiR。故这也是三条数值条件的精确原理想替代，而非仅必要方向。

尤其 maB^2、aB^3 都是当前原单位，不能在 (25)、(30)、(31) 中丢去。若只记“两个梯度独立”或“某个极式非零”，就会丧失这些真正的新数值信息。

## 7. 精确回到原 g0/g1、gC 和 V

为彻底区分原 A 的 P1/N1 和新的混合极式，定义
$$
\mathcal P_{B0}=DP(g_B)[g_0],\qquad
\mathcal P_{B1}=DP(g_B)[g_1],
$$
$$
\mathcal N_{B0}=DN(g_B)[g_0],\qquad
\mathcal N_{B1}=DN(g_B)[g_1],
$$
$$
\mathcal P_{BC}=DP(g_B)[g_C],\quad
\mathcal P_{BV}=DP(g_B)[V],
$$
$$
\mathcal N_{BC}=DN(g_B)[g_C],\quad
\mathcal N_{BV}=DN(g_B)[V].
\tag{32}
$$
(7) 逐项给
$$
\mathsf P_0=\frac{c_B}{c_0}\mathcal P_{B0},\qquad
\mathsf P_1=\frac{c_B}{c_1}\mathcal P_{B1}
     -\frac{c_{10}c_B}{c_1c_0}\mathcal P_{B0},
$$
$$
\mathsf P_C=\frac{c_B}{c_C}\mathcal P_{BC},\qquad
\mathsf P_Z=\frac{c_BU_0}{c_Z}\mathcal P_{BV},
\tag{33}
$$
以及完全相同的 N 线性运输。所有反向系数只反 c0、c1、cB、cC、cZ、U0 这些旧单位；不反 c10 或任何混合值。

因此 (30) 完整恢复原 mathcal P_B0、mathcal P_B1；(31) 完整恢复原 mathcal N_B1，保留另外三项 mathcal N_B0、mathcal N_BC、mathcal N_BV。没有先选 t、u、k 的根，没有取 Hcal 逆，也没有假设某个最终值商自由。

原 A 节点的
$$
P_1^{A}=DP(g_0)[g_1],\qquad
N_1^{A}=DN(g_0)[g_1]
$$
与 (32) 的 B–A 混合极式不同。既有九值输入使用的是 A 节点的这些真实 jet；本篇新增的是通过整个物理 P/N 多项式在 B 求高 jet 得到的 (25)。它们不是更换原九值的顺序或重复其固定投影。

## 8. 无穷远、换图与非约化厚度

(11)–(16) 的有限表达只是证明用的一张坐标图。原当前 A1 单位已完整支付 A=0、2、-6、infinity 四面，B 是 5 或 -1，Z 是 0 或 infinity。因此可预先固定两种射影参数，分别把原位置 2 与 -6 作为新的无穷远。

A、B、Z 均避这两个位置；仅 C 可能等于其中之一。两开图
$$
D([C:2])\ \cup\ D([C:-6])
\tag{34}
$$
覆盖全部 C。若 C=[X:Y]，对应线性式 X-2Y、X+6Y 生成与 X、Y 相同的齐次理想；在任意原射影平凡化中这是普通开覆盖。C 接近其中一点的任意 nilpotent 厚度仍落另一图，不靠“精确有限/精确无穷远”两支的支集分层来覆盖邻近厚度。

在每个图中，所有四个支撑点均有限。变换 v 到新参数的六维矩阵是固定有理可逆矩阵，K 同时作相应可逆合同变换。实际活动列不变，(4) 的值/jet 表达只作旧尺度的三角变换。beta 按真实局部导数变换，(8) 的四个关联误差同样作可逆变换。

例如新参数 zeta=1/(s-a)，a=2 或 -6。在 B 处 zeta_B 为非零有理常数。用保持 Gamma(B)=gB 的局部 lift
$$
\widetilde\Gamma(\zeta)=(\zeta/\zeta_B)^5
                       \Gamma(a+\zeta^{-1}),
\quad
\widetilde{\mathcal U}(\zeta)=(\zeta/\zeta_B)^5
                       \mathcal U(a+\zeta^{-1}),
$$
就有
$$
\widetilde\beta=5/\zeta_B-\beta/\zeta_B^2,\qquad
\widetilde a_B=-a_B/\zeta_B^2.
\tag{35}
$$
所以新 aB 仍为同一已付单位，非零目标没有在换图时失去尺度。原完整梯度系数按二元十五次/十次多项式作固定可逆换基，(22) 保持普通来源。

每张图内 (27)–(31) 都是逐式双向恒等；(34) 覆盖完整物理方案。因此无穷远 A/C、跨图邻近厚度和全部未知头零都在同一结论范围内。

## 9. 后继模型的准确边界

本篇完成的是三条真实物理额外系数的普通恢复：

- B 的完整 P 二阶 jet；
- B 的完整 P 三阶 jet；
- B 的完整 N 二阶 jet。

它们依赖实际六列和固定 K，因此不能只在自由四维 Gram 环中把 (25) 当成自动条件；反过来，也不能把 Z2/Z3 四坐标另设为独立变量后宣称获得同一个物理模型。

现有全部 mean、原 A 的 P1/N1、两个简单节点的完整 P/N 谱目标、原 NV、三矩、实际位置与尺度都继续保留。Hcal 的零面和非零面同样适用本篇，没有任何一面因此被先行删除。

所有新线性恢复的头在 (28)、(29) 中明确来自旧支撑单位；未知混合值、beta、theta、Hcal、活动 Gram 行列式均未取逆。本文没有生成或运行新计算源，没有恢复旧九值、投影、全部有限域或任何已冻结尾，也不声称整个当前临界分支已经排空。

