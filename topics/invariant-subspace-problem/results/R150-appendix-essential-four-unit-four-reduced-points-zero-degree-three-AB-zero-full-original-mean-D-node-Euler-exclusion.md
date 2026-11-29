# R150：三邻非零矩 AB 零面的完整原均值、D 节点与 Euler 排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明的整个原闭面排除；纯普通代数，没有数学程序执行。** 在 essential-four、四约化单位活动点、零点恰邻 $A,B,C$、$m\ne0$ 的完整原分支中，

$$
\boxed{I+(G_{AB})=(1).}
\tag{1}
$$

证明使用同一个原活动 Gram 的四 mean、原 $D$ 三条普通矩偏导及原六次 Euler。所有新取逆的头先在完整零面给普通返回，保留非约化厚度。最终终端不反演 $5r+3$，而是显示返回旧单位 $9r^2cq^2$。没有借另一 AD 零轨道的权/边恢复，也没有执行或重放任何有限程序。

## 1. 原图与已付完整来源

沿用[一般 AB 零图均值与等边面恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AB-zero-general-mean-equal-edge-exclusion-and-two-column-source.md)：

$$
G=\begin{pmatrix}
0&0&x&1\\
0&0&y&t\\
x&y&0&s\\
1&t&s&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{2}
$$

$a,b,c,d,x,y,s,t$ 为已付原单位。前置的整个共同邻点半权、单位权面及整个 $t=1$ 面排除已经支付

$$
q=2c-1,\quad r=c-1,\quad R=1-2d,\quad t-1
\quad\text{为真单位}.
\tag{3}
$$

这些来自原完整零面，而不是本篇新开的泛型图。

记

$$
n=a+b=1-c-d,\quad \kappa=n-\frac12,\quad A=n-1,
$$

$$
S=X_A+X_B,\quad V=X_A+tX_B,\quad W=xX_A+yX_B.
$$

原乘积矩 $\Lambda$ 的前三阶是 $r,\beta(r),\gamma(r)$，
$\beta(r)=r(r-\tfrac12)$、$\gamma(r)=r(r-\tfrac12)(r-1)$。置

$$
\mu=\Lambda V,\quad Q=\Lambda V^2,\quad P=\Lambda V^3,\quad
M=\Lambda W,\quad H=\Lambda(VW),\quad Q_W=\Lambda W^2.
\tag{4}
$$

以下 $P$ 仅表示这一个真实二节点三次矩，不与原全理想记号混淆。

原四 mean 有完整普通误差来源

$$
\mathcal H=2cH-R(Q+cs\mu),\qquad
\mathcal M=qM-R\mu-\frac{Rq}{2}s,
$$

$$
\mathcal W=Q_W+\frac{dR}{cq}Q+\frac{2dR}{q}s\mu
+\frac{dR}{2}s^2.
\tag{5}
$$

若 $Q_2=\Lambda(\mathcal E^2)$、
$\mathcal E=X_CW+X_D(V+sX_C)$，前稿准确给

$$
8Q_2=aE_A+bE_B+cE_C+dE_D,
$$

$$
\mathcal H=\frac2d(Q_2-cE_C/4),\quad
\mathcal M=\frac{E_D-2\mathcal H}{2cs},\quad
\mathcal W=\frac{E_C-(2d/c)\mathcal H-4ds\mathcal M}{2q}.
\tag{6}
$$

故下列恢复只有已付分母：

$$
H=\frac R{2c}(Q+cs\mu),\quad
M=R\left(\frac\mu q+\frac s2\right),\quad
Q_W=-\frac{dR}{cq}Q-\frac{2dR}{q}s\mu-\frac{dR}{2}s^2.
\tag{7}
$$

原 $D$ 的三个来源仍为

$$
D_3=P+3csQ+\frac{3cq}{2}s^2\mu+\frac{cqr}{2}s^3,
\tag{8}
$$

$$
T_2=\Lambda(V^2W)+qsH+\frac{qr}{2}s^2M,
\quad
T_1=\Lambda(VW^2)+rsQ_W.
\tag{9}
$$

