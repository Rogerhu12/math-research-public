# unit211：单 B 活动余根零均值图的完整三 mean 付总标量 f 单位

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯手推，数学程序执行 0 次。** 本篇只在同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling 的原临界图内工作。设全部原条件理想为 I，H 是整个余二次，$x=\tau(g_B)$。本篇证明
$$
\boxed{(I,H(B),x,f)=(1),}
\tag{1}
$$
所以 f 在准确的 $H(B)=x=0$ 原图上是单位。B、C 交换给对称结论。

不预先反演 $q=G(A,C)$，不借任何旧 W 图的 f/q 单位，也不关闭整个 x=0 面。实际 H 的双根与所有位置厚度均保留。

## 1. 全部原来源和先行单位

采用已刊：

- [完整原 N/mean 与六 Gram 逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，blob a5be88d5ad766175a70d02ef6157b602a98308e7；
- [活动余根、原 N 一次系数和无基点付款](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob 8b0328b6863636c22d7c389dbd661994699b132d，§2(8)–(12)、§3(17)；
- [真实第二中心四列](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85。

原 trace 与 Gram 为
$$
\tau=(a,d;b,c),\quad a+b+c=1,\qquad
G=\begin{pmatrix}
0&0&p&q\\
0&r&s&t_G\\
p&s&0&l\\
q&t_G&l&0
\end{pmatrix},
\tag{2}
$$
$d,b,c,\rho$ 为旧单位。原
$$
D h=\tau_T(G(\cdot,T)h(T)),\quad
\mathbf d=D\mathbf1=(u,v,x,y),\quad 2f=\tau(\mathbf d)
$$
和完整 P/N、四活动 mean 均按上述来源；尤其双点 mean 保真实一次项。

完整 N 一次系数给
$$
J_B=DN(\mathbf1)[g_B]
=\frac{\tau(\mathbf d g_B)-2fx}{2}\in(I,H(B)).
\tag{3}
$$
原无基点 Bézout 与 $H(B)=0$ 付 $U_B$ 单位，原
$P_B+\rho U_B^3$ 因而付 $P_B$ 单位。令 $e_B=\tau(g_B^2)$，完整身份是
$$
e_B=E_B+4J_B+2x^2,
$$
$$
2P_B-cl(l-p)^2=(2p-3x)e_B-p^2x+2x^3.
\tag{4}
$$
在 x=0 原商中，(4) 先付 l、l-p；再由
$$
p(ap+2cl)=cl^2
$$
支付 p。这一步不反 $ap+2cl$。

以这些已付 p、d 作真实尺度与 dual 基变换，归一
$$
p=1,\qquad d=1.
\tag{5}
$$
原 mean 乘 $p^{-2}$，原节点 P/N 乘 $p^{-3}$，双点一次源另乘 d。所有零面和普通原标签均可反向运输。

置
$$
z=l-1,\quad l=z+1,\qquad
a=c(z^2-1),\quad b=1-cz^2,\quad s=-czl.
\tag{6}
$$
(6) 的差由 x、$e_B$ 及 trace 总权关系逐项返回。b、c、z、l 都已为单位；a 允许为零。

## 2. 完整线性恢复及三个真实 mean

定义
$$
w=cq,\quad u=b+w,\qquad t=\frac{2f}{cz}.
\tag{7}
$$
t 是 f 的改记，不是 $t_G$，此时不假设 t 为单位。

由 (3) 及 $\mathbf d=D\mathbf1$，精确恢复
$$
\boxed{
y=lu-t,\quad v=cl(t-zu),\quad
t_G=l(2-z)w-t,\quad
r=c[(z+2)t-2lw].
}
\tag{8}
$$
在 (6) 已恢复后，四个差依次是
$$
\frac{2J_B}{cz},\quad-\frac{2J_B}{z},\quad
\frac{2J_B}{cz},\quad-\frac{4J_B}{z}.
\tag{9}
$$
此前的 (6) 误差也保留，统一用有限差幂运输。

从同一真实 G 展开全部原 mean，得到
$$
\boxed{
\begin{aligned}
E_A={}&b(1-2b)-2b(z+3)w
+\left(\frac1c-2(z+2)\right)w^2\\
&+2[(1+cz)w+czb]t ,
\end{aligned}}
\tag{10}
$$
$$
\boxed{
\begin{aligned}
E_C={}&l^2b(1-2b)-2bl(z+3)w
+l\left(\frac{3-z}{c}-4\right)w^2\\
&+2b(2z+3+czl)t
+2\left(-\frac1c+z+2+czl\right)wt
-2(1+cz)t^2 .
\end{aligned}}
\tag{11}
$$
为核 (11) 的原尺度，可以先用
$$
e_C=\frac{l(3-z)}c w^2-\frac{2wt}{c}+bl^2,
$$
$$
(D\mathbf d)_C=l(1-z)uw+(zw-b)t,\quad y=lu-t,
$$
再代 $E_C=e_C-2(D\mathbf d)_C-2y^2+4fy$。
这里没有删去 dual 坐标对 D 的贡献。

还有更短的完整组合。直接由 (6)–(8)，
$$
\tau(\mathbf d^2)=ct^2,\qquad
\operatorname{tr}(D^2)=2l(3-z)w^2-4wt.
$$
一般恒等式
$$
\tau(E)=\operatorname{tr}(D^2)-4\tau(\mathbf d^2)+8f^2
$$
于是给
$$
\boxed{
\mathcal W:=\frac{aE_A+E_1+cE_C}{2}
=l(3-z)w^2-2wt-c(1+b)t^2.
}
\tag{12}
$$
这是在已恢复的 $E_B=0$ 商中的准确式；未取商时加回 $bE_B/2$ 和 (9) 的有限差商。(10)–(12) 与三个真正原 mean $E_A,E_1,E_C$ 普通双向，因为
$E_1=2\mathcal W-aE_A-cE_C$。

所有头 $3-z$、$1+b$、$1+cz$ 均未反演。特别 (12) 不能被读成 t 或 w 已各自非零。

## 3. 同一实际四列付 (w,t) 单位理想

原 A value 与 dual 一次行是
$$
g_A=(0,0,1,q),\qquad g_1=(0,r,s,t_G).
$$
其全部二阶子式生成
$$
(r,k_A),\qquad k_A=t_G-qs.
$$
由 (6)–(8) 有准确身份
$$
\boxed{
k_A=2lw-t,\qquad r+ck_A=clt.
}
\tag{13}
$$
由于 c、l 为单位，
$$
(r,k_A)=(w,t).
\tag{14}
$$

这里必须支付真实不分歧，不能在自由 Gram 中假设 (14) 为单位。沿原实际可逆四列，
$$
q_{\mathrm{rul}}(T)=(TF,F,TH,H).
$$
A 与 R 的原差为单位，故适配 R 的这个图包含实际 A，包括旧坐标的无穷远 A。两组列的 Wronskian 分别为 $-F(A)^2$、$-H(A)^2$。固定旧普通 Bézout
$IF\cdot F+IH\cdot H=1$ 的立方给
$$
\begin{aligned}
1={}&F(A)^2[IF(A)^3F(A)+3IF(A)^2IH(A)H(A)]\\
&+H(A)^2[3IF(A)IH(A)^2F(A)+IH(A)^3H(A)].
\end{aligned}
\tag{15}
$$
变回真实四基时作可逆外平方变换，actual value/derivative 尺度只乘旧单位，derivative 加 value 不改变楔积。因此得到显示可定义的普通系数 $\alpha_0,\beta_0$ 使
$$
1=\alpha_0r+\beta_0k_A
$$
模先前完整恢复误差。代 (13) 得
$$
\boxed{
1=C_ww+C_tt,\quad
C_w=2l(\beta_0-c\alpha_0),\quad
C_t=cl\alpha_0-\beta_0+c\alpha_0.
}
\tag{16}
$$
所以 (w,t) 是整个原 HB0/x0 图的单位理想。**(16) 不支付任何一个单头。**

## 4. 整 t=0 面的普通常数返回

现在仅在原 t=0 面工作。(16) 先给 w 的普通逆 $C_w$；不使用 q0 面的另一个结论。

由 (12)，
$$
\mathcal W=l(3-z)w^2.
$$
因此
$$
z-3=-\frac{\mathcal W}{lw^2}
\tag{17}
$$
有普通原来源。此处分母 w 已由 (16) 在当前面支付。所有非约化误差按 (17) 保留，不能将其视作选择一个几何根。

在 t=0、z=3 的整个商中，$l=4,b=1-9c,w=cq$。完整 (10)–(11) 准确给
$$
E_A=b(1-2b)-12bw+\left(\frac1c-10\right)w^2
$$
以及关键普通组合
$$
\boxed{E_C-16E_A=16bw(9-q).}
\tag{18}
$$
例如 (11) 的 $w^2$ 项在 z=3 后为 $-16w^2$；
直接减 $16E_A$ 得
$144bw+(144-16/c)w^2=16bw(9-q)$，只用 $b=1-9c$。

同时完整平方差是
$$
\boxed{
E_A+1=c(q-9)\{(1-10c)(q+9)-12b\}.
}
\tag{19}
$$
它不只说明代 q=9 的值。将 (18) 直接代入 (19)，得到普通有理常数 1：
$$
\boxed{
1=-E_A+
\frac{c[(1-10c)(q+9)-12b]}{16bw}\,
(16E_A-E_C).
}
\tag{20}
$$
只用了原 b、c 和已由 (16) 支付的 w。没有反演 $1-10c$、$q-9$ 或任何新位置头。

## 5. 从准确商返回全部原源与 nil 厚度

(20) 的 z=3 代表与未恢复的实际 (10)、(11) 的差都被 z-3 整除；普通差商 (17) 将其回到 $\mathcal W$。t=0 的代表差都被原 t 整除。更早 (6)、(8) 的差由 (4)、(9) 返回原 $E_B,J_B,x$ 与 trace 定义。

例如任一有限多项式 F 使用
$$
F(X)-F(X_*)=(X-X_*)\sum_{j\ge1}F_j
\sum_{i=0}^{j-1}X^{j-1-i}X_*^i.
\tag{21}
$$
逆元差同样用 $X^{-1}-X_*^{-1}=-(X-X_*)/(XX_*)$。本证中唯一条件逆 w 可完全替为 (16) 的 $C_w$：由
$1-C_ww=C_tt$，对每个有限正幂作差幂就把替换误差普通归回 t。因此 (20) 不留下任何未付 w 分母。

最后 (3) 将 $J_B$ 回完整原 N 一次系数与 H(B)，原四 mean 由已刊五列左逆回全部原 mean 梯度。得到
$$
1\in(I,H(B),x,t).
$$
t 与 f 相差 $2/(cz)$ 这个已付单位，证明 (1)。整个返回保所有 nilpotent 厚度，未用 radical 或逐点相等代替原来源。

本篇只给准确 HB0/x0 图上的新 f 单位，并同时记录实用的完整三二次 mean 模型 (10)–(12)。后继仍保全部原 P/N、固定 K、实际尺度与完整余二次；尚未证明 x 单位或 HB0 整空。
