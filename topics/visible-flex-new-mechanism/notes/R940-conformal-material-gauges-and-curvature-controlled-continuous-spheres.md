# Material registration and curvature-controlled physical continuations

The earlier numerical inputs and their failures are retained in [the preceding volume](R940-signed-real-time-positions-on-changing-middle-spheres-and-off-grid-stress-tests.md). Each test here identifies its actual physical input and its fixed or changing comparison metric.

## An 86-piece physical correction at the true frozen middle

Numerical evidence. [The original-movie solver](https://github.com/Rogerhu12/math-research-public/blob/84cb39bdaf9f02942c3acc6ccfcd03f2a4cceb9e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/84cb39bdaf9f02942c3acc6ccfcd03f2a4cceb9e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49184670282 subdivides each of the first 43 affine pieces into two, allows independent actual Cartesian fields at the resulting 87 stations, and keeps the last station and the entire reference middle fixed. The other 28 first-half cubic pieces remain exactly as previously certified. The second half follows by exchange. All three extra polar columns are identically zero, as checked for every returned field. The new spatial layer uses 80 angular spans on the specified radial knots.

The comparison throughout is the actual original middle metric. At the 480-angle, ten-radial-offset material grid the degree-two time Bernstein bound on the entire first 86 pieces changes as follows. Curvature is measured at the two endpoints and the midpoint of each piece.

| Physical step | Time-continuous metric bound at material samples, ppm | Largest sampled R abs(kappa) |
|---|---|---|
| -1 | 102.398175 | 0.997683658 |
| 0 | 95.465945 | 0.999454541 |
| 1 | 94.567394 | 0.999605344 |
| 2 | 94.169086 | 0.999658440 |
| 3 | 93.309365 | 0.999397164 |

The final sampled initial radius is 1.493213207 or smaller and the sampled axial gap is .8964779088. These geometric values have no directed enclosure here. The new 228-piece whole movie is therefore a new numerical candidate. The untouched cubic portions retain their actual 96 ppm metric certificate, whereas the corrected affine portions still need spatial enclosures and whole-time tube tests. The first returned 93.309366 ppm diagnostic cannot be substituted for the original 106 ppm proof.

Outputs frozen-0.npz through frozen-3.npz have SHA-256

- Step 0 — 9cd8f534506dee1796549b720ec34a44e62d7de3c618d2f701dedcdd7389be03
- Step 1 — a6ec317b319db3ca544548f22d68b11470a9ad33878bfc515c7887c743b273f7
- Step 2 — a415bb0523cfa698b0ada09e133ee3123807e54db2c6e620ef1ed3d6d04c4c8b
- Step 3 — bcaa15e947c3c9d971597db028ccf8fd18442606d0f1367bc5cf9b232e074784

archive 16708396902 SHA-256 a2440d8bd93ca6e7818bad8abedd9cbff2cf227f11d6994a279b1130f371359e. The fields are reproducible from the committed source and parameters. An independent displaced material grid and more curvature times are the next calculation on these actual coefficients.

## A new grid finds a focal excursion on the corrected 228-piece movie

Numerical evidence, failure of the sampled tube margin. [The independent re-evaluation](https://github.com/Rogerhu12/math-research-public/blob/deab49dacde279c9f30d37adfdbc7da30307c440/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/deab49dacde279c9f30d37adfdbc7da30307c440/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49191542190 reads exactly frozen-3.npz of the preceding calculation, verifies its hash, and changes the material lattice to 584 angular intervals and eleven different radial offsets. It also evaluates nine actual times on each of the 86 affine pieces. The comparison remains the true original middle.

On this same new grid the old unmodified affine input has a time Bernstein metric bound of 100.825531 ppm and focal maximum .997466746. The corrected input has a metric bound of 93.399572 ppm, but its focal maximum is 1.002691574 at physical segment 60, radial parameter .019 and angle .053794394754. Thus the correction lowered the metric error at these sites while losing the proposed radius .298699. The three-time, 480-angle curvature result was incomplete. No full-domain reach conclusion is drawn for the corrected input.

The original 142-piece certificate is unaffected. Further physical corrections must include these newly exposed focal sites and control the curvature between samples. The saved coefficient layer may still be used as a numerical starting point with its failure explicit. The output curves.json has SHA-256 0e9ba02e6956ec54b8cabd14547efc3e62e2e91cbf73245fd9528b8a74937f58. archive 16708212845 SHA-256 347369d891cc1299e7f34829ea4b1de598851385f1d3706793262afaa8d7596c.

## The certified five anchors and the old seventeen poses have different intrinsic inputs

Numerical evidence. [The mixed-input comparison](https://github.com/Rogerhu12/math-research-public/blob/a5633ff12ce0d53cb419e91f057767cb40073ab8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a5633ff12ce0d53cb419e91f057767cb40073ab8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49190923588 places the three independent sixteen-layer certified spheres and the six remaining independent twelve-layer spheres on the union of all their original radial knots. It uses 432 angular intervals and six radial offsets, totaling 1223658 material sites. It does not alter any of their physical coordinates or apply a new material registration.

The common reference obtained from the certified five alone gives sampled errors at most .959180 ppm on those same five, with maximum focal ratio .996071865 at radius .298654. Against that reference the six old intermediate spheres have error about .847876. The actual initial, intermediate and central position differences between the two inputs reach .053443, .045796 and .044969 in the common world coordinates. Joint pricing of the mixed family gives a sampled pair lower bound .29772239. Thus these are substantially different inputs, despite their similar waist amplitudes. Transferring the five refined anchors directly into the old seventeen-pose construction is ineffective.

For the five-sphere branch we instead keep its own actual middle as the static target and attempt short physical continuation from that exact middle. Its target and all original source fields are distinct from the fixed middle of the 142-piece movie. This separate continuation preserves that distinction.

Output mixed.json SHA-256 4e5bd2aa7a0ec348fefd7282f591e6662cdd032971e83b29751b1efb71eb4f29. archive 16707693027 SHA-256 9c91a44853637524c31c8bbc5a2f54df9670bb6dc888b039d61f222ad4064a42.

## Linearized conformal coordinates on every original physical piece

Numerical evidence. [The first material-coordinate solve](https://github.com/Rogerhu12/math-research-public/blob/5a3e01d67b6b721dc58cb136a7a8f2decede9e8a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5a3e01d67b6b721dc58cb136a7a8f2decede9e8a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49189749691 fixes the actual original middle metric and leaves the entire 142-piece physical movie unchanged. In each of the first 71 pieces it evaluates the times 0, .5 and 1. The exchanged half is included in the scalar window. There are 353124 material sites, with 576 angular intervals and six prescribed offsets on the full original radial partition.

For a material vector field with coordinate components (a,b), the code differentiates the actual physical one-jet and assembles the trace-free part of its metric Lie derivative. It solves the two trace-free equations at the middle metric by a weighted sparse least-squares system. Matrix action is checked against direct differentiated fields to less than 4.3e-21 on the specified random test. All physical poses use this same operator. The scalar window is half the range of the remaining half-traces across the sampled times and their exchanges. It does not bound the full spectrum while a trace-free residual remains.

The first spaces inadvertently required a cubic zero of the radial displacement at the pole. A conformal material map may have a free radial scale there. [The corrected solve](https://github.com/Rogerhu12/math-research-public/blob/b570386b3af1bd328aa8671e9884516d2caa1a70/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b570386b3af1bd328aa8671e9884516d2caa1a70/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49191227188 adds a smooth column which equals 1-v near the pole and vanishes on v<=.58. It also doubles every radial material span at its latter two levels. The original physical fields and reference are unchanged.

| Material space | Angular spans | Largest linearized full spectrum, ppm | Largest trace-free part, ppm | Scalar common window, ppm |
|---|---|---|---|---|
| Clamped polar scale | 64 | 347.004856 | 66.890174 | 289.836801 |
| Clamped polar scale | 128 | 340.394215 | 66.553155 | 298.067682 |
| Clamped polar scale | 192 | 339.575980 | 66.537446 | 299.028214 |
| Free polar scale | 64 | 346.882172 | 66.842424 | 289.835002 |
| Free polar scale | 128 | 317.455219 | 29.959116 | 297.838139 |
| Free polar scale | 192 | 317.034148 | 19.329947 | 298.786415 |

Freeing the pole alone has little effect at the first level. Refining the radial field reduces the trace-free residual substantially. The corrected final full spectral value is 317.034149 ppm, with a 19.329947 ppm trace-free part and a 298.786415 ppm scalar window. The scalar maximum is near radial parameter .0094836 on a mirror meridian. Thus these coordinate corrections by themselves do not improve the old approximately 102 ppm sampled full spectrum. They identify the scalar discrepancy to be addressed by a physical normal deformation.

The final coordinate displacements have sampled maxima below 2.136e-5 and 2.953e-5. Evaluating the Lie derivative on the actual pose instead of the middle changes the forecast by at most .605 ppm, and the algebraic quadratic first-jet Gram term is below .029 ppm. These last quantities are diagnostics of the linearization. They do not turn this calculation into a nonlinear material registration. The subsequent reversed exponential-clock test compares an actual physical metric with a pullback of the static target and treats its Jacobi remainder separately.

For the first solve, material-0.npz through material-2.npz have SHA-256

- Level 0 — 50dbee9fdad404aae483df2ae54c09db05ce9a2cab3fc85a230cadcaacb6ffb0
- Level 1 — 9cd22b66e2f7c8e6bbaf4f66b84f217a9f0fbfb93ed9a64e19d350e201ac8991
- Level 2 — 55a8e3dec3f44fc4daac025775c7ae540073b2adbf0d6eb8a37dbe9016dd6686

archive 16707757097 SHA-256 069409dde8225521c23891a3f3c3d150be4c6b2b2e69ff55f3d49c415cbc3f3d. For the free-scale solve the corresponding hashes are

- Level 0 — 9e8845703b3063b2fb30580c1ef02b00dd18e89def1ca82134e3733e77d3ba2a
- Level 1 — fda2b1f49c842634a553b7b50d07720179c9b0b8eec9ded092498151ad2b7b44
- Level 2 — 327d90b0c5f0a35e668b2a4d32f90b709a766ce248062950ec46408596e03642

archive 16707914561 SHA-256 8cf418eb11a2e01ad04a84c3272ff83d904c4ef039fa26648eb4c9270dc13326. No arrays or archives from these diagnostics are committed.

## 共同移动十七姿的曲率修复仍有超限

固定十二层输入的下一次真实笛卡尔修正同时移动九个独立姿及其交换反射，并求新的单一静态比较张量。[冻结的曲率约束求解器](https://github.com/Rogerhu12/math-research-public/blob/3dbdd0145a5a65ef827f95f17f63399578c369c9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3dbdd0145a5a65ef827f95f17f63399578c369c9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49190256813。二阶压力权重4.4，焦约束权重0.020，提议位移、一阶、二阶增量分别限于0.00065、0.002、0.065。576个角区间与每径格八个偏移组成858576个独立检查点。

初始新网共同误差25.321142 ppm，最大焦比1.007708050。八轮后最大焦比降至1.001377296，同时共同误差36.020896831 ppm，成对下界36.017433649 ppm。八次接受后的共同误差依次为83.975269、60.225318、48.238539、43.804918、39.875061、37.964093、36.686696、36.020897 ppm。原中球也真实改变，其相对旧度量差58.169563 ppm。求解日志的 `COUPLED_END.peak=0.000146253317447104` 含曲率罚项，不是共同度量误差。

末初姿腰差0.8962819449424984，采样半径1.4932099129073193。末焦超限在第五个独立姿的 v=0.0540566155、φ=0.10362892433716331。此结果属于修复进展，不能引用为全法管或全材料点结论。保持原142段严格管证，下一轮用这批实际系数继续曲率修复，不恢复已被移网否定的十二层几何断言。

输出 `global-0.npz` SHA-256 `d5b7d11783430225288d9f7b7aa3abedb6fc2a66da8a4cd0b50450659e613d1c`。archive 16708668876 SHA-256 5eda707458f9249e5b47bab8d81999458cfba7eb71bfb7929f958c1547812e4e。

## 五姿自身中球的首次直接延拓没有接受非零步

[冻结五姿中球作为单一精确g的直接延拓](https://github.com/Rogerhu12/math-research-public/blob/30b63f09c99481a164b2ee490775541f87d62fee/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/30b63f09c99481a164b2ee490775541f87d62fee/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49193012607。从十六层五姿输入的实际中球出发，g正好等于其中球的诱导度量。使用96角自由场和该输入的原径向结点，45568个变量，989898个检查点。初始谱误差1.13×10⁻¹⁵以下，焦比0.989548393。

第一目标为腰差0.0005。八个正则强度由10⁻⁴降至10⁻¹⁰，对应线性残差5.662577、6.463913、6.758755、6.879300、6.178489、6.274348、6.811158、6.873432 ppm。提议完整一步的二次Gram项分别为40.892468、71.335481、130.371239、191.781803、135.090309、123.769384、151.092113、196.097647 ppm。每次都按真实位置重新计算Gram及焦比，所试回溯比例与二次抬升均未通过当前目标函数。实际保存的位移严格为零，未找到新姿。

这是当前离散空间及求解策略的一次否定记录，没有证明中球的精确局部刚性，也没有证明一般连续族不存在。十六层五个已严格验证的离散姿仍成立。其共同度量和宏观离散差不能推出它们位于同一连续可达分支。

输出 `walk-0.npz` SHA-256 `5afb1cfe4d24625f5bc3e4d637d7b1d1565b0ced72633d8dc6842fea3908de62`，`walk.json` SHA-256 `f126010d409a5db2e261a112f3ffe97b2dae61f93309b095ada704e196eee527`。archive 16708129761 SHA-256 387cf3f614d34565c8ef9b5e3cb6ba78cb2e68db11053bb8c06c375ea865b102。

## 五姿输入在原材料坐标中的旋转度量试算

为接入已有的静态旋转度量转移定理，单独检查十六层五姿的真实初姿。这里旋转靶特指在当前径向坐标v和角坐标φ中，Gram的两个对角项仅依赖v且混合项为零。每径向站用角向梯形平均确定两个候选对角项。该限制依赖坐标，不排除另一个材料图册中的内禀旋转对称。

[第一组静态计算](https://github.com/Rogerhu12/math-research-public/blob/44599afed9f9593d7712090766e182180cd27206/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/44599afed9f9593d7712090766e182180cd27206/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49194966705。962801个检查点上，原初姿相对该候选的谱差1.354400158，原中姿也为1.354396857。第一组自由径向消元使用梯形投影而普通共轭梯度使用未加权内积，两者未完全匹配。它仅作为实际位置试验保留，真实下降至1.350395457，同时焦比升至1.033607169，未满足几何要求。

[内积一致的静态计算](https://github.com/Rogerhu12/math-research-public/blob/db35ae7d0caaae114fe61eb03e692885f51399f9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/db35ae7d0caaae114fe61eb03e692885f51399f9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49195087998 随后将消元投影改成普通残差内积中的正交角平均，并在真实全网回溯时加入焦比0.99985上限。独立测量仍使用原梯形平均候选。十二轮中接受四步，末谱差1.352043646，焦比0.999747658，初姿半径1.492862188、腰差0.896260210。该候选仍远离旋转度量，有限检查也未给全域厚管证明。

末接受场 `rot-5.npz` SHA-256 `a0486da3cdfb70363c75b9198809ca7b619799814376b4106dcb8188d4fe7389`，末报告 `rot.json` SHA-256 `3f7870672c3edb5ac02867b22fd4b2faa09169ee3b2f7fe24b8563ba91354744`。archive 16709518493 SHA-256 217e87ed5b172082930ce096b09c9c61ce2d080f970f654cbcb315e231872ee9。第一组末场 `rot-2.npz` SHA-256 `6936a22a740cca4f0305a8d9cb80569a0bf33f8db5f9c08a602d08fdd494a6c4`，archive 16709384819 SHA-256 ceb1a011b55f98850822541b8ae7cd8e0be076ee337b5f4a04714c1007299ddf。

五姿同一个自由共同度量达到1 ppm并不等于其靶具有所需旋转结构。下一项检查沿腰的真实正交测地线，以分离原材料坐标造成的变化与真正内禀变化；本条不把原坐标试算写成旋转度量类的排除定理。

## 十三层十七姿在工作网恢复曲率可行并降至19.252 ppm

[加密的十七实际姿共同求解](https://github.com/Rogerhu12/math-research-public/blob/7d10aa45a61f4cafab77267db5e03f5d0b8532a3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7d10aa45a61f4cafab77267db5e03f5d0b8532a3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49179320367。从同一个十二层输入出发，本轮新增164角和142个附加径结点，移动九个独立姿及交换反射，并同时选择共同静态比较张量。工作检查网为509个角区间、七个径格偏移，共706860点。

新网首先复现旧十二层的曲率失败，最大焦比1.008849034，共同误差25.217819 ppm。十四轮实际回溯后，末共同谱差19.251794553 ppm，成对下界19.244146644 ppm，最大焦比0.9976004924。自第五次接受后，本工作网的焦比、竖向导数、圆柱支撑和初始球界同时通过。初姿腰差0.8964881274045764，采样半径1.4931912857205043。旧中球也被真实移动，其相对旧张量差312.682437 ppm，所以这次结果不属于原142段固定g的下降。

日志末 `COUPLED_END.peak=0.000019035187964375726` 是目标函数，真实共同谱上界应读 `CENTER_EVAL.bound`。实际输出 `local-0.npz` SHA-256 `3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def`。archive 16711242844 SHA-256 4c01bf4b344ceb826c7b5c63d1751fd197a0bc6f273eb92747e5989c9b941d24。

本条只登记有限独立姿和工作网。随后已对完全相同系数开启733角区间及十一新径偏移检查，尚未取得全材料区间证书，也未接成连续时间族。旧142段严格证书及独立十六层五姿证书均不受本次新场改变。

## Independent spatial audit of the thirteen-layer seventeen-pose field

The saved field from run 49179320367 was restored byte for byte, including all thirteen actual position layers. No optimization was run. The new grid used 733 angular intervals and eleven radial offsets, giving 1598652 material sites per independent pose. The nine independent maps include the middle and generate the full seventeen by the stated symmetry.

[Audit source](https://github.com/Rogerhu12/math-research-public/blob/b5e5f6ab556a87919d27a9e9a47bf2cebdc677cc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b5e5f6ab556a87919d27a9e9a47bf2cebdc677cc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49199029412.

The previous working grid had 509 angular intervals and seven radial offsets. On that grid its common comparison tensor achieved 19.251794553 ppm and the largest dimensionless focal value was .9976004924. These were sampled measurements.

On the new grid, the optimized pointwise comparison gives 20.750820988 ppm. The pairwise lower bound is 20.696942919 ppm. The independent fifth noncentral pose has focal value 1.0109708060302698 at material coordinates (v,phi)=(.1387384,.5100266381680564), using the same requested radius .298699. Its numerical point value exceeds one. Six other noncentral poses also exceed one, with maxima 1.0049421, 1.0008373, 1.0078200, 1.0014927, 1.0010627 and 1.0019128. The middle remains below one on this grid.

The marked waist half-chord difference is unchanged at .8964881274045768. The initial sampled position radius is 1.493192299683324. Those surviving witnesses do not repair the focal failure. The output is an audit of the same physical maps and does not certify their reach. It also supplies no intervening physical poses.

The 66-step and 140-step pointwise-center evaluations gave 20.750877795 and 20.750820988 ppm. Their agreement is useful for this finite measurement only. The printed whole least-squares objective and the re-emitted zero-correction file are not a full-operator or geometric bound.

The restored local-0.npz has SHA-256 3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def. The audit archive is archive 16711821819 SHA-256 f034b8ee803bafbadbe290f45405fad8623f45da6adb78287feadd17dd5ed62f. The known strict certificates on the older 142-piece movie and the separate five-pose sixteen-layer field are unaffected. Continue with bounds on all spatial cells or with genuine curvature slack before claiming improvement.

## Direct physical continuation from the larger, separate closed movie

This diagnostic changes input. It uses the actual R2118 movie P from visible-flex-20pct, including its fixed initial induced tensor. It does not identify that tensor with the newer high-precision B input or with either input in this topic.

[Physical endpoint-jet source](https://github.com/Rogerhu12/math-research-public/blob/8e2d2ef12689a79771633bb186b488466a354d81/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2d2ef12689a79771633bb186b488466a354d81/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49198747440.

The restored coupled-state.npz SHA-256 is 99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6, from archive 16543322183 with archive SHA-256 ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60. Its shoulder and disk positions have three rational time slabs, 26 time controls, respectively 353 and 225 radial knots, three radial jets and 26 Fourier frequencies. The seam is restored with its exact two conversion factors before evaluation.

For the last time slab, global t ranges from .75 to 1. The code evaluates the true rational endpoint value, first time derivative and second time derivative, including the global time factors 4 and 16. The tested maps are F(1)+s F_t(1) and F(1)+s F_t(1)+s² F_tt(1)/2. All reported spatial derivatives come from these actual maps and are compared with the same original P initial tensor.

The independent grid has 320 angular intervals and six offsets within every original radial interval. The normalized focal factor uses R=.3308. Values at the polar center use the small-radius evaluation specified in the source. This is a finite diagnostic and has no interval certificate at the pole or between spatial samples.

The quadratic continuation gives the following sampled values. Errors are full relative operator norms in ppm.

| Extra global time s | Shoulder error | Disk error | Shoulder focal factor | Marked waist lower bound |
| --- | --- | --- | --- | --- |
| 0 | 0.7357982847 | 0.7809948703 | 0.9886267293 | 0.6649999760 |
| 0.001 | 0.9831692144 | 0.7869664582 | 0.9895943496 | 0.6656351279 |
| 0.004 | 1.976122233 | 0.8076579914 | 0.9942111975 | 0.6675444306 |
| 0.008 | 6.346192487 | 0.8516245449 | 1.002668870 | 0.6700991439 |
| 0.016 | 49.72882475 | 1.156425991 | 1.042847487 | 0.6752393462 |
| 0.3 | 437367.6146 | 5248.515351 | 3.823185571 | 0.8843017031 |

At s=.001 the new half-chord is .7094972607050298, against the original 1.3751323886326023. The resulting marked bound .6656351279275725 is still near the original two-tenths example. At s=.008 the shoulder already has a focal factor above one, at material shoulder coordinates (0,pi/2). The linear continuation also has a focal factor above one at s=.008. Extending the actual endpoint jet therefore does not furnish the required large branch. A correction of the full physical field or a changed static input would be required.

The report SHA-256 is e7cf4457886868ee7cf390089df78bf2a189998e08a75671783d4f67fe20040e. Its archive 16711373953 SHA-256 6e226251f5ff6c04430ac1137df714b90ae69de38761f500cb7cbca7d2b39907. The prior certificates for P on its original time window remain intact. No new window, whole-field tube or refined frozen solution is certified by these tests.

## Intrinsic measurements on the actual sixteen-layer spheres

The two exact physical fields tested here are the middle and the initial map of the five-pose sixteen-layer input. The comparison metrics in this subsection are their own induced first forms, separately. They are not identified with the earlier common comparison tensor merely because its relative first-form error is small.

[Actual two-jet evaluator](https://github.com/Rogerhu12/math-research-public/blob/b3db858c9562c1ab42878341292282f0751ca72a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b3db858c9562c1ab42878341292282f0751ca72a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49200369062 and [Normal-geodesic evaluator](https://github.com/Rogerhu12/math-research-public/blob/f466d63335f73af5f9b3aab537e1e12ad2086ba7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f466d63335f73af5f9b3aab537e1e12ad2086ba7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49198390527.

The paired-point implementation was checked against the full tensor-product position evaluator at thirteen independent interior sites. For both fields the largest difference over positions and all spatial derivatives through order two was 1.7763568394002505e-15. There is no interpolation of a sampled curvature field in the geodesic calculation.

On thirty-seven angular sites of the genuine geodesic waist, the middle field has Gaussian curvature between −.7946469760402437 and −.004974030278551334. The initial field has values between −.7925263698749061 and .08047993732008289. The geodesic curvature of the waist is zero by its reflected geometry and in the calculation. These are substantial variations of the intrinsic curvature scalar along that same curve.

Any intrinsic isometric circle action transitive on this waist would preserve its Gaussian curvature. Thus an exact such action on either induced metric would require equal curvature values there. The finite calculations supply evidence against that identification. They are not an interval proof of a universal absence of Killing fields, and do not exclude a different nearby comparison metric. A small relative error of first forms controls neither their curvature nor the curvature derivatives.

The geodesic integrations launch the unit intrinsic normals at thirteen and, independently, seventeen waist angles. They propagate the actual Christoffel symbols and the scalar Jacobi equation J''+KJ=0. At intrinsic distance s=1.0, the thirteen-angle middle-field run has K from .087722643 to 5.296749111 and J from .707525888 to 1.318777404. At s=1.6 it has J from .021162865 to 1.021289233. Both fields trigger the stated J=.02 termination before the full requested window. The seventeen-angle calculation gives the same strong angular variation, with different extrema because it follows different rays.

The largest reported unit-speed defects at s=1.6 are 8.05e-7 and 1.52e-6 in the thirteen-angle runs. The ODE error requests were 4e-9 relative and 4e-11 absolute. Those requested local tolerances do not give a rigorous global enclosure. No comparison of the two sets of angular extrema is treated as convergence on an identical set of rays.

The direct report SHA-256 is dc553798eb86808dcbc57193eca204691fc79ee8f955b2c1b0f28a16595ad9a5, with archive 16712362315 SHA-256 b2690681de1b220232049cdb9b6265cd46fdbd188707a9af0fe7fffb8b06c9aa. The thirteen-angle clock report SHA-256 is 2254fca408b9f0e7c936f908f855deb42c99e35f8986650fe8f9048d456a3227, with archive 16712297241 SHA-256 6da7b63bf98282a290ac5c10a36c8cf738d2fdd45940634104bbd7d31248db76. Its middle and initial clock arrays have SHA-256 18dcf0267e97683ef54ee450c11ed598423d247857ec653c01e434f3b788e69c and 42fc72ec8e422ad90f540f5a6ead0940f06061d7eec316728b0151e10e5f21b7.

The next static input uses the already proved compact odd resonance with a positive equator and two saddle belts. Its complete Cartesian half-sphere has a regular analytic polar chart, and the opposite half is fixed by the quarter-turn and height-reversal symmetry. The new computation varies actual positions and one radial metric at finite amplitude. It is an input search. Its changes of metric must not be counted as refinement with a frozen target.

## A complete alternating-height static input at finite amplitude

This calculation uses the [compact odd reference](../results/R940-a-compact-odd-resonance-between-an-elliptic-waist-and-a-regular-pole.md). The positive-equator construction and its small-amplitude existence theorem were already proved. The present calculation tests actual finite Cartesian positions, with a single radial comparison metric for each solved static input.

[Position solver](https://github.com/Rogerhu12/math-research-public/blob/d1b0ed832a5e615f44a89044928a0fa66e70965a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d1b0ed832a5e615f44a89044928a0fa66e70965a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49202457006.

The meridian coefficient has three smoothed finite blocks followed by a constant positive tail. The fixed smoothing width is .018. The odd linear mode is shot to the decaying tail. This gives q=.2523774500088842 and reference pole height 1.0001299384071058. Quintic radial splines are joined through their complete two-jets to regular rational polar powers. The horizontal frequencies are odd and the vertical frequencies even. Their parity at the equator enforces the quarter-turn with reversal of height on the reflected half. These constraints specify a complete spatially C² position map throughout the solve.

The angular metric component is fixed to that of the reference. The longitudinal component is the exact angular mean of the current longitudinal first form. The optimized residuals are its angular variation, the mixed first form and the angular first-form error. This makes the comparison tensor rotational. It also means that changes of that tensor during the input search are not fixed-metric refinement.

A first run without control of the spatial second derivatives reached a curvature constraint already at e=.02 and retained a relative error about .014. The revised solve penalizes all three covariant components of the Cartesian Hessian relative to the reference metric. Its actual continuation gave these working-grid values.

| Waist control e | Relative operator error in ppm | Focal factor | Four-label material lower bound | Radius upper estimate from sampled positions |
| --- | --- | --- | --- | --- |
| .005 | .159997766 | .820031306 | .012077982 | 1.000160861 |
| .010 | .591882466 | .848741043 | .024092742 | 1.000421844 |
| .020 | 8.32143414 | .865559861 | .041814762 | 1.008917550 |
| .040 | 2604.56584 | .994999973 | .087996516 | 1.004973362 |

Here the focal factor is the maximum absolute principal curvature multiplied by .2 times the largest sampled position norm. The origin is fixed by the imposed finite group. Twice the true maximum norm would bound the diameter, but the table only samples that norm and the curvatures.

The independent grid at the final .04 control returned 2610.894356 ppm and focal factor 1.0291469804, with the latter at x=3.39522220655, theta=pi/2 on the interior chart. Thus this final field has no tube certificate. The smaller rows have working measurements only, and the computation does not supply the macroscopic ratio.

The infinitesimal fitted position field has projected linearized strain 2.5061063e-5 per unit e on the working grid. This measures finite spatial approximation of the known exact mode. The directional derivative audit also retained the expected quadratic contribution of its finite probe. It is not a proof that the discretized mode is exactly in the kernel.

The saved static-1.npz at e=.01 has SHA-256 f3662657b2ea342e93b9d5ebb777180f19ae246414f6a6250683ea208612c0b9. The e=.02 and .04 files have SHA-256 990f11c51ee63981a0105e7e42e3c5535c8e9599b98cc1c76bee0a38af5de0f0 and aec7666f313f746581ecf019e43ebaa76089e5ccaf7919d76b4ecff1c64fd0dc. The report SHA-256 is ab767cec8a83b1c3129f11552bf04b2a3ae2ded986857083b4d857ada0df2f0e, with archive 16713895367 SHA-256 a38ad07c231573e4d971921d9cb8f779244fb6f8a1d93b8f6ad3930caf8bc84e.

The next continuation controls a physical four-label displacement away from the waist and includes curvature constraints on the actual field. This permits the waist coefficient to adjust. A completed static rotational input would still need an actual change of image and refinement with the metric and all physical parameters fixed.

## Continuation of the earlier jointly corrected seventeen positions

[Regularized continuation source](https://github.com/Rogerhu12/math-research-public/blob/c89bac8bb70e6cf2b28272b9cd02ee207ff312d9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c89bac8bb70e6cf2b28272b9cd02ee207ff312d9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49194046521 restores the actual thirteen-layer field from run 49190256813 and carries out twenty-four further joint Newton cycles. The fixed material evaluation has 858576 sites per independent position. Its requested radius is the one in the pinned parameters.

Only five of the twenty-four cycles accepted a physical update. The final pointwise common-tensor upper measurement is 32.142461357 ppm, against the pairwise lower measurement 32.140733150 ppm. The largest normalized principal curvature is 1.001402624858839. Thus this continuation retains a sampled focal violation. The first-position waist witness is 0.8962268342016957 and its sampled position radius is 1.493215722304726.

The printed final scalar objective 0.0001436339067349798 includes geometric penalties. It does not replace the relative operator measurement. The saved global-0.npz has SHA-256 698786e851bbded67baef19550bf1cb4e1a7e047a66237fdaf9530c9352edb7d, with archive 16713181864 SHA-256 c150d5dd9f19e5c8881aa511e4d9394d3fd6e7e5e84e0b92c527afbdc70f8956. The run took 4292.474 seconds.

This calculation does not certify the intermediate positions or a normal tube. It provides no refinement sequence with the original 142-piece metric held fixed. The separate strict certificates on that older movie and on the five sixteen-layer positions remain the current certified inputs. The new finite-amplitude calculation uses the complete alternating-height input described above.

## Finite-amplitude position seeds from other odd reference profiles

[Seed-search source](https://github.com/Rogerhu12/math-research-public/blob/f5a44ef021aa5821eeaeb24f472eb35d195c43f4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f5a44ef021aa5821eeaeb24f472eb35d195c43f4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49202726549 varies the six rates and phases of the three-block odd reference. The final positive rate is set by the actual decaying odd mode, and the complete polar position and all spatial two-jets are included. Each trial uses the physical field X+e dot X at finite amplitude. Its amplitude is selected so that the four-label lower bound divided by twice its sampled radius is .31.

Of 10000 deterministic trials, 3105 supplied admissible finite samples for this target. The best focal score measured was 1.544725253539870, with true sampled principal curvature 6.898133783446159 and radius 1.119668958325246. The actual finite position amplitude was 0.6856643180448034. Its rotational comparison error was 1.233197895918070. These values do not provide a thick static input.

The six best seed parameters were (1.923291207987222, 0.6611453314226756, 0.8839813037700264, 0.3772950756469832, 0.6293373333932023, 0.6505246724487924), in the order used by the source. The report SHA-256 is cf4247d70e8a2c8fb49db327491dfed083c4ae6975873a988064c6d5405f98b3, with archive 16713267708 SHA-256 70665e636b4328130ad34e4ebd7ac02db218769a733592955f729cd0ba3d003b. The source's end field contains its final sampled tail values for the last two components. No pole or finite-block endpoint assertion is drawn from that metadata field.

These trials use sharp coefficient blocks to screen possible inputs. Their joins need smoothing before they define C² surfaces, and the screening did not verify global reach or an exact rotational metric. Failure on this finite search is limited to these tested position seeds. The ongoing nonlinear Cartesian solve allows the full field and its radial metric to adjust.

## 实际离腰四标控制与主曲率罚项：较密独立网仍未过一 ppm

**可信度：启发式／数值证据。** 本轮保持交替高闭球的同一笛卡尔材料参数化和精确极点、腰部连接，改用 $x=1.3748898560724832$ 两镜点的实际位置差在参考线性位移方向上的投影作控制，避免把腰部某个系数当成全体位移。四个对称材料点的刚体对齐 RMS 下界是 $\sqrt{(|a|-|b|)^2+(|z_a|-|z_b|)^2}$；本次正符号分支中所控制的单位投影不大于这个下界。搜索仍允许静态径向比较度量改变，不是冻结度量的加密。

在相同 2849 个自由系数上加密工作网；对主曲率和包围半径的真实位置导数加罚，并从上轮 $e=.01$ 的实际位置场续算。[计算源](https://github.com/Rogerhu12/math-research-public/blob/c8012010699a2262fde252d55db01f8be768dc79/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c8012010699a2262fde252d55db01f8be768dc79/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49205773212。

| 控制投影 | 工作网算子误差 ppm | 工作网焦积 | 四标下界 |
|---|---:|---:|---:|
| 0.03 | 1.2702448 | 0.862738375 | 0.0300000038 |
| 0.04 | 13.934040 | 0.871149021 | 0.0400012141 |
| 0.05 | 42.887163 | 0.901853889 | 0.0500439298 |
| 0.06 | 431.65103 | 0.930120032 | 0.0600794820 |

最后一层 $0.06$ 的独立 115292 点检查得到算子误差 434.7443495176856 ppm，主曲率最大绝对值 4.592347526844951，采样包围半径 1.0126849097920476，焦积 0.9301202081913424。工作网与独立网的焦积这次相符，但这里只检查了局部焦点必要条件；没有据此声称整个管注入性或 reach。四标下界仅 0.06007813879822036，远低于全题目标。算法没有把达到曲率罚阈值后的较大度量误差冒充成功。

四层原生位置数据 SHA-256 依次为 `f60ea4ce4516e25f4008b8efc9135973113fe4b57f0c87bc5e51e4511cf06e0e`、`544dc7bf32eb19875b65db27fbc387306f28b58d67c6274da8a5b38f94b2c7c2`、`714f94dada007167b005fa9c69ff1c16b05eeff32f2e8b631f6c1425f48528df`、`f299cd65c727dc55dd754528492f0b74508726cb393f2f782c5b2e712fe6b5ed`；报告 SHA-256 `d4e74bf96021b73eac804bf25c56e87f8c4ec24af87d2d8f19cc88338fc50446`；archive 16715966156 SHA-256 5c13ba012bba3ffe59c6d48d5ec9f04cb7a09ec4d85c1c5a5cfc07e5957d5c27。数据仅留原生 Actions artifact，仓库保留脚本、参数与重算所需标识。后续改用同一完整闭球上的 Gauss–Codazzi 全域变量，直接处理曲率和极点条件，再通过框架积分核对实际位置的度量；不会以形式方程的小残差代替闭球位置检验。

## 整球 Gauss–Codazzi 变量与实际位置恢复的首轮计算

**可信度：方程恒等式已推导；本轮解为未闭合的数值近似。** 取前述旋转参考 $g_0=E_0(x)\,dx^2+r(x)^2\,d\theta^2$，搜索 $g=E_0e^{2h(x)}dx^2+r^2d\theta^2$。在角向与北向的正交架中写形算子为 $\begin{pmatrix}a&m\\m&n\end{pmatrix}$。记 $v=r'/r,\ w=\sqrt{E_0}e^h/r$，则
$$
K=e^{-2h}\left(K_0+\frac{r'}{rE_0}h'\right),\qquad
n=(K+m^2)/a,
$$
$$
a_x+v(a-n)-w m_\theta=0,\qquad
m_x+2vm-w n_\theta=0.
$$
这里 $a>0$ 是本次消元图的条件，不是对所有可能解的限制。径向轮廓 $h$ 在这一搜索中仍会改变，尚未进行冻结 $g$ 的加密。

极点采用原参考的正则半径 $\rho$。若参考极曲率 $\kappa_0=1/q$，将实际零阶形算子写成
$$
a=\kappa_0+\mu+\nu\cos2\theta,\quad
m=-\nu\sin2\theta,\quad
n=\kappa_0+\mu-\nu\cos2\theta ,
$$
则在 $h=h_2\rho^2+O(\rho^4)$ 中精确消去
$$h_2=(2\kappa_0\mu+\mu^2-\nu^2)/(2C^2).$$
这同时满足极点 Gauss 式和同一个笛卡尔二喷。其余模态至少以 $\rho^{2j-2}$ 消失，保证所用二阶位置连接条件；没有把任意这些有限展开声称为无限光滑。

位置恢复从真实极点共同切平面出发，积分 $F_x=sV,\ e_x=-smN,\ V_x=-snN,\ N_x=s(me+nV)$，$s=\sqrt{E_0}e^h$，并同时积分一、二阶角向变分。计算度量时用所得的实际 $F_\theta$，没有把它替换成形式上的 $re$。南半球只有在四分之一交换的赤道位置、切向及二喷条件满足时才能精确接上。

[计算源](https://github.com/Rogerhu12/math-research-public/blob/fce709b1488e45d9b51aa6299d0755edd7abeb40/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fce709b1488e45d9b51aa6299d0755edd7abeb40/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49209908375。零振幅参考的恢复度量误差 1.0433265362765931e-10，赤道二喷差 4.729116421402223e-10，与 ODE 数值容差相符。在混合形算子的第二谐波控制 $e=.01$ 下，65 次接受步后，工作网 GC 加权残差 0.0002120584637167156，独立网残差 0.00023620214674742793；这些方程残差不是相对度量误差。

恢复出的北半球实际度量误差为 0.000009995274234278662，实际主曲率采样上界 4.4950417855084766，采样包围半径 1.000000181368977。赤道位置不匹配 0.0000024572994599125764，切向不匹配 0.00000669140975089258，二喷不匹配 0.000014686722397789121。因此此输出不能当作题目要求的闭球；显示的候选四标 0.02176520663266627 也不构成达标证据。

分析 Jacobian 的中心差分缺陷 9.255203062275008e-9，但把已知精确无穷小模态仅拟合进样条后，线性方程残差达 0.014064352070799317。这一误差明显主导小幅计算，故下一轮在形算子中精确保留 $A=f\sqrt{1+p^2}Y$ 与 $M=f^2W$ 的已知一阶场及导数，只用样条表示非线性余项。不能把本轮有限离散残差当成新输入的几何障碍。

原生形算子状态 SHA-256 `00ed28d5c1cf805be0daa06d667e862a730428026ef55bbdaf324864ebb02417`，实际位置及角向二变分数据 SHA-256 `7fc914751719b600f9a0ab4320f3905ee5982870efe9a877bfb8324a9b71c99b`，报告 SHA-256 `7f4fb67d47775f2441c8c53679060f058acb28d0a2054e3f607206b0bfab4a38`；archive 16716451979 SHA-256 08c6a82b780143b2768723eb1e6bb38c45e66f5da1099c4fffbb51691d0f3209。

## 精确保留线性场后的结果与静态均模轮廓选择

**启发式／数值证据。** [计算源](https://github.com/Rogerhu12/math-research-public/blob/c6b3b126d119227c7e7141fddfde9166a582d8ea/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c6b3b126d119227c7e7141fddfde9166a582d8ea/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49210684970 把已知一阶场的线性残差从 0.014064352019808105 降到中心微分检查的 5.907441651740721e-9。但是在 $e=.01$ 的 80 次接受步之后，GC 工作残差仍为 0.00017909666400289058，实际恢复北半球的度量误差为 0.000011768122368037034，赤道位置、切向、二喷差依次为 0.0000033676523669701197、0.000015558460221606202、0.00003222215142621591。实际曲率采样最大值 4.5000887489585795，焦积 0.9000170725099018。这未得到宏幅或精确闭合。

完整径向均模和径向度量同时自由时，迭代已把 $\|h\|_\infty$ 推到 0.06120293482248252，后段只接受 $1/256$ 左右的步长。后续选择一个更有限的静态输入族：角向形算子的均模由精确参考的整体缩放与两个固定径向局部控制组成，保留其余角模和径向度量。这里是限制待搜索的输入族，并非证明任意解可作这种变换。正曲率、负曲率两处控制分别处理非线性回返，整体缩放允许极点平均曲率调整。

还修正了复核表示问题：带精确模态余项时，若在复核网重新拟合余项的参考样条，会改变有限表示。因此今后参考模态在与工作网、复核网无关的同一组固定节点拟合，复核才评价同一个位置场。本轮只引用工作残差和直接框架恢复值，没有把旧复核残差算作固定对象的严格上界。

新的实际位置恢复用赤道四分之一交换算子 $T$ 的投影设置零、一、二阶径向喷为 $P_+F,P_-F_x,P_+F_{xx}$，再以紧支于赤道正带的五次 Hermite 函数补足差值。三函数在外端的零、一、二喷全为零；在赤道的指定喷为单位矩阵。由此两半球位置函数严格 $C^2$ 相接。修正后的全部一、二阶位置导数重新用于度量、曲率和四标计算；任何新增误差都计入报告。

本轮原生状态 SHA-256 `ec25117ebc5185f206157ff169beeac9886a1d27fddce655b6b08e1178cfbd11`，位置与变分数据 `2b3962e8540d66a3cf75ec06f99aa1e818be67afb809c982ad8cfd2c3a687b87`，报告 `dc9064633e19f8bb7dc358a1c45c9dcc907eaf9abec50421ab226568646b9fa9`；archive 16716238999 SHA-256 dd1964ef16a91b6ae39f1251ba2e866806585bc70110540d2430e03912e57d7c。

## 有限均模输入的首个闭合输出及更换低极点价参考

**启发式／数值证据。** [计算源](https://github.com/Rogerhu12/math-research-public/blob/4c687395f047e35ef5880b9206558e3f0c4468f7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4c687395f047e35ef5880b9206558e3f0c4468f7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49212297944 在 $e=.005$ 接受 12 步后，工作 GC 残差 0.00008878018953522156，同一有限表示的独立网残差 0.00008974996724922457，$\|h\|_\infty=0.0009842876120625867$。显式赤道二喷投影后的连接差在三阶表项上均为零；恢复位置所算的度量误差为 0.0003175027533313343，采样主率 4.087203252312125，焦积 0.8174944790423941，四标仅 0.012110965251486843。该输入族的小幅计算仍未达到所需准确度，不能因连接修好就称为等距解。

原生状态 SHA-256 `c81996fcdcdf2629038566b5824e212ca67b8b5582ba938e55de9271e61f34d3`，实际位置、角向变分及赤道修正数据 `8ef8d420611aae544058769a7f108da06dd4446d39720688a35fdaad84d525ae`，报告 `0e0b4aa995d28f23746be83fef8edd816b9cb0cd5c80e45660f3c159fc35339e`；archive 16717137326 SHA-256 9af8ea690b4a5fca2d6ebf5b704f1a01918fb8fbedcab3e8cfb12feac888b65d。

下一计算采用[八个真厚参考球](../results/R940-eight-smooth-references-with-a-true-rolling-radius-and-the-polar-price-of-their-alternating-modes.md)中的第7组及其[极点归一精确共振](../results/R940-an-exact-alternating-resonance-in-the-seventh-rolling-window-with-polar-gain-above-12647.md)。原参考的严格界是 $D\le2.076$、reach$\ge.272$，只属于旋转参考；有限幅曲面逐个重新计算。取北极至赤道的弧长 $t$，$x=\pi/2-t$，其正则物理线性模态 $(u,w)$ 给形算子变化
$$
 A=\frac{3u}{r^2\sin\alpha},\qquad
 M=\frac{6(u\cot\alpha-w)}{r^2}.
$$
这来自逐项微分第一、二基本形式；在极点 $A\to2,M\to-2$。新参考的离腰四标增益超过 $2.5294$，极平均主率约 $.96545$，极点代价比原参考小得多。全 GC 方程乘以 $r$ 去掉弧长坐标极点处的表观奇性；极正则半径取 $\rho=t/t_c$，则 $h_2=(2\kappa_0\mu+\mu^2-\nu^2)t_c^2/2$。这些替换保留实际位置和二阶角向变分恢复，赤道修正后的误差仍全部计入。

## 第7参考的有限均模族与完整形算子续算

**启发式／数值证据。** [计算源](https://github.com/Rogerhu12/math-research-public/blob/a50ca8ca6f7bd6f411c46343878f869d68c63ce5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a50ca8ca6f7bd6f411c46343878f869d68c63ce5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49214460447 的旋转零幅恢复度量误差为 1.827429551326439e-13。在极点归一控制 $e=.01$ 时，三参数均模族的工作 GC 残差 0.0008341394181027042，实际赤道二喷修正后的度量误差 0.0005694967097870096，采样焦积 0.7718643261478699，四标 0.025466296708116728。实际位置层的三项腰连接误差为 [0,1.0587911840678754e-22,0]；这一修正没有把残余度量误差压到一 ppm。

状态 SHA-256 `a7508aae0b641c0b830ec178c02dc5dc1a6ee4e0c58011f722ea9279e73cf122`，位置及修正数据 `b482c5591a05ed8809d35f851d333f7b3b3ec6fab2fc44d73419919956d4ac1f`，报告 `430b0ce43e3641bbc2919046f9bdeef28dea53cbf8ecf3bb1a92190c6dd101ed`；archive 16718286529 SHA-256 0e975727c61d515d523eb6f241a2f195364b7407f9ca3966c863254b5f6c2e54。

此后同时做两种整球求解：恢复完整径向均模，以免有限输入族排掉需要的静态度量；以及独立求形算子三项 $a,m,n$，直接加入 $an-m^2-K(g)=0$，不再除以 $a$。在弧长参考中两条乘 $r$ 的 Codazzi 式是
$$
 r a_x+r_x(a-n)-e^h m_\theta=0,\qquad
 r m_x+2r_xm-e^h n_\theta=0.
$$
这样负曲带内的角向法曲率可以穿零。两极仍精确共用一个笛卡尔张量，实际位置、全部角向二变分、赤道修正和真实度量检查照旧。没有把改变未知量当成新解。

另检查各偶角频率的旋转参考回返。对角频 $j$，正则物理模态满足
$$u'=\sin\alpha\,f,\qquad f'=(j^2-1)\alpha'u/(r\sin^2\alpha).$$
$u\sim j\kappa_0t^{j+1}/(j+1),\ f\sim jt^{j-1}$。在交替交换条件下，$j\equiv2\pmod4$ 要求赤道 $u=0$，$j\equiv0\pmod4$ 要求赤道 $f=0$。将末端未满足量除以整个半球上的形算子模态最大值，可检查所选参考是否还有接近共振的高阶模态；有限频检查不替代全谱逆估计。

## Unrestricted angular mean and all three shape entries on the seventh sphere

The pole-normalized seventh reference and exact linear mode are unchanged. The independent radial checks now use the same canonical reference fit and the same nonlinear coefficients as the working solve. This section reports finite numerical evidence, not a rigorous tube certificate or a frozen-metric refinement result.

With the angular mean unrestricted, [source](https://github.com/Rogerhu12/math-research-public/blob/1764cf516d8031b61472b68a51510ce7a70ec7b3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1764cf516d8031b61472b68a51510ce7a70ec7b3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49215434052 produced the following actual closed-position checks. All position derivatives include the explicit waist two-jet projection described above; the metric is computed from the integrated position derivatives, not by substituting the formal moving frame.

| amplitude e | normalized Codazzi peak | actual metric operator error, ppm | sampled radius | sampled maximum curvature | necessary focal product | four-label lower-bound diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| .01 | .00001081165 | .4040163 | 1.03392995 | 3.66492195 | .75785451 | .02493577 |
| .025 | .00011802271 | 19.2310606 | 1.06853361 | 4.40291127 | .94093173 | .05347183 |

The corresponding maximum absolute radial log-scale h grows from .01289369 to .20162166. The second stage has independent Codazzi peak .00011844299. Both corrected waist jets agree to the displayed floating-point precision. At the first stage the raw position, first-jet and second-jet waist discrepancies are respectively 3.43e-8, 4.59e-8, 1.63e-7; the maximal correction jet over the full correction collar is 3.86e-5. The reference recovery itself has metric discrepancy below 1.83e-13. The first row is therefore a useful small closed-sphere approximation, but its marked amplitude is far below .3D and the sampled focal product alone cannot certify reach.

The angular return diagnostic gives j=6 a return divided by the maximum shape amplitude of .00415567628666; j=4 gives .8955244145 and j=8 gives -.8881994770. The diagnostic examined even frequencies only through 32. This finite calculation neither verifies an infinite-frequency gap nor proves that frequency six causes the nonlinear failure.

To remove division by the angular normal curvature, [the all-three-entry source](https://github.com/Rogerhu12/math-research-public/blob/8c512c8bd7040ebb98349b0294bbae3e5b6729cd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8c512c8bd7040ebb98349b0294bbae3e5b6729cd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49216025308 solves the Gauss equation and both Codazzi equations for independent a,m,n. Its regular polar leading tensor satisfies a=(kappa+mu)+nu*cos(2theta), m=-nu*sin(2theta), n=(kappa+mu)-nu*cos(2theta). In particular the search permits a to cross zero inside a negative-curvature band.

| amplitude e | Codazzi peak | Gauss peak | actual metric error, ppm | max abs h | four-label diagnostic | focal product |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| .01 | .00001244715 | .00006432913 | 39.329327 | .02255647 | .02528106 | .76818067 |
| .025 | .00003128600 | .00070811982 | 195.937237 | .25287446 | .06149067 | .82157132 |

The final independent Gauss peak is .00070803682. Thus merely freeing the third shape entry has not resolved the drifting radial metric or supplied a macroscopic candidate. Neither run is a search in one already frozen g: h is optimized at each amplitude. The following search restricts h to a few broad, smooth prescribed profiles while leaving all three shape fields free. That restriction selects a different input family; it is not a coordinate equivalence or a justification for discarding an obstruction.

Uncommitted numerical data are reproducible from the pinned sources and parameters above. Unrestricted-mean data: archive 16719378699 SHA-256 c92de0c482bbf999b7ae0b4a1d466fc6513d36bd763434070f5e4f90620052b0; stage states 35bd172a0b6bf87e91972a34827c176ea75c9f6d11c9cbe67edb7e874a8de0c2, e9a11055104ce89a60d332c9b223fd6d88371d9db04041db872b1338db0a7852; closed positions cbabfe6648db37180568e8644a328c0a2398192ed0ea45a52b117ab481c758a8, 37ae50c257e10a01e8eb24e3ec5da184756adae604ae18a86899647929cfb29e; report 0475a41da2ff3726094651e0955497fda7d3400eb1d543283a2374ad09f49daf. All-three-entry data: archive 16719467659 SHA-256 588a6eb71a7f34ebaf7a7f252e876b8e315cff52097637afa4a603b0680a73c5; stage states caa38e2eb226cf4ef3aec3156afdbf04880a49dd6d0f235cff8c7e9f9e4ecbfb, 7ee2349ad2764c5f8a4cd789b081c89b20fbc0d4cac7f77f033acb1d4ee18768; closed positions e65d3d4ba44584e6cb7c56842d7f86ff99629b422b66eb5cd008f5e98a3d2b28, 65a0d4f00c7846212a486d09e033118b777b9f915dae6c1c3409ce733647eb17; report 5af930246451f53e709376de652ff950897cbae19b1028c27dae84dcc0c71af5.

## Three prescribed smooth radial profiles still leave a finite residual

[The exact-profile source](https://github.com/Rogerhu12/math-research-public/blob/e2fd06e4d746cfc672e31c971ccffc3bdb6b5422/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e2fd06e4d746cfc672e31c971ccffc3bdb6b5422/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49219769238 replaces the free radial log-scale by three fixed C-infinity profiles and the pole term forced by the leading Gauss equation. The two interior bumps have centers/half-widths (.60,.205) and (1.12,.22); the third is a wide waist plateau. The pole term equals rho squared on the entire pole chart and vanishes smoothly by rho=2.8. These are evaluated from their defining formulas in both the PDE and actual-position recovery, without refitting them on the check grid. All three shape-operator fields remain free.

At e=.005, the normalized whole GC peak is 5.62187e-6 and the corrected actual-position metric error is 1.056792 ppm. At e=.015 they are .00021342463 and 41.675483 ppm. The latter independent GC peak is .00021693491. The four-label diagnostics are .01272230 and .03740346; necessary sampled focal products are .74057738 and .76760019. The larger-stage log-scale is bounded in the working grid by .02029267. The three metric coefficients are (0.023155300553556836, -0.000019657460507477574, -0.002862070481272289), and the pole coefficient is -0.0000025505016053288184. The restricted metric family prevents the previous large radial drift, but these data do not distinguish finite spatial approximation error from a nonzero nonlinear compatibility residual. They exclude neither this family nor unrestricted closed motions.

A direct follow-up freezes those exact metric coefficients and the pole coefficient, frees the amplitude of the nonaxisymmetric static solution, and refines the spatial shape fields. Keeping a fixed amplitude as well would impose an additional condition that need not hold for the frozen metric. Such a static refinement, even if successful, would still leave the macroscopic displacement, genuine image-changing time family and all-time tube requirements open.

Uncommitted data: archive 16721075625 SHA-256 d0af7c8a5f499be44067f919d148ed72b7329b8eeff27a969b195e1940b38bc1; states bf77646b390540ff753f790f41bdf33a902fb71b39d0d7ceea4216467e68eee1, 10d4ff519a9831c5edbd04e5eef10c923b09b654ed3b83cd017c8575dbb06ced; closed-position data 0480a480c9088c81c76cb3a3679eca5faa15eac5f14981acf46b532bfb1d491d, 4375c3aba96aba00a7e2d45dd0e4fcaeb7fc54fe5a9e77c6b85edd22b1ea6732; report 181a025c9b958dfa7e8b1924d614cd8b088a30d04ba6090d7b491a6cf1ae06f4.

## The frozen seventh metric does not yet show a converging static refinement

[The corrected frozen-metric refinement](https://github.com/Rogerhu12/math-research-public/blob/c2f6ab9e35069d60eac5e3123d9de29231f1efd8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c2f6ab9e35069d60eac5e3123d9de29231f1efd8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49221956694 reconstructs the old eight-term polar input with its own reference configuration, then uses 160 radial intervals and ten polar terms. The original 72-interval field has 2770 free coefficients; the refined field has 5314. The three smooth radial coefficients and the pole coefficient from the preceding section are fixed throughout. Only the nonaxisymmetric static amplitude is freed inside [.0075,.03]. Its Jacobian, including this amplitude and the polar mean determined by the frozen Gauss value, agrees with a central directional difference to 2.01e-9.

The fitted amplitude moves from .015 to .0144617937120. The working GC peak is .000169350571, with Codazzi .000042630368 and Gauss .000169350571; the independent peak is .000169360361. The actual position metric error after the full waist two-jet closure is 95.477759 ppm, with four-label diagnostic .036067813 and sampled focal product .764744143. Thus this refinement has not reduced the physical metric discrepancy. It gives no frozen-input convergence evidence. It also does not prove that this metric admits no suitable embedding: the finite nonlinear search and finite angular space remain limitations. The polar reconstruction mismatch diagnostic includes the prescribed fixed pole coefficient that is inserted by the nonlinear parameterization, rather than a change of metric.

Uncommitted data: archive 16720654757 SHA-256 c273eb7ec0cfbf16f18f3991564837c8d2c8e7c2deb22e820b08af5cfd05e5e0; state 1feed4fcd2d6039546dc1af4eba8192b08263f815b6178f4a48df6ac2221ca2f; actual-position data 91a60333548626dece66f8ab960b84cf0c4aab4c4cc9c3643c8be3a0cb190943; report aef5ce5c5e2a71b14d7fd631c7de440be4f2d98214cdee4566be7612288a496a. The first restore attempt stopped before optimization because it incorrectly used the new reference's polar order to decode the old state. The corrected source above uses each original configuration; this repair does not alter the frozen metric.

The next input is the ninth reference with smaller full-meridian linear curvature variation and separated higher returns. The full GC solver now also records every angular residual coefficient, so a truncated angular tail can be distinguished from a low-frequency compatibility error.

## The ninth reference exposes an unresolved angular tail

[The ninth-reference source](https://github.com/Rogerhu12/math-research-public/blob/fa0ccf52f25f6b774f8342f5b33f6e0bdd600080/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fa0ccf52f25f6b774f8342f5b33f6e0bdd600080/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49224187209 uses the exact second-mode root in (.090968854719,.090968854721), the ninth reference's original coefficients, two prescribed smooth interior metric profiles centered at .67 and 1.20, and the same exact waist/pole construction. The known linear field is still evaluated directly. All nonlinear shape entries are represented through angular frequency 16.

| control e | GC peak | actual closed-position metric error, ppm | sampled focal product | four-label diagnostic |
| --- | ---: | ---: | ---: | ---: |
| .01 | 1.87453622e-7 | .0047996123 | .769511318 | .019149176 |
| .03 | .000146004860 | 68.3542181 | .805491136 | .059976852 |

The .01 row has a small physical error, including the whole waist projection. It remains a small-amplitude sampled approximation, with no all-domain tube proof or full-time frozen-input conclusion. The .03 row is not a one-ppm candidate.

The new modal diagnostic identifies a specific resolution issue. At .03 the Gauss residual's frequency-18 coefficient has maximum .00009026519, and frequency 20 has .00003093932. Both are outside the represented nonlinear shape frequencies. The same coefficients on the independent grid are .00009029765 and .00003094167. The largest zeroth-mode Codazzi residual is .00000939113 near x=.37865, close to the left metric-profile edge. Thus the next calculation increases the angular range through 28 and adds local radial nodes near the profile edges. This does not by itself establish convergence: the nonlinear metric parameters must also be held fixed in a separate test.

The old maximum actual-position checks use the integrated theta derivatives and the explicit C2 waist correction. Corrected waist differences vanish to floating-point precision. At .01 the raw three waist discrepancies are 4.45e-10, 1.66e-9 and 6.07e-9. At .03 the last independent GC peak is .000145743229. The continuation changes its three metric coefficients, so its two rows are different input metrics.

Uncommitted data: archive 16721867434 SHA-256 a7021f5f14c1c1f110a42a828adfd8abf53846c962b31b63e05f85d8f182cbf4; states 25197e6c49bc03006447b40fff2739f65a51e80fe31418731ebaa88352efc839, bf5f674961a992d6c1491fa1282351ce459f7a69c875d45ee48e496de00f7fe6; actual-position data 7eb341635d1af3192126a8a4dfc496c76548233ab267dcbd4ea782f8b54e243d, 2193fa6c15eea80a81856b31443b1488585abffc0369f32e3f98aa82eeb85e3f; report ad84c453dc4a9833241ce2b8edb75de83cc0f0905e3cc28ca69c5a924806973f.

## One ninth-reference metric repaired with the missing angular modes

[The fixed-metric source](https://github.com/Rogerhu12/math-research-public/blob/b3aa1a5441bd971d0c4dc3a2821673ccd69e603c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b3aa1a5441bd971d0c4dc3a2821673ccd69e603c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49227382336 restores the frequency-16 .03 state and then represents the shape entries through frequency 28. It also inserts sixteen radial nodes at the edges of the same smooth metric profiles. The reference and the entire rotational comparison metric remain unchanged, including coefficients (-0.024804483503863144, 0.000003159077252478794, 0.018593234954351723) and pole coefficient -0.00001563263259224231.

The earlier 68.354218 ppm actual-position discrepancy falls to .696373866 ppm. The final static amplitude is .02998468617137, rather than the formerly prescribed .03: this new problem frees that amplitude in the fixed window [.015,.05]. It is therefore a fixed-metric static repair, not a demonstration that every input parameter and a whole time interval have already survived refinement. Subsequent refinement of this new fixed problem must keep the window and the metric unchanged.

The working GC peak is 8.27970084e-6; its Gauss part is 4.76902108e-6. The independent GC peak is 8.82392203e-6. The recovered closed-position checks give radius 1.04293836967, maximum sampled curvature 3.86158202496, necessary focal product .80547841229 and four-label diagnostic .05994483075. The uncorrected waist discrepancies are 2.24e-8, 2.11e-8 and 7.17e-8; the explicit correction makes all three waist jets agree to the printed precision. These remain finite sampling and numerical ODE checks, with no all-domain reach certificate. The marked amplitude is far below the required macroscopic one.

Uncommitted data: archive 16723818381 SHA-256 6b0ccfe69d87b00ddc38f75a6c3014860275f19207281b44850b724d17afe6e2; state 0c2547d53af890c40a15240d0313dadc271309f463b94a9035ff17bff4823b7c; physical-position data 67087d6f4eee70ced504c0b7712a5354e784459d2a9be0b92b9f19f3c4ce0172; report 0a471c675cb8ed324fbe16bef5be132193c2088b869849835f95e6fa7bb73609. The companion continuation is allowed to choose a different metric and is reported separately.

### Exact rotational background on the same ninth metric: 0.0654 ppm on the recovered static sphere

**Numerical evidence on one fixed metric and one fixed nonzero amplitude window.** The previous complete rotational metric, all four profile coefficients, reference shooting root, polar cut, and amplitude window $[.015,.05]$ are unchanged. With $g=e^{2h}dx^2+r^2d\theta^2$, the exact positive rotational background is
$
a_h=\frac{\sqrt{1-r_x^2e^{-2h}}}{r},\qquad
n_h=\frac{K_h}{a_h},\qquad
(a_h)_x=-\frac{r_x}{r}(a_h-n_h).
$
At the pole its common curvature is $\kappa_h=\sqrt{\kappa_0^2+2h_2/\mathrm{cut}^2}$. A polar anisotropy $\nu$ has the exact mean correction $\sqrt{\kappa_h^2+\nu^2}-\kappa_h$. The source verifies positivity of the entire sampled square root and uses a stable polar formula. These identities follow by differentiating $r_xe^{-h}$; they do not assert a global tube or a large-amplitude family.

The shape expansion now represents corrections to this exact background and extends through physical angular frequency 36. The meridian knots and ten polar terms are retained; the work/check angle counts are 81/121. Native restoration of the preceding 28-frequency state has polar parameter mismatch $1.12\cdot10^{-16}$. The exact axis state has Gauss–Codazzi residual below $2.7\cdot10^{-16}$, and the finite Jacobian's independent centered directional discrepancy is $1.38\cdot10^{-9}$. Its old reference infinitesimal field is not a kernel at the changed fixed metric: the recorded linearized residual is 1.4398, so that diagnostic is not reported as an infinitesimal flex.

After 23 accepted corrections the free amplitude is 0.029984730341606192, the working Gauss–Codazzi maximum is 8.556266270925497e-7, and the independent maximum is 0.0000011823923739954533. The actual reconstructed and explicitly $C^2$-closed Cartesian sphere has maximum sampled relative spectral metric error **6.538373111616387e-8 = 0.06538373111616387 ppm**. Its sampled radius is 1.0429383683575573, maximum absolute principal curvature 3.861582268013972, local focal product 0.8054784619761935, and the four-label witness 0.059944904245492696. The three raw waist-jet mismatches are 1.9706855591827832e-9, 4.35453329644675e-9, 1.5944350534313756e-8; the stated Hermite projection gives zero reported mismatches and its maximum jet correction is 0.0000023734227554139675. That projection is included in the actual metric and curvature evaluation.

The angular mean residual is reduced to about $6.3\cdot10^{-8}$. The remaining independent Codazzi peak is predominantly frequency 2 near $x=.43118$, while the Gauss tail begins at physical frequency 38 with peak $2.233\cdot10^{-7}$. These measurements give concrete radial and angular targets for further refinement. The largest native memory use is 8674 MiB on a 15983 MiB runner.

This improves the same-metric static sequence from 0.696374 ppm to 0.065384 ppm without retuning $g$. The amplitude is still an unknown in the fixed window, and this is neither an attained 0.3-diameter displacement nor a whole-time exact family. In particular material angular sliding of an entire static image gives no positive image discrepancy. The old certified 142-piece movie and five independent 16-layer poses retain their previously stated status.

[Exact-axis-background source](https://github.com/Rogerhu12/math-research-public/blob/ba9db1ea8bfc3fae790b1885d573f3ad0f2241aa/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ba9db1ea8bfc3fae790b1885d573f3ad0f2241aa/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49230464017; archive 16724498094 SHA-256 7ccbb4730362b34a439d9db7c72cdd824a3f7d238236d83affe64c138c25f59f. State SHA-256 `bf361850ab21aad2e55e4cce5ce72cf4a4eb57b4b681f3e77283ac934eb25280`, physical-position SHA-256 `667bdcffcd1ffee56446f376b60b46bc93fcaa26660fc839fd6c4c6a46d4a100`, final report SHA-256 `3cf0136165efb76bf2143fa678b07023bc151ccbe5fc2f242f3acca84b3d1fff`. The arrays remain in the native artifact.

### A different ninth branch with only one interior metric control

**Numerical evidence.** Fix the reference, polar metric coefficient $h_2=0$, positive-cap bump coefficient $0$, and waist-plateau coefficient $0$. Only the smooth radial bump centered at $x=.67$ with width $.30$ is free. Its support lies on the intended negative-curvature band. This is a search for a metric and a static realization, not a sequence at one fixed metric. The three shape entries remain independent; the exact polar mean is $\sqrt{\kappa_0^2+\nu^2}$.

With 14 harmonics (physical frequency 28), ten polar powers, the previous 112-interval radial mesh with prescribed extra knots, and separate physical recovery, the returned stages are:

| Prescribed amplitude | Free metric coefficient | Actual closed metric error (ppm) | Four-label witness | Local focal product |
|---:|---:|---:|---:|---:|
| 0.005 | 0.00030107787974351937 | 0.000149548009 | 0.00957163027 | 0.766453734 |
| 0.01 | 0.001214184629035441 | 0.000387969434 | 0.0191278664 | 0.769255971 |
| 0.02 | 0.00502905104348343 | 6.78625753 | 0.0381238318 | 0.779972086 |
| 0.03 | 0.012062403004424101 | 40.2157924 | 0.0568366934 | 0.789965564 |

The independent final Gauss–Codazzi peak is 0.00011911767466319492. The final Gauss tail starts at physical frequencies 30, 32 and 34, with maxima $4.861\cdot10^{-5}$, $2.788\cdot10^{-5}$ and $1.664\cdot10^{-5}$, beyond the represented shape frequencies. The work-grid minimum azimuthal shape entry remains 0.4494791074032472. This motivates checking the exact rational representation $n=(K+m^2)/a$ with a larger representation for $a,m$, rather than treating a truncated Gauss residual as a metric certificate. That chart is usable only while $a$ stays strictly positive.

The early stages require no waist or polar metric drift and have very small *static* actual metric error. The last stages fail the one-ppm target and the run stops before the requested large amplitudes. Neither the good small stages nor the different metrics between stages establish a continuous fixed-metric family.

[One-control whole-sphere source](https://github.com/Rogerhu12/math-research-public/blob/663530a1d595427873411a26d968e782a311bb14/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/663530a1d595427873411a26d968e782a311bb14/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49231360093; archive 16725496958 SHA-256 50f07b75d4cab66af50aa738b7747c9b6d572a565791da2829ac6da21ec3b189. The four state SHA-256 values, in amplitude order, are

`7a432849f22139e331e8abfd3df48465eed3257b6683bc9988b2c39ca88a5e4e`,
`1072ef56d6e66dde6028953ff370cc93cf1863bf996584281d13f26ae55970fa`,
`a192bfd53dec3d5896ed9c742802e3fb0e759a4c3d584296c5fe0ea765cae4a2`,
`a4891a0d6e628fbbb0f80866b228339e5bf7f0f60637bd336a5e801d2dc82ca5`.
The final position SHA-256 is `8b87bea6a699854283312a4e69d43ceadd6840b0a2dc0f16c2b1ad10f15376f1`; the report SHA-256 is `1633abb5dfccbe41b00a9896f80c5196b8601692274d6199590dde87c51f72f2`. Arrays remain in the native archive.

### Exact Gauss elimination on the one-control branch leaves a measurable Codazzi tail

**Numerical evidence, with the metric coefficient still free.** On the same reference and same one-control metric family, replace the independent third shape field by
$$
 n=(K+m^2)/a,\qquad
 n_\theta=(2mm_\theta-na_\theta)/a.
$$
The actual position reconstruction uses this same formula and its second angular derivative. The denominator is required to stay above $.025$ at the checked sites. The old independent $n$ coefficients are removed from the free variables; restoration carries the actual $a,m$ fields and the one free metric coefficient.

The 26-harmonic representation of $a,m$ has physical frequency 52. Starting from the preceding amplitude $.03$ state, exact Gauss elimination initially raises the Codazzi residual to .002516, exposing the differentiated omitted third-field tail. Nine accepted corrections give independent maximum 0.00005485391246411046, while the Gauss residual stays below $3.14\cdot10^{-16}$. The remaining Codazzi-$m$ modes 54, 56 and 58 have peaks $1.733\cdot10^{-5}$, $1.041\cdot10^{-5}$ and $6.597\cdot10^{-6}$; the next target is therefore still a resolved angular tail, together with the mean radial residual near $x=.38319$.

The resulting actual closed sphere has relative spectral error **4.061471041625117 ppm**, four-label witness 0.05683884779066848, local focal product 0.7899514318658373, and minimum checked $a=0.4501772294139262$. Its only free metric coefficient is 0.012050405340883842, with the other three coefficients exactly zero. The coefficient differs slightly from the earlier polynomial-third-field state, so the improvement from 40.22 ppm to 4.06 ppm is not claimed as fixed-metric refinement. The stage stops before larger amplitudes because the Codazzi maximum remains above the prescribed advancement threshold. All three corrected waist-jet mismatches are zero in the reported direct closure; its maximum physical jet correction is 0.001107649197091165 and is included in the final metric error.

[Exact-Gauss one-control source](https://github.com/Rogerhu12/math-research-public/blob/c0395f65ad2969589e50feb0ef5f4707ab0ac186/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c0395f65ad2969589e50feb0ef5f4707ab0ac186/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49233924777; archive 16726698865 SHA-256 f68893d5971ca558c16c6b01e57c9009ef5dc53a3c7d962e7665c095db2e7493. State SHA-256 `d2aa688b93a85d4e7b36bdb5837fb37a00beb4241af76688e183694ece5864df`, actual position SHA-256 `198e7a683ee0457cc14dca0da15d50675f0a8f1ad23710560309a4e0d0da413a`, report SHA-256 `30428a16b60605c5f4ab681895adcaaf1c352243cc0f47b854a186f9bfb3abc7`. Native peak memory was 8047 MiB.

### The free three-profile 28-frequency branch reaches amplitude .04 but fails its accuracy gate

**Numerical evidence on a metric-selection continuation.** The source restores the earlier ninth-reference amplitude $.03$ state, allows all three smooth profile coefficients and the exact polar compatibility parameter to vary, and uses all three shape entries through physical frequency 28. The fixed-metric sequence reported above is a separate run and does not use these retuned coefficients.

| Prescribed amplitude | Actual closed metric error (ppm) | Four-label witness | Local focal product | Accepted steps |
|---:|---:|---:|---:|---:|
| 0.03 | 0.7997833577 | 0.05960307230 | 0.8033417544 | 100 |
| 0.04 | 51.23285249 | 0.08236223431 | 0.8287981369 | 45 |

At $.04$ the final three profile coefficients are [-0.04093259360495579,0.00016415069820607022,0.03205986810068022]. The polar mean and anisotropy are 0.8523493624775068 and 0.08597881266476722; the saved full coefficient vector also fixes the polar metric coefficient exactly. The minimum checked azimuthal shape entry is 0.4385910811560357. The independent Gauss–Codazzi maximum is 0.00013576906566806655. Its largest Gauss tail coefficient is physical frequency 30 at $5.774\cdot10^{-5}$, followed by 32 at $2.810\cdot10^{-5}$. A mean Codazzi residual $1.453\cdot10^{-5}$ remains on the positive cap. The last actual waist projection has maximum jet correction 0.001217957675262421; it is included in the metric computation.

The requested larger amplitudes are not produced after that failed gate. This run gives a higher-amplitude static starting state with local geometric slack, but neither an admissible whole metric nor the required displacement. Further work must change the represented fields or the input; repeating this same frequency-28 fit would leave the measured tail unresolved.

[Three-profile continuation source](https://github.com/Rogerhu12/math-research-public/blob/175926d3922fbc97e4bfd35300b56418eda08f98/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/175926d3922fbc97e4bfd35300b56418eda08f98/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49227373334; archive 16726852539 SHA-256 5d424c418dc6c1f92eae5eaa7de8c54d1846352286b4e3deaa817754867fb412. State SHA-256 values are `37ba45f753a6e4f967b08dc22043da2902043fa17dd0af911848d6e57c77d9a4` and `4854ba1edfc0c9e0c1945fddef99a2abb5114b202512d306f4cec5077535fa86`; the final position SHA-256 is `34e7e0d9c1c2c2913e9ecbc480f23c09225edf648495ee29baf05c86cbdee5c1`, and the report SHA-256 is `297c392b123bba36d8b003074540f58a561c5262ea00b2c8c43d271c7605f480`.

### 2026-12-14: the identical frozen ninth metric reaches 0.007534 ppm in recovered closed positions

[44-frequency source](https://github.com/Rogerhu12/math-research-public/blob/ed3ec2615e41f6d7128b0e0e751550982b45cf73/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ed3ec2615e41f6d7128b0e0e751550982b45cf73/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49232265548. This is the next refinement of exactly the metric parameters and fixed amplitude window already recorded above; neither the prescribed metric nor the window changed. The representation now has angular frequencies through 44 and retains all previous radial knots while adding 32 midpoints in the independently located residual bands. This is still a small static construction, not the required macroscopic continuous family.

The actual amplitude after solving is 0.029984739798969682. The work residual is $4.7529311979670813\,10^{-7}$; the independent grid gives Gauss–Codazzi residual $4.5107987176484486\,10^{-7}$, including Codazzi $3.979332609250894\,10^{-7}$. These are integrability diagnostics. After integrating the position and its material variations and applying the same explicit $C^2$ waist projection, the **actual** relative metric operator error on the recovery grid is $7.533650180152996\,10^{-9}$, or **0.007533650180153 ppm**. Thus this fixed-input sequence has the actual recovered errors 0.696374, 0.065384, and 0.007534 ppm.

The largest sampled radius is 1.0429383670414367, the actual sampled principal-curvature bound is 3.861582295747767, and the local focal diagnostic is 0.8054784667446597. The four-label displacement remains only 0.05994492607705416. None of these sampled statements provides a global reach proof or the missing macroscopic displacement. The unprojected waist discrepancies in position, first derivative and second derivative are respectively $1.0804606098702152\,10^{-9}$, $1.0750411741367039\,10^{-9}$ and $3.936317216624019\,10^{-9}$; all three corrected discrepancies vanish by the imposed Hermite projection. Its largest sampled correction jet is $2.629251509844721\,10^{-7}$, already included in the reported metric.

The remaining main residual is radial rather than an unresolved high angular tail: at $x=0.38328290079728017$ the second angular mode of the second Codazzi equation is $3.706886744832907\,10^{-7}$, and at $x=0.3842635862352595$ the Gauss second mode is $3.1663628201336927\,10^{-7}$. The first omitted Gauss angular modes 46, 48 and 50 have maxima $1.5737172018331132\,10^{-8}$, $6.68196946766689\,10^{-9}$ and $2.9100929275531016\,10^{-9}$. A smaller mean Codazzi residual $1.3785739038717717\,10^{-8}$ occurs near $x=0.3201208002150203$. These independently located bands specify the next nested radial refinement.

There were 23 accepted steps, 2364.835 seconds total and 9944 MiB peak memory. The following hashes pin this finite computation:

| Object | SHA-256 |
|---|---|
| coefficient state | 037842cb103311bae57177c9683c71099e24a2538d6a2ba2cb5006f6ff620c42 |
| recovered position archive | 26d365af4e15874cd9b7fe3db2a0e0c3b92309e83dab5f16b58070ec068b0d99 |
| report | 8b221902372f70c8065f1741272afb9622877d1a847f6f18f9516cb80f4362ee |
| artifact 16728345859 ZIP | 7bd8425bb219f301753d859c7529557fafd8adc79cc28146aff84193bc5acd49 |

The next run keeps this exact input and restores this verified state. It adds knots only at the remaining radial peaks, extends through frequency 48, and checks on a different angular/radial grid. Separate work continues on actual large motion and whole-time geometry.

Further fixed-input refinements and the larger-amplitude continuation are recorded in [the continuation note](./R940-fixed-metric-refinement-and-large-closed-sphere-continuation.md).
