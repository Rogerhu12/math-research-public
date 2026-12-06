# 原两个 Cartan 商重合时的三环类域与混合层的尖点轨

2026-12-06。设 $E/\mathbf Q$ 非 CM，$p>37$ 是实际非裂 Cartan 正规化子异常素数，$p\equiv1\bmod4$，$j(E)=t^3,\ t\in\mathbf Q$。设 $K$ 为原模 $p$ 正规化子的商二次域，$B=t^2+12t+144$，$K_3=\mathbf Q(\sqrt{-3B})$。本文限于 $K=K_3$。以 $L$ 表示原模三射影域，$H_f(K)$ 表示 $K$ 中序 $\mathbf Z+f\mathcal O_K$ 的环类域。结论是

$$
 L\subset H_3(K),\qquad 3\mid D_K\ \Longrightarrow\ L\subset H_1(K).
 \tag{1}
$$

若 $h_K=1$，则 $K=\mathbf Q(\sqrt{-d})$，其中 $d=7,19,43,67,163$，且 $L=H_3(K)$。标记 $X_E(3)$ 指用原剩余三挠作扭的完整辛模曲线（任一合法 Weil 乘子）。置 $X=X_E(3)\times_{X(1)}X_{\rm ns}^+(p)$ 并光滑紧化，$W=L\mathbf Q(\zeta_p)^+$。对一切数域 $F$ 有

$$
 \#\{\text{$F$ 上的闭尖点}\}=\#\{\text{$F\cap W$ 的无穷位}\}\le r_1(F)+r_2(F).
 \tag{2}
$$

式 (2) 对所有满足开头假设的 $h_K$ 成立。

## 1. 原三射影域

[R1320](../results/R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) 的模三标记以及 [R2004](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md) 第一节给出 $\operatorname{Gal}(L/\mathbf Q)=D_8$（阶八），$L/K$ 是循环四次。真 $D_8$ 用 Lemos 排除有理三同源和分裂 Cartan 正规化子，不是单从行列式推出。三处以外先看潜好素数 $q\ne p$。取使曲线好约化的有限惯性像 $I$；在素于 $q$ 的 Tate 模上它由特纤维椭圆曲线的同一群自同构实现。在模 $p$ 上忠实，因为这有限群阶只含 $2,3$，其模 $p$ 的核亲 $p$。在 $G_K$ 内它落在非裂 Cartan，且惯性行列式为一，所以该子群是阶整除 $p+1$ 的循环群。因 $v_2(p+1)=1$，其二部分至多是唯一阶二元，即几何 $[-1]$；奇部分到阶四的 $\operatorname{Gal}(L/K)$ 无像。故 $L/K$ 在这些素点全未歧，包括剩余特征二。若 $q\ne3,p$ 潜乘，过至多二次扭用 Tate 模型，$v_q(j)=3v_q(t)$ 使模三惯性的幺幂部分为一，二扭只乘标量。

在 $p$，原 $j$ 潜好且特纤维超奇。[R15](../results/R15-ramification-splitting-and-cube-numerator.md) 第六节。$3\mid v_p(\Delta_{\min})$；$p>3$ 的良化分歧指数 $12/\gcd(12,v_p\Delta_{\min})$ 整除四。$p\equiv1\bmod4$ 排除超奇 $j=1728$ 特纤维，其余特纤维的自同构群阶为二或六。所以该指数至多二，模三射影惯性平凡。这也涵盖 $p\mid j$。

