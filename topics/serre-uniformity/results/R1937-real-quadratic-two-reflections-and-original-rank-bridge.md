# R1937：同一实二次域的双反射周期生成与原三次无导数秩桥

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。整同余、真实序与原点秩桥已逐项核定。记 $p>37,\ p\equiv1\bmod12$，$k$ 为在 $p$ 惰性的任意实二次域，$X=X_{\rm ns}^+(p)$，$c$ 为 $\mathbf Q$ 模型的复共轭。此稿论证以下命题：$H_1(X(\mathbf C),\mathbf Q)^-$ 由 $k$ 的、在原 $p$ 标记处极大的实际闭环面周期张成。于是对 $X$ 上每个权二本征系统 $g$，有完全奇环类角色 $\alpha$，有限导子素于 $p$，使 $L(g/k,\alpha,1)\ne0$。不要求 $k$ 的全正单位在 $\mathbf F_{p^2}$ 有大乘法阶。对 $k$ 为原全实 $S_3$ 二挠域的二次子域，§6的严格 Selmer 与真实点判据遂仅需同一个 $g$ 的原 $L(g/k,\theta,1)\ne0$。下文没有给最后这个规定的偶三次角色的普遍非零。

## 1. 标记、局部环面与任意同调类的代表

固定非实共轭标记 $Z=\{z,z^p\}$，$z\in\mathbf F_{p^2}\setminus\mathbf F_p$。在该坐标用 $\Gamma\subset\mathrm{SL}_2(\mathbf Z)$ 表示模 $p$ 保这个无序点对的子群。各标记给同构的曲面，因为非裂 Cartan 的行列式满射且 $\mathrm{SL}_2(\mathbf Z)\to\mathrm{SL}_2(\mathbf F_p)$ 满射。对 $\gamma\in\Gamma$，$[\gamma]$ 记紧曲面上的绕行有理同调类。映射 $\gamma\mapsto[\gamma]$ 的像张成 $H_1(X,\mathbf Q)$，其中椭圆、抛物元素的像均为零。这由上半平面的轨道空间紧化的标准基本群描述直接推出。

在 $k_p$ 的整数环取 $\tilde z$ 抬升 $z$。以 $\xi\mapsto\bar\xi$ 记 $k_p/\mathbf Q_p$ 的共轭。用 $D(\tilde z)$ 表示在两直线 $(\tilde z,1)^t,(\overline{\tilde z},1)^t$ 上分别作用 $\xi,\bar\xi$ 的矩阵代数，得到 $\iota:k_p\hookrightarrow M_2(\mathbf Q_p)$。两直线基底的行列式是单位，故 $\iota(\mathcal O_{k,p})\subset M_2(\mathbf Z_p)$，模 $p$ 是由 $Z$ 指定的非裂子代数。置 $a_0=\tilde z+\overline{\tilde z}\in\mathbf Z_p$（下文与整数取同余时用其指定精度的整数代表），$R_x=\left(\begin{smallmatrix}-1&x\\0&1\end{smallmatrix}\right)$。$R_{a_0}$ 交换上述两直线，故在 $D(\tilde z)$ 上作用为域共轭。

取一个全正实单位 $\varepsilon>1$。令 $s=v_p(\varepsilon^{p+1}-1)\ge1$（非零代数数保证有限），则 $\iota(\varepsilon^{p+1})=I+p^s M$。$M\bmod p$ 是原非裂代数中非零迹零元：首项非零，且行列式一给迹零。因 $p$ 奇，它非标量，无 $\mathbf F_p$-本征直线，特别 $M_{21}\not\equiv0\bmod p$。选正整数 $h$ 使 $hM_{21}\equiv2\bmod p$。令
$$
 n_0=(p+1)h,\qquad \gamma_0=\iota(\varepsilon^{n_0}),\qquad L=2s+1.
$$
则 $\gamma_0\equiv I+p^s hM\bmod p^{s+1}$，$R_{a_0}\gamma_0 R_{a_0}=\gamma_0^{-1}$。

