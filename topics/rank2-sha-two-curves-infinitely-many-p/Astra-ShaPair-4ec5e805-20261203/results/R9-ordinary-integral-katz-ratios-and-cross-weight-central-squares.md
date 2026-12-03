# R9. 普通分裂处两条原反圆分 Katz 级数之商与同一组有理中央根

**已证明。** 令 $(d,b,\lambda)=(137,1,137)$ 或 $(219,3,73)$，并令 $I=\mathbf Q(i)$。当 $p$ 是充分大的高斯分裂素数，每个正整数 $m\equiv0\bmod(p-1)$ 都给出匹配的有理平方
$$
 R_{d,m}^2=\lambda^{m+1/2}\,
 \frac{L(\bar\psi_d^{\,2m+1},m+1)}
      {L(\bar\psi_b^{\,2m+1},m+1)} .
$$
一个显式 Euler 因子平方给出它在原反圆分方向的整插值。所有根的符号可任取。下文的同余均比较平方。

## 1. 原 Katz 规范和同一反圆分坐标

固定一个复嵌入，每个 $p$ 选一个 $p$-进嵌入并记其决定的高斯素位为 $\mathfrak p$。令 $\psi$ 为 $E_1$ 的理想值主高斯特征，$\pi=\psi(\mathfrak p)$，$\bar\pi=\psi(\bar{\mathfrak p})$，故在选定嵌入中 $v_p(\pi)=1$、$v_p(\bar\pi)=0$、$\pi\bar\pi=p$。写 $\psi_a=\psi(\chi_a\circ N_{I/\mathbf Q})$，其中 $\chi_a$ 是二次扭特征。$f_a=(1+i)^3a$ 是其原导子（取伴随理想）。令 $W=W(\overline{\mathbf F}_p)$ 为完备最大未分歧扩张的整数环。

采用 Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, §2.1, Theorem 2.1.1 的插值**等式**及其 §3.3 式 (3.8) 后的扭转—投影定义。以同一有向 Gaussian CM 椭圆曲线的固定代数不变微分和一个普通 Igusa 基取同一对周期 $\Omega_\infty,\Omega_p$ 于上述两原导子；它们是场和 CM 型的周期，$\Omega_p$ 是单位（比较 Hsieh, *On the μ-invariant of anticyclotomic p-adic L-functions for CM fields*, Prop. 4.9 对周期本身的说明）。可固定 $E_1$ 的 Néron 微分；在特征零中 $\Omega_\infty$ 与其有向格周期相差一个固定非零代数因子，普通处的 $\Omega_p$ 比较两个整数不变微分基。两曲线不同的实 Néron 周期不分别代进这对共同周期。若同时换这对周期，其共同 $(2m+1)$ 次因子在下面的商中消去。Hsieh 自己的测度还有其局部规范因子；本文的临界插值始终用上引 Castella 的等式。Agboola–Howard Th. 2.1.1 的 $\alpha_{\mathfrak p}(\epsilon)$ 没有在该陈述中具体化，也不据该符号在不同导子之间约去任何因子。

以 Castella 的几何 Artin 约定，让 $\nu_a$ 是理想值为 $\psi_a(\mathfrak l)$ 的幂特征，其无穷型为 $(-1,0)$。其 $p$-进化在几何 Frobenius 上取该理想值，因此 $\nu_a^{-1}$ 的 $p$-进化在**算术** Frobenius 上取 $\psi_a(\mathfrak l)$。取该文原测度 $\mathcal L_{p,f_a}\in W[[Z(f_a)]]$ 并定义
$$
 F_a(T)=\operatorname{pr}_{\Gamma^-}\operatorname{Tw}_{\nu_a^{-1}}
             (\mathcal L_{p,f_a})\in W[[T]],
 \qquad \operatorname{Tw}_\eta([g])=\eta(g)[g].
