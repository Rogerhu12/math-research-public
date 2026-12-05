# Equal-length meridians on the complete 2228 world

Taipei, 2026-12-05. The two exact archived inputs, SHA-256 2286d5e9… and 2228f6f4…, are restored in the workflow from artifacts 15776480436 and 15788110867. The original M42/5 conformal residual was .005441973 with curvature–diameter 9.999392.

Eight-point Gauss on each native knot interval and 81 material angles gave shoulder lengths 1.827184583–1.848440945. A curvature-field donor drove the two end jets exactly but raised curvature–diameter to 16.3141 at (t,u)=(.52,0), where its normal radial second derivative was −8.94590. True cap geodesics reduced the arrival spread to .00080993 at 49 angles, but their Jacobi angular Gram deviation reached .30010.

The new fit follows the fixed polar potential’s orthogonal rays U(t,q), tapering to the literal cap longitude. It multiplies the physical X(t,U) by 1+b(t)[sum z_jk(2t−1)^j cos(2kU)+lambda(q)], b=[4t(1−t)]³. Both complete end two-jets and four mirror marks persist. Each ray’s length is the integral of |S0+lambda V|. Its scalar Newton solve uses target 1.82693. World coefficients, angular lambda and one radial reference metric are then frozen.

The local M16/2 pilot used 33 design angles. Its length response was 1.433–1.692 and design spread 2.44e−15. At 65 independent angles the spread rose to 2.96e−6, fixed-reference Gram to .00953020 and curvature–diameter to 10.005723. The four-mark ratio was .20195987 and 70,477,998 true near ordered chords gave finite radius upper estimate .10006675D. This fails the curvature and Gram targets. A separate zero-shear transport on the initial pure arc gauge raised sampled Gram from .01477 to .30513 through its angular scale.

The formal run promotes an independent 98-angle physical curvature grid to the constraints and checks 129 angles and 401 radial levels. Its actual result is recorded below. The exact command after the two archived inputs are restored is

```sh
python "$TOPIC_CODE/c9e73f4a_constructive_rayfit.py" warm/source.json warm/shape4.json output/maps --M 32 --factor 4 --nt 109 --nq 65 --nd 3 --nm 11 --steps 10 --trust .00045 --equal --guard --holdout --normal
```


The same fixed world is also audited in its true latitude arclength clock. Writing w=|X_q|, ell=mean(w), f=<X_s,X_q>/w and theta=integral(w)/ell, put y=f-ell*theta_s. Relative to diag(1,ell^2), the full Gram error is [[E-1+y^2-f^2,y],[y,0]]. The code retains the actual E-1, including the held-out residual of the frozen lambda. It calculates y both from analytic G_s and from the true latitude curvature identity y_q=w(alpha-mean_w(alpha)); no spatial differencing of the clock is substituted. Both saved target metrics are independently frozen for the final audit. These are diagnostics, not an assertion that either clock has passed.

Solver19810B SHA256 245a56fb01c7b12da998afc024b2dce2aad0896accf5d05a36865c537646e757; workflow6587B SHA256 6f770bc3eb6341d2a1a47c54792cc2f0d7b564780d7a702f056ebe85ed220918. The saved rays file explicitly labels the initialization-only length as initial_length; the actual final lengths and errors are in the final numerical reports.

## Actual formal result: four accepted world steps

The published source was committed at c1bf0c926f89cc509a1eb3900054062112c1007f. Run 47433280165, job 145391840973, artifact 15894905948 completed. The root session read the complete official job log, every scientific row and the output manifest. The ZIP below is identified by the official artifact digest, not an independent local rehash: 419670 bytes, SHA-256 50b029660b463df5fb36ac2d7e4533e4d1ac806fc2c0104f7ce54814da8fe780.

