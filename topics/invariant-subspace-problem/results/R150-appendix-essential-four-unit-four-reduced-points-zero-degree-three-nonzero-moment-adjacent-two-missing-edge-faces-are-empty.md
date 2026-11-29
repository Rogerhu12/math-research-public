# R150：三邻非零矩图的邻居三角内相邻两缺边闭面为空

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在 essential-four 的四个约化单位活动点及一个孤立零点的原分支中，若零点恰邻 $A,B,C$ 且 $m\ne0$，则闭面

$$
G_{AB}=G_{AC}=0
\tag{1}
$$

的完整原理想为单位理想。交换 $A,B,C$，得到共同缺边顶点为另外两个零点邻居的同一结论。

证明只使用原普通节点偏导、原 mean，以及已经支付的真单位；全程不删除半权或单位权闭面的厚度。关键新来源是完整势的六次加权 Euler 身份，它把 (1) 上的剩余权重压到四个闭面。随后每个闭面都由有限的原组合返还 $1$。没有执行新的数学计算。

## 1. 同一原分支及缩放

沿用[相邻缺边的原 Gram 恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-adjacent-missing-edges-original-Gram-recovery.md)的原模型。其基础是[三邻完整碰撞面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)与[三对相对零边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)。

在 (1) 的完整原商中，已经支付

$$
a,b,c,d,\quad m,\quad U_A,U_B,U_C,\quad
G_{AD},G_{BC},G_{BD},G_{CD}
\quad\text{均为单位},
\tag{2}
$$

并且

$$
a+b+c+d=1,\qquad U_D=0,\qquad
d-\frac12,\ d-1\quad\text{为单位}.
\tag{3}
$$

尤其，$G_{BC}$ 的单位性来自原恢复中的 $K$，不是从图的几何名称猜出的非零。$G_{AD}$ 及 $d(d-\tfrac12)(d-1)$ 的单位性也可直接从原 $\mathcal C_A$ 和 $U_A$ 的单位性读取。

将全部 $G_{ij}$ 和 $U_i$ 同时除以真实单位 $G_{AD}$。原 mean 是二次齐次式，原势及其普通节点偏导是三次齐次式，因此这是合法的同源缩放。下文记

$$
G_{AD}=1,\qquad G_{BC}=e,\qquad
G_{BD}=f,\qquad G_{CD}=h.
\tag{4}
$$

同时用 $u_A,u_B,u_C$ 表示缩放后的零点边。本篇不把 $m$ 再规范为 $1/2$，也不把 (4) 与前稿的 $g=2m$ 缩放混用。

令

$$
\beta(z)=z(z-\tfrac12),\qquad
\gamma(z)=z(z-\tfrac12)(z-1).
\tag{5}
$$

所有计算在原有单位的局部化环中进行。后面出现的新单位均从显示的原关系推出。

## 2. 四个原偏导与六次 Euler 来源

使用[完整五点梯度字典第 3 节](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)的十五个独立普通节点矩。活动点最后代入

$$
(A_i,B_i,C_i)=(a_i,\beta(a_i),\gamma(a_i)),
$$

零点最后代入 $(A_w,B_w,C_w)=(0,0,1)$。偏导在这些独立普通矩上先取，绝不是沿 $a+b+c+d=1$ 或某个半权面取导。

以下 $X_A,\ldots,X_w$ 是形式节点变量，不是物理支撑位置。置

$$
L=X_A+fX_B+hX_C,\qquad
W=u_AX_A+u_BX_B+u_CX_C,\qquad
E=eX_BX_C.
\tag{6}
$$

原五点二次式准确为

$$
\mathsf F=X_DL+E+X_wW.
$$

令 $\Lambda$ 表示 $A,B,C$ 三节点的原矩泛函。代入零点矩后，完整势为

$$
Q_{\rm node}
=\gamma(d)\Lambda(L^3)
+3\beta(d)\Lambda(L^2E)
+3d\Lambda(LE^2)
+\Lambda(E^3)+\Lambda(W^3).
\tag{7}
$$