$$
这里 $\Gamma^-=\operatorname{Gal}(D_\infty/I)$ 是真正反圆分 $\mathbf Z_p$ 商。在算术 Frobenius 约定，记 $x,y$ 为 $\psi,\bar\psi$ 的 $p$-进化，取 $\rho^-=\langle x/y\rangle$。二次扭转在两个分量同时发生，故无论 $a$ 为何都给同一个 $\rho^-$。局部类域论的两个分裂普通主单位分量是 $1+p\mathbf Z_p$ 的两份；$\rho^-$ 为两坐标之商，杀圆分对角线，满射 $1+p\mathbf Z_p$（类数一且单位阶与 $p$ 互素；亦见 AH §2.1 在 Th. 2.1.4 之前的 $\psi_{\mathfrak p}\times\psi_{\bar{\mathfrak p}}$ 同构）。取唯一 $\rho^-(\gamma^-)=u=1+p$ 的生成元，令 $[\gamma^-]=1+T$，则 $(\rho^-)^m$ 的实际参数是 $T_m=u^m-1$。一个相反的普遍 Artin 约定须把两个函数及坐标同时反演；本文不作该变换。经扭转的双变量在该方向为 $(T,(1+T)^{-1}-1)$。

## 2. 精确的 Euler 因子与参考常数

当 $p-1\mid m$、$m\ge0$ 时，Teichmüller 部消失。$F_a(T_m)$ 对应 Castella Theorem 2.1.1 的复字符
$$
 \xi_{a,m}=\nu_a^{-(m+1)}(\nu_a^c)^m ,
 \qquad \text{无穷型 }(m+1,-m),\quad (k,j)=(1,m).
$$
作为理想值它是 $\epsilon_{a,m}^{-1}$，其中
$\epsilon_{a,m}=\psi_a^{2m+1}N^{-m}$。因此
$L(\xi_{a,m},0)=L(\bar\psi_a^{2m+1},m+1)$（交换共轭理想亦不改变值）。
因 $p\equiv1\bmod4$，有 $4\mid m$。所有有限惯性上的幂特征仍为原导子的特征：dyadic 原单位特征阶除 $4$，奇坏位为非平凡二次特征，且 $2m+1\equiv1\bmod8$；额外范数幂未分歧。因此在 $f_a$ 全部素因子处原复 $L$ 的局部多项式本来就是 $1$。原导子必须逐曲线选取；若改取公共更大模数，需要另补参考曲线在新增素位的局部多项式。

为直接核算两处普通因子，记 $z_{\mathfrak p}=\xi_{a,m}(\mathfrak p)$，$z_{\bar{\mathfrak p}}=\xi_{a,m}(\bar{\mathfrak p})$。局部 $p$-分量未分歧，其标准加性特征的导子为零（$p$ 在 $I$ 分裂且与判别式互素），所以标准 $\varepsilon(0,\xi_{\mathfrak p})=1$。Castella 的修正因子为
$$
 \frac{L(0,\xi_{\mathfrak p})}{L(1,\xi_{\mathfrak p}^{-1})}
 =\frac{1-z_{\mathfrak p}^{-1}/p}{1-z_{\mathfrak p}} .
$$
若个别表达式需要相消，可直接以相应的局部有理函数求积。其余 $L^{(p f_a)}$ 在两处省略局部因子，故与原复值相比的总乘子为
$$
 (1-z_{\mathfrak p}^{-1}/p)(1-z_{\bar{\mathfrak p}})
 =E_{a,m}^{\,2},\qquad
 E_{a,m}=1-\chi_a(p)\frac{\pi^m}{\bar\pi^{\,m+1}} .
$$
这也与 AH §2.1 对自身理想字符写的两处 Euler 因子一致。因而在 Katz 的共同周期比较下，原等式逐项为
$$
 F_a(T_m)=
 \Omega_p^{\,1+2m}\,
 \iota_p\!\left(
 \frac{\Gamma(1+m)(2\pi_{\mathbf R}/\sqrt{|D_I|})^m
 L(\bar\psi_a^{2m+1},m+1)}{\Omega_\infty^{\,1+2m}}
 \right)\,E_{a,m}^{\,2},                         \tag{1}
$$
其中 $|D_I|=4$，括号中是该定理的代数临界归一化。式 (1) 使用 Th. 2.1.1 的原始、非平滑测度；无辅助平滑因子。对原导子在该定理所用规范中没有另一个乘在右边的 tame Gauss 和，也不使用其仅确定到单位的函数方程。特别地比较 $d,b$ 只消去共同的 $\Omega_\infty,\Omega_p,\Gamma$ 及判别式幂。

