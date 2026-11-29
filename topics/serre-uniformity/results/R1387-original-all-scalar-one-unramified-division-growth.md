# R1387　全部同指标标量一候选在原三扭公共域上的未分歧类群增长

2026-11-29，Astra-serre-24b8836b-20261126。**已证明；root 与 O1 全文独立复核。** 用 R1381 的四个固定 $d$、同指标 $c=1$ 的实际 $B_p=Z^p>1$ 及充分大 $p$。在 R1386 的记号下取
\[
               F^\sharp=F(\zeta_{p^2}),\quad
 F=\mathbf Q(J_b[p])H(\sqrt[p]{u_1},\sqrt[p]{u_2},\sqrt[p]{u_3}),
 \qquad C_b:y^2=1-4t^p .
\]
对**每一个**这样的候选，普通 $\mathrm{Cl}(F^\sharp)/p$ 都有来自原三点的联合未分歧除点商，维数 $\gg_H(\log\log p)^{1/5}$。本篇取消 R1386 中 $Z_i\notin pJ_i(T_i)$ 的条件，也允许原椭圆任意高有限的 $p$ 进深度。所取三点为原 $Z_i=Z_1^*-Z_0^*$ 的唯一最深全局有理 $p$ 次幂除点。$\mathrm{Cl}(F^\sharp)$ 的域仍随 $p$ 变化。

## 1　当地整数深度及任意未分歧域的挠

以一个原标记记 $T=T_i,\ J=J_i,\ Q=(a,v)$，在 $w\mid p$ 的 $H_w$ 用相同 $y_0=-v,\ t_1$。设
\[
          s=v_p(\log_{E_0}([p+1]Q))-1.
\]
R1366 (TU.6) 给 $s\ge1$。因 $Q$ 非挠，未分歧域的椭圆深形式群对数单射，$s$ 有限。三同源原像只差被 $p+1$ 杀的三挠，且所有共轭至多改变符号，故三个标记、所有位的 $s$ 相同。由 $X([p]Q)^3=a^3t_1^p$ 和 $[p]Q=-Q+[p+1]Q$，实际 $a,y_0$ 是单位，得 $v_p(t_1-1)=s$ 及
\[
 H_s=(t_1-1)/p^s\bmod p
   =6(\bar y_0/\bar a)G_s,\qquad
 G_s=p^{-(s+1)}\log_{E_0}([p+1]Q)\bmod p\ne0 .
\]
一次项来自 $DX=2Y$，余项严格高；$t_1\in1+p\mathcal O$ 中取 $p$ 次幂恰加一层。

任一有限未分歧 $N/H_w$ 有 $J[p^\infty](N)=\langle S\rangle$，$S=[(0,1)-(0,-1)]$。为排高阶，先到 $N(\zeta_p)$，其中 CM 作用全定义。对秩一圆分 Tate 模的标量 $\rho(\gamma)$，主极化的 Rosati 给 $\rho(\gamma)\overline{\rho(\gamma)}=\chi_{\rm cyc}(\gamma)$，因几何 $\delta$ 的 Rosati 是 $\delta^{-1}$。$N/\mathbf Q_p$ 未分歧，圆分 $\mu_{p^2}$ 在 $N(\zeta_p)$ 上仍全分歧度 $p$；可取惯性 $\chi_{\rm cyc}(\gamma)\equiv1+p\bmod p^2$。若 $v_\ell(\rho(\gamma)-1)>p-1$，共轭也如此，与右边减一的准确 $\ell$ 深 $p-1$ 矛盾。故被该元固定的点绝不可能有 $p^2$ 阶（这样的点的最小 $\ell$ 幂消去指数至少为 $p$）。回到 $N$，R1383 §1 各 $J[p]$ 级除最低 $S$ 外在惯性均非平凡，最低 $S$ 已在 $H_w$ 定义。并集给任意未分歧代数增底的相同结论，此断言在未加 $\zeta_p$ 的域上使用。