原 $D$ 的三个普通偏导与原 $w$ 的三次普通偏导给

$$
J_1=\frac13\partial_{A_D}Q_{\rm node}=\Lambda(LE^2),\qquad
J_2=\frac13\partial_{B_D}Q_{\rm node}=\Lambda(L^2E),
$$

$$
J_3=\partial_{C_D}Q_{\rm node}=\Lambda(L^3),\qquad
J_w=\partial_{C_w}Q_{\rm node}=\Lambda(W^3),
\tag{8}
$$

四式都属于原理想。$w$ 的偏导在代入零点矩之前取；(8) 的最后一式正是原 $\mathsf F^3$ 中 $X_w^3$ 的系数。

原 $\mathsf F^3$ 的节点总次数是六。给普通矩 $A_i,B_i,C_i$ 分别赋权 $1,2,3$，得到准确的多项式身份

$$
6Q_{\rm node}
=\sum_{i=A,B,C,D,w}
\left(
A_i\partial_{A_i}Q_{\rm node}
+2B_i\partial_{B_i}Q_{\rm node}
+3C_i\partial_{C_i}Q_{\rm node}
\right).
\tag{9}
$$

全部十五个普通偏导都是原必要条件，所以 $Q_{\rm node}$ 本身属于原理想。由 (7)–(9)，

$$
e^3\gamma(b)\gamma(c)
=Q_{\rm node}-\gamma(d)J_3
-3\beta(d)J_2-3dJ_1-J_w
\tag{10}
$$

也属于原理想。$e$ 为真单位，故

$$
\boxed{\gamma(b)\gamma(c)=0.}
\tag{11}
$$

(11) 是普通理想关系。下面分别证明四个闭面 $b=1/2,b=1,c=1/2,c=1$ 的完整商为零，随后才把它们的因子恢复为单位；不从乘积为零直接选某一个等式。

为便于复核，(8) 中的原来源展开为

$$
\frac{J_1}{e^2}
=\beta(b)\beta(c)\bigl[a+(b-1)f+(c-1)h\bigr],
\tag{12}
$$

$$
\begin{aligned}
\frac{J_2}{e}={}&
\beta(a)bc+\gamma(b)cf^2+b\gamma(c)h^2\\
&+2a\beta(b)cf+2ab\beta(c)h
+2\beta(b)\beta(c)fh,
\end{aligned}
\tag{13}
$$

$$
\begin{aligned}
J_3={}&\mathcal C_{a,c}(1,h)
+3bf\bigl[\beta(a)+\beta(c)h^2+2ach\bigr]\\
&+3\beta(b)f^2(a+ch)+\gamma(b)f^3,
\end{aligned}
\tag{14}
$$

其中

$$
\mathcal C_{a,c}(1,h)
=\gamma(a)+3\beta(a)ch+3a\beta(c)h^2+\gamma(c)h^3.
$$

这些式子保留了全部混合项。

## 3. 同一原 mean 的短身份

置

$$
s=a+bf+ch,\qquad F=ds+bce,\qquad R=1-2d.
\tag{15}
$$

$R$ 为旧单位。原一阶 Gram 坐标及二次坐标分别为

$$
\mathbf d=(d,\ ce+df,\ be+dh,\ s),
$$

$$
\mathbf e=(d,\ ce^2+df^2,\ be^2+dh^2,\ a+bf^2+ch^2).
\tag{16}
$$

这里 $\mathsf D=G\operatorname{diag}(a,b,c,d)$，原四条 mean 是

$$
E_i=\mathbf e_i-2(\mathsf D\mathbf d)_i
-2\mathbf d_i^2+4F\mathbf d_i.
\tag{17}
$$

由 (15)–(17)，有

$$
E_A=d\bigl[R(1-2s)+4bce\bigr].
\tag{18}
$$

记 $z=s-\tfrac12$。因此在 $E_A=0$ 的原商中

$$
2bce=Rz,\qquad 4F-2s=-R.
\tag{19}
$$