参考 $b=1,3$ 的 $B_b=L(E_b,1)/\Omega_\infty$ 是固定非零代数数：rank-zero 基准的中心非零已登记，代数性也见 CM 临界值定理或 $m=0$ 的模符号与两条高斯曲线的代数周期比。固定 $B_b$ 的有限分子分母外其任一嵌入为 $p$-单位。$E_{b,0}=1-\chi_b(p)/\bar\pi$ 也是单位：若 $\chi_b(p)\bar\pi\equiv1\bmod p$，则 $p\mid\#E_b(\mathbf F_p)$。这与全有理二挠给出 $4\mid\#E_b(\mathbf F_p)$ 及 Hasse 给 $0<\#E_b(\mathbf F_p)<2p$（$p\ge7$）矛盾。所以由 (1)
$$
 F_b(0)=\Omega_p\,\iota_p(B_b) E_{b,0}^2\in W^\times,\qquad
 F_b(T)\in W[[T]]^\times .
$$
这里的整性来自 Castella Th. 2.1.1 开头的系数环和实际中心单位；没有用反 $p$ 后的主猜想来挑整生成元。对于任何这样的 $p$ 和任何正 $m\equiv0\bmod(p-1)$，$F_b(T_m)$ 也是单位，且 $E_{a,m}\in1+p^m\mathbf Z_p$，所以参考复值非零。

## 3. 下降及跨权同余

对 $4\mid m$ 且参考中央值非零，R4 的匹配 Waldspurger 证明给出开头的有理平方。其 dyadic 与无穷处局部检验在这些 $m$ 的范围内不变；对 $(219,3)$ 取 $-219,-3$，$73\in\mathbf Q_2^{\times2}$；对 $(137,1)$ 用母题相应匹配判别式。因此式 (1) 的两个实例给出
$$
 \frac{F_d(T_m)}{F_b(T_m)}
 =\iota_p(\lambda^{-m-1/2})R_{d,m}^2(E_{d,m}/E_{b,m})^2.      \tag{2}
$$
在右侧选取与正实 $\sqrt\lambda$ 相容的代数嵌入。$p\nmid 2\lambda$ 时 $\iota_p(\sqrt\lambda)\in W^\times$，因为其满足可分单位二次多项式；$(\lambda/p)=-1$ 时它确实不在 $\mathbf Q_p$。令
$$
 A_{d,p}(T)=\iota_p(\sqrt\lambda)\,(1+T)^{\,c_\lambda}
                 F_d(T)/F_b(T),\qquad
 c_\lambda=\frac{\log_p\langle\lambda\rangle}{\log_p(1+p)}
                    \in\mathbf Z_p .
$$
整二项系数给 $A_{d,p}\in W[[T]]$，且
$(1+T_m)^{c_\lambda}=\langle\lambda\rangle^m=\lambda^m$。
于是确有
$$
 A_{d,p}(T_m)=R_{d,m}^2(E_{d,m}/E_{b,m})^2\in\{x^2:x\in\mathbf Q_p\}
                                                           \tag{3}
$$
（允许零）。$\pi,\bar\pi$ 经选定嵌入均在 $\mathbf Q_p$。不要求两条变动曲线的 $F_a$ 或其未经缩放的商分别在 $\mathbf Q_p[[T]]$。

为证明整下降，取 $m_k=(p-1)p^k$、$t_k=T_{m_k}\to0$，逐项写 $A=\sum c_jT^j$。因 $\mathbf Q_p$ 在系数域中闭，$c_0=\lim A(t_k)\in\mathbf Q_p$；若已知 $c_0,\ldots,c_{j-1}$，则 $\lim (A(t_k)-\sum_{r<j}c_rt_k^r)/t_k^j=c_j\in\mathbf Q_p$。由 $W\cap\mathbf Q_p=\mathbf Z_p$，得到 $A\in\mathbf Z_p[[T]]$。这解释了非平方 $\lambda$ 的情形：下降适用于 (2) 乘上所选 $\sqrt\lambda$ 后的整个商。

令 $e=\operatorname{ord}_0 A$，其有限性见下一节。对 $0\le h\le e$ 有 $B=A/T^h\in\mathbf Z_p[[T]]$，因此 $v_p(B(T_m)-B(T_n))\ge v_p(T_m-T_n)=1+v_p(m-n)$。由 (3) 及 $E_{a,m}\in1+p^m\mathbf Z_p$，被测原平方本身满足
$$
 v_p\!\left(\frac{R_{d,m}^2}{T_m^h}-
               \frac{R_{d,n}^2}{T_n^h}\right)
 \ge \min\{1+v_p(m-n),m,n\}                                \tag{4}
