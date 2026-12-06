# 同一个三商消去六层实际卷积的全部变化三次支撑

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。存在绝对常数 $P$ 满足以下断言。设 $E/\mathbf Q$ 非 CM，$p>P$，$p$ 为原曲线的异常素数，原正规化子商域 $K=\mathbf Q(\sqrt{-3})$。若 $J=j(E)$ 不是有理立方、其既约分母是平方，则
$$
               K(\sqrt[3]J)\ne L_{\rm rot},
$$
其中 $L_{\rm rot}/K$ 是同一原模 $p$ 旋转域的唯一循环三次子扩张。换言之，带该相等标记的全部平方分母原点之异常素数投影有限，允许全部由 $K$ 惰性给出的 $p\equiv5,11\bmod12$，$J$ 可为正或负、$p\mid J$，也允许任意多任意大的分子素及平方分母。与[原三挠尖差](2026-12-07-the-original-diagonal-cubic-integrality-from-a-ramified-cusp-class.md)合用，对 $p\equiv5\bmod24$ 且 $3\nmid h(-3p)$ 的同三商原点，任意分母也只有有界异常素数（$9\mid p+1$ 的处理见末段）。

## 选择同一个全局方向

先设 $3\parallel N=p+1$。在 [R2036 A §§1–2](../results/R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md) 的固定 CM 嵌入与固定射影首标中，有真实射影旋转角
$$
                   \lambda=\delta\eta\,\kappa_m\xi,\qquad
            \xi^3=\chi,\quad \kappa_m=\psi_{m^{-2}}/\psi_1 .
$$
$\delta,\eta$ 阶整除二；$\xi_p$ 本原 $N$ 阶，$\xi_2$ 是固定非平凡温三角，$\xi_3$ 是未歧二号；其余 $q$ 未歧。$\xi$ 的阶为 $N$：$\xi^3$ 为阶 $N/3$ 的原 $p$-环类角，且 $\xi_p$ 本原。对有理立方类 $z$，写 $c(z)=\psi_{z^4}/\psi_1=\kappa_z$；两种 Mordell 系数相差有理六次幂，这就是 R2036 使用的同一个 Kummer 识别。

选 $n=\pm N/3$ 使 $n\equiv1\bmod3$，于是 $n$ 偶且 $\lambda^n$ 是原旋转三商的一个指定生成元。有
$$
                   \lambda^n=c(m)\xi^n=c(m\beta).
$$
这里 $\beta\in\mathbf Q^\times/\mathbf Q^{\times3}$ 唯一。事实上 $\xi^n$ 是反圆分三角，其 Kummer 根类在 $K^\times/K^{\times3}$ 上受共轭固定，限制及范数之积为二，故唯一降到 $\mathbf Q$。$\beta$ 的非零模三赋值只可能在 $2,p$；尤其 $\beta$ 在 $\mathbf Q_3$ 为立方，因为 $\xi_3^n$ 平凡。全局取向选择只影响这一个固定 $\beta$，下文不需要猜它在二和 $p$ 的确切单位。在线性 $p$ 标架中还可写 $[\Gamma]=[4p^e\gamma]$、$[\Gamma]_p=[p^eJ]_p$；见[同一实际线性比较](2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md)。若 $\Gamma=J^s$，则 $(s-1)v_pJ\equiv e\pmod3$，只可能 $s=-1$、$v_pJ\equiv e$。线性与射影定义之间所需的统一取反不改变以下证明。

假设反面 $L_{\rm rot}=K(\sqrt[3]J)$。两个同核的有向三角必为同一个角或其逆，且有理立方类限制到 $K$ 为单射。因此存在一个全局 $s\in\{1,-1\}$ 使
$$
                        [m\beta]=[J]^s.
$$
令 $a$ 为 $J$ 的正无立方因子代表，取 $i=-s$。则
$$
                [a m^i]=[\beta]^s
                \quad\text{于 }\mathbf Q^\times/\mathbf Q^{\times3}.
$$
这一式同时给出 $q\ge5, q\ne p$ 的全部消去和 $a m^i$ 在三处是立方。即使 $a$ 和 $m$ 各自有许多大素数，也没有逐素选取符号。

## 二处的整三类与必然正号

以下对 $p\equiv5,11\bmod12$ 同时成立，使用的是 R2036 的奇方向。在二处 $c(\beta)=\xi^n=\tau_2$，而 $c(2)^{e_2}=\tau_2$ 正是 R2036 A 的 $e_2$ 约定。因此上述同一 $i=-s$ 还给
$$                  [a(m2^{e_2})^i]_2=1 .
$$
三处 $[am^i]_3=1$，远处 $S_i=1$ 已付。

