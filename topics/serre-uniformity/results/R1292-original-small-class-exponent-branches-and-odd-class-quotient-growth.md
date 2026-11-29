# R1292：变化正规化子商域的小类群指数子支有绝对素数界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

设 $F/\mathbf Q$ 非 CM、$p>37$，实际模 $p$ 像为完整非分裂 Cartan 正规化子。令 $K$ 为其 $N/C$ 商域，$D=|D_K|$、$A=\mathrm{Cl}(K)$、$h=|A|>1$。对每个预先固定的整数 $r_0\ge0$，存在只依赖 $r_0$ 的常数 $P(r_0)$，使所有满足
$$
          \exp A\mid 3\cdot2^{r_0}
             \qquad\text{或}\qquad \exp A=5                    \tag{CE.1}
$$
的实际曲线均有 $p\le P(r_0)$。这里的曲线、商域、二次判别式和各 Sylow 子群的生成元数均可变化。取 $r_0=2$ 包括非平凡指数至多六的全部类群，没有对 $p\bmod12$ 或 $j$ 的整性作要求。§2 还给超出 (CE.1) 时二部指数与奇类群非初等三部分的定量必要条件。

## 1. 固定指数族的统一界

由 R5、R63，$K$ 是虚二次域，$p$ 在其中惰性。R63 (63.4) 对全部所述素数给
$$
 \log p<28\log(8D^{5/2})
     \exp\bigl(2\sqrt{\log18\,\log h}\bigr).                    \tag{CE.2}
$$
因此在任一**固定的、类数大于一的**商域上，右侧与曲线和 $p$ 均无关。这个输入已经处理所有分裂辅助位的潜在乘法情形及保持原剩余域的全分歧好约化情形。[R63 §§1–4](R63-all-prime-classes-and-quotient-discriminant-growth.md)

D. R. Heath–Brown 的 Theorem 1 对指数恰为五给出无条件、非有效的基本判别式上界。Theorem 2 对每个**固定**整数 $a\ge0$，分别对指数恰为 $2^a$ 与 $3\cdot2^a$ 给出同种上界。由于 $3\cdot2^{r_0}$ 的全部正因数正是 $2^a,3\cdot2^a$（$0\le a\le r_0$），(CE.1) 只涉及一个有限并。于是满足它的虚二次域构成有限集，先删去 $h=1$，再将 (CE.2) 的右侧取指数、在剩余的域上取最大值，并与 $37$ 取较大者，即得 $P(r_0)$。空集取 $37$ 即可。特别取 $r_0=2$ 即涵盖 $2,3,4,5,6$，也涵盖十二。各分支的有限性无需给出这些域的完整名单。[Heath–Brown, *Imaginary quadratic fields with class group exponent 5*, Forum Math. **20** (2008), 275–283，Theorems 1、2，作者上传全文](https://www.researchgate.net/publication/243106308_Imaginary_quadratic_fields_with_class_group_exponent_5)；[出版版](https://doi.org/10.1515/FORUM.2008.014)

$P(r_0)$ 在此只给存在性，因为上述域的总判别式上界非有效。Elsenhans–Klüners–Nicolae 的 Theorem 1 确定其指定有限判别式窗内的名单；这里没有将有限窗改作全表，也没有使用该文 Theorem 2 的条件性完备分支。[Elsenhans–Klüners–Nicolae，§1](https://arxiv.org/pdf/1803.02056#page=1)

## 2. 变化域中，二部指数与奇类群余商不能同时小

记 $A_2,A_{\rm odd}$ 为 $A$ 的二、奇部分，$2^r=\exp A_2$（若 $A_2=1$ 就取 $r=0$），
$$
      m=|A_{\rm odd}/A[3]|,\qquad t=\omega(D).
$$
这里 $A[3]$ 仅含被三杀死的元素。$m$ 包括三主部中超出初等三挠层的指数，也包括其余全部奇主部。Gauss genus theory 对负基本判别式给 $\dim_{\mathbf F_2} A/2A=t-1$；$2$ 分歧时其 prime discriminant 只计一项。故 $|A_2|\le2^{r(t-1)}$。Ellenberg–Venkatesh Proposition 2 对每个平方自由整数 $d$ 给 $|\mathrm{Cl}(\mathbf Q(\sqrt d))[3]|\ll_\epsilon |d|^{1/3+\epsilon}$；$d$ 取 $K$ 的带符号平方自由被开方数，$|d|\le D$。将此点态上界和虚二次 Siegel 类数下界 $h\gg_\epsilon D^{1/2-\epsilon}$ 合并，在两处各用 $\epsilon/2$，由恒等式 $h=|A_2|\cdot|A[3]|\cdot m$ 取得
$$
                 m\,2^{r(t-1)}\gg_\epsilon D^{1/6-\epsilon}
                            \qquad(\epsilon>0).                \tag{CE.3}
$$
本推导没有使用某个未验证的变动 $r$ 推广。属数及 Siegel 下界亦见 Heath–Brown 同一原文 Theorem 2 的证明。[Ellenberg–Venkatesh, *Reflection principles and bounds for class group torsion*, IMRN (2007), §3.3，Proposition 2](https://people.math.wisc.edu/~ellenberg/Scholz-submit-july17.pdf)

特别，若沿一列实际异常有 $p\to\infty$、$h>1$ 和 $\log m=o(\log D)$，则
$$
 \liminf\frac{r}{\log\log D}\ \ge\ \frac{1}{6\log2},
 \qquad
 \liminf\frac{r}{\log\log\log p}\ \ge\ \frac{1}{3\log2}.       \tag{CE.4}
$$
证明：由 R63 (63.6)，$\log D>(\log\log p)^2/64$，故 $D\to\infty$。同时 $t\le(1+o(1))\log D/\log\log D$，这从 $D$ 至少为 $t$ 个不同素数的积、因而 $D\ge t!$ 及 Stirling 立即得出；$t$ 有界时同一上界亦成立。对 (CE.3) 取对数并让 $\epsilon\downarrow0$ 得第一式。再用 $\log\log D>2\log\log\log p-\log64$ 得第二式。若 $A$ 为二群，则 $|A_2|=h$，直接用同一个 Siegel 下界可把 (CE.3) 中 $1/6$ 换成 $1/2$，把 (CE.4) 的两个常数分别换成 $1/(2\log2),1/\log2$。例如只假设 $m$ 至多为某个固定常数且 $r$ 有固定上界，也已经排除无界 $p$，即便 (CE.1) 未直接涵盖这个有界余商。这里的变动 $r$ 是必要增长估计，不是对所有 $r$ 的统一排除。

(CE.2) 的原前提 $h>1$ 不能删除；在类数一域，原 Frobenius 域可能正等于 $K$，非主分裂素数的输入不存在。$p$ 的无界性仍可通过其它增长的类群结构或未排的类数一支存在。本文未运行数学程序。
