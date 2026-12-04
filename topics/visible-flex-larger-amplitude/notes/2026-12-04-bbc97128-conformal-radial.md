# 在两张真实闭图上沿径向改变空间形状

先前极点保角解已在两张实际球面上完成，两坐标均放开后，等势圈采样的最大相对因子差仍约 .01109、.01216。此次用同一批冻结源和真极盘，实际改为 X_new=(1+f(t,u))X。f 取三次样条及 cos(2ku)，北端至真极盘时 f 和两阶导数为零，中央反射腰 f_t=0。首阶段四个对径材料标的 f 恒为零，另有允许腰部其余角点移动的自由行；下述自由腰续行才放开这些端值。原世界源上的滚盘、四个腰点和两镜对称可从公式直接复核。

每次设计步对完整世界度量求极点归一的调和 ξ，并以帽 DtN 延拓到整个极盘。对每个实际空间系数解同一椭圆刚度矩阵的线性化方程，再扣除真实等 ξ 标签漂移。只去掉每条圈的径向均值。几何约束对实际位置、世界两jet、支撑及两个主曲率求导，四组向量有限差分与独立重解完整调和的两档差分均在首步检验。真实线搜索每个步长都重建全图、重新解 ξ、检查采样曲率与材料，最高层另以细坐标网独立求解。

新参数由两份有 SHA 的全图与输出的小系数 JSON 组合重放。有限层曲率及直径读数是采样量。此阶段设计空间度量可变；即便某一步改善，仍待固定同一个 g 的完整族精化、全 t 的嵌入与 reach 证明和若干全网格。

## 已实返的原图整面保角基线

根已回读 run47222733641，两臂均成功。design26/job144668949817/artifact15780454280，ZIP SHA256 8fb8c6c5f64eb31607e67181a1a805317a011fa9613fc1952545e9e87b3edc28（5366 B）；whole-conformal.jsonl 为5cffb123a126cd9677b42b3c680ece959d949c928b68389e858cb62f558068b5。M26/径倍率3的相对Ω²极差.011085543040816579，原生纬圈跨度.0005475789500624106，独立共轭逆度量误差.00023736595316593297，帽缝因子差.00009470385933174549。

support-waist/job144668950435/artifact15780309898，ZIP 9569e065a96b3285d0d33996b56d4f3def2b0480be433a55d541a2bbe0357f3b（5393 B）；JSONL fade6dcd1924d903ff799a3b779186098b8df8133efe985532b2f9f788de2723。同层极差.012159533236562181，纬圈跨度.0006272177415379554，逆度量误差.0005986347998757818，帽缝差.00009471067008925971。高层诊断仍有离散误差，故只作为选择真实形变的输入，不宣称严格非旋转度量或精确下界。上述差均非1e−6完成标准。

## Actual three-step shape deformation

Run47226602437 at commit4810df38fa0e4490089e6a2083ee88ca35a89b9f, tracked topic tree628ea7762acc28ef92eee555f77bd1edf7f74812, 199920117 B. Root independently read both jobs. The complete harmonic/shape directional checks are at most 4.9922e-8; all four real geometry checks are at most 6.0129e-9.

Design26/job144682433433/artifact15784282254: ZIP6634 B, b183c0c6318503d2ff92fc76ef1363979ef0dc77fb4b688bf9dd0e95305d9f41; shape3.json2183 B, 75927767a9189aa282907e2e2d5930791756e74beee9be3ae4aec64dd7bd384b; whole-radial.jsonl8066 B, d986381ba1a0909ab3d4028ae2464d0f87d86435615c5485a9efbaedad9d1b5e. Accepted fractions .65/.35/.65. Independent M30/factor3 gives angular conformal peak .008270989461466257, sampled diameter2.564062951163482, material/sample-D .20218095834181757, support/sample-D .09240078652513584, curvature*sample-D10.00079740589158. The independent conjugate inverse-metric discrepancy is .00366924138511477.

Support-waist/job144682433934/artifact15784660727: ZIP6614 B, 98cab59ff594720de71abfe16c0763061e4befac0adc59345b65c0bdec30af42; shape3.json2167 B, 2e040a901b4aaabb6e9ce1b9e2b28b967066a4ec8af21b6f9b7c00e27a56d3e9; JSONL8070 B, de74eda3bbc77bfae0377207c1521b59ec1aaf7ce4a8d602fdc46181b65a3305. Accepted fractions .65/.35/.125. Independent M30/factor3 gives conformal peak .00874846116486267, diameter2.5827516564478517, material/sample-D .20000124217097764, support/sample-D .10001663325786864, curvature*sample-D10.013171056857647. The inverse-metric discrepancy is .0016498226500731561. These are genuine spatial steps but neither candidate meets the target; the design metric still varies. Exact closed material meshes and same-metric refinement remain unpaid.

The next design26 step will use actual close-point normal-chord inequalities. The origin-support bound is sufficient for the earlier star-shaped tube proof, not a necessary condition for reach. No finite pair sample proves reach; it only prevents disregarding the real thickness obstruction while improving the complete isothermal equations. The shape knots and genuine coordinate discretization will be checked before interpreting smaller conformal residuals.

## Direct normal-chord continuation

