# R939：闭单位切向的第三谐旋转允许真实可变的C²极点二jet

**已证明。** 下述构造给出一个真正的$C^2$极盘和其可变的二阶空间形状。所有材料纬的长度元素精确相同。它不声称径向及混合度量也相同，更不声称已构成闭曲面的等距弯曲。

## 精确闭纬

用复数表示前两个空间坐标，令$e_0(u)=(-\sin u,\cos u,0)$。对$r>0$取
$$
 e(r,u)=R_z(3u)R_y(\alpha(r))R_z(-3u)e_0(u).
$$
这里$R_y$取$(x,y,z)\mapsto(\cos\alpha\,x+\sin\alpha\,z,\ y,\ -\sin\alpha\,x+\cos\alpha\,z)$的约定。正交性给$|e|=1$。直接乘开得到
$$
 e_x+ie_y=i\,\frac{1+\cos\alpha}{2}e^{iu}
              +i\,\frac{1-\cos\alpha}{2}e^{5iu},
 \qquad e_z=-\sin\alpha\sin2u.
$$
三个分量均无零次Fourier项，所以$\int_0^{2\pi}e\,du=0$。其零均值周期原函数为
$$
 \begin{aligned}
 Q_x+iQ_y&=
 a(r)\left[\frac{1+\cos\alpha(r)}2e^{iu}
       +\frac{1-\cos\alpha(r)}{10}e^{5iu}\right],\\
 Q_z&=\frac{a(r)\sin\alpha(r)}2\cos2u.
 \end{aligned}                                                     \tag{1}
$$
令$F=(Q_x,Q_y,C(r)+Q_z)$。因$F_u=a e$，精确有
$$
 (F^*e_{\mathbb R^3})_{uu}=a(r)^2.                                  \tag{2}
$$
这同时证明每个纬闭合。没有先积分一个不闭合曲线再把端差隐藏在材料标签中。

## 极点正则及真实二阶形状

设$a,\alpha,C$在$[0,r_0]$为$C^3$函数，且
$$
 a(0)=0,\quad a'(0)=1,\quad a''(0)=0,\qquad
 \alpha(0)=0,\quad \alpha'(0)=k,\qquad
 C(0)=c,\quad C'(0)=0,\quad C''(0)=m.                               \tag{3}
$$
取材料的真实笛卡尔图$x=r\cos u,\ y=r\sin u$。记$O_2(r^j)$表示余项的$r$导数至二阶及有限角谐的相应角导数满足$O(r^{j-\ell})$的界。Taylor公式给
$$
 a=r+O_2(r^3),\qquad
 \alpha=kr+O_2(r^2),\qquad
 C=c+\tfrac12mr^2+O_2(r^3).
$$
式(1)于是为
$$
 Q_x+iQ_y=r e^{iu}+O_2(r^3),\qquad
 C+Q_z=c+\tfrac12mr^2+\tfrac12kr^2\cos2u+O_2(r^3).                  \tag{4}
$$
这些余项只有有限个角谐。任一$r^3 h(u)$型项的笛卡尔导数至二阶有界于常数乘$r^{3-\ell}$，因$\partial_x,\partial_y$是有界角系数乘$\partial_r,r^{-1}\partial_u$的组合。相同估计适用于(4)的余项。因此原点补上$F(0)=(0,0,c)$后
$$
 F(x,y)=
 \left(x,\ y,\ c+\tfrac12[(m+k)x^2+(m-k)y^2]\right)+O_2(r^3)         \tag{5}
$$
是$C^2$映射。极点的完整二jet为
$$
 F_x=(1,0,0),\quad F_y=(0,1,0),\quad
 F_{xx}=(0,0,m+k),\quad F_{xy}=0,\quad F_{yy}=(0,0,m-k).             \tag{6}
$$
记前两个坐标函数为$F^1,F^2$。其导数在足够小的实圆盘上满足$\|D(F^1,F^2)-I_2\|<1$；沿两材料点间的线段积分便给一一性及正的下Lipschitz界。这证明$F$在某个完整极盘上是$C^2$嵌入，而不只是在去掉极点的环上浸入。

取极点法向$(0,0,1)$，两有向主曲率就是$m+k,m-k$，Gauss曲率为
$$
 K(0)=m^2-k^2.                                                     \tag{7}
