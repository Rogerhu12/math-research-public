# 原曲线通常主部的无穷素数问题

设 $D:y^2=x^3-648,\ D':y^2=x^3-200,\ C:y^2=x^3+225$。三条曲线的有理秩均为二。目标是证明一条固定曲线对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过检验也足够。目前已证 $D$ 在 $5,7,11,13$ 处、$D'$ 在 $7,11,13$ 处满足通常有限性；这仍只是有限个研究素数。[小素数证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

[本页在R1484前的完整归档](notes/2026-12-09-open-before-R1484-93f20194e93e.md)保留全部此前公式、未决入口及更早归档，只有相对链接基准作了调整。以下把当前最直接的任务放在前面；归档中的未决命题仍可继续使用。

## R1507：固定导数数列与完整通常 Selmer 上界

另有一条不局限于 $p\equiv-1\pmod{90}$ 的惯性路线。固定原曲线 $C:y^2=x^3+225$、其648个 primitive 标点 $\mathcal A$ 和导子
$$
Dx=2y,\qquad Dy=3x^2,\qquad DZ=-x,
$$
令
$$
J_m=\delta^{-1}\sum_{A\in\mathcal A}
D^m(Z^2-x)\bigl(x(A),y(A),E_1^*(A)\bigr)
\in\mathbf Z[1/30],\qquad m\equiv5\pmod6 .
$$
对每个惯素数 $p>11$，原非中心临界值满足
$$
V_{p,1}=\frac{\delta J_p}{2u(p-1)!},\qquad
2a+\log_p\#\Sha(C/\mathbf Q)[p^a]\le v_p(V_{p,j})
\quad(p^{a-1}\mid j).
$$
这里 $u=-a_p/(p+1)$ 是已固定的局部单位；证明直接控制完整通常 Selmer 群，保留原旧轨和全部归一。特别地
$$
v_p(J_p)\le3\quad\Longrightarrow\quad
\Sha(C/\mathbf Q)[p^\infty]=0 .
$$
每个 $J_p$ 非零并且 $p^2\mid J_p$ 已证。当前需要在无穷多个惯研究素数上排除 $p^4\mid J_p$。绝对收敛 Euler 乘积只保证特征零非零；不得把它当作上述赋值界。将这条原递推与实际标点的一元分式联系、以及用第二枚非中心值读取更高系数，仍在核证。[R1507完整证明](results/R1507-a-fixed-rational-derivative-sequence-bounding-the-whole-usual-selmer-group.md)

## R1505–R1506：全权固定有理数列及其完整局部约化

R1505把上述水平系数精确联系到同一原始中心 Hecke 值：经固定纯虚周期的代数归一，得到对每个 $n\ge0$ 都属于 $\mathbf Z[1/30]$ 的固定数列 $I_n$。这是两个实际除法函数、全旧标记和整 Gauss–Manin 向量场给出的全权整性。令 $r=p+1$，则
$$
I_r,I_{2r}\in p^2\mathbf Z_{(p)},\qquad
s_p=0\ \Longleftrightarrow\ I_{2r}-8a_p^2I_r\not\equiv0\pmod{p^3}.
$$
惯性 Euler 因子 $p/(p+1)$ 保留在原值中；删掉它时必须同步改整性和检验式。[R1505](results/R1505-two-primitive-central-values-and-one-rational-sequence-integral-away-from-thirty.md)

R1506给出原水平展开在全部倍数指标的精确式。设 $A=\overline{f_r/p},B=\overline{f_{2r}}$ 是整 Honda Hodge germ 的两项，则对所有 $m\ge1$，
$$
p^{m-2}h_{mr}\in\mathcal O,\qquad
\overline{p^{m-2}h_{mr}}
=a_p^{2m}(-1)^{m-1}m\binom{(p+1)m}{m}
\left(A+\frac{1-m}{2}B\right).
$$
式中包括所有进位及 $p\mid m$ 的情形。特别地，同一固定特征零行列式
$$
K_n=3h_{2n}^2-4h_nh_{3n}
$$
在 $n=p+1$ 时整，且其模 $p$ 非零恰当 $s_p=0$。这些等式使剩余问题更具体，但尚未排除 $A=B=0$，也未证明无穷研究素数通过检验。[R1506](results/R1506-the-complete-horizontal-reduction-and-its-original-quadratic-residue.md)

## R1501–R1504：实际完整迹、固定水平序列和剩余非零问题

普通路线的两张原 theta 图现在有精确共同商：除共同轴因子后的两五次首项构成正则列，原主理想中的商为 $(\mathcal O/p^n)^{25}$。完整最外 Fourier 带的两图逆可用统一 $p^6$ 付清，但任何正精度的实际轴逆都需要跨越几乎全部剩余类；两图的共同原轴和剩余真极点已分别核清。因此这个逆的存在尚不提供所需的原条件平移。[R1501](results/R1501-the-exact-common-index-and-the-required-translations-of-the-original-theta-graphs.md)

惯性路线中，原导子 $90$ 的固定挠点微分经过 Cartier 降阶仍保留全部极点；其系数由固定的完整 zeta 值给出，原 primitive 标记上的这些值均非零。原完整二次加权 Robert 形式函数亦已证明在每个充分大的惯素处非零。不过它在指定低阶项之前恒消失，其首次非零项仍可能更深，故整体非消还没有给出原导数非消。[R1502](results/R1502-fixed-old-torsion-differentials-and-the-nonzero-complete-weighted-robert-germ.md)

在固定射线 $p\equiv-1\pmod{90}$，按真实角度将所有循环 $p^2$ 子群的原对数导数聚合，得到第一个反圆分层中的 $\xi_p$。完整同源范数、父项和 Néron 微分给出
$$
\nu_{D_1}(\xi_p)\ge3,\qquad
s_p=0\ \Longleftrightarrow\ \nu_{D_1}(\xi_p)=3.
$$
这里 $s_p$ 仍是 R1500 的原二次系数赋值。真实无权迹为零；须控制第三数字，不能由非平凡角或无权迹替代。[R1503](results/R1503-the-full-anticyclotomic-trace-and-its-exact-third-digit-test.md)

R1504 已进一步去掉上述系数序列随研究素数变化的问题。在原完整 level $90$ 和固定平滑子群的椭圆变形曲线上，取特征零水平参数 $w$、原权一函数
$$
H(w)=\sum_{n\ge0}h_n w^n .
$$
这是独立于 $p$ 的同一个 germ。令
$$
a_p=\binom{(p-1)/2}{(p-2)/3}\,225^{(p+1)/6}\pmod p .
$$
经准典范升起、完整旧标识别及整晶体比较，严格有
$$
h_{p+1}\in p\mathcal O,\qquad h_{2p+2}\in\mathcal O,\qquad
s_p=0\ \Longleftrightarrow\
h_{2p+2}+2a_p^2\,\frac{h_{p+1}}p\not\equiv0\pmod p.
$$
相对于 R1500 的四个 Honda 系数，这是两个固定特征零系数的精确检验，仍未证明它在无穷多个研究素数成立。[R1504](results/R1504-two-fixed-characteristic-zero-coefficients-for-the-actual-robert-unit-test.md)

当前继续核查该固定水平序列与原中心 Hecke 值、全权阶乘整性和已有原 theta 平方公式的联接，并研究完整权展开给出的长系数关系。待证的是指定研究素位的非零或任意有限估值；特征零系数非零、整体形式函数非零及辅助素数无穷性均不填补这一点。

## R1499–R1500：完整原标记的正密度约化与惯性局部的四系数入口

R1499 对原 $E_{225}$ 的固定反实非挠点 $P'=[\delta]P$ 证明：任取固定 $D$，有正密度的惯研究素数 $p$，每个配有 $D$ 个不同惯辅助素数 $\ell_j$，使 $\operatorname{ord}(\widetilde P')=90p^j$ 且 $90p^j\mid\ell_j+1$。全部 $648$ 个真导子 $90$ 标记、$12$ 个实因子的符号和整 primitive quotient 均已处理；$j=1,2$ 时整张 Miller/Vélu 表同时给固定点的实际 CM 多倍值。未强迫 $v_p(\ell_j+1)=j$，也未判定这个完整加权乘积的幂剩余。[R1499](results/R1499-prime-power-reductions-of-a-fixed-point-with-the-full-robert-marking.md)

