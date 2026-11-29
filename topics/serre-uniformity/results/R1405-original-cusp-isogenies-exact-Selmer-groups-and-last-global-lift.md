# R1405　全部循环商的两端 Selmer 群、原尖差与最后一步全局除法

2026-11-29。**已证明。** 取 R1366、R1381、R1400 与 R1404 的同一四个固定 $d$、同指标单位标量 $c=1$ 的真实点、固定 $S_3$ 域 $H=\mathbf Q(A_d[2])$ 及充分大 $p\equiv5\bmod6$。对全部 $p-2$ 个正属循环商 $C/H$ 同时成立下述结论。取 $J=\operatorname{Jac}(C)$，以 $O_0,O_1,O_\infty$ 记 $x=0,1,\infty$ 上唯一的尖，$S=[O_0-O_\infty]$。置
$$
             \phi:J\longrightarrow A=J/\langle S\rangle,\qquad
             \psi=\phi^\vee:A^\vee\longrightarrow J ,
$$
后式用 $J$ 的主极化。则
$$
 \operatorname{Sel}_{\phi}(J/H)=\operatorname{Hom}(\operatorname{Cl}(H),\mathbf F_p)=0,\qquad
 \operatorname{Sel}_{\psi}(A^\vee/H)=\mathcal O_H^\times/\mathcal O_H^{\times p}
                                   \simeq\mathbf F_p^2.                \tag{MU.1}
$$
第二群的两维都由 $J(H)$ 中的指定点差 $[B_C-O_1],[O_0-O_1]$ 实现。故 $\phi$ 在全局有理点满射，$\Sha(J/H)[\phi]=\Sha(A^\vee/H)[\psi]=0$。对原 $D=[P_C-B_C]$，若 $[p]$ 的末 $p-2$ 条箭头已经有全局提升，则 $D\in pJ(H)$。在每个 $w\mid p$，R1404 的同一 $D$ 在 $H_w$ 的**同一个**未分歧 $p$ 次扩域中可被 $p^s$ 除，$s=v_p(\log_{E_0}([p+1]Q))-1$。以下用原三个尖及一个剩余域有限对数证明这两端的精确局部像。

## 1　真实尖差的 Miller 读数

写 $x=\alpha u^p,\ t=u^a v^b$，其中 $1\le a,b<p,\ a+b\not\equiv0\bmod p$，则
$$
     C:\ t^p=(x/\alpha)^a((1-x)/\beta)^b,\quad B_C=(\alpha,1),\quad
                \beta=1-\alpha.
$$
$\alpha,\beta$ 是 R1366 的固定全单位。商在三个尖全分歧，三个 $O_i$ 均 $H$ 有理。$\operatorname{div}(x)=p(O_0-O_\infty)$，且 $S$ 非零，否则存在一阶函数而正属曲线有理。以 $\delta:t\mapsto\zeta_p t$，$\ell=\delta-1$ 记实际圆分作用；其 $J[\ell]$ 阶 $p$，故就是 $\langle S\rangle$。在由 $[p]$ 诱导的 $A\to J$ 之前正要通过核为此线的 $\phi$。对偶 $\psi$ 的核由 $S$ 认定为 $\mu_p$。

