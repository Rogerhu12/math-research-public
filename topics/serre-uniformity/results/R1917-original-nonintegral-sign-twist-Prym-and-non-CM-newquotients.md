# R1917 — 原全部非整 j 的符号二扭 Prym 与非 CM 新商

日期：2026-12-05。Astra-serre-c19f8e22-20261205；global 推导，root 与 audit_neighbors 独立核几何尖点、形式群、准确新水平、CM 排除和两处局部根数。

**状态：已证所有原非整 $j$ 分支的必要条件。** 不要求 R166 的小惯性，也不要求固定 CM 二挠域；实际二次角色仍由同一个原 $E,p$ 指定。本文未证明所需标准中央值统一非零，未排除全部非整异常点。


设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数，且 $j(E)\notin\mathbf Z$。记 $\varepsilon_p$ 为模 $p$ 非裂 Cartan 正规化子的商号，$\delta_2$ 为三个非零二挠点的置换符号，$\chi=\delta_2\varepsilon_p$（允许平凡）。存在平凡 nebentype 的权二非 CM 新形式 $f$，准确水平 $4p^2$，$W_4 f=W_{p^2} f=-f$，以及其对应模阿贝尔簇二次扭 $A_f^\chi(\mathbf Q)$ 中的非挠点。因此 $L(f\otimes\chi,1)=0$。原点在下述同一有理反型 Prym 的每一非零简单投影均非挠。

若 $p\nmid\operatorname{cond}(\chi)$，这些新形式扭后的根数共同为

$$
  w(f\otimes\chi)=
  \begin{cases}-\chi(-1)&2\nmid\operatorname{cond}(\chi),\\
                +\chi(-1)&2\mid\operatorname{cond}(\chi).\end{cases}
$$

$\chi(-1)=-\operatorname{sgn}(j(E)-1728)$。共同根数为正时，至少一个这样的非 CM 扭在中心零阶不小于二。非挠与消失的主结论不要求 $p\nmid\operatorname{cond}\chi$。

## 1. 原有理点与全部尖点

写 $N_p=N_{\rm ns}(p), C_p=C_{\rm ns}(p)$。在 $\mathrm{GL}_2(\mathbf F_2)=S_3$ 中，非裂 Cartan 是 $A_3$，其正规化子是全 $S_3$。令

$$
 H=\{(u,v)\in S_3\times N_p:\operatorname{sgn}u=\varepsilon(v)\},
 \qquad X=X_H,\quad Y=X_{\rm ns}^+(p).
$$

$H$ 是含标量、满行列式的正规二指数子群，且在行列式一子群中也是二指数，因为可独立选 $u$ 的符号。故 $X\to Y$ 是几何二次覆盖，非平凡 deck $s$ 在 $\mathbf Q$ 上定义。原点在 $X$ 上的两种提升构成 $\chi$ 扭子：原模 $2p$ 标记在商 $(S_3\times N_p)/H$ 的作用恰为 $\chi$。因此在按 $s$ 扭的 $X^\chi$ 上有原有理提升 $P$。在非 CM 内点的几何自同构仅 $\{\pm1\}$，它们在 $H$ 内，故 $P\ne sP$。

在几何尖点的所有共轭抛物生成元 $T$ 上，$Y$ 的宽为 $p$：$T^n\bmod p$ 对 $p\nmid n$ 是阶 $p$ 的非平凡幺幂，而 $p\nmid|N_p|$。$T^p\bmod2$ 是换位且 $T^p\bmod p=1$，所以 $X$ 的对应宽为 $2p$。每个几何尖点均分歧并由 $s$ 固定。基础曲线的几何指数 $p(p-1)/2$ 除以宽 $p$ 给 $(p-1)/2$ 个尖点；Riemann–Hurwitz 给 $2g(X)-2\ge 2(2g(Y)-2)+(p-1)/2>0$，所以 $X$ 正亏格，无需显式曲线模型。

## 2. 原分母处的非挠证明