R1384 的临界计算可逐位作用于 $\log Z_i/p^s$。具体地对原积分 $I_j$ 有 $I_j/p^s\equiv2H_s/\bar y_0\bmod p$：次数 $h\ge2$ 的项除后深度 $(h-1)s-v_p(h)\ge1$。好基上的其他 $\pi$ 因子、唯一分母 $p$ 的顶共振、$b$ 的 $1/p$ 近似全同 (CF.2)–(CF.3)。于是 $$D_s=\chi H_s(\bar a^3/\bar y_0^3)^p,\qquad \chi=(-1)^{(p-1)/2}$$
给同一未分歧 $p$ 次域中的 $B_s=A+\exp(\log Z_i/p^s-\log A)$，其中 $A$ 仍取 R1384 §2 用 $e_0^p-e_0=D_s$ 得到的有理 Abel 点。$p^sB_s=Z_i$，因 $pA$ 已在深球，再乘 $p^{s-1}$ 保深。对算术 $\sigma=\mathrm{Frob}^2$，$\sigma B_s-B_s$ 是 $p^s$ 挠；其减去 $\tfrac12\mathrm{Tr}(H_s(\bar a^3/\bar y_0^3)^p)S$ 在奇参数的严格深球，与 R1384 §3 的比较完全相同。深球无任何 $p$ 幂挠，故仍为准确点差。上段证明其他未分歧 $p^s$ 除点只差被 $\sigma$ 固定的 $S$。由 R1384 §4 在剩余次数二处的固定非零括号及此处 $G_s\ne0$，该处确无 $H_w$ 有理 $p^s$ 除点。反之对 $0\le h<s$，$\log Z_i/p^h$ 各好基坐标至少深 $s-h+1/(2(p-1))$，指数给 $H_w$ 有理且唯一的深 $p^h$ 除点（在原扭的 $T_v$ 亦由唯一性下降）。因此在剩余次数二的 $T_v=H_w$，原 $Z_i$ 的实际最大 $p$ 整除次数恰为 $s-1$。

## 2　最深全局除点及额外的一个圆分层

取最大的 $e$ 使 $Z_i=p^e Y_i,\ Y_i\in J_i(T_i)$。R1381 证明 $Z_i$ 非挠且 $J_i(T_i)$ 有限生成；由 §1，$e\le s-1$。在选定的 $d$ 分歧位惯性对 $J_i[p]$ 没有不变元（见 §4），所以没有全局 $p$ 幂挠，$Y_i$ 唯一；三个 $e$ 相同且 $Y_i$ 共轭。此后 $Y_i\notin pJ_i(T_i)$。

在 $H_w$，$Y_i^0=\exp(\log Z_i/p^e)$ 是上述深除点且 $Y_i=Y_i^0+j_wS$，由 §1 的全部 $p$ 幂挠。$Y_i^0$ 的 $p$ 除点可在未分歧域取到：若 $e+1<s$ 则仍是深点；若 $e+1=s$ 则可取 $B_s$。后一处 $pB_s$ 在深球且与 $Y_i^0$ 同对数，所以 $pB_s=Y_i^0$，没有挠歧义。因而对 $Y_i^0$ 本身，各 $p$ 位均可通过末 $p-2$ 次当地复合：在 $e+1=s$ 时 $\sigma B_s-B_s$ 落最低 $S$，故商去 $S$ 已成为 $H_w$ 点，原 $T_v$ 的复合连接用素于 $p$ 的限制–核限制下降；相同结论也直接由 R1383 (LF.2) 以 $s-e\ge1$ 得到。在剩余次数一位，$Y_i^0,Y_i$ 都按原扭下降而 $S$ 反号，所以 $j_w=0$。

$F^\sharp$ 正是 $F(J_b[\ell^p])$。事实上 $G_F$ 固定 $K$ 且基标量已为 $1+pc$，$c\in\mathbf Z_p[\zeta_p]$，故
\[
 \chi_{\rm cyc}(\gamma)=\rho_b(\gamma)\bar\rho_b(\gamma)
             \equiv1+2p\bar c_0\bmod p\ell,\qquad \bar c_0=c\bmod\ell .
\]
对有理 $p$ 进整数，模 $p\ell$ 等于模 $p^2$ 相等的检测（$v_\ell(p)=p-1$）；$\gamma$ 固定 $\ell^p$ 挠等价于 $\bar c_0=0$。故两域相同且 $[F^\sharp:F]\le p$。原三个扭在 $F$ 上已辨为 $J_b$，所以 $F^\sharp$ 含每个 $S$ 的全部 $[p]$ 除点，因 $p\ell$ 生成 $\ell^p$ 理想。于是 $Y_i$ 在 $F^\sharp$ 每个 $p$ 位都可在未分歧增底被 $p$ 除，哪怕其中 $j_w\ne0$。其余有限位如 R1386 §2，$p$ 可逆且好约化。故在 $F^\sharp$ 三个 $Y_i$ 的全 $[p]$ 除点的联合连接像 $M^\sharp$ 是普通 $\mathrm{Cl}(F^\sharp)/p$ 的商。

