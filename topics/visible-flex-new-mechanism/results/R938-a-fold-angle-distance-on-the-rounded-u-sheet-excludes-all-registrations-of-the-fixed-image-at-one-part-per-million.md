# 回折角势给出两个极盘实际内距的严格错配

取[同轴同向极盘的完整厚闭球](R938-two-coaxial-evenly-oriented-planar-poles-on-a-rounded-u-shaped-sheet-have-a-strict-thickness-and-material-amplitude-budget.md)的原参数与原光滑等位，$b=1.006,\ R=1.02,\ \rho=.47,\ a=1.003,\ \epsilon=.0015$。在两硬圆取各自空间向 $+x$ 的点 $A_+,A_-$ 以及各自向 $-x$ 的对径点 $B_+, B_-$。任意材料零角选择、任一对应角向，同时半转都会把 $A$ 对送到 $B$ 对。

**已证。** 对这一个光滑空间像，
$$
 d(A_+,A_-)<5.224,\qquad d(B_+,B_-)>5.742 .
$$
故任意保留两圆为真实旋转纬圈的材料注册，均不能把其 Gram 与一个旋转度量配到 $10^{-6}$。其余环带的实际空间形状必须改变。这个排除未涉及其它具有相同两个平盘的闭球。

## 远对的下界

沿 $F=d_K*\varphi_\epsilon-\rho=0$ 上一点有 $|d_K-\rho|\le1.075\epsilon^2$。在 $x\le b$ 的半空间，等位面避开 $z=0$；在其余半空间，令
$$
 \theta=\operatorname{atan2}(x-b,z)\in[0,\pi].
$$
那里 $\sqrt{(x-b)^2+z^2}\ge R-\rho-1.075\epsilon^2>.549$。取 $c=.549$，在曲面上定义
$$
 U(x,y,z)=
 \begin{cases}
 x-b,& x\le b,\ z>0,\\
 c\,\theta,&x\ge b,\\
 \pi c+b-x,&x\le b,\ z<0 .
 \end{cases}
$$
在上下接界两侧值均吻合，每一侧的沿面梯度范数至多为一：直肢用世界线性坐标，圆弯用 $\lvert\nabla\theta\rvert=1/\sqrt{(x-b)^2+z^2}$。局部 Lipschitz 及分块积分给任意曲线的长度下界。两个后标的势差为 $2(b+a)+\pi c>5.742$，包括可能绕侧缘、球面前后或反复穿过接面的所有路径。

## 近对的上界

先在未平滑等距面 $S=\{d_K=\rho\}$ 上作曲线。上近标沿上平面到 $x=b$，横向走到 $y=b$。在上接界的侧缘以半圆 $\pi\rho$ 从外层 $z=R+\rho$ 翻到内层 $z=R-\rho$，沿圆弯内纬 $r=R-\rho$ 走至下接面。再沿下肢同一上平面返回 $y=0$、$x=a$。通过上述明确的分片距离式可逐段验证 $d_K=\rho$。总长度为
$$
 2(b-a)+2b+\pi\rho+\pi(R-\rho)=2(b-a)+2b+\pi R<5.223 .
$$

把这条实际曲线沿原距离纤移到光滑等位。写 $X_*=X+t(X)N$，$\lvert t\rvert\le1.075\epsilon^2$，且硬端点恒定。沿 $S$ 单位切向 $v$ 几乎处处有 $\lvert dN(v)\rvert\le1/.47$。$A=v+t\,dN(v)$ 垂直于 $N$；为使新切向垂直于 $\nabla F(X_*)$，只再加 $dt(v)N$。由旧法纤 $\nabla d_K(X_*)=N$ 及卷积有
$$
 |dt(v)|\le |A|\frac{2.15\epsilon}{1-(2.15\epsilon)^2/2},\qquad
 |dX_*(v)|\le(1+1.075\epsilon^2/.47)
 \sqrt{1+\left(\frac{2.15\epsilon}{1-(2.15\epsilon)^2/2}\right)^2}<1.00002 .
$$
各段 Lipschitz，接点连续，故整条光滑面上路径长小于 $5.224$。

若存在误差 $\varepsilon<1$ 的旋转比较度量，则同一材料半转对所有实际曲线路长的 Lipschitz 常数至多 $\sqrt{(1+\varepsilon)/(1-\varepsilon)}$。将近端短路作此角移，再与远端势下界比较，所需误差至少 $(5.742^2-5.224^2)/(5.742^2+5.224^2)>.094$。此处只用了标圈半转及两条完整世界几何不等式。真正达标的空间变化必须破除这个差距。
