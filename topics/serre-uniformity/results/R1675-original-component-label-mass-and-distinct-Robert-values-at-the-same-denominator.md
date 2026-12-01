# R1675　同一分母的每个分量标签质量及全部深度的真实留一本位值

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。设 $d=19,43,67,163$，保 R1614 的充分大素指标 $p$、原全负 $B_p(G_d)=Z^p>1$、实际 Möbius 扭 $F_*=F^{(D_F)}$。假设 $\beta_F=0$，使 $P_F=pR$，$R\in F_*(\mathbf Q)$ 为唯一有理除点。$N=\{\ell:\ell\mid Z\}$，$S$ 是 $N$ 中 $F_*$ 的分裂位，$B\subseteq S$ 是 R1620 的 $\eta=\phi_{*,*}\delta_{p,F_*}(R)$ 在 $V=A_d^{(D_F)}[p]$ 中的非零惯性集。用同一个 $R$ 和同一个未除的原 Robert 族，证明
$$
 \max_{a\in\mathbf F_p/\{\pm1\}}D_a\ll_d p^{1/3},
 \qquad \#\{a\ne0:D_a>0\}\gg_d p^{2/3},
 \qquad \#\{r_i^2:i\in B\}\gg_d p^{1/3}\log p .                    \tag{1675.1}
$$
其中 $m_\ell=v_\ell Z$，$D_a=\sum_{a_\ell=a}m_\ell\log\ell$，$a_\ell/p$ 为 $2R$ 的几何 Tate 分量角，$r_i=3m_i a_i$ 按 R1620 的惯性标记取有号代表。第三式计算同一个 $\mathbf F_p^\times$ 中的不同平方。§3 将这个下界传给同一个端点族的不同本位向量，保留原端点是否需要外部辅助的条件。

## 1. 只用一个原点的全部有序差

R1614 §5 与 R1615 §§1–2 给 $R$ 非挠、$\widehat h(R)\ll_d1$，$F_*(\mathbf Q)[p]=0$。原 $j$ 在 $N$ 外整，在 $\ell\in N$ 的乘法极阶 $n_\ell=6pm_\ell$；$\ell\equiv-1\bmod p$。点 $pR=P_F$ 在 $\ell$ 的分量为中点，故 $p\theta_\ell(2R)=0$。非分裂位有理分量群至多二阶，其 $a_\ell=0$。分裂且 $a_\ell\ne0$ 恰为 $B$，因为 $m_\ell<p$（R1620）。换局部均匀化取逆只改 $a_\ell$ 的符号。归一局部高度在同构和有限基变下不变，各位之和为 $\widehat h$。令 $D_\infty=-\log|q_\infty|$ 取复基本域的参数，则
$$
                 D_\infty+\sum_{\ell\in N}n_\ell\log\ell
                    \le h(j(F))+O(1)\ll_d p^2.                            \tag{1675.2}
$$
原分母的另一方向为 $\log Z\asymp_d p$（R1396 §4、R1615 §3）。

固定任意一个无号标签 $a$，任选一个有号代表，取 $M=\lceil p^{2/3}\rceil$。将 $h a/p\bmod1$（$0\le h\le M$）放入 100 个等长半开区间。选其中点最多者，设相应整数集为 $I$，$J=|I|\ge(M+1)/100$。对充分大 $p$ 有 $J\ge2$ 和 $J-1\gg M$。即使 $a=0$ 也使用同一选择。对 $h\ne h'$，$[2(h-h')]R\ne O$，其规范高度至多 $4M^2\widehat h(R)$。在所有 $a_\ell=a$ 的位，$[2(h-h')]R$ 的角距零均不超过 $1/100$，取相反的 Tate 号也一样。所有这些位对所有有序非对角点对的局部高度和至少为
$$
       \tfrac12 B_2(1/100)J(J-1)\sum_{a_\ell=a} n_\ell\log\ell,
       \qquad B_2(x)=x^2-x+1/6,\quad B_2(1/100)>0.                        \tag{1675.3}
$$
这里在所有位对同一组 $I$ 计算，未按组内素数重选全局点。

对其它乘法位，周期函数 $B_2$ 的 Fourier 系数在两个非零方向皆正、常数项为零，故任意 $J$ 个角 $x_h$ 满足
$$
 \sum_{h,h'\in I}B_2(\{x_h-x_{h'}\})\ge0,\qquad
 \sum_{h\ne h'}B_2(\{x_h-x_{h'}\})\ge-J/6.
$$
各位用 $\lambda_\ell(P)\ge n_\ell\log\ell\, B_2(\{\theta_\ell(P)\})/2$；潜在好处以好扩域同一绝对高度计，非负。复位的 Tate 乘积在基本域给
$\lambda_\infty(P)\ge D_\infty B_2(\{\theta_\infty(P)\})/2-C$，
$C$ 为绝对常数。确实 $|q_\infty|\le e^{-\pi\sqrt3}$，取 $|q_\infty|<|u|\le1$，所有非 Bernoulli 因子的模积上界
$2\prod_{n\ge1}(1+|q_\infty|^n)(1+|q_\infty|^{n-1})$
有统一上界。故复位只损 $JD_\infty/12+CJ(J-1)$。对角只在连续的 Bernoulli 核内加减，不在椭圆局部高度中输入零点。以上规范及基变见 [Silverman, AWS §7，式 (7.6)–(7.8)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=40) 及 R1615 §2、R1632 §1。

合并 (1675.2–3)，以上述 $4M^2\widehat h(R)J(J-1)$ 作上界，得
$$
      pD_a\ll_d M^2+\frac{p^2}{J-1}+1
                 \ll_d M^2+p^2/M+1\ll p^{4/3}.
