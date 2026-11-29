# R1406　所有非零标量的真实循环商、两端 Selmer 及各商的非挠有理点

2026-11-29。**已证明。** 取 R1366 同一四个固定 $d$、充分大的同指标原完幂 $B_p=Z^p>1$、$p\equiv5\bmod6$ 且在 $\mathbf Q(\sqrt{-d})$ 惰性。令 $H=\mathbf Q(A_d[2])$，仍用实际三同源原像 $Q$ 及固定全单位 $\alpha=\lambda(-Q),\,\beta=1-\alpha$。本篇取 (TU.5) 的**任意非零**全局标量 $c\in\mathbf F_p^\times$。在这四域的同指标分支，R1378 已排除充分大 $p$ 的 $c=0$，所以以下结论覆盖所有尚存同指标标量。

对真正加权 Fermat 曲线的每一个正属循环商 $C$，记 $J=\operatorname{Jac}(C)$、$S=[O_0-O_\infty]$、$\phi:J\to J/\langle S\rangle$、$\psi=\phi^\vee$ 并用主极化识别 $J^\vee=J$。全局 $\phi$-Selmer 群为零，$\psi$-Selmer 群恰为 $\mathcal O_H^\times/\mathcal O_H^{\times p}$。两维都由该商上的指定 $H$ 有理点差实现，其中 $[P_C-O_1]$ 是非挠点，并在首个 Miller 连接中与有理尖挠线独立。特别原完整曲线的 Jacobian 在 $H$ 上秩至少 $p-2$，在 $H(\zeta_p)$ 上秩至少 $(p-1)(p-2)$。证明保留 $c\ne1$ 时实际系数及其原点，没有给不存在的 $(1,1)$ 基点赋值。

## 1　原系数、原点与每条商

选 $1\le c_0\le p-1$ 代表 $c$。R1366 (TU.5) 确定同一对 $U,V\in H^\times$，
$$
     x_1=\lambda([p]Q)=\alpha^{c_0}U^p,\qquad
     1-x_1=\beta^{c_0}V^p .
$$
$H$ 不含 $\mu_p$，故这两个根一旦存在即唯一。于是
$$
      \mathcal F_c:\quad \alpha^{c_0}u^p+\beta^{c_0}v^p=1,\qquad
                            P=(U,V)\in\mathcal F_c(H).
$$
若代表 $c_0$ 增加 $jp$，把 $u,v$ 分别乘 $\alpha^{-j},\beta^{-j}$ 即给保持原点及 $x=\alpha^{c_0}u^p$ 的同构。采用射影光滑紧化。在 $\mu_p^2$ 的 $p+1$ 条几何直线中，三个尖惯性线对应的商为有理直线。其余 $p-2$ 条用非零权 $(a,b)$ 的零核表示，取 $1\le a,b<p$ 且 $a+b\not\equiv0\bmod p$。过 $H$，圆分作用对两坐标乘同一标量，所以每个线子群及商图 $\pi_\Lambda$ 都在 $H$ 定义。取 $t=u^a v^b$，原商光滑紧化的方程与点为
$$
       C:\quad t^p=(x/\alpha^{c_0})^a((1-x)/\beta^{c_0})^b,\qquad
                      P_C=(x_1,U^aV^b).
$$
三个 $x$ 尖各全分歧，$O_0,O_1,O_\infty$ 均 $H$ 有理，$g(C)=(p-1)/2$。以下直接以 $O_1$ 作点差参考。

## 2　两端 Selmer 的局部量词仍完整

$x$ 的除子为 $p(O_0-O_\infty)$，故 $\psi$ 连接的 Miller 读数是 $x$，闭点用范数，如 R1405 §1。$w\nmid p$ 时完整对角曲线三个系数皆单位，非尖线在所有几何纤维自由作用，$C$ 与 $J$ 皆好约化。两端同源有限 étale，有限域 Lang 定理使两个局部像等于其完整未分歧子群。

$w\mid p$ 时 $H_w$ 未分歧二次，剩余域 $k=\mathbf F_{p^2}$。R1405 §§2–3 的单位证明对这里的两个系数同样成立，有两处量词须指出。第一，闭点 $v(x)>0$ 时 $p v(t)=a v(x)$，$v(x)<0$ 时 $p v(t)=(a+b)v(x)$，因为系数 $\alpha^{c_0},\beta^{c_0}$ 仍为单位。故所有范数的估值为 $p$ 倍。第二，写 $q(y)=(y/[\,\bar y\,]-1)/p\bmod p$。对每个 $z\notin\{0,1,a/(a+b)\}$，令 $\bar x=z^p$，仍先选 $t$ 为配合的 Teichmüller 单位，再用单位 $x$ 导数 Hensel 提升。这给实际 $R_z\in C(H_w)$。对 $\eta=q(x),\xi=q(1-x)$ 仍有
$$
 z^p\eta+(1-z^p)\xi=L(z),\qquad
 a\eta+b\xi=c_0\big(a q(\alpha)+b q(\beta)\big),\qquad
                       L(z)=\sum_{j=1}^{p-1}z^j/j .
