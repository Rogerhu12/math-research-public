# 固定曲线通常主部：剩余的准确命题

## 完成标准与缺口是否缩小

目标仍未完成。需要一条固定 $E/\mathbf Q$，$\operatorname{rank}E(\mathbf Q)\ge2$，且对无穷多个不同研究素数 $p$ 有 $V_p\Sha(E/\mathbf Q)=0$。当前固定 $E:y^2=x^3+225$，有理秩与解析秩均为二；也保留原固定三曲线族，并新增固定非CM秩二曲线 $389a1$ 的真实Heegner点入口。有限个已证主部不是完成。

此前完整缺口已逐字归档于 [截至R1551的完整页](gaps-through-r1551-20261209.md)，沿其链接保留旧归档。现有结果没有独立排除 Sha 方向；最新进展把三个已有入口进一步接到了原对象：惯性首位已是固定函数的真实两项差，普通四阶门已是实际有限域的整差分像，反圆分 first-augmentation 商的有理对偶已准确是原 $V_p\Sha$。这缩小了归一、下降和替换对象方面的缺口，**尚未缩小最后跨素数非零/独立秩上界这一核心缺口**。后续固定核矩阵已补非零子式的线性行号和半径4上界，Heegner路线已换成实际整数点的有理trace residue；仍不把这些等价表述当作无穷性结论。

## 2026-12-09 23:53 的精确余项

**惯性整数返回。** R1561已证完整整图谱及 \((\mathscr L)=(Y^2\Delta^2)\)、\(\mu_\Delta=0\)，但仍需原 \(\Delta(0)\) 在无穷p非零。R1563固定Q二项矩阵和整数化保留同一一导，参考乘积分母已消。全CRT平均常数、每个node的真实阶乘模量、native返回阈值及Pascal共深度det乘积均已付。缺的是**实际代表值或同一det的高度/消去**足以超过坏专属条件；平均 \(O(X^2)\) 不能当逐列subexponential，普通有限差分的无条件增长也不能算坏新增亏。

**ordinary原投影。** 三norm-one壳已精确回整个有限群环；双列径向余项在原二阶全部消去。真weight2四unit theta的球投影亏 \(2a-1\) 位，完整单列改用整迹与有界 \((1+U)e_{\rm ord}\) 回到原 \(\Theta_f\)。固定N13/N19的原log平方确非零，仍须证明其**原ordinary成分**在无穷p活；未经投影的固定系数和经trace的系数不能互换。[完整单列源](notes/2026-12-09-the-two-quaternion-columns-and-the-integral-spherical-trace-of-the-native-ordinary-measure.md)

**固定真rank2族。** R1564的degree2664行只涉及三个原端点；109平方类mask来自真实rank2曲。已知scalar CM协变保first character，old质量差留在old槽。新的非对角读数须在完整原功能中消尽其余槽；有限矩阵可逆或切old轴得到正值均不提供目标非零。原Heegner高字符结论也仍需底平凡槽的独立传递。

## 2026-12-09 22:25 的实际剩余传递

本轮完整证明已经把若干原输入从等价式推进到独立正输入，但固定有理曲线的无穷通常主部结论仍未得到。后续优先支付下列具体接口，不重复已登记的归一。

1. **原矩阵剩余块。** 首阶native核去全部真首圈极点后有
$\|H_p\|_{p^{-4/(ph)}}\le p^{\delta-4(p-2)/(ph)}$（惯$\delta=1$，普$\delta=0$）。对$m\ge2h$，原矩阵$h$个最大负Smith准确保留真trace格，余块有完整norm allowance；首带small Schur模$p$则恰原低Hankel。Gauss对照的完整det/首带Smith均可显算，原marked低块的额外rank尚未证明。需要实际列关系或余块算术，不能把首极点背景免费取消。

2. **正规frame的第一次除$p$。** 两原系数现由同一regular PF点的固定有限个$\mathcal D_j^p(\mathcal D_jg_j)/(p+1)!$读回；五场还同时支付全部$1\le l<p$native multiple。惯性首层竖场沿保持原det的Pascal剪切直线，整个第一剪切多项式有固定非native单位项。真正缺的是模$p^2,p^3$抬升如何约束原$\lambda=0$槽或原矩阵；单常数测试不能升级为全$p$-curvature零，所有multiples首层也不能虚计为独立条件。

