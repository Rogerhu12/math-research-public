# R1856：主周期处低域的整孤立与深一 CM 终端的完整读数

2026-12-04，Astra-serre-c6b3cebf-20261204。取原充分大
$p=6k-1\equiv11\pmod {12}$、$r_M=n,d_+=2$、R1811 的非主头预算一，
以及全体原 whole 的共同首根 $y_0\in\mathbf F_p^\times$。
设实际正低斜率域存在，斜率为 $(t-1)/t$，$t\ge2$。
本条处理 R1814 留下的低域位于主周期处 $\mathfrak l$ 的情形；
仍有另一非主周期处。$\Gamma_\pm=\Gamma_\pm([y_0])$ 是
R1787.(4) 的原整物理读数。

## 1. 实际主处在整层已孤立

写 $F=\operatorname{Frac}W$。低域 $K/F$ 全歧 $t$ 次，在原
$I_F$ 的正则泛模中出现一次。R1814 的谱投影 $e_K$ 属于
$(I:I)$，在一般非主处不能把它放进原阶 $\mathcal A$。
但本处 $I_{\mathfrak l}=i\mathcal A_{\mathfrak l}$，且 $i$ 为泛纤维非零因子，因为实际阶忠实、泛模正则。因此
$$
 (I_{\mathfrak l}:I_{\mathfrak l})=\mathcal A_{\mathfrak l}.
$$
$e_K|_{\mathfrak l}$ 是非零整幂等元，局部性迫它等于一。
R1814 又给 $I_{\mathfrak l}=i'\mathcal O_K$，故
$$
                         \mathcal A_{\mathfrak l}=\mathcal O_K. \tag{1}
$$
该处不再含另一个泛分量。

唯一非主处至少消费一维实际 $Y$，而本处 $\Gamma_-$ 的剩余像秩一、包含在 $Y_{\mathfrak l}$ 内，所以
$\dim_\kappa Y_{\mathfrak l}=1$。在一个主生成元 $i$ 下置
$Z=z/i,X=x/i$。则 $Y_{\mathfrak l}$ 是 $Z$ 在 $\mathcal O_K/p$ 中生成的理想，故
$$
 v_K(Z)=t-1,\quad X\in\mathcal O_K^\times,\quad
 v_K(\Gamma_-)=t-1,\quad \Gamma_+\in\mathcal O_K^\times,           \tag{2}
$$
其中 $v_K(p)=t$。最后一项由共同根的
$X\Gamma_-\equiv Z\Gamma_+\pmod {p\mathcal O_K}$ 得到。
这里 $X$ 是归一化后的周期；不据此声称原 $x=iX$ 也是单位。

## 2. 若为完整 CM 处，深度必恰一

若 $\mathfrak l$ 是完整 CM 处，满活跃假设使原负阶
$$
             R_\chi=W[M]/H(M)=\mathcal O_K,\qquad M=q^2,\quad h=t
$$
原样出现。$M$ 整生成 $\mathcal O_K$ 且剩余为零，故
$v_K(M)=1$；否则模统一元平方的生成像只有常数，不能等于
$\mathcal O_K$。因此 R1269 的原同余因子满足
$$
                         v_p(\eta)=v_pN_{K/F}(M)=1.             \tag{3}
$$
其它 Fitting 因子上的 $M$ 均为单位。写
$H(M)=M^h+pU(M)$，$U(0)\in W^\times$。

沿 R1718 保原 $g,w,e',\Phi,r_h=-\eta/M$ 及
$\mathfrak i=-d_\zeta\iota$。由 (2) 和真实 pure 转置，在同一个指定根
$$
             \overline{\mathcal J(\mathfrak i g)}\ne0,\qquad
             \overline{\mathcal J(\mathfrak i w)}=0.             \tag{4}
$$
前者是原正母的实际 Abel 值。R1718.(5) 此时只允许裸负端
$\bar w$ 所在线由 whole 模 $p$ 读出；正母非零本身不构成 whole 上的矛盾。

置 $A=z/x=Z/X\in\mathcal O_K$，$v_K(A)=h-1$。实际饱和图给真 whole
$$
                      \Omega=\mathfrak i\Phi(-Ar_h,r_h).        \tag{5}
$$
第一参数赋值为 $2(h-1)\ge h$，所以
$\bar\Omega=\overline{\mathfrak i w}$。但深一时不能把 $w_\chi$ 和
全局 $w$ 整同至模 $p^2$：从全裸负参考出发须加回
$\mathfrak i\eta q^{-1}(1-e_\chi)e$，以及 (5) 的正参数
$-Ar_h$。$q^{-1}$ 只在其它实际可逆 Fitting 因子上使用。
(5) 直接选原局部 whole，把这些差一次计入。

