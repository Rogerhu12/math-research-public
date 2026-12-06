# 原二挠域等于原旋转三商时的绝对异常素数界

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。存在绝对常数 $C$，使每一条满足下列条件的原非 CM 椭圆曲线 $E/\mathbf Q$ 的异常素数均有 $p\le C$：$p>37$，其真实非裂 Cartan 正规化子 $N_p$ 的射影旋转有三阶商，并且此三商连同反射给出的 $S_3$ 分裂域恰为 $\mathbf Q(E[2])$。允许其二次子域 $K$ 任意变化，$J=j(E)$ 的三次类、分子、分母及所有分歧素数也均可变化。本稿首先对每个这样的 $p>37$ 证明 $J\in\mathbf Z$，继而对所有原整点给 $h(J)\ll\sqrt p$，最后用无条件有效开像界。所用的固定辅助 CM 域 $M=\mathbf Q(\sqrt{-3})$ 与原 $K$ 可以不同。

## 一、实际曲线及每一个主系的非零周期

记 $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$，$N=C\rtimes\langle\sigma\rangle$ 为射影正规化子；假设给 $3\mid p+1$。选定 $N\twoheadrightarrow C_3\rtimes C_2=S_3$ 的商 $\pi$。全二模群即 $S_3$；两满射有同核，所给识别只差 $S_3$ 的内自同构。因而原曲线给 $G=\{(\pi(\bar n),n):n\in N_p\}$ 的真正 $\mathbf Q$ 有理模点 $P$，水平为 $2p$。此群含中心、行列式满，$X_G$ 几何连通。原二挠域的二次子域是 $K$。这里用的是 $E[2]$，不涉及 $T^3-J$ 的分裂域。

