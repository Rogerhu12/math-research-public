# 六指数与两原曲线 regulator：文献及表示接口核对

审读日期：2026-12-03。全局核对；不新增局部推导，不据此声称主问题完成。

## 1. 无条件的 p-adic 六指数定理确实可用

令 \(\mathcal L_p=\log_p(\overline{\mathbf Q}^{\times})\)，固定嵌入 \(\overline{\mathbf Q}\hookrightarrow\mathbf C_p\)，并用 \(\log_p(p)=0\)。若 \(M\in M_{2,3}(\mathcal L_p)\)，两行在 \(\mathbf Q\) 上线性无关、三列在 \(\mathbf Q\) 上线性无关，则 \(\operatorname{rank}_{\mathbf C_p}M=2\)。这是已发表定理，不是四指数猜想。

可直接核对的原文：
- J.-P. Serre, *Dépendance d'exponentielles p-adiques*, Séminaire Delange–Pisot–Poitou 7 (1965–66), exposé 15, §1 Théorème 1：<https://www.numdam.org/item/SDPP_1965-1966__7_2_A4_0.pdf>。
- S. Dasgupta, *Ranks of matrices of logarithms of algebraic numbers I*, §5 Theorem 5.1 及 §5.1：<https://sites.math.duke.edu/~dasgupta/papers/Baker.pdf>，arXiv:2303.02037。此处明确证明 p-adic Waldschmidt–Masser 定理，并将 \(2\times3\) 的 rank-one 情形化为有理行或列相关。阈值是 \(1<6/5\)，不是一个可用于任意 \(2\times2\) 矩阵的结论。

更强的版本允许
\[
 \Lambda_p=\overline{\mathbf Q}
   +\sum_{\alpha\in\overline{\mathbf Q}^{\times}}
                  \overline{\mathbf Q}\log_p\alpha .
\]
若六项都在此空间，并且两行、三列分别在 \(\overline{\mathbf Q}\) 上无关，仍得 rank 2。这里“代数系数线性组合”可以，但乘积或任意解析函数并不因此属于 \(\Lambda_p\)。准确出处为 Roy, *Matrices whose coefficients are linear forms in logarithms*, J. Number Theory 41 (1992), 22–47, Corollary 2，DOI <https://doi.org/10.1016/0022-314X(92)90081-Y>；明确的 p-adic 重述是 A. Maksoud, *On the rank of Leopoldt's and Gross's regulator maps*, Documenta Math. 28 (2023), 1441–1471, §2.2 Theorem 2.2.1/Corollary 2.2.2：<https://arxiv.org/pdf/2201.08203>。PDF 第 5 页的横线均已按图像核对，不能由文字抽取遗漏横线而错写成 \(\mathbf Q\)。

Betina–Hsieh, arXiv:2202.07286v2 Appendix A.4–A.5 的应用确实使用一个 \(2\times3\) 单位对数矩阵，排除两个指定 CM-type 的单位 regulator 同时退化；其对象为有限 Artin 特征的单位，不是自动等同于本题的椭圆曲线高阶 Katz 导数。

## 2. 普通 AST 尚不补齐什么

已登记的 #16 R16 证明四个 mixed heights 在代数系数下线性无关，使用的是一个固定半阿贝尔群上代数点的 logarithm 线性形式。其证明本身没有把四个高度及拟添加的两项写成 \(\Lambda_p\) 中的乘法对数线性组合。

AST 要求被检验的 Lie 子空间定义在 \(\overline{\mathbf Q}\) 上。两行成比例时的比例常数可以在 \(\mathbf C_p\setminus\overline{\mathbf Q}\)；因此单纯增加线性独立结论，不会自动排除两个二次 minors 同时为零。若拟用六指数，需真实证明：
1. 六个条目的允许对数类型；
2. 同时原 regulator 退化迫使该矩阵 rank \(\le1\) 的准确恒等式；
3. 定理所要求的行、列独立，而非仅六项分别非零。

未把以上清单当作新增条件下的解决方案；它只精确记录所核定理的接口。

## 3. 母题 R1081-e225 的 E225 是真实曲线，不是编号

已全文读：
`topics/rank2-sha-infinitely-many-p/results/R1081-e225-actual-hida-reader-fixed-points-and-sixth-germ.md`，
blob `f17f48e5067e9e2d9975582bf1fba2d4e4edd30f`。
只读全文副本：`/tmp/rank2sha-2e9503449da2/mother-R1081-e225-readonly-copy.md`。

该文使用
\[
 K=\mathbf Q(\omega),\quad a=\sqrt[3]{5},\quad
 E_{225}:y^2=x^3+225,\quad E_9:y^2=x^3+9,\quad
 E_{5625}:y^2=x^3+5625.
\]
这些均为 \(j=0\) 的曲线。辅助 weight-one form **只有一个**
\(g=\theta(\chi)\)，其中 \(\chi\) 是 \(K(a)/K\) 的三次特征，projective image \(S_3\)。其两个 ordinary refinements 为 \(+1,-1\)。\(f=f_{E_9}\) 与 \(g\) 的 Rankin tensor 为四维，分解成 \(V_pE_{5625}\oplus V_pE_{225}\)；它并非两个 weight-one form 的八维三积。

