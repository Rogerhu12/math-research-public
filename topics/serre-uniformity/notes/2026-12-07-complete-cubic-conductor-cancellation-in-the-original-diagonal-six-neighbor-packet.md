# 同一个三商消去六层实际卷积的全部变化三次支撑

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。存在绝对常数 $P$ 满足以下断言。设 $E/\mathbf Q$ 非 CM，$p>P$，$p\equiv5\pmod{12}$，$p$ 为原曲线的异常素数，原正规化子商域 $K=\mathbf Q(\sqrt{-3})$。若 $J=j(E)$ 不是有理立方、其既约分母是平方，则
$$
               K(\sqrt[3]J)\ne L_{\rm rot},
$$
其中 $L_{\rm rot}/K$ 是同一原模 $p$ 旋转域的唯一循环三次子扩张。换言之，带该相等标记的全部平方分母原点之异常素数投影有限，允许 $J$ 为正或负、$p\mid J$，也允许任意多任意大的分子素及平方分母。与[原三挠尖差](2026-12-07-the-original-diagonal-cubic-integrality-from-a-ramified-cusp-class.md)合用，对 $p\equiv5\bmod24$ 且 $3\nmid h(-3p)$ 的同三商原点，任意分母也只有有界异常素数（$9\mid p+1$ 的处理见末段）。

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

## 该方向中的两种奇偶与实际导子

R2036 A (1)、(3) 对平方分母及 $p\equiv5\bmod12$ 给 $d=D$（在 $K$ 上），大于三且不同于 $p$ 的二次导子没有贡献，$S_D=1$，$d$ 在三是单位。由上段 $S_i=1$，且 $b_{i,3}=a m^i$ 的三进类平凡。故 R2036 的局部式对该同一方向给
$$
                             E_i=-O_i .
$$
具体说，两处的真二扭与三次角在奇、偶两边相同；三处 $w_3(d^3b_{i,3}^4)=w_3(-d^3b_{i,3}^4)$ 在该立方类成立，$p$ 的实际 Gauss 因子在两种奇偶间相反。必有一个中央符号为正。

为使用相应首矩，按同一 $k$ 的真实 Hecke 角色乘积计算每个 Euler 因子。此固定方向在 $q\nmid6p$ 处的三角都已经相消；相消的 $q$ 是原始乘积的未歧处，必须保留 Euler 因子。$p$ 的实际高阶角仍为一次分歧（与有界三角相乘保阶 $\asymp N$）；二、三的角在固定有限表。因此热核长度 $\asymp p$，实用导子根基 $R_{\rm eff}=1$。有理标量轴在乘积上有原正主项，仍以同一 $K$-嵌入作本原轨平均。[R2034 §3](../results/R2034-one-cm-embedding-and-a-root-number-free-original-cubic-window.md)、[R2036 A §§1–2](../results/R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md) 给每个所需的固定 $k$ 的同一轨上非零代表，并以代数共轭付指定 CM 嵌入的真实邻点槽。只以实际乘积导子使用首矩的逐项理由亦见 [R2052 Part V](../results/R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md)。偶方向在这里同样无 $D$ 的额外大素。最大化有限局部类型与有限 $k$ 的充分大常数，界绝对。

若 $i=-1$，正奇侧迫 $F_1=0$，正偶侧迫 $F_4=F_{10}=F_{16}=0$。若 $i=1$，正奇侧迫 $F_5=F_{11}=F_{17}=0$，正偶侧迫 $F_2=F_8=0$。四种真实同盘消失分别被 R2030 的第一槽、R2036 A §2、R2034 的三槽消元及 R2036 A §2 排除，包含堆栈处的实际除参数检查。整个论证使用一个原点、一个 $s$、一个固定 CM 嵌入；不需两个独立中央值各自选不相容的字符。

## 剩下的三进水平及普通分母

若 $9\mid p+1$，原旋转三商在每个 $q\ge5, q\ne p$ 的惯性上平凡：势好时射影有限惯性指数的三部至多三，旋转群中的真三阶元均落入立方子群；势乘时 R2 给射影惯性平凡。同三商使 $3\mid v_qJ$，从而原支撑 $A=\prod_{q\ge5,\,3\nmid v_qJ}q\le p$，亦涵盖负赋值。已登记的 [R2040](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 在 $K=K_0,p\equiv5\bmod12$ 给 $p^2\ll A\log^5(3A)$，故 $p$ 绝对有界。这一行对任意分母成立。

当 $3\parallel p+1$ 且 $p\equiv5\bmod24$ 时，上引三挠尖差在 $3\nmid h(-3p)$ 下给 $J$ 整，于是进入上证平方分母情形。同三商、非平方分母并不单独保证 $D=d$ 或两个方向均无大二次导子；没有类数假设时，本篇未覆盖所有这类原点。其它 Cartan 商域或不同三次域也不由本篇排除。