Four actual world steps were accepted; the last six only reduced the trust radius. Training Gram was .008694638166352981 and sampled curvature-diameter 9.99699902968033. On the independent 129-angle, 401-latitude audit, with the physical world and angular lambda frozen, Gram was **.008706564373660797** and curvature-diameter **10.000433367628405**. Dsample was 2.5671735259312323 and the material witness divided by that sampled diameter was .2019359811397761. This is not a proven material ratio using an upper diameter bound. The actual meridian lengths were [1.8269295162858479,1.8269299338832463], spread 4.1759739843882926e-7.

The separate frozen latitude-arclength target gave full Gram .01707355998184536, |y|=.016944507347634512, |f|=.01318251555199265 and |E-1|=5.046857345369915e-7. The two independently derived y formulas differed by 1.921320661568693e-6. The smallest angular speed was .9959330955 and the frozen angular reference discrepancy was 5.92536e-5. Thus neither clock meets the target; equal meridian lengths alone do not solve the other two metric equations.

The actual normal screen examined 111539560 ordered near chords and retained 81822. Its finite radius upper estimate was .25685215725266836, ratio .10005251092619313. This finite positive chord screen is not a reach lower certificate, and the independent curvature already fails the necessary sampled bound.

| Actual output member | Bytes | SHA-256 |
|---|---:|---|
| equal-rays.jsonl | 7947 | 17d3210e6d8d523cc468cda928a77db351d15d7e709fc340cfe22752be6050d4 |
| maps/field.npy | 86456 | 1c35704d2b1716241e0046c5b410c4f52c3b5e91420737151e6c02bdacad755c |
| maps/latitude_metric.npz | 3160 | 07d3a77850ca095a382d89afb13f7278703d3a5f9074d34133d97dc0fca08a5c |
| maps/metric.npz | 5650 | 404d4bb88cf5f399db20e1a6255546063abc26236ecf73da73e800940ea3a21b |
| maps/physical.npy | 416 | bf5bfc1298b94b16d261e958c725c2cff2f9e45fde02e6e92df5599838577369 |
| maps/rays.npz | 353400 | 9afa9d0b2ce91c2f273d6d9b4c81bf1d0fc880f8475433d2bfe9820749ece78d |

The complete parent is retained for a joint genuine world, angular-coordinate and radial-metric solve. No frozen-input solver refinement, full all-time metric bound or complete thickness claim has been obtained by this run.

## Joint angular cone and actual world continuation

The next solver starts from the six authenticated members above, using the actual field.npy, physical.npy and metric.npz from run47433280165. It alternates five angular/reference steps with up to four actual physical world steps. On each fixed world and latitude, the unknown periodic angle and positive inverse radius satisfy the exact second-order cone pair. The fixed-world latitude floor is retained; finite cutting-plane failures are not called impossibility proofs.

The physical linearization now uses the actual two eigenprojectors of the normalized Gram tensor at each active station, frozen during the finite-difference derivative. Nearly repeated eigenvalues also keep four fixed Rayleigh directions. At the starting tensor, their maximum is checked against the genuine spectral norm. Each trial rebuilds the whole physical world, solves its equal-length response and recomputes the independent curvature wall and actual spectral objective; the angle coefficients alone cannot count as a world step. All world, lambda, angular and radial metric coefficients are finally frozen before the independent 401 by 131 evaluation.

A small local true-parent test reconstructed the actual spectrum .01642082886403070 by 379 projectors to .016420828864030703. The worst-station central derivative agreed with the direct eigenvalue derivative at h=1e-7 and 5e-8 (.1940270624 and .1940270938). Three small cone steps reduced that coarse peak to .014388095; a nonzero world step then gave .014385943, coarse curvature-diameter9.994882. This checks a real physical direction and the projector calculation, not the formal full-resolution outcome or a continuous certificate.