$$
常数对 $a$ 一致。$D_0=O_d(p^{1/3})$，故 $\sum_{a\ne0}D_a=\log Z-D_0\gg_d p$，给 (1675.1) 的第二式。R1615.5 对非零标签原给 $p^{3/5}$，R1632 的两维估计需要两个模挠独立的点；本证明仅用原唯一的 $R$，并将一个箱内的**全部差点**同时用于同组所有素数。

## 2. 原权 $m_i$ 与平方值的重合

因为 $i\ge p-1$，逐素有
$$
       1\le m_i\le D_{a_i}/\log i\ll_d p^{1/3}/\log p .
$$
固定 $x\in(\mathbf F_p^\times)^2$。给定整数 $m$ 后，满足 $(3m a)^2=x$ 的无号标签只有一个，因为 $3m$ 在 $\mathbf F_p$ 中可逆。因此
$$
 \sum_{\substack{i\in B\\ r_i^2=x}}m_i\log i
 \ \le\
 \sum_{1\le m\ll_d p^{1/3}/\log p}
       D_{\{\pm\sqrt{x}/(3m)\}}
       \ll_d p^{2/3}/\log p.                                             \tag{1675.4}
$$
允许固定 $m,a$ 有多个不同原素数，所有这些素数已一次包含在 $D_a$。再以全部活跃质量 $\log Z-D_0\gg_d p$ 除以 (1675.4)，得 (1675.1) 第三式。未把不同的 $a_i$ 当作必有不同的 $r_i^2$。

## 3. 各深度的同一留一族

沿 R1667、R1669、R1670 的同一原标记、相同 $c_0=2/\nu$ 及原满导子有理类 $K_I$。$\mathscr D(I)$ 在 $p$ 严格、在 $I$ 取真横向线，其余取普通有限条件；$\mathscr R(I)$ 只在 $p$ 改取全平面。置 $d(I)=\dim_{\mathbf F_p}\mathscr D(I)$。原 $\eta$ 在 $B$ 真纯横向，在 $S\setminus B$ 全零，在其余非 $p$ 位均有限。取任意 $B\subseteq C\subseteq S$。存在单个 $S$ 外允许集 $Q$，$T=C\cup Q$，使
$$
  \#\{K_{T\setminus i,p}:i\in B\}
      =\#\{r_i^2:i\in B\}\gg_d p^{1/3}\log p .                            \tag{1675.5}
$$
左边在固定的 $H^1(\mathbf Q_p,V)$ 内计数。所有这些不同的非零向量在同一条线上。每个删去的 $i$ 都是 $Z$ 的实际素数，$Q$ 对整族固定。

若 $s\ge5$，$\eta_p=0$。由 R1670.4，取 $|Q|=d(C)-1$ 使 $\mathscr D(T)=\mathbf F_p\eta$。该篇 (1670.6) 给 $K_{T\setminus i,p}/r_i^2$ 对所有 $i\in B$ 为同一非零向量，故 (1675.5) 成立。$d(C)=1$ 时 $Q$ 空；若 $d(C)>1$ 且不使用 $Q$，每个原 $K_{C\setminus i}$ 反而全零，仍保 (1670.3)。

若 $s=3,4$，$\eta_p\ne0$，$\eta\in\mathscr R(C)$。取 $|Q|=d(C)$，使 $\mathscr D(T)=0$ 且保持 $\eta$ 在 $Q$ 全零。逐次在当前非零严格核内取 $y\ne0$，因 $y_p=0$、$\eta_p\ne0$，两类独立。R1667 §2 的同模联合平移像为 $V^2$，取原共轭正线的平方 Frobenius，依 Chebotarev 选 $q$ 于 $N$、已选集及平滑坏位之外，使 $b_q(y)\ne0$、$b_q(\eta)=0$。新严格类与 $y$ 的互反只有 $q$ 位可能非零，故该类的横向值为零；新严格群正是旧群的 $b_q$ 核，维数减一。已经保持的 $\eta$ 在该处未歧且值为零。每次加一位至多使严格维数降一，所以这个 $|Q|$ 对目标 $d(T)=0$ 是最少的。R1667.1 给 $\mathscr R(T)=\mathbf F_p\eta,\ K_T=\alpha\eta,\ \alpha\ne0$。

用 $T$ 本身重置 R1667 §3 的基准。每个 $i\in T$ 的新有限坐标是原横向，$\tilde b_i(K_T)=\alpha r_i$，在 $T\setminus B$ 取 $r_i=0$。新单素 Pfaffian 的本位值为 $(\tilde b_i(K_T))^2 U'_p$，$U'_p\ne0$ 是相对 $K_{T,p}$ 及原 Weil 型指定的另一条各向同性线的同一基。旧位的重置乘数是 $c_0^{2}$，故确切地
$$
             c_0^2 K_{T\setminus i,p}=\alpha^2 r_i^2 U'_p
                           \qquad(i\in T).                                \tag{1675.6}
$$
(1675.5) 随之成立。$d(C)=0$ 时完全在原 $C$ 中取这些值。浅支原来已有 $\eta_p\ne0$，故不能把这个预算解释成使任一留一值非零所必需；其最小性在这里针对所选的共同非零基准 $K_T$。

$\beta_F=0$ 在本问题仅可有 $s\ge3$。由此全部深度都受 (1675.1)、(1675.5) 约束。共同的外部素数只在明确的维数条件下可省；所得不同本位值仍可由同一条 $\mathbf F_p$ 线的平方倍数实现，其数目上限为 $(p-1)/2$。本文没有从下界推出 $\beta_F\ne0$，亦未把这些不同向量计为独立的全域类。