### 原始 reader 与六个对数

L1 的真实 reader 是 \(g\) 第一 weight derivative 的 off-diagonal Galois cocycle，特征为 \(\chi^{-1}\) 或 \(\chi\)，由 Darmon–Lauder–Rotger §2.2 (18),(21)–(29) 确定：
<https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf>。

在原 \(j=0\) 曲线 \(E_1:y^2=x^3+1\) 的全部 144 个 primitive 15-torsion 标签上取完整 Robert 源 \(B_5\)。L2 在两个先于研究素数选定的物理倍点得到
\[
 {\cal W}_{\phi}(B_5(X))
 =\frac12\left(\log_p A(X)
      -\frac{\log_p A_0}{\log_p C_0}\log_p C(X)\right).
\]
其中 \(u=41+24a+14a^2\)，\(A_0=u^3\)，\(C_0=\sigma u/\sigma^2u\)，而 \(A(X),C(X)\) 来自同一个原 \(B_5\) 的三组标签多项式。采用物理点 \(P=(-2a^2,5)\in E_{225}\)，它由 \(P_9=(-2,1)\in E_9(\mathbf Q)\) 运输而来；\(X_n=x(nP)^3/225=x(nP_9)^3/9\in\mathbf Q\)。

真正六指数矩阵的列是
\[
 (\log A_0,\log C_0)^t,\quad
 (\log A(X_{n_1}),\log C(X_{n_1}))^t,\quad
 (\log A(X_{n_2}),\log C(X_{n_2}))^t.
\]
Siegel 定理选出两个固定倍点，以新的非阿基米德除子支撑证明第一行三项独立；第一列两项独立证明两行独立。对所有足够大的该类素数，六项皆为单位对数，故至少一个上述真实 DLR reader 非零。这里确有已证的 cofinite 非消失，不能降格成只有数值证据；但其对象是这两个具体 reader。

### 原文已明确保留的缺口

L4 末段说明：中央完整 Rankin 值是
\(L(E_{225},1)L(E_{5625},1)=0\)。有限斜率 Beilinson–Flach 类虽存在，中央 reciprocity 读取的是整个乘积，尚未单独提升非零 rank-zero relaxed class。因此仍缺 usual Selmer 到 L2/L3 reader 的全局比较，或相应 global second-order obstruction 的独立检测。六指数定理并没有在此文中完成 usual \(\Sha\) 的证明。

## 4. 与 #16 新 R18 的实际表示不能直接匹配

已全文读 #16 R18：
`Astra-2Sha-a091f83b-20261203/results/R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md`，
提交 `0ada922f3003c790832aaf7196772cb43642be34`，
blob `969e94b05afad03c777ec1a68ffd2421fa9df8bb`。

R18 使用 \(K=\mathbf Q(i)\)，两 quartic ring-class characters \(r_1,r_2\)，
\[
 r_0=\psi_{137}(r_1^j r_2^j)^{-1},\qquad
 (f,g,h)=(\theta(r_0),\theta(r_1),\theta(r_2)).
\]
四个二阶因子分别是 \(V_pE_1,V_pE_{137},V_pE_{219},V_pE_{30003}\)，这里 \(E_d:y^2=x^3-d^2x\)，均为 \(j=1728\)。其 actual balanced diagonal class 的 regulator 满足
\[
 {\cal D}_p(S)^2=u_p(S)F_{219}^{\iota}(S)F_{137}(S),\quad u_p(0)\ne0.
\]
这是原目标 Katz 乘积的真实 global 类接口；同时失败推出 \(\operatorname{ord}{\cal D}_p\ge4\)。

但它与母题 R1081 的 CM 域、weight-one 表示、Robert 源、投影和 regulator 全部不同。即使只比较中央表示，\(j=0\) 与 \(j=1728\) 因子的几何 CM 域不同，不能将旧两条 reader 非零直接代入此 balanced regulator。R18 没有给出 \([S^2]{\cal D}_p\) 或 \([S^3]{\cal D}_p\) 与旧两个 minors 的恒等式；原文也明确没有将四个 mixed heights 接到这些系数。当前可复用的是“构造三个真实乘法对数列”的证明结构，不是旧文的最终非消失数值。

### 同一素数的最新校正与 R19

10:09UTC 读取 #16 comment7374575956，已校正此前协作评论中的集合混淆：R18 的密度1/8素数集合包含于 R16 四 mixed heights 的 N全分裂密度1/4集合，四高度在每个 R18 prime 均可用。真正与 R18 不相交的是 #14 R28 把两个 Stark 单位与四高度联合使用的中心−Id密度1/64子集。

