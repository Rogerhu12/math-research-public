# R150：整 AD 零面两个 D 邻居的单位权闭面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 本篇继续零点恰邻 $A,B,C$、$m\ne0$ 的同一完整原 $G_{AD}=0$ 分支。在前稿的全四均值恢复中，原 $b=1$ 闭面先被恢复为一个四次商；同一原 Euler 来源使其准确降为一个二次商。最后使用原 $A$ 节点的 $H_A,\mathcal C_A$，得到 $U_A=2m$，与既刊的真正普通单位 $U_A/(2m)-1$ 矛盾。交换 $B,C$ 同样排空 $c=1$。

因此 $b-1,c-1$ 在整个原 AD 零商中成为单位。证明保留两个 Euler 分量和全部幂零厚度，没有把四次或二次商当作实际存在点，也没有排除剩余一般权的 AD 零图。本篇为纯证明，没有数学程序执行。

## 1. 原来源及准确记号

使用[整 AD 零面的四均值恢复与等邻权排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-full-mean-recovery-and-equal-D-neighbor-weights-exclusion.md)的同一个单位图：

$$
G=
\begin{pmatrix}
0&x&y&0\\
x&0&e&1\\
y&e&0&t\\
0&1&t&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{1}
$$

这里 $a,b,c,d,e,t,1-t$ 都是原单位。此前的完整混合缺边排除还支付 $x,y$；本篇的最后付款也可仅使用原 $\mathcal C_A$，不必反演 $x,y$。

保留

$$
\beta(z)=z(z-\tfrac12),\qquad
\gamma(z)=z(z-\tfrac12)(z-1),
$$

$$
s=b+c,\quad z_0=s-\frac12,\quad w=1-t,\quad
\rho=\frac{1-2d}{2}=a+z_0,\quad u=\frac e w,
\tag{2}
$$

$$
p=b-\frac12,\quad q=c-\frac12,\quad
h=p+qt,\quad Z=p-qt,\quad
\mu=b+ct,\quad Q=\mu^2-\frac{b+ct^2}{2}.
$$

前稿已在整个原商支付

$$
p,q,h,Z,u,u-1,u+1,\mu,b-c
\quad\text{为单位}.
\tag{3}
$$

同源恢复为

$$
u=\frac hZ,\qquad
ax=\rho-cu,\quad ay=t(\rho+bu),\quad e=wu,
\tag{4}
$$

$$
d_A=\frac{\rho\mu-bcwu}{a},\quad
d_B=\frac12-ctu,\quad d_C=\frac t2+bu,\quad
d_D=\mu,\quad F=\frac\mu2.
\tag{5}
$$

以下 $d_i$ 始终是 $\mathsf D1$ 的分量，$\mathsf D=G\operatorname{diag}(a,b,c,d)$；不与第四权 $d$ 混用。

前稿的全部原 mean 精确给

$$
M=h^2+2z_0t,\qquad
N=-z_0(t+2h)-2c^2tu^2+2cwup,
$$

$$
A=z_0Q+bc u^2(st-wZ),\qquad K=A+bN,
\tag{6}
$$

$$
\rho=-\frac{bc u^2hZ}{K},\qquad
\mathscr J:=MK+hZA=0,
\tag{7}
$$

其中 $K$ 是已付真单位。尤其 (6) 保留 $-wZ$ 项。

原 $D$ 的同一二元三次是

$$
\mathscr P(t)=\gamma(b)+3\beta(b)ct
+3b\beta(c)t^2+\gamma(c)t^3=0.
\tag{8}
$$

[原 D 来源恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-binary-transversality-and-source-recovery.md)支付 $\mathscr P'$ 及

$$
\mathscr B=c\gamma(b)+2\beta(b)\beta(c)t+b\gamma(c)t^2
\tag{9}
$$

为单位，并保留同一原 Euler 常数 $\Lambda(E_{ABC}^3)=0$。本篇只在这些已经返回原梯度的身份上继续取商。

