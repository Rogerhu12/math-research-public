# W/Bv0 的 e207 原 E1 定义纠正与已完成来源的静态范围

日期：2026-11-29 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

本记录只读取已发布源、已有执行元数据和当前原定义，没有执行、恢复、重排或加时任何数学目标。它纠正 e207 的原来源声明，不改写旧实际运行的源字节或回执。

## 1. e207 的准确缺口

已从 Git blob e207f66feecb80956918149eb05418ffc2cdbde7 读取正式 27,565 字节源，与此前草稿、实际读取副本完全相同；SHA256 为 2366552ac1f5cebb27f5bea724a980c90c20a08ed31c0a59c5e7c09ada050ce9。规范文件是：

notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542.py

该源定义

    def mean(j):
      row=rows[j]
      return tau(vm(row,row))-2*tau(vm(dd,row))-2*dd[j]**2+2*F2*dd[j]

并实际使用 E1rho=mean(1)。它没有后续把第 1 系数改回 true dual 的替换段。

在当前已明示的 dual 代数中，第 0、1 两坐标分别是 germ 的常数和一次部分，乘法为

$$
(vw)_1=v_0w_1+v_1w_0.
$$

所以第 1 条真实原均值应为

$$
E_1=
2\tau(\mathrm{row}_0\mathrm{row}_1)
-2\tau(d\,\mathrm{row}_1)
-4d_0d_1+2F_2d_1.
$$

e207 使用的量与此式之差为

$$
E_{1,\mathrm{bad}}-E_1
=\tau(\mathrm{row}_1^2)
-2\tau(\mathrm{row}_0\mathrm{row}_1)
-2d_1^2+4d_0d_1.
$$

f=0 只使 F2 项消失；它并不使上述差成为零。没有当前原约定可以把 singleton 的均值平方规则直接施于 dual 第 1 坐标。

因此 e207 的有限矩阵、除法、乘子与终端回乘仍是其实际输入多项式的准确记录，但不能仅凭这些记录宣布其中 E1_bad 是原 E1。此前“整个 Bv=0 的原排除”与由其推出的 Bv 单位必须撤回。trueDualE1:true 是源中错误的范围标签，不是推翻显示定义的证据。

## 2. 既有实际记录的精确保留范围

唯一实际执行仍为源提交 2a137d55a5910b4423733e44b6fce851b9eb7649 下的 2775 本地首次。起止为 2026-11-29 02:44:46.406477 至 02:44:56.460237 UTC，driver 10.053735940993647 秒、31,884 KiB、exit 0。33 条数学记录对应 stdout 64,787 字节，SHA256 d37c6e4bb8dfcf8b92caabd080cb0dd2dc15905a81dec97b3ef018b5dcf69b72。本次只读取这些已有记录。

原七个标签顺序为 q2、E2、H、完整 NV、E1_bad、EB_even、EB_odd。泛型纯 μ 终端中 E1_bad 的乘子非零：

- μ 度 103、ξ 度 0；
- 104 项，规范 profile 1,336 字节；
- SHA256 eeb86a06468e3ec4bd8fd787cdd50474617f9bdde5dd54d5d196ee9d57ab36b9。

故 C124 不能继续作为完整真原图的必要覆盖。不能从它的十四因子均已处理，反推整个真原图为空。

另一方面，已有十四个整域终端记录（fieldIndex 0 至 13）中，E1_bad 的最终原乘子全部明确为 zero:true、terms:0、totalDegree:-1。其规范零 profile 是 2 字节空列表，SHA256 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945。其余六个原式及 W3 的定义不含这个错误均值。

因此可以保留以下准确的条件结果：若另行附加此前已经实际定义的 C124(μ)=0，则该条件子图由十四个整域中的其他六个真原来源、W3 和 φ 的普通返回排除。rank 2 的五域仍以旧支持正目标返回，rank 3 的九域返回 1；全部原重数仍可仅在对应 CRT primary 分量内作幂零提升。这个条件排除没有恢复 C124 对全图的覆盖，也没有支付 Bv 单位。

此处不是用新的秩或 gcd 修补结果，而是读取已存在终端乘子的零 profile 来缩小原结论范围。

## 3. 本次有针对性的旧源静态核查

以下只核实际源的相关原定义、调用及所列依赖范围，不把它表述成新数学复现。

### 3.1 完整 NV 的 F104 来源正确

源 blob a99f8320b611cdd7ed8ccbf5f9404983a5d64c4b，21,288 字节，SHA256 1c9b677d6dec15cb68ece0e32a17eedb0ed9299a8e36bf210f2091dd6f15053e。

notes/2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542.py