全文读 #16 R19，提交 `75a43edaa5d76e0bd3fddf476d316dac2b3b1655`，blob `a33be8e7953ee8a03c35d0d75f33fb1204a0457e`，路径 `results/R19-ordinary-selmer-nonlifting-on-the-second-cm-branch.md`。其另一 weight-one 形式为 θ_K(r137 r219)，不同于 R18 的 θ_K(r219)。它同时有 K=Q(i) 与 k=Q(sqrt(−30003)) 的 CM 家族；沿 k-CM 家族，整个原 rank4 germ 是 Ind_k^Q(V137|_k⊗Θ⁻)，中央为 V137⊕V219。普通局部条件和 Bockstein–Coleman–Gross 高度比较已逐项给出。四 mixed heights 的代数线性独立遂成为真实一阶 Selmer nonlifting：所有四已知 MW 点的 Qbar 线性组合中，没有非零者提升到二阶参数商。证明明确不扩展到任意 Cp 系数，其 Bockstein rank 仅得≥2；仍未给 mixed 2×2 determinant、balanced 类低 jet 或 usual Sha corank 上界。该结果支付了一个真实 global 高度比较，但并非所需六指数接口的最终非零。

## 5. 椭圆与半阿贝尔版本的审读边界

Waldschmidt 的 AWS 2008 第三讲陈述了 **复数** CM elliptic six-logarithms 结果，独立性取 \(\operatorname{End}^0(E)\)；其 complex statement 不能未经核对用于 \(\mathbf C_p\) 上非分裂半阿贝尔高度坐标：
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSBeamer3.pdf>。

Waldschmidt, *On the p-adic closure of a subgroup of rational points on an Abelian variety*, Afrika Mat. 22 (2011), 79–89, Theorem 2，给简单阿贝尔簇上
\(r\ge \ell g/(\ell+2g)\)，并指向 1983 年的一般交换代数群定理。此篇不能仅凭题名视为本题 \(2\times3\) 高度矩阵的 rank-two 结论：<https://arxiv.org/pdf/1012.4823>。作者页面还列出其 §2.3.1 的排印修正，需删除关于 \(\mathbf Q_p\) residue field 无限的两句。

新增核对 Burungale–Skinner–Wan, *A refined non-vanishing of the p-adic logarithm of a rational point on an abelian variety*, arXiv:2603.20886v2（2026-05-10；arXiv 记录标注 Ann. Math. Que., to appear）：
<https://arxiv.org/abs/2603.20886>，<https://arxiv.org/pdf/2603.20886>。
Theorem 1.1/2.3 是 GL2-type 非扭点各指定 eigendifferential 下的非零。该文 §5 Definition 5.1、Conjecture 5.2 明确将一般矩阵的实际 rank 等于 structural rank 仍作为猜想，Theorem 1.2 的较强 rank 结论依赖它。故不能以此文补掉本题未知的二次 determinant 非消失。

此处没有宣称“一般 p-adic 椭圆六指数定理不存在”；只记录本轮已实际核定的定理与对象尚未匹配。

## 6. Hexagon 与公开形式化的相关条目

已读 Hexagon 2610.00338v2 元数据，其目标是 Roy **complex** strong-six-exponentials：
<https://hexagonmath.org/2610.00338v2>，
代码仓库 <https://github.com/telaviv/strong-six-exponentials>。
另检索定位 <https://github.com/telaviv/p-adic-log-products>，摘要声称证明 \(\mathbf G_a^{d_0}\times\mathbf G_m^{d_1}\) 上的 p-adic derivative-subspace theorem 和若干 log-product 非消失。本轮未核这些 Lean 主定理和 axiom closure，故没有把它们当成已可引用的新输入。即使其陈述与证书全通过，摘要的群对象仍是 additive–multiplicative，不能自动覆盖半阿贝尔高度。既有 Serre/Roy 定理足够支付本稿第 1 节，不需要依赖未核形式化。

## 本轮对剩余命题的影响

真新增审计结论：p-adic 六指数本身不是缺口；缺口是将本题两个原 regulator 的共同退化接到一个满足精确假设的六对数矩阵。母题确有此种矩阵的 cofinite reader 非消失，但 #16 R18 没有直接补上它保留的全球比较。保持原任务的无穷素数通常 Selmer 非消失节点，不把新的容器、矩阵名字或线性独立误记为完成。


## 同一原 rank-four 点的补充定位

R18与R19的整个三积及单独weight-one因子不同，但其含两目标的rank4块逐项相同。置r=r_a r_b。R18的f=Ind(ψ_a r)，g⊗h中的W_+=Ind(r)给f⊗W_+，另一W_-给rank-zero两因子。R19的f′=Ind(ψ_a r_a r)、g′=Ind(r_a)、h′=Ind(r)；f′⊗g′中的第一块恰为Ind(ψ_a r)。因此R19的第二CM分支经过R18同一个固定rank4 Rankin特殊化。此项由两个已登记正文的诱导字符张量等式直接给出，不需要新外部定理。不能因单个h的名称不同排除branch-changing比较；仍需同一实际几何类在两个分支间的reciprocity/规范连接。R17已核原U的一阶障碍属于R18两目标变形的真张量因子，并为±2β。