原有限奇方向二扭总可取 $d=1$ 或 $-1$。若 $3\mid v_2J$，[R2029，完整二、三表](../results/R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md)在真二进立方根上已给此结论。否则 $v_2J>0$（$2$ 不可能为原分母素），二处潜好，$v_2\Delta_{\min}=3v_2c_4-v_2J$ 非三倍。故真有限惯性含三；其射影同时在原循环 Cartan 及特征二超奇自同构的射影 $A_4$ 中，恰为 $C_3$。在线性有限惯性中标量核至多 $\{\pm1\}$，所以真群为 $C_3$ 或 $C_6$。后一情形取其不变二号，由 $H^2(\widehat{\mathbf Z},C_2)=0$ 把它延成 $G_{\mathbf Q_2}$ 的二号。原曲线作此二扭后，有限惯性精确阶三；在严格未歧域上取得好约化的分歧指数正好为三，故好整模型的系数赋值在 $\frac13\mathbf Z$。$J$ 在二扭下相同。若 $v_2J<6$，因好模型判别式为单位，有 $v_2c_4=v_2J/3<2$。由 $b_2=a_1^2+4a_2$, $c_4=b_2^2-24b_4$ 得 $v_2J=12v_2(a_1)$；$v_2J>0$，所以唯一可能值为四。若 $v_2J>6$，则 $v_2(J-1728)=6$；等号六因本段的非三倍条件而不出现。故两情形的 $v_2(J-1728)$ 都是偶数，由 R2029 的 $d=2^{v_2(J-1728)\bmod2}(\pm1)$ 即得所需结论。

把这些真实数据代入 R2036 A (1) 的奇号，得到
$$
                     O_i=-w_2(d^3)w_3(-d^3)=+1.
$$
确实 $w_2(1)=w_2(-1)=-1$ 而 $w_3(1)=w_3(-1)=+1$。在 $p\equiv5\bmod12$ 亦可独立按原三进立方条件得 $E_i=-O_i$；整个证明只需奇侧，故 $D=\mathrm{sf}(J-1728)$ 在十一模十二支允许任意增长。

按同一固定 $k$ 的真实 Hecke 角色乘积计算每个 Euler 因子。此固定方向在 $q\nmid6p$ 处的三角都已相消；这些 $q$ 是原始乘积的未歧处，必须保留 Euler 因子。原奇侧在平方分母所用的二扭只有 $d$。$p$ 的实际高阶角仍为一次分歧（乘以有界阶三角保阶 $\asymp N$），二、三的角只取有限种。因此热核长度 $\asymp p$，实用导子根基 $R_{\rm eff}=1$。有理标量轴在乘积上有原正主项，仍以同一 $K$-嵌入作本原轨平均。[R2034 §3](../results/R2034-one-cm-embedding-and-a-root-number-free-original-cubic-window.md) 和 [R2036 A §§1–2](../results/R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md) 给同一轨上的非零代表，并以代数共轭使指定 CM 嵌入的真实邻点槽消失。只以实际乘积导子使用首矩的逐项证明亦见 [R2052 Part V](../results/R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md)。最大化有限局部类型与有限 $k$ 的充分大常数，界绝对。

若 $i=-1$，正奇侧迫 $F_1=0$，与 R2030 第一槽矛盾；若 $i=1$，则迫 $F_5=F_{11}=F_{17}=0$，与 R2034 三槽消元矛盾，包含堆栈处的实际除参数检查。整个证明使用一个原点、一个 $s$、一个固定 CM 嵌入。

## 九整除水平及普通分母

若 $9\mid p+1$，原旋转三商在每个 $q\ne p$ 的惯性上平凡。势乘处射影惯性平凡；势好处在 $G_K$ 上射影有限惯性的三部至多三。对于 $q\ge5$ 这是椭圆曲线自同构阶数公式；在二、三处亦然，因为超奇特殊纤维自同构群阶分别至多 $24,12$。旋转群中的阶三元素都在立方子群。因此 $L_{\rm rot}/K$ 在 $q\ne p$ 未歧。在 $q=3$ 未歧反圆分三角必平凡。与 $K(\sqrt[3]J)$ 相同给在有理立方类中 $J=p^b u^3$，$b=1$ 或 $2$；各素处赋值由未歧性给出，且 $J$ 非立方。$p\equiv-1\bmod9$，故 $J$ 在二、三皆为立方。用 R2036 的 $i=0$ 奇方向，同样 $d=\pm1$、$S_0=1$、实际非 $2,3,p$ 导子为空，得 $O_0=+1$。其 $F_3,F_9,F_{27}$ 共同消失与 R2027、R2029 的完整真盘定理矛盾。这时全局惯性为满 $C_N$，亦由 R66 §2 的 $9\mid N$ 行直接得到。在五模十二支另有任意分母的独立证明：[R2040](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 对原 $A\le p$ 给 $p^2\ll A\log^5(3A)$。

当 $3\parallel p+1$ 且 $p\equiv5\bmod24$ 时，上引三挠尖差在 $3\nmid h(-3p)$ 下给 $J$ 整，于是进入上证平方分母情形。同三商本身不使非平方分母的额外二角消去；无类数假设时，此处没有排完这些原点。其它 Cartan 商域或不同三次域也不由本篇排除。