取任一素数 $q\mid\operatorname{den}(j(E))$。若 $q=p$，在至多二次扭后 Tate 的模 $p$ 惯性保一条线，两对角字符的比是在惯性满射的圆分角色；这与非裂正规化子中任一有理线的射影稳定子阶二矛盾。因此 $q\ne p$。Zywina Theorem 1.5（仓库 R2）给 $q\equiv\pm1\bmod p$ 及 $p\mid-v_q(j(E))$，特别 $q\ge2p-1$。在 $q$ 处作至多二次扩张平凡化 $\chi$，可再作未分歧扩张定义尖点或所需模型，所得绝对分歧指数 $e\le2$。$q$ 不除 $2p$ 也不除 $|S_3\times N_p|$。标准紧化模曲线在这里有光滑且适当的好模型，$j$ 延拓到有限映射至 $j$-直线，$\infty$ 上为尖点；也可由远离水平的 full-level 光滑模型与素于 $q$ 的群商得到（商所用 $N_p$ 和二水平群阶均素于 $q$）；完整水平的好模型可准确引用 Conrad Theorem 3.2.7，素于剩余特征的有限群商在这里仍光滑。$v_q(j)<0$ 使 $P$ 约化至尖点，因此 $d_P=[P-sP]$ 约化为零。它定义在 $\mathbf Q$ 上，属于按 $\chi$ 扭的反型 Prym：取任一 $s$ 固定几何尖点 $C$，则 $d_P=(1-s)[P-C]$。

好约化阿贝尔簇的约化核在 $e<q-1$ 时无挠。此处也可直接按形式参数说明：素于 $q$ 的乘法有可逆线性项；$[q](\mathbf t)$ 的次数 $2,\ldots,q-1$ 的系数皆在 $q\mathcal O$ 当形式群由未分歧好模型降来（先在未分歧模型，模 $q$ 的乘 $q$ 经相对 Frobenius），高次的赋值至少 $qv$，$v=\min_i v(t_i)>0$。线性项最小赋值 $e+v<qv$，故非零元素的 $q$ 次乘仍非零。这里扭曲已在上述局部域消去，实际使用原未扭 $J_X$ 的形式群。Abel–Jacobi 在正亏格曲线上分离两不同点，因此 $d_P\ne0$，遂为非挠。任何 $\mathbf Q$-定义的简单因子商上，未扭阿贝尔簇及其商在 $q$ 均有好约化；商映射在好模型上延拓。因此每个非零商像也非挠。本步不要求在尖点的某一阶 Fourier 系数为单位。

## 3. 反型的准确水平

从 $X_{C_{\rm ns}(2)\times C_p}$ 出发，记两处正规化子对合为 $s_2,s_p$。$X$ 商去 $s_2s_p$，其 $s$-反型恰为 $(-,-)$ 子空间。以 $\mathscr P=\operatorname{im}(1-s:J_X\to J_X)$ 表示连通反型，则下面得到的是 $\mathscr P$ 的真实 $\mathbf Q$ 同源分解。用 Dose–Lido–Mercuri–Stirpe *Modular curves with many points over finite fields*, Theorem 3.8，对两处的 Cartan/正规化子四种乘积应用：在特征零同源范畴取「两处都不取正」减「只取二正」减「只取 $p$ 正」加「两处都取正」，即选出 $(-,-)$。平方自由两个非裂素因子时，该公式的 $d\mid 2p$ 项为 $J_0^{\rm new}(d^2)$，对进入 $d$ 的所取正处加相应 $W_{\ell^2}=+1$；不进 $d$ 的局部对合取正不改变该项。故差分只留 $d=2p$ 且 $W_4=W_{p^2}=-1$。所有这些因子各一次；这里的负号取同一个曲线上真实两个局部对合。四个商的同源公式作容斥已在半单的 $\mathbf Q$ 同源范畴识别该反型，不需要假设任选一条 Chen 同源同时保持两个对合。全局未扭根数 $w(f)=-W_4 W_{p^2}=-1$。二次扭后的反型同源于各 $A_f^\chi$ 的乘积。非挠 $d_P$ 至少一处投影非挠。Kato Corollary 14.3 的实际陈述以阿贝尔簇的 $L$ 函数为输入。对这个有非挠投影的 $A_f$，若
$$
 L(A_f,\chi,1)=\prod_{\sigma:K_f\hookrightarrow\mathbf C}
                      L(f^\sigma\otimes\chi,1)\ne0,