$$
例如给定$K_0>0$，令$m(t)=\sqrt{K_0+k(t)^2}$，则所有$t$的极点Gaussian曲率等于$K_0$，而$k(t)$可真实改变两主曲率之差。共用一个$a(r)$时(2)也在所有$r,u,t$精确共用。改变$k$一般改变其他度量分量；只固定(2)和(7)不能冒称固定完整$g$。

若三个径向函数依赖$t$，并在一个紧$t$区间上连续取值于$C^3([0,r_0])$且满足(3)，上述余项与导数界可统一。相应$F_t$在一个共同小实圆盘内为嵌入，且$t\mapsto F_t$在$C^2$拓扑连续。这给出用户要求的极点正则性类型；全物体的相同结论仍需另外建立。

## 与指定局部曲率预算相容的范围

取$K_0>0$、$m=\sqrt{K_0+k^2}$和$B\ge\sqrt{K_0}$。极点的最大绝对主曲率为$m+|k|$，因而
$
 m+|k|\le B
 \quad\Longleftrightarrow\quad
 |k|\le\frac{B^2-K_0}{2B}.                                          \tag{8}
$
这由两边移去$|k|$后平方直接得到；右侧非负同时保证平方前$B-|k|\ge0$。若在一个紧$t$区间上严格小于$B$且有共同正余量，则$C^2$连续性使一个共同的小极盘上全部实际主曲率也小于$B$。

这个局部构造还可给**同一极盘内部所有点对**的两符号法球条件。用前两世界坐标作图变量写$Y(v)=(v,h(v))$；先在一个较大的共同图内取凸世界圆盘，再把材料极盘缩小到其像包含于该圆盘。极点有$D^2h=\operatorname{diag}(m+k,m-k)$。在(8)有严格余量时，缩小后可令$\|D^2h\|_{\rm op}<B$遍及该凸圆盘。对任意两个留下的材料点，其世界图变量$v,w$间线段仍在圆盘内，积分Taylor公式给
$
 \left|N(v)\cdot(Y(w)-Y(v))\right|
 =\frac{|h(w)-h(v)-Dh(v)\cdot(w-v)|}{\sqrt{1+|Dh(v)|^2}}
 \le \frac B2|w-v|^2
 \le \frac B2|Y(w)-Y(v)|^2 .
$
因此半径$1/B$的两个有向切法球都不含该极盘的其他点；交换$v,w$同样成立。此结论没有处理极盘与自由主体之间的点对，也不把一个带边极盘的普通法线扇结论说成整个闭曲面的reach。

## 此处确实只需C²

若$\alpha=kr+O(r^2)$且$k\ne0$，前两个坐标的展开含
$$
 \frac{k^2}{20}r^3 e^{5iu}.
$$
它在笛卡尔图里为$(k^2/20)(x+iy)^5/(x^2+y^2)$，在原点补零后为$C^2$，但不是三阶齐次多项式，因而一般不为$C^3$。本结论只要求并证明$C^2$。不能把该族说成在极点实解析，也不能以径向坐标$\alpha$的平滑替代真实笛卡尔正则的检查。

这种真实的极点二jet自由度提供了永久刚性圆极帽以外的输入。要应用于完整等距问题，必须把它同自由主体的实际形状、完整共同$g$和两端相位一起求解。若用截止函数在极盘外留下整圈所有$t$都相同的刚性开环，只是把原非特征起始带移了位置，并没有自行克服该限制。

## 可复用公式

[六个实际物料导数与极点笛卡尔二jet](../scripts/r939_exact_material_two_jets_and_cartesian_polar_jets_of_a_closed_unit_tangent_cap_with_free_pole_curvatures.py)直接实现(1)及其$r,u$导数。其输入是$a,\alpha,C$的两阶径向jet，输出顺序为$F,F_r,F_u,F_{rr},F_{ru},F_{uu}$；极点使用(6)的独立笛卡尔图。公式证明覆盖整个角圈，不依赖角采样或数值差分。

与已登记的有限旋转闭单位切向构造及[中心速度消元](R939-the-translation-of-each-unit-tangent-latitude-can-be-eliminated-before-developing-a-whole-common-metric.md)相容，但没有提供尚未获得的完整同度量解、宏观幅度或法管。