3. **原普通Hecke输出的非零传递。** 同一原B3表的整theta在全q展满足
$T_p(T_p+1)\bar F=12S_{p,2}\mathrm{Ha}^4\bar f_{225}^{(30)}$，保$N=p$补项。两个固定split axis在三有限norm shells的原log平方二差非零，完整local toric因子与global原$\Pi$投影都已显算。global投影的study-prime measure只是原measure乘两个真平移多项式；再插双mask的取项并不等于该unmarked measure。有限$p^d$块可在先定深度后选择aux来隔离，尚须固定aux下的深度控制或不重新插mask的真正非零转移。全theta非零本身不能推出$T_p(T_p+1)$像非零。

4. **原Heegner平凡槽的底迹。** 固定E17已有无界研究p上的真实固定度迹及非平有界阶$\alpha$的完整usual Selmer等号；两变域该$\alpha$的整个Sha主部为零。最新进一步把未扭$q$首导搬到同一固定$F$、固定惯素$t$的环类塔，在无穷偶层活，且可同步任意预定有限多个这样的塔。尚无与p无关的层数上界；底迹仍是显式Hecke标量乘原底类，不能由塔上活性推出底类活性。变基本判别式版本还需未扭全理想类迹。此处要给固定$E/\mathbf Q$平凡槽的独立非零或上界，不能用无界p的非平分量替换完成标准。


## 命题 A：一个原惯性期间无穷次非零

存在无穷惯性研究素数 $p$，使 R1545/R1549 的完整 restricted endpoint
$$
N_p(0)\ne0.
$$
这与该 $p$ 的整个通常主部有限双向等价。无需单位。一个更强、足够的具体命题是：在固定 Frobenius 为复共轭的正密度 old 射线上，下式对无穷 $p$ 非零：
$$
\mathcal B_p=
 \tfrac12[v^M]\frac{f}{(1-v)J_m^{3/2}}\log V_*
 -\frac{[v^{K_0}]\frac{f}{(1-v)J_m^{3/2}}V_\flat}
 {2d_p^2(-27/4)^{(p+1)/3}}\in\overline{\mathbf F}_p,
$$
其中 $M=(p-5)/6$，$K_0=(p-1)/2$，$m=\lfloor p/12\rfloor$，$J_m={}_2F_1(-m,m+4/3;4/3;v)$，
$$
V_*=\frac{a}{J_m}=\frac P{J_m}
 -\frac v{\gamma^2}\sum_{i\ge0}\frac{v^i}{3i+2}.
$$
$V_\flat$ 是到 $K_0$ 的展开，在约化前删去唯一 $3i+2=p$ 的项。$f$ 是同一个固定225旧标记半权截面中的代数函数，不能换成任意新权。原 $N_p(0)\bmod p$ 是 $\mathcal B_p$ 的明确单位倍数。

**最近缩小处。** 真 unary 热方程已固定准确阶乘；Jacobi 参数导数、真实补周期和所有移动极都已支付。完整 canonical trace 与节点 $xy=p$ 的极界确定了第一 Bockstein；Riccati–Cartier 计算消掉未知 Hodge 变分，坐标变分则给上式第二项。所有全纯部分及精确导数的除 $p$ 边界保留。

**仍缺。** 一个针对完整差 $\mathcal B_p$ 的横向非消证明，或用更高精度证明 $N_p(0)\ne0$。第一 Cartier 在原中心有准确 $6p$ 阶零，因此整列许多系数无条件为零；它们不等价于坏主部。后续热指标有额外周期幂，不能直接取这些首位零当独立坏条件。[完整源稿](notes/2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md)

### 命题 A 的固定矩阵版本：已经支付的部分

R1552 已把首位系数公式扩到全体充分大惯性 $p$，并证明固定
$
\mathcal H=f(1-v)^{-1}\sqrt A/B^2,\quad
\mathcal K(w)=(1-w/4)(1+w/4)^{-7/3}
  \mathcal H\!\left(\frac{w}{(1+w/4)^2}\right)
