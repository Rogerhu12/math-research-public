# 实际世界几何与独立慢启动的接续

**可信度：数值证据和实现说明；未完成。**

## 实际世界厚度的独立数值核对

平方距离拟合尚有残差时，厚度应从真正发展的世界图诊断。[有符号标架输运](../computations/bbc97128_potential_transport.py)输出完整偏差路径；[真实形状导数](../computations/bbc97128_world_shape.py)由该路径、角导数及势的二阶导数得到 $X_t,X_u,X_{tt},X_{tu},X_{uu}$。使用正向 $N=X_t\times X_u$，计算支撑 $X\cdot N/|N|$ 和形算子谱半径。下表是相同网点上与独立三维 ODE／角 Fourier 导数的最大绝对差。箭头表示独立三维世界角分辨率加倍。

| 实际势 | 整圈角点 | 支撑差 | 曲率谱半径差 |
| --- | --- | --- | --- |
| 7a69 | $192\to384$ | $.000034982\to.0000053663$ | $.00588072\to.00179731$ |
| 0b816 | $256\to512$ | $.000036755\to.0000052222$ | $.00682545\to.00205870$ |

最细输运网分别得 $(W_{\min},|\kappa|_{\max})=(.2517994,4.080910),(.2547482,3.924133)$。固定与设计两个完整导数方向均通过，最大报告相对差 $1.73\,10^{-8}$。这是求解目标的独立核验，不能提供连续 reach 下界或同度量收敛。[公开 run 47221910363](https://github.com/Rogerhu12/math-research-public/actions/runs/47221910363)，job 144666074656，artifact 15783026153，ZIP SHA256 eb81013e08d0f2e5d7a6fe8a39d4d55c575cec33f43c62f38d78e13f1d43c996。

## 真平领设计的实际后继

run47221910235/job144666073674完成90步。p方向在h=2e−7时差.00326122，缩到6e−8、2e−8分别1.55315e−9、5.36427e−9，保持原3e−5门禁通过。首步六P导各≤9.7e−10；原κ导最差站的半迹近零、曲率约.351，此为绝对值分支跨越，不能据首步单个差分宣称整个导数链错误。

独立201×256发展：谱.0328458295309，支撑.253848067861，曲率3.92294317663，帽位置缝.0003609591、完整六jet最大.02389538984、法向缝.00136058902。仍无同g闭解，不能当完整全时reach证据。

artifact15781319188；ZIP4369990B，SHA256 732781486048e43a529f703151294c6063996f147f63020cc1f7261a688e2956。solved.npz为8446B，SHA256 8cb83da74203d21ef620c416b1d9cbd90b1348c093fa39a3415797be4f5ffa19；developed.npz为4394906B，SHA256 d9e9728b15d3ca04c476ac251b5138ddb7bb5472838d60a24dc4103dd7551962。新g身份5cbc8582c466448fbb06927327865dc3b354b1a9a4928e3e4009cc584ba2e575。

[R1307](../results/R1307-one-flat-weight-misses-the-required-potential-response.md)解释共同快权造成的表达限制。后继保持这张实际g、L、σ与两物理宽度，新增零系数的独立慢P层。较慢权只乘新增势，不再被快权A乘一次；角、径加阶保旧系数零扩展。真正空间支撑和形算子已由上述公开检验核对，用来更新优化几何，而不是沿用只在MA零时等同的名义几何。

## 同一度量的独立慢势与实际厚度目标

从上述8cb83完整状态接固定g求解；原L、σ系数和网格、帽ρ、物理领宽(.04,.12)均不变。另加C(q)H(q,u)，β=logistic((1−q)^(−1/2)−q^(−1/2))、C=β(1−β)，两侧取0。H为Legendre径阶6乘cos(2ku)的独立系数，全部初始为0。新增块在快混合之后加入；升径角阶保旧系数并零填新项。函数在极小端区按二进制下溢求值，数学定义的非零区仍是整个0<q<1，不设置正宽假平带。

状态恢复核六P/三r、慢层系数和固定metric_id；独立非零扰动核系数、t/u、logL全部导数。物理帽位置p从固定g模式的人工限制中释放，改变空间嵌入而不改变L²dt²+r²du²。

几何目标用完整signed transport发展后的W及真实正交形算子S。令h=tr(S)/(2k*)、j²=((S11−S22)/(2k*))²+(S12/k*)²，则|κi|≤k*等价于对两号τ=1±h都有τ≥0、τ²−j²≥0。四条违约量的C¹正部取φ(y)=[y]+²/([y]++ε)，ε=1e−4；支撑用同式ε=1e−5。φ为零的集合与原正部完全相同，几何阈值不变，避免把特征值重合或迹过零当作导数链错误。真实极值仍由独立三维发展及密角差分报告。此是固定g扩充空间的第一次实际求解，还没有多级收敛证据。

## Actual fixed-g slow-layer outcome

Run47225481698/job144678537656, commit6c3417aaf7761d3a80ed149b7a9f1ae30330a225; artifact15784123284, ZIP4370375 B, SHA256131466db1edf712f0c6fc589310cea1eac46439ff64b0ce6083e2a5fee5d601d. The solved.npz is10129 B,4e11a54646b3c87e9e7cc6b4ca70fd659848c4d080f8d4b2526234a3e06ba320. The actual developed.npz is4394592 B,a72348d49b7adc9c9445a6371094259d777fe4a3798e2c5a5a647185e01cac8b. world-solve JSONL2745d0a552780cea531eacdab224f871912c30088ff2d3dc1b0f8c672c66555b; actual-shape JSON7d0d7b14a5213f38c39fe6d2397749a075da01b459c6b120fb50eeebc341c911.

All161 zero-added coefficients exactly preserve the original physical fields and frozen metric identity5cbc8582c466448fbb06927327865dc3b354b1a9a4928e3e4009cc584ba2e575. Independent slow coefficient, logL and spatial derivative checks are at most6.22e-12,7.87e-9 and2.49e-8. The actual model random-chain difference converges below the unchanged3e-5 gate on two consecutive steps; pole difference is3.23e-9. This validates the new parameter chain, not isometry.

After90 steps the actual201-by-256 Gram maximum is.031824644927818446, cap six-jet maximum.021787738415956284, support minimum.2472281141733501. Coarse actual curvature4.1331675 misses a real radial peak: doubling the radial sampling finds6.834503581598499 at t=.9775,u=0, unchanged on angular doubling. The potential remains a failed candidate. Its sampled quarter length is1.5720308211039873, while independent world development reports the original full-waist period excess.004937977135146987.

## Hard waist closure on that same metric

The previous hard-quarter operation adjusted the radial metric only in design mode. Fixed-g continuation left this necessary period as a penalty. The new fixed operation eliminates a genuine constant-angular potential coefficient, while its odd pivot keeps the same material chord. It solves the complete waist integral
\[
\int_0^{\pi/2}\sqrt{r_0^2/(2P)-P_u^2/(2P)^2}\,du=\pi/2.
\]
The physical r coefficients, L and collar widths stay fixed. The actual cap lift is retained at every quadrature node, including its physical-p derivative; it is not replaced by a finite Fourier fit. After the amplitude projection the complete implicit derivative is dP_new=dP−dP_e(F_j/F_e), for all six fields.

The first formal pass takes zero optimization steps from the recorded4e11 state. It verifies exact initial recovery, reports the actual six-jet change made by the projection, checks the period using both8193-point Simpson and a separate composite Gauss rule, checks the full model Jacobian, and independently develops the full spatial surface. The material clock is now integrated by Gauss quadrature on each actual angular interval; when the true period closes within the stated numerical tolerance it receives no additional rescaling. This is a necessary closure correction and diagnostic, not a new convergence claim.

## Exact period, local correction cost, and broad correction

Root read run47231181756/job144698379393 at 5ea51adab7f446455529e961d8e908755976f1b8. Artifact15786407383 ZIP4412213B SHA256 d84433b9b28f8b5a7541f49e629cbf1179733c0560d527ac0db39170c18f4e6b. Zero-step solved/activated-initial.npz10128B is 463c40ea32cb0fa41e9b349abc4357714c69e2101476b9f291fbca8822102597; world-solve.jsonl12274B d17bf02f9b9d953db9b417f699f0e4fa1351ccbfd69a10d17d8db92968357e6e; developed.npz4435822B 828ebc9aee574591f29c770e063895247898850b3a7d044101312b9985d0c156; actual-shape.json2989B 5d9367a31f835198428a46b1a6831fd30bfd2aac01e932eea7118a5f7f6cbd6f.

The original six fields reconstruct exactly, all metric coefficients and L are unchanged, and the actual waist polar lift is exactly zero. Quarter error .0012344943090907279 becomes Simpson 0 / independent Gauss −4.440892098500626e−16, full period defect3.552713678800501e−15; actual phase scale is 1. Complete implicit-Jacobian checks pass at two consecutive small steps (random4.0991e−6/3.6934e−7, pole4.9953e−8/4.6500e−9), without changing the original gate.

The local basis correction has six-jet changes [.00062620685,.02601975757,.00029528582,5.635861654,.01226953253,.00059056720]. Actual201×256 world Gram becomes .08089764862012508 and the cap six-jet maximum .07276830604139792. The independent transfer gives .08089220; dense radial audit retains the old κ6.834503581598499 at(.9775,0). Exact waist closure alone worsens the complete geometry and is not a solution.

The next input is the original4e11, not the projected463c. Three old-knot truncated quintics form each broad correction, with h(0)=1,h′(0)=h″(0)=0 and C4 vanishing beyond its last knot. Candidate widths .35,.60,.85,1 are compared using actual401×192 world development and all six cap jets. Both mean and amplitude use this broad direction, and the full implicit derivative uses the entire direction vector. The best actual score starts twelve short complete-world steps; the metric, physical interval and source remain explicitly identified. This removes the local Ptt amplification as an artificial implementation choice; it supplies no existence or thickness certificate.

## Actual broad-correction continuation, recovered 2026-12-05

The originally launched run47233618941/job144706837921 at commit a318828abaa04daf3a5b73225638b2ed16396863 has now been read from artifact15786534340. ZIP4413602B SHA256 274bac5f95a9934dc2afd9bb743df24b1558696cbbc2049fe6158028f5f4e57d. The genuine4e11 input and fixed metric5cbc8582c466448fbb06927327865dc3b354b1a9a4928e3e4009cc584ba2e575 were retained.

The independent401x192 world Grams for correction widths .35,.60,.85,1.0 are respectively .09275609747,.07766603845,.05001404328,.03948372890; each retains the actual curvature peak6.83450358. Width1.0 was selected. The exact-quarter residual remains3.55e-15 while the true Ptt change falls to .0075929771, compared with5.635861654 for the earlier narrow correction. Thus broadening removes that artificial local amplification, but does not solve the whole surface.

After the twelve actual steps the independent201x256 full world Gram is .0318220819672278. The six actual cap-jet errors are [.0003446353,.0006589283,.0012789355,.0007142496,.0027062292,.02219558699], with normal cap error .00127126. The independent dense geometric audit finds curvature7.223135638874467 at(t,u)=(.9775,0), versus4.09781555 on the coarse audit; minimum sampled support .24706759. The fixed metric and complete closure remain unsatisfied.

Reproduction identities: solved.npz10141B SHA57a922aab24073dc6bf313eee870b428c8ab12de0023359ff82f3501c6c1466d; developed.npz4435000B SHA9fb2875aa1a44c5ace017719f4fa87fbb47413366389265d7f4b4b94f8918bc2; world-solve.jsonl23708B SHA08c9eb799638292749a082ad0af88560094bcdf0b9cce44f960ded2dc3e44eef; world-audit.json1382B SHA8759023d629a765b7835b0dae2a51db9aca883109563230969b197c64c3f1a44; actual-shape.json2989B SHA31c3f9335d78c03c70e17ae761c14f9c48d6efc5b2ddafc290a80c57f9fab37a. These are the original returned arrays, not a new rerun. They stay in the Actions artifact; the original source and all parameters remain tracked.
