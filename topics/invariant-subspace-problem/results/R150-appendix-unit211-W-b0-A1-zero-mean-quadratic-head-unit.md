# R150：整个 A1 零图的均值二次退化面 Dm=0 已排除

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纸面证明。** 当前正确 W/b0 的1009剩余图附加原 $A_1=0$ 后，
$$
\mathcal D_m:=1-2\ell+4bc
=a^2-\frac{m^2}{\delta},\qquad a=1-\ell
$$
是单位。这里 $\mathcal D_m$ 是新命名的均值二次头，不是先前物理 Gram 判别量 $D$。本证明在整个 $\mathcal D_m=0$ 商环中给出旧单位矛盾，保留全部其它头零面和非约化可能性。

## 1. 原中心方程及两个完整化简

使用[原 A1 中心六原图](R150-appendix-unit211-W-b0-A1-zero-centered-original-means-and-six-polynomial-affine-chart.md)中的同一恢复。记
$$
e=u-1,\quad \delta=1-Q,\quad a=1-\ell,\quad m=u-\ell,
\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
\theta=u-\ell Q=m+\ell\delta,\quad
r_0=e+aQ=m-a\delta=\theta-\delta,
$$
$$
\eta=f-u,\quad v=t-2,\quad \xi=y-\tfrac12,\quad
a_c=u(1/2-\ell)+2bc .
$$
本图已付 $u,e,Q,\delta,m,M,bc$ 和 $2$ 为单位。原 $t$ 单位已经用于得到 $x=f+t/4$，此后完整原中心关系为
$$
0=A_1/2=a_c+a\eta+(bc-\ell/4)v-m\xi,                         \tag{1}
$$
$$
0=E_0=-\tfrac12(4\theta\xi+uv-4u\eta),                      \tag{2}
$$
$$
E_{B,e}=r_0-Q/2+(2\ell-1)v^2/8-mv\xi-2\delta\xi^2
+2e\eta+2\eta^2-\ell v\eta=0,                              \tag{3}
$$
$$
\delta E_{B,o}=r_0-a\delta v\xi-mv^2/4
+\eta\{m(v+2)-2a\delta\}=0.                                \tag{4}
$$

定义
$$
Z=um-a\theta,\qquad H=a\delta u-m\theta,\qquad d=2\ell-1 .
$$
由 (2) 的 $u$ 单位，$\eta=v/4+\theta\xi/u$。在 (3)、(4) 中代入后，逐项合并得到
$$
E_{B,e}=r_0-Q/2+2e\eta-\frac Zu\,v\xi
-\frac{2QM}{u^2}\xi^2,                                   \tag{5}
$$
$$
\delta E_{B,o}=r_0(1+2\eta)-\frac Hu\,v\xi.                 \tag{6}
$$
其中只使用
$$
a\theta-um=-Z,\qquad \theta^2-\delta u^2=-QM.
$$
例如 (3) 的 $v^2$ 系数
$(2\ell-1)/8+1/8-\ell/4$ 为零，剩余混合项系数为
$-m+a\theta/u=-Z/u$；$\xi^2$ 项为
$2(\theta^2-\delta u^2)/u^2$。式 (6) 使用 $m-a\delta=r_0$，全部原常数保留。

另外，(1)、(2) 给完整线性关系
$$
\frac Zu\,\xi=a_c+\frac{\mathcal D_m}{4}v.                  \tag{7}
$$
从权定义可直接得到两个恒等式
$$
Z=4bc\,r_0-\theta\mathcal D_m,\qquad
H=M-\delta u d.                                          \tag{8}
$$
第一式亦由 $\ell\theta-um=M$ 与 $r_0=\theta-\delta$ 推出。它们没有除任何新头。

## 2. 整个 Dm 零面上各个必要单位的来源

在原局部化商环加 $\mathcal D_m=0$，得到
$$
m^2=\delta a^2,\qquad M=\delta d,\qquad 4bc=d.              \tag{9}
$$
因为 $m,\delta$ 为旧单位，$a$ 在这个分支上为单位，显示逆为
$\delta a/m^2$。同样 $d=4bc$ 是旧单位。

由于 $a-m=1-u=-e$，
$$
r_0=m-a\delta=m-\frac{m^2}{a}
=\frac{m(a-m)}a=-\frac{me}{a}.                             \tag{10}
$$
所以 $r_0$ 在这个完整分支上自动为单位。此处是由 (9) 得到的原恒等式；没有以 $r_0\ne0$ 额外删支。

还由 (9) 得
$$
a_c=u(1/2-\ell)+2bc=-ed/2.
$$
用 (7)、(8)、(10)，
$$
Z=dr_0,\qquad
\xi=\frac{ua_c}{dr_0}=-\frac{ue}{2r_0}=\frac{ua}{2m}.       \tag{11}
$$
再由 (2)，
$$
v=4\eta-\frac{2a\theta}{m}.                               \tag{12}
$$
这是整个零面上的准确原恢复；$\eta$ 仍是自由待约束变量。最后，(8)、(9) 给
$$
H=\delta d-\delta ud=-e\delta d=-eM.                       \tag{13}
$$

## 3. 两条完整均值只剩线性关系，合并给旧单位矛盾

将 (9)–(13) 代入 (5)、(6)，分别得到
$$
\frac{\delta E_{B,o}}{r_0}
=1+2\eta-\frac d2v=0,                                    \tag{14}
$$
$$
\frac{E_{B,e}}e
=1-\frac{dQ}{e}+2\eta+\frac d2v=0.                         \tag{15}
$$
分母 $e,r_0$ 均已在本分支支付。例如 (5) 的混合项成为
$de\,v/2$，二次常项成为 $-Qd/2$，从而
$r_0-Q/2-Qd/2=r_0-\ell Q=e-dQ$；没有丢掉常数项。

相加 (14)、(15) 给
$$
4\eta=\frac{dQ}{e}-2.                                    \tag{16}
$$
把 (12)、(16) 代回 (14)，且用 $1-d=2a$，得到
$$
0=1+4a\eta+\frac{da\theta}{m}
=d\left(1+\frac{aQ}{e}+\frac{a\theta}{m}\right).             \tag{17}
$$
括号中的量也有完整原化简。由 $\theta=m+\ell\delta$、(9)、(10)，
$$
\begin{aligned}
em+aQm+ae\theta
&=mr_0+ae\theta\\
&=-\frac{m^2e}{a}+aem+\frac{e\ell m^2}{a}\\
&=em(a-m)=-e^2m.
\end{aligned}
$$
所以
$$
1+\frac{aQ}{e}+\frac{a\theta}{m}=-e.
$$
式 (17) 因而是
$$
0=-de.
$$
但 $d=4bc$ 与 $e$ 都是旧单位，矛盾。

## 4. 当前结论与下一完整原接口

所有计算发生在原局部化商环加 $\mathcal D_m$ 的理想中，末端为旧单位。因此
$$
(I_{\mathrm{original},A_1=0},\,\mathcal D_m)=(1).
$$
$\mathcal D_m$ 在整个 A1 零图中是单位，结论包含非约化纤维；完整整性又使该图上的实际赋值为1009单位。

本证明只使用完整真均值和 A1/E0 的原关系。它没有执行数学源，没有重算已冻结的 f0 目标，也没有把 $\mathcal D_m$ 误作物理 $D$。结合已付的整个 A1 图 $r_0$ 单位，(1)、(2) 可在不除其它新头的情况下恢复同一 $\eta$ 上的 $v,\xi$。后续可据此构造首一二次原环境；本篇不预记该环境的投影、原域返回或整个 A1 图空性。