$
满足 $N_p(0)\bmod p$ 为 $[w^{(p-2)/3}]\mathcal K$ 的明确单位倍。$\mathcal K$ 在半径4圆盘内全纯；无穷 monodromy span 和真实 norm 的微分零点界给前 $r$ Hankel 列在前 $O(r)$ 行内满秩。已有**非零子式、线性行号与复绝对值上界**。

剩余准确任务是对同一组有理子式，在假设所有充分大原研究素数都坏时，证明它们的实际分母及新增整除下界超过复上界。当前尚未给坏条件到整块矩阵的秩估计。对 $a_n=[w^n]\mathcal K$ 只知某个指定 $a_{(p-2)/3}$ 消失，不能直接声称整个Hankel降秩。

实际字母 $\alpha,\beta$ 的首双输入 $\alpha\beta\beta$ 已化为完整非平角色 $\eta\otimes\eta^{-1}$ 的trace，原两个分别平凡投影不含它。不能把所有低权迭代残数均零当作已知。[保原槽解析坐标](notes/2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md)；[线性行号](notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md)。

### 命题 A 现在可直接作用于完整原 primitive

R1555 的固定整数权核
$
\mathfrak P=\frac{W}{AB}(3\theta+5)^{-1}\!\left(\frac{f_2WA}{B^2}\right)
$
在 $n=(p-5)/3$ 的系数整且模 $p$ 为原 $N_p(0)^2$ 的单位倍；原全部短log、共振删除与唯一 $p$ 分母都已合入并支付。无穷非零模 $p$ 是一个足够但更强的完成入口。完整 $\mathfrak P$ 非代数；其真实jump由两次Rolle消元证明有限变号，所以每个 $m$ 均在 $m+d$ 行内有非零原有理子式。同det解析上界为 $-\log4\,m^2+o(m^2)$；保原系数的第一修正chart有 $-\log8\,m^2+o(m^2)$，不另付第二次dyadic成本。

**仍缺的矩阵命题**现在是：假设全部充分大研究素数坏，给这些完整primitive子式一个足以胜过上界的实际全prime分母/整除账。商 $J=f_2WA^2/B^3$ 的Bézout同det预算仅给外固定S的保守 $15m^2$，没有覆盖Euler积分；原primitive的前缀分母 $3N\log N+O(N)$ 也不能直接视为其det成本。

已付精确局部内容包括：惯性p首A圈有 $h=(p+1)/3$ 个真简单极，首B圈度 $M=ph$ 的所有原留数均非零；完整加权trace才读 $N_p(0)^2$，其导数权不可删。全横带给所有 $L\ge0$ 的原指标 $n+phL$ 额外一位，另外 $jh$ 行却无条件非零。需要把实际wild trace/p下降到有用的低节点矩阵，不能将 $M\asymp p^2$ 个辅助节点数当成线性于研究p。[R1555](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)

## 命题 B：原普通整差分在无穷塔上失败

在固定 ordinary 旧射线上，设 $\Theta_{\pi,p}$ 是原平 tame Mellin，$h_p=\operatorname{ord}_{X=1}\Theta_{\pi,p}$。证明无穷研究 $p$ 有 $h_p<4$ 即足够；原通常主部无限迫 $h_p\ge4$，但不把反向当作定理。

R1550 已在固定旧域 $F$、固定有限集 $S$ 上给精确等价：
$$
h_p\ge k\ \Longleftrightarrow\
A_n\in(\sigma-1)^k\mathcal O_{L_n,S}\quad\forall n,
$$
$$
L_n=F(E[\rho^n])^{\mu_{p-1}},\quad
A_n=\sum_{u\in\mu_{p-1}}G([u]Q_n),\quad
\sigma Q_n=[1+p]Q_n.
$$
$G$ 是原3888旧极的固定函数。$A_n$ 为真正 $S$ 整数，固定 $p$ 时高度有界、深层非零，$\operatorname{Tr}_{n+1/n}A_{n+1}=\rho A_n$。规范总迹零原像 $B_{k,n}$ 在 $h_p\ge k+1$ 时全整且满足同一 trace 关系；若 $h_p=k$，其 étale 分母准确为 $v_\pi([(X-1)^k]\Theta)-(n-1)$，connected 位仍整。

