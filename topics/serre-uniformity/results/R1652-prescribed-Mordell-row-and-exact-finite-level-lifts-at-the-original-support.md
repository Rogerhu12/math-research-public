# R1652　原 Mordell 生成元在同一奇异支撑上的有限层提升判据

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1649 的秩一分支：原四域、充分大 $p$、同指标全负 $B_p(G_d)=Z^p>1$，$\beta_F=0,\ s=4,\ h_0\in p\mathcal O,\ \mathfrak B_4\ne0$。沿用原 $F_*=F^{(D_F)},\ E=A_d^{(D_F)},\ P_F=pR$ 和同一剩余标记 $\phi_*:F_*[p]\simeq E[p]$。记
$$
 V=E[p],\quad M_n=E[p^n],\quad\eta=\phi_{*,*}\delta_{p,F_*}R,\quad
 B=\{\ell\mid Z:\ell\equiv3\bmod4,\ a_\ell\ne0\},\quad m_\ell=v_\ell Z .
$$
$B$ 是 R1620 的实际非零惯性集，$0<m_\ell<p$。$W$ 是 R1649 所得 $E(\mathbf Q)/{\rm tors}$ 的任一原始生成元。对 $n\ge1$ 置
$$
 {\mathscr R}_n(B)=\{x\in H^1(\mathbf Q,M_n):\
 x_v\in\delta_{p^n}E(\mathbf Q_v)\quad(v\notin B)\}.
$$
本文确定哪些 $n$ 允许在这个群中提升**同一个** $\eta$，并可固定任一提升 $\eta_p$ 的有限局部值。R1628 的全 $H^1$ 上界仍作输入。

## 1. 判据和显式当地数据

对 $\ell\in B$ 记 $j_\ell=v_p(\ell+1)$，$j_*=\min_Bj_\ell$，并定义
$$
 b_\ell=\sup\{r\in\mathbf Z_{\ge0}: W\in p^rE(\mathbf Q_\ell)\},\qquad
 b=\min_{\ell\in B} b_\ell .
$$
当 $W$ 的约化点无 $p$ 主分量时取 $b_\ell=\infty$。R1649 §2 已由每个原位的真实好约化、CM 惰性及整 Frobenius 恒等 $\Phi_\ell^2=[-\ell]$ 得出 $\#E(\mathbf F_\ell)=\ell+1$，其 $p$-Sylow 循环，阶 $p^{j_\ell}$。形式核为 pro-$\ell$，所以 $b_\ell$ 也能直接在这个有限循环群中读取。改变 $W$ 整体号或加有理挠点，不影响 $b$ 及下列判据的消失性。

仅当 $b<j_*$ 时定义下一行。在每个 $\ell\in B$ 取 $P_\ell\in E(\mathbf Q_\ell)$ 满足 $[p^b]P_\ell=W$，置
$$
 C_b(W)=\sum_{\ell\in B} 3m_\ell a_\ell\,
                  b_{\ell,\delta_{p,E}P_\ell}\in\mathbf F_p .             \tag{1652.1}
$$
这里 $b_{\ell,\bullet}$ 是 R1620 §3 的有理 Tate 商投影，由 $\phi_*^{-1}$ 和算术 Frobenius 给出。$j_\ell>b$ 使 $E(\mathbf Q_\ell)[p^b]\subset pE(\mathbf Q_\ell)$，故各项独立于所选当地根。对其中任一 $w\mid\ell$，R1649.3 的同一计算给
$$
 b_{\ell,\delta_pP_\ell}
  ={\rm pr}_{F_*[p]/\mu_p}\,\phi_*^{-1}\!
        \left(-\tfrac12\left[(\ell+1)/p^{b+1}\right]\bar W_\ell\right).
                                                                        \tag{1652.2}
