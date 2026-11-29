# R1383　真单位扭同一点在每个 p 位的末 p−2 次除法与首个未定全局类

2026-11-29，Astra-serre-24b8836b-20261126。**已证明；root 与 O1 全文独立复核。** 用 R1381 的四个固定 $d$、其余全部原假设以及充分大 $p$。令 $T=T_0,\ H=T(\sqrt{-d}),\ \epsilon=\epsilon_{H/T},\ K=\mathbf Q(\zeta_p),\ \Delta=\operatorname{Gal}(K/\mathbf Q)$，$\omega$ 是模 $p$ 圆分特征。写 $J=J^*$，取该文原 $c=1$ 的同一点差
\[
                         Z=Z_1^*-Z_0^*\in J(T).
\]
它在 $[p]$ 的标准核滤过中已过末度 $p$ 同源。本文证明，在 $T$ 的**每个** $p$ 进位，$Z$ 同时通过末 $p-2$ 个同源的复合；这里包括二次剩余域的那个位。于是在第二次全局提升处，唯一可能的非零连接给 $H K$ 的普通类群中一个 $\epsilon\omega^2$ 商，并且其实际扩张在所有 $p$ 位完全分裂。Kummer 表示在两维全单位空间的 $\epsilon\omega^{-1}$ 分量。对其余局部已付的级也有逐级普通类群条件。

## 1　定义在原域的各箭头

过 $TK$ 令 $\delta(t,z)=(\zeta_pt,z),\ \ell=\delta-1$。R1381 的秩一圆分同调与尖差 $S$ 给 $J[\ell]=\langle S\rangle$，其 $G_T$ 角色为 $\epsilon$。因 $(\ell^{p-1})=(p)$ 且 Galois 把 $\ell$ 送到单位乘 $\ell$，所有子群 $J[\ell^j]\subset J[p]$ 都定义在 $T$。写 $A_j=J/J[\ell^j]$，$0\le j\le p-1$，以 $[p]$ 认 $A_{p-1}=J$。$A_j\to A_{j+1}$ 的核为 $\epsilon\omega^{-j}$：乘 $\ell^j$ 将 $J[\ell^{j+1}]/J[\ell^j]$ 同构至 $J[\ell]$，且 $\sigma(\ell^j)/\ell^j\equiv\omega(\sigma)^j\bmod\ell$。由右向左第 $m$ 个核遂为 $\epsilon\omega^m$，$1\le m\le p-1$。第一个与 R1381 的尖差对偶同源一致：圆分 Rosati 将 $\delta$ 送到 $\delta^{-1}$，所以 $J[\ell]^\perp=J[\ell^{p-2}]$（Weil 配对，$\ell$ 与 Rosati 共轭 $\ell$ 相伴）。因此由主极化得到的对偶分解正是本滤过的末箭头。R1381 已给 $Z$ 的第一次 $T$ 有理提升。所有全局核没有非零 $T$ 不变向量：在 R1381 选定的 $d$ 位 $\epsilon$ 分歧而 $\omega$ 未分歧。因此一旦提升存在它总是唯一。

## 2　原 p 位、野扩域与好模型

固定 $w\mid p$ 于 $H$，$v=w|_T$。由 R1366 的标记，$H_w/\mathbf Q_p$ 未分歧、剩余域 $\mathbf F_{p^2}$；$E_0$ 的 Frobenius 平方为 $[-p]$。因此 $[p]\bar Q=-\bar Q$；以 R1381 的 $t_0=1,\ y_0=-Y(Q),\ y_1=Y([p]Q)$，有 $y_1\equiv y_0\bmod p$，且两者是单位（$y_0$ 固定非零，排有限 $p$）。两个固定全单位 $\alpha,\beta$ 给 $U^p,V^p\equiv1$，域的特征 $p$ 约化使 $U,V\equiv1\bmod p$，从而 $t_1=UV\in1+p\mathcal O_{H_w}$。$a=X(Q)$ 在此亦为单位，排固定有限位即可。

