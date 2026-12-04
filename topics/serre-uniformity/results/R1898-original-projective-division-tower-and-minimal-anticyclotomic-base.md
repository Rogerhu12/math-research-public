# R1898：原射影除法全塔与最小反圆分环类底

2026-12-05，Astra-serre-c19f8e22-20261205；global / root。

**已证明，条件与范围如下；未给绝对异常素数上界。**

设 $p>37,\ p\equiv1\bmod12$，$E/\mathbf Q$ 非 CM、$j(E)\in\mathbf Z$、模 $p$ 像为非分裂 Cartan 正规化子，$K$ 为正规化子商的虚二次域，$w\mid p$ 为唯一素位。记
$$
 P_n=K(\mathbf P E[p^n]),\quad P_\infty=\bigcup P_n,\qquad
 H_n=H(\mathbf Z+p^n\mathcal O_K),\quad H_\infty=\bigcup H_n .
$$
这里 $P_n$ 是 $G_K\to\mathrm{PGL}_2(\mathbf Z/p^n)$ 的核域，$H_n$ 是虚二次域 $K$ 的整个导子 $p^n$ 环类域，均在同一个 $\overline{\mathbf Q}$ 内。有限层两域在 $\mathbf Q$ 上正规；无限层的本位域表示相容的有限层完成域之并。复共轭在 $\mathrm{Gal}(H_n/K)=\mathrm{Pic}(\mathbf Z+p^n\mathcal O_K)$ 上按取逆作用，因为每个与导子互素的分式理想乘其共轭为有理主理想。以下命题不假设 $p\nmid h(K)$ 或 $(p+1,h(K))=1$。

1. 在相容选定的 $p$-位，$(P_n)_w$ 与 $(H_n)_w$ 在同一个 $\overline{\mathbf Q}_p$ 中相等。二者在 $F=\mathbf Q_{p^2}$ 上都是全分歧循环扩张，次数 $(p+1)p^{n-1}$。
2. $P_1\subset H_1$。对所有 $n$，$D_n/H_n=P_nH_n/H_n$ 是所有有限位均未分歧、所有 $p$-位均完全分裂的有限 Galois $p$-扩张。
3. $P_\infty H_\infty/H_\infty$ 的 Galois 群是 $\mathrm{PGL}_2(\mathbf Z_p)$ 的开 pro-$p$ 子群，Lie 维数三。存在仅依赖原 $E,p$ 的常数，使得 $\log_p[D_n:H_n]=3n+O_{E,p}(1)$。相应有限群的导出长度无上界。

## 1. 原全部有限位的惯性

 $K_w=F$ 来自 R5，亦可用 Zywina 引理 2.3(i) 加驯 Frobenius 关系。在任何 $v\nmid p$ 的 $K$-有限位，潜在好约化惯性在 $T_pE$ 上有限且模 $p$ 忠实，因 $1+pM_2(\mathbf Z_p)$ 无挠。其模 $p$ 像落在 $C_{\rm ns}\cap\mathrm{SL}_2$，该群是阶 $p+1$ 的循环群。好特殊纤维保原点自同构群的阶整除二十四，连同剩余特征二、三的野惯性均包括；在本剩余类 $(24,p+1)=2$。所以 $T_pE$ 惯性阶至多二；惟一非平凡可能是 $-I$，由有限阶二、行列式一及特征零可知。于是整个 $P_\infty/K$ 在所有 $v\nmid p$ 未分歧。

