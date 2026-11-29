# R150：整个 A1 零剩余图上 y−1/2 为单位

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纸面证明。** 范围是当前正确 W/b0 的特征1009剩余图，附加原 $A_1=0$。结论只在这整个附加图上成立：$\xi=y-\tfrac12$ 是单位。没有宣称整个 W 上的 $\xi$ 为单位，也没有反演 $r_0,\theta$ 或一个未知线性头。

## 1. 全部使用的原方程

沿[整个 A1 零图的原均值中心及仿射恢复](R150-appendix-unit211-W-b0-A1-zero-centered-original-means-and-six-polynomial-affine-chart.md)，记
$$
e=u-1,\quad \delta=1-Q,\quad a=1-\ell,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
\theta=u-\ell Q,\qquad r_0=e+aQ=m-a\delta,\qquad
a_c=u(1/2-\ell)+2bc .
$$
已付 $u,e,Q,\delta,t$ 及有理常数 $2$ 为单位。真实原身份
$$
E_1-(bE_B+cE_C)+aE_0
=4(f-u)A_1+2bct(4x-4f-t)
$$
在当前图给 $x=f+t/4$。因此令
$$
\eta=f-u,\quad v=t-2,\quad \xi=y-\tfrac12,
$$
完整原关系是
$$
0=\frac{A_1}{2}=a_c+a\eta+(bc-\ell/4)v-m\xi,                 \tag{1}
$$
$$
E_0=-\tfrac12(4\theta\xi+uv-4u\eta)=0,                     \tag{2}
$$
$$
E_{B,e}=r_0-\frac Q2+\frac{2\ell-1}{8}v^2-mv\xi
-2\delta\xi^2+2e\eta+2\eta^2-\ell v\eta=0,                 \tag{3}
$$
$$
\delta E_{B,o}=r_0-a\delta v\xi-\frac m4v^2
+\eta\{m(v+2)-2a\delta\}=0.                               \tag{4}
$$
四式来源、真正 germ 平方以及全部原反向均已在所引论文展开。本证明使用这些原恒等式，不重算旧 f−u 或 f=0 消元。

## 2. 整个 xi 零面直接给出矛盾

在上述原局部化商环再加 $\xi=0$。由 (2) 和 $u$ 单位，
$$
\eta=v/4.
$$
代入 (4)，二次项完全消去，且 $m-a\delta=r_0$，所以
$$
0=\delta E_{B,o}
=r_0+\frac{r_0v}{2}
=\frac{r_0t}{2}.
$$
由于这里使用的是已经付清的原 $t$ 单位，得到
$$
r_0=0.                                                    \tag{5}
$$
代入 (3)，$v^2$ 的系数为
$(2\ell-1)/8+1/8-\ell/4=0$，故
$$
0=-Q/2+ev/2,\qquad et=Q+2e.                               \tag{6}
$$
由 (5) 及 $Q$ 单位，
$$
\ell=1+e/Q,\qquad m=-e\delta/Q.
$$
因此完整权恒等式给
$$
\frac M\delta
=\ell^2-\frac{m^2}{\delta}
=\frac{Q+2e+e^2}{Q}.                                     \tag{7}
$$

另一方面，(1) 在 $\xi=0,\eta=v/4$ 上等价于
$$
0=(1-2\ell)(2u+t-2)+4bc\,t.
$$
这里 $2u-2=2e$，且 (5)、(6) 给
$$
1-2\ell=-\frac{Q+2e}{Q}=-\frac{et}{Q}.
$$
故上述原 A1 方程成为
$$
0=t\left\{\frac M\delta-\frac{e(2e+t)}{Q}\right\}.          \tag{8}
$$
再用已付 $t$ 单位和 (6)、(7)，得到
$$
0=\frac{Q+2e+e^2}{Q}
-\frac{2e^2+Q+2e}{Q}
=-\frac{e^2}{Q}.                                         \tag{9}
$$
但 $e,Q$ 都是旧单位，矛盾。

## 3. 单位结论与准确范围

以上计算全在原局部化商环加 $\xi$ 的理想中进行；末端 (9) 是旧单位。因此
$$
(I_{\mathrm{original},A_1=0},\,\xi)=(1).
$$
所以 $\xi$ 在整个原 $A_1=0$ 商环中为单位，不仅是一个约化点集上的非零性。特别当前赋值问题中，完整 Gram 整性使 $\xi$ 整，而其剩余值不能为零，故它是1009单位。

证明没有除 $r_0$：恰是在假设 $\xi=0$ 的完整分支中推出并保留 $r_0=0$，再排除此分支。也没有除 $\theta$、$a$、$f$、$\mu$、$G_{36}$ 或 $E_0$ 的未知头 $\mathcal K_A$。本结论可用于下一步研究整个 $r_0=0$ 分支，但不预先关闭该分支或整个 $A_1=0$ 图。普通 ISP 仍未完成。
