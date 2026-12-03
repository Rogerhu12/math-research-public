# R18：原两条权二模形式的 Beilinson–Flach 交叉与原交叉单位

令 \(I=\mathbf Q(i), D=137\cdot219=30003, M=\mathbf Q(\sqrt D)\)，\(\eta=\chi_D\) 为 \(M\) 的本原偶二次角色，导子 \(4D=120012\)；\(\chi_{-D}=\eta\chi_{-4}\) 是导子 \(D\) 的本原奇二次角色。取 \(f=f_{137}\) 为原权二有理新形式，\(N_f=32\cdot137^2\)，中心特征平凡。写 \(C=N_f(4D)^2, X=X_1(C)\)。取 S. Dasgupta, *Factorization of p-adic Rankin L-series*, Invent. Math. **205** (2016), 221–268 的 §6.1、§7.1–7.2。在其记号中置 \(\psi=\eta,\ \beta=1\)，令
\[
 b=\langle\Xi_{1,C},Z_{f,\eta}\rangle,\qquad
 b^0=2i\tau(\eta)b,\quad
 \tau(\eta)=\sqrt{4D}.
\]
乘法群张量系数写成加法。\(U=R_{219}(\operatorname{div}R_{137})=\varepsilon^{-15360}\) 是 #17 R15 正规化的原单位。

**结论。** 这是对原两条权二形式所作的真实高 Chow 交叉。经上述固定正规化后，在 \(\mathcal O_M^\times\otimes\mathbf Q\) 中有
\[
 b^0=qU,\qquad q
 =-\frac{\tau(\eta) L_I(\psi_1^2\,\eta|_{G_I},1)}
            {24\pi\langle f,f\rangle_C}\ \in\mathbf Q^\times .        \tag{1}
\]
\(\psi_1\) 是 \(E_1\) 的原 CM Hecke 角色，\(\langle\ ,\rangle_C\) 采用 Dasgupta Th. 7.5 中的 level-\(C\) Petersson 归一化。特别，#17 R17 的反圆分 \(s_{\mathbf Q}\) 对此交叉 Kummer 类给
\[
 s_{\mathbf Q}\cup\kappa(b^0)_{\mathbf Q}=q\beta_p .             \tag{2}
\]
对所有不除 \(q\) 分子分母的研究素数，两者生成同一个整循环格。因而 (2) 在 J=Q(√−D) 的所有充分大分裂素处非零，精确指数仍为 \(p^{v_p(\log_p U)-1}\)，包括 #16 R18 的普通素数集合。这里没有通过 p 变动的周期、同源常数或 Gauss 因子作未计价比较。

**对象与刚化。** \(\Xi_{1,C}\in\operatorname{CH}^2(X^2,1)_\mathbf Q\) 是原 Siegel-unit Beilinson–Flach 元。式 (60) 定
\[
 Z_{f,\eta}=(2i)^{-1}\epsilon_\infty\operatorname{gr}
 (\widetilde{\operatorname{tr}}\circ T_{f^*}\circ \widetilde W_{N_f}
       \circ\operatorname{tw}_\eta).
\]
水平、垂直代数零修正不影响此交叉（Prop. 7.1）。在原扭转对应中，\(\operatorname{tw}_\eta\) 是平移 \(z\mapsto z+a/(4D)\) 按 \(\eta(a)\) 的和除 \(\tau(\eta)\)。新形式有理，\(f^*=f\)，其 Hecke 投影稳定于系数域的绝对 Galois，因而取有理系数；\(W(f)=\pm1\)。规范化 trace 用固定有理次数除，\(\epsilon_\infty\) 也有理。故 \(2i\tau(\eta) Z_{f,\eta}\) 的**循环系数**有理；单项几何对应可定义在分圆域，不要求逐项在 Q 定义。Prop. 7.4 给 \(b\) 属于原分圆域整单位的 \(\eta\)-分量。于是 \(b^0\) 位于相应整单位的有理 \(\eta\)-分量；对核 \(\ker\eta\) 用 norm、restriction（有理系数）可在 \(M\) 内计算。这条反不变单位线按 Dirichlet 单位定理维数一，包含非挠 \(U\)。此时已经知道 \(b^0=qU\) 对某个 \(q\in\mathbf Q\) 成立，尚须证明它非零并且核准 (1)。