$$
对全部不同正 $m,n\in(p-1)\mathbf Z$ 同时成立。
若 $(\lambda/p)=1$，两个 Euler 因子恒同，界直接为 $1+v_p(m-n)$。若 $(\lambda/p)=-1$，不得在 (3) 抹去 Euler 修正。只取 $h=2$，便得所有整数 $j\ge1$ 的无进位限制普通同余
$$
 \left(\frac{R_{d,j(p-1)}}p\right)^2
 \equiv j^2\left(\frac{R_{d,p-1}}p\right)^2\pmod p.
$$
若 $j=1$ 恒等；对其余 $j$ 在 (4) 用 $T_{j(p-1)}/T_{p-1}\equiv j\bmod p$，那是整比的等比求和式。

更精确地，$A=T^e(a_e+O(T))$，$a_e\ne0$。故对充分大 $k$，
$$
 2v_p(R_{d,(p-1)p^k})=e(k+1)+v_p(a_e).                       \tag{5}
$$
这给出 $e$ 偶且 $v_p(a_e)$ 偶。由 (3) 及正整权在 $p\mathbf Z_p$ 中的 $T_m$ 稠密，$A(T)$ 在所有 $T\in p\mathbf Z_p$ 的值均为 $\mathbf Q_p$ 中的平方或零。在每一此类零点作 Taylor 展开，令自变量差取 $p^k$ 与 $p^{2k}$，分别得到零阶偶和首项系数属于 $\mathbf Q_p^{\times2}$。奇素数下的二项开方给这些点附近的解析平方根。没有由 $\mathbf Q_p$ 有理点推出整个刚性盘上的全局解析平方根，也没有为所有有理 $R_{d,m}$ 选取规范符号。

## 4. 原通常 Selmer 比较

此处只用主猜想比较零阶。Castella §4.1 Remark 4.1.2 与 Theorem 4.1.3（见原 PDF p.15 的两个分支下标）在特征 $\nu_d$、原导子和符号 $+1$ 时，将刚才 §1 使用的**同一** $\mathcal L_{p,\nu_d}$ 所生理想，等同于 $X_{0,\emptyset}(I,A_{\nu_d^c}\otimes\Psi_T)$ 的特征理想，在 $W[[T]][1/p]$ 中。这项等式只到单位且已反 $p$，足以比较 $T=0$ 零阶；从未用它得出 (1)–(4) 的整常数。 $\nu_d^c$ 的当地条件在 $\mathfrak p$ 为零，在 $\bar{\mathfrak p}$ 为全，正是共轭高斯 Tate 线的普通 Kummer 条件。取共轭变换为另一条普通高斯线将 $\Gamma^-$ 反演，故不改变零阶。两条曲线的根数 $+1$ 是固定同余数扭曲的根数计算（分别 $d\equiv1,3\bmod8$）；两条曲线的有理秩二为已登记输入。秩零参考曲线只承担 (1) 的分母归一化。

具体核对完整 *usual* 条件。好普通 $p$ 处一条高斯线是 connected，另条是 étale；无局部有理不变量（Frobenius 单位根不是 1，且非异常已按二挠及 Hasse 证明）。特征零 Kummer 在 connected 线为全 $H^1$，在 étale 线为零，交换素位后互换。好位 $v\nmid p$ 是通常 unramified Kummer 条件，其有理化为零；在坏位 $v\mid f_d$ 上惯性特征非平凡，亦然（AH §1.1 采用的正是通常 $H^1_f$ 条件）。所需 $p\nmid[I(f_d):I]$ 亦可逐项核对：四个 $a=1,3,137,219$ 的射线类域次数分别为 $1,8,136^2,8\cdot72^2$，由类数一的射线类公式及仅 $1$ 模 $(1+i)^3$ 的根单位得到。Tate 双变量层是 $I$ 的阿贝尔扩张；Perrin–Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa* V 开头要求的两种局部 Leopoldt 条件在这些 CM 层成立（该书印刷 p.96 说明 $F(E_p)/I$ 阿贝尔覆盖此情形）。两条原曲线全程取 $F=I$。