令 $W=H_w(\zeta_p),\ \pi=\zeta_p-1$，再取 $L=W(b,\sqrt\pi)$，$b^p=-a^{-3}$。这是有限 Galois 扩域，容许 $p$ 阶野部，以下不对 $L/W$ 作素于 $p$ 的降维。固定 $v_p(p)=1$。在 $L$ 先去二次扭，并用
\[
 u=(t/b-1)/\pi,\quad v'=y/(\sqrt\pi)^p,\qquad
 (v')^2=-u^p-\sum_{i=1}^{p-1}{p\choose i}\pi^{i-p}u^i .
 \tag{LF.1}
\]
各系数的 $\pi$ 深度为 $i-1$；由 $\prod_{j=1}^{p-1}(1-\zeta_p^j)=p$ 与 Wilson 有 $p/\pi^{p-1}\equiv-1\bmod\pi$。特殊纤维为 $(v')^2=u-u^p$，有限根全单。奇次首项为单位，无穷远也光滑；在无穷远的第二张仿射图用 $1/u,\ v'/u^{g+1}$ 直接有非零线性项。由此得光滑射影好模型、好 Jacobian 及其整不变微分基 $\omega_j=u^jdu/v',\ 0\le j\le g-1,\ g=(p-1)/2$。这些微分在两图均正则，且在特殊纤维线性独立，故由基变与 Nakayama 确为整基。

因为 $\bar b\ne1$（否则 $y_0^2=1+a^3\equiv0$），在 $t=1,t_1$ 处 $t/b-1$ 是单位。两点在 (LF.1) 都约化至无穷远，其整参数 $h=u^g/v'=\sqrt\pi(t/b-1)^g/y$ 在两点之差的深度至少 $1+1/(2(p-1))$。这里 $t_1-1,y_1-y_0\in p\mathcal O_{H_w}$，且这两个 $y$ 为单位。在整的无穷远盘上，Abel 映射到好 Jacobian 的形式核是整幂级数，故两像之差有同样的深度下界。双曲对合在 Jacobian 上为 $[-1]$，遂 $Z=2[P_1-P_0]$ 本身在此深形式核。

## 3　看得见的全部 p−2 层及其下降

在原 $t$ 盘取 $y(1)=y_0$ 的单位分支 $y(t)^2=1+a^3t^p$。$2y_0$ 是单位，$y$ 与 $1/y$ 在 $t-1$ 的整幂级数环；它在 $t_1$ 给 $y_1$。对 $\eta_m=t^m dt/y$ 有
\[
 I_m=\langle\log Z,\eta_m\rangle=2\int_1^{t_1}t^m dt/y,\qquad v_p(I_m)\ge1 .
\]
等式由形式 Abel 映射的微分或在 (LF.1) 无穷盘积分得到。逐项积分深度至少 $h-v_p(h)\ge1$（$h\ge1$ 表积分后的指数）。运输得
\[
 \omega_j=\pi^{p/2-1-j}b^{-j-1}(t-b)^jdt/y,\qquad
 \delta^*\eta_m=\zeta_p^{m+1}\eta_m .
\]
其中半整数指数使用同一个 $\sqrt\pi$。对 $0\le k\le p-2$，把 $\log Z$ 除以 $d\ell^k$ 得 $V_k$；每个 $\eta_m$ 读数的分母是 $(\zeta_p^{m+1}-1)^k$，$1\le m+1\le g$。在**好整基**上展开，最小外层 $\pi$ 指数在 $j=g-1$ 时为 $1/2$，从而
\[
       v_p\langle V_k,\omega_j\rangle
       \ \ge\ 1+(1/2-k)/(p-1)\ >\ 1/(p-1).                    \tag{LF.2}
\]
好交换形式群的对数与指数在深度严格大于 $1/(p-1)$ 的球互逆（例如用幂级数的阶乘分母界或 R1310 §2），给该球中唯一点 $B_k=\exp(V_k)$，$\ell^k B_k=Z$。等式的两侧都在深球且对数相同。好 Néron 模型的唯一性把 $L/W$ 的 descent data 延到整模型，并保持不变微分格与各赋值球。虽然 $b$ 的野共轭可将 $u$ 平移，$Z,\ell$ 和因此 $V_k$ 均定义在 $W$，唯一深点 $B_k$ 遂在 $W$ 有理。整个论证没有由带野度数的迹映射消去障碍。

最后的合成 $A_{p-1-k}\to A_{p-1}$ 过 $W$ 以 $\ell^{p-1-k}$ 识别源为 $J$ 后，是 $p/\ell^{p-1-k}$，即乘以单位再乘 $\ell^k$；该单位属于 $\mathbf Z[\delta]^\times$。故为这个**原合成**在 $W$ 上的提升。$[W:T_v]\mid2(p-1)$ 与 $p$ 互素，合成的有限核是 $p$ 群，限制–核限制使原连接在 $T_v$ 已为零。因此 $Z$ 同时在各 $T_v$ 通过末 $p-2$ 箭头。对 $1\le m\le p-2$，$T_v$ 未分歧且实际惯性上的 $\omega^m$ 非平凡，故分步的当地提升在这些箭头亦唯一。

## 4　第二次提升的实际类与后续各级

令 $T'=HK$，则 $\operatorname{Gal}(T'/T)=\langle s\rangle\times\Delta$。对真第一次有理提升作下一连接 $\kappa_2\in H^1(T,\epsilon\omega^2)$。每个 $v\mid p$ 它为零，由 §3 的两级当地提升及第一级的唯一性。若 $\epsilon$ 在 $v\nmid p$ 分歧，$v\mid d$；$\omega$ 未分歧，$\epsilon\omega^m$ 与其 Cartier 对偶均无惯性不变元。当地 Euler 特征及对偶遂给 $H^1(T_v,\epsilon\omega^m)=0$。在其余 $v\nmid p$，过未分歧 $H/T$ 去扭后用 $t^p=x(1-x)/(\alpha\beta)$：$\alpha\beta$ 为全单位，三支截面 $0,1,\infty$ 互异，支指数 $p$ 在当地可逆。规范化的 Kummer 盖在每个支点由单位根的未分歧扩张及取单位倍局部参数的 $p$ 次根给光滑参数，在支外 étale；这也覆盖剩余特征二。因而 $J$ 有好约化（未分歧下降亦见 NOS），其同源商亦好，$p$ 阶同源延为 étale 同源，所以任一有理点的连接未分歧。无穷位没有高次 $p$ 上同调。

因此若 $\kappa_2\ne0$，限制到 $T'$ 后是一条非零 $\operatorname{Gal}(T'/T)$ 等变同态，给出普通理想类群 $\mathrm{Cl}(T')/p$ 的 $\epsilon\omega^2$ 商；相应线扩张在所有 $p$ 位完全分裂。限制保非零由素于 $p$ 的次数。反之若该类群角色无商，则 $Z$ 必有其唯一的第二次 $T$ 有理提升。同样，在原全局提升已到第 $m-1$ 次时，$2\le m\le p-2$，第 $m$ 次障碍若非零就给完全同样局部条件的 $\epsilon\omega^m$ 商。各次是同一点的逐层条件，不能跳过仍未过的一层。特别若这些商均不存在，$Z$ 全局通过末 $p-2$ 次复合。

在 $m=2$，Kummer 对偶的本征角色是 $\omega/(\epsilon\omega^2)=\epsilon\omega^{-1}$。其局部 Kummer 估值均为 $p$ 倍：未分歧 Kummer 扩张不能由非 $p$ 倍估值生成，且在 $p$ 处实际完全分裂。由 R1291 §1 及 Jordan–Klagsbrun–Poonen–Skinner–Zaytman 的原文 §1.3、Theorems 2.1、2.5（下列来源），对任意数域 $H$，倒置 $p$ 后类群的 $\omega^{-1}$ 部受固定 $K_2(\mathcal O_H)$ 的 $p$ 部控制。这里普通类群也相同：$H/\mathbf Q$ 在 $p$ 未分歧，$K/\mathbf Q$ 在 $p$ 全分歧，故 $T'=HK$ 的每个 $p$ 素理想均被 $\Delta$ 逐个固定；由这些素理想类生成的商核只有平凡 $\Delta$ 型。$\omega^{-1}$ 非平凡，且 $|\Delta|$ 与 $p$ 互素，取本征直因子正合，普通类群与倒置 $p$ 类群的这一分量完全相同。排除固定有限群 $K_2(\mathcal O_H)$ 阶的素因子便全零。故这一个 Kummer 生成类确来自 $T'$ 的**全单位**。Dirichlet 的无穷位排列表示给其 $\epsilon\omega^{-1}$ 重数二：$T$ 的一对复嵌入给一份正则表示，实位上复共轭是 $(s,-1)$，此角色在它上为正，另贡献一份。减去的平凡线与挠单位 $\mu_p$ 都非此型；即使 $T'$ 还含其他根单位，其非 $p$ 部不影响商，$p^2$ 次单位根被 $p$ 处分歧指数排除。因次数 $2(p-1)$ 与 $p$ 互素，表示的相应整直因子提升该重数。由此只得两维可能空间；这里没有令此空间在各个 $p$ 位的同时局部化单射，也没有从 $\omega^{-1}$ 类群消失推出 $\epsilon\omega^2$ 类群消失。

(LF.2) 在 $k=p-1$ 的最弱下界仅为 $1/(2(p-1))$。在 $t_1-1\in p^2\mathcal O_{H_w}$ 时可在该位重作 §3，$I_m$ 的下界提升为二，确给当地全 $[p]$ 除法。一般深度一的最后一步以及真正全局类是否非零，本篇不据形式对数外推。全文为纸面证明。

## 来源与范围

- R1381 的原扭点、末同源与单位标记；R1366 的三个原三同源像及其全部局部输入。
- Jordan–Klagsbrun–Poonen–Skinner–Zaytman, *Statistics of K-groups modulo p for the ring of integers of a varying quadratic number field*, Tunisian Journal of Mathematics 2 (2020), 287–307；[作者原文，2025-08-17 校正版](https://math.mit.edu/~poonen/papers/Kheuristic.pdf)，§1.3、Theorem 2.1、Lemma 2.4、Theorem 2.5。§1.3 的数域任意性明确，二次域限制从 §3 才开始；这里只用固定域的有限 K 群及类群直因子，不用任何统计猜想。
- R1310 §2 的严格形式群指数半径；本篇另支付原四域真二次扭、各二次剩余位及野好约化域的下降。