原三处 $L/K$ 次数四与三互素，故仅可温歧，局部特征在 $1+\mathfrak p$ 平凡。任一 $\mathbf Q_3^\times$ 元素的局部 Artin 作用在 $L/K$ 的总乘积亦平凡，这是二面体群对其旋转子群的转移：旋转及其共轭互逆，反射平方为一。这里 $3$ 在 $K$ 不裂：R2004 第一节写 $d=3^e b_0$，$b_0$ 仅含 $1\bmod3$ 的素因子，故 $3\nmid d$ 时 $-d\equiv-1\bmod3$。因而三上仅一位，局部特征杀 $\mathbf Z_3^\times(1+3\mathcal O_{K,3})$。其余有限处它杀全部单位。环类域的 idèle 定义即给 (1) 首式。若三分歧，$\mathcal O_{K,3}/\mathfrak p=\mathbf F_3$，每个单位是有理单位乘 $1+\mathfrak p$；此时三处也全未歧，得次式。因此在此支真实普通理想类群须有循环四次商，且其指数二子扩张是 $K\mathbf Q(\sqrt{-3})$，后者由原模三行列式给出。

若 $h_K=1$，非平方 $B$、$p$ 在 $K$ 惰，以及上述 $d$ 的分解，排掉九个虚二次类数一域中的 $d=1,2,3,11$。剩余五域单位均为 $\{\pm1\}$ 且三惰，其三环类数 $3-(-1)=4$，故 (1) 给等号。此处对原二挠符号域没有固定假设。[R1331](../results/R1331-original-fixed-cube-class-CM-comparison-and-four-entangled-fields.md) 已在固定二号且足够大的另外条件下给同一原曲线的实际 $6p$ 标记；该四域全模同构仍按原量词引用。

## 2. 为什么任何常数扩张都不给严格的尖点盈余

几何上 $X_E(3)$ 的尖为原三挠非零向量模 $\pm1$，即四条 $\mathbf F_3$ 直线。原完整曲线的尖向量带 $\mu_3$，行列式逆扭在此是标量且已除去；原 Galois 作用正是 $D_8$ 的传递四点作用，换 Weil 乘子仅作共轭。复共轭矩阵有特征值 $1,-1$，固定恰两条线。因此任取它固定的一条，其稳定子阶二，恰是 $\langle c\rangle$。

$p$ 正规化子曲线的几何尖数 $(p-1)/2$、宽 $p$，其尖域为 $\mathbf Q(\zeta_p)^+$ 的单一正则轨。[R4](../results/R4-runge-cover-obstruction.md) 第二节的向量和行列式描述：非裂 Cartan 传递作用在非零向量上，正规化子中固一个 $\pm v$ 者的行列式恰 $\{1,-1\}$。式 (1) 与 $p$ 在 $K$ 未歧使 $L/\mathbf Q$ 在 $p$ 未歧，故与在 $p$ 全歧的 $\mathbf Q(\zeta_p)^+$ 线性无交。

混合曲线几何连通，因 $\mathrm{SL}_2(\mathbf Z)$ 到 $3,p$ 两处的约化独立满射。两个尖宽 $3,p$ 互素，几何归一化在每对尖上恰有一个尖。其 Galois 作用是上述两个实际尖集合的乘积，故若 $G=\operatorname{Gal}(W/\mathbf Q)$，全部尖构成一个 $G/\langle(c,1)\rangle$，而 $(c,1)$ 正是 $W$ 的真复共轭。对 $F_0=F\cap W$，$H=\operatorname{Gal}(W/F_0)$ 亦为 $G_F$ 在 $W$ 的像。取逆把 $H\backslash G/\langle(c,1)\rangle$ 与 $\langle(c,1)\rangle\backslash G/H$ 双射；后者直接计 $F_0$ 嵌入的复共轭轨，即其无穷位数。任一 $F_0$ 无穷位至少有一个 $F$ 的延拓，证毕。

单独 $p$ 层的子群扩域计数已在 R4，固定高斯 CM 参考完整奇水平的有理尖轨已在 [R139](../results/R139-all-odd-cm-images-and-exact-cusp-orbits.md)。这里 (2) 检验原同商三层扭及单独 $p$ 正规化子的纤积，对所有中间域给精确值。带有限分母的 $S$-整点还须把有关有限位加入 $S$，不能由通常 Runge 的严格轨道条件得到高度。式 (1) 的环类限制本身没有给 $h_K>1$ 或真实五域原点的绝对排除。