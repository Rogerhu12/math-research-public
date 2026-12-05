# 通常主群的剩余命题

## 完成标准

令 $r_{d,p}=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$，$d=137,219$。主群余有限生成，故 $r_{d,p}=0$ 等价于该整个主部有限。第一终点为：对每个有限素集 $S$，存在 $p\notin S$ 和一个原 $d$ 使 $r_{d,p}=0$。随后仍须对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并给有限例外的主部有限。**两终点都未证明。**

## 当前直接入口：完整算术进程上的原绝对类

固定 $A_0=137\cdot219$，$\eta_1=(137/\cdot)$，$\eta_2=(-219/\cdot)$。给含固定例外的有限 $S$，令 $m_S=4\prod_{r\in S,\ r\ {\rm odd}}r$。对任何充分大素数 $q\equiv-1\pmod{m_S}$，$n=(q-1)/2$ 是奇数且无 $S$ 中素因子。在 $\mathbf F_q^\times/\{\pm1\}$ 选生成元，写 $\operatorname{ind}_q$ 为指标。由本会 R5 补足反向后，与主目标等价而仍未证明的命题是每个 $S$ 至少有一个这样的 $q$ 满足
$$
C_q=\sum_{a\in(\mathbf Z/A_0q)^\times}
(\eta_1(a)+\eta_2(a))\binom{\operatorname{ind}_q(a)}2
\{\infty,a/(A_0q)\}\ne0
\quad\text{于 }H_1(X_0(32)(\mathbf C),\mathbf Z/n).
$$