在任一特征零扩域 $F/H$，$\psi$ 的连接在主极化下是 $[p]$ 连接与 $S$ 的 Weil 配对。由此其 Miller 函数是 $x$，可按下式选符号。对与 $O_0,O_\infty$ 错开的 $F$ 有理零次除子 $D'$，其读数为 $x(D')\bmod F^{\times p}$，闭点值取剩余域范数。具体在代数闭包选 $E$ 与函数 $g$ 使 $pE=D'+\operatorname{div}(g)$，用移动引理令所需支撑错开。则
$$
        \big(x(E)/g(O_0-O_\infty)\big)^p=x(D')
$$
由 Weil 互反成立，取其伽罗瓦差正给与 $S$ 的配对（取反约定只将整图取负）。曲线有 $F$ 有理点 $B_C$，故 $J(F)$ 各点均可用有理除子表示，再用 Riemann–Roch 移动支撑。于是这些读数给出整个局部或全局 Kummer 像。

## 2　所有 p 位的正向估值界

固定 $w\mid p$，$K=H_w$ 未分歧二次、$k=\mathbf F_{p^2}$。对任一闭点 $R$，用正整数值群归一化其剩余域 $M=K(R)$ 的赋值 $v_M$。若 $v_M(x)>0$，则 $p\,v_M(t)=a\,v_M(x)$。若 $v_M(x)<0$，则 $v_M(1-x)=v_M(x)$，故 $p\,v_M(t)=(a+b)v_M(x)$。两个权在模 $p$ 均非零，遂 $v_M(x)\in p\mathbf Z$。其范数满足
$$
       v_K(N_{M/K}(x(R)))=[k_M:k]v_M(x(R)),
$$
因此任一上述 $x(D')$ 的 $K$ 赋值被 $p$ 整除；代表类可取单位。这个方向包括分歧闭点，并未把范数的系数换成 $[M:K]$。

## 3　单位的两个残余坐标全由原曲线点取满

记 $[c]$ 为剩余元素 $c\in k^\times$ 的 Teichmüller 提升。对 $v\in\mathcal O_K^\times$ 写
$$
    q(v)=\frac{v/[\,\bar v\,]-1}{p}\bmod p .
$$
$K$ 未分歧、$p$ 奇，由主单位对数和 Teichmüller 部上的 $p$ 次幂双射，$q$ 给 $\mathcal O_K^\times/\mathcal O_K^{\times p}\simeq(k,+)$。置 $C_0=a q(\alpha)+b q(\beta)$。对任一 $z\in k\setminus\{0,1,a/(a+b)\}$，选 $t$ 为使 $\bar t^p=\overline{(x/\alpha)^a((1-x)/\beta)^b}$ 在 $\bar x=z^p$ 成立的 Teichmüller 单位。在该剩余点，右边的 $x$ 导数为单位，因 $a-(a+b)z^p\ne0$。Hensel 给 $x\in\mathcal O_K^\times$，遂有 $R_z=(x,t)\in C(K)$。

令 $\eta=q(x),\ \xi=q(1-x)$，所以 $x\equiv[z]^p(1+p\eta)$、$1-x\equiv[1-z]^p(1+p\xi)\bmod p^2$，右端的 $\eta,\xi$ 可任取整提升。由 $x+(1-x)=1$ 及曲线方程，
$$
    z^p\eta+(1-z^p)\xi=L(z),\qquad a\eta+b\xi=C_0,\qquad
                          L(Z)=\sum_{j=1}^{p-1} Z^j/j .
$$
第一式因为 $[1-z]\equiv1-[z]\bmod p$，这两数之 $p$ 次幂模 $p^2$ 相同，而 $(1-Z^p-(1-Z)^p)/p$ 是整系数多项式，模 $p$ 恰为 $L(Z)$。第二式因 $q(t^p)=0$。故
$$
              \eta=F(z)=\frac{C_0(1-z^p)-bL(z)}{a-(a+b)z^p}.
                                                                    \tag{MU.2}
$$
$[R_z-B_C]$ 的 Miller 坐标为 $F(z)-q(\alpha)$；以下证明它们在 $\mathbf F_p$ 上张成全 $k$。

若否，所有 $F(z)$ 位于 $k$ 中一条仿射 $\mathbf F_p$ 直线，故存在 $h\in k^\times,\ c\in k$ 使 $F(z)^p-hF(z)=c$ 对上述所有 $z$ 成立（直线方向为 $v\ne0$ 时取 $h=v^{p-1}$）。写 $D_0(Z)=a-(a+b)Z$。在 $k$ 上 $z^{p^2}=z$，于是清分母后下式在至少 $p^2-3$ 个元素上为零：
$$
\begin{split}
 &(C_0^p(1-Z)-bL(Z)^p)D_0(Z)^p\\
 &\quad-h(C_0(1-Z^p)-bL(Z))D_0(Z)-cD_0(Z)^{p+1}.
\end{split}                                                        \tag{MU.3}
$$
先取这个多项式模 $Z^{p^2}-Z$ 的真正余式。在 $-b(LD_0)^p$ 中唯一可能的 $p^2$ 次项降到 $Z$，其余该项的次数至多 $p^2-p$；其外所有项的次数至多 $p+1$。所以余式次数至多 $p^2-p$，必须恒零。可是 $2\le j\le p-1$ 的 $Z^{jp}$ 系数只能来自 $-b(LD_0)^p$，等于
$$
                    -b\left(\frac a j-\frac{a+b}{j-1}\right).
$$
括号的分子为 $-a-bj$，至多一个这样的 $j$ 使其消失，矛盾。故 Miller 像给出全体单位类。

在局部 Tate 对偶下，对偶同源的 Kummer 像是准确正交补。参见 K. Česnavičius，*p-Selmer growth in extensions of degree p*，Appendix B，Proposition B.1（对任意局部域上的 Abel 簇及对偶同源）。[作者原文](https://www.math.uni-bonn.de/people/kestutis/selmer-growth.pdf)。在 $\ker\phi=\mathbf Z/p,\ \ker\psi=\mu_p$ 的这对系数上，局部类域论将配对识别为局部特征在 $K^\times$ 上的取值。因此 $\phi$ 的整个局部像恰为未分歧特征直线，$\psi$ 的整个局部像恰为单位二维空间。这里不需先约定某个实际末级连接非零。

## 4　两个外层全局 Selmer 与两个实际生成点

对任一有限 $w\nmid p$，原对角 Fermat 光滑射影模型有好约化，因为它的三个系数是单位且 $p$ 可逆；非尖 $D_\Lambda$ 在每个几何纤维作用自由（轴外稳定一个齐次点迫另两非零坐标的角色相同，即一条被排除的尖惯性线）。商因此也是光滑射影曲线，$J$ 好约化；阶 $p$ 的同源与其对偶在该位好模型间为有限 étale。局部 Kummer 像等于未分歧子群：在剩余有限域上 Lang 定理给连通 Abel 簇一阶上同调为零，故每个剩余核的一阶类都由剩余点实现，光滑性可提升点。在 $\mu_p$ 侧，这就是估值为 $p$ 倍的单位类；在常值 $\mathbf F_p$ 侧是所有未分歧特征。$H$ 无实位。结合 §§2–3，$\operatorname{Sel}_\phi$ 正是 $\operatorname{Hom}(\operatorname{Cl}(H),\mathbf F_p)$，对四个固定 $H$ 的充分大 $p$ 为零。$\operatorname{Sel}_\psi$ 是在各有限位赋值均为 $p$ 倍的全局 Kummer 类。由 $p\nmid h(H)$，可除去一个全局 $p$ 次幂得到全单位。$H$ 有三个复位对，单位秩为二，且 $\mu_p(H)=1$，遂得 (MU.1)。

在全局 $\psi$ 连接中，$[B_C-O_1]$ 的读数为 $\alpha$，因 $x(O_1)=1$。再取 $am+pn=1$，$z_0=t^m x^n$ 是 $O_0$ 的整阶一局部参数，即使 $m$ 或 $n$ 为负亦然。在该处
$$
           x/z_0^p=(\alpha^a\beta^b)^m(1-x)^{-bm}.
$$
所以 $[O_0-O_1]$ 的 Miller 类为 $(\alpha^a\beta^b)^m$。具体可把 $O_0-O_1$ 加一主除子移至与 $O_0,O_\infty$ 错开，所取函数在 $O_0$ 阶 $-1$，于 $O_\infty$ 阶零。对 $x$ 与此函数用 tame-symbol 互反，$O_0$ 的因子在模 $p$ 次幂后仅留下上述首单位，$O_\infty$ 处因 $\operatorname{ord}(x)=-p$ 只贡献 $p$ 次幂；$O_1$ 的值为一。符号亦为 $p$ 次幂。两读数以加性类写是 $[\alpha]$ 与 $[\alpha]+(b/a)[\beta]$。

固定全单位 $\alpha,\beta$ 在模根单位后独立：六个交比中取三循环 $\alpha\mapsto1/\beta,\ \beta\mapsto-\alpha/\beta$，故其所生成的格稳定。若秩至多一，三循环在该格上平凡，第一关系给 $[\alpha]=-[\beta]$，第二给 $[\alpha]=2[\beta]$，迫二者均挠；但 $H$ 唯一二次子域为 $\mathbf Q(\sqrt{-d})$，并且 $H$ 非阿贝尔，故其根单位只有 $\pm1$，而 $\alpha$ 是六个互异交比之一。两单位生成固定有限指数子格，因此对充分大 $p$ 其像是单位模 $p$ 的基；$b/a\ne0$，两真点差读数也正是基。由同源 Selmer 标准正合列得开头的两个 $\Sha$ 核消失；在 $\phi$ 侧更有 $A(H)=\phi J(H)$。

## 5　回到原点的最后一步

写 $\phi_{p-2}:A=J/J[\ell]\to J$ 为 $[p]$ 的末 $p-2$ 箭头，故 $\phi_{p-2}\phi=[p]$。若原 $D$ 在 $H$ 有该复合的提升 $Y\in A(H)$，则由上一节 $Y=\phi R$ 有 $R\in J(H)$，从而 $pR=D$。R1404 所用 $1\le j\le p-2$ 的各先前核在 $H$ 无非零不变量（可用任一 $p$ 位的圆分惯性），所以这个 $Y$ 正是该点的全局唯一先前提升。此结论对每个固定商分别成立。

在局部，R1404 真给 $Y_w\in A(H_w)$ 使 $p^{s-1}\phi_{p-2}Y_w=D$。$\phi$ 连接在 §§2–3 的未分歧直线中，唯一未分歧 $p$ 次扩域 $N_w/H_w$ 杀掉这条线，故可取 $R_w\in J(N_w)$ 满足 $\phi R_w=Y_w$，即 $p^s R_w=D$。$N_w$ 对同一 $w$ 的全部商通用。R1387 已给其中一个双曲商在指定 $w$ 的临界除点需要非平凡未分歧扩域；本篇不将各非双曲商的实际 Frobenius 标量视为已知。两个外层的精确 Selmer 群与原点的末步提升均未估计中间同源的全部 Selmer 群。全文纸面，无数学程序。