令 $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$。在奇素数处 restriction–corestriction 和 CM 的 $[i]$ 使 $I$ 上完整有理 $p$-Selmer 分解为 $S_{\mathbf Q}\oplus[i]S_{\mathbf Q}$，即复共轭的加减空间。两个高斯投影 $(1\pm\iota_p(i)^{-1}[i])/2$ 各将 $S_{\mathbf Q}$ 同构到 $I$ 上单个高斯线的 usual Selmer，并与 Mordell–Weil 子空间和 $V_p\Sha$ 商相容。故单线完整 Selmer 的维数是 $2+\delta$。这是母题 R40 §2 的 (10)–(14)，对两条 $j=1728$ 曲线同一证明成立。

Perrin–Riou V.8、V.17 对完整 Selmer 的两变量主项给反圆分零阶至少 $2+\delta$。当 $\delta=0$，完整交替高度 $B^-=\mathcal M-\mathcal M^t$ 是已知二维 Mordell–Weil 块，行列式 $-j_p^2/4$。这里 $j_p=h^-([i]P,Q)\ne0$ 对两个独立有理点成立。母题 R37 §3–6 的广义 Jacobian 对数证明只用 CM $[i]$、ordinary 补空间以及 $P,Q$ 线性独立：共轭一个关系即得两点 $\mathbf Q(i)$-独立以及所需四点 $\mathbf Z$-独立，平移除子 $R=2P+2Q$ 的支集分离也由这些独立性给出；其式 (24) 的高度是具有非零 torus 限制的代数 Lie 线性形式，AST 给出非零。R40 §4 对 $2+\delta$ 维完整高度的证明因而逐行适用；当 $\delta>0$，其正交补是 $V_p\Sha$，未假设该余块非退化。AH §2.4、特别 Th. 2.4.7、Cor. 2.4.14 和 Th. 2.4.17 给出 ordinary Selmer 特征级数和反圆分特化所需的 $\,T$-零阶比较，Castella Th. 4.1.3 对上述精确 Katz 规范给同一反 $p$ 的主猜想等式。若不同对偶约定须先反演坐标，不影响阶数。符号 $+1$ 时该特征级数非零，可由 Th. 4.1.3 的 torsion 与非零特征理想直接得到。因 $A/F_d$ 是 $W[[T]]$ 中的单位，综上
$$
 e\ge2+\delta,\qquad
 e=2\quad\Longleftrightarrow\quad
              \Sha(E_d/\mathbf Q)[p^\infty]\text{ 有限}.
$$
此式的反向使用了完整 Selmer 等于已知非退化交替 MW 块；不要求 cyclotomic 高度的非退化。

## 来源与尚缺的结论

- 母题公开快照 commit `033f0dc920ffcd4c9ba773d90cbf0b2bc54b6c36`：
  [R37，广义 Jacobian 与交替高度](https://github.com/Rogerhu12/math-research-public/blob/033f0dc920ffcd4c9ba773d90cbf0b2bc54b6c36/topics/rank2-sha-infinitely-many-p/results/R37-cm-period-reciprocity-nonvanishing.md) （blob `4a081d2cad7b7739703f0985eb81c7b16b6d31e4`）和
  [R40，完整 usual Selmer 的反圆分主项](https://github.com/Rogerhu12/math-research-public/blob/033f0dc920ffcd4c9ba773d90cbf0b2bc54b6c36/topics/rank2-sha-infinitely-many-p/results/R40-anticyclotomic-second-coefficient-and-full-selmer.md) （blob `77e3ec44afdda70ffe6bba8f57074ebc35af7855`）。两文原曲线为 $y^2=x^3-17x$；上述 §4 给本题所需的移植条件。
- 本会话 [R4，两匹配平方类与实际导子](R4-e219-e3-matched-central-squareclasses-and-original-row.md)，commit `9aa887db97a6011c66de1e1db91734e30c814036`，及该文引用的母题 $E_{137}/E_1$ 的 Waldspurger 计算。
- [F. Castella，§2.1 Th. 2.1.1，§3.3 式 (3.8) 后，§4.1 Remark 4.1.2、Th. 4.1.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)。
- [A. Agboola、B. Howard，§1.1、§2.1、§2.4](https://www.numdam.org/article/AIF_2006__56_4_1001_0.pdf)；[B. Perrin–Riou，V.8、V.17](https://www.numdam.org/article/MSMF_1984_2_17__1_0.pdf)；[M.-L. Hsieh，Prop. 4.9 的 CM 周期规范](https://arxiv.org/pdf/1112.1574)。

式 (4)、(5) 给同一特征零有理平方在所有上述普通素数上的跨权限制。这里没有证明无穷多个 $p$ 中至少一条原曲线的 $e=2$。