取只在 $2,\infty$ 分歧的 Hamilton 四元数代数及其 Hurwitz 极大序 $\mathcal O$。该序的右类数为一，$H=\mathcal O^\times/\{\pm1\}\simeq A_4$。可在整数格和四个半整坐标格中取最近点，使范数距离严格小于一；这给范数欧几里得性。单位为八个坐标单位和十六个半整单位。$(1+i+j+ij)/2$ 给嵌入的 $\mathcal O_M$，其单位射影像是 $H_3=C_3$，在 $A_4$ 中自正规。[Voight，Quaternion Algebras，第11、17章](https://jvoight.github.io/quat-book.pdf)。

对每个 $\alpha:\mathbf F_p^\times\to\mathbf C^\times$ 满足 $\alpha^2\ne1$（含奇、偶两种），令 $V_\alpha=\operatorname{Ind}_B^{\mathrm{GL}_2(\mathbf F_p)}(\alpha,\alpha^{-1})$。它的中心平凡。因 $p$ 惰于 $M$，在 $p$ 将 $\mathcal O_{M,p}$ 识别为乘法矩阵，令 $Q$ 为 $\mathbf F_{p^2}$ 的二次范数。按 $Ae_y=s e_z$ 以上三角因子 $\alpha(s^2/\det A)$ 作用于射影直线基的模型，取 $w(e_y)=\alpha(Q(e_y))^{-1}$（即这些值为基向量的系数）。乘法 Cartan 固定 $w$，$\|w\|^2=p+1$。三个 $H_3$ 元固定它。若 $h\in H\setminus H_3$，则 $Q$ 与 $Q\circ h$ 的两个几何零点集不交：若交一点，则共轭给两点相同，$h$ 正规化其非裂环面，从而正规化环面唯一三阶群，矛盾。这里 $A_4$ 模 $p$ 的射影表示仍忠实，因为非中心单位迹的平方只可能是 $0,1$，与 $4$ 在 $p>37$ 时不同。

内积 $\langle h w,w\rangle$（允许整体交换共轭）是 $\mathbf P^1(\mathbf F_p)$ 上 $\alpha((Q\circ h)/Q)$ 的和，乘一个绝对值一常数。这是四个几何点处都非平凡、温分歧的秩一 Kummer 层；点皆不在 $\mathbf P^1(\mathbf F_p)$。紧支撑 $H^0,H^2$ 为零，Euler 示性数为 $2-4=-2$，故 $H^1_c$ 维二，Weil 界给绝对值 $\le2\sqrt p$。[Deligne，La conjecture de Weil II，3.3.1](https://www.numdam.org/item/PMIHES_1980__52__137_0/)。所以
$$12\langle P_Hw,w\rangle\ \ge\ 3(p+1)-18\sqrt p>0,\qquad P_H=|H|^{-1}\sum_{h\in H}h.$$

在右类数一的定四元数双陪集上取函数 $\langle P_Hw,g_p w\rangle$，其余各处取极大序单位不变、无穷处权零。左 $H$ 不变保证这是实际自守函数。$M$ 亦类数一，环面模去 $M^\times$、中心和无穷因子后的代表可取各有限位单位；在 $p$ 它们固定 $w$。故其平凡角色环面周期等于正测度乘 $\langle P_Hw,w\rangle\ne0$。某个真实自守成分有非零周期。$p$ 有限型 $V_\alpha$ 排除范数一维表示，Jacquet–Langlands 给真权二形式 $g$，平凡中心，在 $p$ 为惯性特征 $\alpha,\alpha^{-1}$ 的不同特征主系，在 $2$ 为 Steinberg 的未歧扭（除代数端的极大单位不变空间必为未歧范数特征），其它素球形。因此水平为 $2p^2$。Waldspurger 给 $L(g,1)L(g\chi_{-3},1)\ne0$。这里只用第一因子与 Kato 的秩零定理，故 $A_g(\mathbf Q)$ 有限。[Waldspurger 原文](https://www.numdam.org/item/CM_1985__54_2_173_0/)；[Kato，§14](https://www.numdam.org/item/AST_2004__295__117_0/)。

## 二、所有角色在原点的同一尖

二端满一级核固定空间是 $\mathrm{St}(\mathrm{GL}_2(\mathbf F_2))$，即 $S_3$ 的标准表示。其旋转两角为非平凡 $\kappa,\kappa^{-1}$。在 $p$，$V_\alpha$ 限制至单传递的 $C$ 是正则表示。于是 $G$ 在两处张量上的不变线恰一维，由两项相反角张量及反射不变性给出。其它处球形；有理 Hecke 同源分解给 $X_G$ 上的真实 $A_g$ 因子。

假设素数 $q\mid\mathrm{den}(J)$。Tate 半单化及 $p$ 端幺幂不在正规化子给 $q\equiv\pm1\bmod p$、$p\mid v_q(\mathrm{den}J)$，所以 $q>p+1$。该处原 $p$ 射影惯性平凡；由真同域，整个 $E[2]$ 亦未歧，Tate 参数估值为偶。故 $2p\mid v_q(\mathrm{den}J)$。同一未歧扩张内取实际尖及 $T=q_E^{1/(2p)}$，$v_qT\ge1$，尖宽 $2p$（$p$ 幺幂平凡后，二处非平凡幺幂在图中也必须平凡）。在每个上述 $A_g$ 上，$[P]-[c]$ 为挠：先取有理尖除子 $D$，$[\deg(D)P-D]$ 为有理挠，再用 Manin–Drinfeld。其约化为零，在未歧良约化形式核中无挠，故像为零。

固定一个 $\overline{\mathbf Q}_q$ 嵌入、一个几何尖标架及非零加性频率。写 $\mathbf F_{p^2}=\mathbf F_p(\tau)$，$d=\tau^2$ 非平方，基取 $e_\infty=1,e_x=x+\tau$。记 $\kappa$ 也为拉回至 $C$ 的三阶角。相反两角向量的有限坐标是
$$\alpha(x^2-d)^{-1}\kappa([x+\tau])^{\pm1},\qquad w_\pm(\infty)=1.$$
选择固定 $\infty$ 的 Cartan 反射 $r:z\mapsto\bar z$。它在该归一上以 $\alpha(-1)$ 交换两角，因为在 $1$ 上尺度为 $1$、行列式 $-1$。用实际二端尖幺幂 $u$（一个换位）交换二端两角基向量。则非平凡加性 Whittaker 泛函在两基上的值相反且各非零。$u$ 与 $\pi(r)$ 相差一三旋转；其作用只带来同一个 $\eta\in\mu_3$。在别的尖，$p$ 上三角与 Cartan 的分解只改固定加性频率 $a\in\mathbf F_p^\times$、两角比的三单位、以及两个项共同乘的标量；$a,d,\eta$ 对所有 $\alpha$ 同时固定。于是定义
$$P_+(v)=\sum_{x^2=d+v}\kappa([x+\tau])\zeta_p^{ax},\qquad
 P_-(v)=\sum_{x^2=d+v}\kappa([x+\tau])^{-1}\zeta_p^{ax}.$$
图不变向量的首槽等于下式左侧减右侧乘一个 $q$ 单位：
$$\sum_{v\ne0}\alpha(v)^{-1}P_+(v)=
\alpha(-1)\eta\sum_{v\ne0}\alpha(v)^{-1}P_-(v)\pmod{\mathfrak q}.\tag{1}$$

具体整性如下。将规范 $g(z/(2p))$ 的微分在满 $2p$ 级拉回，归一首项 $1$，所有系数整；良特征 $q$ 的展开原理对各真实水平平移保整。$p$ 处基准分裂对角固定向量在 $\mathbf F_p^\times$ 上取 $\alpha(x)^{\pm1}$，其首次 Whittaker Gauss 和为 $q$ 单位。$2$ 处用标准表示的三个置换坐标模常数，或其和零格：Iwahori 线是一个坐标点的稳定子固定线，转换至两个三转角时分母只含 $2,3$。选取归一首项为 $1$ 的完整向量，该处非平凡 $U_2$ 泛函必非零；自然格上三次特征基中两个值只差负号及三单位，均为单位。也可取分裂新向量本身在 $U_2$ 轨中的两不同坐标之差，其值按上述 $2,3$ 单位正规化。$q\nmid|\mathrm{GL}_2(\mathbf F_2)\mathrm{GL}_2(\mathbf F_p)|$，且两个 Borel 特征模 $q$ 仍不同；由 Maschke、两 Bruhat 陪集及 Nakayama，原规范向量的群代数平移局部整地张满两个自然有限型的张量。故图不变整向量可以取所有高系数整、首系数比例为单位。参照[同一 Whittaker 整格的证明](2026-12-07-the-cyclotomic-whittaker-integer-at-an-original-diagonal-cubic-cusp.md)。零积分除 $T$ 后，高项 $(a_n/n)T^{n-1}$ 因 $(n-1)v_qT-v_q(n)>0$ 在 $n\ge2$ 时都消失，从而有 (1)。

在同一剩余域，对 $v\in\mathbf F_p^\times$ 用乘法 Fourier 反演；唯一没有的角色是平凡及 Legendre 号 $\eta_2$。因此
$$P_+(v)-\eta P_-(-v)=b_0+b_1\eta_2(v).$$
两种 $\eta_2(v)=\pm1$ 分别都有非零 $v$ 满足 $d+v,d-v$ 同为非平方：把 $(1\pm\eta_2(v))(1-\eta_2(d+v))(1-\eta_2(d-v))$ 展开求和，三个非退化二次和各绝对值 $\le1$，唯一三次项是无重根三次式之和，Hasse 界 $\le2\sqrt p$。去掉 $0,\pm d$ 的整个贡献至多 $24$，故每一类至少有 $(p-3-2\sqrt p)/8-3>0$ 个。于是 $b_0=b_1=0$。$P_\pm(-d)=1$；若 $2d$ 非平方则已矛盾，否则取 $x^2=2d$，$b=\kappa([x+\tau])$、$z=\zeta_p^{ax}$。相反两个 $x$ 的乘法二次域类互逆，故
$$bz+b^{-1}z^{-1}=\eta,\qquad b^{-1}z+bz^{-1}=\eta^{-1}.$$
$b=1$ 时 $\eta=1$ 且 $z^6=1$。$b\ne1$ 且 $\eta=1$ 时 $z=z^{-1}$。余下 $\eta=b^{\pm1}$，两行的可逆系数矩阵使 $z$ 或 $z^{-1}$ 为零。每种都与 $q>p+1$ 及 $z$ 阶 $p$ 矛盾。因此 $J$ 整。

## 三、两尖轨上的一个 Siegel 单位

非零 $p$ 协向量的各射影线 $s$ 有一个固线反射（取逐点固定一个向量的唯一外元，换非零倍数不变）；其 $\pi$ 像在三个非零二协向量上唯一固定 $l(s)$。这给 $N$ 等变的三色映射，每色有 $(p+1)/3$ 条 $p$ 线。对偶动作可用交替形式与原向量动作识别，所差行列式是标量，对 $\pi$ 及射影着色无影响。固定一枚 $p$ 向量后的余轨在二端是一单点、另一对，恰给两个有理尖轨。取单点轨的所有精确 $2p$ 阶标记
$$\mathcal O_1=\{a=l([v])/2+v/p:v\in\mathbf F_p^2\setminus\{0\}\},\qquad U=\prod_{a\in\mathcal O_1}g_a^{24p}.$$
这里 $g_a$ 为 Siegel 函数。$12(2p)$ 次幂消掉代表选取及变换的根单位，故 $U$ 降到 $\mathbf Q(X_G)$。并且每个 $g_a^{24p}$ 和其逆都整于 $\mathbf Z[j]$：它们在上半平面无零极，满水平所有共轭在无穷尖的 Laurent 展开系数均为代数整数。首坐标零时二坐标有精确阶 $2p$，此时 $1-\zeta_{2p}^s$ 是代数单位（$\Phi_{2p}(1)=1$），逆展开亦整。取满水平全部共轭的首一多项式，其系数是仅在无穷尖有极点的有理 $j$ 函数，即 $\mathbf Q[j]$ 多项式；比较 $j=q^{-1}+744+\cdots$ 的逐个最高项得系数整。[Bilu–Parent，Runge's method and modular curves，§4.1](https://arxiv.org/abs/0907.3306)。因 $P$ 有理且 $J$ 整，故 $|U(P)|=1$。

令 $\tau_0$ 为标准基本域代表，$L=2\pi\operatorname{Im}\tau_0\ge\pi\sqrt3$。在该尖将轨同变换。若 $p$ 竖线的色为二竖线，称该尖匹配。在 $v=(x,y)$ 中，$x=0$ 的 $p-1$ 项的首坐标 $r=\{a_1\}$ 全为 $0$（匹配）或 $1/2$（其余）。每个 $x\ne0$ 遍历除竖线外的所有 $p$ 条斜率；其中 $c=(p-2)/3$（匹配）或 $c=(p+1)/3$（其余）项有 $r=\{x/p\}$，余 $p-c$ 项有 $r=\{x/p+1/2\}$。借
$$\sum_{x\ne0}B_2(x/p)=-(p-1)/(6p),\quad
\sum_{x\ne0}B_2(x/p+1/2)=(p-1)/(12p),$$
得到整体 Bernoulli 和匹配时为 $(p^2-1)/(6p)$，其余时为 $-(p^2-1)/(12p)$。$\log|U|/(24p)$ 的主项是这和乘 $-L/2$。

$x\ne0$ 时每个 $r=l/(2p)$、$1\le l<2p$ 至多有 $p$ 项。Siegel 无穷乘积中 $r,1-r$ 两串，用 $|\log|1-z||\le\sum_{k\ge1}|z|^k/k$ 得其总余项绝对值不超过
$$\frac{2p}{1-e^{-L}}\sum_{k\ge1}\frac1k\sum_{l=1}^{2p-1}e^{-kLl/(2p)}
 \ \le\ \frac{4p^2\zeta(2)}{L(1-e^{-L})}.$$
$x=0$ 且 $r=0$ 时非零二向量必为 $(0,1)$，这一整列的零次因子绝对值乘积 $\prod_{y\ne0}|1+\zeta_p^y|=1$。$r=1/2$ 时两串皆从深度 $1/2$ 起；$r=0$ 时去零次后从深度 $1$ 起。故这列余量总是 $O(p e^{-L/2})$。因两轨主项绝对值均至少 $L(p^2-1)/(24p)$ 且 $\log|U(P)|=0$，得到 $L^2\ll p$。标准 $j$ 展开在基本域给 $\log^+|j(\tau_0)|\le L+O(1)$，所以
$$h(J)=\log^+|J|\ll\sqrt p.$$

## 四、把高度换成绝对素数界

Furio–Lombardo 定理4.1(2)的输入只是假设非 CM $E/\mathbf Q$ 且模 $p$ 像包含于非裂正规化子，适用满正规化子。其无附加条件的一式为
$$p<2908\left(h_F(E)+2\log p+\tfrac32\log^+(\operatorname{Im}\tau_0)+2\right).$$
Bilu–Parent–Rebolledo 的稳定高度比较给 $h_F(E)\le h(J)/12+3$（若采用相差常数的归一，相应增加绝对常数）。这正是 R1838 单个异常素数线性高度接口在此所需的范围，也可以直接使用所显示的原定理。两式及 $L\ll\sqrt p$ 给 $p\ll\sqrt p+\log p+1$，从而 $p$ 绝对有界。[Furio–Lombardo，定理4.1及其无条件式](https://arxiv.org/pdf/2305.17780#page=14)；[Bilu–Parent–Rebolledo，高度比较](https://www.numdam.org/item/10.5802/aif.2781.pdf#page=16)。

本定理只要求原 $S_3$ 二挠分裂域与原旋转三商同域，且使这个实际分支的异常素数投影有限。只共享二次子域，或可在辅助域上造一个同型三商，均不足以给上述 $\mathbf Q$ 模点；其余原点的绝对界仍开。


## 五、显式常数及完整除法域的共同商

实际可取 $p<8\,000\,000$。在第三节估计中，非竖列的余项绝对值乘 $L$ 至多为 $4\zeta(2)p^2/(1-e^{-L})<6.64p^2$。竖列去掉其单位常数后，其余项绝对值乘 $L$ 至多为
$$\frac{2p L e^{-L/2}}{(1-e^{-L/2})(1-e^{-L})}<p.$$
右边的系数在 $L\ge\pi\sqrt3$ 递减。因此 $L^2\le24(6.64p+1)/(1-p^{-2})<169p$。Furio–Lombardo v2 定理2.9(2)在整 $J$ 时直接给同一归一的稳定高度
$$h_{\mathcal F}(E)<\frac L{12}-\frac12\log(2L)+\frac{\pi^2}{3L}<\frac L{12}.$$
当 $L<30$，其定理4.1(2)无条件部分给 $p<2908(2\log p+7.5)$。当 $L\ge30$，同一定理的第二式给
$$p<2530\left(\frac{13}{12}\sqrt p+\frac{11}{4}\log p+3.1\right),$$
其中用 $\Im\tau=L/(2\pi)$ 和 $1.94+(3/2)\log(13/(2\pi))<3.1$。两个右端除以 $p$ 对 $p\ge8\,000\,000$ 均严格递减，在起点由 $\sqrt{8\,000\,000}<2829$、$\log(8\,000\,000)<16$ 均已小于一。以上采用同一篇原文的定理1.5、2.9(2)、4.1(2)；第四节的另一高度比较在 Bilu–Parent–Rebolledo 刊本为命题4.4(ii)。[Furio–Lombardo v2](https://arxiv.org/html/2305.17780v2)。

于是对所有非 CM $E/\mathbf Q$ 和所有 $p\ge8\,000\,000$，$\mathbf Q(E[2])\cap\mathbf Q(E[p^\infty])$ 为阿贝尔扩张。非阿贝尔共同商因 $\mathrm{GL}_2(\mathbf F_2)=S_3$ 只能是全 $S_3$。$p$ 同余核在此无非平凡像。在满 $\mathrm{GL}_2(\mathbf F_p)$ 情形，其完美子群 $\mathrm{SL}_2(\mathbf F_p)$ 在可解商中无像。另一情形由 Furio–Lombardo 定理1.5 是整个非裂正规化子；标量在中心平凡的 $S_3$ 中无像，其余群为二面体。一个满 $S_3$ 商必为第一节唯一的旋转三商连同反射，已被上界排掉。Jones–McMurdy 的分类定理处理亏格零的非阿贝尔纠缠模曲线，本推论允许原纠缠模曲线的亏格随 $p$ 增长。[Jones–McMurdy，NYJM 28 (2022)](https://nyjm.albany.edu/j/2022/28-9.html)。

还能给两条完整挠塔的实际公共域 $U=\mathbf Q(E[2^\infty])\cap\mathbf Q(E[p^\infty])$ 如下限制。因为 $\mathrm{GL}_2(\mathbf Z_2)$ 的有限商阶数只含 $2$ 与至多一次的 $3$，$p$ 同余核在 $\mathrm{Gal}(U/\mathbf Q)$ 中无像，故 $U$ 有限。满 $\mathrm{GL}_2(\mathbf F_p)$ 时该群可解，仍经行列式。在原真非裂正规化子情形，写 $B$ 为线性 Cartan 的循环像。其指数至多二，外生成元是阶二共轭 $x\mapsto x^p$。若导群有三部，则 $B$ 除去其素于三的子群后给真正 $S_3$ 商。原 $2$ 同余核在 $S_3$ 没有正规 $2$ 子群可映入，故该商已经在上段排掉。

原 $p$ 在商域 $K$ 未歧（事实上惰），所以 $p$ 惯性包含于线性 Cartan 且其行列式满 $\mathbf F_p^\times$。因 Cartan 循环，其惯性指数素于 $p-1$。于是 $B$ 的整个二部均从原 $p$ 惯性而来。$E$ 在 $p>37$ 潜好超奇异，原二进 Tate 模在 $p$ 的惯性阶 $e\in\{1,2,3,4,6\}$。这给 $|B_2|\le4$。若 $3\mid |B|$，则 $p\equiv2\bmod3$ 时外元反演三部，已经矛盾；$p\equiv1\bmod3$ 时三部也全从 $p$ 惯性而来，故几何特殊纤维有三阶自同构，迫 $\bar J=0$，但此时 $j=0$ 在 $p$ 为普通。因此 $B$ 是阶至多四的二群。如果 $|B|\le2$，公共域包含于 $K\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$，因为整个正规化子的二次角色由商号和行列式二次号生成。

剩下的 $|B|=4$ 强迫 $p$ 处 $e=4$、$\bar J=1728$ 超奇异及 $p\equiv3\bmod4$；外元反演且阶二，整个公共群准确为 $D_8$。原二进 $p$ 惯性生成元平方是真中心 $-I_2$，在公共群非平凡。如果某个奇素数 $q$ 在 $K$ 分歧，则 $q\ne p$，取一个落在正规化子外的真 $q$ 惯性元 $x$。$p$ 行列式在 $q$ 未歧，故 $x_p^2=-I_p$。势乘法时惯性幺幂在正规化子中只能为恒等，剩余标量也在 Cartan 内，故此处必势好。由于 $q$ 奇，几何良纤维的有限惯性作用在 $T_2$ 和 $E[p]$ 上都忠实（后者的同余核是 pro-$p$，而有限自同构群阶至多 $24$）。所以同一 $x^2$ 在 $T_2$ 也是真 $-I_2$。另一方面 $-I_p$ 在循环 Cartan 中是四次幂，映至 $B=C_4$ 为一，与 $-I_2$ 的公共像矛盾。由此可见，$D_8$ 余型还要求原虚二次域 $K$ 的判别式只含二，即 $K=\mathbf Q(i)$ 或 $\mathbf Q(\sqrt{-2})$。本证明没有判定这最后两种域是否实现此纠缠，也没有给所有原异常素数绝对界。

## 六、三挠层的一项全曲线推论

结合 R2054，对所有非 CM $E/\mathbf Q$ 和所有充分大的 $p$，$\mathbf Q(E[3])\cap\mathbf Q(E[p^\infty])$ 也是阿贝尔扩张。这里的下界还取决于 R2054 的绝对阈值；三挠塔在这一陈述中只取第一层。共同群阶整除 $48$，所以 $p$ 同余核无像；满 $\mathrm{GL}_2(\mathbf F_p)$ 时又经行列式。以下假设原 $p$ 像为非裂正规化子，故公共群的导群是循环群。

真实模三射影群 $H\subset\mathrm{PGL}_2(\mathbf F_3)=S_4$ 含复共轭的换位（其在四条线上有两个不动点）。非传递时或者有固定点而有有理三同源，或者保一对不同的三线而落分裂正规化子；Lemos 的有理同源及分裂 Cartan 定理排去这两种原大异常情形。传递子群含换位只有 $S_4,D_8$。这两群均含四轮，其在 $\mathrm{GL}_2(\mathbf F_3)$ 的每个提升都是非裂环面中的阶八元。因此线性群一定含 $-I$，在以上两支分别是 $\mathrm{GL}_2(\mathbf F_3)$ 与全 $N_{\rm ns}(3)$。[Lemos，Some cases of Serre’s uniformity problem，定理1.3、1.4](https://arxiv.org/abs/1808.03110)。

在满 $\mathrm{GL}_2(\mathbf F_3)$ 支，导群为 $\mathrm{SL}_2(\mathbf F_3)$：$\operatorname{diag}(-1,1)$ 与上下三角主幺幂的交换子生成它。其下一阶导群为 $Q_8$，即 Klein 四群 $V_4\subset A_4$ 的全逆像。确实 $\mathrm{SL}_2(\mathbf F_3)=Q_8\rtimes C_3$；三元在 $Q_8/\{\pm I\}$ 上轮换三个非零元，故交换子满投 $V_4$，而 $Q_8$ 的真子群均循环。公共群的导群循环，从而二阶导群为一；公共商因而经 $\mathrm{GL}_2(\mathbf F_3)/Q_8=S_3$。若非阿贝尔，正是四线上三种二二分拆的 $S_3$ 域 $\mathbf Q(\zeta_3,\sqrt[3]{J})$（R2003 §2）。其二次子域为 $M=\mathbf Q(\sqrt{-3})$。在 $p$ 侧标量在该商中无像，故 $K=M$，且该分拆域与原旋转三商同域。非平凡分拆保证 $J$ 非立方；R2054 已对此同一原域给绝对素数上界。

在 $N_{\rm ns}(3)=C_8\rtimes_{3}C_2$ 支，公共群是二群，也是 $p$ 端循环群 $B$ 及一个反射之像。第五节原 $p$ 惯性论证同样适用，将 $|B|$ 限制在 $4$ 以内。非阿贝尔时只能是 $D_8$，而其阶四旋转全部来自 $p$ 处惯性。三端 $-I$ 是阶八生成元的四次幂，在指数四的 $D_8$ 中消失，因此公共域在射影三挠层。可是在 $p$ 的好特殊纤维上，几何惯性阶至多 $6$，取射影后，阶 $4,6$ 的中心对合 $[-1]$ 已消失，故射影三挠惯性阶只可能为 $1,2,3$。这与真阶四惯性矛盾。