New driver computations/c9e73f4a_constructive_conefit.py:10757B, SHA256 c13ec49e41bb2e45eba64cfd0835bb1a61d1b80a9c45924ae70c566a15736371. Shared c9e73f4a_theta_cone.py remains4357B SHA25678e2d486979eda998074e8768fb78bd15b6ed5cd1ce6e454ef1422f06e2a2fd1. Workflow .github/workflows/visible-larger-c9e73f4a-theta-cone.yml:7506B, SHA256 a144cf0a2d2e5d59346e0d412843625c392f865f4467d8ba1bd20ac822c22dfe. The exact entry is

```sh
python computations/c9e73f4a_constructive_conefit.py warm/source.json warm/shape4.json warm/fitted output/maps --nt 109 --nq 65 --phase-radial 16 --phase-modes 14 --rounds 5 --bisections 8
```

The formal result is pending. Original2228 geometry certificates do not automatically transfer to the changed world.

## 完整混合纬线、真实世界与矩阵锥联合续解

2026-12-05。新增完整源`computations/c9e73f4a_constructive_mixed_cone.py`，15378B，SHA256 `b15144a87235ae41ca9d19f863ae000bda470155a56bd88ad7a02d7d803e4b86`。在原65条真射线、Polar32/4和36个物理系数上，联合22个纬线系数及76个角钟/参考系数，直接约束完整2×2张量的两侧谱锥。五个真实联合世界步预算，每轮重解等长响应并保存完整step*.npz；最终同一world/lambda/leaf/phase/reference冻结后另219×131射线、401纬线独核，并作真实有限法弦检查。

工作流`.github/workflows/visible-larger-c9e73f4a-mixed-cone.yml`，11698B，SHA256 `5637e73cef0e0a16088b8f615f9f933c58b3980dfed356364fef7084e6320d8f`；唯一design26臂、clarabel0.11.1，完整入口为

```sh
python computations/c9e73f4a_constructive_mixed_cone.py warm/source.json warm/shape4.json warm/fitted output/maps --rounds 5 --bisect 5 --levels 131 --leaf-radial 3 --fine-nt 219 --fine-nq 131
```

若此前47442378323实际success，额外以`--official warm/prior.npz`接其真实design.npz，核官方ZIP digest、run/commit及完整成员SHA；否则明确接已认证47433280165。physical-lineage.json记录实际选择，不把未返回父写成已返回。新叶重新初始化角钟，不冒称继承旧角解。离线期间合并的新18叶方向尚无完整运行结果；此前局部.006251只是前身诊断，不能替代本次正式回执。

严格倍率消费者`computations/c9e73f4a_ray_mark_bound.py`2467B，SHA256 `543459890cdec0d90761cd9b792cc36ec0f5657991351193e59e4070dee56353`。它把真实保存的z/lambda二进浮点作为精确有理数，经Chebyshev→Bernstein和四层dyadic细分，严格包住整域径向倍乘；奇经向权取11901/50000，平方严格大于6⁶/7⁷，偶权27/256。由原R1311的整中心球径和不变腰/帽标给新D上界与材料商下界。always步骤只取实际最高编号checkpoint并记其SHA，无保存明确报告；不足即保留失败，不猜通过。

该界以真实射线q在整个肩部良好定义并有C²闭合为前提。需要独立严格验证原式分母Gξ_t−Fξ_u>0及镜缝/真帽接口；正倍乘和采样正Jac本身不支付这些条件。新世界reach亦未从R1311继承。正式返回后继续未付整域Gram、固定g真精化及完整共同材料网格。

## 正式mixed五步真实返回（2026-12-05）