**可直接证的充分命题：** 无穷 $p$ 各有一层 $A_n\notin(\sigma-1)^4\mathcal O_{L_n,S}$，或某个 $B_{k,n}$（$1\le k\le3$）非整。最新补证还把这件事扩到同时多个原 ordinary 素除点塔：用共同 CRT 标记后的原 $A_{\mathbf n}$、对角 $\sigma$，整四阶像等价各单塔门同时成立，trace 仍为真正 $\rho_i$。其他 wild 字符在对应剩余特征处自动可逆；不假新的乘法扭曲非消。

**仍缺。** 原旧极和真实 trace 上的独立整性障碍。任意有界高度 $A=\Delta^4\zeta$ 已说明一般差分像与高度界不足。换循环生成元给相同整像，不是新增限制。三条 canonical 整塔能否由全局函数结构受到额外约束，尚待证明。[单塔](notes/2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md)；[混合塔](notes/2026-12-09-the-diagonal-integral-galois-difference-on-simultaneous-opposite-ordinary-division-towers.md)

### 命题 B 的两个更短入口

原整 $p$-typical 坐标给 $A_j=(jk)^{-1}[t^{jk-1}]g'Z^j$，$Z=V^\circ-Ht^k\log Z$，$k=(p-1)/6$。$A_1=A_2=0$；证明无穷 $p$ 有 $A_3\ne0$ 或 $A_4\ne0$ 即足够。非平 split-7 投影的五 jet 独立未接回这两个原平支系数。

固定3889维 Riemann–Roch trace 空间的原点评价准确给有限矩；底 section 的旧留数是单位，但其原点值恒零。相反位系数的界无条件成立，logarithm wrap 的实际边界尚不允许仅由有界性得到连续半线性 log 原像。

### 真双变量、同一整数序列与已经算清的成本

原全双变量 Katz 测度已在实际CM特化的 square Selmer presentation 上证明
$
\mathcal B\in(X-1,Y-1)^{2+b_p},\qquad b_p=\dim V_p\Sha(E/\mathbf Q).
$
坏主部给总次数4以下的全部混合消失。对应物理点数组是 $pG-\pi[\pi]^*G-\rho[\rho]^*G+[p]^*G$，保留两原Euler操作。同一固定 $I_h\in\mathbf Z[1/30]$ 满足 $v_p(I_h)\ge(2+b_p)(1+v_p(h))$（$h>0,p-1\mid h$）。对 $h_j=(p-1)p^j$，
$
\lim_j I_{2h_j}^2/(I_{h_j}I_{3h_j})=(4/3)^{d_p},
\quad d_p=2\Longleftrightarrow b_p=0.
$
**还需在无穷 $p$ 上独立证明这个二阶读数非零，或某一真实混合矩阵违背坏条件。**

固定 $W(P,R)=G(P+R)-G(P)$ 的全除点整像已去tame分母，但完整格指数归一后对所有单塔和混合素数塔均可和；depth2的额外网格矩已证明冗余。该一般格成本不是缺失的横向矛盾。[R1553](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)

原固定整 $C(h)=4M^hJ_{4h,2h}-J_{5h,h}$ 已有同一形式的真实Fricke比较 $C(h)\equiv3M^{2h}I_{3h}\bmod p^{4(1+v_ph)}$，并有不剥阶乘的线性窗非零Hankel矩阵。对应完整tame支撑的近线性密度下界没有控制其principal低log和。原stride矩阵二阶极限rank3恰等价有限，坏为rank0；这精确化了需要跨p证明的原矩阵，仍未给其非零研究p的数量。

## 命题 C：真实经典反圆分类群商的独立上界