$$
括号内是好约化曲线上的原 $p$ 挠点，由专化识别到 $E[p]$。在 $D_w/\mathbf Q_\ell$ 的未分歧二次层，$[p]\bar Q=\bar P_\ell$ 给 $(\Phi_\ell^2-1)\bar Q=-[(\ell+1)/p]\bar P_\ell$。因 $p^{b+1}\mid\ell+1$，此即 $-[(\ell+1)/p^{b+1}]\bar W_\ell$。回有理固定线除以二。只有 $b_\ell=b$ 的位可能贡献，并且在每一个这样的位 $(1652.2)$ 非零。原 Tate 同构取反使 $a_\ell$ 与 $b_{\ell,\bullet}$ 同变号。$b=0$ 时 $(1652.1)$ 是 R1620.6 在有理点 $W$ 的值，必为零；$b>0$ 时 $P_\ell$ 只在各地分别存在。

**结论。** 在 $\mathscr R_n(B)$ 中存在经 $[p^{n-1}]$ 映为 $\eta$ 的类，当且仅当
$$
      n\le j_*
      \quad\hbox{且}\quad
      \big(n\le b\ \text{或}\ (b<n\ \text{且}\ C_b(W)=0)\big).            \tag{1652.3}
$$
第二项只在 $b<n\le j_*$ 时读取 $C_b$。例如 $0<b<j_*$ 且恰有一个原位达到 $b$ 时，同支撑可升最高层恰为 $b$；全 $H^1$ 的可升最高层仍是 $j_*$。这里没有断言实际分母必落入这个单极小值分支。$b\ge j_*$ 或 $b=\infty$ 的情形允许直到 $j_*$ 的各层。

## 2. 整局部配对与唯一对偶行

若 $n>j_*$，取一个 $j_\ell=j_*$ 的原活跃位。R1628 §2 的好 CM 惯性特征根满足 $v_p(\lambda_\ell-\ell)=j_\ell$，故非零的剩余驯惯性无 $M_n$ 提升。此后限 $n\le j_*$。用同一主极化识别 $M_n$ 与其 Cartier 对偶。每个地方取真正局部点的 Kummer 像 $H_f$，在有限模的局部对偶下自正交。在 $B$ 处有
$$
 H^1(\mathbf Q_\ell,M_n)/H_f
  \simeq H^1(\mathbf Q_\ell,E)[p^n]
  \simeq {\rm Hom}\big(E(\mathbf Q_\ell)/p^n,\tfrac1{p^n}\mathbf Z/\mathbf Z\big)
  \simeq\mathbf Z/p^n.                                                   \tag{1652.4}
$$
第一同构来自 Kummer 序列，第二同构是椭圆曲线的局部 Tate 对偶。以不变量 $k/p^n\mapsto k\bmod p^n$ 记这些特征。$[p^{n-1}]:M_n\to V$ 在 Weil–Châtelet 群对应乘 $p^{n-1}$，所以 $(1652.4)$ 上的剩余态射为对各有理点的特征值模 $p$。换言之，不涉及任何两曲线在高阶挠上的未付识别。$\eta$ 在每个 $\ell\in B$ 的奇异值记为 $t_\ell$；在 $(1652.4)$ 中它总能任意提升，全部原像是一条 $p\,\mathbf Z/p^n$ 陪集。

R1649.1 给 $\Sha(E/\mathbf Q)[p^\infty]=0$，故全体地方有限的对偶 Selmer 正是 $\delta_{p^n}(E(\mathbf Q)/p^n)$，由同一个 $W$ 生成。比较所有地方均 $H_f$ 与只在 $B$ 放宽的两个 Selmer 结构。全局对偶给出 $\mathscr R_n(B)$ 的奇异值像恰为该普通 Selmer 局部像的正交补。对任一元组 $\tilde t_\ell$，唯一条件是
$$
                      \sum_{\ell\in B}\tilde t_\ell(W)=0
                          \qquad\text{于 }\mathbf Z/p^n .                \tag{1652.5}