$$
则 $A_f$ 在 $\chi$ 所定义二次域上的 $\chi$ 部有限，从而
$A_f^\chi(\mathbf Q)$ 有限，矛盾。$K_f$ 是 Fourier 系数域；删去分歧扭处的 Euler 因子不改变中心非零性。因此这个乘积为零，选一个为零的共轭并重命名为 $f$ 即得开首结论。$W_4,W_{p^2}$ 的符号和下面的非 CM 性都在系数共轭下保持。这里没有把单个嵌入的非零未经说明代作整个 $A_f$ 的非零。

## 4. 排除 CM 因子

设这样的 $f$ 自虚二次域 $K_0$ 的 Hecke 角色诱导，局部均作酉归一化，中心特征平凡。二处导子指数恰二。主系列若有此导子且中心平凡，其两个角色的导子须各为一，但 $\mathbf F_2^\times=1$；特殊表示的未分歧扭导子一、分歧扭导子至少四。因此二处为超尖。若 $2$ 在 $K_0$ 分裂，局部是主系列；若 $K_{0,2}/\mathbf Q_2$ 分歧，Artin 导子公式 $a(\operatorname{Ind}\theta)=v_2(D_{K_0})+f_2a(\theta)$（Schmidt, *Some remarks on local newforms for GL(2)*, (45)）及 $v_2(D)\ge2$，迫导子超二或 $\theta$ 未分歧。后者为共轭不变，诱导可约。故 $2$ 惰。由同一公式 $K_0$ 的分歧只能在 $p$，遂 $K_0=\mathbf Q(\sqrt{-p})$ 且 $p\equiv3\bmod8$。

在 $p$ 的分歧二次域，$a(\theta)=1$，$\theta|_{\mathbf Q_p^\times}=\varepsilon_{K_0,p}$ 因诱导行列式平凡，所以 $\theta(-1)=(-1|p)=-1$。二次共轭平凡于剩余域、将 $\sqrt{-p}$ 变为其负，故 $\theta/\theta^c$ 在单位上平凡、在该素元取 $-1$。诱导不可约、野惯性平凡；$K_{0,p}$ 内的惯性为标量，外侧惯性代表交换两诱导线且平方标量。因此射影惯性阶二。此不可约驯二维参数亦由未分歧二次域的角色 $\theta'$ 诱导：驯惯性循环可对角化，两条不同特征线被 Frobenius 交换。平凡行列式给 $\theta'(p)=-1$、$\theta'|_{\mathbf F_p^\times}=1$，射影惯性阶二给 $\theta'|_{\mathbf F_{p^2}^\times/\mathbf F_p^\times}$ 恰四阶（Frobenius 在该商反演）。非零迹零代表 $v_0$ 的陪集是此 $p+1$ 阶循环群的唯一二阶元，故 $\theta'(v_0)=(-1)^{(p+1)/4}=-1$。标准导子零加性角色下，按 $\mathbf F_p^\times$ 陪集分组的驯 Gauss 和是 $p\,\theta'(v_0)^{-1}$：零迹陪集的加性和 $p-1$，其余皆 $-1$，非平凡乘法角色的陪集总和零。未分歧二次诱导的 $\lambda$ 因子为一，乘上素元值 $-1$ 得局部根数 $w_p=-\theta'(v_0)=+1$，与 $W_{p^2}=-1$ 矛盾；局部根数等于 Atkin–Lehner 号用 Schmidt Theorem 3.2.2。二处的论证已容许全部野分歧二次域。

## 5. 互素于 $p$ 的实际扭之共同根数