这里 $T_2=\mathcal D_2/c$、$T_1=\mathcal D_1/\beta(c)$，除去的因子已由 (3) 支付。完整五点原势在零点普通矩 $(0,0,1)$ 下满足
$Q_{\rm node}=\Lambda_{\rm act}(\mathcal E^3)+P(U)$。
这里 $P(U)=\mathcal C_w$ 是原零点的三次节点来源，所以本篇使用的
$\Lambda_{\rm act}(\mathcal E^3)=Q_{\rm node}-\mathcal C_w$
是原六次 Euler 与原 $\mathcal C_w$ 的普通差。零点第三矩没有被删除。

同一个活动 Euler 差的完整展开为

$$
\Lambda(\mathcal E^3)
=\gamma(c)\Lambda W^3
+3d\mathcal D_1+3\beta(d)\mathcal D_2+\gamma(d)D_3.
\tag{10}
$$

因 $\gamma(c)$ 已为真单位，故原来源给

$$
\Lambda W^3=0.
\tag{11}
$$

每一次使用 (7)–(11) 都在同一原商中；完整物理方程只会加强这些必要来源。

## 2. 实际两列中的 k、ell 全厚度单位

由已付 $t-1$，准确令

$$
k=\frac{y-x}{t-1},\qquad
\ell=\frac{tx-y}{t-1},\qquad
W=kV+\ell S,\quad x=k+\ell,\quad y=kt+\ell.
\tag{12}
$$

先证明 $k$ 为单位。在整个 $k=0$ 面中，$\ell=x$ 为旧单位，$W=\ell S$，故

$$
M=\ell n,\quad H=\ell\kappa\mu,\quad
Q_W=\ell^2n\kappa,\quad
\Lambda W^3=\ell^3n\kappa(n-1).
\tag{13}
$$

原 (11) 给 $n\kappa(n-1)=0$。以下逐一处理三个完整零面。

- 若 $n=0$，则 $M=Q_W=0$。原 (7) 依次给
  $\mu=-qs/2$、$Q=cqs^2/2$、$H=0$。
  但 $H=-\ell\mu/2$，故 $\mu=0$，与 $q,s$ 单位矛盾。
- 若 $\kappa=0$，则 $n=1/2$、$Q_W=H=0$、$M=\ell/2$ 为单位。
  原 (7) 给 $Q=-cs\mu$、$\mu=-qs/2$，随即又给 $M=0$，矛盾。
- 若 $n=1$，原下降阶乘矩给
  $\Lambda(VW^2)=\ell^2(n-1)\kappa\mu=0$，所以
  $T_1=rs\ell^2/2$ 是已付单位，矛盾。

每条是完整原零面中的普通单位返回。三个因子相差非零有理常数；等价地，它们各自在原 $k=0$ 商中成为单位，却又乘为零。因此整个 $k=0$ 面为空，$k$ 在原商中为真单位。

再看整个 $\ell=0$ 面。此时 $k=x$ 为旧单位，$W=kV$。原 (11) 给 $P=0$，原 $T_1=0$ 给 $Q=0$，再原 $T_2=0$ 给 $\mu=0$。然而 $M=k\mu=0$ 与原 (7) 的 $M=Rs/2$ 矛盾。因此

$$
\boxed{k,\ell,\quad y-x=k(t-1)\quad\text{都是真单位}.}
\tag{14}
$$

没有从点集非零直接推逆；上述完整闭面返回就是每个逆的普通来源。

## 3. Q_W 的完整零面返回

定义已付单位

$$
\lambda=\ell/k,\quad W'=W/k=V+\lambda S,\quad
M'=\Lambda W'=M/k,\quad Q'=\Lambda W'^2=Q_W/k^2.
\tag{15}
$$

此时 $\Lambda W'^3=0$。

为支付 $Q_W$，先取其整个零面。原两点矩给未取商恒等式

$$
\boxed{by(y-x)=M(2M-x)-2Q_W.}
\tag{16}
$$

左侧由 (14) 为真单位，所以在该面上 $M$，从而 $M'$，均为单位。

由 $Q'=0$ 与下降阶乘关系，

$$
H=-\lambda\kappa M.
$$

另一方面，将 $Q_W=0$ 代入完整 (7)，先得
$Q=-2cs\mu-cqs^2/2$，再得

$$
H=-\frac{qs}{2}M.
$$

消去已付 $M$，故

$$
\lambda\kappa=\frac{qs}{2}.
\tag{17}
$$

由于 $V=W'-\lambda S$，原 (9) 还给