R1500 在整 BKO 局部直和中证明原 Robert 类局部被 $t^2$ 整除。令原二次系数相对整本原基的赋值为 $s_p$；$s_p<\infty$ 等价于原首导非零及通常主部有限。权 $\binom{j(g)}2\chi(g)$ 给实际两单位根式，Hamilton 范数输入仅差固定单位幂；全局余陪集完成后才取局部，保留全部 old、tame、wild 权。首次非零层的次数、纯分歧及 Kummer 跳跃已算清，完整层与最后有理单位范数层分别处理。[R1500](results/R1500-the-local-quadratic-robert-derivative-and-its-four-coefficient-test.md)

目前最具体的充分条件是 $s_p=0$。设 $q=p^2,\ Q=q-1$，在所述整 Honda 坐标上，$J(T)=\sum g_nT^n$ 为原固定 Robert 有理对数导数的完整 old 迹。则
$$
s_p=0\quad\Longleftrightarrow\quad
g_{3Q}-2g_{(p+2)Q}+g_{(2p+1)Q}+2g_{(p+1)Q}\not\equiv0\pmod p.
$$
这不是任意替代序列：四项来自原单位数字、实际平滑标记和精确有限域权和。须证明其在无穷研究 $p$ 上非零，或改在更深层证明 $s_p$ 有限。正在将该完整迹作固定有理微分的 Cartier 降阶，并比较真实环类 CM 迹；未完成的转换与整体形式函数非零均不充当指定数字非零。

