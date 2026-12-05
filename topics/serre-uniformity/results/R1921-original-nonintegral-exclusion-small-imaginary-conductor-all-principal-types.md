# R1921：原非整异常在小虚二次导子区间的真实排除

2026-12-05，Astra-serre-c19f8e22-20261205；global 推导，audit_neighbors 独审，root 逐式核全类型、完整一次矩和同尖点整格。

令 $p>37$ 为原非 CM 曲线 $E/\mathbf Q$ 的异常素数，$j(E)$ 非整，$\xi=\operatorname{sgn}(E[2])\varepsilon_p$ 为 R1917 的原二次扭。若 $\xi$ 是虚二次域的本原字符、导子 $D$ 奇且 $p\nmid D$，则对充分大 $p$ 有

$$
                       D > c\,p^2/(\log p)^4
$$

其中 $c>0$ 绝对。等价地，在上述导子范围内没有一个此类原非整异常 $E$。不要求真分母足够大。证明先给每个实际用到的有限主系列一个秩零双负真商，再由同一真实分母素、同一几何尖点推出矛盾。

## 一、每个奇主系列的真新中心非零

记 $\mu:\mathbf F_p^\times\to\mathbf C^\times$ 为任一奇字符，$\mu(-1)=-1$，$\beta=\mu^2$。在 $S_2(\Gamma_0(4p),\beta)$ 取 2 处的 $S_3$-符号部分 $V$。精确定义如下。R1920 的 $z=2\tau$ 坐标下的群为 $\Gamma(2)\cap\Gamma_0(p)$。原星型变换的 nebentypus $\beta(d)$ 延拓到整个 $\Gamma_0(p)$；将 slash 行动乘以 $\overline{\beta(d)}$，便得到商 $S_3$ 的幺正行动。上幺幂 $t$ 是 $\tau\mapsto\tau+1/2$，下幺幂记 $s$。两处2旧退化像各固定一个对换，故 $V$ 完全2新，见 R1920 §1 的同一矩阵。若 $\mu^2\ne1$，$\beta$ 导子 $p$ 保证全部 $p$ 新；若 $\mu^2=1$，$S_2(\Gamma_0(4))=0$ 给同一结论。

对 $V$ 内每一规范化新形式 $h$ 取 $f=h\otimes\bar\mu$。在 $p$ 处，$\beta\ne1$ 时 $h$ 的导子指数1、中心特征导子1，因此局部为一未分歧和一 tame $\beta^{\pm1}$ 的主系列（有限字符用与古典 Dirichlet 扭一致的惯性规范），扭后为互逆的两个分歧 tame 字符，有限 $\mathrm{PGL}_2(\mathbf F_p)$ 型是
$\pi_\mu=\operatorname{Ind}_{B}^{G}(\mu(a/d))\simeq\pi_{\bar\mu}$，导子指数2。$\beta=1$ 时 $h_p$ 是未分歧扭的 Steinberg，扭后有限型为 $\mathrm{St}\otimes(\mu\circ\det)$，导子亦为2。用 adelic 中心特征 $h\mapsto h\otimes\bar\mu$ 后处处中心特征平凡，无需单独规定局部 Artin 互反方向。二处扭未分歧故紧群型仍是 $S_3$-符号；其他处不添导子。于是 $f$ 是真新、平凡 nebentypus 的级 $4p^2$ 新形式，$a_n(f)=\bar\mu(n)a_n(h)$（在 $p\mid n$ 时当地 Euler 因子为1）。在2处 $W_4=-1$。在 $p$ 处 $W_{p^2}=\mu(-1)=-1$：主系列中两个互逆 tame Gauss 因子的乘积为 $\mu(-1)$；分歧二次扭 Steinberg 的两个相同 tame 因子给同一值，monodromy 修正无惯性不变元。亦可由 Mercuri–Schoof, *Modular forms invariant under non-split Cartan subgroups*, Props. 2.1, 3.1–3.2, 6.1 与 R1917 的双负同谱对应读取此符号。因此对所给 $\xi$，所有这些 $f$ 的扭根号为正。Le Fourn, arXiv:1506.08723v3, Lemma 6 给