## 2. b=1 的真实单参数恢复

现在施加完整闭面 $b=1$。由 (3)，$c-1$ 是旧单位；$q=c-\tfrac12$ 也已付。定义

$$
\xi=2qt,\qquad
D=\xi^2+6\xi+6,\qquad
C_0=\xi^2+3\xi+3,\qquad H=2\xi+3,\qquad z=\xi+2.
\tag{10}
$$

$\xi$ 为单位。由原 (8)，只除以原 $ct$ 后有

$$
\frac32+3qt+q(c-1)t^2=0.
$$

乘以 $4q$，准确得到 $2qD=\xi^2$。所以 $D$ 是原商的真单位，并有

$$
q=\frac{\xi^2}{2D},\qquad
c=\frac{C_0}{D},\qquad
t=\frac D\xi,\qquad
c-1=-\frac{3(\xi+1)}D.
\tag{11}
$$

其余同源量成为

$$
h=\frac{\xi+1}{2},\quad
Z=\frac{1-\xi}{2},\quad
u=\frac{\xi+1}{1-\xi},\quad
w=-\frac{(\xi+2)(\xi+3)}{\xi},
\tag{12}
$$

$$
z_0=\frac{3(\xi+2)^2}{2D},\qquad
\mu=\frac{(\xi+1)(\xi+3)}{\xi},\qquad
Q=\frac{(\xi+2)^2(\xi+3)}{2\xi}.
\tag{13}
$$

此外，原 (8)–(9) 给

$$
\mathscr P'=-\frac32c(\xi+2),\qquad
\mathscr B=-\frac c2(2\xi+3).
\tag{14}
$$

由 (3)、(11)–(14) 及原 $w,\mathscr P',\mathscr B$ 单位，以下全部已付：

$$
\xi,\ D,\ C_0,\ \xi-1,\ \xi+1,\ \xi+2,\ \xi+3,\ H.
\tag{15}
$$

没有对随后出现的任何四次因子作预先反演。

为写出 (6) 的真实返回，置

$$
K_5(\xi)=\xi^5-3\xi^3+44\xi^2+156\xi+138,
$$

$$
A_7(\xi)=
3(\xi+2)^4(\xi+3)(\xi-1)^2
+2C_0(\xi+1)^2(-\xi^3+17\xi+24).
\tag{16}
$$

将 (11)–(13) 代入完整 (6)，得到

$$
M=\frac{(\xi+3)(\xi^2+11\xi+16)}{4\xi},
$$

$$
A=\frac{A_7}{4D\xi(\xi-1)^2},\qquad
K=\frac{(\xi+1)K_5}{4D(\xi-1)^2}.
\tag{17}
$$

其中 $K$ 也可由下列未省项身份直接核对：

$$
K=z_0(cqt^2-bp)+bc\,[tu^2(p-q)+wh].
$$

所以 $K_5$ 是真单位，(7) 进一步给

$$
\boxed{\rho=\frac{C_0(\xi+1)^2(\xi-1)}{K_5},
\qquad a=\rho-z_0,\qquad d=\frac12-\rho.}
\tag{18}
$$

最后，同一个 $\mathscr J$ 的完整化简为

$$
\boxed{
\mathscr J=
-\frac{(\xi+1)(\xi+2)(\xi+3)^2}
       {8D\xi(\xi-1)^2}
\bigl(\xi^4+8\xi^3-29\xi^2-180\xi-192\bigr).
}
\tag{19}
$$

故全四均值普通支付

$$
J_4=z^4-53z^2+4=Q_-Q_+=0,
\qquad
Q_-=z^2-7z-2,\quad Q_+=z^2+7z-2.
\tag{20}
$$

这一步仅得到原四次商，尚未排除任何一个二次分量。

## 3. 同一 Euler 来源的两个完整因子

沿原 D 来源恢复稿，记