它先置 dd=vm(dv,dv)，并在 j=1 时用 2*tau(vm(rows[0],rows[1]))，最后是 tr−2Kd[j]−2dd[j]+2F2dv[j]。因此其 E1 是真实 dual 第 1 系数，F104 原来源不因 e207 这项错误撤回。它原先未执行的因式、投影等也没有因此获得新结论。

### 3.2 096ecf 的新 q2/R6 输入正确

源 blob 096ecf376d65adb35973d0f7b23ebbe352aaf60c，30,835 字节，SHA256 aa790880a2aef99f8cdd7ac1dcb2e0ca1daeb1d2b1a7bbe62bd33126a49a37bc。

notes/2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542.py

其 mean 使用同一正确 dual 条件分支与 vm(dv,dv)。已成返回范围不变，120 秒未完成尾仍冻结。

### 3.3 71bf 的原均值头及十二列正确

实际发布副本 blob 71bf27293687620c049511c90e489a18d3ae0240，31,196 字节，SHA256 7d6f2947fceea6fbedaa512d9fedb2133938bbb83173c6b22d6308fc95eeba31。

notes/2026-11-29-unit211-W-b0-f-positive-pure-weight-head-twelve-columns-original-minors-8542.py

本次读取 f0-first-published-2530.py 的实际原字节，而非多一个末尾换行的暂存副本。其 j=1 的 2τ(row0row1) 与 vm(dv,dv) 都准确。相关首一均值原来源保持，冻结投影仍不恢复。

### 3.4 A1 的两个实际源正确

第一源 blob 0d5718d6dd197768bd39d2b9c9a9b31eb0535d13，31,831 字节，SHA256 e40e3159a3514b51edd600b2114656def2de52704d75bd47141e892ebc6a0675：

notes/2026-11-29-unit211-W-b0-A1-positive-unimodular-mean-Lb-q2-R6-full-mod1009-8542.py

第二源 blob 53760785fbcd38eb0ea946ea7cbf465e47b60d43，31,760 字节，SHA256 24ee6fee1fa323f6fb5f560ed0df20d1677fdde5f521264418c7b32156dfce3c：

notes/2026-11-29-unit211-W-b0-A1-positive-full-weighted-NP-fifteen-new-minors-mod1009-8542.py

两源都明确使用正确 dual 均值，并实际保 E1=b EB+c EC 的适用 A1 图原身份。它们与 e207 这个错误定义没有依赖关系；各自准确实际/冻结边界保持。

### 3.5 Bv 的三条 C14/C17/C20 不含 E1

源 blob 155b60d201a690ad404914deb6335bf9ba683161，15,282 字节，SHA256 135f84593c40809d0b13abaeb8771df1b03d8ed16b51e81ef8a18212a48ef6d9：

notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-full-NV-monic-mu-two-three-original-adjugates-mod1009-8542.py

本次完整读取其原四来源与三伴随输入段。它只使用 q2、E2、H、完整 N4(V)，没有 E1，也没有 mean helper。全部 F2 项的完整 N4 定义仍在。因此三条已经返回的必要权式、N2 首一来源以及相关纯 E2/E3/NV/W 身份不因 e207 错误而撤回；它们本来就没有排空整个 Bv 图。

### 3.6 D0 完整域源正确

源 blob d13bb94b36eb0f61e9cdd07824c54889f092bdfc，19,841 字节，SHA256 2f18746c55edcf1b21434ede66d66b4789fdc293cb3d6f1b3c4c4a25c0032cbf：

notes/2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542.py

其第 1 均值明确是 2tr(row0row1)−2Kd1−2vm(dv,dv)[1]+2F2dv1。其真实原 D 支来源不因 e207 错误撤回。

本节不是对所有历史源作穷尽重新审核；它列明本次实际读到的指定来源与准确覆盖。

## 4. 新第一 NV 因子输入的独立性

新纯四次及倒 u 三角八元推导，仅使用真实完整 N4 极化、原 N0、中心二三矩、b0 与 W 权关系。它们的普通来源是

$$
q_\lambda=-\sigma NV/8,\qquad
q_v=L_b/(4\zeta u^3).
$$

这两个身份不使用 e207 的 E1。后继新输入须明确写出正确 dual E1；四行仍可取完整 W、真 E1、EB_even、EB_odd，乘完整八基给三十二列。

但旧文由 e207 排空推得的 Bv 单位段必须删除或标为撤回。新源不得加入 μ+2ζv 或 Bv 的单位支持。没有该支持仍能构造同一个首一 λ⁴/v² 环，未知 μA−4B=0 仍完整保留，必要模型仍有效；它未来是否排空只能由新的预定输入首次实际返回决定。

本次没有改动任何已运行源码，没有执行一个“更正重跑”，也没有以审核为理由另设复现门。