## R1496–R1498：已完成的原Miller比较、固定壳范数及全部平移零分量

R1496把原$(7)$平滑Robert首导的完整两根式整下降到$B_n=K(\mathfrak f p^n)D_n$，在辅助惯素数保留恰好的$p$进余量和真正两点平移。其首邻Vélu范数的常数逐配对消去，得到完整带$\chi$权的old标Miller乘积。第一层的$i$重数主除子经Weil互反给出原首导的完整剩余；没有丢掉一个$p$次幂，也没有将单项替代全乘积。须证这一个指定乘积在无穷研究$p$处非幂。[R1496](results/R1496-the-marked-inert-robert-residue-and-its-first-isogeny-miller-formula.md)

R1497选一个固定原Hamilton壳及其private分裂理想，证明在原$E_{225}$上同源范数商精确等于Robert函数及两old拉回的非零整数次幂。右$\mu_6$轨道及范数固定性消去全部常数，原导子在$2,\delta$的primitive惯性逐项杀去两old拉回。因此同一$T_pE$系统及其有限两根式域均被恢复，除有限研究素数后无$t$或$p$损失。固定壳非平凡的private赋值仍未判定原首导非零。其BFK/BKT单位矩另准确读取原切值$\log_p V_N$，只使用已经付清的$\mathbf G_m$ Tate比较。[R1497](results/R1497-a-fixed-hamilton-shell-recovers-the-original-robert-system.md)

R1498在原完整有限相位下证明两图所有平移椭圆零分量：两图共有$27$条轴纤维，$H_S$在其中$3$条为二重；$H_X$另有且仅有$3$条斜纤维。原两bad条件在这些实际old标上保持。除去真sigma因子后，两余截面都没有任何平移椭圆分量，且原点阶四；普通积分germ给所有深度的完整加法Fourier零点和精确赋值。在exact conductor $p^n$的一个完整primitive Galois轨上，原theta逆和轨idempotent都恰需$p^{n+1}$整分母。剩余工作是找到保留原乘法log条件的算术作用，不能直接用任意加法平移。[R1498](results/R1498-all-translated-elliptic-components-and-the-exact-primitive-fourier-inverse.md)

