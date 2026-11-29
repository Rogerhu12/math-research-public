# R150：整 AD 零面的原漂移单位与完整单参数二重恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明的完整原来源恢复；一般 AD 零面尚未排空。** 本篇保留零点恰邻 $A,B,C$、$m\ne0$、$G_{AD}=0$ 的同一个原物理分支。先由原 $A$ 节点与一个自含二节点矩身份，支付 $d_A-2F$ 为真单位。全部原 mean 的剩余关系随后准确分成两个因子，其中一个被该单位直接消去。整个原分支因此恢复到

$$
u^2=\frac{z(z^2-2)}{z+2},
\tag{1}
$$

及下文明确的同一组原权、边，而不是另外一个任意 Gram 模型。两种 $u$ 符号只交换 $B,C$ 标签及原归一化尺度。原 Euler、其余节点及完整物理最高式仍须保留。本篇没有执行数学程序。

## 1. 同一原商与前置来源

沿用[完整四均值恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-full-mean-recovery-and-equal-D-neighbor-weights-exclusion.md)：

$$
G=
\begin{pmatrix}
0&x&y&0\\
x&0&e&1\\
y&e&0&t\\
0&1&t&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{2}
$$

所有 $a,b,c,d,e,t,w=1-t$ 都已付为单位。设

$$
s=b+c,\quad z_0=s-\frac12,\quad
\rho=\frac{1-2d}{2}=a+z_0,\quad u=\frac e w,
$$

$$
p=b-\frac12,\quad q=c-\frac12,\quad
h=p+qt,\quad Z=p-qt,\quad
\mu=b+ct,\quad Q=\mu^2-\frac{b+ct^2}{2}.
\tag{3}
$$

前稿已支付

$$
s,\ s-1,\ p,\ q,\ h,\ Z,\ u,\ u-1,\ u+1,\ \mu,\ b-c,\ \rho
\quad\text{为真单位},
\tag{4}
$$

并有

$$
u=\frac hZ,\qquad
ax=\rho-cu,\quad ay=t(\rho+bu),\quad e=wu,
\tag{5}
$$

$$
d_A=\frac{\rho\mu-bcwu}{a},\quad
d_B=\frac12-ctu,\quad d_C=\frac t2+bu,\quad
d_D=\mu=2F.
\tag{6}
$$

这里 $d_i$ 是 $\mathsf D1$ 的分量，
$\mathsf D=G\operatorname{diag}(a,b,c,d)$，而 $d$ 单独表示第四权。

原 $D$ 三次为

$$
\mathscr P=\gamma(b)+3\beta(b)ct+3b\beta(c)t^2+\gamma(c)t^3=0,
\quad
\beta(r)=r(r-\tfrac12),\quad
\gamma(r)=r(r-\tfrac12)(r-1).
\tag{7}
$$

同一四均值恢复还保留

$$
M=h^2+2z_0t,\qquad
N=-z_0(t+2h)-2c^2tu^2+2cwup,
$$

$$
A=z_0Q+bc u^2(st-wZ),\quad K=A+bN,
$$

$$
\rho K=-bc u^2hZ,\qquad
\mathscr J=MK+hZA=0,
\tag{8}
$$

且 $K$ 为已付单位。以下不对新的坐标分母无来源取逆。

## 2. 二节点的准确矩恒等式

令 $\Lambda$ 是 $B,C$ 的原乘积矩泛函：

$$
(m_0(r),m_1(r),m_2(r),m_3(r))
=(1,r,\beta(r),\gamma(r)).
$$

取任意系数 $X,Y,\alpha,\beta_0$，定义

$$
V_0=XX_B+YX_C,\qquad
\mathcal Z=X_BX_C+\alpha X_B+\beta_0X_C,
$$

$$
\ell=bX+cY,\quad \ell_2=bX^2+cY^2,\quad
L_0=X+Y,\quad R_0=XY,
$$

$$
T_0=-\ell^2+L_0\ell-\frac{\ell_2+R_0}{2}.
\tag{9}
$$

有未取商的普通身份

$$
\boxed{
\Lambda(V_0^2\mathcal Z)
=T_0\Lambda(\mathcal Z)
+(2\ell-L_0)\Lambda(V_0\mathcal Z).
}
\tag{10}
$$

为核对全部系数，置
$s_j=b\alpha X^j+c\beta_0Y^j$，$j=0,1,2$，则
$s_2=L_0s_1-R_0s_0$。直接原矩展开给

$$
\Lambda\mathcal Z=bc+s_0,
$$

