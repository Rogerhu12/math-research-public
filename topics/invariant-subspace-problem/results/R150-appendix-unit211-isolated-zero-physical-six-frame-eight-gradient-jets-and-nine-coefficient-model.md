# unit211 孤立零点的真实六基、八个新原 jet 与完整梯度的局部商模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇在同一个原物理曲线、长度五支撑和原尺度上给出孤立零点的八个低阶梯度系数。它们不是自由增加的四个 Gram 配对：原 $u'(Z)$ 与已有五列构成真实六维基，全部二十一项 Gram 都有固定核来源。

八个系数与已有十二原条件合并后，完整梯度还等价于两个次数至多五、二的商，共九个剩余系数。本篇不声称这些新系数模十二原理想代数独立、已使某个支撑空，或已经完成一次新的有限模目标。

## 1. 固定范围与来源

沿用[物理 Hermite 余式](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)，blob e0aecf8e987eebcf2de25d7df242d0685a0ce2c7，以及[完整 mean 梯度补篇](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)，blob 4001538a2accd619a91c1bc4c7b4c7b1e5fbc4ea。

仍为真实支撑 $2A+B+C+Z$，四点互异；活动 $L$ 值、原 jet 规范 $r_A$、$bc$、$\gamma_Z$、$U_0$ 及当前偶奇图的单位全部保留。原基点 $E_0,P_0,N_0$ 恢复不改变。这里没有把支撑差或物理位置的新多项式当作 1009 赋值单位。

活动向量及零点多项式保持
$$
w_0=u(A)/L_A,\quad
w_1=\frac1{r_A}\left(\frac uL\right)'(A),\quad
w_B=u(B)/L_B,\quad w_C=u(C)/L_C,
$$
$$
g(z)=w^{\mathsf T}Ku(z),\qquad
U(z)=\gamma_Zu(Z)^{\mathsf T}Ku(z),
\qquad
g(Z)=\frac{U_0}{\gamma_Z}\mathbf V,\quad \mathbf V=(1,w_{\!V},h_B,h_C).
\tag{1}
$$
$g(z)$ 的四个分量是同一原曲线的实际配对。

原两梯度多项式为
$$
\mathscr P(z)=P(g(z))+U(z)^3,\qquad
\mathscr N(z)=N(g(z))+m_ZU(z)^2,\qquad m_Z=U_0\lambda.
\tag{2}
$$
前篇已从原张量完整证明 (2)。在原 chart $u(z)=v(z)=(1,z,\ldots,z^5)^{\mathsf T}$，
$$
4\mathscr P(z)=\sum_{r=0}^{15}z^r\partial_{V_r}\mathcal Q_3,\qquad
-6\mathscr N(z)=\sum_{r=0}^{10}z^r\partial_{H_r}\mathcal Q_3.
\tag{3}
$$

## 2. 第六列是原物理列，全部 Gram 均须保留