正在核查的新正面输入包括：以固定Mordell–Weil点和完整导子$90$标记的除法多项式符号，供给正密度研究$p$上的精确$p^j$阶惯性约化；将原局部二阶导数写成研究$p$处的显式双根式；在完整primitive Fourier带上控制逆算子及其实际需要的平移。它们尚未提供无穷研究$p$的目标非零结论。

## R1494–R1495：已经取得的实际首导与条件坐标

R1494在原AH-II全局椭圆单位上完成了整除和标记比较：$z=tZ$，且无论通常Selmer余维是否多出Sha方向，$Z_0$始终在真实strict Mordell–Weil直线上。若多出方向则整个$Z_0$为零；否则其系数为原Rubin二阶项除以已证非零的指定混合高度。两个显式Robert乘积的联合根式域精确等于这个**原首导**两点组合的除法域，次数为$p^{2\max(n-v_p(d),0)}$。实际辅助素数处的两个幂剩余读取同一个$d$。下一待证点是原乘积在无穷研究$p$处不是所有层的幂；原始Mordell–Weil组合自身的除法域满射已经证明，不能替代此点。[R1494](results/R1494-the-global-robert-derivative-and-its-actual-two-point-division-fields.md)

R1495给原列塔的真实ordinary算子和全部系数权重。完整旧图落在单一projective CM轨道，且固定旧纤维上的每个实际等型代表保留原条件首阶；这只比较同一个研究参数处的值。两变量完整条件给积分$I^2$，近对角转动的误差无有限Fourier额外分母。与此同时，原$H_X$全部可能补方向仅$(0,1),(2,1)$，原$H_S$仅$(0,1)$；完整条件对数再强制没有非零shear，包括任意中心标量。须构造能控制别的实际旧状态的算术关系，不能由CM等型或原条件自行断言任意旋转仍消失。[R1495](results/R1495-the-native-ordinary-column-tower-and-its-complete-vanishing-charts.md)

## 当前前沿：R1488–R1493已付清的投影与仍需的非零

**第二虚二次CM分支已经实际检验。** R1488选出了原旧表中具有两个虚二次CM结构的真实非零傅里叶行，物理第二槽的膨胀是 $6$。第二CM场的角导数乘积，其第 $103$ 个系数非零。R1490保留旧 $2,3,5$ 的真实局部向量，证明两条第二CM场普通分支的整条线性Petersson族相同，因而这个差的原普通投影恰为零。不能把该系数非零或四条分支的存在用作原 $J_{w,p}$ 非零。[R1488](results/R1488-a-visible-doubly-cm-factor-and-its-four-ordinary-branches.md)、[R1490](results/R1490-the-two-second-cm-field-branches-have-the-same-ordinary-projection.md)

**高度提供了更强的指定比较对象。** R1489证明每个良好分裂研究素数的指定混合高度 $b_{\mathfrak p}([\delta]P,Q)$ 不属于任何有限的 $\overline{\mathbf Q}+\sum_i\overline{\mathbf Q}\log_p u_i$，$u_i\in\overline{\mathbf Q}^{\times}$。这是有限线性张成空间的结论，不涉及对数乘积或商。若能从原投影消失导出这个高度属于该空间，就会得到矛盾；目前尚未构造这样的实际关系。[R1489](results/R1489-the-mixed-cm-height-outside-all-finite-algebraic-logarithm-spans.md)