任意给定的 $[\gamma]$ 均有一个仍在 $\Gamma$ 中、且 $\gamma\equiv\gamma_0\bmod p^L$ 的代表。首先模 $p$ 的正规化子行列式一部分由外陪集元素生成。对非裂环面，外陪集任一元素形如 $x\mapsto t\bar x$，行列式一迫 $N(t)=-1$，因而平方 $-I$ 且迹零。所有这样的元素都在 $\mathrm{SL}_2(\mathbf F_p)$ 中共轭于 $S=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$：它们同特征多项式，中心化子行列式满射，可调整共轭矩阵行列式。共轭矩阵抬到 $\mathrm{SL}_2(\mathbf Z)$，所得四阶椭圆元素在 $\Gamma$，紧同调类零。两外陪集元素的积遍历环面。于是可先调至 $\gamma\equiv I\bmod p$。

对 $i\ge1$，层 $\ker(\mathrm{SL}_2(\mathbf Z/p^{i+1})\to\mathrm{SL}_2(\mathbf Z/p^i))$ 的一阶与 $\mathfrak{sl}_2(\mathbf F_p)$ 等同。记 $U=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$。所有 $P U^{p^i t}P^{-1}$（$P\in\mathrm{SL}_2(\mathbf Z)$，$t\in\mathbf Z$）在 $\Gamma(p)$ 内，紧同调为零，首项给 $\mathrm{Ad}(\bar P)(tE_{12})$。这些元张成整个迹零空间：共轭可得 $E_{21}$ 和一个非零对角项的幂零元，例如用 $\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$ 共轭 $E_{12}$。逐层调整到 $\gamma_0\bmod p^L$ 即得。此法调整群元素，不改变紧同调类。

## 2. 两个抛物调整与第一辅助素数

写 $\gamma=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$。$A\equiv1\bmod p$，$C/p^s\equiv2\bmod p$。在左边乘 $U^{p^Lt}$，用等差数列素数定理把 $A$ 换为任意充分大的正素数，避开 $2p d_k(p+1)$；进程的首项与模互素，因 $(A,C)=1$ 且 $p\nmid A$。仍记调整后元素为 $\gamma$。再左乘 $\left(\begin{smallmatrix}1&0\\p^Lt&1\end{smallmatrix}\right)$，可把 $C$ 调为 $p^s C_1$，其中 $C_1$ 在既定可逆类 $C/p^s\bmod p^{L-s}A$。另可选 $C_1$ 是素数，完全分裂于 $k(\sqrt\varepsilon)$，并且 $C_1\equiv-1\bmod4(p+1)$，避开全部既有有限坏素数。确实 $F=k(\sqrt\varepsilon,\zeta_{4(p+1)})$ 是 Galois（$\bar\varepsilon=\varepsilon^{-1}$），$k(\sqrt\varepsilon)$ 完全实。取 $F$ 上复共轭，其与指定圆分域 $\mathbf Q(\zeta_{p^{L-s}A})$ 的任一指定元相容；两域交为 $\mathbf Q$，因为 $F$ 在 $p,A$ 未分歧（可令 $A$ 避开 $2d_k(p+1)$），后者只在这些素数分歧。Chebotarev 给所要素数。

最后的 $\gamma$ 仍给同一 $[\gamma]$，仍等于 $\gamma_0$ 模 $p^L$。在 $C_1$ 两个分裂剩余域中，$\varepsilon$ 的阶相同，记 $d_1$。因它是平方，$d_1\mid(C_1-1)/2$，而 $(C_1-1)/2\equiv-1\bmod 2(p+1)$。又 $C_1\equiv2\bmod p$。因此
$$
                 (d_1,p(p+1))=1,\qquad d_1\text{ 为奇数}.                       \tag{1}
$$

## 3. 第二辅助素数与精确 Pell 迹

选素数 $m$ 同时满足
$$
 m\equiv 2A-a_0 C \pmod{p^{s+1}C}
      \quad\bigl(p^{s+1}C=p^{2s+1}C_1\bigr),\qquad
 m\text{ 在 }k\text{ 中分裂},\qquad
 (m-1,(p+1)_{\rm odd})=1,\qquad 8\mid d_m,                                  \tag{2}