$$
在 $p,2,3,d$ 和 $B$ 外的其它位，两个结构都用同一 $M_n$ 的真正局部点；实位对奇 $p$ 没有额外项。来源：[Mazur–Rubin，*Kolyvagin Systems*，§2.3，印刷 p.17，Theorem 2.3.4(i),(ii)](https://doi.org/10.1090/memo/0799)。原定理比较嵌套 Selmer 结构，在所有有差别的位相加，给像恰互为正交补。

若 $n\le b$，$(1652.5)$ 自动满足。若 $b<n$，则各和项均在 $p^b\mathbf Z/p^n$。除 $p^b$ 后取模 $p$ 等于 $\sum_\ell t_\ell(P_\ell)$，因为各 $\tilde t_\ell$ 是群同态且其还原为 $t_\ell$。R1620.3、1620.6 的同一定向 Tate 模 $p$ 配对表明这是 $(1652.1)$ 乘一个对全 $B$ 共同的非零标量；该标量只由原 Weil 乘子与两个杯积变量的次序给出。若此剩余为零，任取 $b_{\ell_0}=b$ 的一个位；改变 $\tilde t_{\ell_0}$ 为任一同余提升，$(1652.5)$ 左侧的变化取遍 $p^{b+1}\mathbf Z/p^n$。确实在循环 $p^n$ 局部点商中 $W=p^b\times$ 一个生成元，提升差取遍 $p$ 乘任意特征。故以后所有位数都可校正；若剩余非零则任何提升都不满足 $(1652.5)$。

## 3. 校准给定的 $\eta$ 与 $p$ 处有限提升

$\eta_p\ne0$ 且 $W$ 生成 $E(\mathbf Q_p)/p$（R1649.2）。$E(\mathbf Q_p)$ 的 pro-$p$ 部分是秩一无挠 $\mathbf Z_p$ 模：原好超奇惰性 $p$ 无有理 $p$ 挠，$p$ 处未分歧单位扭保持此性。因此
$$
  E(\mathbf Q)/p^n\xrightarrow{\sim}E(\mathbf Q_p)/p^n
                  \quad\text{对每个 }n\ge1.                              \tag{1652.6}
$$
固定任一 $\hat\eta_{p,n}\in H^1_f(\mathbf Q_p,M_n)$ 提升 $\eta_p$。取满足 $(1652.5)$ 的一组奇异提升，先由全局对偶取一全球原像，再加唯一普通 Selmer 元使其在 $p$ 等于 $\hat\eta_{p,n}$。还原后它与 $\eta$ 之差在一切地方有限，且在 $p$ 为零；$(1652.6)$ 在 $n=1$ 保证这个差严格为零。所以修复的是原指定类。反向由任一这样的类立即得到 $(1652.5)$，完成 $(1652.3)$ 的等价证明。

固定 $\hat\eta_{p,n}$ 后，在 $(1652.3)$ 所允许的层，提升总数恰为
$$
     p^{(n-1)|B|-\max(0,n-b-1)} ,                                       \tag{1652.7}
$$
$b=\infty$ 时减项取零。未加行时奇异元组有 $p^{(n-1)|B|}$ 个；校正像阶 $p^{\max(0,n-b-1)}$，每个合格元组由 $(1652.6)$ 对应唯一全球类。若 $(1652.1)$ 在 $b<j_*$ 的情形非零，任何 $M_{b+1}$ 全局提升至少在一个 $B$ 外地方违反有限条件。判据没有构造原 $E$ 和 $F_*$ 两个整 Galois 表示的同构，也不排除所有分母。

## 独立复核与原文依据

主会话逐式核全文，亲读 Mazur–Rubin 原书 §2.3、印刷 p.17 的 Theorem 2.3.4(i),(ii) 及证明说明，并核 Proposition 2.3.5 的有限模范围；原文的两个局部像确互为正交补，适用于本文同一 M_n 上的有限/只在 B 放宽两个结构。原 DOI 保持如上；实际核验使用该原书页面的扫描本。global_route 独立复核全部当地循环群、先除 p^b 的唯一对偶行、p 位校准与精确计数。余数映射在 Weil–Châtelet 群是乘 p^{n−1}，在统一的特征值坐标才是模 p，未用未付的高阶 φ_*。b_ell=b 的位之非零来自同一循环 p-Sylow；调整一位的提升只改变 p^{b+1}Z/p^n，这同时给充分性与计数。有限层普通群由 R1649 的 Sha[p∞]=0 完整确定；p 位原始性保证校准后的全球类还原为原 η。全文纸证，无新数学程序；这是该原分支的等价判据，O0–O6 仍 OPEN。