固定十三个解析秩一扭曲 $E^{\epsilon_i}$、虚二次域 $F_i$ 和非挠负点 $S_i$。R1551 已证明对每个充分大好 $p$，至少一个经典反圆分坐标 $x_i$ 满足
$$
\partial_i=x_i\smile-:H_c^1(V_pE)\to H_c^2(V_pE\epsilon_i),\quad
\partial_i(y_0)\ne0,\quad
\ker\partial_i\simeq V_p\Sha(E/\mathbf Q).
$$
目标一维，$y_0=(\log Q)\kappa P-(\log P)\kappa Q$ 是唯一原严格 MW 线。普通高度与三维半阿贝尔群先给 ordinary 检测；局部 Tate 模的唯一分裂推广到所有充分大好素数。这里选择的 $i$ 可随 $p$ 变；固定有限族允许鸽笼，但这不令核消失。

ordinary 侧，真正直接 transfer 的 Robert 单位给同一 $V_n=K(E[\pi^n])$ 中的 norm-compatible ideal $d_{i,n}$，其 $y_0$ 评价有精确阶 $p^{\max(0,n-k_p)}$。它等于秩一 Kummer 类的**非零**倍，不假单位。令 $D_n=F_{i,n}V_n$、$I_n=(\sigma_n-1)$，保留全部 ambiguous norm units 后有
$$
\mathcal H_i=\varprojlim_n
 (e_{\omega,-}I_nA_{D_n}/I_n^2A_{D_n})_{\alpha_n}/p^n,\qquad
\operatorname{Hom}_{\mathrm{cont}}(\mathcal H_i,\mathbf Q_p)
 \simeq V_p\Sha(E/\mathbf Q).
$$

**准确所需命题：** 对无穷 ordinary 研究素数，至少一个实际检测到 $y_0$ 的固定 $i$ 满足 $\mathcal H_i\otimes\mathbf Q_p=0$。若能对所有十三个商在无穷 $p$ 上给零秩上界，更强但足够。有限层可允许固定 $p$ 的有界整指数；不能只控制一个低层后忽略非单位 $c_i$。已有单一 Robert ideal 恰剥掉 MW 一条线，未控制剩余的整个 Sha 商。[完整商源稿](notes/2026-12-09-a-rank-one-robert-norm-ideal-and-the-full-graded-class-group-dual-to-the-original-rational-sha.md)

## 命题 E：真实 Heegner 原像的有理 trace residue

R1554 对当前CM曲线及另一个固定非CM曲线389a，各选13个固定秩一Heegner域 $F_i$。在共同正密度的ordinary射线上，未稳定的实际点trace $Y_{i,n}$ 已无条件属于整数MW格中的 $(\gamma_i-1)$ 像。选真实 $Q_{i,n}$ 解该差分，其
$
R_{i,n}=\operatorname{Tr}_{F_{i,n}/F_i}Q_{i,n}\bmod p^n
                          \in E(\mathbf Q)/p^n
$
独立于选择，并且
$
b_p=0\quad\Longleftrightarrow\quad
                  \exists i,n:\ R_{i,n}\ne0.
$
非零时从充分深层起阶准确为 $p^{n-d_i}$。已发表BCS的**有理**主猜想、Howard导出高度和整饱和支付了此双向等价；它没有假定高层Sha有限。坏主部还迫所有非零高度行对应的 $Y_{i,n}$ 落在 $(\gamma_i-1)^2$ 的整数像。

**所需新命题：** 对至少一条固定曲线，无穷不同 $p$ 有上述实际非零trace residue。更灵活的充分形式可让辅助Heegner域随 $p$ 变：任一合格域一个first-derivative实际点在 $p^n$ 商非零已足够，即使新twist的Sha未知。Chebotarev条件只保证构造与比较的合法性；本身不提供非零证据。已证37域的MW混合高度非退化也未使 $R_{i,n}$ 自动非零。[R1554](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)

### 同一缺口的全单素类形式