$$
其中 $d_m=\operatorname{ord}_{\mathbf F_m^\times}(\varepsilon)$，两素处均相同。首式用 $a_0\bmod p^{s+1}$ 任一整数抬升定义；其 $p$ 分量为 $2\bmod p$，其 $C_1$ 分量为 $2A\bmod C_1$，都是单位，且 $p\nmid m-1$。

这里给 (2) 的有限扩张论证。取 $j$ 足够大，使实根 $\lambda_0=\varepsilon^{1/2^j}$ 不在任何阿贝尔 $\mathbf Q$ 扩张中；若属于，则 $k(\lambda_0)/k$ 正规且全实，根的实共轭仅 $\pm\lambda_0$，所以 $\varepsilon^{1/2^{j-1}}\in k$，在该域为单位。这与固定非挠单位在秩一单位格中不能任意二幂整除矛盾。取一个圆分域 $\mathcal B$，包含 $k$、$\mu_{2^{j+2}}$、$\mu_{d_k}$、$\mu_{(p+1)_{\rm odd}}$、$\mu_{p^L C_1}$；取由这些整数组成的最小公倍数作为导子即可。指定其元素按 (2) 的 $p,C_1$ 余数，在二幂部分为一，在每个奇 $\ell\mid p+1$ 处为非一平方模 $\ell$，在其余奇 $\ell\mid d_k$ 处为一。因为 $3\nmid p+1$，这里须选非一平方时 $\ell\ge5$。到素数幂取平方抬升。冲突的素数 $p,C_1$ 都不整除 $2d_k(p+1)$；因此指定相容，也因在 $d_k$ 模各处均为平方而固定 $k$。

$\mathcal B(\lambda_0)/\mathbf Q$ Galois，$\mathcal B$ 已含所有所需单位根，而 $\varepsilon$ 的另一共轭为倒数。$\lambda_0\notin\mathcal B$，故可选上述元素的一个延拓在 $\lambda_0$ 上非恒等。该延拓固定 $\mu_{2^j}$ 和 $\varepsilon$，在多项式 $X^{2^j}-\varepsilon$ 的根集上无固定点。Chebotarev 给不分歧素 $m$，在一个上方素点处取该特定 Frobenius；$\varepsilon$ 模 $m$ 不是 $2^j$ 次幂。写 $\varepsilon=g^e$，$g$ 为 $\mathbf F_m^\times$ 生成元。非 $2^j$ 次幂给 $v_2(e)\le j-1$，而 $m\equiv1\bmod 2^{j+2}$，故 $v_2(d_m)=v_2(m-1)-v_2(e)\ge3$。这样证明 (2)。

设 $Q=(p+1)p^L$。取任意大正整数 $n$ 满足
$$
       n\equiv n_0\bmod Q,\qquad n\equiv0\bmod d_1,\qquad
       n\equiv d_m/4\bmod(d_m/2).                                             \tag{3}
$$
前两式互素；第三式与头两式均相容。其在 $d_m$ 各奇素幂上是零，与同一奇素可能来自 $d_1$ 的零条件相同。由 $m\equiv2\bmod p$ 与 (2)，$d_m$ 的奇部同 $Q$ 互素。在二部，$v_2(Q)=1$、$n_0$ 偶而 $8\mid d_m$。所以 (3) 有解，不需要 $d_m$ 与 $d_1$ 的奇部互素。

置 $T_n=\varepsilon^n+\varepsilon^{-n}\in\mathbf Z$。在 $m$ 上，$\varepsilon^{2n}\equiv-1$，故 $m\mid T_n$。定义
$$
            a=(2A-m)/C,\qquad b=(T_n^2/m-2D)/C.                                \tag{4}
$$
$a$ 是整数且 $a\equiv a_0\bmod p^{s+1}$，由 (2)。对 $b$，须验证 $T_n^2\equiv m(2D+a_0 C)\bmod p^{s+1}C$。在 $C_1$，左边是 $4$，右边是 $4AD\equiv4$。在 $p^L$，$\varepsilon^n\equiv\varepsilon^{n_0}$，因为 $\varepsilon^{p+1}\equiv1\bmod p$，足够高的 $p$ 次幂逐层提高精度。模 $p^L$ 以 $\gamma_0$ 置换 $\gamma$ 有效；$m\equiv2A-a_0 C$。对任意 $\det\gamma=1$ 都有直接矩阵恒等式
$$
 \operatorname{Tr}(\gamma R_b\gamma^{-1}R_a)+2=(2A-aC)(2D+bC).                \tag{5}