**辅助轴滤子与完整旧格已能整控制。** R1491在原 $\pi_{1296}$ 的普通表上构造真实有限有理轴算子，保持原质量和首导，杀掉指定有限双向矩。若 $u=\lfloor(H-1)/(p-1)\rfloor$，精确最优分母代价是 $e_H=2(u+v_p(u!))$；$H=p-1$ 时无分母。双根滤子保持原两变量条件零。辅助素数可同时使所有Artinian提升不新分歧、整个树球旧格自对偶且球投影系数为单位。仍须证明真实非对角研究旋转后的原首导受控；只对原向量或对角平移的条件恒等式不够。[R1491](results/R1491-finite-axis-filters-and-the-integral-auxiliary-oldspace.md)

**惯素数的超收敛和完整投影缺口已经补上。** 对惯于 $K$ 且分裂实际有限组实二次自扭场的研究素数，集合密度至少 $1/16$，R1492把完整原Hamilton角导数级数 $\mathscr D$ 构造成真正权二超收敛尖点形式，并证明
$$
\mathcal P_{<1}\mathscr D=-24A_p f_{300}^{(30)}/\delta.
$$
两个signed根、全部prime-to-$p$ contents、旧三处Euler因子和原未细分球向量均保留。其微分无超奇异环带留数；在proper modular cohomology的完整原 $f_{300}$ 旧分量中，右边就是整个类，不留额外unit-root方向。每个Fourier系数还等于原 $E_{225}[p]$ 固定端点上的实际除点范数相对积分之和。单个绝对 $d\log$ 在穿孔椭圆曲线上只有Tate斜率一，不能丢掉端点后替代这个比较。[R1492](results/R1492-the-supersingular-hamilton-derivative-as-the-complete-small-slope-projection.md)

**惯性高度与通常有限性的反向也已补齐。** R1493在全部良好惯p证明指定混合高度不在任何有限代数对数线性张成中；其Mordell–Weil反循环配对非退化。真实signed Bockstein与几何高度只在至少一边strict的地方比较，已足以证明已知两维 $F=K_p$ 子空间非退化；额外Sha方向仍被保留。对充分大适用惯p，
$$
A_p\ne0\quad\Longleftrightarrow\quad
\operatorname{ord}_{t=0}\mathscr L_{225}=2
\quad\Longleftrightarrow\quad
\#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty .
$$
这使惯性投影也成为双向判据，尚须证明无穷多个研究素数通过它。[R1493](results/R1493-the-supersingular-mixed-height-and-the-exact-signed-finiteness-criterion.md)

现在惯性路线要付的是这一**原分量**对无穷多个研究素数非零，或把它与已知非零混合高度的真实标记扩张连接。超收敛源本身非零、相对路径的存在、适用素数正密度均不单独完成任务。普通路线同时继续检查原测度在实际Igusa塔及有限CM分支投影下的条件零是否保持；任何尚未付清的真作用或共同相位都不得作为已证输入。

## 一、普通原导数已成为精确的通常有限性判据

对所有适用的充分大良好分裂研究素数 $p$，原 $\pi_{300}$ 完整旧标记给出的 $J_{w,p}$ 满足
$$
J_{w,p}\ne0\quad\Longleftrightarrow\quad
\#\Sha(C/\mathbf Q)[p^\infty]<\infty .
$$
这里是原 $\Omega$ 对应 $C=E_{225}$ 与 $E_{400}$ 的导数，不能换成旁通道、不同局部符号或删去旧角色后的矩。R1484已证明指定CM普通高度的 $b_{\mathfrak p}([\delta]P,Q)\ne0$，其中 $P,Q$ 为两个独立有理点，$\delta^2=-3$；因此反循环Mordell–Weil高度非退化。两one-sided Leopoldt条件、Perrin-Riou阶数公式和CM主猜想给出了上述反向蕴含。它仍没有证明 $J_{w,p}$ 在无穷多个研究素数非零。[R1484](results/R1484-the-nonzero-mixed-height-and-the-exact-ordinary-finiteness-criterion-for-e225.md)