[47450771987](https://github.com/Rogerhu12/math-research-public/actions/runs/47450771987)/job145451659404，提交88016400a9cdb8aecd5686fd64fe0bc4db6fbc04，success。根已实读全部科学行、实际lineage、精确标界及完整manifest。实际父是47433280165；47442378323当时仍in_progress。五次真实物理更新均接受；第2步以曲率改善付出小幅Gram上升，不能称每步Gram单调。末训练.0056684783962030775，独立219径/131角与401叶的冻结谱.0060859055866225，峰在叶.9775/角.2537440220；定向最小.9971638653、逆径最小.9991242145，独立两式差5.5173e−7。

真实独立Dsample=2.567061459838477、数值κD=9.998088087087481；115522881有序近对、83478留点，有限法弦上界/D=.1000458235060926。这仍不是reach下界。严格有理倍率消费者对实际最高step5给整倍乘>.9950723684、整个D<2.57837301373、四标商>.20105882944；三条显示不等式已按实际大分数交叉相乘核验。射线全域C²/正向性须与下述独立证合用；全部候选仍远未过Gram/固定输入精化要求。

工件15902443282，65777B，官方ZIP SHA256 `af269df5e0f976e9f99a0d336a841839b199cf3c26e565372ad1fe16f32e42ad`。Python3.12.16/numpy2.5.5/scipy1.18.1/osqp1.1.3/clarabel0.11.1；实际topic199979432B。完整成员：

|成员|B|SHA256|
|---|---:|---|
|exact-mark.json|1080|724f128e661cc3079306f13c014852bfc21822122d542725eb7c1269c3a765fe|
|input.json|288|a2c34b920bcfb5cb871f442c05959b324c4aaee178b2b1e9e1d6d07d763620fd|
|maps/step0.npz|13272|4136a996475cc650a43fd94305c4feec7d5356c69d9747aca1cd5cc14fb2c23d|
|maps/step1.npz|13272|ff4ad28c74ecea184e723fa89eb93d856a0989650d2fb82d5e06a51a892f4b57|
|maps/step2.npz|13272|c8b822376f4854d4cb607e9eae92bab8244ab002cfbb92190340eb54d0545834|
|maps/step3.npz|13272|7f76b9d028e05659e75a1e37cc5ca8735af0fbc6a57aeed350b32f864009b46e|
|maps/step4.npz|13272|005fa2e3976648515aed350f3c04e720365b9246cc8d4d4eda9fbcb16bfa5db3|
|maps/step5.npz|13272|c9cfd21b7e98c5e3d84849a149c7e5f7bcf892dc4241a3b4bbba5a9fd49012e3|
|mixed.jsonl|8727|0d0da36b1c12eaebd876fdad5edf8906c90b8618b1e32a3b27c98d06a051a6ea|
|physical-lineage.json|126|83b28779aecb1f00d6ebb230df5f08cc039a0d13a2aec10470d9fc9075073014|

后继只能接实存step5的c9cfd21b…，把真实偏网峰纳入新完整世界/叶/自由参考锥，不重跑旧首步为新结果。

## 原始全射线的独立有向证入口

新增`computations/c9e73f4a_ray_flow_bound.py`3556B，SHA256 `04d84e198fa235a9567742acafeec766514f06fa4ba7e662d3c24d538045539e`；workflow `.github/workflows/visible-larger-c9e73f4a-ray-flow.yml`4788B，SHA256 `0474266b076c1f4ef9f435d850791dc8e40ce74152becfdf9bfc29d72f0575dc`。固定原2286/2228及真正1c357… Polar32/4场，所有原ZIP和成员逐项核验。分母D=Gξ_t−Fξ_u与G在全部原生/Polar/帽径缝、完整角域分盒；四次样条按精确二进有理输入de Boor→Bernstein，三角及世界区间复用R1311源，检查每个端点有限有序。先192角×3径子片，不足再384×6，实际完整stdout/错误/成员SHA存工件，公开结果待返回。

若此D、G整域严格正，源码射线速度V及V_t,V_u连续、V_uu分片有界；变分式U_q=exp∫V_u>0，U_qq由含V_uu U_q²的线性积分给出，固定径缝由有界收敛处理，U_tt=V_t+V_uV与U_tq=V_uU_q连续。镜轴V=0，腰V(0,u)=0、真帽邻域截止V=0，故逆q在完整镜肩C²且与两帽闭合。正径倍乘随后继承R1311全局方向图嵌入；该论证不替代混合叶坐标的整域正Jac或新reach。

## 原始射线全域严格证的实际返回

[47452750690](https://github.com/Rogerhu12/math-research-public/actions/runs/47452750690)/job145458443318/artifact15901849755，提交d70be0b84c5e1eb847125d5ef53810701ff37182，实际success。根实读完整科学行和工件manifest：192角×594径子片，共114048闭盒全部通过，首次192/3已成功，无需384/6。全域分母 $G\xi_t-F\xi_u>0.1424778858549592$，$G>0.007080182026523479$；最弱盒 $t\in[.9976190476190476,1]$、角126，包括真实帽截止邻域。Python3.12.16、numpy2.5.5、mpmath1.4.1、scipy1.18.1、osqp1.1.3。故上节射线变分论证的假设已在真实2286/2228与1c357…场上支付；它仍不支付优化后的混合叶坐标全域正Jac或新世界reach。

官方ZIP1641B、SHA256 `8796489247e565b2a2484e0289c86a6ccaf866d0e7bffd1331bcede4b9e20f51`。完整三个成员：attempts.json97B/SHA `68c12101e437ff784204c1f4e2248c5eb9f8d3a25a25ef3f57b2563277d6c3f3`；flow-192-3.txt479B/SHA `527d97441e55afc28c0df4231baeba8b10f869cf4cef37e98530fb39d15a914d`；inputs.json950B/SHA `d250b2008fa5622fbd74479050d8d9c963d9c7734e3c5ea55883ecd922d83ca7`。

## 原腰两轴的精确有理曲率：旧整二阶族的结构排除

这兑现R1309已登记的曲率检验，不是重新登记一个抽象定理。完整消费者 `computations/c9e73f4a_waist_axial_K.py`，1576B、SHA256 `66a0542377de8643e9370f1714beaeea84e4c70127cc444faa9bdfe8b9863050`。唯一输入为原step3.json（42383B/SHA2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d）与shape4.json（5955B/SHA2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b），归档身份见R1311。根独立读取整源并于2026-12-05执行：

```sh
python computations/c9e73f4a_waist_axial_K.py step3.json shape4.json
```

所有B样条的二进输入转成精确有理数；端点二阶由导数样条精确de Boor计算。两轴的正弦/余弦及所有角导数只用0、±1，全乘积二jet按二项式展开，最后用
$$
 K=\frac{(n\cdot X_{tt})(n\cdot X_{uu})-(n\cdot X_{tu})^2}{|n|^4},\qquad n=X_t\times X_u .
$$
没有差分或有容差的符号判断。真实结果为

```text
K(0,0)=31089371207740692578562845115881812552299104883243847940977267386513977104113074176/3347825465926348732610893871482861157781496441469598769114261712416947326798484375
K(0,pi/2)=-906276394659953954335559709698707722718851581976646246139081793844823269424188358656/479069356749510694110383645602303498407669735653437038231358535168258939682596631225
```

即分别在(9.28643,9.28644)和(−1.89175,−1.89174)，均为大分数可直接交叉相乘核验；原裸面真滚盘极点K=0。R1309的三镜轴判据因而严格排除原裸面上的任意有效等距圆。对本节旧改形还可直接应用更弱条件：所有从$t^3$起的径向倍乘保持腰上全部空间二阶迹，而其指定材料作用把整腰当一条轨道。精确等距的圆轨道上内蕴K必须常数，两个相反符号已矛盾；改$A$、角钟、叶坐标或仅加密并不改变此事实。因此已准备的旧step5自由$A$正式延续没有启动。允许改变腰二阶迹的R1312新真柱与全肩联合求解不受这一排除。

该判断未给任意不同世界的$10^{-6}$数值误差下界，也不取消上面真实数值回执和射线C²证。此前严格>.20105882944见证来自**腰部**两组对径标；极帽上三个微小标只支付严格像差，不能互相混用。