$$
在 $(\gamma,a,b)=(\gamma_0,a_0,a_0)$ 因 $R_{a_0}$ 反转 $\gamma_0$，左边等于 $\operatorname{Tr}(\gamma_0^2)+2=(\operatorname{Tr}\gamma_0)^2$。故所需 $p^L$ 同余成立。由此 $b\in\mathbf Z$ 且 $b\equiv a_0\bmod p^{s+1}$。

## 4. 同一负类、同一域与指定的剩余标记

令 $\delta=\gamma R_b\gamma^{-1}R_a$。两个反射均在模 $p$ 交换 $Z$，行列式为 $-1$，它们在原曲面上经反全纯动作代表同一个复共轭 $c$（可从标准全水平复共轭 $\xi\mapsto-\bar\xi$ 及有限标记 $\operatorname{diag}(-1,1)$ 直接下降）。$R_bR_a$ 是 $\Gamma(p)$ 内的上抛物元或恒等元。于是 $\delta=\gamma(R_bR_a)(R_a\gamma^{-1}R_a)$ 在 $\Gamma$，且
$$
                             [\delta]=(1-c_*)[\gamma].
$$
(4)–(5) 给 $\operatorname{Tr}\delta=T_n^2-2=\varepsilon^{2n}+\varepsilon^{-2n}$，故实际双曲矩阵 $\delta$ 的特征值精确为 $\varepsilon^{\pm2n}$，生成的有理代数正是 $k$。另一方面，$\delta\equiv\gamma_0^2\bmod p^{s+1}$，所以 $(\delta-I)/p^s$ 在 $M_2(\mathbf Z_p)$ 中，其模 $p$ 为 $2hM$，在 $Z$ 指定的非裂子代数中非标量。由不分歧二次扩张的整数基准则（迹判别式单位），$\mathbf Z_p[(\delta-I)/p^s]=\mathcal O_{k,p}$，其剩余标记恰为原来的 $Z$。这一步不从标量的 $\bar\delta=I$ 猜剩余特征线。

将 $\mathbf Z^2$ 看成这个 $k$ 的一维模内的格，乘子环为某个二次序 $\mathcal O$，$p$ 处极大。该格对应真分式理想，亦可逆：任一格缩放后形如 $I=\mathbf Z+\mathbf Z x$。若 $Ax^2+Bx+C=0$ 为本原整方程，则乘子环为 $\mathbf Z+\mathbf Z Ax$（乘 $x$ 要求 $A\mid bB,bC$ 从而 $A\mid b$）。因 $x+x'=-B/A,\ xx'=C/A$ 且 $(A,B,C)=1$，有 $I\bar I=(1/A)\mathbf Z+\mathbf Zx$，即乘子环的 $1/A$ 倍。$\delta$ 是该序的全正单位，其绕行同调是这一个取向窄理想类的基本闭周期的非零整数倍（取相反实嵌入时变号）。该周期保留 $p$ 处原非裂 Cartan 标记。$\gamma$ 任意，故如此获得的原 $p$ 对齐的 $k$ 闭周期包含负紧同调的生成元的非零有理倍数；更具体，构造出的 $[\delta]$ 本身已是负类。

## 5. 完全奇的环类伴随与原三次秩差