所有原prime-conductor类已有同一个 $\lambda_p\in\mathbf Z_p$ 的交替MW公式；$h_p^{\mathrm{Hg}}=v_p\lambda_p$ 的有限性恰等价原通常主部有限。原整数阶 $L_q$ 的全辅助素变化是
$
v_pL_q=\max(0,v_pJ_q-h_p^{\mathrm{Hg}}),\quad
J_q=U_qV_q/\gcd(d_q,U_qV_q),\quad d_q=\gcd(q+1,a_q).
$
这里 $U_q,V_q$ 是一个固定反点和两固定有理基点的真有限域像阶，$h_p^{\mathrm{Hg}}$ 由原系统的最小缺陷定义。其对p的支持尚未被控制。CM双惯性辅助q上，$J_q$ 有独立有限Chebotarev密度 $p^{-j}/(1-p^{-3})$，不同合格素因子数在密度上趋无穷；$L_q$ 对应的是 $j+h_p^{\mathrm{Hg}}$，不能套用未shift的结论。

此处可取的准确新目标是 $\lambda_p\ne0$ 对无穷不同p，或更强的 $\sum_p p^{-1-h_p^{\mathrm{Hg}}}=\infty$。把所有已见p幂同步放大到一个新辅助素q、完整ss约化下任意固定窗口满秩、或 $J_q$ 的素因子无穷，都不代替这个目标。[交替公式](notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md)；[精确联合密度](notes/2026-12-09-joint-prime-divisor-densities-for-the-three-fixed-points-in-the-heegner-orbit-formula.md)

## 命题 D：同点域的射线类群或秩零扭曲的指定上界

原非正规单点域 $Y_n$ 的真实射线模已给
$$
t_n(\mathrm{Cl}_{p^{n+1}\mathcal O_{Y_n}})
 \ge1+[Y_n:K]+\max(b_p-1,0).
$$
在无穷 $p$ 各取得某层上界 $[Y_n:K]+1$ 就排除正偶数 $b_p$。有理实除点域版本为下界 $1+r_2(J_n)+b_p$，上界 $r_2(J_n)+2$ 足够。这里 $t_n$ 的自由基线、Leopoldt 缺陷及 p-ramified torsion 均已准确区分；不能用基底伴随消失或非正规域上的 p-rational 上升代替。

固定 $F=\mathbf Q(\sqrt{-2})$、rank-zero $E_{-1800}$ 另给原 $b_p$ 个严格方向进入反圆分实层，并有全塔二层等式。真正需要上界的是 $\mathrm{Cl}^{\Sigma}(F_1\mathbf Q(E[p]))/p$ 中 $E[p]$ 角色的反射负部、$(\gamma-1)^2$ 核。维数在无穷 $p$ 至多一足够；标量 p-rational 性不管此非平 tame 分量。两种入口均尚无独立上界。

## 仍可更换的全局输入及已经排除的替代

| 入口 | 已证明的联系 | 仍需证明 |
|---|---|---|
| R1538 固定分母 | $D(N)$ 超多项式增长恰检测无穷原普通四阶门 | 真分母下界；普通 Hankel 主阶乘项已相消 |
| R1539 固定五维形式群 | 非目标素数的分母已排除 | 固定原解的非整素数无穷；普通半径损失不可求和 |
| R1542 同一 Fourier 代数数 | 坏门高度斜率 $\le2-2\Delta$，好门下界2 | 同角色的独立高度下界 |
| R1544 复二阶周期 | $L''(E,1)\ne0$ 及真除点 trace | 将复径向对数权接回原代数非整性 |
| R1547 正 primitive 平均 | 非零正平均与真 CM 因子 | 新坏专属整除；已见 $p^{2n}$ 界无条件 |
| R1534/R1537 原 class quotient | 真 Fitting 与最小剩余长度 | 无穷研究 $p$ 的实际长度上界 |
| R1524/R1528 固定有理映射 | 原角的完整三层 Witt 读数 | 含所有边界的横向非消 |
| 具体 Matsusaka 矩阵 | Bachmann 自身 interval 的 $13$ 与 $13.5$ 二次指数矛盾 | 对原加权 Cauchy/短对数建立坏专属矩阵恒等式 |

先前 fixed-p 的辅助素数正密度、不同角色的非零、原较小 MW 高度非退化、换生成元、首位普遍 Cartier 零和全局 norm 存在，均不能替代上表缺口。最新主线和准确文件在 [open](open.md)，其余旧命题沿归档链继续；不重做已有结论。


## R1556 与变化辅助域的最新原始检验

