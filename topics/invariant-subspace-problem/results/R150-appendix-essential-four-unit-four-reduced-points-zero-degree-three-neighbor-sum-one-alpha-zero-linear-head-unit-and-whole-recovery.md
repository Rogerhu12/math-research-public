# R150：u=alpha=0 整图的原 mean 线性头为单位及无共轭分母恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论。** 在一般三邻完整活动 $K_4$ 原图的 $u=\alpha=0$ 面上，前篇由两个完整原 mean 得到的一次式 $\mathcal L=\ell b+\ell_0$ 的头 $\ell$ 是普通理想中的单位。因此同一个内部参数 $b$ 可在整面唯一恢复，头零没有被遗漏。本篇通过两个固定的一元整数多项式的 $13$ 阶 Sylvester 伴随矩阵给出完整 ordinary 返回；其行列式非零由一条显示的模 $7$ 手算短除证明，未执行程序、resultant 或字段计算。

本篇不排空整个 $u=\alpha=0$。原 $\beta$ 二次环境、同一个 $m$、三条 mean、全部节点及物理条件继续保留；也不把共轭值 $\ell'$ 或 $N(\ell)$ 付成单位。

## 1. 原输入与准确符号

依赖 [三邻值和为一的三个原二次及整头面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，尤其式(22)–(31)、(33)–(44)。

本篇只在其中的 $u=\alpha=0$ 图工作。仍有
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,
$$
以及已经付款的 $n,d,R,z,2n+1$。$2n+1$ 的付款来自前篇整个 $u=\alpha=2n+1=0$ 面的 ordinary 1，没有移到更大的图。

内部参数为 $b=\eta/R$；它不是活动点权。置
$$
t=2\beta-1,\qquad f=2n^2+n+1,\qquad h=2n+3,
$$
$$
Z_t=n(2n+1)t^2+(-n^2+7n-3)t+nd.
\tag{1}
$$
前篇的 $Z_0$ 满足 $Z_t=2Z_0$，因此
$$
\boxed{Z_t=\frac{16n}{Rz}(N_D-P_D).}
\tag{2}
$$
这里和以下的 $P_D,N_D$ 均为真实 D 节点，已恢复的 $N_w^0,E_D$ 误差按前篇式(4)、(10) 逐项回填。

记
$$
\zeta(t)=\frac{3t(t+1)}{8n},\qquad D_z=z-\zeta(t).
$$
原 $P_D$ 准确给
$$
\boxed{D_z=\frac{2P_D}{nRz}.}
\tag{3}
$$
式 (1)–(3) 不反演 $t$ 或 $f$；所有旧分母都已付款。

## 2. 原一次式头与常数的完整公式

前篇的原组合是
$$
\mathcal L=(2\beta-1)\mathcal M_0
-2(4n\beta-2n-1)\mathcal M_1
=\ell b+\ell_0.
\tag{4}
$$
其中 $\mathcal M_0,\mathcal M_1$ 是完整原 mean 的指定组合。把前篇九个真系数仅作 $\alpha=0$ 整理，得到
$$
\boxed{
\ell=2R(2nt+1)z+\frac{dc}{2n}(t-1)(1-2dt),}
\tag{5}
$$
$$
\boxed{
\frac{\ell_0}{z}
=4nz+\frac{2dR}{n}t
+\frac{d}{2n^2}(2nt-1)
[2n^2(t+1)-R^2-2].}
\tag{6}
$$
这两式未使用 $P_D=N_D=0$。例如 (5) 可从前篇
$\ell=tB_0-2(2nt-1)B_1$
逐项合并；$z$ 系数是 $2R(2nt+1)$，剩余项是
$dc(t-1)(1-2dt)/(2n)$。

一个关键的完整原误差是
$$
\boxed{
\frac{\ell_0}{z}
=4nD_z+\frac{c}{2n}Z_t
+\frac{d}{2n^2}\bigl[d^2h-nft\bigr].}
\tag{7}
$$
为直接核对，先把 (6) 中 $4nz$ 改写为
$4nD_z+\tfrac32t(t+1)$。
剩余二次式的 $t^2$ 头为
$(4-R^2)/2=c(2n+1)/2$；
减去 $cZ_t/(2n)$ 后，$t$ 系数为
$-d(2n^2+n+1)/(2n)$，
常数为 $d^3(2n+3)/(2n^2)$。
故 (7) 是完整恒等式，不是只在某个根上的相等。

## 3. 线性头零面上的真实 f 单位

现在考察原整面再加 $\ell=0$。原 (4) 给 $\ell_0=0$，而 (2)–(3) 给 $Z_t=D_z=0$。记
$$
B=d^2h-nft.
$$
由 (7)，
$$
\boxed{
B=\frac{2n^2}{dz}\ell_0-\frac{8n^3}{d}D_z-\frac{cn}{d}Z_t.}
\tag{8}
$$
所以 $B$ 是该头零面的真实普通来源。

同时，纯参数恒等式 $f+dh=4$ 给
$$
\boxed{f(d+nt)=4d-B.}
\tag{9}
$$
由于 $d$ 已付，(9) 在头零面支付 $f$ 的真逆
$(d+nt)/(4d)$。这里没有凭泛型 $f\ne0$ 删除其零面。

因此可以在该面定义
$$
t_0=\frac{d^2h}{nf},\qquad
\boxed{t-t_0=-\frac{B}{nf}.}
\tag{10}
$$
全部误差已由 (8) 支付。此步新增的 $f$ 付款仅用于证明头零面为空，尚不宣称 $f$ 在整 $u=\alpha=0$ 面为单位。

## 4. 两个固定一元原后果

定义整数多项式
$$
\boxed{F_4(n)=12n^4-8n^3-19n^2+16n-9.}
\tag{11}
$$
将 (10) 代入 (1)，得到精确参数身份
$$
\boxed{Z_t(t_0)=-\frac{2d}{f^2}F_4(n).}
\tag{12}
$$
一个展开方式是
$$
\begin{aligned}
&(2n+1)d^3h^2+(-n^2+7n-3)dhf+n^2f^2\\
&\qquad=-2nF_4(n),
\end{aligned}
$$
再利用 $dh=4-f$。由于
$$
Z_t(t)-Z_t(t_0)
=(t-t_0)\bigl[n(2n+1)(t+t_0)-n^2+7n-3\bigr],
$$
式 (8)、(10)、(12) 把 $F_4$ 完整普通地回到原头零面的来源。

再定义固定整数多项式
$$
\boxed{
\begin{aligned}
H_9(n)={}&3R(8d+Rf)(4-f)(4d+Rf)\\
&+2cf(4d-f)\bigl[(n+2d^2)f-8d^2\bigr].
\end{aligned}}
\tag{13}
$$
它的次数为 $9$，首项为 $-128n^9$。由 (5) 直接有
$$
\boxed{
H_9(n)=\frac{4n^3f^3}{d}\,
\ell\bigl(t_0,\zeta(t_0)\bigr).}
\tag{14}
$$
这里 $\ell(t,z)$ 始终是完整 (5)。

为验证 (14)，使用
$$
\begin{array}{ll}
2nt_0+1=(8d+Rf)/f,&
t_0-1=(4d-f)/(nf),\\
t_0+1=(4d+Rf)/(nf),&
1-2dt_0=[(n+2d^2)f-8d^2]/(nf),
\end{array}
$$
以及 $t_0=d(4-f)/(nf)$。代回 (5) 并乘 $4n^3f^3/d$，分别得到 (13) 的两个乘积。

原式与这个值之差完整为
$$
\ell(t,z)-\ell(t_0,\zeta(t_0))
=2R(2nt+1)D_z+(t-t_0)Q_\ell,
\tag{15}
$$
其中 $Q_\ell$ 是多项式 $\ell(t,\zeta(t))$ 的有限差商，只有原 $n$ 及 (10) 中已付的 $f$ 分母。结合 $\ell=0$、(3)、(8)、(10)，这使 $H_9$ 同样属于该面的原普通理想。

以上没有根据一个点值直接断言整因子；(12)、(14)–(15) 给出全厚度的有限回代。

## 5. 固定 13 阶伴随矩阵给 ordinary 1

下面只证明两个固定 QQ 多项式 $F_4,H_9$ 互素。所有显示算术是纯手算，没有程序执行或试选字段。

模 $7$ 时，$12$ 与 $-128$ 都非零。把 $F_4$ 首一化为
$$
\bar F=X^4+4X^3+6X^2+6X+1.
$$
在 $\mathbb F_7[X]/(\bar F)$ 中，
$$
X^4=3X^3+X^2+X+6,\quad
X^5=3X^3+4X^2+2X+4,\quad
X^6=6X^3+5X^2+4.
\tag{16}
$$
用 $d=1-X,R=2X-1,c=3-2X,f=2X^2+X+1$，式 (13) 的两个乘积可以通过下列短余式逐项核对：
$$
\begin{array}{rcl}
(8d+Rf)(4d+Rf)&\equiv&2X^3+5X^2+2X+6,\\
R(4-f)&=&3X^3+4,\\
cf(4d-f)&\equiv&5X^3+3X^2+2X+1,\\
(n+2d^2)f-8d^2&\equiv&X^3+6X^2+5X+4.
\end{array}
$$
因此 (13) 的第一、第二项分别余
$$
4X^3+5X^2+6X+5,\qquad
X^3+5X^2+3X+5,
$$
从而
$$
\boxed{H_9\bmod\bar F=5X^3+3X^2+2X+3.}
\tag{17}
$$
令
$$
g=X^3+2X^2+6X+2,\qquad q=X^2+2X+6.
$$
(17) 的首一化就是 $g$，而准确短除是
$$
\boxed{\bar F=(X+2)g+3q,\qquad g=Xq+2.}
\tag{18}
$$
故模 $7$ 无公因子。由于两个原多项式的原次数均保持，固定 QQ Sylvester 行列式非零。

为给出 ordinary 证书而非只报互素，取 $13\times13$ 整数矩阵
$$
\mathcal S=
[F_4,XF_4,\ldots,X^8F_4,\ H_9,XH_9,\ldots,X^3H_9],
\tag{19}
$$
列按系数 $X^0,\ldots,X^{12}$ 写出。由 (16)–(18)，$\det\mathcal S$ 是非零整数。令
$$
v=\operatorname{adj}(\mathcal S)(1,0,\ldots,0)^{\mathsf T}.
$$
它的前九、后四个坐标分别给有限整数多项式 $A(X),B(X)$，满足
$$
A(X)F_4(X)+B(X)H_9(X)=\det\mathcal S.
\tag{20}
$$
这里只需要除非零数值常数 $\det\mathcal S$，无需计算其十进制值或任何未付参数分母。把第4节的普通来源代入 (20)，得到
$$
1\in(I_{\mathrm{original}},u,\alpha,\ell)
$$
在已付单位环中。第3节对 $f$ 的逆也由 (9) 普通支付，所以没有额外的 $f\ne0$ 开图遗漏。

因此 **$\ell$ 在整个原 $u=\alpha=0$ 商中为单位**。

## 6. 整面唯一恢复与后继分母边界

原 (4) 现在给整面唯一恢复
$$
\boxed{b=-\frac{\ell_0}{\ell},\qquad
b+\frac{\ell_0}{\ell}=\frac{\mathcal L}{\ell}.}
\tag{21}
$$
式 (21) 保留全部普通误差。由 (10) 的头零面反证只支付 $\ell$；并未据此把中间 $f$ 在整面付成单位。

原 $\beta$ 始终在前篇式(43)的同一个首一二次环境中。前篇 (44) 恢复真实 $z$，本篇 (21) 恢复同一个 $b$，原 $J=\beta b+z/2$ 及完整 $\mathsf A,\mathsf D$ 随之保持。所有原 mean 与同一个 $m$ 的节点仍必须逐项满足，不能仅用两个节点各自开平方或把它们当成不同原点。

还有一个后继必须保持的分母区别：$\ell$ 在实际原商为单位，**不代表二次共轭 $\ell'$ 或范数 $\ell\ell'$ 已付**。若把 (21) 代入一个关于 $b$ 的原多项式 $Z$，可直接使用
$$
\ell^{\deg_b Z}Z(-\ell_0/\ell)
$$
清除同一实际头，随后在首一 $\beta$ 二次中取完整余式。这样不需通过二次域逆元制造尚未付款的范数分母。全部误差仍是 $Z$ 的有限差商乘原 $\mathcal L$。

本篇只完成整线性头面排除与整面恢复；整个 $u=\alpha=0$、整个 $u=0$、一般三邻图及原不变子空间问题仍未由本篇排空。没有运行任何新数学来源。