同一个原Hamilton标量 $V_N$ 已能在每个这样的分裂素数读取该导数。若 $e$ 是固定旧紧商的指数，$Y$ 为深度后移，$\alpha,\beta=p/\alpha$ 为原普通根，$D_p(Y)=1-s_pY+Y^2$，则
$$
\lim_{m\to\infty}\alpha^{-m}(1-\beta Y)(1-Y^e)D_p(Y)
          \log_p V_{p^mM}
 =24c(M)(1-\alpha^{-e})(1-\alpha^{-2})J_{w,p}.
$$
所有显示的响应因子均非零。再用 $Q_p(Y)=1-a_pY+Y^2$ 可得到真正principal unit；其深 $m\ge e+5$ 的 $m-e-4$ 界在纯塔上恰等价于 $J_{w,p}=0$。非全旧射线的浅层非unit项是有限旧周期，已由 $1-Y^e$ 实际消去；不能据此宣称所有 $p$-prime-to 指数的原系数都整。[R1483](results/R1483-the-original-hamilton-scalar-detects-the-ordinary-logarithm-at-every-good-split-prime.md)

## 二、两个真实CM族与固定几何类：尚须非零专化

原对数现有完整模形式表达。对所有旧左移表 $W_j$ 保留固定周期 $e$，用中心化测试 $L(z)=2\log_pz-\log_p(-2)$；两个实际输入列的递推给
$$
(1-Y^e)C_m=(1+Y^e)D_m(0)
                   +2\sum_{i=1}^{e-1}Y^iD_m(-i).
$$
每个 $\mathcal D_j$ 是固定旧分层、两unary CM族的双 $[p]$ 删除及同总权导数的有限组合，含质量项 $-\log_p(-2)$。令
$$
\mathcal K=(U_p^e+1)\mathcal D_0+
                   2\sum_{i=1}^{e-1}U_p^{e-i}\mathcal D_{-i}.
$$
真正超收敛与普通投影计算给
$$
(U_p-\beta)e_{\rm ord}\mathcal K
 =48\alpha^{e+1}(1-\alpha^{-e})J_{w,p}f_\alpha^{(30)}.
$$
没有使用两个权一Frobenius根之差的逆；全旧射线的重根也已处理。个别 $\mathcal D_j$ 的额外通道仍保留，由整个组合给原投影。[R1487](results/R1487-the-ordinary-hamilton-logarithm-in-two-cm-families-and-a-geometric-class-on-a-fixed-ray.md)

独立于未知 $J_{w,p}$，实际旧表中已选出一对固定非零全局有限角色 $\chi,\psi$，两unary均为cuspidal，且
$$
\chi\psi^c=\Omega^{-1},\qquad
\Lambda=\chi\psi,\qquad
L(\varphi_{300}\Lambda,1)L(\varphi_{300}\Lambda^c,1)\ne0 .
$$
连同 $E_{400}$，这是三个真实非零伴随中心值。该非零旧傅里叶行来自独立 $\mu_6^2$ 平均和三处边外Hurwitz单位，并保留 $\delta$ 的全局uniformizer角色，不能只用一个形式局部字符替代。

取 Castella 的三个CM角色 $(\lambda_0,\lambda_1,\lambda_2)=(\varphi_{300},\chi,\psi^c)$，目标正是第二个指定 $W_1$ 分量 $E_{225}$。至少密度 $2/9$ 的有理素数使两个权一形式的Frobenius根模 $p$ 各自相异；此密度只计算比较定理的适用素数。对每个这样的素数，已得到实际专化类 $\kappa_p$，并且
$$
\kappa_p\ne0\quad\Longleftrightarrow\quad J_{w,p}\ne0
       \quad\Longleftrightarrow\quad
       \#\Sha(C/\mathbf Q)[p^\infty]<\infty .
$$
母类的两变量非扭性不排除该指定专化为零。当前任务是证明无穷多个研究素数的这一专化非零，或找到一条实际计算其比例因子的互反公式；已知定理中额外假设Selmer维二或Sha有限的条款不能用于完成此任务。