$$
\Lambda(V_0\mathcal Z)
=(bc+s_0)\ell-\frac{bcL_0+s_1}{2},
$$

$$
\begin{aligned}
\Lambda(V_0^2\mathcal Z)
={}&bc\left[\ell^2-\ell L_0+\frac{L_0^2-\ell_2-R_0}{2}\right]\\
&+s_0(\ell^2-\ell_2/2)-\ell s_1+s_2/2.
\end{aligned}
$$

代入 $s_2=L_0s_1-R_0s_0$ 即为 (10)。本处每个节点次数至多三，完全使用原矩；不需要 $X-Y$ 可逆，也没有外推更高矩。

## 3. 原 A 节点直接支付 d_A-2F

在原 (2) 中取

$$
X=\frac xe,\quad Y=\frac ye,\quad
V_0=XX_B+YX_C,\quad L=X_B+tX_C,
$$

$$
\mathcal Z=X_BX_C+(a-\tfrac12)V_0+\frac d e L.
\tag{11}
$$

完整活动二次式恰为

$$
E=e(X_AV_0+X_BX_C)+X_DL.
$$

于是 $\ell=d_A/e$。原标量
$F=a d_A+bc e+d\mu=\mu/2$ 给

$$
\boxed{\Lambda\mathcal Z=\frac{\mu-d_A}{2e}.}
\tag{12}
$$

原矩递推的同源身份
$\Lambda(X_A L_AE)=aE_A/4$，其中 $L_A=eV_0$，
还给

$$
\boxed{\Lambda(V_0\mathcal Z)=\frac{E_A}{4e^2}.}
\tag{13}
$$

原节点二次、三次式仍为

$$
N(W)=\frac12\tau((d-F1)W^2)
-(\tau W)\tau(dW)+F(\tau W)^2
+\frac14\tau(W\mathsf DW),
$$

$$
P(W)=\frac12[\tau W^3-3(\tau W)(\tau W^2)+2(\tau W)^3].
$$

记 $N_A=N(G_A),P_A=P(G_A)$。直接取对 $A,D$ 的原矩，

$$
\frac{N_A-P_A/2}{e^3}=\Lambda(V_0^2\mathcal Z).
$$

所以 (10)–(13) 给完整普通来源

$$
\boxed{
N_A-\frac{P_A}{2}
=-\frac{e^2T_0}{2}(d_A-\mu)
+\frac e4(2\ell-L_0)E_A.
}
\tag{14}
$$

原 $H_A,\mathcal C_A$ 给
$H_A=N_A+mU_A^2=0$、
$\mathcal C_A=P_A+U_A^3=0$。因此

$$
Z_A:=U_AH_A-m\mathcal C_A=U_AN_A-mP_A.
$$

由 (14)，

$$
\begin{aligned}
mP_A(v_A-1)
={}&Z_A+\frac{U_Ae^2T_0}{2}(d_A-\mu)\\
&-\frac{U_Ae}{4}(2\ell-L_0)E_A,
\qquad v_A=\frac{U_A}{2m}.
\end{aligned}
\tag{15}
$$

$P_A=-U_A^3$ 为真单位。
[整个三邻等邻值闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)第 7 节式 (32)–(33) 已支付 $v_A-1$ 为整个原商的普通单位，包含原六次差厚度。因此 (15) 的左侧为真单位，右边除 $(d_A-\mu)T_0$ 外均有原零标签，故

$$
\boxed{d_A-\mu=d_A-2F,\quad T_0\quad\text{都是真单位}.}
\tag{16}
$$

这一步不依赖新的 Euler 因子、任何特殊权面或未知位值除法。

## 4. 真实二变量坐标及原三次的精确返回

定义

$$
V=\frac{1+t}{1-t},\quad H=\frac{2h}{1-t},\quad
T=H+V=\frac{2\mu}{1-t},
$$

$$
z=uT,\qquad v=uV,\qquad \eta=u^2.
\tag{17}
$$

由旧单位可先支付

$$
u,\ z,\ z-v,\ v^2-\eta,\ \eta-1.
\tag{18}
$$

例如 $z-v=uH$，
$v^2-\eta=4u^2t/(1-t)^2$。此时不预先反演 $v,z+2,z-1$。

原 (7) 的准确普通身份为

$$
\mathscr P=\frac{H}{2u(V+1)^3}
[2uT^2-(uV+3)T+2(V-u)].
$$

所有前因子已付，所以它等价于

$$
2uT^2-(uV+3)T+2(V-u)=0.
$$

即