R1796.(14) 的原 fixed-$P$ 加 CM 行在本处可升，恰当原实际
$x$ 是单位。必要性来自 $\bar\Gamma_+$ 为单位；充分性取
$\bar\Gamma_+/\bar x$，再用共同首根等式。按 R1269 的实际常项关系，
这又等价于原 $b_0=\mathscr B(g,v)$ 为 $W$ 单位，亦即指定
$L(T_A)\ne0$。若 $b_0$ 非单位，全局 fixed-$P$ 加 CM 行已不可能提升；
若为单位，其它处仍须另验。无论哪支，$b_1\bmod p=0$。
这些是真周期值，不能与 (4) 两个 Abel 值混同。

## 3. 标准多项式的首次进位

取负阶中次数小于 $h$ 的唯一标准整代表
$$
        A=\sum_{j<h}a_jM^j,\qquad
        \Gamma_\pm=\sum_{j<h}g_{\pm,j}M^j.
$$
由 (2)，$a_j,g_{-,j}\in pW$ 对 $j<h-1$，而
$a_{h-1},g_{-,h-1},g_{+,0}$ 为单位。共同根给
$\bar g_{-,h-1}=\bar a_{h-1}\bar g_{+,0}$，并使
$$
                   C=(\Gamma_--A\Gamma_+)/p\in\mathcal O_K.
$$
R1718.(2) 的同一个配对以及 R1787 的转置，在 (5) 上给
$$
        \overline{\mathcal J(\Omega)/p}
                   =-\bar d_\zeta\bar\upsilon(0)\,(C\bmod M).
$$
为计算这个实际常项，必须在整层先用
$M^h=-pU(M)$ 降阶。模 $p$ 的高项只来自
$-a_{h-1}M^{h-1}\Gamma_+$；首次降阶能贡献常项的恰是
$M^h$ 槽。更高幂要么仍带 $M$，要么再次降阶再多一个 $p$。
所以
$$
 C\bmod M
  =\overline{\frac{g_{-,0}-a_0g_{+,0}}p}
       +\bar U(0)\bar a_{h-1}\bar g_{+,1}.                       \tag{6}
$$
所有 $g_{\pm,j}$ 均为原 Hecke 变量 $M$ 的整坐标，未把真实
$y_0$ 换成零。

由此，指定负终端的完整原值准确为
$$
 \boxed{\begin{aligned}
 (N_{y_0}+\delta D)(\overline{\mathfrak i w})
 &=\bar K_\diamond\bar d_\zeta\bar\upsilon(0)
    \left\{\overline{\frac{g_{-,0}-a_0g_{+,0}}p}
                  +\bar U(0)\bar a_{h-1}\bar g_{+,1}\right\}\\
 &\quad+G_\star(\mathscr S\overline{\mathfrak i w})
                  +\delta D(\overline{\mathfrak i w}).
 \end{aligned}}                                                \tag{7}
$$

## 4. 真实常项的全共轭公式及量词

对任意 $f(M)\in K$，其次数小于 $h$ 的标准代表的常数有精确式
$$
 f_0=-H(0)\operatorname{Tr}_{K/F}
                \left(\frac{f(M)}{M H'(M)}\right).              \tag{8}
$$
这是对 $H$ 的全部不同根作 Lagrange 插值后在变量零处求值。
没有正规性假设，必须包含全部共轭。对 $f=\Gamma_-$ 或 $A$，
(8) 给 (7) 的两个实际常数。所需完整迹先相加后在 $W$ 整，再除
$p$；不要求每个泛根项先整，也不能以只模 $\eta=p$ 的常数代替。
为定 $a_0/p\bmod p$，有时须原实际周期超过模 $p^2$ 的精度。

因为 $\bar g_{+,0}\ne0$，同一个 $\delta$ 与其余实际数据给定时，
(7) 通过至多容许一个 $a_0/p\bmod p$。$G_\star$ 仍包含 R1807 的两个完整 GH 整括号、$i=k$ 临界及两同号上尾；换 R1809.(13) 的两层迹表达才同步计
$\log G+\tau,e_{\rm tr},\mathcal R(1+\theta)$，不能重复计入。一次坏返回按 R1809.(9a) 使用 (5) 的真整前驱与原相位；全部因子和返回共用
$\delta\in\mathbf F_p$。

本条分类了主处低域并付清深一真实负端的整进位，但没有证明
(7) 必不合。正母是指定单位且不属于该根可用的 whole 裸方向，不能以 (4) 提前结束。

来源：[R1715](R1715-original-ramified-period-lattice-and-all-shallow-whole-Bockstein-rows.md)、
[R1718](R1718-original-period-Smith-lengths-and-exact-whole-CM-socles.md)、
[R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md)、
[R1811](R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)、
[R1814](R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)、
[R1796](R1796-original-third-kind-lift-and-complete-period-Bockstein-at-the-common-root.md)、
[R1809](R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md)。