另一条精确身份是

$$
\begin{aligned}
E_D={}&R\bigl[
(c+d-\tfrac12)f+(b+d-\tfrac12)h-(b+c)fh
\bigr]\\
&+\frac{2s-f-h}{2d}E_A.
\end{aligned}
\tag{20}
$$

(20) 只反演旧单位 $d$。这些是同一原 mean 的重写，不是新模型的方程。

## 4. 完整半权闭面 $b=1/2$ 为空

在本节仅取商 $b=1/2$。于是

$$
a+c+d=\frac12,\qquad \beta(b)=\gamma(b)=0.
\tag{21}
$$

### 4.1 原 $D$ 的二次、三次普通偏导

从 (13) 除以旧单位 $ebc$，得到

$$
Q_2=a(a-\tfrac12)
+2a(c-\tfrac12)h
+(c-\tfrac12)(c-1)h^2=0.
\tag{22}
$$

令

$$
\ell=a+(c-\tfrac12)h.
$$

有两个准确身份

$$
Q_2=\ell(\ell-\tfrac12h)+\frac a2(h-1),
\tag{23}
$$

$$
ad=2(c-\tfrac12)Q_2
-\ell\bigl[a+2(c-\tfrac12)(\ell-\tfrac12h)\bigr].
\tag{24}
$$

因 $ad$ 为旧单位，(24) 在原商中支付 $\ell$ 的真单位性；这里没有反演 $c-1/2$。

再由 (14) 得

$$
J_3=(a-1+ch+\tfrac32f)Q_2
+h\ell(a+c-1+\tfrac32f).
\tag{25}
$$

$h,\ell$ 均为单位，故

$$
\boxed{f=\frac{2d+1}{3}.}
\tag{26}
$$

特别，$f-1=2(d-1)/3$ 是单位。

### 4.2 两条原 mean 的有限消去

在 (21) 下，(20) 给

$$
-af+dh-(c+\tfrac12)fh=0.
\tag{27}
$$

由 (19)、(26)、(27)，

$$
\boxed{2fz=h(2f-1)+f(f-1),\qquad ce=Rz.}
\tag{28}
$$

直接把 (16) 代回原 $E_B$，再用 (19)，得到

$$
\frac{E_B}{Rd}
=f(f-1)+2z(2z+1-h-2f).
\tag{29}
$$

将 (28) 代入 (29)，只除以旧单位 $f,h$，得到

$$
\boxed{(2f-1)(f-1)h=f(f^2+f-1).}
\tag{30}
$$

(30) 还支付 $2f-1$ 的真单位性。具体地，

$$
f^2+f-1=(2f-1)(\tfrac12f+\tfrac34)-\frac14,
$$

故 (30) 把非零单位 $f/4$ 写成 $2f-1$ 的倍数。

现在令

$$
u=2-2c.
$$

这里 $u$ 只是本节的辅助标量，不是零点边 $u_A,u_B,u_C$。由 (21)、(26)，

$$
a=\frac{u-3f}{2},\qquad
d=\frac{3f-1}{2}.
\tag{31}
$$

(27) 准确变为

$$
h(fu-1)=f(u-3f).
\tag{32}
$$

右端为单位，所以 $fu-1$ 为真单位。在 (22) 中用 (32) 代入 $h$，得到

$$
H:=u(1-3f^3)-(1+3f-6f^2)=0.
\tag{33}
$$

可不展开任何大式核对：令 $A=u-3f$、$D=fu-1$，则 (22) 的四倍为

$$
4Q_2=A(A-1)+2A(1-u)h-u(1-u)h^2.
$$

用 $h=fA/D$ 后，准确得到 $4Q_2D^2=AH$。$A,D$ 均已支付为单位。

又有

$$
H=(1-f)(u-3f)-(fu-1)(3f^2-1).
\tag{34}
$$

所以 $3f^2-1$ 也是单位。消去 (32)、(33) 中同一个 $u$，得到

$$
(3f^2-1)\bigl[(f-1)h+f(3f^2-1)\bigr]=0.
\tag{35}
$$

