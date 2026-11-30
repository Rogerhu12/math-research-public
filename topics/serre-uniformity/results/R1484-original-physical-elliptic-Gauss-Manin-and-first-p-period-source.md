# R1484：原物理椭圆族的整 Gauss–Manin、真实 Hasse 提升与首 p 周期余项

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route / root。**已证明下述同一物理族的整连接、字面 Hasse 首 p 源和固定 Frobenius lift 的有限周期余项。** 原实际 Honda/Ω 胶合与 Serre 主目标仍开放。全文纸证。


## 0. 范围与同一原输入

固定原范围
$$
p=12g-1=6k-1>37,\qquad k=2g,\qquad
N=k-1,\qquad m=(p-1)/2=3k-1.
\tag{1484.1}
$$
本文的 $u$ 是下述物理族的模参数，不是原 Igusa 根 $u_I$；写 $z=1-u$。所有特征零多项式、截断和除 $p$ 都先在 $\mathbf Z_{(p)}$ 或 $\mathbf Z_p$ 中进行，再约化。

本文支付同一物理椭圆族的完整连接、节点周期归一、literal Hasse 多项式的真实首 $p$ forcing，以及一个固定 Frobenius lift $u\mapsto u^p$ 的有限有理首 $p$ 周期余项。它不把该 lift 认作原实际 Honda 商的靶参数，不把 ordinary 子线延拓为跨 SS 的整分裂，也不把该新余项认作 R1473/R1477 尚未求出的实际 $u_N$。原 fixed-$P$ 全 Picard 类、全部 node/frame 与 $I/pI$ 仍须同步运输。

## 1. 物理 cubic 与原 b 线

取
$$
E_u:\quad y^2=f_u(x)
=x^3-3zx+z(1+z),\qquad
\omega=\frac{dx}{2y},\quad\eta=x\omega.
\tag{1484.2}
$$
逐项算得
$$
\Delta=-432u^2z^2,\qquad
j=-6912\,\frac{z}{u^2}.
\tag{1484.3}
$$
在 $u=b^{-3}$ 上用实际缩放
$$
X=b^2x,\quad Y=b^3y,\qquad \omega_b=b^{-1}\omega
$$
得到
$$
E_b:\quad
Y^2=X^3+3b(1-b^3)X+(1-b^3)(1-2b^3),
$$
$$
\Delta_b=-432(1-b^3)^2,\qquad
j_b=6912b^3(1-b^3).
\tag{1484.4}
$$
这不是仅比对 $j$：方程和 invariant differential 的整缩放均已展示。在原无穷参数 $t=1/b$，有
$$
u=t^3,\qquad t^6j=-6912+6912t^3.
\tag{1484.5}
$$
因此这里是 R1307/R1394 所用的同一粗 Tate 尖参数关系。完整 ordered full-six 标记、Fermat 满二挠模型及原 $E_0,Q$ 上的 Lamé 标架另由同源结果处理；本文的微分尺度始终是 (1484.2)，不以未定二次 twist 代替它。

## 2. 两行完整 Gauss–Manin 与被积 exact 项

置
$$
\alpha=\frac{2u-1}{6uz},\qquad
\beta=\frac1{6uz},
$$
$$
R_0=-\beta x^2+\alpha x+\frac1{3u},\qquad
R_1=\alpha x^2-z\beta x+\frac12-2z\alpha.
$$
固定 $x$ 微分，有实际有理微分恒等式
$$
\partial_u\omega
=\alpha\omega+\beta\eta+d_x(R_0/y),
$$
$$
\partial_u\eta
=-z\beta\omega-\alpha\eta+d_x(R_1/y).
\tag{1484.6}
$$
例如第一式同乘 $4y^3/dx$ 后，两边都为
$-3x+1+2z$；第二式同样乘通分母并用 $y^2=f_u(x)$ 验证。故在 de Rham 中
$$
\nabla_{\partial_u}
\binom{\omega}{\eta}
=
\begin{pmatrix}\alpha&\beta\\-z\beta&-\alpha\end{pmatrix}
\binom{\omega}{\eta}.
\tag{1484.7}
$$
这里保留了两个 rational primitive；后面的模 $p$ Hasse 提取可据它们证明 exact 项确实消失，不能仅凭一个同阶微分方程猜测 Hasse 提升。

若 $F$ 是 $\omega$ 沿水平 homology 的周期，消去 $\eta$ 给
$$
F''+\frac{1-2u}{uz}F'
+\frac{8u-9}{36uz^2}F=0.
$$
记同一整系数算子
$$
\mathscr P=
36uz^2\partial_u^2+
36z(1-2u)\partial_u+(8u-9).
\tag{1484.8}
$$

