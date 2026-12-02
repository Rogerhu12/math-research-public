# R938：整条释放帽路径的面积与真实顶点内径同时精确保持

日期：2026-12-02。会话：Astra-new-mechanism-4fe8b2c7-20261202。

## 结论与适用范围

沿用 [三维释放帽](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) 的实际凸体、平行环和全部常数。本条证明存在唯一的正光滑参数路径 \(L(s),t(s)\)，\(0\le s\le1\)，从原来的 \((\ell,t_0)\) 出发，使**每一个时刻**的单帽面积等于原面积，且帽到原 belt 接缝的内径等于原值 \(J\)。内径由真实轴上顶点取得；可选固定材料配准，使这个顶点一直是同一个材料点，并同时固定原领圈和面积形式。

本条没有更换原帽型。原两种宏观幅度和全时 reach 下界仍成立；[完整极点到缝距离障碍](R938-released-cap-pole-distance-profile-obstruction.md) 也仍成立。因此新增的是全时精确的两项几何约束，而不是完整 \(g\) 的等距延拓。后者仍必须改变实际帽型或初始度量。

本证明是解析证明，不依赖新数值计算。

## 1. 继承的对象与记号

原文取
\[
h=.01,\quad d=.0005,\quad R=.235,\quad r=.24,\quad
b_e=.035,\quad \ell=.47,\quad B=.018,\quad
\delta=10^{-4},\quad t_0=.0005.
\]
令 \(E\) 为半轴 \(1,b_e\) 的椭圆，
\[
c=\frac{2\pi(1-r)}{\operatorname{perim}E},\qquad
1.10<c<1.195,\qquad m=1-R=.765.
\]
横截面及其内平行体为
\[
K_s=(1-s+sr)B_2+scE,\qquad
P_s=K_s\ominus RB_2=(1-s+sr-R)B_2+scE.
\]
二者周长恒为 \(2\pi\)、\(2\pi m\)。记 \(p_s\) 为 \(P_s\) 的 gauge，\(w_s\) 为 \(P_s\) 的短轴半宽：
\[
w_s=1-s+sr-R+scb_e=m-ks,\qquad
k=1-r-cb_e>.718.
\]
长轴方向取 \(x\)，短轴方向取 \(y\)。

原来的光滑凸函数 \(f\) 在零点平坦，在 \([\delta,\infty)\) 上导数为一，且
\[
x-\delta\le f(x)\le x\quad(x\ge0).
\]
它在正半轴严格递增。深帽核和圆整体为
\[
C_{s,t}=\{f(p_s(x,y))+f(|z|/t)\le f(1)\},\qquad
S_{s,t}=C_{s,t}+RB_3.
\]
使用 \(\partial S_{s,t}\) 的上半面；其赤道在高度 \(h+d+L\)，真实顶点在赤道上方 \(t+R\)。下帽反射构造。

