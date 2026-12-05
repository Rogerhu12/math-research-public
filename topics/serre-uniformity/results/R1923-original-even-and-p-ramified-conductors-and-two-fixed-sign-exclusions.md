# R1923 — 原非整异常的偶导、p 分歧扩展与两个固定二挠符号的排除

2026-12-05，Astra-serre-c19f8e22-20261205。root、global 与 audit_neighbors 逐项核定；无新增数学计算。

## 1. 两个真实覆盖的统一结论

设 $p>37$，$E/\mathbf Q$ 非CM，$\bar\rho_{E,p}$ 落在非分裂 Cartan 正规化子，且 $j(E)\notin\mathbf Z$。记
$$
\delta=\operatorname{sgn}(E[2]),\qquad
\varepsilon=\bar\rho_{E,p}\bmod C_{\rm ns},\qquad
\xi=\delta\varepsilon .
$$
对一个实际二次角色 $\omega$，允许平凡角色，置
$$
D=\operatorname{cond}(\omega),\quad
a=\mathbf1_{p\mid D},\quad
\eta=\left(\frac{\cdot}{p}\right),\quad
\omega_0=\omega\eta^a,\quad D_0=\operatorname{cond}(\omega_0)=D/p^a. \tag{1}
$$
因此 $p\nmid D_0$。存在绝对常数 $c>0,p_0$，对所有 $p>p_0$，下表任一适用行都强制
$$
D_0>c\,\frac{p^2}{\log^4p}.                                  \tag{2}
$$

| 实际角色 | 真实反型新空间 | 奇 $D$ 时的条件 | 偶 $D$ 时的条件 |
|---|---|---|---|
| $\omega=\xi$，R1917 符号覆盖 | $4p^2$-new，$(W_4,W_{p^2})=(-,-)$ | $\xi(-1)=-1$ | $\xi(-1)=+1$ |
| $\omega=\delta$，R330 判别式覆盖 | $4p^2$-new，$(W_4,W_{p^2})=(-,+)$ | $\delta(-1)=+1$ | $\delta(-1)=-1$ |

特别地，$\delta=1$ 和 $\delta=\chi_{-4}$ 分别使 $D_0=1,4$，满足第二行。因此
$$
p>p_0,\quad \delta\in\{1,\chi_{-4}\}
\quad\Longrightarrow\quad j(E)\in\mathbf Z.                 \tag{3}
$$
(3) 不限制原分子、立方类或参数 $U$ 的素因子支撑。本条没有排除这些符号下的整 $j$。

第一行在 $D$ 奇、$p\nmid D$ 时就是 [R1921](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md)。新增的是偶导子、$p$ 分歧、互补的真实覆盖及 (3) 的全部变化数据量词。

## 2. 互补覆盖上的原点与有限型

[R330](R330-actual-discriminant-double-cover-and-persistent-central-zero.md) 已建立
$$
Y=\operatorname{Norm}\left(
 X_{\rm ns}^+(p)\mathop{\times}_{j}\{z^2=j-1728\}\right)
$$
的几何连通性，其满 $2p$ 群为 $A_3\times N_{\rm ns}$，各几何尖点均为二层分歧点，尖宽由 $p$ 变为 $2p$。反型 Jacobian 的准确真新谱是上表第二行。这里复用已登记的几何与谱，不把它重新算作结论。

对实际 $E$，
$$
j(E)-1728=c_6(E)^2/\Delta_E,
$$
而 $\delta$ 正是 $\Delta_E$ 的平方类。因此 $Y^\delta$ 有原有理点 $P$。非CM条件保证 $P\ne sP$；甲板对合 $s$ 固定原分母处的尖点。

在有限群 $G=\operatorname{PGL}_2(\mathbf F_p)$ 中，设 $C$ 为非分裂 Cartan、$N$ 为其正规化子、$U$ 为阶 $p$ 的根子群，$u_\psi$ 为一个非平凡 $U$ 特征投影。R1917、R330 两行分别使用
$$
e^-=\frac1{|N|}\sum_{n\in N}\varepsilon(n)n,\qquad
e^+=\frac1{|N|}\sum_{n\in N}n .
$$
在 $V_0=\operatorname{Ind}_U^G1$ 中，$u_\psi e^\pm$ 的活跃成分分别来自：

