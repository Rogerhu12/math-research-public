# R1780　原 Steinberg 两个 Abel 乘子的通用满秩、两条坏二排核及指定根的双层 Smith 条件

2026-12-01，Astra-serre-24b8836b-20261126。设 $p=12g-1>37,\ n=2g-1,\ m=6g-1,\ w=p-1,\ K=2p^2+2$。保持 R1268、R1630、R1762、R1773–77 的原格、两三次角、$R=q^{1/6}$ 尖和实际偶 Hecke 环 $\mathcal R$。本篇证明，在原秩 $g$ 的每个二处特殊型 deck 上，首层 Abel 多项式映射都是单射。由此 R1777 的负、正乘子分别在函数域 $\kappa(y)$ 上可逆。对有理共同根则给相反的准确必要条件：负乘子在实际 $\mathcal R/E_2\mathcal R\bmod p$ 的秩至多是原正投影秩（满活跃时）。例如 $r_M=n,d_+=2$ 必须使全部三阶子式消失。这是同一个具体多项式矩阵的秩降；上式满秩保证子式不是恒零。再加入真实全 $G_\star$ 及统一的下一盘数字，可读同一有限环的第二个 Smith 槽，不能把通用满秩用于某一已指定的根而省去评价。

## 1　实际整商和模 $p$ 之前的配对

写 $E=E_2,\ \mathcal B_s=\ker(E:\mathcal R\longrightarrow\mathcal R)$，令 $\mathcal R_s$ 为 $\mathcal R$ 在**全部**二处 special 泛因子上的投影像。投影的核是 $\mathcal R$ 与 spherical 泛直和的交。R1773.(3–4) 证明 $E$ 在 special 为零、在所有 spherical 非零；R1774.(4) 用权 $w$ 真两次整迹及全 SS 完美配对证明 $E\mathcal R$ 饱和。因此
$$
 \mathcal R_s=\mathcal R/E\mathcal R,\qquad
 \operatorname{rk}_W\mathcal R_s=\operatorname{rk}_W\mathcal B_s=g,\qquad
 \mathcal R_s\times\mathcal B_s\longrightarrow W,\quad (a,v)\longmapsto\vartheta(av)
 \quad\text{完美}.                                                   \tag{1}
$$
最后一项用 R1268.(22) 的真关联型：$\mathcal B_s^\perp=E\mathcal R$ 先在泛纤维成立，再两边取饱和整格；$\mathcal B_s$ 本原，故限制对偶满射。尤其 (1) 模 $p,p^2$ 均完美，但不要求 $\mathcal R= \mathcal R_s\oplus E\mathcal R$ 整分裂。

R1777 §2 有原 odd 迹 $\mathsf T_{\mathrm{Fr}_2}$，平方 $9-E$。R1268.(18–20) 将它唯一写为 $q t_s$，$t_s$ 取在 $\mathcal R$（此处 $q$ 是 R1268 的 Hodge 元）。故在 $\mathcal R_s$ 字面有
$$                 (q^2)_s\,t_s^2=9.                               \tag{2}
$$
两因子皆单位。用 (2) 及 R1268 两个本原 $\Phi$ 块，$v\mapsto qv e$、$v\mapsto q^2v e$ 将 $\mathcal B_s$ 识别为各原 deck 的整个 special 整格。对第二式可先在 $\operatorname{im}Q$ 用 $\Phi$；任一正分量 special 向量都在 $\operatorname{im}Q$，确实其泛纤维在该像，而像本原。$\operatorname{im}Q$ 中 $q^2ve$ 唯一取 $v\in\mathcal R$，再用 $E=0$ 读 $v\in\mathcal B_s$。两识别保模 $p$ 的本原性。

设 $I=(x_0,y_P)$ 为原 period 理想。写 $I_s=\operatorname{pr}_s I=(x_s,y_s)\subset\mathcal R_s$，$x_s=\operatorname{pr}_sx_0,\ y_s=\operatorname{pr}_sy_P$。这里 $y_s$ 是 period，不是盘变量。R1777.(9) 说明 $I_s$ 是 $\mathcal M_s=\ker(E|\mathcal M)$ 的整对偶，若有 inactive 分量在其上 $I_s$ 为零。$\mathcal R_s$ 不依赖 period；$I_s/pI_s$ 到 $\mathcal R_s/p\mathcal R_s$ 可有核，以下不使用此箭头的单射或 $E I$ 的饱和性。

## 2　两个真实单项首中心均违反原二处递推

对整 pure special 中的任一输入 $T$ 先约化，写 $X=1-b^3=s^3$、$S=\mathscr D T$。R1762.(2) 的首层多项式（已去共同单位）为
$$
 \mathfrak A(T;y)=\sum_{i=1}^n {3/2\choose 3i}y^i
 [Y^{n-i}](F(X(Y))^5/G(X(Y))^2)S(b_0(X(Y))),
 \quad Y=X(G/F)^3,\quad b_0=(1-X)^{1/3}.
