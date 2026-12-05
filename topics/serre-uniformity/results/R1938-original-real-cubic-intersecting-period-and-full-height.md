# R1938：原实三次角色的有交周期本原性、实际秩零与完整高度

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。设 $E/\mathbf Q$ 非 CM，
$p>37$ 为原异常素数，$p\equiv1\bmod12$，$j(E)\in\mathbf Z$ 且 $j(E)>1728$。
令 $H=\mathbf Q(E[2])$、$k$ 为其唯一二次子域，$F$ 为任一非零二挠点的三次定义域。
R1271 给
$$
 \tau=\operatorname{Std}(E[2])=\operatorname{Ind}_k^{\mathbf Q}\theta,\qquad
 \mathcal O=\mathbf Z+f\mathcal O_k,\qquad
 \Delta=f^2d_k=\operatorname{disc}F>0,
$$
其中 $\theta$ 是原宽环类群的三阶角色；$f=1$，或 $f=2$ 且二在 $k$ 惰。
$p$ 在 $k$ 惰，$p\nmid\Delta$。全篇使用这个原指定的 $\theta$。

**定理。** 对每个固定 $0<\eta<4$，存在可能无效的 $p_0(\eta)$，使当
$p>p_0(\eta)$、$\Delta\le p^{4-\eta}$ 时，下面定义的原整周期 $U$ 在
$H_1(X_{\rm ns}^{+}(p),\mathbf Z)$ 中本原。因而存在准确水平 $p^2$、
$W_{p^2}=+$ 的权二新形式 $g$，满足
$$
 L(g\otimes\tau,1)\ne0,\qquad
 \operatorname{Hom}_{S_3}(\tau,A_g(H)\otimes\mathbf Q)=0,\qquad
 h(j(E))\le C p^2\log p,                                        \tag{A}
$$
其中 $C$ 绝对。中间式等价于
$\operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q)$；
不要求 $L'(g,1)\ne0$。本条允许周期自交或互交，不断言各单圈同调独立。
无效性仅来自实二次类数公式中的 Siegel 下界。

## 0. 原周期、对称与真正的中央值

令 $X=X_{\rm ns}^{+}(p)$，$\Gamma\subset\mathrm{SL}_2(\mathbf Z)$ 为模 $p$
保某个非裂代数标记 $Z$ 的同余群。用 $\mathcal O$ 的乘法表示嵌入
$k\subset M_2(\mathbf Q)$；其模 $p$ 非裂代数可以由行列式一的矩阵对齐 $Z$，
因为 Cartan 的行列式范数满射。每个窄理想类
$b\in\operatorname{Pic}^+(\mathcal O)$ 给一条有向闭测地线 $C_b$；
两个实嵌入决定统一的正向，基本长度为 $2\log\epsilon_+$，
其中 $\epsilon_+>1$ 是原序的最小全正单位；记 $h^+=|\operatorname{Pic}^+(\mathcal O)|$。所有局部格都使用这个乘子序；
不将导子二的格换成极大序格。

取三次单位根 $\zeta\ne1$，置
$$
 U_j=\sum_{\theta(b)=\zeta^j}C_b,\qquad U=U_1.
$$
记 $c$ 为原 $\mathbf Q$ 模型的复共轭，$\kappa$ 为窄到宽类群的符号核元素。
两种将下半平面搬回上半平面的方法给
$$
                 c_*C_b=-C_{b^{-1}},\qquad c_*C_b=C_{\kappa b}.  \tag{B}
$$
第一种使用 $x\mapsto\bar x$；它保持 $\mathcal O$ 格，且在 $p$ 属于整个非裂
正规化子，实坐标下交换两个端点而反向。第二种使用 $k^\times$ 中负范数元；
它与正一参数环面流交换，保持方向，并将窄类乘 $\kappa$。
$\theta$ 穿过宽类群，故 $\theta(\kappa)=1$。于是
$$
 U_0=0,\qquad U_2=-U_1,\qquad
                    \sum_b\theta(b)C_b=(\zeta-\zeta^2)U.         \tag{C}