新单臂从上述 design26 实际 shape3 精确零填至九角阶，保全部旧样条结点及四腰材料标。把径图的真实样条内节点加入调和有限元与求积，并对同一个起点用 M30/3、M36/4 重解独审。物理步对 Φ(p,q)=|q−p|²−2ρ|n_p·(q−p)| 的两端位置和源法向全求导。ρ 冻为本步直径预算的十分一，仅需检索 |q−p|<2ρ。纳入八份空间镜像及固定真极盘，每个采样源点按三种弦长和两种有向法曲率符号保留最险对。线搜索对密采样重新生成全部近对并报告最差。间距小于百万分之一直径的重合/近重合点单独排除以避免浮点消减，局部κ另审。这些有限近对给reach上界与代数约束；真正连续对角与其余全域仍需证明。QP还用真实等势圈的角极值差作凸上界，不再用支撑达到 .1D 作为充分门槛。

## 第二轮实返及曲率补步

4740740c6c6d4a33fccb0360684a4df2d91d5d26 的真实 run 47229147685/1，job 144691288805，artifact 15785793386，ZIP SHA256 37bba4a50643210b00c92de039797a6d189ea4359147e23841a42dd78b1e2c49。原形新增真实径样条结点后，M36/4 共轭逆度量误差 .00008518。四次真实空间变形后 shape4.json 为 3023B，SHA256 a14427710f06ca7c2d7a35415ee7f967b16c18ffee8961ce168db91552f27c5b；M36/4 等势圈幅差 .00588466，四标比 .2020619，κD 10.04115，28155675 个有限近对最小Φ/弦长²为 .00011358，有限法弦半径上界 .10001136D。不能从这些有限近对推出全域管径。

继续只从上述原实物读取。径样条在 .33 以前现有各段插入中点，使用 BSpline.insert_knot 保持母曲面及六jet，角阶升至十一。两条有符号主曲率及半径分别从全域密格和全部真实径结点找局部峰，再对每峰做五次包括相邻两侧的自适应细样，把峰旁的实际位置/曲率导数加入QP。若入口已有κD超限，凸步对超限行用真实负右端修复，有限步按重新搜索的细峰选择。此自适应有限最险值仍不是连续包围。

完整 whole-radial.jsonl 18103B，SHA256 28eff46cb02cbaa826cd56d7d649be1e6f388b24c6c7a7427b4f604e29adaaea。首同图真结点重解后 M30/3 共轭逆度量误差 .0001235181，M36/4 .0000851765；末图 M36/4 为 .00008017091。六jet零延拓最大1.42e−14、900行实际法弦方向核5.00794e−7、整面调和形变核1.16e−7。末Dsample 2.565573801620165，材料下界 .5184047047149818；这些采样量没有升级为连续证书。

## Actual extrema-constrained return and moving waist radii

Root read run47233290736/job144705685635 at commit1e662f60bdc97d6ebe531e8083e22b78e4a207b6. Artifact15788110867 ZIP17422B SHA256 02b922f82ea5255ce6aa8e46cd144b523a80607f4c52d7a93e908ef537cd6659; shape4.json5955B 2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b; whole-radial.jsonl23008B f637f29561376524d210243db23b8497c84e25dd7feaa71adfd783019da09d63. Tracked topic tree9bf418de2c31b4d3447ce7f0db0cae8d9db7cad8 had199974156B.

The true knot insertion and angular zero extension preserve all six world jets within3.47e−14. Actual signed-chord derivative error is7.31e−9; complete harmonic/shape directional checks are2.745e−6/5.000e−7 at two steps, and radius/support/principal checks≤1.056e−7. Dense adaptive search initially raises κD from the previous sampled10.04115 to10.0554116218. Accepted actual step fractions .125/.125/.35/.35 reduce it through10.04358/10.03327/10.01252 to9.99939232556.

Final M38/factor4 gives angular conformal peak .005441820275944091 and independent conjugate inverse-metric error .00023952385438421084. Dsample2.5662888974885223, four-cardinal material lower.5184047047149818, ratio.20200559072765126, W/Dsample.08416625870487983. Adaptive κ peaks include(.02857142857,.51159843953) and the opposite signed branch(.62857142857,.37326162146). The28,179,647 measured near pairs have minimumΦ/chord² .0026476069009022662 and finite normal-chord radius upper bound .10026546353317259Dsample. Neither this nor the sampled curvature is a continuous reach certificate.

Continue only the actual2228 field, retaining its20 internal radial knots and eleven angular orders. Two newly free waist-end rows allow the true cardinal radii to move. For a positive radial graph each point radius and each signed cardinal radius difference is affine in the coefficients. Add a diameter budget D* as a QP variable: all included point/adaptive-peak radii satisfy2R≤D*, the actual cardinal difference satisfiesδ≥.200001D*, and both signed curvature inequalities include their κ δD* term. NormalizedΦ has D* derivative−(1−Φ/chord²)/D*. The pair search anticipates the bounded allowed budget increase; an independent joint shape/D* finite difference checks the formula. D* is a finite-design budget, not a certified upper bound for the continuous whole diameter. Every accepted world is independently remeasured, with adaptive extrema and all finite near pairs. Five actual steps are followed by M42/factor5 audit. This removes the former fixed-cardinal and per-step .0003D restrictions without declaring exact isometry or tube control.