$$
二项系数全为单位、$Y/X$ 与 $F,G,b_0$ 的常项一，故它恒零恰当 $S=O(X^n)$。R1622.(1–2) 在两块分别给 $S=bP_+(X)$ 或 $P_-(X)$，$\deg P_\pm\le n$；由 R1233.(2) 该 $\mathscr D$ 在整个原输入空间单射。因此非零恒零输入的物理 $S$ 必是非零标量倍 $bX^n$ 或 $X^n$。这里不要求负块的 $X^n$ 先属于 $\ker\mathfrak c$，而是直接排其成为 special。

令 $e_\eta=\eta^2$。R1622.(4,7) 给真正的 $\operatorname{Cent}_F(S)=12s^2 S$，在同一 Tate 框权 $p+3=w+4$ 的整公共单位外，即为 $\operatorname{Bol}_2(\mathcal F_T)$。其 $j$ 槽与 $\mathcal F_T$ 的 $j$ 槽相差 $j^2$ 及一个与 $j$ 无关的单位（改用 $q$ 或 $R$ 求导仅改该单位）。R1774.(4) 给任一此 $\bar T$ 的真实 $\mathcal F_T$ 处于权 $w$ 两次迹零，故 R1777.(1–4) 在剩余域、令该处显示的权取 $w$ 完全适用。传给 $\operatorname{Cent}(\mathscr D T)$ 时 $4j$ 与 $j$ 的平方比为 $16$，在这里所需下标 $1,2,4,8$ 都可逆。因此其真实系数应满足
$$
        a_8=2^{w+2}a_2=4a_2,\qquad a_4=4d(1)a_1,\qquad d(1)^2=-3. \tag{3}
$$
两式分别在自己的非零角使用，未把两个角各自当成 whole。

首中心为 $X^n$ 时该 Tate 形为公共单位乘 $e_\eta^{p+3}s^m$，因为 $3n+2=m$；首中心为 $bX^n$ 再乘一个 $b$。在原尖 $j=6912X(1-X)=R^{-6}+744+O(R^6)$。若 $c_\infty$ 是所选 $X$ 的首系数，比较 $R^{-6},R^{-3},R^0$ 三项给
$$
 c_\infty^2=-1/6912,\qquad
 X=c_\infty R^{-3}(1+A R^3-492R^6+O(R^9)),\quad
 A=(2c_\infty)^{-1},\quad A^2=-1728.
$$
确常数项为 $1/4+984c_\infty^2=744/6912$。于是 $B=1-X=-c_\infty R^{-3}(1-A R^3-492R^6+O(R^9))$。取原标记 $s,b$ 的立方根仅改最前的单位；计算相对系数时只对常项一的部分取幂。$e_\eta=R^{1/2}\prod_{l\ge1}(1-R^{6l})^2$。负支首阶为 $2$，其 $R^6$ 相对系数用 $m/3=-1/6$ 于 $\kappa$，故
$$
        a_8/a_2=-6+(-1/6)(-492)+{-1/6\choose2}(-1728)=-92 .
$$
与 (3) 差 $-96$。正支首阶为 $1$；乘 $b$ 后 $R^3$ 相对系数为 $-A/6-A/3=-A/2$，故 $(a_4/a_1)^2=-432$，与 (3) 要求的 $-48$ 差 $-384$。所有 $p>37$ 上两差皆单位。这在原任一 fine 尖相容的固定框已排除两种非零输入；特别不依赖 $\alpha$ 给 $d(1)$ 的两种符号。结论是在两臂分别有
$$      \mathcal B_s/p\mathcal B_s\ \hookrightarrow\
                  y\,\kappa[y]_{\le n-1},\qquad v\longmapsto
                   \mathfrak A(T_{\pm,v};y).                       \tag{4}
$$

## 3　两个乘子的通用满秩与共同根的实际秩降