$$
等式在紧同调中成立；该群无挠，消去二的步骤合法。

若 $U$ 非零，Hodge 对偶给一个全纯本征微分对它积分非零。
Chen 的 Hecke 同源把该本征系统准确放在水平 $p^2$ 新、
$W_{p^2}=+$ 的空间；水平一的权二空间为零。
(C) 把此积分变为同一个原 $\theta$ 的真实环面周期。
在有限各处取原理想格对应的球形向量，在 $p$ 取原 $N_p$ 不变向量；
在导子二处使用 $\mathcal O_2$ 格对应的相邻顶点。
这个选择只是同一局部表示内的平移，未增加原模曲线的水平。
窄类分解的各基本周期、单位群和 Haar 权相同，故对应的全局 toric period
是 (C) 的积分乘一个非零共同常数。

特别 $k_p^\times/\mathbf Q_p^\times$ 由 $\mathcal O_{k,p}^\times$ 代表，
它固定所选 $N_p$ 向量，且 $\theta_p=1$。原非零周期已经保证其余局部
泛函也非零；由
[Cai–Shu–Tian §2、式 (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)
的一般 Waldspurger 公式，
$$
                \int_U\omega_g\ne0\quad\Longrightarrow\quad
                            L(g\otimes\tau,1)\ne0.              \tag{D}
$$
只使用这一方向，因此不需要以平方自由水平的显式公式替代原 $p^2$
测试向量。以下证明 $U$ 在所述范围内本原。

## 1. 同判别式提升轴对的整数轨数

对每个被选中的窄类 $b$，其 本原有向提升轴在适当整基中的迹零矩阵为
\[
 M=\begin{pmatrix}-B&-2C\\2A&B\end{pmatrix},\qquad
 M^2=\Delta I,\quad \operatorname{tr}M=0.
\]
固定模 $p$ 非裂标记 $Z$，所有提升轴都用 $\mathrm{SL}_2(\mathbf Z)$ 基变摆到该标记；此时 $\mathbf F_p[M]$ 等于标记代数。每条轴的正向指定 $M$ 的符号。被选中的窄类中不会有同一无向提升轴的两个不同标签。事实上，同向的共轭通过乘 $k^\times$、正行列式实现，故两窄类相同；反向必须由 $x\mapsto u\bar x$、$N(u)<0$ 给出，送 $b$ 至 $\kappa b^{-1}$，其 $\theta$ 值为 $\zeta^{-1}$。同一轴的同向稳定子恰为原序的正单位模中心，按 $C_b$ 的最小全正单位跑基本周期。

设 $M,N$ 为两不同的提升轴矩阵，$e=\operatorname{tr}(MN)$。$M,N$ 模 $p$ 位于同一迹零线且平方为同一单位，故 $M\equiv\pm N\pmod p$，取相应符号有
\[
 p^2\mid 2\Delta\mp e=-\det(M\mp N).                     \tag{1}
\]
若 $e^2=4\Delta^2$，在 $M$ 的实特征坐标中看 $N$，可知它们共享至少一个端点。该端点的二次有理共轭也是共同端点，给出同一轴，故此情形排除。

给定 $e$ 且 $e^2\ne4\Delta^2$，有序对 $(M,N)$ 成至多一个 $\mathrm{GL}_2(\mathbf Q)$ 共轭类。关系 $M^2=N^2=\Delta I$ 和 $MN+NM=eI$ 确定 $1,M,N,MN$ 的乘法。四元在 $M$ 的特征坐标中线性无关，因为 $N$ 的两个非对角项均非零。故任意另一对给 $M_2(\mathbf Q)$ 的代数自同构，由内共轭实现。中心化子恰为标量。

固定此有理对。其整格的 $\mathrm{GL}_2(\mathbf Z)$ 轨由格的相似类（这里指相差 $\mathbf Q^\times$ 倍的格）给出；我们仅取两嵌入均由原序 $\mathcal O=\mathbf Z+f\mathcal O_k$ 的真理想格产生者。因而须同时由两份 $\mathcal O$ 稳定。各完成处的局部格相似类确定全局格相似类：若各处 $L'_v=c_vL_v$，可取一个有理数同时给各 $c_v$ 的赋值，单位倍不改格。无需每个局部选择都能实现。

在 $q$ 处用 $\mathrm{PGL}_2(\mathbf Q_q)$ 的格树计数。若 $\mathcal O_q$ 极大且 $k_q$ 为域，一份嵌入的稳定格为分式理想，其相似类是一个顶点或相邻两顶点（分别为惰或分歧）。若 $k_q$ 分裂，两个整数幂等元把稳定格分成两条坐标线上的格，全部顶点成双无限直线。故两份嵌入的共同顶点至多成一有限线段：任意两端距 $m$ 的共同格可整化为 $\mathbf Z_q^2$ 和 $\mathbf Z_q e_1+q^m\mathbf Z_q e_2$，于是 $M,N$ 左下均为 $q^m$ 倍数，交换子的两个对角项及左下也都是。直接计算
\[
     q^m\mid\det(MN-NM)=4\Delta^2-e^2.
\]
共同顶点至多 $v_q(|4\Delta^2-e^2|)+1$ 个。唯一非极大例外是 $f=2$ 时 $q=2$ 惰；任一 $\mathcal O_2$-稳定格 $L$ 满足 $2\mathcal O_{k,2}L\subset L\subset\mathcal O_{k,2}L$，故位于惟一极大顶点的一邻域，至多四点。$\mathrm{GL}_2(\mathbf Z)$ 轨至多分成两个 $\mathrm{SL}_2(\mathbf Z)$ 轨。对于已摆至固定 $Z$ 的轴对，两对间的 $\mathrm{SL}_2(\mathbf Z)$ 运输矩阵自动保护 $\mathbf F_p[M]=Z$，就是 $\Gamma$ 中的运输。因此给定 $e$ 至多有
\[
              8\,d(|4\Delta^2-e^2|)                             \tag{2}
\]
个有序提升轴对的同时 $\Gamma$ 轨。这里 $d(n)$ 为正因子个数，包括同一几何闭线的不同提升轴。

## 2. 近接弧长及总量

固定 $R>1$，例如 $R=\operatorname{arcosh}32$。令 $B_R$ 为距离至多 $2R$ 的有序不同提升轴对模 $\Gamma$ 的个数，交叉轴的距离取零。在 $M/\sqrt\Delta=\operatorname{diag}(1,-1)$ 的实坐标中 $N/\sqrt\Delta$ 的第一个对角项是 $e/(2\Delta)$。其两个端点直接给出，轴相交时角度 $\phi$ 满足 $|\cos\phi|=|e|/(2\Delta)$，不交时公垂线长 $d_0$ 满足 $\cosh d_0=|e|/(2\Delta)$。于是所计 $|e|\le2\Delta\cosh(2R)$。由 (1)，从 $e=\pm2\Delta$ 偏移的是 $p^2$ 的非零倍数，候选数量 $\ll_R\Delta/p^2$，无须额外加一。用 (2) 与标准因子界得
\[
                 B_R\ll_{R,\varepsilon}\Delta^{1+\varepsilon}/p^2.            \tag{3}
\]

给定这样的两轴，以第一轴和第二轴的交点或公垂线足为参数 $s=0$。若 $x(s)$ 是第一轴单位速点，双曲直角公式给
\[
 \sinh d(x(s),\ell_2)=
 \begin{cases}
 |\sin\phi\sinh s|,&\text{相交},\\
 \sinh d_0\cosh s,&\text{不交}.
 \end{cases}
\]
两系数都是 $\sqrt{|4\Delta^2-e^2|}/(2\Delta)\ge1/(2\Delta)$。因此第一轴距另一轴 $\le2R$ 的参数长度至多
\[
                 H_R=2\operatorname{arsinh}(2\Delta\sinh(2R)).
\]
同时两轴各自半宽 $a\le R$ 管的交面积至多 $2\sinh(a)H_R$，因为把交区沿法线投到第一轴后落在上面这段。两个不同轴的有序对在有效群 $\Gamma/\{\pm1\}$ 中稳定子平凡：保各轴方向的元素同时中心化 $M,N$，反向则与先前的角色值冲突。故把选中各条闭线按各自基本周长积分，再按第二轴求和，恰按上述有序对轨在第一条整条提升轴上展开；管面上的双重积分同理。等价地可先选 $\Gamma$ 下第一轴代表，再按该轴稳定子的轨枚举第二轴并展开第一轴的周期。这样在所有闭线的参数圆周中，距某条不同提升轴 $\le2R$ 的坏弧总长至多 $B_R H_R$。

记所有选中闭线的基本长度之和为 $L$。它等于 $(h^+(\mathcal O)/3)2\log\epsilon_+$。由二次序类数公式（$f\le2$ 的局部因子有统一上下界）及 Dirichlet 类数公式，$L\asymp\sqrt\Delta\, L(1,\chi_{d_k})$。Siegel 界给
\[
 L\gg_\varepsilon\Delta^{1/2-\varepsilon},\qquad
 B_R H_R/L\ll_{R,\varepsilon}\Delta^{1/2+\varepsilon}/p^2.                 \tag{4}
\]
重选 $\varepsilon$ 已吸收 $\log(2\Delta)$。若 $\Delta\le p^{4-\eta}$，右边随 $p$ 统一趋于零，常数可无效。这里用总周长同时保留类数和调节子。极大序的准确有向总长可核 [de Faveri，The variance of closed geodesics in balls and annuli on the modular surface，§1](https://doi.org/10.1016/j.aim.2022.108390)；类数公式与 Siegel 下界合用亦见 [Constantinescu–Nordentoft，§1](https://d-nb.info/1375899090/34)。

## 3. 各模数的环绕数与谱隙

反设 $U\in mH_1(X,\mathbf Z)$，对某个 $m\ge2$。在各圈的补集中选基点。路径横过所有圈时，按拓扑曲面定向累加有向交数模 $m$；所得 $w\in\mathbf Z/m$ 在补集每个分量恒定，因为两路径的差与 $U$ 的交数是 $m$ 倍。路径可避有限椭圆点及交点。一条平滑有向提升轴两边的 $w$ 跳一；在交点邻域，提升的 $w$ 是各有向半平面示性函数之和加局部常数（模 $m$）。每个紧圆周的有界管在商面闭包紧，而在上半平面所取全体轴局部有限。以 $t_\ell$ 表示各有向提升轴的有符号法距，正侧定为 $w$ 增加一的一侧。

置 $a=\operatorname{arsinh}\sqrt3$，$I=\int_{-a}^a\operatorname{sech}(t)dt=2\pi/3$。取 $\Phi$ 在 $(-\infty,-a]$ 上为零，在 $[a,\infty)$ 上为一，在 $[-a,a]$ 上由 $\Phi'=\operatorname{sech}(t)/I$ 插值。写 $\lambda=2\pi/m$。上半平面上的
\[
 F=\exp\left(i\lambda\left[w+
     \sum_\ell\big(\Phi(t_\ell)-\mathbf1_{t_\ell>0}\big)\right]\right)            \tag{5}
\]
对 $w$ 的整数代表不变，且 $\Gamma$-不变。和在局部有限；横过每条轴，两项中的跳跃抵消。因而 (5) 给商面上有界、局部 Lipschitz 的复值函数，椭圆商点可按有限覆盖读出弱导数。在管外它常值于各补分量，在各尖点深处亦各为常值，按 $\log y$ 截断所得 Dirichlet 能量误差趋零。故可对其实部、虚部用有限面积同余曲面的 $3/16$ 谱隙。

用 $dA=\cosh t\,dt\,ds$ 在商面展开积分。$|\nabla F|^2=\lambda^2|\sum_\ell \Phi'(t_\ell)\nabla t_\ell|^2$ 几乎处处。对角项总和为 $\lambda^2L/I$，非对角项按**有序**轴对展开，其绝对值用 $\sup|\Phi'|=1/I$ 及上节的交面积。得到
\[
        \int_X |\nabla F|^2\le
          \lambda^2 [L/I+2\sinh(a) B_R H_R/I^2].                      \tag{6}
\]
不计坏弧后，剩下 $L_{\rm good}\ge L-B_RH_R$ 的足点。其 $a<|t|<R$ 的 Fermi 坐标环带在商面合起来单射（沿本圈基本周期识别）：任一额外重叠迫某足点距另一提升轴至多 $2R$。对于每个好足点 $s$ 及 $a<t<R$，两个对侧点皆无其他管修正，且两点的 $w$ 恰差一。故对任何固定 $z\in\mathbf C$，此对点的 $|F-z|^2$ 和至少 $|1-e^{i\lambda}|^2/2$。积分给出
\[
     \int_X|F-\overline F_{\rm av}|^2
       \ge { |1-e^{i\lambda}|^2\over2}(\sinh R-\sinh a)(L-B_RH_R),                 \tag{7}
\]
其中 $\overline F_{\rm av}$ 指曲面平均。尖点紧化不改闭曲线的交数，本证明只需在开曲面上作谱估计。

因 $0<\lambda\le\pi$，有 $\lambda^2/|1-e^{i\lambda}|^2\le\pi^2/4$。由 (4)，(6)/(7) 一致至多
\[
        {\pi^2\over 2 I (\sinh R-\sinh a)}(1+o_\eta(1)).
\]
取 $R=\operatorname{arcosh}32$，主项小于 $0.079$，严格小于 $3/16$。谱隙对实、虚部相加，矛盾对一切 $m\ge2$ 一致。因此 $U$ 本原，特别在实同调非零。Hodge 对偶及本篇§0的(C)–(D)给同一原三次角色的真实中央非零。

所引外部输入见 [Chen 的非裂 Cartan 新部同源](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/jacobians-of-nonsplit-cartan-modular-curves/3A5C487FC98B245002D515725B6A3805)、[Cai–Shu–Tian，Waldspurger 与变测试向量公式](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)、[Luo–Rudnick–Sarnak，Selberg 同余曲面谱隙](https://www.math.tau.ac.il/~rudnick/papers/lrsGAFA.pdf)。有向圈与窄理想类的字典亦见 [Popa, Central values of Rankin L-series over real quadratic fields](https://doi.org/10.1112/S0010437X06002259)，其中经典平方自由水平特例没有替代本篇原 $p^2$ 表示在 $p$ 的非裂测试。

## 4. 同一个原新商的实际秩与高度

由前节及 (D) 选得 $g$ 后，
[R1937](R1937-real-quadratic-two-reflections-and-original-rank-bridge.md)
对这个同一个 $g$ 构造导子素于 $p$ 的完全奇环类伴随；
其一般系数秩桥给 (A) 的第二式。辅助奇角色未改变原 $\theta$，
也没有要求 $A_g/\mathbf Q$ 的基域秩为零。

为核实原点的完整高度，取
$$
 Z=X(2)\times_{X(1)}X,\qquad \widetilde P\in Z(H).
$$
$g$ 在二未分歧，其满模二不变量为
$\mathbf Q[\mathbf P^1(\mathbf F_2)]=\mathbf1\oplus\operatorname{Std}$。
选局部标准型及 $p$ 处原 $N_p$ 正不变量。在这个块上，
原标记轨道的左甲板与右算术作用给
$\operatorname{Std}\boxtimes\operatorname{Std}$。
原三次同秩使任一甲板换位 $s$ 的
$[\widetilde P-s\widetilde P]$ 在这个 $g$ 包的实际投影有挠。
忘标与三条线的拉推均定义于 $\mathbf Q$，目标块是 $A_g$ 的有理同源若干份；
不把基域中可能的非挠常数型混入标准块。

[R1935 §5](R1935-hurwitz-original-cubic-period-and-height.md)
的高度构造使用的正是该有限标准型、原六次点域和 $p$ 正型。
它在那里以二处 Steinberg 实现；这里改为球形旧型，下面检查所有改变：

- 球形满模二空间的标准部分仍为二维不可约型，非平凡二幺幂字符全部落在该部分。
  将规范化 $g(z/(2p))/(2p)$ 取 $(1-s)$ 差，常数型消失，尖参数的首系数非零。
  其固定二处投影分母及局部范数是绝对常数。等价地，球形顶点及邻顶点
  的标准差不可能消失：树矩阵系数的边界退化需要 $a_2^2=9$，
  而 Deligne 给 $a_2^2\le8$。
- 满有限型 $\operatorname{Std}\boxtimes\pi_p$ 的两环图重数仍为 $O(p)$。
  所有竞争系统的二水平至多四；统一二处去偶系数后在水平 $8p^2$
  以 $O(p^2)$ Sturm 界分离。整数型中心和及 $O(p)$ 个分离因子
  给仅活于目标包且在其上同源的整数对应 $V$，
  $\|V\|\le\exp(C_1p\log p)$。目标未分歧于二不妨碍用远二指标分离
  其它表示；同一个表示的标准旧型由有限型幂等元保留。
- 各尖宽 $2p$。以二处惯性换位取 $s$，有 $sC=C$，
  $s:x\mapsto-x$，$x=e^{2\pi iz/(2p)}$。
  $V[\widetilde P-s\widetilde P]$ 在 Galois 六次域 $H$ 上有挠。
  在好素数 $11$，$e\le6<10$ 且剩余次数整除六。
  于是 $W=(S_6(T_{11})-1-11^6)V$ 消去该点；
  $S_0=2,S_1=X,S_n=XS_{n-1}-11S_{n-2}$。
  由 $|S_6(a_{11})|\le2\cdot11^3$，它在目标包仍同源。
- 同一全 Jacobian 整周期下界、盘均值和上述对应范数使
  $0<|x|<\exp(-C_2p\log p)$ 时目标反型的原路径积分全部精确为零。
  二处非零首槽与 R1928 的同一 $p$ 加性角色正迹给一支目标微分的首系数
  至少 $\exp(-C_3p\log p)$；半径 $1/2$ 圆上界为 $p^{C_4}$。
  Cauchy 展开使其原函数在更小的穿孔盘不可能为零，矛盾。

故 $-\log|x|\ll p\log p$。由 $j=x^{-2p}+O(1)$，
$\log^+|j|\ll p^2\log p$；原 $j$ 整，有限位高度贡献为零，得 (A)。
这里所用周期下界和整数对应的完整证明在
[R1928 §§3–6](R1928-one-torsion-projection-full-j-height.md)，
没有把投影商的最短周期错误地替代为全 Jacobian 的整周期。

## 5. 本次范围与未付条件

[R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md)
对真实实二次原分支已经给更强于二次的判别式下界。
因此仅有 $p>14\sqrt\Delta$ 的无交管命题对充分大原 $p$ 为空，
不能登记为新原异常点覆盖。本条的有交估计把原指定角色的非零范围
扩至 $\Delta\le p^{4-\eta}$，控制与旧下界相容的那部分可能原点；
不声称该范围已知存在非 CM 异常例。

本定理没有给任意大 $\Delta$ 的原 $\theta$ 非零，也没有把二次高度界
变成绝对异常素数界。所有变化数据和两个全异常素数投影继续保留。
另检验的 $B_{3,\infty}$ 路线要求三在原虚 Cartan 商域分歧，
但 R15 对 $p\equiv1\bmod3$ 已排除此事；该空分支未作为新覆盖登记。
