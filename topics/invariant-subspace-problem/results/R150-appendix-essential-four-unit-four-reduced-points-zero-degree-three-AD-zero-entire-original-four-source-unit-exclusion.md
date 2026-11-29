# R150：三邻非零矩图的整个 AD 零面由原四来源普通单位返回排空

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明；新的唯一精确首轮已经完整返回。** 在 essential-four、四个约化单位活动点与一个零点的原物理分支中，若零点恰邻 $A,B,C$，$m\ne0$，则整个 $G_{AD}=0$ 面为空。本结论包含参数的所有代数根及非约化厚度。它不宣称完整 K4、另一 AB 缺边轨道、一般 R150 或普通 Hilbert 不变子空间问题已解决。

## 1. 全图的原来源恢复

使用[整个 AD 零面的漂移单位与单参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-drift-unit-and-single-parameter-source.md)。该纯证明在同一个原局部化商中，先由原 $A$ 节点和二节点三矩身份支付 $d_A-2F$；随后由全部四 mean 的准确两因子关系消去其中一个**已经支付为单位**的因子。没有先取根或删除分母零面。整个原图因此满足

$$
u^2=\eta=\frac{z(z^2-2)}{z+2}.
$$

令 $A=z^2-2$、$L=z^2+z-4$。原权准确为

$$
a=-\frac{z(z-1)^2(z+2)}{2AL},\quad
d=\frac{(z-2)(z+1)}{2A},
$$

$$
b=\frac{(z-1)(z+2)}{2L}
+\frac{(z^2-3)(z+2)}{2AL}u,\quad
c=\frac{(z-1)(z+2)}{2L}
-\frac{(z^2-3)(z+2)}{2AL}u .
$$

以下多项式的每一个因子都已在原商中付为单位：

$$
\boxed{U=z(z-1)(z+1)(z-2)(z+2)(z^2-2)(z^2+z-4).}
\tag{1}
$$

这里只作已经支付的原齐次尺度变换 $G\mapsto G/e$，其中 $e=G_{BC}$。同一个原 Gram 为

$$
\bar G=
\begin{pmatrix}
0&X&Y&0\\X&0&1&D_+\\Y&1&0&D_-\\0&D_+&D_-&0
\end{pmatrix},
$$

$$
X=X_0-X_1u,\quad Y=X_0+X_1u,\quad
X_0=\frac{z^4-z^3-3z^2+z+4}{2z(z-1)A},\quad
X_1=\frac{z^2-3}{2(z-1)A},
$$

$$
D_\pm=\frac1{2A}\pm\frac{u}{2\eta}.
\tag{2}
$$

$(1)$ 支付全部有理分母；$u^{-1}=u/\eta$。程序只在 $\mathbb Q(z)\oplus u\mathbb Q(z)$ 内加乘，不反演一般二次环境元素。

## 2. 四条来源确实属于同一个原理想

记 $\beta(r)=r(r-\tfrac12)$、$\gamma(r)=r(r-\tfrac12)(r-1)$。第一源为

$$
\begin{aligned}
\Phi={}&\gamma(a)
 [\gamma(b)X^3+3\beta(b)cX^2Y+3b\beta(c)XY^2+\gamma(c)Y^3]\\
&+3\beta(a)[\gamma(b)cX^2+2\beta(b)\beta(c)XY+b\gamma(c)Y^2]\\
&+3a[\gamma(b)\beta(c)X+\beta(b)\gamma(c)Y]+\gamma(b)\gamma(c).
\end{aligned}
\tag{3}
$$

它准确是 $\Lambda(E_{ABC}^3)/e^3$。若完整活动二次式写为 $E=E_{ABC}+X_D L_D$，则未取商有

$$
\Lambda E^3=\Lambda E_{ABC}^3
+3d\Lambda(E_{ABC}^2L_D)
+3\beta(d)\Lambda(E_{ABC}L_D^2)
+\gamma(d)\Lambda L_D^3.
\tag{4}
$$

这里须保原零点的第三矩：其三个原矩为 $(0,0,1)$，故完整六次 Euler 为 $Q_{\mathrm{node}}=\Lambda E^3+P(U)$，而原零点三次源 $\mathcal C_w=P(U)$。所以活动 Euler 是准确普通差 $\Lambda E^3=Q_{\mathrm{node}}-\mathcal C_w$，没有删除零点贡献。式 (4) 后三项是原 $D$ 的三个普通节点来源，或其原三角组合；$U_D=0$ 时相应混合项准确消失。由此 (3) 明确返回原六次 Euler、$\mathcal C_w$ 与三个 D 来源。这里只除旧单位 $e^3$。

另三源使用完整 (2) 及原定义

$$
\mathsf D=\bar G\operatorname{diag}(a,b,c,d),\quad
\mathbf d=\mathsf D1,\quad F=\tau\mathbf d/2,
$$

$$
P(W)=\tfrac12[\tau W^3-3(\tau W)(\tau W^2)+2(\tau W)^3],
$$

$$
N(W)=\tfrac12\tau((\mathbf d-F1)W^2)
-(\tau W)\tau(\mathbf dW)+F(\tau W)^2+\tfrac14\tau(W\mathsf DW).
\tag{5}
$$

对所有四个实际列形成 $P_i,N_i$，包括 $\tau(W\mathsf DW)$，再置

$$
\Psi_i=4N_i^3-(\tau P)P_i^2.
$$

原 $H_i=N_i+mU_i^2$、$\mathcal C_i=P_i+U_i^3$ 给