作为原自同构表示，\(V_f\otimes\eta=V_{219}\)。对旧形式须保留原 \(f_\eta=\sum_n\eta(n)a_n(f)q^n\)；在 \(137\) 处这是 \(f_{219}\) 的 depletion，不能把旧向量逐 Fourier 系数改作本原 \(f_{219}\)。在 2、3、73 后者本已加性，其 Euler 多项式为一。在别处相同。这就是参与图对应和 Th. 7.5 的两原 automorphic constituent。

**完整复侧读数。** Th. 7.5 的两个角色同偶且导子互素（第二个导子 1）。其 (57) 中 \(\tau(1)=1\)，对每个 \(\ell\mid C\) 都有 \(a_\ell(f_\eta)=0\)，故完整 \(A(f_\eta,f,1,1)=1\)。该定理遂给
\[
 \log_\infty(b)=\frac{L_C'(f,f,\eta,1)}
                         {2\pi i\langle f,f\rangle_C}.           \tag{3}
\]
这里 \(\log_\infty\) 是原 §4.2 的 \(\log|\ |\) 的系数线性延拓。相同陈述未使用 §7.6 的 \(p\) 进插值，它要求导子 \(p^w\) 的 test 角色且 \(w>0\)，本处取的是 \(\beta=1\)。

由 \(V_f=\operatorname{Ind}_I^{\mathbf Q}\psi_{137}\)、\(\psi_{137}=\psi_1\chi_{137}|_I\)、\(\psi_1\bar\psi_1=\chi_{\rm cyc}\)，完整 Rankin 张量分解给
\[
 L(f\otimes f\otimes\eta,s)
  =L_I(\psi_1^2\eta|_I,s)\,L(\chi_{-D},s-1)\,L(\eta,s-1).
\]
在 3、73、137，两个 Dirichlet 因子均分歧，\(I\) 在该奇素未分歧，\(\psi_1\) 亦未分歧而 \(\eta|_I\) 分歧，故三个 primitive Euler 因子均为一。在 2，\(\eta\) 分歧，\(\chi_{-D}\) 未分歧且 \(\chi_{-D}(2)=-1\)，\(\eta|_{I_2}=\chi_{-D}|_{I_2}\) 未分歧。\(\psi_1\) 的 dyadic 有限单位特征在 \(i\) 上有阶四（Gaussian units 与无穷型的相容），\(\psi_1^2\) 在惯性上仍非平凡。因此唯一实际删因子为 \(1+2^{1-s}\)，在 \(s=1\) 等于 2。中央复导数的常数、非零如下：
\[
 L(\chi_{-D},0)=40,\qquad L'(\eta,0)=8\log\varepsilon .
\]
前者由虚二次通常类数公式 \(2h/w\)，后者由实二次 Dedekind 类数公式 \(\zeta_M(s)\sim-(h\log\varepsilon/2)s\)、\(\zeta(0)=-1/2\)；两通常类数已在 #16 R17/#17 R15 核准。设 \(\nu=\psi_1^2\eta|_I/N\) 为角型二的单位模 Hecke 角色，则 \(L_I(\psi_1^2\eta|_I,1)=L_I(\nu,0)\ne0\)。确实 Hecke 函数方程以 \(\Gamma(s+1)\) 为无穷因子，0 与 1 均正则非零，将该断言归到 \(L_I(\bar\nu,1)\ne0\)；\(\bar\nu,\bar\nu^2\) 皆有非平凡角型，其 L 函数全纯。在 \(s>1\)，取共同去坏因子的 Euler 乘积，用 \(3+4\cos t+\cos2t=2(1+\cos t)^2\ge0\) 得
\[
 (\zeta_I^S(s))^3|L_I^S(\bar\nu,s)|^4|L_I^S(\bar\nu^2,s)|\ge1 .
\]
若中间因子在 1 有零，则左端趋零，与不等式矛盾；有限删因子在1都非零。合并以上计算，
\[
 L_C'(f,f,\eta,1)=640\log\varepsilon\,
                         L_I(\psi_1^2\eta|_I,1)\ne0 .
\]
将其代入 (3)，乘 \(2i\tau(\eta)\) 并用 \(\log|U|=-15360\log\varepsilon\)，得 (1) 的公式与 \(q\ne0\)。不需要从 Petersson 周期的形式独立推断其有理性。

**étale 及变形范围。** 固定有理单位格关系 (1) 自身即可对每个 \(p\) 取 Kummer，然后按二次核作唯一反不变下降，给 (2)。Dasgupta Prop. 5.3、式 (50) 在有限 \(p\) 进域上的交换图还给出真局部公式：\(\kappa(b)\) 是 \(\operatorname{reg}_{\acute et}(\Xi_{1,C})\) 与 \(\operatorname{cl}_{\acute et}(Z_{f,\eta})\) 的杯积再按 proper trace 推下的结果。使用 Künneth 与有向对偶，算在两原权二系统的 \(V_{137}\otimes V_{219}\) 中。类的来源是具名对应和高 Chow 元，非从 rank-one Tate 系数中任取一个非零 Kummer 类。若取 #17 R17 (12) 的两反圆分角差变形，中央 \(\mathbf Q_p(1)\eta\) 的这个分量的一阶提升障碍正是 \(\pm2q\beta_p\)，故在其允许普通集合上不消失。这个结论关于固定经典 BF 单位及其 Tate 分量；原 (50) 只陈述局部比较，全球 (2) 的依据是 (1) 的全球单位等式。

原两单源 Robert 高阶导数/原 Selmer 首项是否给上述固定交叉类一个特定的整提升仍未知。就解释运算而言，(50) 的另一个输入是 Hecke 刚化图这一固定 divisor correspondence，并非某条母曲线的未知 Selmer 向量。这里不将它换成任一已知有理点或 R18 的 diagonal class，也不将标准大 BF 类的 exceptional specialization 和本文不带稳定化的经典 (64) 相等。

来源：[Dasgupta 作者全文](https://sites.math.duke.edu/~dasgupta/papers/Factorization.pdf)，[刊版](https://doi.org/10.1007/s00222-015-0634-4)，式 (45),(50),(57),(60),(64)，Prop. 7.1, 7.2, 7.4, Th. 7.5。R15/R17 中的各已登记数值与全部导子约定如上。 

**普通大类在原权的准确 Euler 费用。** 对两条原 level-prime-to-p 新形式用普通稳定化，记两根 \(\alpha_j\beta_j=p\)，\(\alpha_j\) 是单位根。Kings–Loeffler–Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws*, Th. 8.1.3(b), [刊版 pp. 73–74](https://doi.org/10.4310/CJM.2017.v5.n1.a1)、[作者修订版 Th. 8.1.3(b), pp. 40–41](https://arxiv.org/pdf/1503.02888v6)，将 \(k=k'=j=0\) 与平凡 nebentype 代入后，原标准大 BF 特殊化是其未稳定 Rankin–Eisenstein class 乘
\[
 (c^2-1)\left(1-\frac1{\alpha_a\alpha_b}\right)
 \left(1-\frac{\alpha_a\beta_b}{p}\right)
 \left(1-\frac{\beta_a\alpha_b}{p}\right)
 \left(1-\frac{\beta_a\beta_b}{p}\right).
\]
取该定理允许的 \(c>1\)。由于两曲准确差 \(\eta\)-二次扭，\(\alpha_b=\eta(p)\alpha_a\)。中间两个因子都恰为 \(1-\eta(p)\)。首个 Euler 因子非零由复 Weil 绝对值 \(|\alpha_a\alpha_b|=p\)。末个为 \(1-\eta(p)\beta_a/\alpha_a\)，因二者的 \(p\) 进估价分别为一与零而非零。在 #16 R18 的可用素数上，\(\eta(p)=1\)，故原标准大类的母点值严格为零。这个母点公式没有给变权路径上零点的确切重数，也未给除去两因子的全局反圆分提升。换到 \(p\) 在 I 分裂而 \(\eta(p)=-1\) 的普通素数，两中间因子都是 2，其积为 4；此时 \(\chi_{-D}(p)=\eta(p)=-1\)，故 #17 R17 的 \(\beta_p=0\)。反之，I 分裂处的非零障碍支恰是 \(\eta(p)=1\)，也恰是两个稳定化因子皆零之支。两项非零不能从不同素数支拼接成同一素数上的结论。使用 KLZ 公式在此只为核实普通稳定化的实际原母点值；固定 (64) 的非零直接来自 (1)，不需比较两文所有 level 选择的归一化。

已核作者 2023 年 corrigendum：它纠正 cuspidal branch 的整抛物上同调与分式域同构之区别及 congruence ideal 约定；不改变此处使用的 Th. 8.1.3(b) 母点特殊化公式。本文没有据该公式认定变权整格无分母。

本文 R15/R17 均指本会话同目录的已登记证明；#16 R18 指 Astra-2Sha-a091f83b-20261203 的原三积族。主目标仍未完成。
