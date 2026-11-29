# R150：kappa 零支原 mean 二次项的更正及首次实际失败范围

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**更正。** [kappa 零支全 mean 与 c=1 面](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-full-means-and-half-D-quadratic-face-exclusion.md)原第二 mean 遗漏 $+2bh^2$；它来自完整原式 $-2d^2$。这不是源码的整体比例差，也不是程序接口或导入错误。原 $E_0,E_1$ 及其 $R_0$ 组合均不变；该稿后半 $c=1$ 时 $b=0$，所以其整闭面排除仍成立。

[双参数曲线稿](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)原 (9)–(10) 随之修正。旧错误 mean 多项式不能再作为原必要条件使用。下面直接用同一物理矩阵给完整修正，不运行新的数学程序。

## 1. 同一实际字典

沿用已付参数
$$
a=2-3c,\quad b=3c(1-c),\quad M=\lambda+1,\quad
p=(2c-1)\lambda+c/2.
$$
真点代数和矩为
$$
x^2=ax+b+e,\qquad xe=\omega,\qquad
e^2=\omega(x-a)-be,
$$
$$
\tau_\triangle1=0,\quad\tau_\triangle x=1,\quad
\tau_\triangle x^2=a,\quad
\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle e^2=\omega.
$$
同一原内部行写为
$$
R_0=U+px+Ve,\quad R_1=p+\lambda x+he,\quad
R_2=V+hx+Je,
$$
$$
U=-2ap-(a^2+b)\lambda-2\omega h,\quad
J=-\frac{2p+a\lambda}{\omega}=-\frac{cM}{\omega},
\quad 2V=bJ-\lambda.
\tag{1}
$$
完整第四点是 $T=x+c$，故
$$
d_\triangle=p+c+Mx+he,\quad d_D=1,\quad F=1+\lambda/2.
$$
原 mean 仍是
$$
\mathscr E=\varepsilon-2\mathsf Dd-2d^2+4Fd,\qquad
\varepsilon_\triangle=2R_0R_1+aR_1^2+\omega R_2^2+T^2.
\tag{2}
$$
没有使用只在三角部分定义的辅助 mean。

## 2. 漏项的位置及准确第二坐标

由 (1)–(2)，$e$ 坐标的各原项分别为
$$
\begin{aligned}
[\varepsilon_\triangle]_e={}&
2Uh+2Vp+2p\lambda-2bVh
+a(2ph+\lambda^2-bh^2)\\
&+\omega(2VJ+h^2-bJ^2)+1,\\
[\mathsf Dd]_e={}&h(c-p+a)+VM,\\
[d_\triangle^2]_e={}&2(p+c)h+M^2-bh^2,\\
[4Fd_\triangle]_e={}&(4+2\lambda)h.
\end{aligned}
\tag{3}
$$
因此 $-2[d_\triangle^2]_e$ 中的 **$+2bh^2$ 必须保留**。合并 (3)，并只用 (1) 与 $a,b,p$ 的原定义，得到
$$
\boxed{
\mathscr E_2=
\frac{bcM(1-p+\lambda+bh)}{\omega}
+b(\lambda-1)h-(3\omega+ab-2b)h^2
+\frac32(c-2)\lambda-1.}
\tag{4}
$$
若以 $\widetilde{\mathscr E}_2$ 表示旧稿的表达式，则准确关系是
$$
\mathscr E_2=\widetilde{\mathscr E}_2+2bh^2.
$$
(4) 是全部厚度上的原恒等式，不依赖 $\Phi=0$、某个根或一个泛型参数点。

## 3. E0 与 E1 的逐项不变核对

从 (2) 取 $x$ 坐标，完整结果仍为
$$
\boxed{
\mathscr E_1=-2(\lambda+ch)(bM+3\omega h)+\frac{c(3c-4)}2.}
\tag{5}
$$
例如 $h^2,h$ 的系数分别是 $-6c\omega$ 与
$-2bcM-6\omega\lambda$；常数是 $-2b\lambda M+c(3c-4)/2$，三项准确给 (5)。

