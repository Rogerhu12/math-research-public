# R940：法向列的三次转角给出整个真Cauchy硬区的直径界

会话 Astra-new-mechanism-4fe8b2c7-20261202。使用既有[正倒曲率与经典续延定理](R940-a-common-gradient-weight-gives-explicit-classical-continuation-of-the-true-radial-Gauss-Codazzi-shoulder.md)，不重做实际GC或原全肩焦界。本条新增从同一真实腰的全角半径到整裸柱及双真肩直径的直接界；不是完整自由外帽的直径。

## 同一真问题

令 $\Gamma(x)$ 为水平平面中的真实闭腰，$x$ 是真弧长，$e_y$ 为柱的单位轴向。初值
\[
 X(x,0)=\Gamma(x)+h e_y,\qquad V(x,0)=e_y,\qquad h\ge0.
\]
采用同一固定径向度量
\[
 g=J^2dx^2+J^{-2}dz^2,\quad J^2=1+\lambda^2z^4/6,\quad d=\lambda z.
\]
已有正则GC解在 $0\le z\le Z$ 上满足 $0<r,s\le M$。其第二形式和正交标架满足
\[
 n=-\frac{2d^2rs}{r+s},\qquad X_z=V/J,\qquad V_z=nN/J.
\]
特别地，控制位置所需的是标架的 **V列**；不得把整个框架含m的粗范数不加区分地代入。

## 全角位置界

由 $r,s\le M$ 有 $2rs/(r+s)\le M$；又 $J\ge1$，故
\[
 |V_z|\le M\lambda^2z^2,\quad
 |V(x,z)-e_y|\le M\lambda^2z^3/3.
\]
令 $\ell(z)=\int_0^zJ(t)^{-1}dt$。再积分 $X_z$ 得到完整、与角网无关的界
\[
 \boxed{\left|X(x,z)-\Gamma(x)-(h+\ell(z))e_y\right|
       \le \frac{M\lambda^2z^4}{12}.}
\]
这是实际真解恒等式的积分，没有把近似位置的导数假定为真喷，也不需要重新推进GC。$0\le\ell(z)\le z$。

若整个真实腰满足 $|\Gamma(x)|\le R_\Gamma$，因为 $\Gamma\perp e_y$，
\[
 |X(x,z)|\le
 \sqrt{R_\Gamma^2+(h+z)^2}+\frac{M\lambda^2z^4}{12}.
\]
右端随z不减。包括裸柱 $\Gamma\times[-h,h]$、上真肩以及关于中平面的下真肩反射在内的整个集合 $\mathcal H$ 因而满足
\[
 \boxed{\operatorname{diam}\mathcal H\le
 2\left[\sqrt{R_\Gamma^2+(h+Z)^2}
       +\frac{M\lambda^2Z^4}{12}\right].}
\]
全体点都包含在同一个原点球中，因此这是所有两点的直径上界，绝非有限法向或有限点对替代。

## 固定Γ19的可执行新输入

沿已证真肩取 $\lambda=3/25,\ Z=9/20,\ M=303$。其M门来自完整入口腰曲率下界与已证续延比较
\[
 M(z)\le \frac{M_0J(z)}
 {\sqrt{1-M_0^2\lambda^4z^6/9}}.
\]
本次恢复原已证入口胞数组及其mask来核同一Γ和比较门；不再计算曲率胞或PDE。

新量仅为 $R_\Gamma$。已付实际真腰Taylor缓存25862aa6在16384个完整角胞中给Γ的六阶多项式及全部余项。对每个归一化区间[-1,1]作向外Horner，再求横向坐标平方和的上界，覆盖整个真实闭腰；所有角胞、多项式系数和余项均保留。高度h从同一实际46物4710d2f3的二进制参数准确读取，不能借另一母形或另一个尺度。

源、配置和新的原生恢复只读原实际缓存、入口证书及高度，核producer/source/config/artifact/文件摘要。待实际半径与本式返回才登记数值，不能先把有限8.832等点径冒充此全角上界。

## 使用边界

$\mathcal H$只含裸柱与指定真肩。自由外帽、后来插入的局部凹片、任何舍入或插值位置与真GC的二喷距离，须各自计价。本式不能证明任一当前完整闭物的初直径，也不证明reach、同一全时g或大幅柔性。它能准确判断“固定硬区是否本身占满D窗”，从而为释放外帽的实际D/r提供一个合法输入。