**普通行已整，两个量仍需横向非零。** 对所有充分大 good ordinary $p$，真实 CM 归一的 modular-symbol 测度已和原双 Katz 测度在全部有限角色上严格比较；整性不再是待补假设。第一行全部 mod $p^4$ 消失，准确等价 $W_0\in p^4$ 与 $W_2\in p^2$。同一单位框架下 $W_2\bmod p$ 读原 cyclotomic Hessian，$W_0/p^2-(p-1)W_2/2\bmod p$ 读原 anticyclotomic Hessian。前者已有固定 weight-two 曲线的 $p^2$-cusp 二次 Fermat 和，后者不可用此一变量和替代。一个 mod $p$ 非零是充分条件；有限非零 Sha 或非单位领先项仍可能使首层检验为零，深层原读数保留。须用同一固定原对象证明无穷 $p$ 的一次真正通过。

**非CM普通范围扩张并没有给有限性密度。** $389a1$ 的所有充分大 ordinary 研究 $p$，无论在固定 BFH 辅助域如何分裂，各原 Heegner orbit 阶的偏移同为通常 Sha 阶的一半（无限时取无穷）。这个精确比较付了完整两符号、$\mathcal M_\infty=0$ 和原类的 ambient divisibility，仍需要控制 $H_p=\infty$ 的研究素数。改变固定辅助域不改变这个障碍。

**实际变化辅助域 theta 已构成，但全局 lift 非零尚缺。** 原 supersingular 标签与定向 $q$-Cartan log 给一个三元 coset theta；任一系数非零会产生原 one-prime 类并迫 $389a1$ 的通常主部有限。原全类群 trace、坏于 $p$ 的类数、非optimal conductor 分解、整数 norm 递推及每组辅助数据的 Sturm 窗均已支付。无需新 twist 有秩一，但仍必须为无穷研究 $p$ 证明某个完整窗非零。局部 log 权张满 augmentation 是局部非退化，不能代替全局 theta 非零；若一个论证对秩四曲线同样给一次类，就尚未使用必要的秩二输入。纯 $p$ 阶 toric character 的复非零只给某个圆分阶数有限，不给首阶单位。


## R1557–R1558：全parent、带符号geodesic与同源指数的当前缺口

**原端点和非零参数须分开。** 坏惯性主部给 $N_p(X)\in pX\mathcal O\langle X\rangle$，不使 $N_p(1)$ 恒等为零。原 $[Z^{p+1}]Y/p$ 因而被 $p^2$ 整除；首位单位是较强充分条件。完整迹 $\operatorname{Tr}/p$ 的整 Smith 因子已为 $1^{h+1},b_1^{2h-2}$，原截断权为 $1^{h-1},b_1^{2h}$，坏corner不增加它们。全迹像为 $J^{-1}\mathbf F_p[v]_{\le m+1}$，全零需要 $J\mid Q_p'$ 和 cusp 零；一条加权和仍未给这些条件。下一算术矩阵论证须保留此区别。[R1557](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)

**ordinary整Smith已控制有限部分。** 原每个临界行有 $2(m+1)+\log_p\#\Sha[p^{m+1}]$ 下界。固定四个 primitive 值在 $\mathbf Q(\sqrt5),\mathbf Q(\sqrt6),\mathbf Q(\sqrt{30})$ 给三个真实geodesic比，并在同一有理signed Hecke线上有 $r_D^2=\lambda_D\mathscr R_D$，$\lambda_D$ 固定正有理；旧local type、split Kirillov shell和参考秩零单位均已支付。原估值因此精确减半。真正需要的是一次带符号读数的首导或全精度一阶增长；norm在primitive column为单位不保证积分非零，变化eigenform亦不能忽略。[R1556](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)

**Cartan入口已是有理有限同源。** $v:A_{q,a}\to B_q$ 的核准确 $E[p^a]$，原Heegner trace的连接类准确等原一次Kolyvagin类。任一非零真实余类在所有充分大好$p$、包括supersingular，均给整个通常主部有限。满射几何torsion图不能取代这个算术余类。ordinary reciprocity function的完整Picard/$q$-log和已给直接读数，但仍保留共同 $\lambda_p$。