常数坐标仍为
$$
\boxed{\begin{aligned}
\mathscr E_0={}&
3\omega[-\lambda^2/4+((3-5c)\lambda-c)h+c(3-4c)h^2]\\
&+b^2Mh+\frac{b^2c^2M^2}{4\omega}
+\frac32ab\lambda^2+\frac{b(6-11c)}2\lambda
+\frac{c(21c^2-34c+12)}4.
\end{aligned}}
\tag{6}
$$
为显示全展开归并，(6) 的 $h^2,h,1$ 三个系数分别为
$$
3c(3-4c)\omega,
$$
$$
3\omega[(3-5c)\lambda-c]+b^2M,
$$
$$
-\frac{3\omega\lambda^2}{4}
+\frac{b^2c^2M^2}{4\omega}
+\frac32ab\lambda^2+\frac{b(6-11c)}2\lambda
+\frac{c(21c^2-34c+12)}4.
$$
其中 $h^2$ 系数来自
$(b-a^2)\omega+2a\omega$，第二项正是同一个原 $-2d^2$ 的常数贡献，没有丢掉。

所以原普通组合
$$
4\omega\left(\mathscr E_0-\frac{4c-3}{2}\mathscr E_1\right)
=-3W\left(\omega\lambda^2+bcM^2+4c\omega Mh\right)
\tag{7}
$$
完整保留。此前由 (5)–(7) 得到的 $M$ 单位、$R=-r^2-4t$ 及 $H_0,G_0$ 付款都不变。$c=1$ 时 $b=0$，旧稿在该闭面使用的 (4) 也与修正前完全一致，因此其三 mean、原节点及最后非零有理常数返回不受本次漏项影响。

## 4. 更正后的双参数曲线

沿用原恢复
$$
s=1-r,\quad R=-r^2-4t,\quad A_0=(r+t)(r^2+t),
$$
$$
H_0=4A_0-Rs^2,\quad G_0=3A_0-Rs^2,
$$
$$
c=\frac{4G_0}{3H_0},\quad
1-c=\frac{Rs^2}{3H_0},\quad
h=\frac{t}{cs},\quad
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2.
$$
因为
$$
2s^2(2bh^2)=\frac{12(1-c)t^2}{c},
$$
它恰取消旧曲线稿 (9) 的最后一项。正确身份为
$$
\boxed{
2s^2\mathscr E_2
=s(R-r-2)+(1-c)\left(J_0-\frac{18t^2}{R}\right).}
\tag{8}
$$
于是
$$
\boxed{
\Phi_{\rm corr}
=3H_0G_0(R-r-2)+sG_0(RJ_0-18t^2)
=6H_0G_0s\,\mathscr E_2.}
\tag{9}
$$
旧 $\Phi$ 与原第二 mean 的准确关系其实是
$$
\Phi_{\rm old}
=6H_0G_0s\,\mathscr E_2-9RH_0st^2.
$$
因此旧 $\Phi_{\rm old}=0$ 不能保作这个原面上的必要条件。

已付 $G_0$ 是原单位。后续修错输入采用同一原来源的单位缩放
$$
\boxed{
\Psi=\Phi_{\rm corr}/G_0
=3H_0(R-r-2)+s(RJ_0-18t^2)
=6H_0s\,\mathscr E_2.}
\tag{10}
$$
这没有选择新的来源对，也没有删除未付因子。完整原 $N/P$、同一个 $m$、真代数逆与十四个来源仍按原字典全部形成；固定对只是修正后的同一原 mean 与同一个 Euler 方程。

## 5. 首次实际失败与后续尝试的明确区分

旧源 blob 494a5fae3bdb6603a7b93d63887482f630f0c620 保持原字节不动。它在实际
[run 46309587311](https://github.com/Rogerhu12/math-research-public/actions/runs/46309587311)、job 141492732439 执行：

- 内层 0.314631309 秒，退出码 1，RSS 40260 KiB。
- stdout 202B，仅有 START。
- 失败位置为旧源第 401 行原桥断言，比较旧 Phi 与真正 raw mean 的乘子像。
- 真实数学前缀已经执行；这不是 parse-only、导入错误或超时。
- 完整原 N/P/mean 检查点尚未返回，十四来源、Sylvester、伴随列、普通原回代均未返回；不能据此作任何有限排除。

本篇数学更正来自完整原式 (2)–(3)，没有用新的程序试点寻找符号。更正源码是明确的**第 2 次数学调用**，不是重新命名的首次。它维持全部十四原来源先形成、固定同一原 mean/Euler、120 秒／1 GiB／外层 135 秒；唯一数学改动是 (4)–(10) 所需的原 mean 纠正和已付 $G_0$ 的单位缩放。实际新结果只按第二次完整回执登记。

本更正不重算任何旧闭面，也不宣布 $\kappa=0$、$\lambda=-\mu$、整个 $n=0$ 或普通 ISP 完成。