环段的外平行距离与两项积分为
\[
b_L(z)=B(L/\ell)^2\sin^4(\pi z/L),\quad 0\le z\le L,
\]
\[
m_L=\int_0^L\sqrt{1+b_L'(z)^2}\,dz,\qquad
I(L)=2\pi\int_0^L(1+b_L(z))\sqrt{1+b_L'(z)^2}\,dz.
\]
在 \(L=0\) 处均连续取零。深帽面积记作 \(S(s,t)\)。原文证明
\[
S(s,t)=\tfrac12\operatorname{area}(\partial C_{s,t})
       +R M(C_{s,t})+2\pi R^2,\qquad
M(C)=\int_{\mathbb S^2}h_C(n)\,d\omega(n),                 \tag{1}
\]
以及 \(S_t>0\)，并给出
\[
A=I(\ell)+S(0,t_0)\in(6.90,7),\quad
D<2.28,\quad \operatorname{reach}\ge R>.1D.               \tag{2}
\]
这里省去了固定直领圈的面积；它对所有时刻相同。

## 2. 深帽的真实内径由短轴平面截线给出

令
\[
q(w,t)=\operatorname{length}
 \{(y,z)\in[0,\infty)^2:f(y/w)+f(z/t)=f(1)\}.             \tag{3}
\]
这是核的第一象限边界弧长，满足
\[
q(w,0)=w,\qquad q(w,t)\ge t,\qquad q_t(w,t)>0\quad(t>0).
\]
短轴中心截面投影与截面相同：对任意 \((x,y,z)\in C_{s,t}\)，由 \(x\) 反射和凸性可知 \((0,y,z)\in C_{s,t}\)。投影与 Minkowski 加球可交换，因此 \(S_{s,t}\) 的中心 \(yz\) 截面恰为核中心截面的半径 \(R\) 外平行体。它的第一象限弧长是
\[
q_R(s,t)=q(w_s,t)+\frac{\pi R}{2}.                        \tag{4}
\]

下面证明它确实是深帽的内径，不能仅把某条截线长度当成最短距离。

固定高度 \(z\)。核的水平截面为 \(a(z)P_s\)。圆整后的截面是若干
\[
a(z_0)P_s+\sqrt{R^2-(z-z_0)^2}\,B_2
\]
的并。每项都含以原点为心、半径等于该项短轴半宽的圆盘。因此，若圆整体在高度 \(z\) 的短轴半宽为 \(b(z)\)，整个水平截面含半径 \(b(z)\) 的圆盘。其边界点必有
\[
\sqrt{x^2+y^2}\ge b(z).                                  \tag{5}
\]

任取从顶点到深帽赤道的上表面路径。映射
\[
(x,y,z)\longmapsto(\sqrt{x^2+y^2},z)
\]
为 \(1\)-Lipschitz。由 (5)，像路径位于中心 \(yz\) 截面 \(K\) 的内部之外，从 \((0,t+R)\) 到某个 \((r',0)\)，其中 \(r'\ge w_s+R\)。凸集的最近点投影到 \(K\) 为 \(1\)-Lipschitz。由两个坐标反射的对称性，投影路径留在第一象限边界，起止点为 \((0,t+R)\)、\((w_s+R,0)\)。故原路径长至少为 (4)。短轴截线达到这个长度。

反之，任取深帽点并固定其 \(x\) 坐标。该 \(yz\) 截面在平移后包含于中心截面 \(K\)，并关于 \(y,z\) 分别对称。平面凸体周长对包含关系单调，所以它的第一象限弧长至多 \(q_R(s,t)\)。沿所在象限的截线到赤道即可达到此上界。退化截面的点已经位于赤道。因而所有深帽点到赤道的距离不超过 (4)，顶点恰达到 (4)。

加入环段及固定直领圈后，坐标 \(u\) 取原 oval 的弧长，环度量为
\[
(1+\kappa(u)b_L(z))^2du^2+(1+b_L'(z)^2)dz^2.
\]
其竖向弧长坐标是 \(1\)-Lipschitz，故穿过环段至少需要 \(m_L\)，而固定 \(u\) 的路径达到它。深帽顶点到 belt 接缝的最短距离、以及整个单帽到接缝的内径均精确为
\[
J_s=d+m_L+\frac{\pi R}{2}+q(w_s,t).                       \tag{6}
\]
在整张闭面上到接缝的距离也相同：任何路径在离开该帽前都必须第一次碰到该接缝。

## 3. 面积对厚度的导数严格小于相应弧长导数

关键不等式为
\[
S_t(s,t)<2\pi q_t(w_s,t)\qquad(t>0).                      \tag{7}
\]

记 \(P_s\) 的支撑函数为 \(H(\varphi)\)，曲率半径为
\(\rho(\varphi)=H+H''\)。这里
\[
H\ge w_s,\qquad \rho>0,\qquad
\int_0^{2\pi}H\,d\varphi
=\int_0^{2\pi}\rho\,d\varphi=2\pi m.
\]
令单位核象限弧为 \((a(v),b(v))\)，从 \((1,0)\) 到 \((0,1)\)。则
\[
q_t(H,t)=\int
 \frac{t\,b'(v)^2}{\sqrt{H^2a'(v)^2+t^2b'(v)^2}}\,dv.    \tag{8}
\]
它关于 \(H\) 非增。核的上半表面用
\[
(a(v)\gamma_s(\varphi),t b(v))
\]
参数化，其面积元为
\[
a(v)\rho(\varphi)
 \sqrt{H(\varphi)^2a'(v)^2+t^2b'(v)^2}\,dv\,d\varphi.
\]
由于内弧上 \(a<1\)，对 \(t\) 求导并使用 (8) 得
\[
\partial_t\big[\tfrac12\operatorname{area}(\partial C_{s,t})\big]
 <2\pi m\,q_t(w_s,t).                                   \tag{9}
\]

再处理 (1) 的平均曲率项。固定水平法向 \(\varphi\)，将球面法向的仰角写成 \(\beta\in[0,\pi/2]\)，则
\[
h_{H,t}(\beta)=\max_v\{H a(v)\cos\beta+t b(v)\sin\beta\}.
\]
除去无关紧要的不可微参数点，
\(\partial_t h_{H,t}=b_\beta\sin\beta\)；支持点的竖坐标
\(b_\beta\) 随 \(\beta\) 非减。这最后一项直接由两个最大化不等式相减得到。
在概率测度 \(\sin\beta\,d\beta\) 下，递增的 \(b_\beta\) 与递减的
\(\cos\beta\) 协方差非正，而 \(\int\cos\beta\sin\beta\,d\beta=1/2\)。因此
\[
2\int_0^{\pi/2}\partial_t h_{H,t}(\beta)\cos\beta\,d\beta
\le\int_0^{\pi/2}\partial_t h_{H,t}(\beta)\,d\beta
=q_t(H,t).                                              \tag{10}
\]
末式是平面凸体周长的支撑函数公式。对 \(\varphi\) 积分，由球面面积元的
\(\cos\beta\) 因子得
\[
M_t(C_{s,t})\le2\pi q_t(w_s,t).
\]
与 (9)、\(m+R=1\) 合并即得 (7)。平坦端的公式可先截去端点再取极限；积分中的导数有 (8) 的可积控制。

## 4. 沿固定内径曲线，面积严格递增

令
\[
C=m_\ell+q(m,t_0),\qquad J=d+\pi R/2+C.
\]
原环估计
\[
m_L-L\le\frac{5\pi^2B^2L^3}{16\ell^4}
\]
及 \(q(m,t_0)\le m+t_0\) 给出 \(C<1.24\)。

固定 \(s\)，定义唯一的 \(L_{\max}(s)>0\)：
\[
m_{L_{\max}(s)}=C-w_s.
\]
对 \(0\le L<L_{\max}(s)\)，方程
\[
q(w_s,t)=C-m_L                                          \tag{11}
\]
存在唯一 \(t=t_s(L)>0\)。它关于参数光滑，且
\[
t_s'(L)=-\frac{m_L'}{q_t(w_s,t_s(L))}.
\]
定义固定内径曲线上的面积
\[
E_s(L)=I(L)+S(s,t_s(L)).
\]
将环积分作代换 \(z=Lx\)，可见 \(m_L'>0\)，并且
\[
I(L)-2\pi m_L
=2\pi B L^3\ell^{-2}\int_0^1
 \sin^4(\pi x)\sqrt{1+(B L\ell^{-2})^2
              [(\sin^4(\pi x))']^2}\,dx
\]
随 \(L>0\) 严格递增。因此 \(I'(L)>2\pi m_L'\)。使用 (7)，
\[
E_s'(L)=I'(L)-S_t\frac{m_L'}{q_t}>0.                    \tag{12}
\]

只要证明两个端点跨过 \(A\)，便同时得到存在、唯一和光滑性。

## 5. 左端统一低于原面积

在 \(L=0\) 时，由 (11) 与 \(q(w,t)\ge t\) 有 \(t<C<T=1.24\)。
设 \(D_T(P_s)\) 为以 \(P_s\times\{0\}\) 作底、顶点为
\((0,0,\pm T)\) 的双锥，令 \(k_0=1+2\delta=1.0002\)。
由 \(f(x)\ge x-\delta\)、\(f(1)\le1\)，
\[
C_{s,t}\subset k_0D_T(P_s).
\]
对全部 \(s\)，\(H\le a=1.201<T\)。双锥的半表面积为
\[
\tfrac12\int_0^{2\pi}\rho\sqrt{T^2+H^2}\,d\varphi
\le\pi m\sqrt{T^2+a m}.                                 \tag{13}
\]
证明：\(H^2\le aH\)，且
\(\int\rho H=2\operatorname{area}(P_s)\le2\pi m^2\)；
对以 \(\rho/(2\pi m)\) 为密度的概率测度应用平方根的凹性。

双锥支撑函数为
\(\max(H\cos\beta,T\sin\beta)\)。直接积分得
\[
2\int_0^{\pi/2}\max(H\cos\beta,T\sin\beta)\cos\beta\,d\beta
=T+H\arctan(H/T),
\]
故
\[
M(D_T(P_s))\le2\pi(T+m\pi/4).                            \tag{14}
\]
凸体表面积在包含关系下单调；对加球后的体使用该事实及 (1)、缩放律，
\[
E_s(0)=S(s,t_s(0))
\le k_0^2\pi m\sqrt{T^2+a m}
  +k_0R\,2\pi(T+m\pi/4)+2\pi R^2
<3.78+2.73+.348<6.86<A.                                 \tag{15}
\]
这些严格有理上界可仅用 \(\pi<22/7\) 及
\(\sqrt{T^2+a m}<1.568\) 核对。

## 6. 右端统一高于原面积

当 \(L\uparrow L_{\max}(s)\)，\(t_s(L)\downarrow0\)，且
\[
S(s,0)=\operatorname{area}(P_s)
       +\frac{\pi R}{2}\operatorname{perim}(P_s)+2\pi R^2.
\]
固定周长的 Minkowski 二次面积公式给出
\[
S(0,0)-S(s,0)
=\pi[(1-r)^2-b_ec^2]s^2<.578\pi s^2.                    \tag{16}
\]
另一方面
\(m_{L_{\max}(s)}-m_{L_{\max}(0)}=ks\)，故
\[
I(L_{\max}(s))-I(L_{\max}(0))\ge2\pi k s.
\]
由于 \(k>.718\)，后者对全部 \(0<s\le1\) 严格大于 (16)。

当 \(s=0\) 时，原参数 \((\ell,t_0)\) 满足 (11) 且 \(t_0>0\)，
所以 \(\ell<L_{\max}(0)\)。由 (12)，
\[
E_0(L_{\max}(0))>E_0(\ell)=A.
\]
再由上面的差值比较，
\[
E_s(L_{\max}(s))>A\quad(0\le s\le1).                    \tag{17}
\]

由 (12)、(15)、(17)，每个 \(s\) 恰有一个内部根 \(L(s)>0\) 满足
\(E_s(L(s))=A\)。隐函数定理给出整个闭参数区间上的光滑路径。
由唯一性 \(L(0)=\ell,t(0)=t_0\)。全部 \(t(s)>0\)，且沿根
\(I(L)<7-S(s,t)\le7-S(s,0)\)。原文的统一下界 \(S(s,0)>2.11\)
与 \(I(L)\ge2\pi L\) 给出 \(L(s)<.8\)。

这也将旧终态介值构造改进为唯一解，而非在多个未知支中任择一个。

## 7. 材料配准、reach 和尚缺的张量条件

所有帽沿原来的固定领圈连接，内径恒等于 (6) 的原值 \(J\)。
原文已有的全体有符号平行面互不相交证明只使用
\(t>0,L<.8\) 及原凸截面，因而沿本路径仍给出
\(\operatorname{reach}\ge R>.1D\)。
原长短轴端点亦未改变，故原文的
\[
\delta_{\rm mat}\ge1-r-b_ec>.718>.3D,\qquad
\delta_E\ge r+c-D/2>0
\]
结论继续适用。

面积相等并且领圈面积形式完全相同，允许应用原文的相对 Moser 配准，
令拉回面积形式始终等于初始形式且固定领圈。若这次配准未固定真实顶点的材料标签，
在材料帽盘内追加一个保持该面积形式的 Hamilton 同伦，把该顶点的原像路径拉回初始顶点。
构造局部 Hamilton 向量场使其在该光滑点路径上等于指定速度，再以支撑远离领圈的函数截断；
紧参数区间用有限局部片拼接即可。该追加同伦固定领圈，保持面积，不改变任何实体曲面，
并让固定材料顶点到接缝的最短距离始终为 \(J\)。下帽反射处理。

这些标量条件不推出共同第一基本形式。特别是终态长轴两个缝点和短轴截路仍满足
[完整极距障碍](R938-released-cap-pole-distance-profile-obstruction.md) 的全部假设。
本条不能消去其 \(27/25\) 双 Lipschitz 下界。下一实际构造必须让整个极点到接缝距离函数，
进而完整内在张量发生所需的正确配合；不能再以“全时面积和内径已配平”作为等距证明。
