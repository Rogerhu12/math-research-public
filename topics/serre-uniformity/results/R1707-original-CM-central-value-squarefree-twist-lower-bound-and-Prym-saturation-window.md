# R1707　原非零 Selmer 类给出同一平方自由扭因子的下界

取 R1336、1696 的四个 $d=19,43,67,163$，原 $M_d$ 的生成元 $G_d$，以及各自充分大的原素数指标 $r$ 和指数 $p$。保留 $p$ 在 $\mathbf Q(\sqrt{-d})$ 惰、原有标记及 $B_r(G_d)=|Z|^p>1$ 的全部假设。令 $D_0$ 为 R1696 的 $D_F=f_F(M(\infty))$ 的带符号平方自由整数代表，$D=|D_0|$，$E=A_d^{(D_0)}$。以下 $\Omega_E=\int_{E(\mathbf R)}|\omega_{\min}|$ 使用全实群的 Néron 体积。记 $C(E)=\prod_q c_q(E)$ 为全体有限位的 Tamagawa 数乘积。本稿给出对同一 $D$ 的下界。原 $r,p$ 可相等。

## 1. 真 Selmer 类与中心非零时的整数

R1696.(1696.1) 所得 $\beta_F\ne0$ 正在 $\operatorname{Sel}_p(E/\mathbf Q)$：该文已按原同构核实全部有限处和分裂、非分裂的每个分母位。以下假设 $L(E,1)\ne0$。Burungale–Flach 推论 2 给 $E(\mathbf Q)$、$\Sha(E/\mathbf Q)$ 有限并给完整等号
$$
 \frac{L(E,1)}{\Omega_E}
    =\frac{\#\Sha(E/\mathbf Q)}{\#E(\mathbf Q)_{\rm tors}^2} C(E).
 \tag{1707.1}
$$
原文在推论证明后明说，每条中心非零的有理 CM 曲线均满足假设。这涵盖原 $p$ 为坏约化的扭。这里无条件使用的是中心非零时的整 BSD 公式。见 [Burungale–Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Corollary 2, 印 pp.4–5](https://arxiv.org/pdf/2206.09874#page=4)。

记 $T=\#E(\mathbf Q)_{\rm tors}$。对全部 $D_0$ 有统一可计算界 $T\le36\cdot64$。解扭将有理挠群嵌入 $A_d(\mathbf Q(\sqrt{D_0}))_{\rm tors}$。固定 $A_d$ 的导子为 $d^2$，故在 $5,7$ 均好。取任一上位，剩余次数至多二；良约化的素于剩余特征的挠注入剩余群。于 $5$ 控全部 prime-to-$5$ 部分，Hasse 界为 $(5+1)^2=36$；于 $7$ 控 $5$-部分，界为 $(7+1)^2=64$。分歧二次时这个注入照样成立。取 $p>36\cdot64$ 即无有理 $p$ 挠。因为秩零，Kummer 正合列将非零 $\beta_F$ 送为 $\Sha(E/\mathbf Q)[p]$ 中的非零类。有限 $\Sha$ 上的 Cassels–Tate 配对在奇 $p$ 部非退化交替，故其阶被 $p^2$ 整除。具体地，有限交替完美配对的最大阶元有同阶配对元，分出两个相同阶循环因子，归纳即得。参考 [Poonen–Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, §1](https://arxiv.org/abs/math/9911267)。由 (1707.1) 得
$$
  L(E,1)/\Omega_E\ \ge\ (36\cdot64)^{-2} p^2 C(E).                   \tag{1707.2}
$$
从已证明的同一整数整除导出实数大小，未令某个 $p$ 进单位有固定的实大小。

## 2. 实周期、全部导子与两条原中心值估计

固定一个整短式 $A_d:y^2=x^3+ax+b$。其整扭短式为 $y'^2=x'^3+D_0^2a x'+D_0^3b$。在 $x'=D_0x,\ y'=D_0^{3/2}y$ 下，微分 $dx'/2y'$ 变为 $D_0^{-1/2}dx/2y$。若 $D_0<0$，可先在固定的 $A_d^{(-1)}$ 上作正实伸缩。两个固定实模型的全实群微分体积均正。整扭短式转到全局极小式后，极小微分为该整微分的正整数倍（取绝对值，倍数的十二次方为二判别式的比）。因此对全部 $D_0$ 都有
$$
                 \Omega_E\ge c_d/\sqrt D,\qquad c_d>0.               \tag{1707.3}
$$
特别连续带入 (1707.2) 不需要漏掉坏 $2,3,d$ 的微分或 Tamagawa 数。

令 $f_d$ 为 $A_d$ 的标准归一化权二本原尖形式，水平 $d^2$、平凡中心特征，$\chi_{D_0}$ 为 $\mathbf Q(\sqrt{D_0})$ 的本原二次特征（平凡情形导子一）。其导子 $q_0\le4D$。$E$ 的本原自守表示正是 $f_d\otimes\chi_{D_0}$，这是解扭后 Galois 表示之恒等，包括坏位上的完整局部因子。其水平 $N_E\mid d^2q_0^2$，故 $\sqrt{N_E}\le4dD$。无需假设 $(q_0,d)=1$。

先给带有效常数的初等估计。中心非零时根数为正。对 $f_E$ 用 Mellin 积分，在 $y=N_E^{-1/2}$ 分开并用 Fricke 对合，得
$$
 L(E,1)=2\sum_{n\ge1}\frac{a_n(E)}n
                                  e^{-2\pi n/\sqrt{N_E}}.
$$
各素幂的好 Euler 根有复绝对值 $\sqrt q$、坏因子系数亦满足同一上界，故 $|a_n(E)|\le d(n)\sqrt n$，$d(n)$ 为因子数。由 $\sum_{n\le X}d(n)\le X(1+\log X)$ 及分部求和（或按二倍区间求和）右端 $\ll N_E^{1/4}\log(2N_E)$，常数绝对可计算。与 (1707.2–3) 合得
$$
                    p^2 C(E)\ll_d D\log(2D).                         \tag{1707.4}
$$

另用 Blomer–Harcos 作者原文 Theorem 2 及 Addendum Theorem 2′/Remark 2。对任意本原特征模 $q_0$，在 $\Re s=1/2$，全纯形式的两项分别含 $q_0^{3/8}$ 及 $(d^2,q_0)^{1/4}q_0^{1/4}$，其余依赖仅在固定形式参数及 $q_0^\epsilon$。在补稿一般形式中首项还允许 $(d^2,q_0)^{1/8}$，也是固定有界。这里中心用酉归一 $s=1/2$，等于曲线规范的 $L(E,1)$。因此对任何 $\epsilon>0$，
$$
       p^2 C(E)\ll_{d,\epsilon} D^{7/8+\epsilon},\qquad
       D\gg_{d,\delta}p^{16/7-\delta}\quad(\delta>0).                  \tag{1707.5}
$$
这一步只需 $N=d^2$ 固定，不用平方自由水平或奇数、素数导子的假设。[Blomer–Harcos, *Hybrid bounds for twisted L-functions*, Theorem 2, 印 p.2](https://www.renyi.hu/~gharcos/hybridbounds.pdf#page=2)；[同作者 Addendum, Theorem 2′、Remarks 1–2, 印 p.1](https://www.renyi.hu/~gharcos/hybridbounds_addendum.pdf#page=1)。

## 3. 返回原四条切线的整 $p$ 饱和性

用 R1700 的八个标记 $3$ 挠切线点，在同一 $E_0^{(D_F)}(H)$ 的实际格中取四个无向代表。若该格在 $p$ 的 Kummer 像不是满秩四，则 R1702 的 $Q_8$ 及 CM 整作用迫全部代表是同域同扭的 $p$ 倍。R1704.(1704.4) 于是给
$$
                \log D\le r^2\widehat h_{M_d}(G_d)/p^2+O_d(1).       \tag{1707.6}
$$
确实，固定 $S_d$ 的平方自由部分有界；原 $i\mid Z$ 的 $v_i(D_F)=6pm_i$ 偶；其余奇赋值在真实 $s_q$ 奇的切触处。若 $q=p$ 在平方自由核中，$s_p$ 奇且非饱和已迫 $s_p\ge3$，R1704 在所有上位以真反迹除点计 $(s_p-2)\log p\ge\log p$，连 $E_0$ 在 $p$ 普通时也合法。这一步不需要在原 $Z$ 支撑中找到某个剩余无 $p$ 挠位。

故若 $L(E,1)\ne0$ 且这同一格在 $p$ 不饱和，则对任何 $\delta>0$，
$$
   \frac{r^2}{p^2}\widehat h_{M_d}(G_d)
       \ge (16/7-\delta)\log p-O_{d,\delta}(1).                      \tag{1707.7}
$$
更具体，(1707.4) 给 $2\log p-\log\log(3p)-O_d(1)$ 的有效下界（若 $\log D>2\log p$ 已足，否则用 $\log(2D)\le \log 2+2\log p$）。对任取固定 $\delta>0$ 和充分大 $p$，在 $r^2\widehat h(G_d)/p^2\le(16/7-\delta)\log p$ 的窗，(1707.7) 先用 $\delta/2$ 即推出二择：$L(A_d^{(D_F)},1)=0$，或四个原 $Q_8$ 方向的模 $p$ Kummer 类独立，且对每 $n$ 在 $p^n$ 层都生成 $(\mathbf Z/p^n)^4$。这是 $r/p$ 可随 $p$ 增长的实际窗。中心为零的全部情形（含负根数）、窗外情形及固定同一 $\beta_F$ 在指定 $i$ 的局部值仍保持。这四个类属于同一个 Prym 目标扭；原 $A_d^{(D_F)}[p]$ 上的类仍是 §1 的 $\beta_F$。全文纸证。

## 独立核验

O1全文独审并亲读Burungale–Flach原Corollary 2及Blomer–Harcos原Theorem 2和Addendum。root全文终核，亲读上述原文同段、BH对本原扭水平整除Nq²的定义和Poonen–Stoll §1；确认5/7剩余群界、极小微分方向、正根数Mellin二倍式及原高度预算只消费一次。完整CM公式涵盖坏p；本原自守twist保全部局部L因子，不附q₀与d互素条件。阶零假设未推广到中心为零分支；δ/2裕量吸收固定误差。
