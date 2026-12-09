# 原曲线通常主部的无穷素数问题

设 $D:y^2=x^3-648,\ D':y^2=x^3-200,\ C:y^2=x^3+225$。三条曲线的有理秩均为二。目标是证明一条固定曲线对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。只要在任意有限素数集之外都能找到一个 $p$，使这三条曲线至少一条通过以下任一充分检验，抽屉原理便给出目标。目前已证 $D$ 在 $5,7,11,13$ 处、$D'$ 在 $7,11,13$ 处满足通常有限性。无穷多个不同素数的命题仍开。[小素数证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

[截至R1447的完整原页](notes/2026-12-08-open-through-r1447-4eb6371501b5.md)逐字保存本次整理前的全部公式、已证输入和更早归档；原相对链接以课题根为基准。

## 原标量、同一环类与已证非零输入

R1475在全旧深射线把原Hamilton指数直接校准为 $D_{H,\ell}^2/n_\ell\equiv C_{H,p}b_\ell^2$；通常主部无限则 $C_{H,p}=0$，有限则其估值等于通常Sha阶的估值。$b_\ell$可取单位，且 $3C_{H,p}$为平方。须证明跨研究素的原 $C_{H,p}$非零。$k\ge3h$时正号二阶充分门已由6改为4。[原除点数指数](results/R1475-the-original-hamilton-residue-divided-by-the-point-count-and-its-mordell-weil-calibration.md)

R1476–1477把原primitive系数做成可逆分式环类：惯壳类阶读取原 $A_p$，混合壳同一类同时读取它与原辅助残余。两个局部主部分量是直积，不能仅凭同类强迫非零；多个raw混合指数的Kummer独立性也不能替代减项后的原指数。[系数环类](results/R1476-the-primitive-coefficient-lattice-and-the-order-of-its-native-ring-class.md) · [混合两端](results/R1477-two-true-marked-endpoints-and-one-ring-class-for-the-mixed-hamilton-shell.md)

R1479已证明固定 $\pi_{1296}$ 的真实一阶角矩 $M_1\ne0$，并沿范数5的同一有理变换得到无界五进对数频率。它在非平tame分支；当前用联合2/3/5标记变换接回原 $E_{225}$，保留其他分量，不能直接将该非零角矩当作原首导。[一阶角矩与完整频率](results/R1479-a-nonzero-physical-first-moment-and-unbounded-quinary-logarithmic-frequencies.md)

## 同一Hamilton序列的两类归约、导子与除点支撑

R1468保留两条轴的真实旧相位，给共同范数一端点积的 split 递推 $Z_m=S_m-s_pS_{m-1}+S_{m-2}=C_m-C_{m-2}$，其稳定极限为原 $24d\,c(M)(1-\alpha^{-2})J_w$；惯素上同一积仍读原 $A_p$。固定有理 dilog 的 Frobenius 差整性因此等价于相应原 moment 为零，适用于不完全分裂于所选 $KL$ 的全部充分大素数。R1469进一步以纯 toric 测度的平方公式及正号通常 Selmer 主猜想证明：对全部充分大 split $p$，$J_w\ne0$ 足以给 $E_{225}$ 的整个通常主部有限；全 primitive Gauss、相反 CM 型与参考 $E_{400}$ 均已支付。[双归约](results/R1468-one-rational-frobenius-test-for-the-original-hamilton-logarithms-at-both-reduction-types.md) · [普通算术比较](results/R1469-the-ordinary-hamilton-logarithm-and-the-whole-usual-primary-group-of-e225.md)

R1470在泛端点给整数内容 $3c_n^2$；R1478以积分值格精确保留帽根单位，区分球递推末系数 $p$ 与杀残余递推末系数1，已把 $c_n$ 改成原primitive分子本身的虚部系数gcd，无需取幂，几何次数为 $O(n^{1+\epsilon})$。[无需取幂的证明](results/R1478-the-unpowered-hamilton-numerator-and-the-two-hecke-recurrences.md)逐 $p$ 深整除与原 $A_p/J_w$ 零等价。代入 $d_n(3+Z^n+Z^{-n})$ 后，真正算术 Frobenius 同时为 $(Z,X)\mapsto(Z^p,X^p)$，不是固定参数的相对变换。其复单位圆统一收敛；相对 Euler 积的水平半径损失已证发散。R1471对同一实圆分域的低指标全窗还给真实分母高度的线性下界，并保两相邻 Frobenius 系数的共轭对齐。不能再以允许分母集合的小密度推损失小。[导子与绝对 Frobenius](results/R1470-quadratic-order-conductors-and-an-absolute-frobenius-test-for-the-original-logarithms.md) · [端点高度](results/R1471-real-cyclotomic-endpoint-heights-and-the-denominators-of-two-actual-frobenius-coefficients.md)

R1473将端点改为固定 $E_{225}[q^h]$ 的全 Galois primitive 除点。除一个固定有限例外集，可能分母仅在 split $r$ 且 $q^{2h}\mid\#E_{225}(\mathbf F_r)$；原惯/普通 moment 仍保留。此支撑用了本曲线的实际 CM Frobenius。完整 Hamilton 拉回是 principal divisor，其普通 Miller–Weil 互反恰为 $q^h$ 次幂，不能替换成两已知有理点的非平凡二阶配对。当前继续原导子/分母与这两个实际 Kummer 方向的比较；无穷研究素非零仍未证明。[除点端点](results/R1473-division-point-endpoints-and-the-original-hamilton-tests-for-e225.md)

## 原七、十三读数与指定的新格元素

R1467已付原三进根泛函、完整十四邻表及六邻补证。两对新有理曲线 $(73125,100\cdot13^5)$、$(-585000,-800\cdot13^5)$ 的四个中心值非零；第三对 $(-11250\cdot13^5,-650)$ 只知中心乘积为零。R1472以两处分离投影构成真实零中心、非零质量的 $G$，并给三态原对数 $(1,-1,0)\log_p(z_7)M(G)$。完整七轴组合消掉一个自由参考导数，留下 $3J_+-\delta\log_p(z_7)M_A/12$，但左端尚未由原坏条件迫零。十三奇角的四个 primitive12 中心乘积逐个非零，Hecke 域恰为 $\mathbf Q(\sqrt3)$，不能删除；完整旧格已真降为60维。[十四邻及补证](results/R1467-the-actual-ternary-root-functional-and-fourteen-marked-thirteen-masses.md) · [完整七、十三读数](results/R1472-a-zero-centered-original-distribution-and-the-complete-seven-thirteen-readings.md)

R1466的任意非零整 $\ell$-new Steinberg 见证不能自动读原 CM 导数。R1474已找出原 $\pi_{300}$ 指定的整新格类：在 $\Omega(\lambda)=\pm1$ 支，两曲线辅助 Frobenius 相同，Gram 小因子恰为 $n_\ell=\#E_{225}(\mathbf F_\ell)$；饱和 incidence 格给模 $p^{2h}$ 的 canonical harmonic 类，逐条原 star 边等于 $-\varepsilon F(u)$。完整二阶 trace 张量因此保到 $\min(k,2h)$，原 finite Waldspurger 保留两个 Euler 零，得到坏情形深度 $\lceil h/3\rceil$。当前继续这个指定类上的原读数，不能用别的 new 分量替代。[完整旧空间](results/R1466-the-full-split-oldspace-and-an-integral-steinberg-witness-in-the-private-valuation.md) · [原比较新格](results/R1474-the-original-hamilton-quadratic-symbol-on-the-integral-new-edge-lattice.md)

## 同一辅助素数的两个有限域指数

R1450及补证固定 $C=E_{225}$、参考 $R=E_{-1800}$ 和原四次旧行。对任一好有理素数 $q$ 分裂于 $K=\mathbf Q(\sqrt{-3})$，先计算 $n_q=\#C(\mathbf F_q)$，并使用完整非轴第一球上的原整数权。

若 $\chi_{-8}(q)=-1$，则 $F(u)=f(u)/i\in\mathcal O_K$，令
$$
W_q=\prod_{u\in\mathbf F_q^\times}u^{\operatorname{Tr}F(u)},\qquad
I_q=[\mathbf F_q^\times:\langle W_q\rangle].
$$
每个充分大惯素 $p\mid n_q$ 都满足
$$
v_p(n_q)>4v_p(I_q)\ \Longrightarrow\
\Sha(C/\mathbf Q)[p^\infty]\text{ 有限}.
$$
不再需要 $p$ 在模 $q$ 下为指定幂。反对角射线商的研究素自动全裂；完整双变量可先在未分歧局部扩张中定义，积分对数不损扩张次数。这里 $h=v_p(n_q)/2$、$k=v_p(q-1)\ge h$，使用真实全阶 $p^k$ 的导出算子。

若 $\chi_{-8}(q)=+1$，则 $f(u)\in\mathcal O_K$，改用
$$
W_q^{(2)}=\sum_u\operatorname{Tr}f(u)(u\otimes u)
\in(\mathbf F_q^\times)^{\otimes_{\mathbf Z}2},\qquad
I_q^{(2)}=[(\mathbf F_q^\times)^{\otimes2}:\langle W_q^{(2)}\rangle].
$$
相应充分条件是 $v_p(n_q)>6v_p(I_q^{(2)})$。此处参考亦有两个 Euler 零；平方到四次的交叉项不能删去，完整三式给二阶指数的 $h/3$ 下界。两个指数均在选定研究素之前确定，并在其奇主部上与标记缩放、反转相容。

当前具体未证命题：上述负号商 $n_q/\gcd(n_q,I_q^4)$ 或正号商 $n_q/\gcd(n_q,(I_q^{(2)})^6)$，是否有无限多个不同的惯素因子。辅助素可容性、行本身非零、有限群中某个别的 Fourier 分量非零，均没有证明该命题。[完整证明与两号补证](results/R1450-a-finite-split-prime-symbol-for-the-usual-primary-group-of-the-curve-with-coefficient-225.md)

## 原分裂符号的固定标量与双惯辅助素数

R1452在R1450的原强射线辅助素上，把同一个 $W_q$ 的指数与两已知有理点 $P=(-6,3),Q=(6,21)$ 的水平 Weil 配对比较。每个充分大惯研究素 $p$ 有固定 $C_p\in\mathbf Z_p$（一个平方）与固定精度损失 $b(p)$，使全部深度上的原指数 $d_q$、配对指数 $b_q$ 满足
$
d_q^2\equiv C_p b_q^2\pmod{p^{h-b(p)}}.
$
在每个深度，$b_q$ 为单位的原可容辅助素具有正密度。整个通常主部无限时 $C_p=0$；有限时 $v_p(C_p)=v_p\#\Sha(E_{225}/\mathbf Q)[p^\infty]$。证明使用实际 Robert 类的第一 Fitting 理想等式，及同一全射线导出的全局 Tate 配对；没有把已知两点的独立性当成通常 Selmer 秩的上界。当前仍须证明无穷多个研究素数上 $C_p\ne0$。[完整水平配对](results/R1452-the-horizontal-weil-pairing-and-the-order-of-the-original-split-prime-symbol.md)

R1453另取两个不同的好惯辅助素数 $q,r$，用同一原四次表的完整两个第一球，定义
$
\mathcal C_{q,r}=
(\mathbf F_{q^2}^{\times}/\mathbf F_q^\times)
\otimes_{\mathbf Z}
(\mathbf F_{r^2}^{\times}/\mathbf F_r^\times),\qquad
W_{q,r}=\sum_{u,v}b(u,v)(u\otimes v).
$
这里 $b$ 是依 $\chi_{-8}(qr)$ 选择的原实迹或除以 $\delta$ 的虚迹整数权；两边际逐点为零。令 $d=\gcd(q+1,r+1)$、$I_{q,r}=[\mathcal C_{q,r}:\langle W_{q,r}\rangle]$，则每个充分大惯素因子
$
p\mid d/\gcd(d,I_{q,r}^2)
$
都给 $E_{225}$ 的整个通常 $p$ 主部有限。全部 $p$ 射线组、两个未平均环面因子 $qr$、单轴根号及积分互反均已保留。无穷辅助素对的可容性已证，尚须证明这些整数商具有无限多个不同的惯素因子。[完整双惯符号](results/R1453-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-fixed-rank-two-curve.md)

R1455进一步给两张固定有理对角表 $f_{EE},f_{RR}$，同处 $B_{3,\infty}$。两个不同残域中的实际 $\delta$-Weil 配对构成 $B_{q,r}$，其坐标为固定单位乘 $\operatorname{N}\det(w_q,w_r)$，没有把两地挠点强行识别。每个研究惯素及任意深度，都能正密度选 $q$ 再选 $r$，使这个已知两点张量和 $RR$ 原混合符号同时为单位。完整对角比较保留 $RR$ 的平凡角色修正；有限通常主部时 $EE$ 混合指数的估值恰为 $v_p\#\Sha(E_{225}/\mathbf Q)[p^\infty]$，原 $ER$ 指数为其一半，深度只须超过固定精度损失。尚缺原 $EE$ 或 $ER$ 混合符号在无穷研究素数上的非深消零；两个比较符号可取单位已经付清。[两原对角表与完整校准](results/R1455-two-rational-diagonal-tables-and-the-mordell-weil-calibration-of-the-original-mixed-symbol.md)

## 三条原对数测试的完整算术群和有限旧空间

R1449在同一真实二变量源 $H_X,H_S$ 上保留全部三进两图、27点投影、秩零中心常数及原矩阵 $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$。各原通常主部无限时，得到对完整余变量仍成立的条件对数恒等式。其分布协变已由R1451推进整个 $U_2(\mathcal O_K[1/p])$ 的固定旧同余群；没有用未经证明的生成元断言。

在固定普通射线 $\pi,\bar\pi\equiv1\bmod720$，完整测度给有限旧状态的树特征函数，特征值为 $\pi+\bar\pi$、单位根为 $\alpha=\bar\pi$。原始向量推至射影边界后，深度 $n$ 球的值恰为
$$
\eta_s(C_n)=\alpha^{-n}\bigl(f_s(v_n)-\alpha^{-1}f_s(v_{n-1})\bigr).
$$
同两张旧表、同两个标记轴的四个对数周期三角地读出 $E_{-648},E_{-200},E_{225}$ 的原首导。真正 $\operatorname{Sym}^k$ 系数和输出多项式也已保留；一个固定正的六倍权有非零顶点张量，却未证明上述指定原对数周期非零。

R1454进一步证明这些旧算子在所有研究射线素上是同一张固定表；全部好惯素与射线分裂素上的真实 Hecke 恒等式保留完整平移与变量代换。利用原 unit Mellin 积和已证的全部正六倍权非零，已证明存在一个固定旧态 $h$，使 $m_X=(W(h)H_X)(0)\ne0$。绝对轴对数的一个完整有限 Hecke 组合等于
$
(1-\alpha^{-1})m_X
\bigl(\lambda\log_p\lambda+\bar\lambda\log_p\bar\lambda\bigr)\ne0.
$
因此这一质量项的启动已经付清。尚需把左端所有旋转旧态、非轴项的绝对对数接回同一有限固定秩至少二曲线族的原坏条件；射影对数会消去此右端，轴向相减也未留下受控的原非零测试。不能把某个旧态质量或另一个周期非零替代指定首导。[固定表、完整Hecke关系与非零质量](results/R1454-one-fixed-ordinary-brandt-table-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md)

当前需证明：在任意有限研究素数集之外，至少一个原对数测试非零。[条件恒等式](results/R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md) · [完整算术群与有限旧模型](results/R1451-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-three-original-logarithmic-periods.md)

## 同一非零质量截面的两个中心与三张原始周期表

R1456使用固定 $P=\Omega/18$ 和真实 $E[6]$ 角色，得到同一个非零质量截面 $g$。若 $D$ 的通常主部无限，其 native 第一槽满足以 $G_{-8}(3\,\cdot)$ 为中心的完整条件；若 $D'$ 的通常主部无限，其 $B$ 输出满足以 $h_{-20000}(\delta\,\cdot)$ 为中心的另一完整条件。两个条件都保留全部余变量。它们的中心并未证明相等，native 角投影不能交换到输出去。第二槽操作也不能单独删除两个共角色分支中的一个；真实三进奇线与完整 Weyl 基已经确定。[两个中心与旧投影](results/R1456-two-centered-conditional-logarithms-of-one-nonzero-mass-three-division-translate.md)

R1457令 $T_-=s_0\boxtimes s_1$ 为真实 $E_{-8},E_{-20000}$ 对，$T_+=v_4\boxtimes v_{25}$ 为真实 $E_4,E_{25}$ 对；所有尺度、标记和固定常数均由原截面给出。写 $c=1-\alpha^{-1}$，$N(F)=J(F)/(ce(F))$，则
$
N(T_-)-N(T_+)-\frac{J(g)-J(B_*g)}{ce(g)}
=\frac{k_2e(v_{2500})}{e(g)}L(h_{-200}(\delta\,\cdot)).
$
左端非零足以给 $D'$ 的整个通常主部有限，但当前三个原坏条件仍允许它为零。两个参考对真正提升到同一个 $B_{5,\infty}$ 上的 $\pi_{-50}$ 与 $\pi_{10}$。固定其余旧标后三进相邻项给下表，曲线参数均指 $E_d$：
 
| 原参考对 | 高正列 | 高负列 |
|---|---|---|
| $(-8,-20000)$ | $(-648,-180000)$ | $(-72,-1620000)$ |
| $(4,25)$ | $(324,225)$ | $(36,2025)$ |

正列是秩二与已证秩零的组合，负列均为秩一与秩一。两组三进表示不同：$\pi_{-50}$ 的深度为二分之一，相邻项无原低分量；$\pi_{10}$ 深度为零，指定范数七移动精确保留 $+1/2$ 原低分量。将第一组移至正列会令全质量为零，所以不能清分母后再除掉该质量来保住第二组的半项。四变量交换在三、五处的完整共轭保持高列，并未证明原中心条件在全部好 Hecke 轨道上成立。继续工作的对象是原未归一化恒等式及所有真实旧分量。[三周期与完整三进邻项](results/R1457-three-original-projective-periods-and-the-two-complete-ternary-neighbours.md)


## 完整三进旁分支与新的原始反对称输入

R1458对上表两组负列证明了完整 ordinary trivial-tame 分布恒零：逐个非平凡纯 wild 角色的全球根号为负，primitive 球父项逐纤维消去，最后由有界性消去平凡角色。R1461进一步用 CM 范数自扭证明，固定其余全部旧标、仅在 $3$ 处作负范数类移动时，原分裂研究素整树上的值都为零，包含全部角、两端父项及所有测试核。正范数类和同时改变其他旧位的移动不适用此消零。[完整 wild 分布](results/R1458-vanishing-of-the-complete-ordinary-wild-distributions-in-the-two-rank-one-ternary-sectors.md) · [范数自扭与整个紧群首阶项](results/R1461-two-residual-ordinary-packets-and-the-full-compact-ternary-first-jet.md)

R1459只在第一输出槽移 $Q=\Omega/9$，保留原 $C$ 第二槽中心及 native $s_0$ 中心。真实两个选择都给非零的 $s_0\boxtimes E_{324}+\omega^2E_{-648}\boxtimes E_4$；输出为 $E_{-180000}\boxtimes E_{225}$ 与 $E_{-1800}\boxtimes E_{22500}$。不能以两个选择互减消掉第二项。两种原选择的残项各处于同一 $\pi_{-40}$、$\pi_{100}$ 的低高行，原正六倍权矩已证其转移比例非零；若 $D,D'$ 都坏，则 $\pi_{-40}$ 整个 $\mathrm{GL}_2(\mathbf Z_3)$ 旧紧轨的原单位环质量与首对数均零。四变量余项仍会因此遮住正高行非零质量。[第一槽的完整双项](results/R1459-the-first-output-selector-and-the-two-complete-native-and-output-ordinary-rows.md)

R1460完整计算 $B_{5,\infty}$ 的范数七壳。其两个非轴 Möbius 代换为
$
h_A(t)=(4t+1)/(5t-4),\quad h_B(t)=(t-2)/(-10t-1).
$
每个旧角色须配真实研究素 $\mu_6$ 角色，而且先复合 $h_i$ 再作角投影。此前命名曲线只占平凡角，另五角与两个原低线均不能删除；原十二角核微分独立尚未证明它们的积分非零。[保留全部角的 Hecke 式](results/R1460-the-complete-good-seven-relation-with-all-old-and-study-prime-angular-components.md)

R1462构造一个新的完整原始二元截面 $F$，在与 R1406 相同的实际 $B$ 和 $72/360$ 度框架下有
$
\Pi F=c_N(s_0\boxtimes r-r\boxtimes s_0),\qquad
\Pi B_*F=c_O b_0\boxtimes b,\qquad c_Nc_O\ne0,
$
其中 $s_0,r$ 分别属于秩零 $E_{-8},E_{-32}$，$b_0,b$ 分别属于原 $E_{-20000},E_{-200}$。两个截面同时旋转不变，故任一单槽平均已等于 $\Pi$。若 $D'$ 坏，$B_*F$ 的两槽都满足以 $m(b_0)$ 为中心且保留全部余变量的条件。原对数精确为
$
J(F)=2c_Nc\,e(s_0)e(r)(m(s_0)-m(r)),\qquad
J(B_*F)=-c_Oc\,e(b_0)L(b).
$
这是同一原始截面的两个坐标读法；未经平均的五进图必须完整保留，不能在施加 $B$ 前把 $F$ 换成 $\Pi F$。两曲线对同属 $\pi_{-2}$，五处两个非平立方角色各有局部投影范数 $1/5$。当前继续完整五处关系和实际研究素核；这个局部非零尚未证明右端原 $L(b)$ 在无穷研究素上非零。[完整原始截面与相位](results/R1462-an-alternating-rank-zero-input-and-one-original-rank-two-output.md)

## 范数十六与范数五的完整原比较

R1463在同一 $\pi_{750}$ 中已给范数十六的全部 $32\cdot3\cdot4=384$ 个旧项。直测试留65项（17个有理sextic对与48个二进高导项）；逆读必须保384个 $P_\xi[K\circ H]$。实际右环面字符对应共轭紧函数，已完成二、五处相位勘误：原反序系数是 $\omega/16$，目标参考仍是 $\omega^2/16$。R1460的两非实二进系数亦已校正，源页和正式页都保留明确勘误；不使用旧相位继续消项。[全算子](results/R1463-the-complete-norm-sixteen-operator-on-two-reference-periods.md)

R1464给出真实二进二维平面 $(a_2,b_2)$，在原三、五处不动的直测试上分别读取 $(22500,25)$ 与 $(-180000,-200)$，系数都为一。两个有理作用的实际矩阵为
$$
 R(h)=\frac12\begin{pmatrix}-1&-3\\-1&1\end{pmatrix},\qquad
 R(n)=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
两处以外的三、五局部向量必须同时搬动。范数自扭消掉偶导层的整棵原树，144项降为96项；这不删除剩余非平角。生成的真实群为 $D_{12}$，六个原质量核与六个原对数核组成其正则表示，有限群关系本身没有把质量转为原首导非零。[不变平面与完整群作用](results/R1464-two-original-rows-on-an-invariant-dyadic-plane-and-the-rational-dihedral-action.md)

R1465在原 $\pi_{-2}$ 的 $(E_{-8},E_{-32})$ 行，取 $q=1+2j$ 及 $H(t)=(t-2)/(2t+1)$，完整展开50个标记项；真实正规化子符号给
$$
 3\sqrt{10}\,I_{f_0}(L\circ H)
   =2J_{1,1}+\delta(J_{2,-5}+J_{2,-1}).
$$
右端第一项是原 $E_{-200}$ 行，后两项分别属于 $(E_{160},E_{25000})$ 与 $(E_{20000},E_{200})$，各质量严格非零而原对数尚未确定。原 $D'$ 坏时只知第一项为零。完整好五零和仍搬动二、三旧位，逆读也保留全部后复合角核；不能从局部非零或这两个参考质量直接结束横向问题。[五十项与三个原对数](results/R1465-the-fifty-norm-five-terms-and-three-original-projective-logarithms.md)

## 整同余投影后的所有新除子

R1448在预先指定的有限分裂素集及各旗深上，证明原整个旧空间与每条真标记旗正交。对每个直和项只改变一个素数的有限直和，整好 Hecke 代数含
$$
p^D e_0,\qquad
D=\max_{\ell}\{v_p(\ell-1)+v_p((\ell+1)^2-a_\ell^2)\}.
$$
此指数与旗深、直和项数无关；固定旧层的整 $R=T$、有限惯性与真实 inertia 理想支撑均已核清。空间不是所有新素同时变层的张量积。

尚需解决投影后的闭合：Hecke 多项式会引入原先未指定的 split 素及更深旗，原积分比较必须控制它们的全部估值。先取投影后再把其新支撑塞回最初固定集合，属于循环。selfdual toric 差旗的较尖局部指数和有限预设 Hecke 范围内的避近单位论证尚在核，不当作这一步已完成。[完整整同余证明](results/R1448-the-integral-congruence-index-at-finitely-many-marked-split-places.md)

## 当前全深乘积与指定原导数

R1439的固定原归一给
$$
\delta\log_p U_N\equiv-24(-p)^m c(N/p^{2m})A_p\pmod{p^{2m}},
\qquad p^{2m}\parallel N.
$$
在纯层，所有或无界深度的 $U_{p^{2m}}\equiv1\bmod p^{2m}$ 精确等价 $A_p=0$；若 $A_p\ne0$，充分深时估值恰为 $m+v_p(A_p)$。真实半乘积 $V_N$ 自身为平方，多坏素因子给原有整数整除式；混合层的 $c(M)=0$ 会使同余自动成立。[全深证明](results/R1439-global-norm-one-products-at-every-depth-of-the-original-hamilton-derivative.md)

R1441把同一值写为固定有理 $S_4$ 商的阶三分歧点值 $V_N=\mathcal R_N(\infty)$，双独立范数变量及第二分歧点的相对范数Euler式均已付清。R1442在任给有限组惯素精确偶深的进列上构造外层分裂素处估值 $18D_*\ne0$ 的原乘积；R1443更保证非零辅助Hecke因子，并可同时给任意多个私人除子。函数或有限乘积的非零仍须与原全深极限比较。[R1441](results/R1441-a-fixed-rational-hecke-source-and-finite-euler-factors-for-the-original-split-divisors.md) · [R1442](results/R1442-a-private-split-prime-in-the-original-product-on-every-prescribed-even-depth-progression.md) · [R1443](results/R1443-simultaneous-private-split-primes-with-a-nonzero-original-hecke-multiplier.md)

R1445已把分裂除子推进纯层：存在固定进列 $p\equiv b\bmod M$，其中 $b\equiv17\bmod24$，每个固定 $m\ge1$ 都对相对密度一的这些素数有 $\gg_m p^{2m}/\log^2p$ 个外层分裂素 $\ell\in(3p^{2m}/2,3p^{2m})$，在指定 $\lambda\mid\ell$ 处恰有 $v_\lambda V_{p^{2m}}=18d_0\ne0$，故 $\log D(V_{p^{2m}})\gg_m p^{2m}/\log p$。任意固定有限组深度可同时成立，辅助因子恰为 $c(1)=1$；这还没有控制固定 $p$ 的无界深度 $p$ 进赋值。[纯层完整证明](results/R1445-density-one-pure-prime-diagonals-with-many-original-split-divisors.md)

## 固定有理级数的原素数检验

R1444给固定有理双对数级数 $\Phi$，在每个充分大惯素 $p$，
$$
A_p=0\quad\Longleftrightarrow\quad
\Phi(z)-p^{-2}\Phi(z^p)\in\mathbf Z_p[[z]].
$$
任意有限的 $v_p(A_p)$ 均在纯深系数精确检出。补证构造固定Euler乘积 $F,G$，其惯素Taylor半径在 $A_p=0$ 时至少一；若 $\nu=v_p(A_p)<\infty$，则分别恰为
$$
R_p(F)=p^{-(2+1/(p-1))/p^{2(\nu+1)}},
\qquad
R_p(G)=p^{-(2+1/(p-1))/p^{\nu+1}}.
$$
$\Phi,F,G$ 的复单位圆自然边界均已证明。所有好分裂素处的原赋值有 $O_\epsilon(N^{2/3+\epsilon})$ 上界，保证 $F$ 的对数导数在单位盘解析；原私人素数进一步强迫 $\sum_{\ell\ {\rm split}}\log^+(1/R_\ell(F))=\infty$。因此不能略去分裂处真实损失。当前仍需证明无穷惯素处的原整性失败或有限赋值。[完整判据与Euler补证](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)

R1444第二补证进一步给 $\ell\nmid N$ 时的原分裂赋值平方根界；对压缩 $G$，保留惯部分的稀系数序列排除单位盘内任何亚纯零极，其半径低于一时不能作更大亚纯延拓。R1445纯第一层使分裂半径损失至 $Y$ 的累计至少 $\gg\sqrt Y/\log Y$，仍须另付惯素原导数的非零。[两标记线与压缩半径](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)

## 原积分的有限首变化阶

R1446在原 $E_{225}$ 四次模型给完整偶球的 $K$ 下降和真实 $j$ 共轭，所有角矩 $J_n\in\mathbf Z_p$，仅六的倍数可能非零。沿 $g(z)=1+z(9\delta+j(2-9\delta))$，完整积分 $M(g(z))-M_0$ 有精确首项 $a_*z^{6k_0}$，$a_*\ne0$；首阶至多 $(1/2+O(1/\log p))p^2$。这个有限阶估计控制变化，并未给 $M_0\ne0$。[完整下降、局部展开与矩界](results/R1446-finite-nonflatness-and-the-first-angular-degree-at-the-original-row.md)

## 单辅助素数的完整第一层积分

R1447已在同一个辅助分裂素数 $q$ 的第一球构造两个真实非轴标记和连续标记段，全部旧态及 $q-1$ 个单位方向保留。有理多项式 $P_H$ 对完整非主角色和精确消去前 $H$ 个六角项，归一结果逼近 $(1-c_q)M_0$，其中 $1-c_q$ 是研究素数处的单位。对 $v_pz=r$，余项估值至少 $6(H+1)r-\log_p(6(H+1))-v_pP_H(1)$，辅助素数满足 $p^{2r}\ll q\ll C^{H+1}p^{2084(r+1)}$。取 $H=\lfloor\sqrt r\rfloor$ 后，测试系数的对数高度为 $O_p(\log q)$；若原中心值为零，完整滤后周期的估值除以 $\log_pq$ 趋于无穷。需要的是这个指定完整周期本身的算术限制，系数高度不能替代周期高度。[完整单素数证明](results/R1447-the-full-first-sphere-filter-at-one-split-prime-for-the-original-integral.md)

## 保留完整原行的已证输入

R1432保留同一Hamilton原导数，R1433付清非零奇邻、六期表与交叉式，R1434–R1435给完整支撑和联合分布但未达到原消零尺度。R1436必须用已纠正的 $B_{3,\infty}$ 四次模型；旧Hamilton版本及全二维断言已撤回。R1437的全域Cauchy和指定proper换位限制、R1438的原奇矩及两期、R1440的完整倾斜轴和两端质量均不可删掉其适用条件。这些证明与准确相位全部保存在上方完整原页及各正式结果；它们仍允许原单积分为零。

R1422–R1429已付清旧投影、严格秩零参考、两个真实单对数各给原首导一半、奇邻非零增广及未平方周期的绝对归一。对 $n=t(p+1)$、$1\le t\le p-3$、$12\mid n$，原首位非零等价 $v_pH_{C_i}(n)=2$。仍须在任意有限素数集外使固定两条原首导至少一个具有有限赋值，再用抽屉原理得到固定曲线。[全固定输入](results/R1425-one-specified-genus-factor-for-both-physical-derivatives-and-four-certified-companion-values.md) · [两个半首导](results/R1426-the-same-sign-angular-family-and-the-two-half-derivatives-of-one-primitive-theta-pair.md) · [未平方归一](results/R1429-the-unsquared-relative-sign-and-no-cancellation-of-the-two-physical-periods.md)

## 更早原检验的完整保留

此前的普通原首导有限层检验、同一有理 theta 系数列、三曲线 Casoratian、完整72/360度行、Gaussian原通常群及固定权二环面表，全部公式与适用范围逐字保存在[截至R1447的完整原页](notes/2026-12-08-open-through-r1447-4eb6371501b5.md)，并沿该页链接追溯至正式证明。这些仍是可继续工作的入口；整理只缩短当前页，没有撤回其尚未解决的非零命题。

尤其R1412在惯性分支的高精度界同时含阶乘和二项式赋值，不能只保留其中一项。R1433奇邻非零、R1438单秩一旁对及R1348/R1278已知两点的可逆高度子块均未排除额外通常 Sha 方向。研究素数无穷、固定曲线不变和整个通常主部有限三项须同时成立。

后续新源只有在完整局部归一、旧角色、全字符组和独立审阅完成后才进入正式结果；数值程序仍只在 GitHub Actions 执行。HANDOFF记录最新实际拉取、规则差异和各源的审阅状态。