$$
R_0=-\frac{3\mathscr B}{\mathscr P'}=-\frac H z,\qquad
\kappa=1-\frac1{2a},\qquad \alpha=\frac xe.
\tag{21}
$$

$R_0$ 是前稿的来源坐标，这里不用 $\xi$ 代替它。仍取

$$
\mathscr K=\gamma(b)\beta(c)+\beta(b)\gamma(c)t,\qquad
\mathscr D_0=\gamma(b)\gamma(c).
$$

原 $D$ 第三条来源和原 Euler 来源分别给

$$
\alpha=-\frac{\kappa R_0^2\mathscr P''/6
                +R_0\mathscr B'+\mathscr K}{\mathscr B},
\tag{22}
$$

$$
\begin{aligned}
0=\mathcal E={}&
\frac32\mathscr B\alpha^2+
\frac32R_0\mathscr B'\alpha+3\mathscr K\alpha\\
&+\kappa(2\kappa-1)R_0^3\gamma(c)
+\frac32\kappa R_0^2\mathscr B''
+3R_0\mathscr K'+\mathscr D_0.
\end{aligned}
\tag{23}
$$

所有导数只表示原明确二元矩多项式对其比值变量的导数；(22)–(23) 的来源仍是先在独立普通矩中求原梯度，不对受约束理想成员任意求导。

在 (11) 上，具体输入为

$$
\begin{aligned}
\mathscr P''&=-\frac{3c\xi H}{D},&
\mathscr B'&=-\frac{c\xi(5\xi+6)}{2D},\\
\gamma(c)&=-\frac{3c\xi^2(\xi+1)}{2D^2},&
\mathscr B''&=2\gamma(c),\\
\mathscr K&=-\frac{3c\xi(\xi+1)}{4D},&
\mathscr K'&=\frac{\gamma(c)}2,\qquad \mathscr D_0=0.
\end{aligned}
\tag{24}
$$

因此

$$
\alpha=\frac{\xi}{D}
\left[
\frac{17\xi^2+45\xi+30}{2Hz}
-\kappa\frac{H^2}{z^2}
\right].
\tag{25}
$$

将 (24)–(25) 完整代入 (23)，没有删除两个交叉项，得到

$$
\mathcal E=-\frac{3c\xi^2}{16D^2Hz^4}\,E_\kappa,
$$

$$
E_\kappa=
4H^4\kappa^2+4\xi H^3z\kappa
+3(\xi+1)z^3(\xi^2-3\xi-6).
\tag{26}
$$

关键是准确普通因式身份

$$
\boxed{
a^2E_\kappa=
[a(\xi+1)D-H^2]\,[a(3\xi+5)D-H^2].
}
\tag{27}
$$

例如 $2H+\xi z=D$，以及

$$
4H^3(\xi+3)+3z^3(\xi^2-3\xi-6)=(3\xi+5)D^2
$$

逐项支付 (27)。不必取二次根或通过判别式选分支。由全部前因子为单位，原 Euler 因而给两个因子的**乘积**为零；下一节保持这个完整乘积关系。

## 4. 两个分量的普通返回，只留下 Q_-

置

$$
F_+=a(\xi+1)D-H^2,\qquad
F_-=a(3\xi+5)D-H^2,
$$

$$
B_+(z)=234z^3-1811z^2-13z+136,
$$

$$
B_-(z)=411z^3-2990z^2-31z+226.
\tag{28}
$$

在 (18)、(20) 中有

$$
F_+=\frac{2D}{K_5}B_+,\qquad
F_-=\frac{28D}{5K_5}B_-.
\tag{29}
$$

为固定其普通余式来源，可置

$$
J_p=2C_0(\xi+1)^3(\xi-1)-(3\xi+5)K_5.
$$

准确有

$$
2K_5F_+=D J_p,\qquad
J_p=(-z^2+17z-136)J_4+4B_+.
\tag{30}
$$

又有

$$
2K_5(z-1)F_-=(3z-1)D J_p+4z(2z-1)^2K_5.
$$

令 $\mathcal G=(3z-1)D B_++z(2z-1)^2K_5$，则未取商多项式身份为

$$
\begin{aligned}
5\mathcal G-14D(z-1)B_-={}&
[5z(2z-1)^2(z-10)\\
&\qquad-444z^2+2031z-1242]J_4.
\end{aligned}
\tag{31}
$$

这里 $K_5= z^5-10z^4+37z^3-18z^2+24z-6$。
式 (30)–(31) 的分母只有非零数值常数及 (15)、(18) 已付单位，完整给出 (29)，不借约化点逐根检验。

现在 (27) 给 $B_+B_-=0$。先支付 $B_+$ 为整个四次商上的单位。以下四条普通整数身份足够：

$$
B_+=(234z-173)Q_--42(18z+5),
$$

$$
324Q_--(18z+5)(18z-131)=7,
\tag{32}
$$

$$
B_+=(234z-3449)Q_++14(1757z-483),
$$

$$
1757^2Q_+-(1757z-483)(1757z+12782)=-392.
\tag{33}
$$

于是 $(B_+,Q_-)=(B_+,Q_+)=(1)$。将两条普通单位表示相乘，得到

$$
(B_+,Q_-Q_+)=(B_+,J_4)=(1).
$$

所以 (27)、(29) 普通给 $B_-=0$。另一方面，

$$
B_-=(411z-113)Q_-,
$$

$$
411^2Q_+-(411z-113)(411z+2990)=28.
\tag{34}
$$

把第二式乘以 $Q_-$，立即得到

$$
28Q_-=411^2J_4-(411z+2990)B_-=0.
$$

因此整个原闭面准确满足

$$
\boxed{Q_-=0,\qquad \xi^2-3\xi-12=0.}
\tag{35}
$$

这里没有反演 $Q_-$、$Q_+$ 或 $411z-113$，也没有用一个分量的结果替代另一分量。四次商及 Euler 乘积的全部厚度都由 (30)–(34) 普通返还到 (35)。

## 5. 余二次商中实际权、边与均值

只用首一关系 (35) 化简同一恢复 (11)–(18)、(4)–(5)，得到

$$
\boxed{
a=\frac{47-6\xi}{114},\quad b=1,\quad
c=\frac{\xi-1}{6},\quad
d=-\frac{13\xi+28}{114},\quad
\rho=\frac{13\xi+85}{114}.
}
\tag{36}
$$

$$
\boxed{
t=\frac{3(\xi+3)}2,\quad
u=-\frac{\xi+5}{7},\quad
e=\frac{31\xi+71}{14},\quad
x=\frac{8(2\xi+5)}7,\quad
y=-\frac{3(7\xi+15)}{14}.
}
\tag{37}
$$

例如 $K_5=18(43\xi+97)$ 在 (35) 中，代入 (18) 给 (36)；这只是旧单位商上的恒等式，不对新的 $43\xi+97$ 无来源取逆。

原均值向量随即为

$$
\boxed{
d_A=d_D=2F=\frac{5\xi+13}{4},\quad
d_B=\frac{7\xi+17}{4},\quad
d_C=\frac{17\xi+43}{28}.
}
\tag{38}
$$

没有将 $d_A=d_D=2F$ 扩成所有四个分量相等；特别不调用只适用于完整平移奇异图的旧谱结论。

## 6. 原 A 节点的 H 与最高式返还单位

保留同一个原完整模型的二次式、三次式

$$
N(X)=\frac12\tau((d-F1)X^2)
-(\tau X)\tau(dX)+F(\tau X)^2
+\frac14\tau(X\mathsf D X),
$$

$$
P(X)=\frac12\bigl[\tau X^3-3(\tau X)(\tau X^2)
+2(\tau X)^3\bigr].
\tag{39}
$$

对真实 Gram 第 $i$ 列 $G_i$，原节点给

$$
H_i=N(G_i)+mU_i^2=0,\qquad
\mathcal C_i=P(G_i)+U_i^3=0.
\tag{40}
$$

这些是[原三角覆盖与普通节点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)的同一节点条件；不是以 (35) 另造一个 Gram 问题。

记 $N_A=N(G_A),P_A=P(G_A)$。在原 $E_A=0$ 及 (38) 的 $d_A=2F$ 上，直接展开 (39) 得

$$
4(N_A-\tfrac12P_A)
=
x^2(2d_B-x)+cy^2(2d_C-y)+2cexy.
\tag{41}
$$

把 (36)–(38) 代入，其右边在 (35) 的整个商中为零。为显示全部交叉项，可记

$$
A_1=2\xi+5,\quad B_1=7\xi+15,\quad
E_1=31\xi+71,\quad D_1=17\xi+39,\quad D_2=19\xi+44.
$$

式 (41) 右边乘以 $8232$ 后，准确是

$$
768A_1^2D_1
+(\xi-1)(9B_1^2D_2-48E_1A_1B_1)
$$

$$
=-(\xi^2-3\xi-12)
(12453\xi^2+61800\xi+76275).
\tag{42}
$$

所以原来源普通支付

$$
\boxed{N_A=\frac12P_A.}
\tag{43}
$$

原 $U_A$ 为旧单位，(40) 已经给 $P_A=-U_A^3$，故 $P_A$ 也是真单位。作为同一 Gram 的独立因子核对，由 (8)、$b=1$ 还可写

$$
P_A=c\,y\,q(c-1)(y-tx)
\left(y+\frac{tx}{\xi+1}\right),
\qquad
y+\frac{tx}{\xi+1}=\frac{9e}{\xi+1}.
\tag{44}
$$

原 D 恢复给 $y-tx=eR_0/a$，所有这些因子也均已付。无论采用 (40) 还是 (44)，都未把未付多项式当作单位。

最后使用两条真正原节点的普通组合：

$$
Z_A:=U_AH_A-m\mathcal C_A
=U_AN_A-mP_A.
$$

由 (43)，

$$
\boxed{Z_A=P_A\left(\frac{U_A}{2}-m\right).}
\tag{45}
$$

精确定义

$$
v_A=\frac{U_A}{2m}.
$$

[三邻非零矩的整个等邻值闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)第 7 节式 (32)–(33) 已将原 $v_A=1$ 面的六次差厚度普通返还为 $1$。其单位身份具有
$1=J+(1-v_A)h_A$，其中 $J$ 属同一个原理想；所以 $1-v_A$ 是当前整个原商中的真单位，不是另一个同名变量图上的条件。

因此 (45) 的右边是原单位 $mP_A(v_A-1)$。原 $Z_A=0$ 普通返还 $1$，整个 $b=1$ 闭面排空。

交换 $B,C$，并用已付 $t$ 重新归一化 $G_{BD}$，上述来源逐式适用。故整个 $c=1$ 闭面也普通返还 $1$，最终得到

$$
\boxed{b-1,\ c-1\text{ 是整个原 AD 零分支商中的单位}.}
\tag{46}
$$

## 7. 新范围与继续保留的条件

本篇的新结论只支付唯一非邻点 $D$ 的两个活动邻居的单位权差 $b-1,c-1$。连同前稿已有半权差，此时 $\gamma(b),\gamma(c)$ 都已成为真单位。

一般 $b,c$ 的原三变量恢复仍须满足全部剩余节点、完整 $H$/最高多项式和原五个物理列的支撑条件。本篇没有把余二次模型当作实际物理解，也没有排除一般 AD 零图、另一个 AB 零轨道、完整 $K_4$ 图或普通不变子空间问题。

所有计算均是本文展示的有限原恒等式与普通理想组合。没有数学执行、旧门重放或冻结任务续算。

