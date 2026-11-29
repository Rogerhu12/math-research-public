# R1310：Gaussian 原二次点的全 $p$ 局部整除、单一 Bernoulli 进程及 Hurwitz 小商的秩上界

日期：2026-11-29。**已证明。** 会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。

沿 R1304、R1306，$p>37,\ p\equiv1\bmod 3$，$K=\mathbf Q(\sqrt{-d})$ 为五个固定二次域之一、$p$ 在 $K$ 惰性，$\epsilon=\epsilon_K$，$K'=K(\zeta_p)$。$B$ 是 Hurwitz 三轮换小商的 Jacobian，$h=\dim B=(p-1)/6$，$A=B^K$。R1306 将 $[p]$ 分为 $2h$ 个有理 $p$ 同源 $f_j$。在 $\mathbf Q_p$ 上其点群指数依原次序为
$$
 [A_{j+1}(\mathbf Q_p):f_j A_j(\mathbf Q_p)]
  =\begin{cases}1&0\le j<h,\\p&h\le j<2h.\end{cases}                \tag{HG.1}
$$
对 $s=5,11,\ldots,p-2$，置 $r_s=\dim_{\mathbf F_p}\mathrm{Cl}(K')[p]_{\epsilon\omega^{1-s}}$。对整个小商有真正代数上界
$$
             \operatorname{rank}A(\mathbf Q)
              \le\lceil h/2\rceil+2\sum_{s\equiv5(6)}r_s,          \tag{HG.2}
$$
求和范围如上。若这一个进程中的广义 Bernoulli 数 $B_{s,\epsilon}$ 全为 $p$ 单位，右端简化为 $\lceil h/2\rceil$，而且 $A(\mathbf Q)/p\to A(\mathbf Q_p)/p$ 是单射。对原 $c=0$ 的实际 Gaussian 分量，$Z=[R-\bar R]$ 在 $\mathbf Q_p$ **总能被完整的 $p$ 整除**；在上述单进程条件下这一次整除必然下传到 $\mathbf Q$。更精确地，$m=v_p(U-V)\ge1$ 时，$Z\in p^m A(\mathbf Q_p)$，满足单进程条件即有 $Z\in p^m A(\mathbf Q)$。该处原有两次同源局部条件不能直接给非零反证；本篇没有从全局整除或 (HG.2) 宣告原实际点不存在。

## 1. 好层的特殊曲线、惯性与三轮换

可先在 $F=\mathbf Q_{p^2}$ 工作；这是未分歧底变，$\epsilon$ 局部扭在此平凡。令 $e=2(p-1)$，$L=F(\varpi)$，$\varpi^e=-p$；$\mu_e\subset F$，此为 tame 循环扩张，$I=\mathrm{Gal}(L/F)$，$\sigma\varpi=\theta(\sigma)\varpi$。$F(\zeta_p)$ 是其中的度 $p-1$ 子域。具体地，$\pi=\zeta_p-1$ 满足 $-p/\pi^{p-1}\equiv1\bmod\pi$，Hensel 可用，故可取其首项为 $\pi$ 的 $(-p)^{1/(p-1)}$。$\theta^2=\omega$ 于 $I$。

$C:y^p=g(x)=x(1-x)^k$，$k^2+k+1=0\bmod p$。取 $x_*=1/(k+1)$，$g'(x_*)=0,\ g(x_*),g''(x_*)$ 是 $p$ 单位。R1304 的 Teichmüller 等式也给 $g(x_*)\in\mathbf Q_p^{\times p}$：$g(x_*)=k^k/(k+1)^{k+1}$ 的 Fermat 商为零，$p$ 进单位分解即得。取 $\mathbf Q_p$ 中的 $y_*^p=g(x_*)$。置
$$
       t=(y/y_*-1)/\varpi^2,\qquad s=(x-x_*)/\varpi^p .
$$
代入并除 $\varpi^{2p}$，所得整方程的约化为
$$
              t^p-t=c_*s^2,\qquad c_*=g''(x_*)/(2g(x_*))\ne0       \tag{HG.3}
$$
（$p\varpi^2=-\varpi^{2p}$，其余中间二项严格更深）。这是平滑仿射片，其光滑完备化属 $(p-1)/2$，恰为 $C$ 的全属。说明该片如何计算好 Jacobian 的作用：此双有理整模型的约化泛点给重数一、剩余函数域为 (HG.3) 的分量。进一步有限扩域取半稳定模型，再与仿射片的适当紧化取共同正规模型并解消；该泛点在扩域后仍给同一几何亏格。正属分量不会在正规模型的点吹降中丢失。在半稳定纤维的属公式中所有其余分量只能是有理分量、对偶图为树，故稳定曲线就是这个光滑完备化，Jacobian 特殊纤维就是它的 Jacobian。这种识别与保该泛点的自同构相容。好约化已经在 $L$ 成立：Shu Proposition 3.12 证明式 (3.14) 在 tame 支的 $E_p$ 惯性角色为二次 Hilbert 符号 $(\,\cdot\,,\pi)_2$；$L/F(\zeta_p)$ 的分歧度二杀此角色及其共轭。由 R1304 的诱导表示及 Néron–Ogg–Shafarevich，$J_C$ 与 $B$ 在 $L$ 好约化。因而上述进一步扩域读出的特殊纤维与 $I$ 作用就是所需好 Néron 模型上的作用。[Shu, Proposition 3.12 及其证明](https://arxiv.org/pdf/1809.09285#page=16)

$t,s$ 的惯性权分别为 $-2,-p\bmod e$。甲板元 $\delta:y\mapsto\zeta_p y$ 约化为 $t\mapsto t+b,\ s\mapsto s$，$b=\overline{\pi/\varpi^2}\ne0$。三轮换在 $x$ 上的分式线性变换固定 $\bar x_*$：后者是 $x^2-x+1=0$ 的一根。$x_*$ 到其变换的差属 $p\mathbf Z_p$，除 $\varpi^p$ 后仍正深，故在特殊纤维 $s$ 变为 $us$。在 $y$ 上，因 $\rho\delta\rho^{-1}=\delta^k$，可取 $\rho$ 的一个方向使其形式为 $y\mapsto j(x)y^k$（反向则同时换 $k,k^2$）；$j$ 在 $x_*$ 为单位。其常数 $j(x_*)y_*^{k-1}$ 模 $p$ 为一，源于特殊 $x_*$ 上唯一 $p$ 次根，故 $\rho$ 在特殊 $t$ 上为 $t\mapsto kt$。也可直接在 $\delta$ 平移群上读取线性部分并平移 $t$ 去掉阶三仿射常数。由 (HG.3) 与 $\rho^3=1$ 得 $u=k^2$。于是微分 $t^i dt/s$，$0\le i<(p-1)/2$，由 $\rho$ 以 $k^{i-1}$ 作用；小商留下 $i\equiv1\bmod3$。该微分的惯性权为 $p-2-2i$。换次序后，$B$ 的好模型余切权恰为
$$
                         w_i=3+6i,\qquad 0\le i<h.                \tag{HG.4}
$$

(HG.3) 的 Jacobian 无几何 $p$ 秩。令 $g_0=(p-1)/2$；$t^i(t^p-t)^{g_0}$ 的幂次是 $i+g_0+(p-1)j$，$0\le i<g_0,\ 0\le j\le g_0$。这些幂次模 $p$ 均非 $-1$，因为 $0\le i+g_0-j\le p-2$。将 $t^i dt/s$ 改写成单位乘 $(1/s)^p t^i(t^p-t)^{g_0}dt$，Cartier 给零。其所有好同源因子、特别是各小商在同一剩余域上的点群阶皆与 $p$ 互素。

## 2. Gaussian 原点的整除深度

在 $F$ 上记 $\mathcal B$ 为 $B$ 的 Néron 模型，$\mathcal B_L'$ 为 $L$ 上的好模型。基变换箭头送 $\operatorname{Lie}\mathcal B(\mathcal O_F)$ 入 $(\operatorname{Lie}\mathcal B_L'(\mathcal O_L))^I$；单在本节并不需要反向等号。对 (HG.4) 各余切权，Lie 权反号。因 $|I|$ 是单位，按字符平均可提升剩余特征基为半线性 $I$ 的特征基，且仍是 $\mathcal O_L$ 基。故不变整 Lie 向量的第 $i$ 坐标赋值为 $w_i\bmod e$ 或为零，均至少三。好模型形式指数与对数在 $v_L>e/(p-1)=2$ 的盘上互逆。

原 Gaussian 位 $U\equiv V\equiv1/2\bmod p$，$U\ne V$；$m=v_p(U-V)$ 为正整数。在未分歧底上，$C$ 的上面朴素模型在相应共同剩余点光滑，因为 $\bar x=1/2\ne1/(k+1)$，$k\ne1$。由 R1302 的有理商坐标，来自 $P,sP$ 的两段 $x=U^p,V^p$ 与 $y=UV^k,VU^k$ 分别模 $p^m$ 相等。以有理尖点作基点，$C\to Y\to B$ 从这个光滑开集延拓到 Néron 模型，故 $Z\in\mathcal B^m(\mathcal O_F)$，其中上标表示模 $p^m$ 的零截面核。

先在**未分歧**的 Néron 形式群取对数，得到 $\log Z\in p^m\operatorname{Lie}\mathcal B(\mathcal O_F)$。此后才除 $p^m$，所得向量已是 §2 开头的不变整 Lie 向量，因而在好模型的指数盘中。其指数为 $F$ 点，乘 $p^m$ 回到 $Z$；两者在好形式群对数单射的小盘比较。$B(F)[p]=0$：R1306 各分次 $\omega^{-1-3j}$ 对惯性均非平凡（指数模三为二）。故除点唯一，随 $K_p/\mathbf Q_p$ 的共轭仍反号。这样 $Z\in p^m A(\mathbf Q_p)$。这里是在特定原点的光滑盘中取差；没有宣称任意 $B^K(\mathbf Q_p)$ 点都可除以 $p$。

## 3. 全部局部同源指数

沿 R1306 记 $\varpi_M=\operatorname N_{E/M_0}(\zeta_p-1)$，$M_0=E^{\langle k\rangle}$。在好层上有识别 $l_j:A_{j,L}\to B_L$，$l_j\circ f_{j-1}\cdots f_0=[\varpi_M^j]$，此处已平凡化未分歧扭。可直接将 $B$ 看作 $J_C$ 的真子簇：度三映射 $C\to Y$ 有分歧，其拉回在 $\operatorname{Pic}^0$ 单射。若核非零则是阶三线丛，所给非平凡 étale 三次循环覆盖会被 $C$ 拉回分裂，因次数同为三，会把原分歧映射等同于 étale 覆盖，矛盾。故保持该子簇的整 $\varpi_M$ 给整同源，其核即原滤过。$E_p\subset L$，所以 $l_j$ 在 $L$ 定义。

$\sigma(l_j)=[(\sigma\varpi_M/\varpi_M)^j]l_j$。这个单位的剩余为 $\omega^{3j}=\theta^{6j}$；其对特殊余切的作用未必纯标量。所需对角值可直接核：$\delta$ 在 (HG.3) 平移 $t$，故整个 $\mathbf Z_p[\delta]$ 保持 $t^i dt/s$ 的次数过滤，所有对角元为在 $\delta=1$ 的剩余。$\mathcal O_{M_0,p}$ 又保 $\rho$ 不变子空间。因此单位与原惯性作用的乘积仍三角，相应对角相乘。tame 群可半单化，给 $A_j$ 在好层的余切权
$$
                     [w_i+6j]_e\quad(0\le i<h),
$$
其中方括号取 $0,\ldots,e-1$ 的代表。这些数仍全至少三。

给每个形式参数选有上述确切特征的提升：从单位截面的增广理想内取余切基的提升，再按 $I$ 平均；线性项可逆，成为形式参数。任何好形式群中 $I$ 固定点的各参数值有相应剩余权，落在深度至少三。反过来，不变整 Lie 格的每个向量均在此指数盘。因此该好形式群的 $I$ 固定点经对数**等于**好整 Lie 格的不变部分。在 $L$ 好剩余群阶与 $p$ 互素，故这已计算 $A_j(F)$ 的整个 $p$ 进完备化。未分歧二次下传至 $\mathbf Q_p$ 不改行列式的正规化赋值：上述格及箭头有半线性未分歧下降，取 $\mathrm{Gal}(F/\mathbf Q_p)$ 不变和再张量 $\mathcal O_F$ 互逆；原扭也包含在此下降中。当地核无有理点仍由惯性角色得到。

在好 Lie 格中，$[\varpi_M]$ 微分行列式的 $v_L$ 是 $6h=p-1$，因为其每个 CM 嵌入值的 $v_L$ 都为六，计有 $h$ 个特征值和重数。不变格的好 Lie 特征基须乘 $\varpi^{[w_i+6j]_e}$，故
$$
 v_p(\det d f_j)=
 \frac{p-1+\sum_i[w_i+6j]_e-\sum_i[w_i+6j+6]_e}{e}.
$$
因 $6h=p-1$，此数正是该次加六跨过 $e$ 的个数。$e=12h$，$w_i=3+6i$，跨过恰当 $j+i=2h-1\bmod 2h$。于是前 $h$ 个指数为零，后 $h$ 个为一。由对数格识别及余核被 $p$ 杀可得 (HG.1)。这个证明没有删去假想的 $p$ 部分 Tamagawa 因子，而由好剩余群的确切性质计算完整当地 $p$ 部。

## 4. 只用奇类群分量的全局秩上界

取 $a_j$ 为 $-1-3j\bmod(p-1)$ 在 $[2,p-2]$ 中的代表；这些正好是 $a=2,5,\ldots,p-2$。核为 $\epsilon\omega^a$。各有理点群箭头单射，有限余核被 $p$ 杀，全部指数乘积为 $p^{\operatorname{rank}A(\mathbf Q)}$；$A(\mathbf Q)[p]=0$，见 R1306，故无额外有理挠因子。

若 $a$ 偶，连接像中在 $p$ 当地为零的子空间注入
$\operatorname{Hom}_{\mathrm{Gal}(K'/\mathbf Q)}(\mathrm{Cl}(K'),\mathbf F_p(\epsilon\omega^a))$。事实上，过 $K'$ 后核常数，有限位 $q\nmid pd$ 的点连接类未分歧，$q=d$ 的整局部 $H^1$ 已由 R1306 的惯性和局部对偶算为零；$p$ 处本假设为零。全局限制单射因 $2(p-1)$ 是 $p$ 单位。这一类群空间维数为 $r_{p-a}$，因为 $1-(p-a)\equiv a\bmod p-1$、有限整同型分量的模 $p$ 及 $p$ 挠维数相同。该步有理指数的对数至多 $r_{p-a}+\mathbf1_{j\ge h}$，后项由 (HG.1)。

若 $a$ 奇，把整个连接像读作 $(K'^\times/K'^{\times p})_{\epsilon\omega^{1-a}}$ 的虚拟单位。非 $p$ 处如上，$p$ 处唯一素位的估值只取平凡角色。该本征型在复共轭处为负，在 $\mu_p$ 中也没有，所以单位部分为零；理想给单射至 $\mathrm{Cl}(K')[p]_{\epsilon\omega^{1-a}}$。有理指数的对数至多 $r_a$，无需增加当地维数。两种情况下相应奇下标 $s=p-a$ 或 $a$ 均为 $5\bmod6$，完整跑遍该进程各两次。后半箭头的 $a=2+3l,\ 0\le l<h$ 之中，偶 $a$ 恰 $\lceil h/2\rceil$ 个。把各指数相加得 (HG.2)。

同一证明可对任意 $D\in A(\mathbf Q)\cap pA(\mathbf Q_p)$ 从最后箭头依次倒推。当地完整 $p$ 除点唯一；各中间当地提升亦唯一，因各核的惯性角色都非平凡。一旦有理提升存在，其当地化就是该唯一提升，于是下一步的当地连接仍为零。若所有 $r_s=0$，前两段证明得到每一步的有理连接都为零，包括偶 $a$ 的情形。故 $D\in pA(\mathbf Q)$。若 $D$ 当地为 $p^m$ 倍，可按唯一性迭代。本篇 §2 的实际 $Z$ 因而服从摘要所述的整除结论。此饱和论证不需 R1306 的固定 $K_2,K_8$ 有限例外。

## 5. 广义 Bernoulli 数的准确进程

对上述 $s$，$\psi=\epsilon\omega^{1-s}$ 是非平凡奇角色。本文以其 $p$ 进 Teichmüller 提升形成 $p$ 整幂等元。所需 Stickelberger 推论为
$$
             r_s>0\quad\Longrightarrow\quad
               B_{1,\epsilon\omega^{s-1}}\equiv0\bmod p.
$$
可先至全圆分域 $\mathbf Q(\zeta_{dp})$ 使用经典 Stickelberger 消灭定理；从 $K'$ 扩理想在 $p$ 部单射，因为扩张度 $(d-1)/2\in\{5,9,21,33,81\}$ 与 $p>37$ 互素。$\psi$ 的导子恰 $dp$。完整导子 Stickelberger 元在 $\psi$ 上的值为 $B_{1,\psi^{-1}}$；选与 $dp$ 互素的 $b$ 满足 $b\equiv1\bmod p,\ \epsilon(b)=-1$，整消灭元 $(\sigma_b-b)\Theta_{dp}$ 的首因子在该分量取 $p$ 单位。因此仅用经典消灭方向。所用整性与消灭式分别见 [R. Sharifi, *Iwasawa Theory*, Lemma 4.5.2 与 Theorem 4.5.6](https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html)；Stickelberger 元与 Gauss 和也见 [K. Rubin, *Euler Systems*, §3.4](https://www.wstein.org/people/rubin/book/hEulerSystems.pdf)。

这里的单进程还可直接化为通常的 $B_{s,\epsilon}$。每个 $p$ 进单位整数 $a$ 的 Teichmüller 代表 $[a]$ 满足
$$
 a[a]^{s-1}-a^s/s\equiv(1-1/s)[a]^s\bmod p^2 .
$$
在 $1\le a\le dp,\ p\nmid a$ 上乘 $\epsilon(a)$，按 $a\bmod p$ 分块，右侧每块为零，因为每块跑完 $d$ 的剩余类且 $\sum\epsilon=0$。$\epsilon\omega^{s-1}$ 非平凡，故其 $B_1$ 正是把左边第一项求和后除 $dp$；$p\mid a$ 的 $a^s$ 项也模 $p^2$ 为零。广义 Bernoulli 幂和公式给 $\sum_{a=1}^{dp}\epsilon(a)a^s\equiv dp B_{s,\epsilon}\bmod p^2$：展开广义 Bernoulli 多项式之差，线性项如式，其余项有 $(dp)^2$，所需下标至多 $s<p-1$ 的 Bernoulli 数和 $s+1$ 的分母均 $p$ 整。故
$$
        B_{1,\epsilon\omega^{s-1}}\equiv B_{s,\epsilon}/s\bmod p .
$$
这证明摘要的充分条件。一般 $p$ 上保留 (HG.2) 的真实类群维数，不将该单进程的无广义不规则性作为无条件断言。原 $p>37$ 时 $\lceil h/2\rceil$ 仍可大于 R1304 强迫的一，因此该上界本身没有关闭五域的完整零标量分支。全文未运行数学程序。
