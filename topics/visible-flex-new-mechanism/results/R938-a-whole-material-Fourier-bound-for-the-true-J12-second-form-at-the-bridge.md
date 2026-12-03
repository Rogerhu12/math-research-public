# 将真实 J12 出口二形送入 Fourier 分层桥的全周误差

在四次肩的实际终点，将物理原弧长角记作 $u$，周期取 $\pi$。实函数用双边系数 $f(u)=\sum_{j\in\mathbb Z}f_j e^{2iju}$。三个分量各自取 $f=\ell,m,n$，令 $P$ 为桥实际使用的实三角多项式。下面的量都在同一物料角比较，端点、参考与误差来源见[登记定理](R938-registering-an-entire-true-material-rim-from-one-mirror-meridian-and-the-two-periodic-mass-fields.md)与[全周一导估计](R938-enclosing-the-first-material-derivative-of-the-true-Cauchy-exit-with-the-same-certified-mass-residuals.md)。

## 真实场到名义场

令 $e=f-\bar f$，已有全周上界 $\|e\|_\infty\le E_0$ 与 $\|e_u\|_\infty\le E_1$。在 $du/\pi$ 上作 Parseval。对每个整数 $a\ge1$，
$$
 \sum_{j\in\mathbb Z}|e_j|\le \sqrt{2a+1}\,E_0+E_1/\sqrt{2a}.
$$
低频用 Cauchy–Schwarz，高频用 $\sum_{j>a}j^{-2}\le1/a$。可对任意多个 $a$ 取最小。若仅要 $L\le |j|\le H$（$1\le L\le H$），则 $\sqrt{2(H-L+1)}E_0$ 及 $E_1(\sum_{j=L}^H(2j^2)^{-1})^{1/2}$ 也各自是该带上界。无限尾 $|j|>K$ 可单取 $E_1/\sqrt{2K}$，也可在 $K$ 上方分带。不以节点差分代替 $E_1$。

## 整函数给出名义场的真正高频尾

在名义质量角 $x$ 用出口存下的有限多项式 $C,Y$，设 $J=\langle C\rangle>0$, $q=\sqrt{p''/p}>0$, $Z=Y/(p^2q)$，$C>0$。每个 $C_j$ 为实，$Y_j$ 为纯虚。归一原标签的整函数为
$$
 U(x)=x+\sum_{j=1}^d C_j\sin(2jx)/(jJ),\qquad U'=C/J .
$$
物理二形公式给出精确的积分
$$
 \bar f_k=\frac1{\pi J}\int_0^\pi G_f(x)e^{-2ikU(x)}\,dx,
 \qquad (G_\ell,G_m,G_n)=(1/p,qZ,p''(Z^2-C^2)).
$$
质量因子 $C/J$ 正好消掉三个二形分母。这项代换只使用 $U$ 在实轴上严格单调；复平面无需解逆映射。对 $s>0$，令 $b$ 是
$$
 \min_{x\in\mathbb R}\left(s+\sum_{j=1}^d
       C_j\frac{\sinh(2js)}{jJ}\cos(2jx)\right)
$$
的有向下界。正频积分平移到 $x-is$，两侧垂直边因 $U(x+\pi)=U(x)+\pi$ 抵消，负频由实性取共轭。若 $b>0$ 且 $M_f\ge\sup_x|G_f(x-is)|/J$，则
$$
 \sum_{|k|\ge K}|\bar f_k|\le
       \frac{2M_f e^{-2Kb}}{1-e^{-2b}}\quad(K\ge1).
$$
$M_f$ 可由各分量系数绝对值乘 $2\cosh(2js)$ 后求和取得。用 $N$ 个周期等距点下包上式中的实余弦多项式并再扣 $\|b_s''\|_\infty\pi^2/(8N^2)$ 即覆盖全$x$：这是相邻两节点线性插值的二阶余项。所有有效移线宽度可分别取最小上界。

## 名义中频、Nyquist 和有限输入

在均匀原标签 $u_j=j\pi/N$ 上，先给 $U^{-1}(u_j)$ 一个浮点提议 $x_j$，再以 $J|U(x_j)-u_j|/\min C$ 作真逆的闭半宽。由这些有向点值取归一 DFT，得名义函数三角插值 $I_N\bar f$ 的全部系数。$N$ 偶数时 Nyquist 实值平均分给正、负两频。其他正频都以双边复系数计数。绝对收敛保证精确别名公式，各真高频的别名分配总绝对权不超过一，故
$$
 \|\bar f-I_N\bar f\|_{A}\le 2\sum_{|k|\ge N/2}|\bar f_k|,
 \quad \|v\|_A=\sum_k|v_k|.
$$
于是 $\|f-P\|_A$ 可由三个独立上界相加：真实场差 $e$ 的 Parseval 界，区间 DFT 对 $I_N\bar f-P$ 的有限系数逐项和，以及上述可求和的余尾。每个频带也可采用该全表和相应的真实场差界；不同带的同一全表尾余量若另作合并只需付一次。桥端变体如更换了二进制系数 $P$，须对新的有限系数重新比较。这样得到的量控制真实物料角上的全部谐波，不需要将不精确的 $n_{uu}$ 逐点贯穿整桥。其用于三条 Codazzi 延拓后的误差还依赖实际延拓算子各频的范数。闭帽的 Gauss、真实位姿、全管以及改变像集的标记仍各自需要验证。