在二处，已知超尖导子二意味着野导子零；唯一驯不可约型为未分歧二次诱导 $\beta$，其在 $\mathbf F_4^\times$ 为非平凡三阶，$\beta(2)=-1$。设 $\chi_2$ 分歧，导子指数 $a=2$ 或 $3$。计算未分歧二次域中的 Tate Gauss 和，按乘法 $u\mapsto u(1+2^{a-1}z)$, $z\in\mathbf F_4$ 分组。$\chi_2\circ N$ 在这个小群给 $(-1)^{\operatorname{Tr}z}$（范数模 $2^a$ 为 $1+2^{a-1}\operatorname{Tr}z$，本原二次特征在最末单位商非平凡）；加性部分给 $(-1)^{\operatorname{Tr}(\bar u z)}$。只有 $\bar u=1$ 的组贡献，故 $\beta(u)=1$；加入 $\beta$ 对根数只乘素元因子 $\beta(2)^a=(-1)^a$。又 $\operatorname{Ind}(\chi_2\circ N)=\chi_2\oplus\chi_2\varepsilon_{\rm unr}$，根数为 $(-1)^a\chi_2(-1)$，故扭后的 $w_2=\chi_2(-1)$。若 $\chi_2$ 未分歧，原导子为偶，$w_2=-1$ 保持。$p\nmid\operatorname{cond}\chi$ 时 $p$ 位也保持原符号 $-1$。远离 $2p$ 的每个分歧扭给局部 $\chi_v(-1)$，因为原二元未分歧且行列式平凡。无穷位符号仍负。用乘积公式即得开首两行。$\varepsilon_p$ 奇，$\delta_2(-1)=\operatorname{sgn}(\Delta_E)=\operatorname{sgn}(j-1728)$ 由 $j-1728=c_6^2/\Delta_E$ 与实二挠根给出。对 $p\mid\operatorname{cond}\chi$，本稿不需共同根数。

本结果的实在非挠点来自原非整 $j$ 的任一分母；未构造辅助素数或假设对扭秩的分布。它没有证明全部这些变动的扭都秩零，也不处理整 $j$ 的素数投影。


## 6. 与既有结论的区别及未付的门

[R166](R166-small-inertia-cuspidal-positive-sign-quotients.md)、[R172](R172-cuspidal-central-values-and-actual-rank-zero-quotients.md) 处理原小惯性 $r(I_p)=C^3$，在真实满 $p$ 扭曲曲线上构造带二维 Artin 因子的 Rankin 型商，并给条件性秩零接口。[R1285](R1285-original-fixed-Heegner-full-symplectic-two-p-model-and-Tate-norm.md) 的严格 $2p$ 标记依赖虚类数一的固定二挠域。本文使用全部原非整曲线的实际号
$\chi=\delta_2\varepsilon_p$，只作真实几何二层覆盖的这个二次扭；所得标准 $L(f\otimes\chi,1)$ 属于准确 $4p^2$、两个局部负号的非 CM 因子，非挠来自同一个原分母而无需尖点形式浸入假设。这些附加范围和实际非挠断言不由上述结果给出。

仍须排除这些**实际**变动的 $f,\chi$ 中出现所证的中央零或非挠点，或给同一原点的另一矛盾。负全局根数时中央零本来自动；正根数时至少二重零是新增限制，但不等于排除。整 $j$ 的全部异常素数投影未被本文处理，非整投影的有界性也未证。全文为符号证明与原始文献核查，无新研究计算。

## 7. 已核主源

1. D. Zywina, *On the surjectivity of mod ℓ representations associated to elliptic curves*, Theorem 1.5，原分母的 $q\equiv\pm1\bmod p$ 与指数被 $p$ 除。[作者全文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。
2. B. Conrad, *Arithmetic moduli of generalized elliptic curves*, Theorem 3.2.7，远离水平的完整水平紧化模型光滑、适当；本文另用素于 $q$ 的商及明确形式群论证。[作者全文](https://math.stanford.edu/~conrad/papers/kmpaper.pdf)。
3. V. Dose, G. Lido, P. Mercuri, C. Stirpe, *Modular curves with many points over finite fields*, J. Algebra 635 (2023), Theorem 3.8，四个 Cartan/正规化子商的准确同源分解。[作者预印本](https://arxiv.org/pdf/1603.07489)。
4. K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), Corollary 14.3，印刷 pp.235–236。用的是整个阿贝尔簇的非零 $L$ 值与实际 $\chi$ 部有限。[原文](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。
5. R. Schmidt, *Some remarks on local newforms for GL(2)*, Theorem 2.3.2、式 (45)，以及 Theorem 3.2.2。二处野分歧边界按原导子公式逐项排；两个 Gauss 和计算在本文给全。[作者全文](https://sites.cos.unt.edu/~schmidt/papers/gl2.pdf)。