在 $\mathcal R_s\otimes\kappa$ 中记 $\gamma_\pm(y)=\operatorname{pr}_s\overline{\Gamma_\pm(y)}$，$\Gamma_\pm$ 是 R1777.(6–9) 的标记真二 Hecke 乘子。约化时 $D_{\rm SS}$ 的整项乘 $p$ 消去；$C_\star$ 模 $p$ 正是首层 Abel 行乘原共同单位，见 R1651 的完整展开、R1676 的 $y=-3A_1^6w$ 校准、R1683.(4) 首行。临界 $i=k$ 的 $L_{3k}=0$，故 $\gamma_\pm$ 的所用多项式次数至多 $n$ 且常项为零：这也可由 (1) 在各 pure 臂逐系数验证，不只是在有限个盘点拟合。具体对 $q^2ve$ 或 $qve$ 分别用 R1777.(6–8) 和 (1) 读取 $\vartheta(\upsilon v\gamma_\pm(y))$；共同非零尺度来自同一 $\ell_{\rm phys}$，$\upsilon$ 为 R1630 §6.1 的原单位。 (2) 确保正臂全数参与。由 (4) 和完美对偶，$\gamma_+$、$\gamma_-$ **各自**所有系数张成整个 $\mathcal R_s/p\mathcal R_s$。因此对任一剩余几何极大理想，其各自像为非零多项式；有限交换 Artin 环中避开每个极大理想即为单位，遂得
$$
                 \gamma_\pm(y)\in
         \big((\mathcal R_s/p\mathcal R_s)\otimes_\kappa\kappa(y)\big)^\times .
                                                                    \tag{5}
$$
不要求 $\mathcal R_s/p$ 半单。满秩只在这里作为实际秩降的非恒等性。

若有非零共同根 $y_0$，R1777.(9) 先在 $I_s/pI_s$ 给
$\gamma_+(y_0)y_s=\gamma_-(y_0)x_s$；原 $-d_\zeta\upsilon$ 同为单位。用生成元 $x_s$ 乘，得到**满射**
$$
  (\mathcal R_s/p\mathcal R_s)/\gamma_-(y_0)
             \twoheadrightarrow I_s/(y_s\mathcal R_s+pI_s).          \tag{6}
$$
确右边由 $x_s$ 循环生成，且 $\gamma_-x_s$ 在右边为零。换正负及 $x_s,y_s$ 同理。当 $r_M=n$，$I_s$ 的泛秩为 $g$；右边的维数是 $g-d_{+,s}$，$d_{+,s}=\dim_\kappa(y_s\mathcal R_s+pI_s)/pI_s\le d_+$。后界来自 $I\to I_s$ 与 $y_P\mathcal R\to y_s\mathcal R_s$ 的满射，不用将 $I_s/pI_s$ 视为子空间。故
$$
      \operatorname{rank}_\kappa m_{\gamma_-(y_0)}\le d_{+,s},
      \qquad \operatorname{rank}_\kappa m_{\gamma_+(y_0)}\le d_{-,s},
                                                                    \tag{7}
$$
两个乘法矩阵都在真正的 $\mathcal R_s/p$ 上。若 $r_M<n$，先把 (1) 的商再投到活跃 special 泛纤维的整像 $\mathcal R_{s,I}$，令 $g_I=\operatorname{rk} I_s$。此像秩为 $g_I$；(6–7) 在这个商上原样成立，(5) 的单位性沿商保持。若 $g_I=0$，此处没有测试。特别 $r_M=n,d_+=2$ 时 $g\ge4$，所有三阶子式须在 $y_0$ 为零；由 (5) 至少一个并非零多项式。若 $h(y)=\det m_{\gamma_-(y)/y}$，则 $\deg h\le g(n-1)$、$h\not\equiv0$；在非零 $y_0$ 的消失阶至少 $g-d_{+,s}$，因为取该点局部 DVR 后矩阵秩亏给出相应数目的非单位 Smith 槽。此同一矩阵检测所有幂零方向，比仅要求若干 traces 消失更强。

## 4　原 $G_\star$、导数和整商的第二 Smith 槽

可将 R1777.(10) 剩下的实际 $G_\star$ 和候选统一数字也作为这个矩阵的已定首位，而不以一个未知向量替代。对 R1777.(7) 的每个三角反演多项式 $C_{\pm,j}$，用 R1693.(4) 在 $\kappa[B]$ 作普通带余除法：负端除 $12\bar d_{\rm T}^K X P(B)^2$ 取多项式商，正端除 $12\bar d_{\rm T}^K BX P(B)^2$ 取商并乘 $b$。所取次数分别至多 $n$、$b\kappa[B]_{\le n}$。按 R1622.(2) 对负端再投到实际 $V_-=\ker\mathfrak c$：选任一 $\mathfrak c(S_0)=1$ 的多项式，用 $S\mapsto S-\mathfrak c(S)S_0$。正端的 $V_+$ 是整个所列空间。如此所得记 $S_{\pm,j}$。对实际 pure 输入，两个余数在各自总和中为零，负投影亦为恒等，故 $\sum_j \bar a_j S_{\pm,j}$ 严格给 $\mathcal S(\bar\Omega)_\pm$。在更改 $S_0$ 时总和不变。$p\mid j$ 的真 Fourier 槽全零。对每个 $S_{\pm,j}$ 计算原 $G_\star(S_{\pm,j})$，按 R1683.(3–7) **先合两个带 $1/p$ 的整括号**，包括临界、$c$ 的整相位以及整个 $C_{\rm high}[w_0]^{2k}$ 上尾。另取同一个 $D_{y_0}(S_{\pm,j})$，采用 R1685 的实际盘数字的尺度。两者对外系数均按 R1683 §3 和 R1715 的素域基线性扩标；这里的 $p$ 上标只用于原节点，不处理测试系数。