$$
\boxed{2\eta=2z^2-3z+(2-z)v.}
\tag{19}
$$

在 (19) 中，

$$
\boxed{\eta-1=\frac{(z-2)(2z+1-v)}2.}
\tag{20}
$$

因此 $z-2$、$2z+1-v$ 都由 (18) 成为真单位。

原权的和、差准确为

$$
s-1=\frac{(z-v)(v-1)}{v^2-\eta},
$$

$$
s=\frac{z(3v+1-2z)}{2(v^2-\eta)},\qquad
u(b-c)=\frac{(z-v)(v-\eta)}{v^2-\eta}.
\tag{21}
$$

原 $bc$ 还满足

$$
\boxed{
bc=\frac{z^2(v-1)(2z+1-v)}
         {16\eta(v^2-\eta)}.
}
\tag{22}
$$

这些式均由 (3)、$h=uZ$、(17) 和原 (19) 直接展开；(22) 也可由 $4bc=s^2-(b-c)^2$ 核对。其分母只包含 (18) 和数值常数。

## 5. 完整 J 的两因子与原漂移付款

现将原 (8) 的 $\mathscr J$ 返回 (17)。为显示没有丢掉均值交叉项，先在 $H,u,V$ 中置

$$
\Delta_1=(uV-3)T+4V,
$$

$$
\mathcal L=(u^2+3)H+(u^2+1)V+2u
=uT(2T+u-V),
$$

其中后一等号使用原 (19)。若
$Q_0=(2H+u+V)/(2u)$，则

$$
(V+1)^2K
=H[-z_0Q_0+bc(uV-u^2+2)].
$$

用这个同源 $K$ 及 (8)，清除已付单位后，$\mathscr J=0$ 精确成为

$$
\begin{aligned}
0={}&(u^2-1)V[(uV-3)T+4V]\\
&+(2T+u-V)[(3uV-1)T-4uV^2].
\end{aligned}
\tag{23}
$$

若将 (23) 左侧记为 $J_{\mathrm{low}}$，原余式的准确比例是

$$
\mathscr J=
-\frac{H(u^2-1)T}
 {16u^3(V^2-1)(V+1)^4}\,J_{\mathrm{low}}
\quad\pmod{(\mathscr P)}.
$$

其中每个被消去因子都由 (4)、(17)–(18) 支付；没有对新的均值系数取逆。

将 (17) 代入并乘以单位 $u^2$，再用 (19)–(20)，
式 (23) 的左侧准确等于

$$
\frac{2z+1-v}{2}
\left[(z-4)(z+2)v^2+6zv-z^2\right].
$$

$2z+1-v$ 已在 (20) 支付，所以整个原商有

$$
\boxed{\bigl[(z-4)v+z\bigr]\bigl[(z+2)v-z\bigr]=0.}
\tag{24}
$$

保留的是完整乘积，不先取约化点或拆一个未知分量。

另一方面，由 (5)–(6)，

$$
d_A-\mu=\frac{\mu}{a}
\left(z_0-\frac{2bc\eta}{z}\right).
$$

(19)、(21)–(22) 给显示的普通因式

$$
\boxed{
z_0-\frac{2bc\eta}{z}
=\frac{[(z-4)v+z](v-2z-1)}
       {8(v^2-\eta)}.
}
\tag{25}
$$

$\mu,a,v^2-\eta$ 都是旧单位，$v-2z-1$ 由 (20) 为真单位，而 $d_A-\mu$ 已由原节点 (15) 支付为单位。因此

$$
(z-4)v+z\quad\text{是真单位}.
$$

于是完整 (24) 直接普通返还

$$
\boxed{(z+2)v=z.}
\tag{26}
$$

没有将两因子仅作点集覆盖，也不需要把它们宣布互素后再拼接；原节点已经给其中一因子的实际逆。

## 6. 整 AD 零面的明确单参数二重恢复

由 (18)、(26)，$z+2$、$v$ 都是真单位，且

$$
v=\frac z{z+2},\qquad
\eta=u^2=\frac{z(z^2-2)}{z+2}.
\tag{27}
$$

置

$$
A_0=z^2-2,\qquad L_1=z^2+z-4.
$$

从 (27)、(18) 及 (21) 逐项得到

$$
A_0,\ z+1,\ L_1,\ z-1
\quad\text{都是真单位}.
\tag{28}
$$

这里具体身份为

$$
v^2-\eta=-\frac{z(z+1)L_1}{(z+2)^2},\qquad
s=\frac{(z-1)(z+2)}{L_1}.
$$