$$
后一式右边只换了固定的剩余常数。在 R1405 (MU.3) 的证明中该常数任意：若 $\eta$ 的全部值在仿射 $\mathbf F_p$ 直线，得到至少 $p^2-3$ 个根且余式次数至多 $p^2-p$，而 $2\le j\le p-1$ 的 $Z^{jp}$ 孤立系数 $-b(a/j-(a+b)/(j-1))$ 不能全零。故这些 $\eta$ 不在任何仿射直线。它们由 $[R_z-O_1]$ 的读数实现，因 $x(O_1)=1$，已张成全部两维单位类。因此 $\psi$ 在 $w$ 的局部像恰为全单位类，$\phi$ 的像由同源局部 Tate 对偶恰为未分歧特征线。

所有有限位合并后，$\operatorname{Sel}_\phi(J/H)=\operatorname{Hom}(\operatorname{Cl}(H),\mathbf F_p)$，对固定 $H$ 的充分大 $p$ 为零。$\operatorname{Sel}_\psi((J/\langle S\rangle)^\vee/H)$ 由各处估值被 $p$ 整除的 Kummer 类组成；$p\nmid h(H)$ 使其正是全单位模 $p$ 次幂。四个 $H$ 均无实位且有三个复位对，单位秩二。

## 3　两个实际生成点与非挠性

对 $[P_C-O_1]$ 的全局 Miller 类为 $[x_1]=c[\alpha]$，方括号在此用加性 Kummer 记法。对尖差 $[O_0-O_1]$，取 $am+pn=1$ 的整数 $m,n$；$O_0$ 处参数 $z_0=t^m x^n$ 的阶为一。由原系数直接有
$$
       x/z_0^p=(\alpha^{c_0 a}\beta^{c_0 b})^m(1-x)^{-bm}.
$$
R1405 §4 的 tame-symbol 互反把这个首单位与 $x(O_1)=1$ 配对，给其 Miller 类 $c([\alpha]+(b/a)[\beta])$。R1405 同节已证固定 $\alpha,\beta$ 的像生成固定指数单位子格，故对充分大 $p$，两者的 Kummer 类是全单位空间的一组基。由于 $c$ 与 $a,b$ 均非零，本节两个真点差读数也是一组基。这同时证明两个外层的 $\Sha$ 核都消失。

为区别新点与挠，过 $H(\zeta_p)$ 令 $\ell=\delta-1,\ \delta(t)=\zeta_p t$。$J[p]$ 是 $\mathbf F_p[\ell]/(\ell^{p-1})$ 自由秩一模，因为圆分作用满维，$p$ 进 Tate 格在圆分 DVR 上自由秩一。$J[\ell]=\langle S\rangle$ 的尖差在 $H$ 有理；对 $1\le j\le p-2$，由 $\sigma(\ell)/\ell\equiv\omega(\sigma)\bmod\ell$，$J[\ell^{j+1}]/J[\ell^j]$ 的角色为 $\omega^{-j}$。任一 $H_w$ 的圆分惯性取满，这些级均无不变量，故 $J(H)[p]=\langle S\rangle$。于是整个 $H$ 有理扭群的 $p$ 部为循环群，素于 $p$ 的挠在 Miller 连接中为零。所以所有有理挠的连接像至多一维，而上面非零的尖差已给该一维。$[P_C-O_1]$ 的类独立，必非挠。实际上 $H$ 有理的循环 $p$ 主挠也不能有阶 $p^2$：否则任一阶 $p$ 的有理尖差都是 $p$ 倍，Miller 类将为零。

## 4　完整 Jacobian 中的各商

对每条非尖 $\Lambda$，把非挠点 $[P_C-O_1]$ 沿 $\pi_\Lambda^*$ 拉回完整 $\operatorname{Jac}(\mathcal F_c)$。$\pi_{\Lambda*}\pi_\Lambda^*=[p]$，不同线的交叉 $\pi_{\Lambda'*}\pi_\Lambda^*$ 为零。确实在代数闭包上先再拉回 $\pi_{\Lambda'}^*$，得到 $\Lambda'$ 的甲板元素之和；它们在 $C_\Lambda$ 上遍历整个循环甲板群，总和经有理直线商而在 Jacobian 上为零。$\pi_{\Lambda'}^*$ 有限核，故原复合同源映射为零。于是各商拉回的这 $p-2$ 条有理线在 $H$ 上独立。在 $H(\zeta_p)$ 上，每条线上的非挠点可作用实际 $\mathbf Q(\zeta_p)$ 生成秩至少 $p-1$ 的子空间，因为任一非零圆分整元都作同源，不能杀非挠点；相同的各商投影仍将不同线分开。这给出摘要两个下界。

这些结论不要求 $c=1$ 的固定基点 $B_C=(\alpha,1)$，也未将 $[P_C-O_1]$ 当成该情形的 $[P_C-B_C]$。秩下界仍作用于随 $p,c$ 改变的指定曲线；本篇未为这些 Jacobian 给一致秩上界。全文纸证，无数学程序。