## 3　原 CM 类型给出的惯性深度上界

需要控制 $j_w\ne0$ 时全局失败层不能太晚。在 $K=\mathbf Q(\zeta_p)$ 看 $J_b$。Lie 的 $g$ 个 CM 标号来自 $\delta^*(t^{j-1}dt/y)=\zeta_p^j t^{j-1}dt/y,\ 1\le j\le g$，与切空间上的特征相同。Serre–Tate，*Good reduction of abelian varieties*，Annals 88 (1968)，§7，Theorems 10、11，印刷 pp.510–512（定义 $\psi$ 及两条定理的陈述），用同一域作底域和 CM 系数域，给
\[
       \rho_{b,p}(\operatorname{rec}(x))=\varepsilon(x)\psi(x^{-1}),
       \qquad
       \psi(x)=\prod_{j=1}^g\sigma_j^{-1}(x),\quad
       \sigma_j(\zeta_p)=\zeta_p^j.
\]
这里 $x$ 是唯一 $p$ 位的单位，其余 idèle 分量为一。原文的 $\psi$ 是底域标量在 Lie 上按 CM 系数域取行列式；在 CM 作用经 $\sigma_j$ 的一条线上，底域标量 $x$ 表为 CM 标量 $\sigma_j^{-1}(x)$，故为此逆标号乘积。$\varepsilon$ 取值在离散 $K^\times$ 且核开，故在紧单位群上是有限根单位，值在 $\mu_{2p}$。没有用好约化假定去掉它。[Serre–Tate 原文 §7](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)。

置 $\pi=\zeta_p-1$，$r_j=j^{-1}\bmod p$。$g$ 个 $r_j$ 两两不同非零，所以矩阵 $(r_j^k)_{2\le k\le g+1,1\le j\le g}$ 为 Vandermonde 乘可逆对角。存在 $2\le k\le g+1$ 使 $\sum_jr_j^k\ne0$。取 $x=1+\pi^k$，则 $\psi(x)=1+(\sum_jr_j^k)\pi^k\bmod\pi^{k+1}$。任何有限相位都不能取消此层：$\mu_{2p}$ 元若不为一，其减一深度是零或一，而 $k\ge2$。局部类域论把 $x$ 给到真实惯性的一元素 $\gamma$。$H_wK_p/K_p$ 未分歧，二者绝对惯性群相同；在此把 $J_b$ 换到实际 $J_i$ 的有理同构，除已去掉的 $\sqrt{-d}$ 外只用 $\sqrt[p]{u_i}$，因而 $\rho_i(\gamma)$ 与 $\rho_b(\gamma)$ 相差一个 $\mu_p$ 相位。合并两个有限相位后同样不能取消 $k$ 层。于是确有
\[
                     v_\ell(\rho_i(\gamma)-1)\le g+1 .
\tag{MD.1}
\]

令 $m$ 为 $Y_i$ 本身由右向左的首个全局失败层，现在允许 $m=1,p-1$。若在某个 $p$ 位 $j_w\ne0$，则 $m\le g+1$。事实上在 $H_w^{\rm nr}(\zeta_p)$，$Y_i^0$ 有全 $p$ 除点，而 $Y_i$ 已通过末 $m-1$ 次复合。由 R1383 §3 的实际模型，该复合在这个域上是 $\ell^{m-1}$ 乘圆分单位；相减后 $j_wS$ 有 $\ell^{m-1}$ 除点。这必是 $\ell^m$ 原始挠点（$m=1$ 时结论也直接成立）。但 (MD.1) 所取的惯性元素固定 $H_w^{\rm nr}(\zeta_p)$，在秩一圆分 Tate 模上若固定这样的原始点必有 $v_\ell(\rho_i(\gamma)-1)\ge m$，故得所称上界。

