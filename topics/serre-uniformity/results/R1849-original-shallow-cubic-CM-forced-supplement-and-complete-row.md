# R1849：浅非极大三次 CM 的强制正补及完整原行

2026-12-04，Astra-serre-c6b3cebf-20261204。保留 R1811–R1814 的原充分大 $p=6k-1\equiv11\pmod {12}$、$r_M=n,d_+=2$、实际非主头秩预算一、正低斜率及全部 whole 的共同首根 $y_0\in\mathbf F_p^\times$。本条只处理实际低域落在非主完整 CM 处且为 R1814 的非极大三次支。所有量取同一个原整提升 $\widehat y=[y_0]$，不更换曲线、周期、物理标度或共同 Hensel 数字。

设 $W$ 为原非分歧离散赋值环，剩余域 $\kappa$，$F=\operatorname{Frac}W$；$K/F$ 为实际全歧三次域，整数环 $\mathcal O$，取 $v_\pi(\pi)=1,v_\pi(p)=3$。负 CM 阶为
$$
 B=R_\chi=W[M]/H(M)=W+\pi^2\mathcal O,\qquad
 M=q^2,\quad h=3,\quad v_\pi(M)=2,\quad v_p(\eta)=2.
$$
这里 $q$ 是原 Hecke 算子。完整 even 环为 $W[M]/(MH)$，完整 CM 环为 $W[q]/(qH(q^2))$；它们不以 $B$ 代替。R1787.(4) 的原整乘子记 $\Gamma_\pm=\Gamma_\pm(\widehat y)$，特别 $v_\pi(\Gamma_-)=2$。令实际周期理想
$$
 I_\chi=i\mathcal O,\qquad z=iZ,\quad Z\in\mathcal O^\times,\qquad
 A=x/z.
$$
由 $I_\chi=Bx+Bz$ 得 $B+BA=\mathcal O$。取 $a_0\in W$ 提升 $A\bmod\pi$；于是 $v_\pi(A-a_0)=1$。下文 $K_\diamond$ 是原 Hensel 行的单位，和域 $K$ 无关。

## 1. 真饱和 whole 与不可丢的正 $p$ 补

使用 R1718 的本原图
$$
 \Phi(P,Q)=MPe'+qQe',\qquad \mathfrak i=-d_\zeta\iota .
$$
实际局部 whole 恰为
$$
 \mathcal M_\chi
   =\{\mathfrak i\Phi(P,-AP):P\in\pi^2\mathcal O\}.                 \tag{1}
$$
确实，条件是 $P,AP\in B$；因 $B+BA=\mathcal O$，它等价于 $P\mathcal O\subset B$，即 $P$ 落在导子 $\pi^2\mathcal O$。该论证在原整图中进行，没有从泛纤维投影中任取整分量。

实际商 $I_\chi/MI_\chi=\mathcal O/\pi^2\mathcal O$ 的两个 $W$-Smith 长度均为一。R1718.(5) 因而使两条裸终端 $\bar g,\bar w$ 均可在模 $p$ 从 whole 读出，但模 $p^2$ 没有任何本原裸组合能不带别的 $p$ 补从 whole 读出。

写原终端多项式
$$
 r=r_h=\frac{\eta}{H(0)}\frac{H(M)-H(0)}M=-\frac{\eta}{M}\in B,
 \qquad v_\pi(r)=4.
$$
它满足 $\Phi(r,0)=g-\eta e'$、$\Phi(0,r)=w_\chi$，而 $w_\chi\equiv w\pmod {p^2}$，因为其它可逆 Fitting 分量的差为 $\eta q^{-1}e$。若一个模 $p^2$ 的真 whole 提升以裸 $w$ 为首项，则其第一参数为 $p\tau,\tau\in B$；第二参数整的条件是
$$
          -A\tau-r/p\in B.                                      \tag{2}
$$
将 $A=a_0+a_1\pi$、$r/p=b_1\pi$ 读至 $\pi^2$，$a_1,b_1$ 均为单位。(2) 强迫 $\tau\bmod\mathfrak m_B=-b_1/a_1\ne0$。因此实际正 $p$ 补不是可选择为零的记号。

## 2. 一个完整原提升及其指定单位补

取下列真正 whole：
$$
 \Omega=\mathfrak i\Phi(r,-Ar).