$$
 L(f\otimes\xi,1)=2\sum_{n\ {\rm odd}}\xi(n)\bar\mu(n)a_n(h)n^{-1}e^{-2\pi n/x},\quad x=2pD.
$$


记 $K_{M,\beta}(n)=\sum_B\overline{a_1(h)}a_n(h)$，其中 $B$ 是级 $M$、nebentypus $\beta$ 的通常未除指数 Petersson 正交归一基。$K_V$ 类似。对于 $n$ 奇，有

$$
                 K_V(n)=K_{4p,\beta}(n)-\tfrac23K_{2p,\beta}(n). \tag{1}
$$

证明：两端系数泛函都在 $t=-1$ 的对偶线。$S_3$ 的标准二维表示内，令 $P_t^-=(1-t)/2$, $P_s^+=(1+s)/2$，则 $P_t^-P_s^+P_t^-=(3/4)P_t^-$，因为其迹为 $(2+0-0-\operatorname{tr}(ts))/4=3/4$。平凡表示的 $t=-1$ 空间零，符号表示的 $s=+1$ 空间零。因此在奇奇矩阵元上 $P_{\rm sgn}$ 等于 $1-(4/3)P_s^+$。$s$-不变子空间恰是从 $2p$ 级的 $\tau$ 原样退化像：在 $z$ 坐标附加所有模2下幺幂即令群条件为 $b\equiv0\bmod2$，回到 $\tau$ 为 $\Gamma_0(2p)$，同一 $\beta(d)$。内积放大指数2即得 (1)。

对 $M=2p,4p$ 用标准权二 nebentypus Petersson 公式：$K_{M,\beta}(n)/(4\pi\sqrt n)$ 为 $\delta_{n1}$ 减去 $2\pi\sum_{M\mid c}c^{-1}S_\beta(1,n;c)J_1(4\pi\sqrt n/c)$。$S_\beta$ 是 $\sum_{a\bmod c}^*\beta_0(a)e_c(Aa+Bn/a)$ 型，$\beta_0=\beta^{\pm1}$，原公式可取 $A=B=1$（逆变换不影响以下界）。权二与一般 nebentypus 的通常 Petersson 公式可参 Kowalski–Michel–VanderKam, *Rankin–Selberg L-functions in the level aspect*, §3.1, “Petersson’s trace formula”。只有本尖而无交尖。下面估计所得两个模数和，常数与 $\mu,\xi,p,D$ 全部无关。

写 $c=p^r m,\ (m,p)=1,\ r\ge1$。取奇索引时如 R1920 用全部项减偶项，对 $k=1,2$ 完成序列

$$
               \xi(n)\bar\mu(n)\,S_\beta(1,kn;c).
$$

$\bar\mu(k)\xi(k)$ 等固定常数无影响。CRT 将其完整离散 Fourier 和拆成 $p^r$ 部及 $\operatorname{lcm}(D,m/(m,k))$ 部，两个周期互素。后者恰 R1920 的 Gauss 完成（相位单位随 CRT 改变）：各频率绝对值 $\le m\sqrt D$，且零频非零只可能 $m/(m,k)=D$。

$p$ 部在频 $h\bmod p^r$ 的和为

$$
  \sum_{a\bmod p^r}^{*}\beta_0(a)e_{p^r}(Aa)
      \sum_{n\bmod p^r}\bar\mu(n)
                     e_{p^r}((h+B/a)n),\qquad p\nmid AB .
$$