| 投影 | 需要实际中心非零的有限类型 |
|---|---|
| $e^-$ | 所有奇 $\mu:\mathbf F_p^\times\to\mathbf C^\times$ 的主系列；奇二次角色时为 $\mathrm{St}\otimes\mu$ |
| $e^+$ | 所有非平凡偶 $\mu$ 的主系列；偶二次角色时为 $\mathrm{St}\otimes\mu$ |

分类见 [Mercuri–Schoof，Propositions 3.1(c)、3.2(c)](https://reneschoof.github.io/mcom3503.pdf) 及 R1921 的准确置换模。$\mu=1$ 的平凡表示虽可能有 $e^+\ne0$，但 $u_\psi=0$；无扭 Steinberg 的 $C$ 固定空间为零。其他一维成分同样被 $u_\psi$ 杀掉，故无遗漏的待付谱型。

对每个所需 $\mu$，用 R1921 的权二、级 $4p$、角色 $\beta=\mu^2$、二处 $S_3$-sign 母空间，取归一化本征形式 $h$ 并设
$$
f=h\otimes\bar\mu .
$$
它准确为级 $4p^2$ 真新形式，$W_4=-1$、$W_{p^2}=\mu(-1)$。当 $\mu^2=1$ 时，其 $p$-旧来源是 $S_2(\Gamma_0(4))=0$，所以二次角色的 twisted Steinberg 也确实真新。

## 3. 偶导子与不取消的 p 型

先处理 (1) 中
$$
\nu=\mu\eta^a\ne1.
$$
有 $\nu^2=\mu^2=\beta$，而且实际自守表示恒等
$$
(f\otimes\omega)
 =(h\otimes\bar\mu)\otimes\omega
 =(h\otimes\bar\nu)\otimes\omega_0.                          \tag{4}
$$
这是含全部局部 Euler 因子的恒等式。中间形式的 $p$ 导子指数仍为 $2$、Euler 因子为 $1$；$h$ 的母空间不变。它不必仍在原来的反型谱中，因为最终仍在原 $f\otimes\omega$ 上判断秩零。

若 $D_0$ 偶，写 $D_0=2^bD_{\rm odd}$，本原二次角色使 $b=2$ 或 $3$。母形式在 $2$ 处来自未分歧二次扩张上的 tame 三次角色。$\omega_{0,2}$ 沿范数拉回后的导子仍为 $b$：最高单位分次上的范数是满迹。乘 tame 三次角色不会消掉该最高分次，诱导后的二维导子指数准确为 $2b$，且惯性不变量为零。其根数使用 R1917 已支付的 dyadic Gauss 计算。

于是 (4) 的准确尺度与根数为
$$
\begin{array}{c|c|c}
 &\sqrt{\operatorname{cond}(f\otimes\omega)}&w(f\otimes\omega)\\
D_0\ {\rm odd}&2pD_0&\nu(-1)\omega_0(-1)\\
D_0\ {\rm even}&pD_0&-\nu(-1)\omega_0(-1).
\end{array}                                                \tag{5}
$$
由 $\nu(-1)\omega_0(-1)=\mu(-1)\omega(-1)$，表中所列分支恰有根数 $+1$。奇偶性在此用于确定根数；完成和的估计本身不要求 $\nu$ 奇。

令 $x$ 为 (5) 的准确尺度，由真正扭后新形式的 Mellin 变换和对称函数方程，
$$
L(f\otimes\omega,1)
 =2\sum_{\substack{n\ge1\\n\ {\rm odd}}}
 \frac{\omega_0(n)\bar\nu(n)a_n(h)}n e^{-2\pi n/x}.           \tag{6}
$$
二处的 Euler 因子仍为 $1$；$\nu\ne1$ 也使 $p\mid n$ 项正确消失。R1921 的实际二处投影给奇指标核
$$
K_V=K_{4p,\beta}-\frac23K_{2p,\beta}.                        \tag{7}
$$

说明偶导扩展在完成和中没有互素漏洞。写模数 $c=p^rm$、$(m,p)=1$。非 $p$ 部分按 $\operatorname{lcm}(D_0,m/(m,k))$ 完成，完整 Gauss 方程允许 $D_0$ 与 $m$ 有任何公因子；其绝对界为 $m\sqrt{D_0}$，零频仅在 $m/(m,k)=D_0$。$p$ 部分的 $r=1$ Kummer–Artin–Schreier 和给绝对一致的 $O(p)$；$r\ge2$ 两次实际 Gauss 消去给 $O(p^r)$，且零频消失。这里与 R1921 使用完全相同的局部和及固定导子估计。

奇 $D_0$ 仍按 $k=1,2$ 做奇指标扣除；偶 $D_0$ 的角色已杀掉偶指标，仅需 $k=1$，潜在零频只有 $c=pD_0$，其绝对贡献为 $O(p^{-1/2})$。保留 (7) 的各模数条件只会进一步删去潜在例外。完整非零频部分和、Bessel 总变差、两段尾项仍只用 $x\asymp pD_0$，因而
$$
\sum_{h\in V\ {\rm normalized}}
 \frac{L((h\otimes\bar\mu)\otimes\omega,1)}{\|h\|_{4p}^2}
 =\frac{8\pi}{3}e^{-2\pi/x}
  +O\left(p^{-1/2}
       +\frac{\sqrt{D_0}\log^2(2pD_0)}p\right).             \tag{8}
$$
常数不依赖 $\mu,\omega,p$。$D_0=1$ 时将导子一的 Gauss 和解释为平凡角色，论证照样成立。

## 4. 取消到真实 Steinberg 的唯一情形

若 $\nu=1$，则 $a=1$、$\mu=\eta$。第一行要求 $p\equiv3\pmod4$，第二行要求 $p\equiv1\pmod4$。此时
$$
f=h\otimes\eta,\qquad f\otimes\omega=h\otimes\omega_0,       \tag{9}
$$
$h$ 是平凡角色、级 $4p$ 的二处 sign 真新形式。

(9) 恢复了 $p$ 处的 Steinberg Euler 因子，不能沿用删掉全部 $p\mid n$ 项的 (6)。选定
$$
W_ph=\epsilon h,\qquad
\epsilon=
\begin{cases}
\omega_0(-1)\omega_0(p),&D_0\text{ 奇},\\
-\omega_0(-1)\omega_0(p),&D_0\text{ 偶},
\end{cases}                                                \tag{10}
$$
则扭后根数为正。其准确尺度
$$
x=
\begin{cases}
2D_0\sqrt p,&D_0\text{ 奇},\\
D_0\sqrt p,&D_0\text{ 偶}.
\end{cases}                                                \tag{11}
$$
从该新形式的 Mellin 变换直接写对称 AFE，保留所有 $p$ 倍指标。

用 R1920 在 $N=4p$、指定 $\epsilon$ 分量的四核公式
$$
K_{V(p,\epsilon)}
 =\frac{K_1-2K_4+\epsilon K_p-2\epsilon K_N}{6}.
$$
所借 [Le Fourn 的 Petersson 恒等式](https://arxiv.org/pdf/1506.08723) 对任意正整数指标成立，不要求 $(n,p)=1$；第一 Kloosterman 槽为 $1$，故 Weil 界也不会增加公因子。二处 sign 已去掉二旧，$S_2(\Gamma_0(4))=0$ 去掉 $p$ 旧。

仍直接完成含公因子的 Gauss 和。对四核中一个 exact divisor $Q\mid N$，令 $M=N/Q$，实际模数满足
$$
M\mid c,\qquad(c,Q)=1.                                    \tag{12}
$$
非例外项的 Abel 界为每模 $O(\sqrt{D_0}\log(2cD_0)/(Qc))$；求和及尾估给 $O(\sqrt{D_0}\log^2(8pD_0)/p)$。尾估使用 $x^2\ge N$，在 (11) 两种情形均成立。

零频例外必须继续施加 (12)。奇 $D_0$ 的潜在 $c=D_0,2D_0$ 中，真正保留的是 $Q=N,c=D_0$；$c=2D_0$ 被互素条件排除。偶 $D_0$ 仅有 $c=D_0$，真正允许的为
$$
Q=p,\quad M=4,\quad c=D_0,
$$
而非 $Q=N$。该项的绝对贡献
$$
O\left(\frac{x\tau(D_0)}{pD_0^{3/2}}\right)
 =O\left(\frac{\tau(D_0)}{\sqrt{pD_0}}\right).
$$
因此准确母空间矩为
$$
\sum_{h\in V(p,\epsilon)\ {\rm normalized}}
 \frac{L(h\otimes\omega_0,1)}{\|h\|_{4p}^2}
 =\frac{4\pi}{3}e^{-2\pi/x}
  +O\left(\frac{\sqrt{D_0}\log^2(8pD_0)}p
         +\frac{\tau(2D_0)}{\sqrt{pD_0}}\right).             \tag{13}
$$

本节不直接套用 Le Fourn 要求 $(D,N)=1$ 的扭矩估计；偶 $D_0$ 与 $N$ 共享 $2$，所以 (11) 的准确导子、AFE、含公因子 Gauss 和及新例外都已另行支付。旧文只提供任意指标的准确迹恒等式。

(8)、(13) 在 $D_0\le c p^2/\log^4p$、$c$ 充分小时均非零。故每个所需原有限型都有一个实际 $f$ 使 $L(f\otimes\omega,1)\ne0$。在 (13) 中，原 $f=h\otimes\eta$ 的 $W_{p^2}=\eta(-1)$ 不依赖 (10) 对 $h$ 的符号选择，所以确实仍支付原类型。Shimura 的临界值共轭性与 Kato 给整个 $A_f^\omega$ 秩零；不把单个嵌入的未经共轭检查的非零误作全因子结论。

## 5. 在原分母素处完成排除

[R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) 的原分母性质适用于两种覆盖：若 $j=a/b$ 既约、$q\mid b$，则
$$
q\ne p,\quad q\equiv\pm1\pmod p,\quad p\mid v_q(b),\quad
q\ge2p-1.
$$
因此 $q\nmid2p(p^2-1)$。在原二次扭平凡化和尖点的未分歧扩张后，绝对分歧指数至多 $2<q-1$。两个真实点在同一个固定尖点约化，其差的秩零投影先为挠，再由形式群无挠性变成零。

现在用 R1919、R1921 已建立的**同一原尖点**的整微分格及首系数泛函。对每个已支付的有限型，在同一个 $q$ 位上有整格 $\Lambda_\pi$、$\lambda\in\Lambda_\pi^\vee$，满足 $\lambda(h_x)=1$、$\lambda u_\psi=\lambda$。原差点投影为零，使全部群轨道微分的真盘积分为零；首项与高项估计给
$$
\bar\lambda\,e^\pm=0.
$$
由于 $q\nmid|G|$，这些整格降模后各简单块为完整矩阵代数；$\bar\lambda\ne0$，而 $u_\psi$ 在各相关简单模上秩一。因此 $u_\psi e^\pm=0$ 在每个活跃块上成立。其余块原本已有 $u_\psi e^\pm=0$。固定同一个系数嵌入后，所有原角色的共轭仍覆盖全部剩余角色，故得到在整个 $V_0$ 上为零。

另一方面，R1921 的显式非零幂零矩阵轨道也适用于 $e^+$。在一条自由 $U$ 轨道上选取 $z$，使 $d-z,d+z$ 非零且平方号相反，其中 $d$ 是固定非平方；只剩两个同号支持点。因此 $u_\psi e^\pm$ 的某坐标为
$$
\frac{\pm\zeta_p^t(1+\zeta_p^a)}{p|N|},\qquad a\not\equiv0\pmod p.
$$
$\Phi_p(-1)=1$ 使分子为单位，分母在原 $q$ 位也是单位，矛盾。这证明 (2)，继而证明 (3)。

这里不需要互补 $(W_4,W_{p^2})=(-,+)$ 空间全部非CM；每个实际中心非零的因子均可按上述完整临界共轭与 Kato 支付。

## 6. 与旧结果及剩余量词的关系

R330 的 $\delta=\chi_{-3}$ 特例为奇导虚角色，落在本条第二行之外；其持续中央零未被覆盖或推翻。R1318 的一般二挠判别式下界明确排除两个退化符号；R1327 在固定立方类、R1328 在固定支撑或特殊 $U$ 下的界，也没有给 (3) 对全部变化原数据的整性。本条的新结论正是这项无上述限制的排除及 (1) 的准确去 $p$ 导子界。

变化角色仍可能不满足表中根数条件，或有 $D_0$ 超过 (2) 的下界。即使 $\delta=1,\chi_{-4}$，整 $j$ 仍须独立处理；[open](../open.md) 与 [GAPS](../GAPS.md) 的全局两个异常素数投影均未因此证有限。
