# unit211 精确二重 ruling：完整原两二次返回、六个低次极式与真实三头单位覆盖

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；零数学程序执行。** 本篇把已成的全 $P/N$ 二重模型继续化为显示的六个低次标量，并从同一原 Frobenius cubic 给一个真正三头单位理想。它不反演任何单头，不假设三个半权面在当前“单位点在曲线上”范围内已排除，也不重算任何有限目标。

## 1. 完整原来源与当前模型

沿用：

- [同根三次与完整原 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6；
- [原 normal 极式消失、六次头与三阶接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，原 blob b70bc071de2edb69b94e408d423223bdc54e8c37；
- [第二原中心与固定 K 位置恢复](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，原 blob c43abc1d8415df4ab1ca01ef0589f3000767de85。

同一个适配 $R=\infty$ 的原模型为
$$
q=(XF,YF,XY^2H,Y^3H),\qquad
\mathcal U=YV,\qquad V=\tau F+HL.
\tag{1}
$$
$F,H,L$ 次数为 $4,2,2$，$F(R),H(R),L(R),m,\tau$ 都为已付单位。令
$$
L=l_2X^2+l_1XY+l_0Y^2,\qquad
B=b_2X^2+b_1XY+b_0Y^2,
$$
$$
A=a_2X^2+a_1XY+a_0Y^2,\qquad M=m\tau.
$$
原 $P,N$ 分组为
$$
P(q)=\pi Y^3F^3+F^2HY^4(p_{11}X+p_{10}Y)
+FH^2Y^5P_2+H^3Y^6P_3,
$$
$$
N(q)=Y^2[\beta F^2+FH A+Y^2H^2B],
\tag{2}
$$
其中
$$
P_2=p_{22}X^2+p_{21}XY+p_{20}Y^2,\quad
P_3=p_{33}X^3+p_{32}X^2Y+p_{31}XY^2+p_{30}Y^3.
$$
这些齐次式的次数均分别为十五与十；它们与前篇 $Y=1$ 的完整普通分组相同。

已成原返回给
$$
\pi=-\tau^3,\quad\beta=-m\tau^2,\quad
Q_\zeta=\zeta^2+\zeta+1=0,
$$
$$
\chi H=A+2m\tau L,\qquad
\chi F=-Y^2B-mL^2,
\tag{3}
$$
其中 $\chi,l_2,a_2$ 也是真原单位。特别
$$
a_2=\zeta^2m\tau l_2,\qquad
p_{11}=0,
$$
$$
a_2p_{10}+m\tau^2(2\zeta+1)p_{22}+3\tau^3b_2=0,
$$
$$
L=\frac{\zeta A}{m\tau}
+\frac{\tau(2\zeta+1)b_2-mp_{22}}{a_2}Y^2.
\tag{4}
$$
(3)–(4) 的所有原误差均已在引用篇显示；这里不将它们当作未经支付的新约束。

## 2. 四个真实 quartic 坐标与两个二次式

引入四个坐标符号
$$
x=F,\qquad y=X^2H,\qquad z=XYH,\qquad w=Y^2H.
\tag{5}
$$
它们都是原投影的四次截面，不能与原参数 $X,Y$ 混淆。令
$$
\mathcal L=l_2y+l_1z+l_0w,\qquad V=\tau x+\mathcal L.
$$
其字面 cone 二次式为
$$
\boxed{Q_0=yw-z^2.}
\tag{6}
$$
原完整第二梯度除去参数 $Y^2$ 后，给真实二次式
$$
\boxed{
Q_N=x(A_2y+A_1z+A_0w)
+m\mathcal L^2+b_2z^2+b_1zw+b_0w^2,
}
\tag{7}
$$
其中 $A_i=a_i+2m\tau l_i$。准确地，
$$
N(q)+m\mathcal U^2=Y^2Q_N(F,X^2H,XYH,Y^2H).
$$
所以 $Q_N$ 由全部原第二梯度返回，$Q_0$ 是实际截面的字面恒等式。二者不是自由 quadric。

记
$$
u=2\zeta+1,\quad
\delta=\frac{\tau(\zeta+2)}m,\quad
D=\tau u b_2-mp_{22},\quad
a_*=\frac{b_2}{ml_2},\quad t_*=l_0-a_*.
\tag{8}
$$
$D,a_*,t_*$ 均不取逆。由 (4)，在整个相位代数中
$$
A_2=(1-\zeta)m\tau l_2,\qquad
A_1=(1-\zeta)m\tau l_1,
$$
$$
A_0=(1-\zeta)m\tau l_0-D/l_2,
$$
$$
p_{10}=\frac{m\delta p_{22}}{l_2}-3\zeta\tau^2a_*.
\tag{9}
$$
这些只用旧 $m,l_2$ 和已付 phase；不同参数头为零都保留。

## 3. 原 cubic 的显示两二次分解

令原 ternary cubic
$$
\begin{aligned}
P^\flat(x,z,w)={}&-\tau^3x^3+p_{10}x^2w\\
&+x(p_{22}z^2+p_{21}zw+p_{20}w^2)\\
&+p_{33}z^3+p_{32}z^2w+p_{31}zw^2+p_{30}w^3.
\end{aligned}
\tag{10}
$$
这是原 $P$ 在单位方向商空间中的同一 cubic；原单位方向平移不变性正是它不含 $y$ 的来源。设
$$
S=P^\flat(x,z,w)+V^3.
\tag{11}
$$
则原完整最高梯度是
$$
P(q)+\mathcal U^3
=Y^3S(F,X^2H,XYH,Y^2H).
$$

定义两个实际线性式
$$
\boxed{
\Lambda=\delta x+\frac{\mathcal L-a_*w}{m}
=\frac{V-\zeta^2\tau x-a_*w}{m},
}
\tag{12}
$$
$$
\boxed{
\begin{aligned}
\Psi={}&(\delta b_2-p_{22})x+\frac{b_2l_2}{m}y\\
&+\frac{2b_2l_1-b_1l_2}{m}z
+\frac{2b_2l_0-b_0l_2}{m}w.
\end{aligned}
}
\tag{13}
$$
(12) 的两个表达式模 $Q_\zeta$ 相等；差式是 $Q_\zeta$ 的已知普通倍数。

直接按二十个三次单项式分组，得到
$$
\boxed{
S-\Lambda Q_N-\Psi Q_0
=C_1xzw+C_2xw^2+C_3z^3+C_4z^2w+C_5zw^2+C_6w^3,
}
\tag{14}
$$
其中
$$
\boxed{
C_1=p_{21}-\delta b_1+
\frac{l_1}{l_2}(\delta b_2-p_{22}),
}
$$
$$
\boxed{
C_2=p_{20}-\delta b_0+
\frac{l_0}{l_2}(\delta b_2-p_{22})
-\frac{a_*D}{ml_2},
}
$$
$$
\boxed{
C_3=p_{33}+\frac{b_2l_1-b_1l_2}{m},
}
$$
$$
\boxed{
C_4=p_{32}+a_*l_1^2+
\frac{b_2l_0+b_2a_*-b_1l_1-b_0l_2}{m},
}
$$
$$
\boxed{
C_5=p_{31}+2a_*l_1l_0-
\frac{b_0l_1+b_1t_*}{m},
}
$$
$$
\boxed{
C_6=p_{30}+a_*l_0^2-\frac{b_0t_*}{m}.
}
\tag{15}
$$

例如 $x^2$ 的三个系数由
$P_1+3\tau^2L=\delta(A+2m\tau L)$ 精确消掉；
$y^3,y^2z,y^2w,yz^2,yzw,yw^2$ 的六系数依次固定 (12)–(13) 的显示值。$xz^2$ 由 $\Psi$ 的 $x$ 系数消去，余下正是 (15) 的六种单项式。

(14) 是在已保 (3)–(4) 的整个原商中的多项式恒等式。若在未取商普通环中使用，只须把 (9) 的每次线性代入以差商返回，再保 $Q_\zeta$ 倍数；其原源均为前篇已显示的 $E_F,E_H,p_{11},\mathcal E$ 与 phase。没有未付分母或隐含单头 inverse。

## 4. 六个标量各自都有完整原返回

把 (5) 的真实截面代入 (14)。左端由原完整 $P/N$ 为零。右端字面为
$$
Y^3H^2\left[
F(C_1X+C_2Y)
+H(C_3X^3+C_4X^2Y+C_5XY^2+C_6Y^3)
\right].
\tag{16}
$$
$Y$ 只是参数线性式，$H$ 的最高系数为单位。逐次普通多项式除法因此给方括号为零，而不是反演 $H$ 的值。

在整个二次代数 $\mathscr R[X/Y]/(H)$ 上，$F$ 已由真实无基点来源付单位。所以 (16) 先普通返回
$$
C_1X+C_2Y=0,
$$
因为这个余式次数仅为一。再普通除去 $H$，得到其余四系数。因此
$$
\boxed{C_1=C_2=C_3=C_4=C_5=C_6=0.}
\tag{17}
$$
所有根和 $H$ 的二重厚度都在同一次二次余式中保留。

逆向同样准确：保原第二梯度及 (3)–(4) 后，(17) 使 (14) 成为 $S=\Lambda Q_N+\Psi Q_0$，代回 (5) 就得到全部原最高梯度。所以六式是前篇剩余完整最高梯度的精确低次替代，不是只取其中若干必要值。

特别地，$p_{21},p_{20},p_{33},p_{32},p_{31},p_{30}$ 均由 (15) 线性恢复，未除它们或任何新系数。

## 5. 一个实际平面限制与 primitive 三头

在 (12) 的线性平面 $\Lambda=0$ 上，
$$
V=\zeta^2\tau x+a_*w,
$$
并可用旧 $l_2$ 精确恢复
$$
y=\frac{(\zeta^2-1)\tau x-l_1z+(a_*-l_0)w}{l_2}.
\tag{18}
$$
令
$$
c_*=\frac{b_2a_*+b_2l_0-b_0l_2}{m},
$$
$$
\ell=-p_{22}x-p_{33}z+c_*w,
$$
$$
Q_{\rm pl}=
\frac{(\zeta^2-1)\tau}{l_2}xw
-z^2-\frac{l_1}{l_2}zw+
\frac{a_*-l_0}{l_2}w^2.
\tag{19}
$$
由 (13)、$C_3=0$，$\Psi$ 在 (18) 上精确为 $\ell$；$Q_0$ 精确为 $Q_{\rm pl}$。所以完整原身份给
$$
\boxed{
P^\flat(x,z,w)+(\zeta^2\tau x+a_*w)^3
=\ell\,Q_{\rm pl}.
}
\tag{20}
$$
这是一个显示的普通多项式分解，所有参数仍在同一原环中。

下面用原 Frobenius cubic 证明
$$
\boxed{(p_{22},p_{33},c_*)=(1).}
\tag{21}
$$
它只给三个头共同为单位，绝不付其中任一个为全局单位。

## 6. 原 cubic 不可能是一个 cube 的普通常数证书

回到原 Frobenius 代数
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
$$
$$
\tau_{\rm tr}(x)=a_{\rm tr}x_0+x_1+bx_B+cx_C,\qquad
a_{\rm tr}=1-b-c,\qquad bc\text{ 为旧单位}.
$$
这里用 $\tau_{\rm tr}$ 明确区分残余常数 $\tau$。在中心化子空间
$\tau_{\rm tr}(x)=0$，原 cubic 为
$$
2P=-2a_{\rm tr}x_0^3-3bx_0^2x_B-3cx_0^2x_C+bx_B^3+cx_C^3.
\tag{22}
$$
这是实际原迹直接展开，不施任何半权排除。

取任意线性式 $L=r_0x_0+r_Bx_B+r_Cx_C$，并令
$R=P+L^3$。把 $x_0=0$ 后的四个系数记为
$$
R_B=r_B^3+b/2,\quad R_C=r_C^3+c/2,\quad
R_{BBC}=3r_B^2r_C,\quad R_{BCC}=3r_Br_C^2.
$$
有完全显示的普通恒等式
$$
\boxed{
\frac{bc}{4}
=R_BR_C-R_Br_C^3-R_Cr_B^3+
\frac{R_{BBC}R_{BCC}}9.
}
\tag{23}
$$
因此任意 $P+L^3$ 的全部系数共同生成单位理想；无需假设 $P$ 光滑，更没有反演 $r_B,r_C$。

当前 $P^\flat$ 是把原单位方向取商后，经同一个可逆三坐标变换得到的原 $P$。把 (20) 的线性 cube 也通过该变换送回，便可直接对其应用 (23)。可逆坐标变换只通过实际系数矩阵与其伴随返回系数理想，使用的行列式是原可逆坐标图的单位。

但 (20) 左端的每个系数都属于 $\ell$ 的三个系数生成的理想。因此 (23) 以 $bc/4$ 为已付单位，完整返回 (21)。这不是仅排三个头在 reduced 几何点上同时零；普通乘子已经由 (20)、(23) 和线性系数运输给出。

## 7. 新覆盖的准确范围

由 (21)，原图被三个开图
$$
D(p_{22})\ \cup\ D(p_{33})\ \cup\ D(c_*)
$$
完整覆盖。在任何一个图可使用相应头的 ordinary inverse，另外两头的零面仍保留。没有按新判别式或 norm 选根。

(12) 的 $V$ 系数是旧单位 $1/m$，而 (21) 使其平面上的 $\ell$ primitive。因此 $\Lambda=\Psi=0$ 给一个真实线性子空间；(14)、(17) 将它包含在同一个原 $P^\flat+V^3$ 中。这个陈述不需要假设该 cubic surface 光滑。若另外进入原 plane cubic 光滑图，(20) 才可解释为相应三次切触直线；本篇不把这个几何解释外推到半权或其它退化面。

所有六式与三头覆盖都仍须回填固定 $K$ 的同一位置、两个实际中心、真实 quartic pencil、原权重和活动 mean。它们没有排空全 e2 图，也没有代替实际物理实现条件。

## 8. 厚度、无穷远与后继边界

推导始终在整个相位二次代数和整个 $H$ 二次代数中进行。$H$ 的判别式没有取逆，三头之间也没有作非平坦互斥分解。

适配 $R=\infty$ 的式 (1) 是原齐次列；原参数中任意有限或无穷远 marked 点均通过同一合法二元变换运输。原 $P/N$、固定 $K$ 和全部尺度一起变换，不能只保参数式而另选自由 cubic。

原 mean 仍仅用于实际活动点与真实 first germ。全文没有施加外部 $R$ 的 mean，也没有从 $E(q(R))$ 的一个非零值造矛盾。

本篇新增的是全部最高梯度的六个显示低式、两原二次的精确组合，以及实际原 cubic 给出的三头普通单位覆盖。没有运行旧三次、五次、二十列、Hcal、K16 或新矩阵；任何新的数学首次源仍须另行固定完整输入和预算。