## 3. 实际节点的周期与二种 Gauss 写法

在 $u=0$，
$$
f_0(x)=(x-1)^2(x+2).
$$
选定 $y=(x-1)\sqrt{x+2}$ 的支后，
$$
\operatorname{Res}_{x=1}\omega=\frac1{2\sqrt3}.
\tag{1484.9}
$$
因而该 vanishing cycle 的极限周期是
$2\pi i/(2\sqrt3)$。将其除以这个实际常数，得到唯一在 $u=0$ 正则且常项 $1$ 的周期
$$
\begin{aligned}
F(u)
&=z^{-1/6}\,
 {}_2F_1\!\left(\frac16,\frac12;1;u\right)\\
&=z^{1/6}\,
 {}_2F_1\!\left(\frac56,\frac12;1;u\right),
\qquad F(0)=1,\quad F'(0)=\frac14.
\end{aligned}
\tag{1484.10}
$$
第一行由把 $z^{1/6}F$ 代入 (1484.8) 直接得 Gauss 方程；第二行是 Euler 变换。物理周期为这个 $F$ 乘 (1484.9) 的固定节点尺度。

在 $p\equiv11\pmod {12}$ 时，$3$ 是 $\mathbf F_p$ 的平方，故该节点的平方根可取相应未分歧 Hensel lift。即使其 $(p-1)$ 次幂模 $p$ 为 $1$，模 $p^2$ 时也不把实际 $2\sqrt3$ 默换为 Teichmüller 常数。本文以下的 $F/F(u^p)$ 是已明确常项 $1$ 的周期比；恢复物理 Frobenius 标架时必须同时恢复该常数及实际底域 Frobenius。

## 4. 全 formal series 的模 p 周期因子

记
$$
G_A={}_2F_1(5/6,1/2;1;u),\qquad
G_B={}_2F_1(1/6,1/2;1;u).
$$
其系数分别是
$\binom{-5/6}{j}\binom{-1/2}{j}$、
$\binom{-1/6}{j}\binom{-1/2}{j}$，故均 $p$ 整；$F$ 亦然。

Dwork dash 在这里是确切的二循环
$$
(5/6)'=1/6,\quad (1/6)'=5/6,\quad(1/2)'=1/2.
$$
也可完全不用解析定理，直接对 generalized binomial 用 Lucas：
$$
-\frac56=N+p\!\left(-\frac16\right),\qquad
-\frac12=m+p\!\left(-\frac12\right).
$$
因此每个 $j+pa$ 槽给
$$
\overline G_A(u)=J_N(u)\,\overline G_B(u^p),\qquad
J_N={}_2F_1(-N,1/2;1;u)\bmod p.
$$
再用 $1/6=k-p/6$，得到完整恒等式
$$
\boxed{\ \overline F(u)=f(u)\,\overline F(u^p),\qquad
f(u)=z^kJ_N(u),\quad \deg f=2k-1.\ }
\tag{1484.11}
$$
这对全部 formal coefficients 成立，不仅是首 $N$ 个 jet。第二个 Gauss 的首 $p$ 截断也满足
$$
\overline{[G_B]_{<p}}=z^{2k}J_N=z^kf.
\tag{1484.12}
$$
例如它可由 $G_B=z^{1/3}G_A$、$1/3=2k-p/3$ 以及 (1484.11) 得到；右侧次数为 $3k-1=m<p$。

## 5. 字面 Hasse 多项式及其同源辨认

只用 (1484.2) 的实际 cubic 定义整数多项式
$$
H_p(u)=[x^{p-1}]\,f_u(x)^m.
\tag{1484.13}
$$
其完整有限式为
$$
H_p=
\sum_{i=\lceil m/2\rceil}^{2k-1}
\frac{m!(-3)^{2m-3i}}
{i!\,(2m-3i)!\,(2i-m)!}\,
z^{m-i}(1+z)^{2i-m}.
\tag{1484.14}
$$
证明：若三个 cubic 项分别取 $i,j,l$ 次，则
$i+j+l=m,\ 3i+j=2m$，所以
$j=2m-3i,\ l=2i-m$。第 $i$ 项的 $z$ 次数最高为 $i$，惟 $i=2k-1$ 给最高次。该项 $j=1,l=k-1$，故
$$
\deg H_p=2k-1=:d,\qquad
h_d:=[u^d]H_p=
\frac{3m!}{(2k-1)!(k-1)!}\in\mathbf Z_{(p)}^\times.
\tag{1484.15}
$$