除去刚支付的单位 $3f^2-1$，再结合 (30)，得

$$
\boxed{6f^2-2f-1=0.}
\tag{36}
$$

例如，把 (35) 的第二因子乘 $2f-1$，用 (30) 替换第一项，结果恰为
$f^2(6f^2-2f-1)$。这一步没有把乘积零作约化分支选择。

### 4.3 最后一条原 mean 给单位矛盾

在 (36) 下，(33) 及已支付的 $1-f$ 给

$$
u=\frac{2+12f}{5},\qquad
a=\frac{2-3f}{10},\qquad
c=\frac{2(2-3f)}5.
\tag{37}
$$

利用

$$
6f^3+4f^2-3f-1=(f+1)(6f^2-2f-1)
$$

及 (30)，得到 $h=1/6$。再由 (28) 和 (37)，

$$
\boxed{h=\frac16,\qquad z=-\frac16,\qquad e=-\frac5{12}.}
\tag{38}
$$

所有除法只用了本节已经支付的单位。

另一方面，在 $b=1/2$ 时，原 $E_C$ 由 (16)–(19) 准确化为

$$
\frac{E_C}{d}
=Rh(h-1)+e(2z+1-f-2h).
\tag{39}
$$

将 (38) 及 $R=2-3f$ 代入，得到

$$
\boxed{\frac{E_C}{d}=\frac5{12}(2f-1).}
\tag{40}
$$

右端为已支付单位，而原 $E_C=0$。因此整个闭面 $b=1/2$ 的普通原理想为单位理想。交换 $B,C$，同样排除整个 $c=1/2$ 闭面。

这两个证明都在相应闭面商环中逐式进行，未假设商约化。返还未取商的原环后，$b-1/2$ 和 $c-1/2$ 因而都成为真单位。

## 5. 完整单位权闭面 $b=1$ 为空

现在取商 $b=1$，并使用上一节已经支付的 $c-1/2$ 单位。此时

$$
\beta(b)=\frac12,\qquad \gamma(b)=0,\qquad a+c+d=0.
\tag{41}
$$

从原 (12) 除以 $e^2\beta(b)\beta(c)$ 得

$$
a+(c-1)h=0.
\tag{42}
$$

(42) 只用 $c-1/2$、$c$ 及旧单位；随后还由 $a,h$ 的单位性支付 $c-1$ 为单位。

由 (13)、(42)，原 $J_2=0$ 准确化为

$$
a(h-1)+fh=0.
\tag{43}
$$

具体地，(13) 除以 $ec$ 后为 $Q_2+f\ell$；模 (42)，有
$Q_2=a(h-1)/2$、$\ell=h/2$，即为 (43)。

由 (42)、(43)，

$$
f=1-a-c=1+d.
\tag{44}
$$

原 $J_3$ 则变为

$$
J_3=\frac{fh}{2}(h+1).
\tag{45}
$$

核对 (45) 时保留全部混合项即可：模 (42)，有

$$
a+ch=h,\qquad
\mathcal C_{a,c}(1,h)=a(h-1)(h-\tfrac12),
$$

$$
\beta(a)+\beta(c)h^2+2ach
=\frac{h^2+a(h-1)}2.
$$

再使用 (43)，代回 (14)，正得 (45)。由于 $f,h$ 为旧单位，遂有

$$
h=-1,\qquad
a=c-1,\qquad d=1-2c,\qquad f=2(1-c),\qquad s=d.
\tag{46}
$$

原 $E_A$ 与 (46) 给

$$
e=-\frac{(1-2d)^2}{4c}.
\tag{47}
$$

原 $E_D$ 的 (20) 则化为

$$
\frac{E_D}{R}=\frac32-c.
\tag{48}
$$

所以整个原商满足

$$
c=\frac32,\quad a=\frac12,\quad b=1,\quad d=-2,
\qquad f=h=-1,\quad e=-\frac{25}{6}.
\tag{49}
$$