混合高度提供一个精确比较对象。设 $H_p(P,Q)=b^-_{\mathfrak p}([\delta]P,Q)$，在有理Mordell–Weil平面上是非退化交错型。固定微分后，
$$
e_p=\frac{\log_E(P)Q-\log_E(Q)P}{H_p(P,Q)}
$$
与基的选择无关，并满足 $\operatorname{loc}_p(e_p)=0$、$H_p(R,e_p)=\log_E(R)$。需要实际证明 $\kappa_p=t_pe_p$ 中的 $t_p$ 非零；仅把非零 $e_p$ 构造出来仍未计算 $t_p$。已经检查的高阶Perrin-Riou/Bockstein公式若预设通常Selmer等于Mordell–Weil，或只在更高派生Selmer层上给等式，不能把已知 $P,Q$ 代入消除这个缺口。当前还在检查权一V4形式的第二虚二次CM结构与真正双边旧算子；须保持其真实ordinary或critical-slope分支及原局部投影。

## 三、惯素的原除点范数与正权系数

对原 $C$，以 $g=-x/y$ 和 $X=\delta x,Y=\delta y$ 构造
$$
\mathcal R_N(P)=\prod_{q\in\mathcal P(N)}
             \left(\frac{g([X]P)}{g([Y]P)}\right)^{W(q)} .
$$
其原点刚性化值恰是原 $V_N$，完整Robert常数和全部24生成元均已消清。在坐标对研究除点可逆时有真正除点范数关系。系数使用所有整壳的harmonic theta，恢复primitive时必须保留 $d^k$ 的content权。[R1485](results/R1485-division-norms-on-e225-and-the-native-positive-weight-hamilton-coefficient.md)

若 $p$ 惯性，$k=p^2-1$，真积分Lubin–Tate坐标与除点trace给
$$
\frac1p U_p^2\Theta_{p^2-1}
       \equiv-\frac{12}{\delta}A_p f_{300}^{(30p)}\pmod p.
$$
这里是同一个原native $A_p$；更深壳和 $p^3$ 壳的消失也已证明。正权theta来源、分母 $pb_k\equiv1\bmod p$ 和各个高权非零不自动证明这个指定投影非零。可以继续寻找一个保持原权二投影、并在无穷研究素上确实非零的模 $p$ 结构；不能删去 $U_p^2/p$ 或把不同权的矩混同。

## 四、固定原标量、环类与有限赋值

R1475在全旧深射线给
$$
D_{H,\ell}^{\,2}/n_\ell\equiv C_{H,p}b_\ell^2 .
$$
通常主部无限则 $C_{H,p}=0$，有限则其估值等于通常Sha阶的估值；$b_\ell$可取单位，且 $3C_{H,p}$为平方。$k\ge3h$时正号二阶充分门已由6改为4。须证明无穷研究素的原 $C_{H,p}$ 非零，而非辅助 $\ell$ 无穷。[R1475](results/R1475-the-original-hamilton-residue-divided-by-the-point-count-and-its-mordell-weil-calibration.md)

R1476–R1478已把primitive系数理想、整数二次序导子、proper fractional ideal及原p环类阶数严格对齐，并保留绝对Frobenius与unpowered标量。R1480证明全旧split射线上每个 $V_N$ 均为unit，且所有混合塔 $V_{n\ell^d}/V_n^2$ 仍给同一个native残余；有限差没有产生第二独立原首数位。R1481把同一个原Hamilton标量同时接到惯素 $A_p$ 与全旧split $J_{w,p}$。[R1480](results/R1480-all-depth-mixed-hamilton-residues-and-the-full-ray-coordinate-involution.md) · [R1481](results/R1481-the-original-scalar-hamilton-product-at-both-reduction-types.md)

这些结果把环类、Frobenius整性、除点配对和通常主部统一到原标量，但各个等价形式的非零仍是同一任务。原固定dilog的自然边界、私素分母和无穷线性独立系数已经登记；自然边界不推出无穷研究素的Frobenius整性失败。非全旧split处分母及全局半径损失不能因射线密度小而略去。完整公式仍见本页前档及GAPS。