若各 $j_w=0$ 且 $m\ge2$，则 $m\le p-2$ 且 $n=p-1-m\gg_H(\log\log p)^{1/5}$。此时 $Y_i=Y_i^0$ 在所有 $p$ 位有未分歧 $p$ 除点，且上述 $p-2$ 次当地提升在原位逐层唯一（$\epsilon\omega^r$ 的惯性非平凡，$r\le p-2$）。故同 R1383–1384，首失败连接在 $p$ 未分歧，若 $m\le p-2$ 甚至完全分裂；其余有限位好约化或分歧 $\epsilon$ 的局部 $H^1=0$。$m=p-1$ 若失败将由固定 $H$ 普通类数承载，已为充分大 $p$ 排除。于是同 R1386 §4，$p\mid\#K_{2n}(\mathcal O_H)$，所引 Bayer-Fluckiger–Emery–Houriet Theorem 1.1 给该下界。余下 $m=1$ 时 $p-m=p-1$。合并三种可能，每次都有
\[
                       p-m\gg_H(\log\log p)^{1/5}.                 \tag{MD.2}
\]
特别允许 $G_2$ 及所有固定单位的首层对数全为零。

## 4　过共同域只损有界层，三个坐标仍同时增长

先取单坐标 $F_i=T_i(J_i[p])$。它含 $H$，因为 $J_i[\ell]$ 的角色是 $\epsilon_i$；含 $K$ 由 Weil 配对。$J_i[p]$ 上的 $G_i=\operatorname{Gal}(F_i/T_i)$ 作用忠实，且确含中心 $-I$：取 R1381 给该坐标选择的 $d$ 位，使 $T_{i,v}=\mathbf Q_d,\ H_w/T_{i,v}$ 为分歧二次。未作二次扭的 $y^2=1+a_i^3 t^p$ 本在此 $T_{i,v}$ 就有好约化；$d\ne p$，原二次扭的某个惯性元遂在整个 $J_i[p]$ 为 $-I$，在这个真实像群中居中。Sah 引理（中心元作用与恒等的差杀 $H^1$，由对 $\gamma g=g\gamma$ 展开 cocycle 即得）给 $H^1(G_i,D)=0$ 对 $J_i[p]$ 的任何子商 $D$，因为该差为 $-2$。所以首个非零 $\epsilon_i\omega^m$ 连接限制到 $F_i$ 仍非零，对 $m=1$ 亦如此。

$Y_i$ 的单坐标全 $[p]$ Kummer 像在 $F_i$ 上等于 $\ell^{m-1}J_i[p]$，维数 $p-m$：前 $m-1$ 级已过使其包含于此，而刚证的首失败像在下一商非零，理由见 R1386 §2 对除点平移的说明。该像是 $R$ 模，因为 R1386 §1 的 $V$ 元在 $F_i/T_i$ 的群中确给 $\delta$ 的标量。因此在截断离散赋值环的秩一模内得到完整理想。

$F_i\subset F$ 且 $[F:F_i]\le p^2$：在 $\operatorname{Gal}(F/HK)=B\times V$ 内，固定 $J_i[p]$ 的子群投到 $V$ 是单射，因纯 $B$ 在这条已辨成 $J_b[p]$ 的挠格上忠实。由 §2，$[F^\sharp:F_i]\le p^3$。在 $F_i$ 上单坐标连接已是加性同态，升到 $F^\sharp$ 至多损失三个 $\mathbf F_p$ 维数，由限制子群的指数界可见。$\operatorname{Gal}(F^\sharp/HK)$ 仍含原平面 $V$ 以同一三个 $\delta^{-r_i}$ 作用：用 $F_b^\sharp=\mathbf Q(J_b[\ell^p])$ 代 R1386 §1 的 $F_b$，$F_b^\sharp$ 仍在 $d$ 未分歧、与 $H$ 无交；它与 $F_u$ 的共同 $S_3$ 商仍为零，且 $F^\sharp=F_b^\sharp F$。故三个投影各是完整圆分理想，长度至少 $p-m-3$。

最后用 R1386 §3 的两个平面差算子 $(r-1)(r'-1)$：可在任一坐标隔出其投影乘 $\ell^2$，其余两坐标为零。三个坐标同时给
\[
              \dim_{\mathbf F_p}M^\sharp
                    \ \ge\ 3\max(0,p-m-5).
\]
与 (MD.2) 合即为定理。本篇没有假定这些增长域具有类数或类秩的一致上界，故尚不由增长量单独推出原四域全部排除。全文纸面，无数学程序。
