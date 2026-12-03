# 在两张真实闭图上沿径向改变空间形状

先前极点保角解已在两张实际球面上完成，两坐标均放开后，等势圈采样的最大相对因子差仍约 .01109、.01216。此次用同一批冻结源和真极盘，实际改为 X_new=(1+f(t,u))X。f 取三次样条及 cos(2ku)，北端至真极盘时 f 和两阶导数为零，中央反射腰 f_t=0。四个对径材料标的 f 恒为零；另有允许腰部其余角点移动的自由行。原世界源上的滚盘、四个腰点和两镜对称可从公式直接复核。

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