原权和、差、积完整为

$$
\boxed{
b+c=\frac{(z-1)(z+2)}{L_1},\qquad
u(b-c)=\frac{z(z^2-3)}{L_1},\qquad
bc=\frac{(z+1)(z+2)}{4A_0L_1}.
}
\tag{29}
$$

特别 $z^2-3$ 由旧 $b-c$ 单位支付。

同一个 (8) 的 $\rho K$ 来源和 (23) 给
$d\,u\Delta_1=-2\rho(\eta-1)$。在 (26) 中，
$u\Delta_1=-2z(z+1)/(z+2)$。结合 $\rho+d=1/2$，准确恢复

$$
\boxed{
\rho=\frac z{2A_0},\qquad
d=\frac{(z-2)(z+1)}{2A_0},\qquad
a=-\frac{z(z-1)^2(z+2)}{2A_0L_1}.
}
\tag{30}
$$

因此原 $b,c$ 分别为

$$
\boxed{
b=\frac12\left[
\frac{(z-1)(z+2)}{L_1}
+\frac{z(z^2-3)}{uL_1}
\right],\qquad
c=\frac12\left[
\frac{(z-1)(z+2)}{L_1}
-\frac{z(z^2-3)}{uL_1}
\right].
}
\tag{31}
$$

同一原边仍由 (5) 返回：

$$
\boxed{
t=\frac{v-u}{v+u},\qquad
e=\frac{2\eta}{v+u},\qquad
x=\frac{\rho-cu}{a},\qquad
y=t\frac{\rho+bu}{a},\qquad
\mu=\frac z{v+u}.
}
\tag{32}
$$

$v+u,v-u$ 都由 $v^2-\eta$ 的单位性支付。没有把 $u$ 当作一个任意选择的复平方根；(27) 是原有理坐标的准确首一二次关系。

由 (29)–(30) 还得到两个此前未在全图支付的单位：

$$
\boxed{
s-\frac12=\frac{z(z+1)}{2L_1},\qquad
t+1=\frac{2v}{v+u}.
}
\tag{33}
$$

两者均在整个 AD 零商中可逆。

作为同一源的检查，置 $X=x/e,Y=y/e$，有

$$
u(X-Y)=-\frac{z(z^2-3)}{(z-1)(z+2)},
$$

$$
X+Y=\frac{z^4-z^3-3z^2+z+4}{z(z-1)A_0},
\qquad
bX+cY=\frac1{z(z-1)A_0}.
\tag{34}
$$

所以

$$
\boxed{
\frac{d_A}{\mu}=\frac{2}{z(z-1)(z+2)},\qquad
d_A-\mu=-\mu\,\frac{(z+1)A_0}{z(z-1)(z+2)}.
}
\tag{35}
$$

式 (35) 与第 3 节实际支付的漂移单位完全一致，没有将四个 $d_i$ 都改成 $2F$。

## 7. 原标签、交换及未付范围

本篇前向只使用原 (7)、完整四 mean 的同源恢复，以及原 $A$ 节点 $H_A,\mathcal C_A$ 和既刊完整 $v_A=1$ 面排除。新的表示 (27)–(32) 是整个原 AD 零图的必要恢复，不是只在新开的参数图上所得。

若仅从满足 (27) 的参数反向代入，必须保留原各单位及所有剩余方程。此前的四均值反向身份可用于返回其明确处理的 mean 和 D 来源，但本篇不声称任意参数已经满足原 Euler、其它 H/最高节点或五列实际物理位置。

在 (27)–(32) 中把 $u$ 改成 $-u$，恰交换 $b,c$，并把 $t$ 改成 $1/t$、将整 Gram 按旧单位 $t$ 重新归一化。因此原 Euler 的同一尺度商 $\Lambda(E_{ABC}^3)/e^3$ 对这个交换不变。这给下一原来源一个真实单参数入口；本篇没有执行该 Euler 返回，也不因它仅依赖 $z$ 就宣称其为非零常数或整个图为空。

若同时使用[单位邻权排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-unit-neighbor-weight-ordinary-node-exclusion.md)，则

$$
(b-1)(c-1)=-\frac{7z^2-3z-18}{4A_0L_1}
$$

进一步支付 $7z^2-3z-18$。这是已有完整闭面证明的直接回代，不是本篇对该因子的先行饱和。

普通 ISP、完整 K4 图和一般剩余 AD/AB 图的物理来源仍未完成。全部身份为纸面普通代数证明，没有数学执行、旧目标复跑或冻结预算续算。