**几何深度已经精确，算术指数尚无所需上界。** 真解析秩一因子 $C$ 上的原整数Hecke-Heegner子群局部开；若 $\Psi(C[p^a])=E[p^{b_C}]$，限制同源的局部余群阶为 $p^{b_C}$。所有原类零迫 arithmetic index $i_C\ge b_C$。取 $v_p(q+1)=a$ 时，完整pure-$p^t$惯型块满足 $\Psi(B_S[p^a])=E[p^{|S|}]$；分块和会损失满射 $E[p^{a-\max|S_i|}]$ 的整gluing。需要比较实际共同子群和这些准确指数，不能从某个char0秩一形式直接读出全深度。

**必须使用真正全局q-unramified商。** 在 $B_q[p^a]$ 中杀去全部global conjugates的 $(I_q-1)$ 像后，固定level389和Sturm界65给独立于q的residual E投影。纯惯性特征模$\lambda$为1仍允许residual transvection；真E-congruent的pure-$p^t$ lift局部系数degree至少 $\varphi(p^t)$。全惯型复平均不等于这个整商上的非零。全multiplicity的表示和其Heegner迹评价需要分别处理。[R1558](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)

截至此处，归一、全trace、整数格、相同Sha因子及真实同源的连接均比前页更明确；跨无穷研究素数的非零/独立指数上界仍未完成。主问题页已逐字归档后更新为当前入口，旧未解命题均沿归档保留。


## 最新可直接继续的两条横向任务

### 同一固定矩阵的全prime账

两符号固定Euler阶梯满足精确分部恒等式，而非模$p$的形式猜测。新的单一有理系数核
$\mathcal B=v^{-2}((Z\partial_Z)^2-1)^{-6}Y$
在所有大研究$p$使用同一原矩阵。坏通常主部在$m+d\le(p+\epsilon)/3-2\le2m-2$这段给精确负Smith改进：inert $5L\to\le3L$，ordinary $4L\to\le2L$，加权总计$(3+o(1))m^2$。这些是实际允许分母长度的上下预算差，不假设无条件预算在某个密度上达到。

解析端也已匹配：固定行窗最大原有理minor有$\log\Delta_m=-\log4\,m^2+o(m^2)$；不同阶核的同阶所选det比，其复log为$o(m^2)$。真正剩余的是所有其余$p$的负格，以及若比较det商则分母矩阵的正Smith因子。高阶primitive首A/B圈仍有真log残数；原中心额外两层不能直接改善整个绝对收敛半径。较低阶的另一个具体入口保留$P_1U^p$完整加权corner，通过det为1的双边Toeplitz变换付短log。完整parent系数像的$p/12+O(1)$维数，只能用于真正被写成该像的列；constant trace Gram已知rank约$p/3$，不容互换。[R1557](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)

### 原weight-two配对的非零

实二次cycle的首个权导数已由固定Hecke boundary及逐simplex除$T$化为真正weight-two projective log配对。definite判别式3的同CM点又给两个真标记的普通函数$\mathscr D_p$；其常数和一阶无条件零，**二阶非零才等价通常有限**，并非已证每个$p$都恰有二阶。两个有限Hecke算子逐项消掉未知eigencocycle导数，目标模$p$槽已是固定类的有限Fermat二次配对。两real inert标记处有同一固定有理符号的$\mathscr D_p=c\mathscr H_5\mathscr H_{30}$。现在要证明原配对跨无穷不同$p$非零，或取得全精度非零；整个函数不恒零、局部norm为单位、以及各旧模型的非零都不代替此槽。[R1559](results/R1559-fixed-boundaries-and-weight-two-readings-of-the-original-ordinary-geodesic-derivatives.md)

全Cartan乘数空间的表示已由最小R=T精确识别，任意坐标的q-Kummer像也已为真transverse。有限artinian stub归纳给**所有**坐标共同的通常Sha半长度因子，ordinary深q原坐标达到该界。因而增加该空间的坐标没有降低$H_p$，后续应采用独立跨$p$输入或给原Heegner子群的独立指数上界。[R1558](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)