为每个构造所用的序，取全套窄理想闭周期 $C_b$，并在 $p$ 保持同一局部环面标记。在上下半平面的 Shimura 模型中，实共轭保持正一参数环面流的参数，左乘负范数元将下半平面搬回上半平面，因与该流交换而保持环面方向，给 $c_*C_b=C_{\kappa b}$，$\kappa$ 是窄到宽的符号核元素。若在给定的 $g$ 上所有完全奇、导子素于 $p$ 的环类角色的 $L(g/k,\alpha,1)$ 都为零，则对每套周期函数 $b\mapsto\int_{C_b}\omega_g$ 的所有完全奇 Fourier 系数均为零。此处只用 Waldspurger 公式的必要方向，即非零环面周期蕴含非零中心值；每个有限层环面轨道分解给窄类周积分之和，稳定全正单位对各类相同。在 $p$ 环面是未分歧整 torus，其全体单位固定原向量，角色不在此处分歧。即使角色的实际导子比所取序小，这个方向仍然适用。Fourier 反演迫这些函数在 $b\mapsto\kappa b$ 下不变，因此其 $c$-负投影周期全部为零。由 §4，它们张成 $H_1(X,\mathbf Q)^-$。任一非零全纯特征微分在此负部不可能恒为零：实 Hodge 结构将正、负实同调交换，或用实归一新形式的实虚周期对偶。矛盾。遂有完全奇的 $\alpha$ 对同一 $g$ 非零。


## 6. 原实三次标准分量的任意系数秩零

现在取同一原 $p\equiv1\bmod12$、$j(E)>1728$ 的异常点。
令 $H=\mathbf Q(E[2])$，$k$ 为其二次子域，
$\tau=\operatorname{Ind}_k^{\mathbf Q}\theta$ 为原有理标准表示，$F$ 为任一二挠点的三次定义域。R1271 给 $\theta$ 是宽环类三阶角色，$p$ 在 $k$ 惰且在 $H$ 未分歧。
对于 $X$ 上任意新形式 $g$，假设
$$
                         L(g\otimes\tau,1)\ne0.                 \tag{6}
$$
§5 对这个同一个 $g$ 给完全奇 $\alpha$，导子素于 $p$，使
$L(g/k,\alpha,1)\ne0$。于是两个值的乘积非零。