现证明 $\overline H_p=f$。特征 $p$ 中写
$$
\omega=\frac{f_u(x)^m\,dx}{2y^p},\qquad
\eta=\frac{x f_u(x)^m\,dx}{2y^p}.
$$
$\partial_u(y^p)=0$，且
$R_i/y=R_i f_u^m/y^p$。对 (1484.6) 的分子提取
$x^{p-1}$ 时，每个 $d_x$ 项都为 $p$ 乘一个 $x^p$ 系数，因而为零。因此
$$
\binom{\overline H_p}{[x^{p-2}]f_u^m}
$$
严格满足 (1484.7)，特别 $\mathscr P\overline H_p=0$。

在 $u=0$，用
$(x-1)^{p-1}=\sum_{j=0}^{p-1}x^j\bmod p$，得到
$$
H_p(0)\equiv 3^m=1\pmod p.
$$
(1484.8) 在 $u=0$ 的第 $j$ 个递推主系数为 $36j^2$，当
$1\le j<p$ 时是单位。故首 $p$ 个系数由常项唯一决定。
由 $\deg H_p<p$ 及 (1484.11)，得到
$$
\boxed{\overline H_p=z^kJ_N=f.}
\tag{1484.16}
$$
这里没有把整 $H_p$ 认成
$z^k{}_2F_1(-N,1/2;1;u)$ 的特征零提升。二者之差除 $p$ 正是首 $p$ 计算必须保留的有限多项式。

## 6. 真正非零的首 p forcing

由 (1484.16) 可以在整多项式环中定义
$$
S_p(u)=\frac{\mathscr P H_p(u)}p\in\mathbf Z_{(p)}[u].
\tag{1484.17}
$$
对次数 $d$ 的最高单项式，$\mathscr P$ 产生 $u^{d+1}$ 的系数为
$$
36d^2+36d+8=4(3d+1)(3d+2)=4p(p-1).
$$
所以
$$
\boxed{\deg S_p=2k,\qquad
[u^{2k}]S_p=4(p-1)h_d,\qquad
[u^{2k}]\overline S_p=-4\overline h_d\ne0.}
\tag{1484.18}
$$
这是所有本范围 $p$ 的实际源单位：物理 cubic 的 literal Hasse 提升不满足模 $p^2$ 的水平周期方程。它只给同一族的首 $p$ forcing，不是原 $\Omega$、旧 $u_N$、$K_4$ 或 whole-MW 行的非零结论。

## 7. 固定 Frobenius lift 的首 p 周期余项

在 $\mathbf Z_p[[u]]$ 定义
$$
\mathcal A_p(u)=\frac{F(u)}{F(u^p)},\qquad
\mathcal B_p(u)=\frac{\mathcal A_p(u)-H_p(u)}p.
\tag{1484.19}
$$
(1484.11) 支付第二式逐系数的整性。写 $F=\sum a_ju^j$，则
$$
[u^j]\mathcal B_p=
\frac{a_j-[u^j]H_p}{p}\quad(0\le j<p),\qquad
[u^p]\mathcal B_p=\frac{a_p-1/4}{p}.
\tag{1484.20}
$$
每个所需有限 jet 因而是原周期的显式有限系数读数，包含真实 $H_p$ 与任取 Jacobi lift 的差。