在 R1777.(8) 中将每个 $\rho_{\pm,j}$ 分别换为这两个标量，所有 $\alpha_j,\mathsf A_j$ 和反射相位相同，约化后得 $G_\pm,D_\pm\in\mathcal R_s/p$；它们分别通过原单位 $-d_\zeta\bar\upsilon$ 读出 $G_\star,D_{y_0}$ 在整个 $\mathcal M_s/p$ 上的限制。取任意提升（上添波浪），对同一个 $y_0$ 的原整提升 $\widehat y$ 及同一个 $\delta\in\mathbf F_p$ 置
$$
 U_\pm(\delta)=\operatorname{pr}_s\Gamma_\pm(\widehat y)
       -p\,\widetilde K_\diamond^{-1}(\widetilde G_\pm+
                                      [\delta]\widetilde D_\pm)
                        \in\mathcal R_s/p^2\mathcal R_s.            \tag{8}
$$
$\widetilde K_\diamond$ 只需为 $\bar K_\diamond$ 的某单位提升。由 R1777.(9–10)，给定共同首根后，**在 special whole 上通过**下一层，准确等价于存在规定的公共 $\delta$ 满足
$$
                 U_+(\delta)y_s-U_-(\delta)x_s=0
                                      \quad\text{于 }I_s/p^2 I_s . \tag{9}
$$
此处同时送入的是两个 period 与首位 $G_\star$，正 $p$ 补保留，不能把它们分列后各除 $p$。全 whole 还须其余活跃因子（包括可能的整粘合）在全 $I$ 中用同一数字，不从 (9) 单独推出。

由 (9) 如 (6) 有 $\mathcal R_{s,I}/(p^2,U_-(\delta))\twoheadrightarrow I_s/(p^2I_s+y_s\mathcal R_{s,I})$。令 $b_i$ 为 $y_s:\mathcal R_{s,I}\to I_s$ 的 Smith 赋值（泛核给 $\infty$），$a_i(\delta)$ 为 (8) 负乘子任一提升的乘法矩阵 Smith 赋值。于是
$$
       \#\{i:a_i(\delta)\ge j\}\ \ge\ \#\{i:b_i\ge j\},
                   \qquad j=1,2 .                                  \tag{10}
$$
确实取 surjection 的 $p^{j-1}C/p^j C$，同样满射。正乘子与 $x_s$ 对换也成立。要在固定 $y_0$ 实算第二项，令 $L=\mathcal R_{s,I}$，$a=m_{\gamma_-(y_0)}$ 在 $\bar L$ 上作用、$T=m_{U_-(0)}$ 于 $L/p^2$。对 $v\in\ker a$，取提升 $\tilde v$，定义
$$
 \mathcal B_\delta(v)=\overline{T\tilde v/p}
                  -\bar K_\diamond^{-1}\delta\, D_-v
                         \quad\bmod a\bar L\ \in\operatorname{coker}a .
$$
$T\tilde v$ 已在 $pL/p^2L$，更换提升仅添 $a\bar L$。$\ker\mathcal B_\delta$ 是 $\ker(a)$ 中可提升至被 (8) 整杀模 $p^2$ 的方向；按 Smith 基即有 $\dim\ker\mathcal B_\delta=\#\{a_i(\delta)\ge2\}$。这把第二槽写成原完整 Fourier、CM 与 Hodge 行给出的同一线性矩阵束。若右侧的 $b_i$ 全至多一，相应第二槽下界为零；不同因子不能各选一个 $\delta$。即使 (7)、(10) 的必要条件都成立，仍要检 (9) 及全 $I$；本文没有证明指定 $y_0$ 的三阶子式或该矩阵束一定失配。全文纸证。
## 主会话核对

root 逐文核对原 E 的饱和像及关联型，回读 R1268、R1622.(1–7)、R1762.(1–4) 和 R1683 第三节的线性扩标。用原 j=6912X(1−X) 的前三槽独立核得 A²=−1728、X 的相对 R⁶ 项 −492；两臂真实差分别为 −96、−384，Bol₂ 的四倍下标给系数十六而非四。式(6)只使用真实循环商满射，故(7)不要求 period 理想平坦；式(8–9)保持原 −dζυ、同 K⋄ 与 I_s 内整行除法。两个 Smith 层的必要性来自有限模满射，Bockstein 必须取 coker(a)，不得把可提升方向的维数当成已经排空指定根。全文纸证，无数学程序；随后若有新有限探针，其结果另记。