置
$$
C_6=[\,w_0,\ w_1,\ w_B,\ w_C,\ u(Z),\ u'(Z)\,].
$$
在原全有限 chart 中，标准 confluent Vandermonde 直接给
$$
\boxed{
\det C_6=
\frac{(B-A)^2(C-A)^2(Z-A)^4(C-B)(Z-B)^2(Z-C)^2}
{r_AL_A^2L_BL_C}.
}
\tag{4}
$$
证明是在原六行 $1,z,\ldots,z^5$ 上取
$[u(A),u'(A),u(B),u(C),u(Z),u'(Z)]$，再作 (1) 的两列三角归一。$L'_A$ 项只加第一列的倍数，不改变行列式。

因此 $C_6$ 是当前物理参数环上的真自由基。它无须反活动 Gram $G$ 或五阶 Gram。记
$$
G=(w_i^{\mathsf T}Kw_j)_{i,j=0,1,B,C},\qquad
\mathbf j=w^{\mathsf T}Ku'(Z),\qquad
d_Z=u'(Z)^{\mathsf T}Ku'(Z).
$$
全部原 Gram 准确为
$$
\boxed{
C_6^{\mathsf T}KC_6=
\begin{pmatrix}
G&(U_0/\gamma_Z)\mathbf V&\mathbf j\\
(U_0/\gamma_Z)\mathbf V^{\mathsf T}&0&0\\
\mathbf j^{\mathsf T}&0&d_Z
\end{pmatrix}.
}
\tag{5}
$$
两个右下零来自普遍曲线身份 $u(z)^{\mathsf T}Ku(z)=0$ 及其一次导数。特别
$$
\boxed{\det(C_6^{\mathsf T}KC_6)=-25600\,(\det C_6)^2}
\tag{6}
$$
是当前原物理单位。

在原 chart 中，[既有核分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob 303ee02c675847995792a0c174d2312b88bd181c，给
$$
d_Z=-2Z^2(Z-2)(Z+6).
\tag{7}
$$
$d_Z=0$ 的整面并未被 (6) 删除；六阶 Gram 仍因 (4) 非退化。式 (7) 是旧核结论的使用，不计为新排除。

(5)、(6) 不能代替 $\mathbf j$ 的原定义。尤其不得把 $\mathbf j$ 当四个自由变量、只附一个 determinant 条件，然后称其为原曲线实现。本篇始终逐项保
$$
j_i=w_i^{\mathsf T}Ku'(Z)
$$
及 (1) 的全部向量定义。其它固定有限 chart 先作原六坐标可逆变换；(5)、(6) 仍普遍成立，而 $d_Z$ 按该 chart 的实际 $u'$ 读取，不误搬 (7)。

## 3. 零点二重核与八个最低未付系数

因为 $u(Z)^{\mathsf T}Ku(z)$ 在 $z=Z$ 的值及一次导数都为零，普通多项式中存在
$$
U(z)=(z-Z)^2J_Z(z),\qquad \deg J_Z\le3.
\tag{8}
$$
这里只用首一因子 $(z-Z)^2$ 的精确除法，不反 $J_Z(Z)$。因此涵盖 (7) 的所有特殊位置与更深接触。

在 $z=Z+x$ 处写
$$
g(Z+x)=\sum_{j=0}^5 v_jx^j,\qquad
v_j=\frac1{j!}w^{\mathsf T}Ku^{(j)}(Z).
\tag{9}
$$
特别 $v_0=(U_0/\gamma_Z)\mathbf V$、$v_1=\mathbf j$。其余 $v_j$ 均由同一原 $u,K,w$ 定义；没有新增自由高 jet。

对原 $P,N$ 使用对称极化
$$
\begin{aligned}
\mathsf P(a,b,c)
={}&\frac12\tau(abc)
-\frac12\{\tau(a)\tau(bc)+\tau(b)\tau(ac)+\tau(c)\tau(ab)\}\\
&+\tau(a)\tau(b)\tau(c),
\end{aligned}
$$
$$
\begin{aligned}
\mathsf N(a,b)
={}&\frac12\tau((d-f\mathbf1)ab)
-\frac12\{\tau(a)\tau(db)+\tau(b)\tau(da)\}\\
&+f\tau(a)\tau(b)+\frac14\tau(aD_Gb).
\end{aligned}
\tag{10}
$$
$D_G$ 对 Frobenius 配对自伴，故 $\mathsf N$ 对称，并有
$\mathsf P(a,a,a)=P(a)$、$\mathsf N(a,a)=N(a)$。这里保留原完整 $f$ 两项；到 f0 时才令 $f=0$。

定义五个三阶原 jet
$$
\begin{aligned}
p_1={}&3\mathsf P(v_0,v_0,v_1),\\
p_2={}&3\mathsf P(v_0,v_0,v_2)+3\mathsf P(v_0,v_1,v_1),\\
p_3={}&3\mathsf P(v_0,v_0,v_3)+6\mathsf P(v_0,v_1,v_2)+P(v_1),\\
p_4={}&3\mathsf P(v_0,v_0,v_4)+6\mathsf P(v_0,v_1,v_3)
       +3\mathsf P(v_0,v_2,v_2)+3\mathsf P(v_1,v_1,v_2),\\
p_5={}&3\mathsf P(v_0,v_0,v_5)+6\mathsf P(v_0,v_1,v_4)
       +6\mathsf P(v_0,v_2,v_3)\\
     &+3\mathsf P(v_1,v_1,v_3)+3\mathsf P(v_1,v_2,v_2),
\end{aligned}
\tag{11}
$$
以及三个二阶原 jet
$$
\boxed{
n_1=2\mathsf N(v_0,v_1),\quad
n_2=2\mathsf N(v_0,v_2)+N(v_1),\quad
n_3=2\mathsf N(v_0,v_3)+2\mathsf N(v_1,v_2).
}
\tag{12}
$$

由 (8)，$U^3$ 不贡献 $x^1,\ldots,x^5$，$m_ZU^2$ 不贡献 $x^1,\ldots,x^3$。故在未使用任何临界等式前已有
$$
\boxed{
p_j=[x^j]\mathscr P(Z+x)\ (1\le j\le5),\qquad
n_j=[x^j]\mathscr N(Z+x)\ (1\le j\le3).
}
\tag{13}
$$
完整临界性于是要求 $P(g(z))$ 在 Z 至少六重零、$N(g(z))$ 至少四重零。已有十二原值只显式提供对应的零阶值；本篇不通过对那些解上关系求导来获得 (13)，而是直接读取完整原多项式系数。

在原 chart 中，全部 ordinary 标签为
$$
\boxed{
4p_j=\sum_{r=j}^{15}\binom rj Z^{r-j}\partial_{V_r}\mathcal Q_3,\qquad
-6n_j=\sum_{r=j}^{10}\binom rj Z^{r-j}\partial_{H_r}\mathcal Q_3.
}
\tag{14}
$$
这是真正的新输入来源；没有重新生成已冻结十二原模的某一旧列。

## 4. 最低两项的完整一次形式

为便于后续选取原条件，最低两项可直接写成 $\mathbf j$ 的线性式。记 $c_Z=U_0/\gamma_Z$，并保持 $E_2=\tau(\mathbf V^2)-2\lambda^2$。由 (10) 得
$$
\boxed{
p_1=\frac{3c_Z^2}{2}
\left\{\tau(\mathbf V^2\mathbf j)-2\lambda\tau(\mathbf V\mathbf j)
-E_2\tau(\mathbf j)\right\}.
}
\tag{15}
$$
二阶项为
$$
\boxed{
\begin{aligned}
n_1=c_Z\{&
\tau((d-f\mathbf1)\mathbf V\mathbf j)
-\lambda\tau(d\mathbf j)
-\tau(d\mathbf V)\tau(\mathbf j)\\
&+2f\lambda\tau(\mathbf j)+\tfrac12\tau(\mathbf jD_G\mathbf V)\}.
\end{aligned}}
\tag{16}
$$
两式的 $\mathbf j$ 都是 (5) 的实际物理配对。E2 项在普通身份中保留，不能先删后称全原来源。

(15)、(16) 本身不证明 (5) 的 determinant 为零。若未来使用这两个式子排原图，必须把同一六基的所有配对和剩余原式一起保留。本稿没有预先宣布这一矛盾成立。

## 5. 与原十七商的精确三角对应

令
$$
h_4(z)=(z-A)^2(z-B)(z-C),\qquad
g_5(z)=(z-Z)h_4(z).
$$
在 Z 附近写
$$
h_4(Z+x)=\sum_{i=0}^4h_ix^i,\qquad
Q_P(Z+x)=\sum_{i=0}^{10}q_ix^i,\qquad
Q_N(Z+x)=\sum_{i=0}^{5}r_ix^i.
$$
这里
$$
h_0=(Z-A)^2(Z-B)(Z-C)
$$
是原支撑差单位。

前篇普通余式标签给
$$
\mathscr P=g_5Q_P+R_P,\qquad
\mathscr N=g_5Q_N+R_N,\qquad R_P,R_N\in I_{12}[z].
$$
故逐项有
$$
p_j-\sum_{i=0}^{j-1}h_iq_{j-1-i}\in I_{12}\quad(1\le j\le5),
$$
$$
n_j-\sum_{i=0}^{j-1}h_ir_{j-1-i}\in I_{12}\quad(1\le j\le3),
\tag{17}
$$
越界的 $h_i$ 取零。两组系数矩阵皆下三角、对角为 $h_0$；因此
$$
\boxed{
I_{12}+(p_1,\ldots,p_5,n_1,n_2,n_3)
=I_{12}+(q_0,\ldots,q_4,r_0,r_1,r_2).
}
\tag{18}
$$
(17) 是 ordinary 标签，反向递推只除原 $h_0$。清其正幂便可将两方向写为普通多项式身份。

(18) 确定八个新 jet 与原十七商坐标的准确关系。它不是对实际物理商环中非冗余性的未经证明断言：原数据之间可能还有额外代数恒等式，不能由一个线性三角坐标变化推断不存在这种冗余。

## 6. 八个新 jet 后的完整九系数模型

记
$$
J_8=I_{12}+(p_1,\ldots,p_5,n_1,n_2,n_3).
$$
由 (18)，在 $J_8$ 商中有
$$
Q_P=(z-Z)^5S_P,\qquad \deg S_P\le5,
$$
$$
Q_N=(z-Z)^3S_N,\qquad \deg S_N\le2.
\tag{19}
$$
更严格地，不先取商，也可在原系数环作两次首一除法：
$$
Q_P=(z-Z)^5S_P+R_{P,5},\qquad
Q_N=(z-Z)^3S_N+R_{N,3},
$$
其中由 (18) 全部余式系数有 $J_8$ 普通标签。于是[完整 mean 补篇](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)的精确理想等式给
$$
\boxed{
J_{\rm full}=J_8+[S_P]+[S_N].
}
\tag{20}
$$
右端还剩六个及三个系数，共九个。

等价地，可以直接对
$$
(z-A)^2(z-B)(z-C)(z-Z)^6,\qquad
(z-A)^2(z-B)(z-C)(z-Z)^4
$$
分别作完整 $\mathscr P,\mathscr N$ 的首一除法。原 Hermite 标签与 (14)、(17) 给相同九系数模型；没有因新首项降次或特殊 $d_Z=0$ 失去任何原纤维。

## 7. 不增加自由几何变量的实现

原多项式曲线次数至多五。因此在一张固定全有限 chart 中，
$$
u(z)=I_4u(z)+g_5(z)\,u_5,
\tag{21}
$$
其中 $I_4u$ 是已付五项 Hermite 数据
$u(A),u'(A),u(B),u(C),u(Z)$ 的次数至多四插值，
$u_5=[z^5]u(z)$ 是该 chart 的**固定六向量**。原 chart 中 $u_5=e_5$。

由 (21) 的一次导数，
$$
u'(Z)=(I_4u)'(Z)+h_0u_5.
\tag{22}
$$
所以第六列也可用固定 $u_5$ 表达；(22) 绝非再引入一个自由 off-node 行。其余 $u^{(j)}(Z)$ 由同一 (21) 普通求导，所有 $v_j$ 均有同一完整来源。

式 (21) 是六坐标多项式的普遍首一插值身份，故可以求导；它与非法地对仅在原解上成立的 $E_2=0$ 或 $P(g(Z))=0$ 求导不同。

本篇没有计算新的理想、没有评估新 determinant 的值，也没有付任何必要头或 norm 的可逆性。下一真正数学目标只能从这组固定物理八 jet 或它们的实际原组合出发，并保同一 $u,K,L,\nu$ 与完整 Gram；所有旧被冻结计算的剩余尾继续冻结。