Darmon–Rotger Lemma 6.9（只用角色提升部分）给有限阶射线角色
$\theta_0,\alpha_0$，均在 $p$ 未分歧，满足
$\theta=\theta_0/\theta_0'$、$\alpha=\alpha_0/\alpha_0'$。
令
$$
 \beta_1=\theta_0\alpha_0,\qquad
 \beta_2=(\theta_0'\alpha_0)^{-1},\qquad
 \rho_i=\operatorname{Ind}_k^{\mathbf Q}\beta_i .
$$
因两原角色无穷号相反，两个 $\beta_i$ 都为混合符号，$\rho_i$ 都奇。
它们不可约，因为 $\alpha\ne\theta^{\pm1}$；这亦允许 $\alpha$ 为二次亏格角色。
两行列式互逆，两个 Artin 导子均素于 $p$，且该文式 (158) 给
$$
 \rho_1\otimes\rho_2
   =\tau\oplus\operatorname{Ind}_k^{\mathbf Q}\alpha,\qquad
 L(g\otimes\rho_1\otimes\rho_2,1)
   =L(g\otimes\tau,1)L(g/k,\alpha,1)\ne0.                         \tag{7}
$$
奇二面体表示给真正的尖权一 theta 新形式。这里不用仅针对椭圆因子的
Darmon–Rotger 算术推论，而使用下面的一般系数结论。

记 $K_g$ 为 Hecke 域，$A=A_g/\mathbf Q$ 为有理简单新商。
$g$ 非 CM：其水平为 $p^2$，任何 CM 虚二次域只能在 $p$ 分歧，而
$p\equiv1\bmod4$ 时不存在这样的虚二次基本判别式。
有无穷多个在 $k$ 惰、$a_\ell(g)\ne0$ 的好素数 $\ell$。否则在几乎每个素处
$g$ 和 $g\chi_k$ 同 Hecke 迹，强重数一将迫二者相同；但 $k$ 有一个分歧素数
$q\ne p$，在该处 $g$ 未分歧、其 $\chi_k$ 扭分歧，矛盾。

选这样的 $\ell>5$，避开所有 Artin 导子及 $K_g$ 的分歧。至少一个
$\lambda\mid\ell$ 上 $a_\ell(g)$ 是单位；若所有位都非单位，则
$a_\ell(g)/\ell$ 是代数整数，所有复嵌入的绝对值由 Deligne 小于一，
与其非零矛盾。在这个系数位上 $g$ ordinary。两个 $\rho_i$ 在惰性
Frobenius 处均为迹零可逆矩阵，各自两个特征根不同。权二水平与两权一水平互素，
nebentype 乘积为一。故 BSV Assumption 1.3 的四项均满足。
其 Theorem B 与 (7) 给
$$
 H_f^1(\mathbf Q,V_\lambda(A)\otimes\tau)
 \longrightarrow H^1(\mathbf Q_\ell,V_\lambda(A)\otimes\tau)
                         \quad\text{为零映射}.                 \tag{8}
$$
这里写的是严格局部化为零，未断言整个 Selmer 群为零。
必要时先扩充到三形式共同系数域，再以忠实平坦性下降。

设 $M=e_\tau(A(H)\otimes\mathbf Q)$。任一有理 $S_3$ 映射
$u:\tau\to M$ 给等变 Kummer 类；在 $H$ 上限制后 $\tau$ 平凡，
(8) 逐个有理基向量说明 $u$ 的实际点的 $\lambda$-对数分量为零。
所有这些 $u$ 的像张成 $M$。选一个位于 $\lambda$ 上的系数嵌入
$\sigma:K_g\hookrightarrow\overline{\mathbf Q}_\ell$；
通过固定 $\overline{\mathbf Q}$ 嵌入，$A_{\overline{\mathbf Q}}$ 上对应的
Hecke 特征微分 $\omega_\sigma$ 是非零代数微分。
所有 $M$ 中的实际点的对数遂落在同一代数真超平面
$W=\ker\omega_\sigma$。

若 $M\ne0$，清分母取非挠实际点 $Q\in A(H)$，其有理张量在 $M$。
整个有限 Galois 轨道都在 $M$，在固定的 $\ell$ 位上对数均落在 $W$；
非挠点的局部对数非零，因为在有限 $\ell$ 进扩域的好约化阿贝尔簇上，
局部对数的核是挠点。Fuchs–Pham Theorem 2.2 对每个轨道点分别给
包含该实际点、Lie 代数包含于 $W$ 的代数子群。它们的和仍是真代数子群，
且包含整个轨道生成的群。该群的 Zariski 闭包定义于 $\mathbf Q$，
单位分支正维；$A$ 的 $\mathbf Q$-单性迫其为整个 $A$，矛盾。
因此 $M=0$，从 $\operatorname{Ind}_{C_2}^{S_3}1=1\oplus\tau$ 得
$$
       L(g\otimes\tau,1)\ne0
       \quad\Longrightarrow\quad
       \operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q).             \tag{9}
$$
任意系数域均已处理，不要求所有系数位普通，也不要求 $L'(g,1)\ne0$。

## 7. 证明范围与一手来源

负同调生成是在固定 $k$、固定原 $p$ 标记上证明的；构造中辅助序的导子可以变化，
但始终素于 $p$。辅助奇角色只支付 (7) 的第二值，未替换原偶三次 $\theta$。
本条本身仍没有证明对每个原 $E,p$ 都存在 (6)；原指定周期的判别式范围另行证明。

环面周期所用的一般公式是
[Cai–Shu–Tian，§2、式 (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)：
该处允许任意数域上的二次扩张，不限 CM。对有限阶角色取纯张量与其复共轭，
非零周期的模方等于真实中心值乘局部因子及非零规范化常数。
非零全局周期已经给各局部 toric 泛函非零，所以满足局部符号条件；
本证明只用“周期非零蕴含中心值非零”，不另行假设原新向量是每处规范化测试向量。

算术输入为
[Darmon–Rotger，Lemma 6.9 与式 (158)](https://web.mat.upc.edu/victor.rotger/docs/DR2.pdf)、
[Bertolini–Seveso–Venerucci，Assumption 1.3、Theorem B](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf)、
[Fuchs–Pham，Theorem 2.2](https://arxiv.org/pdf/1502.00768)。
[Ash–Yasaki，Theorem 12.7](https://arxiv.org/pdf/2006.01257) 在 GRH 下的一般全同调生成定理
只用于说明背景，未作为本条的输入；这里的限定同余群、负部和实际 $p$ 极大标记均由 §§1–4 的构造直接支付。