若 $r=1$，内层是绝对值 $\sqrt p$ 的 Gauss 因子乘 $\mu(h+B/a)$（零参数按零延拓）。余和是
$\sum_{a\ne0}e_p(Aa)\mu^{j}(a)\mu(ha+B)$，其中整数 $j$ 无关紧要。有限域混合 Weil 界给 $O(\sqrt p)$ 且隐常数绝对：其 Kummer 因子只在 $0,-B/h,\infty$ 可能分歧，非零线性 Artin–Schreier 因子在 $\infty$ Swan为1，故权零且无几何常数分量、紧支一阶上同调维数绝对有界；$h=0$ 时正是普通 Gauss 和或去零的线性和。若 $r\ge2$，内层强制 $h+B/a\equiv0\bmod p^{r-1}$，特别 $p\nmid h$，并贡献 $p^{r-1}$ 乘原模 $p$ 的 Gauss 因子及其字符值。这样 $a$ 在模 $p^{r-1}$ 为单一单位类 $a_0$，令 $a=a_0+yp^{r-1}$；$(h+B/a)/p^{r-1}$ 模 $p$ 是斜率非零的 $y$ 仿射函数，而 $e_{p^r}(Aa)$ 随 $y$ 为非平凡线性加性扭。对 $y\bmod p$ 再作一次大小 $\sqrt p$ 的 Gauss 和，最终界 $\le p^r$。该 $p$ 部零频在 $r\ge2$ 恒消失。综上完整和 $O(c\sqrt D)$，完整零频只可能 $c=pD,2pD$。其余 $c$ 的任意部分和皆 $O(c\sqrt D\log(2cD))$，由有限 Fourier 反演。

与 R1920 同，对 $c\le x^2$ 非例外，Abel 与 $J_1(y)/y$ 的有限总变差给总 $O(\sqrt D\log^2(2pD)/p)$。尾 $c>x^2$ 及例外直接用 $|J_1(y)|\ll y$。当 $r=1$，$p$ 部扭 Kloosterman（$p\nmid n$）为 $O(\sqrt p)$，由同一混合 Weil 界（$Aa+B n/a$ 在零、无穷各一单极点），$m$-部 $\ll\tau(m)\sqrt m$；故尾
$O(xp^{-3/2}\sum_{m>x^2/p}\tau(m)m^{-3/2})=O(\log(2x)/p)$。
当 $r\ge2$，用平凡 $p^r$ 界及同一 $m$ 界，尾为

$$
 \ll\sum_{r\ge2}\frac{x}{p^r}\sum_{m>x^2/p^r}\frac{\tau(m)}{m^{3/2}}
 \ll \log(2x)\sum_{r\ge2}p^{-r/2}+1/x\ll\log(2x)/p.
$$

这里 $p^r\le x^2$ 的项用除数和尾界后至多 $O(p^{-r/2}\log(2x))$；$p^r>x^2$ 的几何级数总和至多 $O(1/x)$，且 $x=2pD\ge2p$，故已经吸入所列界。最后两例 $r=1,\ m=D,2D$ 直接给 $O(\tau(2D)/\sqrt{pD})=O(p^{-1/2})$。标准迹在 (1) 的单位项是 $4\pi/3$。将规范化新形式按其 Petersson 平方范数加权，得到一致一次矩

$$
 \sum_{h\in V\ {\rm normalized}}\frac{L((h\otimes\bar\mu)\otimes\xi,1)}
                                      {\|h\|_{4p}^2}
    =\tfrac{8\pi}{3}e^{-2\pi/(2pD)}
      +O\left(p^{-1/2}+\sqrt D\log^2(2pD)/p\right). \tag{2}
$$

因此在声称的范围内，每个奇 $\mu$ 各至少有一个 $f$ 中心非零。此处的和遍历完整2处符号子空间中的全部规范化新形式及其复系数嵌入，$\mu$ 与 $\bar\mu$ 给同一有限型也保留；其主项与误差对所有这些 $\mu$ 一致。Shimura 临界共轭与 Kato Cor.14.3 给其有理扭因子 $A_f^\xi$ 秩零。

## 二、全主系列同时给单位的显式有限群矩阵元