在 $\mathbf Q_p$，$E$ 潜在好超奇异，且 $p\equiv1\bmod12$ 使 $0,1728$ 都普通，实际好特殊纤维的自同构仅 $\{\pm1\}$。因此至多一次二次扭曲即在 $\mathbf Q_p$ 好超奇异。在 $F=\mathbf Q_{p^2}$ 上再取非分歧二次扭曲（如有必要），使特殊纤维的 $p^2$-Frobenius 为 $[p]$。该 Frobenius 原为 $\pm[p]$，见 Habegger 引理 3.2；扭曲不改任何射影作用。引理 3.3(i)、(iii) 及证明给出原完整本位 Tate 模的所需描述：此时标准参数 $T=-x/y$ 上有 $[p](T)\equiv pT\bmod T^2$ 且 $[p](T)\equiv T^{p^2}\bmod p$，从而为 $F$ 的一致化元 $p$ 的 Lubin–Tate 群。这里的结论用的是 $F$ 和非特殊的超奇异约化。其 $p^n$ 扭点是秩一自由 $\mathcal O_F/p^n$ 模，局部互反将 $p$ 送到一，将单位 $u$ 送到该秩一模上的 $u$（或 $u^{-1}$，随互反约定）。可直接见已发表的 [Habegger, *Small height and infinite nonabelian extensions*, Duke Math. J. 162 (2013), §3, Lemmas 3.2–3.3](https://arxiv.org/pdf/1109.5859)。BFL 引理 2.20 和 R1724 §3 则给独立的狭义 $\mathbf Q_p$ 核对。

## 2. p 位完整分解群的互反核

 取射影杀去的恰是 $(\mathbf Z/p^n)^\times$ 标量，故相容的局部嵌入下，$(P_n)_w/F$ 的范数群是
$$
                  \mathbf Q_p^\times(1+p^n\mathcal O_F).
$$
因此全分解群循环，阶为
$$
 |(\mathcal O_F/p^n)^\times/(\mathbf Z/p^n)^\times|
       =(p+1)p^{n-1}.
$$
循环性来自 Teichmüller 分解及对奇 $p$ 主单位取对数。其素于 $p$ 的因子阶恰 $p+1$，主单位商阶 $p^{n-1}$；一致化元平凡，所以全分歧。此处既未遗漏可能的非分歧 Frobenius，又未把剩余 niveau 二升级成全局 Cartan 深度。

## 3. 环类域的同一本位

 $H_n$ 的 idèle 范数群为 $K^\times K_\infty^\times\prod_{v\nmid p}\mathcal O_{K_v}^\times \cdot \mathbf Z_p^\times(1+p^n\mathcal O_F)$，无穷因子在此取 $K_\infty^\times=\mathbf C^\times$。与本位 $F^\times$ 相交时，可用的全局元在 $p$ 外全为单位。因 $p$ 在 $K$ 惰性且其唯一素理想由 $p$ 生成，这些元恰为 $p^{\mathbf Z}\mathcal O_K^\times$。这里 $\mathcal O_K^\times=\{\pm1\}$，因为 $p\equiv1\bmod12$ 在两个额外单位域 $\mathbf Q(i),\mathbf Q(\sqrt{-3})$ 都分裂。于是交恰为 $\mathbf Q_p^\times(1+p^n\mathcal O_F)$。这同时给本位次数、无额外未分歧因子、以及第一项的局部域相等。整个 $H_n/K$ 仍可含任意类群部分。

## 4. 实际非交换全塔

 $P_1/K$ 是交换扩张。它在 $p$ 外未分歧，本位互反映射又杀掉 $\mathbf Z_p^\times(1+p\mathcal O_F)$；据环类 idèle 范数群 $P_1\subset H_1$。因此 $P_nH_n/H_n$ 的 Galois 群落在射影主同余核，是 $p$-群。原 $P_n/K$ 在 $p$ 外已经未分歧；本位域相等使每个 $p$-位在所取复合域上完全分裂。第一、二项得证。

Serre 开像定理给 $G=\operatorname{Gal}(P_\infty/K)$ 在 $\mathrm{PGL}_2(\mathbf Z_p)$ 中开。它的拓扑交换化有限：取 $s$ 使 $G$ 包含 $s$ 级主同余子群 $U_s$；奇 $p$ 时射影主同余层可用 $\mathrm{SL}_2$ 主同余层表示。利用 $[\mathfrak{sl}_2(\mathbf F_p),\mathfrak{sl}_2(\mathbf F_p)]=\mathfrak{sl}_2(\mathbf F_p)$，$U_s$ 内交换子在 $U_{2s}/U_{2s+1}$ 张满。逐层取 $p$ 次幂并完备逼近表明闭导出群包含 $U_{2s}$。故 $P_\infty\cap H_\infty$ 在 $K$ 上有限，而
$$
 \operatorname{Gal}(P_\infty H_\infty/H_\infty)
       =\operatorname{Gal}(P_\infty/(P_\infty\cap H_\infty))
$$
仍在 $\mathrm{PGL}_2(\mathbf Z_p)$ 中开，并因 $P_1\subset H_1$ 落在 pro-$p$ 主同余核。又 $[P_n:K]\asymp_{E,p}p^{3n}$ 且 $[P_n\cap H_n:K]$ 有界，给出有限层次数。若上述有限层导出长度有共同上界，$\operatorname{Gal}(P_\infty H_\infty/H_\infty)$ 在每个 $P_n$ 上的像作为这些有限群的子群同样有界；过逆极限则其导出长度有界，与开子群包含 $U_s$、其导出群含 $U_{2s}$ 反复迭代矛盾。

## 5. 保留原剩余域时所需的最小反圆分底

令 $H_0$ 为 $K$ 的 Hilbert 类域，并令 $\mathcal G=\operatorname{Gal}(H_\infty/K)$。环类 idèle 描述给出
$$
  1\longrightarrow T=\mathcal O_F^\times/\mathbf Z_p^\times
    \longrightarrow\mathcal G\longrightarrow\mathrm{Cl}(K)\longrightarrow 1.
$$
这里 $T$ 是 $p$ 处的整个分解群，也就是惯性群。它是 $C_{p+1}\times T_p$，其中 $T_p\simeq\mathbf Z_p$。对 $n\ge1$，$\operatorname{Gal}(H_\infty/H_n)=p^{n-1}T_p$，按加法记号书写主单位方向。这些等式来自上述同一个局部范数核及各层环类群到普通类群的正合列，均无类数互素假设。

$\mathcal G$ 是有限群扩张一个开 $\mathbf Z_p$ 的紧交换群，其挠子群 $\mathcal A$ 有限，$\Gamma=\mathcal G/\mathcal A\simeq\mathbf Z_p$。记 $K^-_\infty=H_\infty^{\mathcal A}$，$K^-_m/K$ 为其次数 $p^m$ 的第 $m$ 层，约定 $K^-_0=K$。复共轭按取逆。此为 $K$ 的唯一反圆分 $\mathbf Z_p$-扩张：任意这类扩张在 $p$ 外未分歧，因为有限位主单位的剩余特征异于 $p$，有限单位群在 $\mathbf Z_p$ 中也无像；在 $p$ 处复共轭固定的 $\mathbf Z_p^\times$ 被反圆分互反像杀掉。因此它按 idèle 描述包含在 $H_\infty$ 中，而 $\mathcal G$ 只有上述一个 $\mathbf Z_p$ 商的核。

$T_p\hookrightarrow\Gamma$ 单射，因 $T_p$ 无挠。定义 $a\ge0$ 使其像为 $p^a\Gamma$。由于 $\Gamma/p^a\Gamma$ 是 $\mathcal G/T=\mathrm{Cl}(K)$ 的商，$p^a\mid h_K$。在 $K^-_m/K$ 中 $p$ 处的分解群和惯性群都是 $p^a\Gamma$ 在 $\Gamma/p^m\Gamma$ 的像。故 $m\le a$ 的前 $a$ 层处处未分歧且 $p$ 完全分裂，$K^-_a=K^-_\infty\cap H_0$；$m>a$ 时本位是全分歧扩张，地方次数为 $p^{m-a}$，未分歧地方次数仍为一。

现在置
$$
      J_n=P_1K^-_{a+n-1}\quad(n\ge1),\qquad
      J_\infty=P_1K^-_\infty .
$$
$P_1/K$ 的整个度 $p+1$ 已由本位全分歧给出；这是 $T$ 的完整驯商。另一方面，$K^-_{a+n-1}$ 在 $T_p$ 上的核恰为 $p^{n-1}T_p$，补齐本位全部野方向。故
$$
       J_n\subset H_n,\qquad
       (J_n)_w=(H_n)_w=(P_n)_w,\qquad
       [J_n:K]=(p+1)p^{a+n-1},\quad [H_n:J_n]=h_K/p^a .
$$
这里域的包含也可直接由 $p^{n-1}T_p$ 在两有限商上均平凡得到。最后一次数用环类群正合列；前一次数用 $P_1$ 和纯 $p$ 塔不交。因而 $P_nJ_n/J_n$ 正规、处处未分歧、所有 $p$ 位完全分裂，并是 $p$-扩张。将前述交换交域有限、主同余层增长及导出长度的证明原样应用到交换底 $J_\infty/K$，得到
$$
     \operatorname{Gal}(P_\infty J_\infty/J_\infty)
         \text{ 是 }\mathrm{PGL}_2(\mathbf Z_p)\text{ 的开 pro-}p\text{ 子群},
     \qquad
     \log_p[P_nJ_n:J_n]=3n+O_{E,p}(1)
$$
且有限层导出长度无上界。这样留作统一排除的 $\mathbf Z_p$ 塔基域可取原 $P_1$，其绝对次数准确为 $2(p+1)$。

在 $H_\infty$ 的中间域内，$J_\infty$ 还有严格的极小性质。若 $P_1\subset B\subset H_\infty$ 且 $B$ 已包含整个 $H_\infty$ 在一个 $p$ 位的局部塔，则 $\operatorname{Gal}(H_\infty/B)\cap T=1$。因 $T$ 在 $\mathcal G$ 中有限指数，$\operatorname{Gal}(H_\infty/B)$ 有限，必含于 $\mathcal A$，故 $K^-_\infty\subset B$，从而 $J_\infty\subset B$。此极小性只涉及上述环类塔中的中间域。还没有排除这些随 $K,p$ 变化的最小底上的非交换商。


## 6. 全局门与既有结果的区别

 因而可通过排除这种全层、处处未分歧且在 $p$ 处完全分裂的三维非交换解析 pro-$p$ 商来排除这一整剩余类的整 $j$ 分支。所有已经给出的域与扩张均以假设的实际曲线为条件。尚无在这些随 $E,p$ 变化的环类塔上排除此商的定理。已发表的有限 CM 基域最大未分歧群的 powerful 条件，及圆分 $\mathbf Z_p$ 塔的结果，都不是对此无限反圆分基域的这个商的排除。即使有普通阿贝尔 Iwasawa $\lambda=\mu=0$，这里的开群有有限交换化，仍不矛盾。早期 R58、R1724、R1827 的首层接口单独保留，不作为本全塔结论的证明。

### 与旧结果的范围

 [R58](R58-ring-class-splitting-and-small-split-primes.md) 已给导子 $p$ 的 $\mathrm{Pic}(\mathcal O_p)$ 正合列分裂及原剩余射影域。[R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) 给初次离开正规化子时实际出现的二维类群商；[R1827](R1827-original-projective-Stark-unit-and-exact-class-group-power-criterion.md) 给该指定块的 Stark 单位幂判据。R972 固定类数一 CM 参照的环类域和调节子。这里增加的是同一原曲线所有 $n$ 的局部除法域与全环类域相等，以及在环类塔上实际存在的非交换三维商。


root 已独立核对 Habegger 原文的完整局部结论、全局 idèle 交群、未分歧与完全分裂的区别、主同余交换子、反圆分前 a 层，以及最小底仅在 H∞ 中的范围。全文为纸面证明，无新增数学计算。