$$
\frac{T_2}{k}
=M'\left[\lambda^2A\kappa-qs\lambda\kappa
+\frac{qr}{2}s^2\right].
$$

用 (17)，其右侧是
$M'qs[\lambda A-cs]/2$，全前因子已付，故

$$
\lambda A=cs.
$$

但 $\kappa=A+1/2$，两式相减迫 $\lambda=-s$，继而
$A=-c$、$n=1-c$、$d=0$，与旧 $d$ 单位矛盾。这排除整个 $Q_W=0$ 面，证明

$$
\boxed{Q_W,\quad Q'\quad\text{为真单位}.}
\tag{18}
$$

本节没有把 $M$ 在该闭面内的付款误作一般结论；下一节才给一般 $M$ 的来源。

## 4. 原 T1、T2 准确付出共同权和与真实二次矩

原下降阶乘关系
$\Lambda(SZ)=(n-\deg Z/2)\Lambda Z$
给

$$
\frac{T_1}{k^2}
=\Lambda W'^3+(rs-\lambda A)Q'.
$$

用 (11)、(18)，得到整个原商的准确关系

$$
\lambda A=rs.
$$

故 $A$ 为真单位。记

$$
B=c+d=-A.
$$

那么

$$
\boxed{B\in A_{\rm orig}^{\times},\qquad
\lambda=-\frac{rs}{B}.}
\tag{19}
$$

这里 $A_{\rm orig}$ 仅表示原局部化系数环，避免与刚才标量 $A=n-1$ 混淆。

同样，由 $V=W'-\lambda S$，

$$
\frac{T_2}{k}
=(-2\lambda A+qs)Q'
+\left[\lambda^2A\kappa-qs\lambda\kappa+\frac{qr}{2}s^2\right]M'.
$$

代入 $\lambda A=rs$、$q=2c-1$ 后，准确简化为

$$
\boxed{\frac{T_2}{k}=s\left(Q'+\frac{d\lambda}{2}M'\right).}
\tag{20}
$$

因此

$$
\boxed{Q'=-\frac{d\lambda}{2}M',\qquad
M',M=kM'\ \text{为真单位}.}
\tag{21}
$$

其后由 $H/k=Q'-\lambda\kappa M'$ 得

$$
\boxed{H=\frac{k\lambda(q+d)}{2}M'.}
\tag{22}
$$

至此没有对 $\mu,Q,n,\kappa$ 或 $q+d$ 取逆。

## 5. q+d 的整面付款与未删去的 D3

令 $h=q+d$。先取其整个零面，此时

$$
d=-q,\quad B=1-c=-r,\quad n=c,\quad \kappa=q/2,\quad
\lambda=s.
$$

原 (22) 给 $H=0$。而 (21) 与 $W'=V+sS$ 给

$$
Q=-\frac{qs}{2}\mu.
$$

原 (7) 的 $H=0$ 又给 $Q=-cs\mu$，两式相减只是
$s\mu/2=0$，所以 $\mu=Q=0$。

但原定义直接给

$$
\boxed{bt(t-1)=2\mu^2-2Q-\mu.}
\tag{23}
$$

左侧为已付单位，矛盾。因此 $h=q+d$ 在整个原商中为真单位；由 (22)，$H$ 也成为真单位。

接着保留尚未用掉的完整 (8)。以
$\Lambda W'^3=0$、(21) 和 $V=W'-\lambda S$ 展开：

$$
P=-\frac32\lambda^2A h\,M'-\lambda^3nA\kappa,
$$

$$
Q=-\lambda(d/2+2\kappa)M'+\lambda^2n\kappa,\qquad
\mu=M'-\lambda n.
\tag{24}
$$

在 (19) 中 $c=r+1$、$n=1-B$，所以准确得到

$$
\boxed{
D_3=\frac{s^2h}{2B^2}\left(3BM'+rRs\right).
}
\tag{25}
$$

为核对该因子而不丢常数，$M'$ 系数的简化使用

$$
r^2(B+r)+cr(2-c-3B)+cqB=B+r=h.
$$

常数项的简化使用

$$
r(2c+1)=cq-1,\qquad
cq-1+3B-2B^2=Rh.
$$

这些都是只用 $c=r+1,d=B-c$ 的未取商多项式身份。

$s,h,B$ 已为真单位，故 (25) 给

$$
\boxed{M'=\frac{\lambda R}{3},\qquad
\mu=\frac{\lambda(B+2r)}{3},\qquad
Q=\frac{\lambda^2q(2B+r)}{6}.}
\tag{26}
$$

其中第一式的完整误差就是
$M'-\lambda R/3=2B D_3/(3s^2h)$。
后两式由 (24) 返回；例如所需低系数身份为
$Rh-2\kappa(B+2r)=q(2B+r)$。没有反演 $B+2r$ 或 $2B+r$。

## 6. 最后三条 mean 的两个低二次原返回

用 $M=kM'$，原 $\mathcal M=0$ 与 (19)、(26) 给

$$
\boxed{k=\frac{K}{2rq},\qquad
K=4r^2-(4r+3)B.}
\tag{27}
$$

完整误差是

$$
k-\frac{K}{2rq}=\frac{3\mathcal M}{\lambda Rq}
\quad\text{在此前已列来源的商中}.
\tag{28}
$$

将 (21)–(22)、(26)–(27) 代回同一个原 $\mathcal H$，得到

$$
F_1=cB^2-r(r-1)B+r^2,
$$

$$
\boxed{\mathcal H=-\frac{R\lambda^2}{6rq}F_1.}
\tag{29}
$$

例如清分母后，唯一需要的低展开为

$$
cK(B+r)-q\{rq(2B+r)-2cB(B+2r)\}=-F_1.
$$

全部分母由 $R,\lambda,r,q$ 的已付单位组成，所以 $F_1$ 是真原来源。

最后用 $Q_W=k^2Q'=-k^2d\lambda^2R/6$，将尚未删去的原 $\mathcal W$ 返回，得

$$
F_2=c(8r+3)B^2-8r^3B+4r^3,
$$

$$
\boxed{\mathcal W=\frac{dR\lambda^2}{24cr^2q^2}F_2.}
\tag{30}
$$

这里完整标量比较为

$$
k^2=\frac{2B+r}{c}-\frac{4B(B+2r)}{rq}+\frac{3B^2}{r^2}.
$$

以 (27) 清掉旧分母，正是 $F_2=0$；没有以两条 mean 代替第三条，也没有删掉它的 $s\mu,s^2$ 项。

## 7. 不反新头的普通常数终端

令

$$
f=5r+3,\qquad g=4r+3,\qquad L=fB+rg.
$$

原 (29)–(30) 给

$$
\boxed{L=-\frac{F_2-(8r+3)F_1}{r}.}
\tag{31}
$$

$r$ 是既刊整个 $c=1$ 面排除给出的单位。这里 $f,g,L$ 均不取逆。

未取商的精确多项式身份为

$$
\boxed{
f^2F_1-\left[cL-2crg-r(r-1)f\right]L
=9r^2cq^2.
}
\tag{32}
$$

将 $fB=L-rg$ 代入左边，即只需

$$
c g^2+(r-1)fg+f^2=9cq^2,
$$

其中两边展开同为 $36r^3+72r^2+45r+9$。因此 (32) 是显示普通乘子，不是结果式非零或泛型首项论证。

右侧 $r,c,q$ 均已在 (3) 支付为单位。用 (31)、(29)、(30)、(28)、(26) 及先前原关系依次回代，再用 (6)、(8)–(10)，得到 $1$ 对同一原四 mean、D 三来源及 Euler 的有限普通组合。所有条件差都是此前显示关系的普通多项式差商，且每一除数在除法之前都已有整个原零面的返回。

## 8. 完整范围

新增单位按顺序为 $k,\ell,Q_W,B,M',M,h,H$；每个未知零面均在取逆前完整处理。证明不取 $n,\kappa,\mu,Q,f=5r+3$ 或 $g=4r+3$ 的逆，不选任何多项式根，也不删除特殊权、碰撞或幂零厚度。

因此得到 (1) 的整个原闭面为空。交换零点的三个真实邻点 $A,B,C$，同样排除其内部任一单缺边；不交换唯一非邻点 $D$，也不据此替代另一 AD 零轨道的独立来源。

完整 $K_4$ 图、其它尚未闭的原分支与普通不变子空间问题仍须继续处理。本篇是纯证明，没有数学执行；没有增加新的有限审计、数值筛查或冻结来源复跑。