记 $G=\mathrm{PGL}_2(\mathbf F_p)$，$U=\{u_x\}$ 上幺幂，$C,N$ 非分裂 Cartan 及正规化子之射影像。$e=|N|^{-1}\sum_{n\in N}\varepsilon(n)n$，$u_\psi=p^{-1}\sum_x\psi(-x)u_x$，$\psi$ 为任一非平凡加性字符。置 $V_0=\operatorname{Ind}_U^G1$。有限 Borel $B$ 有 $B/U=\mathbf F_p^\times$，故该置换表示是全部 $\operatorname{Ind}_B^G\mu(a/d)$ 的直和。Mercuri–Schoof Prop.2.1 显示其 $e$-非零成分恰为第一节的奇 $\mu$ 主系列及 $p\equiv3\bmod4$ 时奇二次 $\mu$ 的 twisted Steinberg。一维行列式角色、无扭 Steinberg 均无该线。该分类亦可直接核：$C$ 在 $\mathbf P^1(\mathbf F_p)$ 正则作用，故 $\operatorname{Ind}_B^G\mu$ 的 $C$ 不变空间一维；取外自反 $j=\operatorname{diag}(1,-1)\in B$，它在该线上作用 $\mu(-1)$。若 $\mu^2\ne1$，诱导已不可约；若 $\mu\ne1,\ \mu^2=1$，一维成分 $\mu\circ\det$ 在 $C$ 无不变量，故此线全属扭 Steinberg。$\mu=1$ 时常数表示在 $j$ 取正号，而无扭 Steinberg 的 $C$ 不变空间为零。

对每个 $q\nmid2p(p^2-1)$，$u_\psi e$ 在 $V_0$ 的置换格模任一 $q$-上方位均非零。证明：将 $G/U$ 等同于共轭轨道中全部非零幂零迹零矩阵，基点 $v=e_{12}$ 的射影中心化子恰 $U$。选非平方 $d$，取 $C$ 的矩阵 $\left(\begin{smallmatrix}a&db\\b&a\end{smallmatrix}\right)$，外自反 $j=\operatorname{diag}(1,-1)$。$j v j^{-1}=-v$，故 $e\delta_v$ 支持于 $C.v,-C.v$ 并各带相反的常符号，其稳定子平凡。非零下左格 $\ell$ 上的幂零矩阵写成 $\left(\begin{smallmatrix}t&-t^2/\ell\\ \ell&-t\end{smallmatrix}\right)$，它们是一个自由 $U$ 轨道。$b=1$ 的 $C$-元素使 $v$ 的下左格变为 $-1/(a^2-d)$；所以上述正、负两组与该自由轨道的交点分别由 $a^2=d-1/\ell,\ a^2=d+1/\ell$ 给出。令 $\eta$ 为平方号，$\sum_z\eta(d^2-z^2)=-\eta(-1)$。除去 $z=0,\pm d$，使 $d\pm z$ 之平方号相反的 $z$ 数为 $(p-2+\eta(-1))/2>0$。取该 $z=1/\ell$，恰得两个同号交点。在此轨道任一行，$u_\psi e\delta_v$ 的坐标为一个单位根乘 $\pm(1+\zeta_p^a)/(p|N|)$，$a\not\equiv0$。由于 $p$ 奇、$\Phi_p(-1)=1$，此坐标是 $q$ 单位。任取与原尖点相应的非标准幺幂槽，$C$ 对尖线传递，先移回标准线，$e$ 保持，剩余仅改 $\psi$，结论对任意非平凡 $\psi$ 已证。

## 三、在同一个原分母和几何尖点相撞

反设存在原非整异常，取一个真 $q\mid b$，固定 $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_q$ 与满 $2p$ 标架上的同一尖点和参数 $x$。有 $q\ge2p-1,\ q\nmid2p(p^2-1)$，$v_q(x(P))\ge1/2$。对每个第一节所得秩零因子，R1917 使 $d_P$ 在其上投影实际为零。取 R1919 对应全行列式空间中属于这个 $f$ 的整微分 $h_x$，其首系数 $\lambda(h_x)=1$，且其满 $G$-轨道在特征零生成该不可约型 $\pi$（2处统一为符号）。对每个 $g\in G$，$e g h_x$ 仍是该因子上的反型整微分。R1919 §3 原群映射和盘内积分的逐项估值，直接给 $v_q(\lambda(e g h_x))\ge v_q(x(P))>0$，不曾要求该首系数是固定迹。