[#86 R1](../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md)，提交e1b840d4ecba5f2f75e19a84fb725579849d92bb，使用私库 R88 (1.1) 的通常总余秩版弱消失。因此原类任意奇 $p^j$ 非零分量都推出至少一条原曲线的通常主部有限，研究 $p$ 可以普通或惰性，深度任意。进程本身有正的相对素数密度；**未证的是进程内原类非零**。

若该分量阶为 $p^e$，$e>0$ 即可作有限性证书。$e=j$ 的单位首位还给至少一条原主部为零。普通分支的旧 [R37](../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md) 与超奇异分支的 [#85 R3](../Astra-ShaPair-053b0974-20261205/results/R3-supersingular-ground-fitting.md)（36170b48bf1928e4fe7c303feedc6eccf49babcb）给 $v_p\#\Sha\le j-e$，均为原 usual 群、固定例外外。旧 [R39](../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) 的普通素因子筛族仍可用，但已不必把非零限制在该更细的族。

## 全模数的等价失败信息与可用混合项

已读私库 R88 的原文，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0：对两原曲线、所有奇 $p$ 和所有模数 $M$，
$$
\theta_{E_d,M}\in I^{\,2+r_{d,p}}.
$$
故任意原奇 $p$ 群商中任何非零二次方向，包括多辅助的混合方向，已足以证明原主部有限。若对某 $p$ 两原主部均无限，则所有模数的两原二次层均为零。这强于仅单辅助轴消失，却尚没有推出复 $L''$ 消失的已证比较。理性化有限群环会使正增广分次消失，不能用有理导数的直觉填补这一步。

## 本会 R1–R5 缩小了什么

R1 支付全深恢复，R2 在每个固定 $(p,a)$ 的实际最小范数族上支付所有相对相位；仍须实际校准迹
$$
-2\sum_{k=1}^a\operatorname{Tr}H_d(w_k)
$$
对至少一个 $d$ 在 $S$ 外研究 $p$ 的模 $p^a$ 中非零。所有非平凡扭值非零、同域原点群不增长、辅助 trace 因子 $\Sha$ 有限均不迫原迹非零。

[R3](results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md) 对充分大固定普通 $p$ 证明：原通常主部有限，当且仅当某个允许的真惰 $q$ 的原全深二次分量非零；若有限，可在任意深度 $j>v_p\#\Sha$ 上达到恰好该估值。因此普通研究素数中的成功集合，恰为所有真 $C_q$ 相应符号分量的阶的普通素支撑（除固定例外）。这补足原准则的固定素数反向，**不控制该素支撑是否无限**。一个成功 $p$ 已给无界的 $p$ 幂阶，故仅证总阶增长不够。

#85 R1 已给全部奇研究素数的原 radical/unit 类与主部为零的双向识别。本会不重做该结论。各固定 $(p,a)$ Chebotarev 族是否满足其他辅助筛条件，仍须逐项支付，不能因两族各自正密度就取交。

[R4](results/R4-simultaneous-original-witnesses-at-different-study-primes.md) 还把任意有限组已成功的普通研究素数同步到**同一个**真 $C_q$，每个素数的指数可独立指定任意大，并保留其他有限素数排除及完整旧地方分裂。因此“普通成功素数无限”恰等价于这些单个原类的阶的**不同普通素因子个数无界**，不再仅是所有类的素支撑之并无限。无界性尚未证。

[R5](results/R5-all-odd-study-primes-and-optimal-original-classes.md) 现将此反向及同步推广到除固定有限集合外的所有奇研究素数，含超奇异。因此本题第一目标**等价于**
$\sup_{q\ {\rm good},\ q\equiv3\pmod4}\omega(\operatorname{ord}C_q)=\infty,$
其中 $\omega$ 只计不同素因子，零类阶约定为1。反向不是假设多个正密度族自动相交，而由 R4 的同一实际 Frobenius 构造支付。每条完整排除进程内存在非零原类也成为等价条件；尚无其中任何一个无条件非零下界。

[#86 R2](../Astra-ShaPair-c9c9d1e4-20261205/results/R2-fractional-order-moment-for-the-original-cycle.md) 另给平均入口：若成功研究素数只有有限个，则对任何固定 $0<\alpha<1$，$\sum_{q\le X}(\operatorname{ord}C_q)^\alpha=O(X/\log X)$，并有同样的平均对数上界。因此任一对应无界归一均值下界足够。真实原类的下界仍未取得；一阶矩或仅总阶无界均不能替代。该证明已阅读全文，有限素支撑的 Brun–Titchmarsh 分段估计正确。

[R6](results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md) 加强了分数矩路线的输出。对原主部为零素集 $Z$，若其 limsup 计数指数 $\delta_Z<1-\alpha$，则上述 $\alpha$ 矩甚至有一个显式收敛 Euler 乘积作为有限上界。因此真实矩无界会给 $\delta_Z\ge1-\alpha$，至少一条固定曲线亦然。有限但非零主部的交错配对迫其阶至少 $p^2$，使该素数在 $h_q$ 中比 $n_q$ 少至少两层；证明不假设整个 $\Sha$ 有限。这个更强的输出不产生所缺的实际下界，也不把矩发散说成主目标的必要条件。

## 仍保留的其他接口与外部范围

旧83a984dc的参考整基与两原行群环等式已支付参考归一化；371d49f5的两原广义 Kato 类、真实 Brandt 权读数和窄宽相消亦已固定。所缺均是对无穷研究素数的原非零，而非自由选择一个替代读数。Kriz–Nordentoft 的固定 $p$ 水平传播需要非零种子。私库首项课题当前仍假设整个 $\Sha$ 有限，不能倒用以证明本题。最新私库 E34 原有号坐标比较并未证明137/219的二阶非零。

当前研究继续寻找使用两个具体旧标记与秩恰二的全局机制。通用 Manin/Hecke 关系与模符号自身非零不足以单独控制二次层。固定连接的 $p$ 曲率若要使用，必须构造并证明原位二次读数与完整全局检测的实际比较；两个点处的局部零不等于整个曲率零。

[#85 R4](../Astra-ShaPair-053b0974-20261205/results/R4-real-simultaneous-tame-regulators.md) 已提供实际 MW tame 高度的非退化正密度族，并可与完整残余障碍矩阵同 q。若 usual Selmer 自由秩为 $2+u$，完美矩阵在原 MW 块抽出 $(g-1)^2$ 与一个单位后，补块增广仍有 $u$ 个自由方向；$u>0$ 时二阶余因子的增广为零。故该真实高度输入仍须排除 $T_p\Sha$，不能只把两行 MW 块的秩当整个 Selmer 余秩。

[R7](results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md) 在全惰辅助进程上算出原单位事件的精确概率。若 $k_p$ 是两条原曲线中零通常主部的条数，则相对密度为 $1-p^{-k_p}$；固定深度和有限多个研究素数的同 q 事件也独立。这支付了原先最小范数族上的额外旧地方分裂限制，全部使用 actual finite-flat Kummer 条件。但 $k_p$ 仍为原未知算术量：若 $k_p=0$，单位事件对每个 $q$ 都不发生。不能用这一概率式本身推 $k_p>0$ 无穷，也不把单位测验代替 R5 的非单位有限性见证。

## 真 CM 范数及其移动素支撑

#86 R7/R8 将原分裂辅助路线化为固定Gaussian CM点上随$Q$变化的完整Hecke/Borcherds值；R10可消去任给固定$S$的单位，R11给无未知号的整数乘积。本会直接复用R11，不重复登记同一重排。

[R8](results/R8-prime-support-of-the-actual-gaussian-cm-norm.md) 证明实际特征零有理$V_Q$的支撑限制：固定坏素外，非零赋值来自与$1728$相交的判别式$|D|\ll Q^2$；分裂$\ell$只能由$D=-4\ell^{2a}$贡献，因而$\ell\ll Q$，其余$\ell\ll Q^2$。证明保留实际标记，并以本原Serre–Tate提升环排除新竖分量。[R9](results/R9-signed-split-prime-valuations-of-the-actual-cm-norm.md)现算出好分裂素数的有符号赋值，为真特征零标记非对角虚部按实际重数的乘积；[R10](results/R10-signed-inert-prime-valuations-of-the-actual-cm-norm.md)又补惰素数的Gross实际提升长度和既有CM标记的一阶积分尺度。现在所有好素数的有符号赋值均由有限实际标记公式给出，但R4修正系数未数值化，完整原行非相消仍未证明。它不蕴含这些$Q$处的$p$次幂剩余非平凡。R11的较小有理代表只有剩余域意义，不能与实际$V_Q$逐素赋值相等。

[R11](results/R11-fixed-curve-cm-norms-with-exact-moving-denominators.md)构造同一Gaussian点上的固定真实曲线$C_L$，证明两个实际范数的精确方向商，并将#86 R12/R14的移动分母转成真$V_{Q,L}$的$v_P=-2m[F:\mathbf Q]$；原$V_{Q,0}$在同批$P$处反而为单位。因此现已得到真实特征零值的高度与固定域Kummer独立。它仍容许每个值在自己的$Q$处原乘积完全相消。选择另一个素数$R$检测这些Kummer类，还必须证明与原$QR$模数的二次混合坐标的实际比较；原有单素Hecke投影会丢掉该混合坐标，不能直接倒用。

[R12](results/R12-off-diagonal-kummer-readings-of-two-actual-cm-norms.md)给出实际排除：两个固定曲线范数在自己的$Q$处有相同剩余，但其商在新$P$处分歧，故每个兼容有理阿贝尔$R$进程中外部Kummer读数以相对密度$1-1/p$不同。任何给两方向同一非零标量及只依共同对角数据的平移之原混合坐标身份均不成立。R31的反圆分两轴$(\nu,\nu^{-1})$与有理Dirichlet的$(\nu,\nu)$是不同局部型；这并不排除另有实际导数比较或方向敏感修正。

R13将#85 R7的已登记反例扩展到固定真实CM范数及任意有限多行：外部读数可以任意指定，原两色混合坐标仍全零。因此无修正外部Kummer证书不足。继续真正原对象：#52 R28的$W_p$在双失败时$v_p(W_p)\ge4$；所缺为无限多个惰$p$的$v_p(W_p)\le3$，既有非零与取消上界不构成此估值下界的反面。

R14把原$W_p$的模$p^4$值写成四个固定特征零germ的$t^p,t^{2p+1}$系数行列式，原向量与通常群不变。唯一负阶项与完整主极点均已计算；第一列旧R3直接用。缺口仍是该实际行列式在无穷惰$p$上不被$p^4$整除，没有因固定germ而自动取得横向独立。

R15把两原有限测试向量的全部local Gauss因素与固定尖点频率精确分离，原$W_p$及首位皆未换对象。二者的剩余完整卷积仍可能同时为零；本步没有缩短跨研究$p$的唯一非消失量词，只去除了此前未显式分离的真实局部权。

## R16后的精确剩余

全局整δ、K以及经典化已完成，原D=(κ⁴/4)k(x₀)；行列式与原W乘一个p单位精确相等。没有把任意Hecke平移或另一超奇异点的非零换成原点非零，也没有假设E=0分裂被所有isogeny保持。须控制这两个真正模形式在原Gaussian点的共同消失，或原W的跨p低赋值。

## R17的真实求和入口

已消去单个非零Fourier输入额外p整除的可能；这些输入的零集也由固定局部支撑及Gaussian惰素奇指数精确决定。缺口是固定separator与真正两个主部的完整卷积、继而原行列式的共同赋值。原第二列的d_p剪切可能含p分母，模p也不可丢；改过的向量只按中央系数等式使用，不自带原四阶接触或通常Selmer解释。

## R18的范围

真实jp卷积并非全零、两原颜色的两列各自独立，均对每个充分大惰p成立。这仍不控制指定分离函数的整条加权和：四维空间可以落在该一个泛函的核中。原O的四阶接触不能移至所有CMmark，也不能无条件移至R17修改向量。

## R19的指定轨道

原判据恰为Cartier第二像在O的简单极留数。R18的高阶极部完全可被此泛函杀掉。已给真正2/5挠点函数u及定向对合ι，以同一固定Artin代数中的迹表示该留数；这是原读数的恒等式。乘法函数resη₂仍随p变，不能把它遗漏并声称已得到固定Galois表示的Frobenius迹。原通常群无限量词仍未关闭。

## R20的实际末项条件

原两输入在每个真采样类已独立，D=0还精确给各自有理primitive vR，R的指数为2a+1+8k、k<m，最后条件q_m=20(p−4)r_{m−1}。所有低递推分母都是单位，两个∞极阶≤p−4。固定heads的unit二minor不排除真实tails恰好抵消；尚需原完整末式的跨p失败，而非额外坐标。

## R21的固定平面源

两行原germ现来自同一固定L(t,z)与独立A_d(t,z)的第p迹矩，模$(p,t^{3p})$精度与完整Q₂均付清；抽取的多项式微分Cartier-exact。所缺仍是乘上原移动Q₂后的指定留数或完整W的非消失。固定源、独立分子均没有把该量词删去；后续必须保足模p⁴精度。

## R22的阈值精度

固定多项式Vandermonde矩和同一固定平面源现可保真重建原W modp^h，对每个固定h成立。h=4足够双失败的p⁴阈值；负一阶偶周期、完整unit inverse和两列误差均已支付。这关闭“固定源能否保持足够精度”的实现问题，没有关闭最终组合的跨p非消失。

## R23的投影范围

新输入是实际固定向量的全部固定角Hecke相关及指定p商的统一谱质量上界；它证明了为什么完整角能量的正下界不能原样投到该商。全packet四差primitive范数必须增长，但原usual双失败只给商的增广深度，不给有界primitive。Gaussian分裂Q与R6惰q也须保留区别。原跨p非零缺口没有缩短。


## R24 audit: complete centered ordinary witness

**Proved:** the actual center is O(p^(-1/4)) at every complex embedding; S₂,S₃≍√p and C_d≍p for each original d, all large ordinary p. The exact μ_((p−1)/4) Kummer action gives degree ≥(p−1)/12. Under actual usual-primary infinitude, the original branch's order-four Mellin vanishing forces S₂∈π² and S₃∈π, and every Kummer translate of C_d is in π² at that same place.

**Still missing:** infinitely many original matched valuations below the failure threshold. Neither a nonzero short representative nor the archimedean bounds nor the Kummer orbit norm supplies this: the remaining cyclotomic/abelian field grows, and the genuine branch conditions at the other character embeddings have not been identified. New #85 R18 supplies the actual first toric moment m₁(H_Q), not its infinitude of nonzero values.


## R25 audit: original first digit versus an arbitrary elliptic polynomial

The new equality uses the exact R36 normalization, all nonzero modes, the vanishing of the original signed zero mode, and the full B₂ endpoint. In the algebraic w=−x/y parameter, v has negative part −α⁻¹w^(−p)+w^(−1); this pth-power pole is never moved to an invalid additive logarithm coordinate. For the L coefficients, differentiation first removes that pole, and only an integral jet of order <p is then used. The precise pole of K_p is 3p−2, with leading coefficient −α⁻¹; this proves its global nonzero status but not either original signed value. An infinite supply of those values outside zero remains missing.


## R26 audit: genuine integral tests versus moved logarithmic poles

**New positive range:** for the fixed R18 weight-two Π, all Q-local evaluating-lattice vectors are integrally generated by spherical translates at all levels, including scalar residual parameters. In the p≠Q, Q≡1 modp setting, the finite sphere modules split into pairwise distinct simple layers; a killed layer would force norm-only reduction by strong approximation, excluded outside a fixed finite prime set. The original periods have zero augmentation for every vector by the actual vanishing central L-value. Their full ideal is exactly (H_Q), and the original higher-depth first-moment bounds pass to every such vector.

**Actual numerical separation:** the full original order-p aggregation h of the μ4-invariant coefficient function obeys M=A h−T∂_T h+c m(0)N for the aggregated moved poles. If h≠0 and aug(h)=0, then ord_I M=ord_I h−1. This is outside the complete local-test ideal, not merely a different basis vector. It does not assert that h≠0, that m(0)≠0, or that every conceivable enlarged global comparison is impossible.

**New source checked:** root read LinIndep/Main.lean and the complete paper in henrik3141/FiniteMZVLinearIndependenceLean at 3eba70f1b09f81d3632e0c9012b64405703f240c. The already registered standard-axiom audit is #85/#86 commit3a552371280ec4639f22733a0fa2c61985f5bf20. Its fixed-rational three-term finite-Bernoulli independence has no original CM period comparison. The exact Matsusaka small-prime/large-prime determinant budget is 121/12−10>0; it must not be transplanted without a fixed characteristic-zero matrix and the matching original arithmetic row.


## R27：固定三输入 Haar 的精度边界

R27 (7)是两原CLS首位的完整公式；(10)中预定有理trace只同余一次，(11)–(12)固定特征线及分母/高度都不使这次同余升阶。普通格点最近代表已给任意残值O(√p)短lift，所以‘有小固定域代表’不是非零供给。R68处理另一原anticyclotomic读数、各深组合的强整除不可转给R27。剩余是真有号值的无穷研究p非消失或一个实际高精度比较与足够紧的大小预算，二者均未完成。


## R28：完整原四位的固定两核迹

(4)中近似Teich系数后归一1/p平均不丢精度，因实际finite-flat Haar整；(6)的case split只作nonzero等价，(7)经ρ校准才是共同unit的π⁴逐位式。两原行同一校准，固定域√d Q(i)。h=4清分母Gaussian整数O(p⁴)，非零π⁴倍数可有大小p²，故无矛盾。不能借真实M_j的复非零证明任取模π⁴系数lift非零。#86R40浅四次分支、#85R22形式平均都不提供这个缺的上界。原两目标未完成。

## R29：完整可逆算子仍保留指定耦合缺口

新证明把原D²f乘法卷积的ℓ¹/∞逆界支付到显式2，真内迹L¹恰p^(3/2)，并给Df在全部奇模态的polylog ℓ²逆界。外λ下的每个单独向量非零；但R28指定组合的各s残值全部是同一原residue的单位倍。不能用全向量复非零推出指定s=1的模π⁴非零，也不能把已投影A_j的卷积误称全parity可逆。原双usual无限时的同处整除仍未被推翻。

## R30：精度和零阶均已对齐，仍缺跨p供给

a₂是实际trivial-Teichmüller Mellin二阶系数。全H插值去掉了c_p中特定高阶污染，usual无限⇒a₂=0是已登记必要条件；没有反向断言。Gaussian外系数的精度必须H，即使共同校准只需H−2；不能利用假设M_j∈π⁴把逐项外系数偷降四位，因为该整除只在完整原和之后成立。H增长时核的2^j支撑和常数变动，固定H的O_H(p^H)不能拿来优化随p增长的H。原[β]平移虽保零阶，仍需真实矩阵非零界。

## R31：canonical中心与全形式矩阵

真三项式与积分性已付，r≡1modp壳不可删除。三个旧5平滑的两正轴primitive矩阵在分式域秩2，中心却皆5s_t(0)Xi；额外形式秩来自chosen primitive乘scalar的导数，不能给第二个canonical差。因此尚须原完整moving和非消失或真正的两轴global comparison。

## R32审计：共同参数与量词

生成元必须同时primitive modp及non-Teich modp²；新distinct-products论证逐p排去后者坏素数，large sieve给前者的共同β双计数，不调用Artin猜想。加权版本在同一小素数集合上跨[X^ε,X]各dyadic块平均，只选出一个随X变化的β。全f整解由原norm和π收缩恢复，单β时才有固定char0唯一解；多个β各局部解不被虚构成同一全局对象。主目标需新增真实r3/r4坐标所提供的严格净预算，尚无。

## R33审计：实际函数与定量性

K含所有有限子格覆盖，避免仅在原椭圆域证明而遗漏isogeny逆。primitive lift残数证明针对实际两行不同odd annihilator极，不能替换为抽象独立函数假设。偏导与σ只在当层独立变量上交换，低层系数固定；每次Δg的Laurent常项为0排除新的常数c。最终只有char0代数独立，未获得任何模p minor单位声明。

## R34审计：两种坐标和量化

固定σ的整性只在ordinary p使用已发表唯一性，CM c=0为本题全证。uniform b的复界先固定旧极盘、再分b^k≤R/ε，避免额外b因子。九行稳定span的τ在C(E)不必满射，第一次依赖后forward稳定已足够；实际R33保证代入无核。首个jet的order不等其height或modp非零，所得β¹⁶也尚不足净预算。

## R35审计：显式阶与分母

消首每步保actual vanishing order且非零，不靠generic系数；cover变量独立单独证明。终端流的奇异曲线截面余核长度等C²，局部jet满射给M−1下界；z=∞不经过原点，明确不声称全局无不变曲线。结论只给某个原数域minor非零，不控制其素因子。后续反对角重复q分母需实际消去或算账。

## R36审计：几何极的定量性

平方极的均匀O(v)计数、primitive lift去一子格、两圈径向半整数间距共同支付exp(CL)的插值及清极成本。按各层自然半径归一使第r步没有再扩圈，所以真实损失logβ^{r−1}。所有系数不全零的线性组合都覆盖，包括先假设恒零再取任意n的情形。结论在ξ，不能忽略ξ(t)的分母；也不能把单列谱展开的Cauchy–Binet去重直接移给多项式列。

## R37审计：高层与统一范围

q^e|lcm意味着存在某同一s≤J杀全部表中元素；奇q循环而q2至多2s，不能假设dyadic也循环。Vandermonde的v_q等所有层碰撞数，故一次性付lcm。强界选择D<2及D<C/2同时控制高层和大q。全部量词在同一B_X、J的固定power band；没有对逐p另选一个更好表来冒充共同分母。