更完整的微分式也不丢 Frobenius 列。令
$a=36uz^2,\ b=36z(1-2u)$，并在特征零先对
$F=\mathcal A_p F(u^p)$ 用乘积法则。由于
$$
\frac{(F(u^p))'}{F(u^p)}
=pu^{p-1}\frac{F'(u^p)}{F(u^p)},
$$
$$
\frac{(F(u^p))''}{F(u^p)}
=p(p-1)u^{p-2}\frac{F'(u^p)}{F(u^p)}
+p^2u^{2p-2}\frac{F''(u^p)}{F(u^p)},
$$
除 $p$ 后再约化给
$$
\boxed{\mathscr P\,\overline{\mathcal B}_p
=-\overline S_p
-36u^pz\left(\frac{f'}f\right)^p(2zf'-f).}
\tag{1484.21}
$$
这里用的恒等式是
$\overline F'/\overline F=f'/f$，故在 $u^p$ 取值是
$(f'/f)^p$。该项正是首 $p$ 微分时留下的完整 Frobenius 余项，不能只保 $-\overline S_p$。

## 8. Dwork 的真有限 p² 式与全部 SS 分母

仅此节调用外部定理。Dwork, “p-adic cycles”, Publ. Math. IHÉS 37 (1969), §1 Corollary 2、§2 Theorem 2 和 §3 Theorem 3 的 (3.2′)，对
$$
\frac{(5/6)_j(1/2)_j}{(j!)^2}
\quad\longmapsto\quad
\frac{(1/6)_j(1/2)_j}{(j!)^2}
$$
这两个 $p$ 整 dash 周期给
$$
\frac{G_A(u)}{G_B(u^p)}
\equiv
\frac{[G_A(u)]_{<p^2}}{[G_B]_{<p}(u^p)}
\pmod{p^2\mathbf Z_p[[u]]}.
\tag{1484.22}
$$
原文的条件由 §1 Corollary 2 直接覆盖：分母参数全是 $1$，两个正有理上参数均 $p$ 整且非非正整数；dash 周期长度为 $2$，常项为 $1$。本式没有把两上参数的 dash 换回相同参数。

记
$$
A_2=[G_A]_{<p^2},\qquad B_1=[G_B]_{<p},\qquad
C_p(u)=\frac{z^p-(1-u^p)}p\in\mathbf Z[u].
$$
(1484.10) 给精确 Kummer 因子
$$
\mathcal A_p=[z(1-u^p)]^{1/6}\frac{G_A(u)}{G_B(u^p)}.
$$
取常项 $1$ 的根，并用 $6k=p+1$，得到
$$
[z(1-u^p)]^{1/6}
\equiv z^k\left(1-\frac{pC_p(u)}{6z^p}\right)\pmod{p^2}.
$$
因此同一实际周期比有有限有理表达
$$
\boxed{\mathcal A_p\equiv
z^k\left(1-\frac{pC_p}{6z^p}\right)
\frac{A_2}{B_1(u^p)}\pmod{p^2}.}
\tag{1484.23}
$$

为了把所有 SS 极显写，定义整多项式
$$
\mathcal N_p=
\frac{(z^{p+k}-p z^kC_p/6)A_2
-z^p H_p B_1(u^p)}p.
\tag{1484.24}
$$
分子逐系数被 $p$ 整除：模 $p$ 的 Lucas 首两块给
$\overline A_2=J_N(u)\overline B_1(u^p)$，再用 (1484.16) 即可。由 (1484.12)、(1484.23)，
$$
\boxed{\overline{\mathcal B}_p=
\frac{\overline{\mathcal N}_p}
{z^{p(2k+1)}J_N(u)^p}\in\mathbf F_p(u).}
\tag{1484.25}
$$
等号先在 $u=0$ 的形式展开中成立，因分母常项为 $1$，从而唯一确定所示有理函数。它给的是所有 finite SS 分母的同一有限表达；在 $uz\ne0$ 的 SS 点极阶至多 $p$。这里 $J_N(0)=1$，$J_N(1)=(1/2)_N/N!$ 是单位；Gauss 方程在其余有限点正则，若 $J_N,J_N'$ 同时为零，则逐次微分至次数 $N<p$ 迫多项式为零。因此这些 SS 根确均简单。$z=0$ 的退化/扭曲边界也保在分母中，未予删除。此式不称分子在每个 SS 点非零，不把有理 first-$p$ row 变成跨 SS 的整 unit-root splitting。

## 9. 对原任务的可消费结论与未付接口

现已可直接消费：

- 物理微分 $\omega=dx/(2y)$ 的两行整连接、两 rational primitive 与真正 cusp 尺度；
- 同一完整周期的模 $p$ 因子 $f=\overline H_p$，以及实际 literal Hasse lift 的非零首 $p$ forcing (1484.18)；
- 固定 $u\mapsto u^p$ 的首 $p$ correction 的有限系数式、带 Frobenius 极的微分式与完整有限有理式 (1484.20)–(1484.25)。

接回原 fixed-$P$ reader 时，仍须把这个 lift、实际 Honda quotient 的 $u'$、物理 Hodge frame 与原 $\Omega$/Čech/node 三者同步比较。特别保留 R1477 的实际 $B,L$ 高 Hodge 共振、R1473 的旧 $u_N$ 及完整 $I/pI$；(1484.18) 的单位不能代替它们的实际收缩。

本篇全部为纸面推导与原作者定理核对，没有执行数学程序或扩大旧 $59/71/83$ 探针。

### 来源定位

- 原实际 cusp / 满层周期入口：R1198 §1–3；R1275 的标记 Lamé 与 primitive；R1307 的原无穷参数；R1473、R1477 的真实首 $p$ 范围。
- Dwork 原文：https://www.numdam.org/item/PMIHES_1969__37__27_0.pdf ，printed pp. 36–42，尤其 §1 Corollary 2、Theorem 2、Theorem 3 (3.2′)。
- 同一 Dwork ratio 的现代原研究文记号核对：M. Asakura, “New p-adic hypergeometric functions and syntomic regulators”, JTNB 35 (2023), introduction (1.1)–(1.2)：https://numdam.org/item/10.5802/jtnb.1250.pdf 。本篇采用原 Dwork 的两周期参数与精度，不移植其它 hypergeometric family。