最后仍使用原 $E_B$，而不是引入新的模型。在 (49) 下，

$$
\mathbf d_B=-\frac{17}4,\qquad
\mathbf e_B=\frac{577}{24},\qquad
(\mathsf D\mathbf d)_B=\frac{229}{24},\qquad
F=-\frac94.
$$

故

$$
\begin{aligned}
E_B
&=\frac{577}{24}
-2\frac{229}{24}
-2\left(-\frac{17}4\right)^2
+4\left(-\frac94\right)\left(-\frac{17}4\right)\\
&=\frac{85}{12}.
\end{aligned}
\tag{50}
$$

这与原 $E_B=0$ 矛盾，并给一个非零有理单位的普通返回。因此整个 $b=1$ 闭面为空。交换 $B,C$，整个 $c=1$ 闭面也为空。

## 6. 返回完整原闭面与准确余图

第 4、5 节分别证明原理想加上

$$
b-\frac12,\qquad c-\frac12,\qquad b-1,\qquad c-1
$$

中的任一因子后都是单位理想。因此这四个因子在未取这些权商的原环中全部为单位。$b,c$ 本身也是旧单位，于是 $\gamma(b)\gamma(c)$ 为单位。这与原普通关系 (11) 直接矛盾。

所以 (1) 的完整原理想为单位理想。任何中间按新单位的除法都可用其显示的普通来源还原；不存在从约化点集到厚度的跳步，也没有对某个未付因子作饱和。

交换 $A,B,C$，同样排除

$$
(G_{AB},G_{BC})=(0,0),\qquad
(G_{AC},G_{BC})=(0,0).
\tag{51}
$$

(51) 的共同缺边顶点分别是 $B,C$。这里三条已闭面中的两条缺边都位于零点邻居三角 $ABC$ 内。只允许交换 $A,B,C$，不能把不邻零点的 $D$ 与它们任意交换。

**2026-11-29 13:39 UTC 范围更正：** 初稿下一段把剩余图写成两型，遗漏了例如 $G_{AB}=G_{AD}=0$ 的混合轨道。该面的一条缺边连接 $D$，不属于 (1)、(51) 的置换轨道；本文第 1–5 节及 (1)–(51) 的普通单位证明不变，唯此分类推论收窄。

准确分类如下。相对两缺边已排除，故任意两条缺边必须相交；$D$ 不邻零点，无活动叶定理使其活动度至少为二，所以至多一条缺边连接 $D$。若有至少三条两两相交的缺边，它们包含一颗三边星或一个三角：以 $D$ 为中心的星及含 $D$ 的三角违反上述度数；以 $A,B,C$ 之一为中心的星及 $ABC$ 三角则包含 (1)、(51) 的一对。因此至多两条缺边。恰有两条时，共同顶点不能是 $D$；若都在 $ABC$ 内已由本篇排除，故仅余混合轨道。

所以三邻 $m\ne0$ 分支在约化复点上剩余的活动图只可能是

$$
\boxed{K_4,\quad K_4\setminus\{\text{一条边}\},\quad
K_4\setminus\{AB,AD\}\ \text{及其 }ABC\text{ 置换}.}
\tag{52}
$$

这里单缺边型仍包含“缺边在 $ABC$ 内”和“缺边连接 $D$”两个置换轨道。第三型的 $A$ 仍邻 $C,w$，$D$ 仍可邻 $B,C$，所以不能用无叶定理删除它；$D$ 的活动度二也不是零单点 $w$ 的 degree2，不能套用零点 degree2 整闭结论。

式 (52) 只是准确的图后果；本篇新增的普通理想结论仅为邻居三角内三个相邻两缺边面的整厚度排除。混合轨道完整保留。

所有原物理支撑位置、完整 $H$／最高多项式和秩条件始终保留。因为已经从指定闭面的原必要条件子集返还单位，该闭面上满足全部原条件的点也被排除。本篇不声称 (52) 的三型已经为空，不处理三邻 $m=0$ 的其他图，也没有证明一般 Hilbert 不变子空间定理。