## 五、固定旧表示中的已知非零输入与消尾任务

此段使用的是 $\pi_{1296}=\pi_{-48}$，其中原225配对的旁曲线是 $E_{2500}$；不要与上面 $\pi_{300}$ 的225/400配对互换旧表。

R1479的真实 $M_1(e_0)=-M_{-1}(e'_0)\ne0$ 已由完整tame分支、两Gauss因子、CST、Katz及BDP付清。Norm5的深偶幂给非零除幂极限，迫真五处环频率无界。R1482的norm10真实分量只有四对：225/2500、28125/20、22500/25、180/3125。所有质量、$j$ 号和正反相位已计算；三个rank-zero分量的 $J/M$ 不能逐个删除。它又给经过原225线的真二进无界频率，但尚未把深二进尾投回固定有限原通道。[R1479](results/R1479-a-nonzero-physical-first-moment-and-unbounded-quinary-logarithmic-frequencies.md) · [R1482](results/R1482-four-native-norm-ten-components-and-a-dyadic-deformation-through-e225.md)

R1486已求整个三处单位固定平面。完整trivial toric线在原研究树连同parents及所有有限character均为零；这条零线不是一个可供平移的已知非零源。两个真正非零mass输入是：
- 深二进 $\chi_{-2}\circ N$ 的自对 $(E_6,E_6)$，质量 $-3(1-\alpha^{-1})^2$；
- 第一五进 $\chi_5\circ N$ 的自对 $(E_{-6000},E_{-6000})$，质量 $2\delta(1-\alpha^{-1})^2$。

它们的native $J$ 因真实 $j$ 正号均为零。全部norm2/6最短移到原225时三处 $\delta$ 号不合；深二进源不能靠单一移位放入第一层。这些结论没有排除有明确权重的多重全移位和有限消尾。[R1486](results/R1486-two-nonzero-diagonal-masses-and-the-complete-trivial-ordinary-line.md)

目前要构造实际双边操作，使非零输入落回原通常有限性通道或固定有限的可用曲线族，并付清所有非compact辅助旧层。只把old tuple暂时塞进紧集、只挑一个coset代表、只证明局部空间维数小，都没有给出这种操作。

一个已经发现的具体约束是：在研究处 $H_r=T_p^0K(p^r)$ 的单一轨上，$p^{6r}$ 近对角精度不能自动传播原零值到已知 $M_1$ 源。后者的某个有限character读数非零，而原225由于真实 $\mu_6$ 类型不同，该读数在整条 $H_r$ 算术轨上为零；正mass源另被单位质量区别。当前在改用同 $\mu_6$ 的真轴差及全部Teich投影，检查更强精度是否保留可控的实际旧层。有限character零集对齐不等于原点零阶对齐；若目标Mellin在原点有至少二阶零，而轴差只有一阶，单纯torus卷积不能完成比较。

## 六、其他未决入口和继续工作的边界

此前三曲线Casoratian、Gaussian原通常群、完整72/360度酉行、原有限wild层二次系数、真实除点端点、绝对二变量Frobenius，以及原两点Kummer方向的全部公式和适用范围，均在[完整前档](notes/2026-12-09-open-before-R1484-93f20194e93e.md)及其归档链保留。它们仍是未决入口，不因本次整理而撤回。

任何新的非零来源，都须经过完整的旧角色、真实研究处tame和parent、两轴或异常输入列、相关Euler因子以及整个通常Sha的比较。R1412的高精度界同时含阶乘和二项式赋值；R1433奇邻非零、R1438单秩一旁对及已知两点的非退化高度子块都没有排除额外通常Sha方向。辅助素数无穷、曲线随素数变化、有限many研究素及未计算非零因子的等价判据，均未达到本课题目标。

后续程序仍只在GitHub Actions运行。每条完整结论独立核对、登记并正常推送。HANDOFF保存实际拉取、两README差异检查、完整源的审阅和最新未决工作。