$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i,\quad
\mathcal F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i=N_i^3+m^3P_i^2.
$$

原零点矩给

$$
\tau P+4m^3=\tau\mathcal C-2\mathcal C_w-3mE_w,
$$

于是每个 $\Psi_i$ 有显示的原多标签来源

$$
\Psi_i=4\mathcal F_i-P_i^2(\tau\mathcal C-2\mathcal C_w-3mE_w).
\tag{6}
$$

唯一输入固定顺序为

$$
f_0=\Phi,\quad f_1=\Psi_A,\quad
f_2=\Psi_B+\Psi_C,\quad f_3=(\Psi_B-\Psi_C)/u.
\tag{7}
$$

$u\mapsto-u$ 在同一个真实 Gram 上交换 B、C，故四式属于 $\mathbb Q(z)$。程序先形成完整二次环境表达式，再实际检查应消失的奇偶系数，不提前删除项。

## 3. 唯一实际执行与精确普通返回

源码和完整输入在提交 7e60852431b8d581fdc0411951b8f7694a3c6a7f 登记，通用唯一驱动在 df6a690ab3d5db292eeade759c06b4755abadeb5 登记。执行固定使用后者的不可变内容：

- [首次源码](../notes/2026-11-29-AD-zero-onecurve-original-euler-three-node-four-source-unit-8542.py)，12382 B，SHA256 0dc77d35c5c092ee5045cbb8f35ae1333f79ee445a94141cd131db414aea5587。
- [完整输入与普通来源](../notes/2026-11-29-AD-zero-onecurve-original-euler-three-node-four-source-unit-8542-input.md)，6683 B，SHA256 02255588969fb75de74d5337300ae3a9c3ceae085c1f4d9c198c692063d0f1db。
- [唯一驱动](../notes/2026-11-29-registered-first-local-driver-8542.py)，SHA256 aa02b1f370f875000d4c47e005ac4925e7f742ecc5d989fce3bc5b35391360e9。

实际运行 [GitHub Actions 46281943508](https://github.com/Rogerhu12/math-research-public/actions/runs/46281943508)，job 141405882337，attempt 1。唯一调用名 ISP-8542-20261129-AD0-onecurve-3665-first。2026-11-29 16:04:48.106221 至 16:04:48.220614 UTC，实测 0.114222123 秒，退出码 0，峰值 RSS 36416 KiB。原预算仍为 120 秒/1 GiB，外层 135 秒；Python 3.12.14、python-flint 0.9.0。此前本地请求在创建执行进程前被拒，没有成为数学运行；此 Actions 是唯一数学执行。

写 $f_i=n_i/d_i$，其中分子分母互素、$d_i$ 首一。完整返回的次数为：

| 原来源 | 分子次数 | 分母次数 |
|---|---:|---:|
| $\Phi$ | 5 | 8 |
| $\Psi_A$ | 22 | 29 |
| $\Psi_B+\Psi_C$ | 23 | 27 |
| $(\Psi_B-\Psi_C)/u$ | 20 | 25 |

四个实际 $d_i$ 均经与 (1) 的 gcd 逐层精除证明只含已付因子，每一步都普通乘回。随后同一次固定四输入 Euclid 完整形成并乘回

$$
g=\sum_{i=0}^3 h_i n_i,\qquad
\boxed{g=(z-2)(z+1)^4.}
\tag{8}
$$

没有只检验 gcd 次数。$(8)$ 全部因子已在 (1) 支付，预注册目标取 $U^{\deg g}=U^5$。程序实际作普通精除 $U^5/g$，形成

$$
A_i=\frac{U^5}{g}h_i d_i\in\mathbb Q[z],
$$

并再次在**原四个有理函数**中完整返回

$$
\boxed{U^5=\sum_{i=0}^3 A_i f_i.}
\tag{9}
$$

终端状态为 ORDINARY_PAID_UNIT_RETURN，完整四来源乘回标志为真。最终 $A_0$ 次数 48，其余三个 $A_i$ 恰为零；这个结论来自已经生成并处理全部四源后的真实返回，没有省源或改变执行顺序。

该乘子的有限定义也可直接读为：因 $n_0$ 与 $g$ 同为五次，$n_0=\kappa g$，其中 $\kappa$ 是其非零有理首项；因此 $A_0=(U^5/g)d_0/\kappa$ 是普通多项式。(9) 由同一源码的精确恒等式检验实际完成，未另外执行或重放 Euler。

## 4. 全厚度结论与输出保存范围

将 (3)–(7) 的原标签代入 (9)，便得到原理想中的旧单位 $U^5$。所有在整图恢复与四来源形成时出现的分母都有已经显示的旧单位来源。因此局部化的原商为零；清除这些旧分母就是普通原理想的单位正倍数证书。这里不需选任何复根，不需取 radical，也没有遗漏 $g$ 中 $(z+1)^4$ 的厚度。

因此整个三邻、$m\ne0$ 的 AD 缺边轨道排空；允许的 B、C 标签交换给同一轨道的其余代表。AB 缺边轨道与完整 K4 必须按其自己的原来源处理，不由本篇的符号替换自动关闭。

运行 stdout 为 3777 B，SHA256 53d8a44b6b6a3e8390c26fb2628bc2749f3d24f0c961f2b6c6eacafb2560b1e8；stderr 为 0 B，SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。四源返回只生成临时文本，按根规15不把可重算乘子、证书或输出另存入仓库/Release；本篇保数学结论、准确来源、参数、run 与输出身份。完整 R150 与普通 ISP 仍未完成。