在含所有数据的有限分裂 $q$-局部域的整数环取 $\Lambda=\sum_{g}\mathcal O\,g h_x$，它处处为整微分格。其约化模极大理想为绝对不可约的通常 $\pi$ 的约化：因为 $q\nmid |G|$，分裂模 $q$ 群代数半单，特征零不可约与残余不可约一一对应，且任一稳定满格给同一约化。也可用普通字符的 $q$-整中央幂等元，在该元的矩阵代数分量取格。模极大理想的 $\bar\lambda$ 非零因 $\lambda(h_x)=1$，并满足 $\bar\lambda u_\psi=\bar\lambda$。$u_\psi$ 在该型秩一（R1919 §1；分母 $p$ 是单位，幂等秩保留）。由 $\bar\lambda(e g h_x)=0$ 对轨道全体成立，得 $\bar\lambda e=0$，秩一进而给 $u_\psi e=0$ 于这个简单模。对全部第一节型均成立；其余型的 $e=0$。所有奇 $\mu$ 在固定的 $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_q$ 下仍遍历全部残余奇角色，因为 $q\nmid p-1$；同包临界值非零保持系数共轭。故逐型选择 $f$ 不会遗漏该 $q$ 位的某个残余型。模 $q$ 的 $V_0$ 半单，概得 $u_\psi e=0$ 于整个 $V_0$，与第二节二点单位式矛盾。这里先固定同一 $q$ 位和尖点，再逐型挑 $f$；各型的积分都在同一剩余特征进行。故原非整异常不存在于所称移动导子区间。

未覆盖的包括整 $j$、实二次或平凡 $\xi$、二进或本位分歧、以及超出量化范围的移动虚导子。

## 量词、查重与来源

R1919 的一个中央非零形式只控制原分母；本条对全部所需奇主系列同时给真秩零商，用同一个 $q$ 和同一个尖点闭合有限群单位矛盾，因此真正排除所列原曲线。仍没有任何跨全部 $E$ 的 $D$ 上界，不能据此断言全部非整异常素数有限；整 $j$ 没有可用的原分母，也不在本条。

R169/173/177/181 已有小惯性 $C^3$ 的 cuspidal 行与共同单位；本条使用全原 $2p$-sign 扭、$N/C$ 负号及 $\operatorname{Ind}_U^{\mathrm{PGL}_2}1$ 中的全部 split 主系列，两同号交点直接给单位。R213/236 的非分裂局部型之基变换非零、R602 的六层 CM 平均与本条对象不同；不重记那些结论。R330 的另一双盖及其 $(- ,+)$ 谱在本条未调用。偶导与 $p$ 分歧扩展仍各自待核。

- E. Kowalski–P. Michel–J. VanderKam, [Rankin–Selberg L-functions in the level aspect](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf), §3.1.1, (3.5)：一般 nebentypus、权 $k\ge2$ 的未除指数 Petersson 公式。这里仅使用同一无穷尖点的核。
- S. Le Fourn, [Nonvanishing of central values of L-functions of newforms in S₂(Γ₀(dp²)) twisted by quadratic characters](https://arxiv.org/pdf/1506.08723), Lemma 6：所用全空间扭函数方程。奇项抵消与每一个 $\mu$ 的估计在本文另证。
- P. Mercuri–R. Schoof, [Modular forms invariant under non-split Cartan subgroups](https://reneschoof.github.io/mcom3503.pdf), Propositions 2.1、5.1–5.2 与 §§3、6：有限型及准确新水平的实现；负号分类也在上文直接证明。
- P. Deligne, [La conjecture de Weil : II](https://archive.numdam.org/articles/10.1007/BF02684780/), *Publ. Math. IHÉS* 52 (1980), §3：混合字符和所用的紧支上同调权界。本文的有限阶 rank-one Kummer–Artin–Schreier 层纯权零，所列至多两个有限分歧点与无穷的简单极点使 $\dim H_c^1$ 有绝对界；非零线性加性项或两简单极点排除几何常数分量，故没有依 $\mu$ 阶增长的常数。
- [R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md)、[R1919](R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md)、[R1920](R1920-actual-double-negative-newspace-central-moment-and-denominator-bound.md)：实际原点、整因子投影、同一尖点的形式积分及2处符号模型。