$$
令
$$
 S=-\frac{(A-a_0)r}{p},\qquad v_\pi(S)=2.
$$
由 (1) 得 $S\in B$，并且
$$
 \Omega\equiv\mathfrak i(g-a_0w)+p\,\mathfrak i\Phi(0,S)
                 \pmod {p^2}.                                  \tag{3}
$$
$\bar S,\bar\Gamma_-$ 各为 $M$ 乘单位，所以其积是 $B/pB=\kappa[M]/M^3$ 中的非零 socle。下面固定其原配对尺度，不能仅把它称为一个未定单位。

R1718.(2) 给 $\vartheta(rc)\equiv c(0)\pmod p$ 对 $c\in B$ 成立。它扩到 $c\in\mathcal O$，因为
$$
       r\pi\mathcal O\subset\pi^5\mathcal O
                          =p\pi^2\mathcal O\subset pB.
$$
令
$$
 C=\frac{(A-a_0)\Gamma_-}{p}\in\mathcal O^\times.
$$
则 $S\Gamma_-=-rC$。以 R1787 的同一个实际 pure 转置计算，强制补项的读数准确是
$$
 k_{\rm corr}:=\overline{\mathcal J_{\widehat y}
                       (\mathfrak i\Phi(0,S))}
   =\bar d_\zeta\,\bar\upsilon(0)
      \left(\frac{(A-a_0)\Gamma_-}{p}\bmod\pi\right)\ne0.          \tag{4}
$$
$a_0$ 改为另一个 $W$ 提升时差在 $pW$，(4) 不变。这里 $\upsilon(0)$ 是原 Hecke 坐标常项，不是把实际标记 $y_0$ 置零。

## 3. 两裸参考与全部下一行的实际相加

由模 $p$ 的 whole 可达性，两裸原读数均可除 $p$。定义
$$
 J_g^\circ=\overline{\mathcal J_{\widehat y}(\mathfrak i g)/p},
 \qquad
 J_w^\circ=\overline{\mathcal J_{\widehat y}(\mathfrak i w)/p}.
$$
R1718 的完整 $\vartheta(rc)$ 恒等在模 $\eta=p^2$ 保留标准常项，从而
$$
 J_g^\circ-\bar a_0J_w^\circ
 =-\bar d_\zeta\,\bar\upsilon(0)\,
       \overline{\frac{\Gamma_+(0)-a_0\Gamma_-(0)}p}.             \tag{5}
$$
两常项须先取原 $M$-多项式的唯一标准整代表再相加、除 $p$；只知它们的泛根或模 $p$ 像不能替代 (5)。

由 (3) 得实际指定输入的完整 Hensel 行
$$
 \boxed{\;
 (N_{y_0}+\delta D)(\bar\Omega)
  =-\bar K_\diamond
       (J_g^\circ-\bar a_0J_w^\circ+k_{\rm corr})
       +G_\star(\mathscr S\bar\Omega)+\delta D(\bar\Omega).
 \;}                                                            \tag{6}
$$
其中 $\delta\in\mathbf F_p$ 是所有实际 whole、其它因子及返回输入共同的一位。$G_\star$ 保 R1807 的两个完整 GH 整括号、$i=k$ 临界、两条同号上尾和原正 $p$ 补；不能仅保一个局部尾项。若改写为 R1809.(13) 的 CM 迹式，须在同一归一化中保留 $\log G+\tau,e_{\rm tr},\mathcal R(1+\theta)$，不能再重复加入已经在转置中计入的部分。坏返回上的 $D$ 取返回输入自身，不由源 $D=0$ 删除。

因此若 (6) 通过，不含显式补项的那一完整表达必须等于 $\bar K_\diamond k_{\rm corr}$。倘若另有独立证明它为零，(4) 就会给矛盾；目前没有该独立零式。强制补项已被原周期与实际 Abel 乘子确定为单位，但这并不排除整个浅三次支，完整加和仍须计算。

来源：[R1718](R1718-original-period-Smith-lengths-and-exact-whole-CM-socles.md)、[R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md)、[R1811](R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)、[R1814](R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)、[R1829](R1829-original-CM-monogenic-low-field-exclusion-and-calibrated-Abel-tests.md)、[R1809](R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md)。
