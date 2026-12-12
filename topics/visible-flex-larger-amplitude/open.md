# visible-flex-larger-amplitude — 当前未解决命题

**当前缺口**　把同一初面、度量、参数与时段下的全域误差加密到求解容差，保持全时嵌入、厚度及两项位移。原物 [R2259](results/R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) 有 7.400849 ppb 全域证书。另选 R2246 第 3 组初面并冻结后，[R2298](results/R2298-three-continuous-time-refinements-on-the-same-frozen-tile-initial-map.md) 的连续位置规则在同一 18 钟最坏值为 .357454、.383351、.346222 ppb，均出现在 .703125，且还缺整域验证。两条序列不能拼接。R2299 的完整鞍环只验了两个钟，R2290 同时移动两个截面的稠密性未给出固定初面或整时控制。现在需要让真实位置在肩部、抛物区和两端盘上同时满足指标，尤其要查独立时刻的反弹。

[R2259](results/R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) 已将原 R2151 实物的完整时空相对谱上界收紧至 $7.400849$ ppb。这个证书不增加精化层数。原物和新初面两条线继续分账。新增路线 [R2238](results/R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) 给出双波逐点公式，[R2242](results/R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md) 给出有限尺度核验条件，[R2250](results/R2250-signed-physical-metric-correction-on-a-closed-saddle-annulus.md) 证明满足横穿条件的负曲率整环可消去任意有号应变的主阶。检验实际整圈的双向横穿，把剩余盘和抛物带同全部时间一起求解，必须核算真实波面、误差常数及全域曲率。

**Astra-larger-6b811939-20261207；未完成。** 以 [README](README.md)、[HANDOFF](HANDOFF.md) 和 [GAPS](GAPS-Astra-larger-6b811939-20261207.md) 为完整目标。

[本次精简前的完整open台账](https://github.com/Rogerhu12/math-research-public/blob/4497af2eea1e44770048b3845776b33ebd85bfbf/topics/visible-flex-larger-amplitude/open.md)保留每条旧命题、原始输入、失败预算、未返回任务与此前历史链。本页精简导航，不注销任何责任。

[R2325](results/R2325-one-ppm-on-the-full-twelve-direction-motion-of-the-fixed-sphere.md) 已封完此前余下的 333 根，十二个足幅位置场及零场的整个凸包都满足全域一 ppm 与厚度要求。R2317 的固定三接触下界仍在，须继续解凸包外的新位置场。[R2211](results/R2211-a-second-order-material-net-for-nonlinear-corrections-to-the-complete-fixed-sphere.md) 的同一连续混合运动已有[六帧网格](results/R2239-six-downloadable-and-exactly-checked-meshes-of-the-r2211-sphere.md)。[R2235](results/R2235-bivariate-cubic-corrections-on-three-world-coordinate-planes.md) 用投影到三个坐标平面的三次样条，在 28 钟共同独立格上四层实测 $1.458572278,1.340359187,1.333037473,1.434289467$ ppb；第四层反升，未达 $.01$ ppb。

## 本次接续的当前主线

当前主线采用 R2142 第三层和 R2151 锁定的物面及参考度量。[整域度量](results/R2150-uniform-gram-control-on-the-fine-physical-sphere.md)、[全时法管](results/R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md)、[五帧网格](results/R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md) 已具备。R2167 第四层及 R2265 第五层都在这张初面上。R2297 已证全幅十二方向的几何，R2301 在 $1734$ 钟测得 $1.474880$ ppb。集中解决同一初面、度量、参数、时段的整身加密至 $0.01$ ppb，并核实最终层的全域约束。R2186 的改初面设计单独验收，不计为旧序列的一层。R2080 的另一张精确极帽仍需整肩匹配。下列旧入口保留各自的适用范围。

[R2118](results/R2118-one-ppm-on-a-single-thick-closed-motion.md) 已在同一闭球上证明全时全域谱误差至多 $.99999$ ppm，保全厚度、材料位移和像变。[R2083](results/R2083-five-downloadable-material-meshes-of-the-fixed-quintic-sphere.md) 已交付这张闭球的五帧网格。现缺固定 $P_0,g_0$、其他物理参数及完整时段的整段加密至约 $10^{-11}$；已证严格下降和有限网格读数的适用范围见[全局清单](GAPS-Astra-larger-6b811939-20261207.md)。

### 其他已登记的闭族与缺口

- R2074 同一十二阶有限闭球已证强空间 C²、D0 < 3.3055、全时 reach ≥ .33055、全欧氏材料位移 > .6649、像差 > .10725 和全域相对算子误差 ≤ 22.75 ppm。第 116 肩结点排除任意参考的 1 ppm。此前 R2046 与 R2050 同一八阶物为 260 ppm，只有竖直镜面和南北反演延拓。R2070 的独立空间半转不能直接用于它。R1994 已过全域 1 ppm 但 δmat/D0 < .155239。
- R2066 迫使保厚度与平面腰弦时两种秩都要增大。全域验证用 R2074 实际存档。设计端从 R2042 第 3 组整球 118 次更新继续。正在用完整正交标架、升分母及缓存伴随迭代。固定输入端在 R2042 原位置的初始度量及四时刻同标弦上加密，不与 R2074 二次制成的五次分片混算。四个截面尚不能给出连续解或全时收敛。
- R1958 真帽与腰、R1970 延拓、R1982 带符号接合保留。R1977、R1989 分别排除原平片和若干给定硬网。R1995、R1999、R2003 正从真实 Enneper 盘向整张正曲率互补面推进。其余旧付费范围及失败见各文及 GAPS。

以下条目更新当前推进顺序，后面的旧命题及全部未付预算继续保留。

1. **固定真实端点的整片共同度量。** R1808 的 b=.004 严格端点对已付共同 g、端点厚度及材料幅度。R1820 的嵌入运动保持全域角向度量和三个硬片的完整 g。R1828 的另一闭合位置族保留真实端点、三硬片和全部经向度量，仍须证自由区浸入、嵌入、厚度和其余两项。R1836 进一步在两侧 x=±3.2 加入正宽等距环带。继续分别解腰至环带的三项度量及环带至极盘的高度和切平面相容性。R1844 已解全域 Codazzi 和十六个开集的 Gauss，尚须同一全域 Gauss 与开发。R1870 排除 R1836 给定半程圈配原极点。R1878 的极帽改用新的边高并已等距解到极点，R1882 在同一闭嵌入族保全两完整帽、腰带和全域角向度量，R1886 给匹配方程，R1890 给最大曲率判据。R1894 耦合解停于14和22步，独立实际度量未过。继续接合其余两环域和核全体法管。各族不能拼作一次通过。

2. **两组独立的高斯母面。** R1824 数值两字分别有自己的母面、完整 S 和固定 g，S_xz 约 .0004。原 38/48 步和 R1854 新增 24/24 步均已返回，后一字从原 17 步存档补完 7 步。独立 E 与 f 最大误差仍在千分之一至百分之一。R1858 核了原 R1824 实际位置及空间差分误差。R1832、R1840 已对这两组真实端点分别证幅度、像变及 reach≥.333，含极点。继续补中间全程三 Gram、嵌入和法管。R1808 的严格证书不能移用。

3. **6.05 高位端帽。** R1871 已排除原低位，原四字已全部返回 R1863。R1879 真闭体已付硬单位球、普通正支撑、初始直径界、材料幅度、像变、共同面积和两条正宽真 g 带。R1883 换自由填充后保全经向长度。R1891 给整个硬并集 reach≥1。R1841 已排除高位关于任意中心的全域支撑≥.9。R1845 已排除初态保留指定 J 对称、正星镜线及对齐硬件的精确共同 g 与所需厚度。R1849、R1862 去掉另一侧对称，且排除所述单调测地线上的近等距解。R1899 改初态偏航，R1866 排除所述单五次宽度。R1903 的两段五次度量通过面积和内禀曲率界，两次空间开发均失败。继续解自由肩 Gauss、姿势和全体法向球。原 4.8/5.12 见 R1875，新 6.05 四字见 R1887。

4. **同面积及长路初体。** R1865 已付全时闭体管与全域面积形式，R1873 仍以初路短于终弦排除近等距。R1915 可在另一真实初度量补全域 Codazzi 和积分 Gauss，但也有捷径。R1919 另改真实初体，已延长两标间的内禀距离；R1923 三组返回均未过。须在同一初体兼顾曲率、法弦、长路和三 Gram。

5. **原额度与独立导数。** R1850 两个 48 步、两个 14 步势应力字、全角真弦长证与两端空间标架均已返回。空间肩 45/65 步在 6.05 输入全部返回，原低位未启动、外层编译失败与新预算完整保留。任何接续均继承最后实际状态和已付步数。

对于上述其他构造，各自尚欠的整面、全时或几何条件保留。对于 R2118，本题剩余的数值条件是同一物理输入、度量和时段上的整段精化。


## 继续完成真正的整身问题

1. **整极盘到真腰。** 解同一带符号g上全部Gauss/Codazzi、完整角模、正则极点及实际笛卡尔两端数据。R1387闭合反射jets须保其K<0与TV(p)<3条件。原混符号多重射击、双失谐、球芯DtN及高模增益责任保留。材料见证、曲率与D必须属于同一完整物面。

2. **整接收体与真实正负帽。** R1405把所需宏幅/像变归为一个同g登记、reach≥.1D的真实闭体。正帽匹配、一个欧氏姿态、全角周期与全局法管仍需同时满足。R1449已严格排除固定18步外肩的≤500ppm共同g，即使任意内填和保其实际外圈/侧的重参数化也无效；必须改变真外肩或登记输入。新解析腰、非径g、全XYZ两帽的失败预算继续完整登记。

3. **新强母体和全时物理路径。** R1403/R1408的旧固定输入限制不变。原5/8有限母体的V8 a5bc与原生c386已各自有连续几何/标签证，但其固定四分相位族由真实两子午线严格需>665ppm。新210/215与极间距方向改变实际几何；每个新体都须重付直径、曲率/支撑、标签传输和全空间时间共同g。旧母的好几何不得转给新拟合。

4. **真正全球弯曲闭接。** R1438–1448的半径弦、变螺距、声速/变号肩、四矩和局部层平衡只付各自范围。R1451已付完整北方块的嵌入及共同负K出口。不同输入R1452已同时付全闭双帽族D<1.699、reach≥.170、材料>.3432及像变，并在两帽和两有号领保持共同g；必须将它延至整个连接环。其自由环几何不能直接转给后来拟合的另一全g字。任何径向标量或局部周期场都须落实成全物理位置/框架、闭环SO(3)和实际材料拼接。刚性外帽若使用，必须匹配其整个边界的全时二jets；不能额外强迫原题全身都在一个半径弦表示内。

5. **同一合格族与原精度。** 一个连通闭C²材料面、一个强空间C²连续族、一个完整固定g，同时δmat≥.2D、δE>0、全时reach≥.1D、全空间时间Gram≤1ppm，D=diam F0。通过后才冻结所有物理/g/时间输入并加密至原~1e−11/机器误差目标，输出同材料索引的完整网格，每个<5MB。两种位移可在不同时间达到。裸相位不改变像，真平握把/窗口/标签必须在同一个合格闭体上付清。

R1537 滚动两帽同一闭球已有宏观材料、像变和整身定量管。[R1539](results/R1539-finite-rotation-area-excludes-thin-weakly-convex-quarter-screw-caps.md) 证明原极薄有号领之后的全时同向弱凸且有统一正支撑的帽不能有精确共同度量。下一连接须容许真实变号形算子，或改变物理肩，再解整个连接的三Gram并还原同一族的法管。R1538 排旧两波管全谱首变分；R1541 进一步排强空间 $C^3$ 连续的精确分支。题设强空间 $C^2$ 几何和误差路线仍开放。[R1543](results/R1543-a-thick-signed-Fejer-tube-with-four-moving-marks-and-two-common-Gram-entries.md) 的真曲率变号闭管已经支付宏幅、像变、法管和两行共同度量。$.14$ 与 $.24$ 两次各自的全周期预算都留下非零首变分误差。尚需同一母体上真实全谱相容及有限延拓，或改用已有严格非刚首弯的闭体。

## 原预算与执行责任

完整旧open、结果索引与HANDOFF的保护链继续覆盖R1311/1320/1377宏体、R1361/1365 ppm体、固定E★、有限时钟、环面、glancing、R1391角尾、47847119639/34JSON/R373、Run13/14尾、Run39/73/100/136/151/160/164、p12缺源、D3direct6Word；Run148/150/152/153/165非终态，R1353空/R1362预留不动。缺失/未返不当失败或完成注销。

每条结论推main并保持HANDOFF最新。已登记原预算不缩短、取消或替换；仅具备完整来源、参数、返回、身份及恢复链的结束派生记录可整理。Git不存运行数值数组。课题≤200MB、H<10KB、其他MD<100KB。实际pull至少每小时；NFF立即pull--rebase后普通重试，逐次比较三README并只读变化、记head。环境/网络/额度失败时退避并继续数学，恢复后补交。只有真正达到README标准才结束。

R1545 pays the selected h0=3/16, 49-layer, nq8192, eta1.2e-7 half-turn support word: D<1.868269 including any added convex generators in B(0,.85). The remaining joins must retain total Hausdorff allowance<.0058658 for D0<1.88. This finite point cloud is a fixed geometric input, not a verified finite-width CK solution; its whole metric and time refinement remain unpaid. The smaller sphere and broad-pole whole-cap fits failed; the actual larger negative-curvature receiving strip must pay its finite endpoint flux and complete common metric.

[R1544](results/R1544-whole-period-second-order-conditions-on-a-ruled-band-with-a-genuine-first-bend.md) 的已弯闭体 $X+\epsilon Y_A$ 有真实首弯 $Y_B$。若其完整特征带保留两侧未弯开领，须在同一真带解五标量系统，给出相容的非零紧支首场，接上二阶外部场并控制后续阶与有限幅。其他初场及变领的真输入仍可研究。

[R1546](results/R1546-finite-endpoint-curvature-capacity-on-the-quarter-screw-cap.md) 的真端点矩给充分薄接领后的自由帽物理有符号面积门。有限宽 .0025 的门值尚须验证，长条真内部共度量须经整肩连到硬边，随后在同一闭体核全时三 Gram 和法管。

R1547 gives a strictly nonumbilic K=.36 disk and stationary asymmetric backing with their own full signed hard tubes and seventeen-mark allowance. One fixed radial-metric connecting disk and control of its completed diameter and tube are still needed. [R1547](results/R1547-a-nonumbilic-positive-spindle-and-a-stationary-asymmetric-backing.md).

[R1547 fixed-width continuation](results/R1547-a-fixed-negative-curvature-width-on-the-mounted-spindle.md) extends the same spindle by a smooth curvature-sign change and another 0.035 of exact K=-.30, retaining the same hard initial diameter allocation, all seventeen material marks and the global signed hard tube. The connector to the stationary flat rim still needs its metric and geometric closure.

[R1548](results/R1548-a-frozen-s4-strip-pays-initial-space-and-finite-curvature.md) pays the same frozen word0/order9 entire initial graph and actual central finite receiver. It passes strict initial C/support, adds no diameter beyond R1545 and has finite positive determinant integral>.0426. Direct whole-cap and finite rotation-field budgets on this exact input still fail the complete common metric. Continue whole material coverage and global integrability on the same registered metric, or explicitly change the physical input and repay its gates; no initial-geometry or central-only result is a completed movie. The [full-cloud comparison](results/R1548-frozen-cloud-dominance-on-the-whole-receiving-rectangle.md) verifies the actual finite parent throughout the physical graph rectangle. The new single-position reference in the [original records](notes/2026-12-10-r1548-cloud-and-continuous-reference.md) fixes the hard two-jet and every finite shaping control. Its first ambient and signed-graph Darboux fits leave whole errors .00248615 and .0481515 or larger. Resolve a global isometry with complete physical-domain coverage; the local Gauss join also needs continuous regularity and global seam injectivity.

R1549 now pays all stated hard geometry at the three wider mouths by a continuous directed cover. Solve a genuine common radial metric through the complete annulus, matching the verified tilt and offset, the flat outlet and every Cartesian second jet. Developed fits with free poses do not transfer these given marked or diameter bounds. [R1549](results/R1549-three-wide-receivers-for-a-tilted-low-slope-spindle.md)

[R1550](results/R1550-a-closed-smooth-surface-with-two-rigid-receivers-and-a-prescribed-relative-screw-first-bend.md) supplies a real closed two-receiver screw first field and separate exact endpoints. Seek a nonconstant full height path for the [actual nonlinear annular boundary problem](results/R1550-exact-height-and-rigid-pose-for-the-pre-bent-annulus.md), paying the finite pose budget and the same object's strict reach and amplitude. The original two-lobed trial fails its center-line thickness diagnostic. Separating a pre-bend from the transition retains the smooth edge condition there; if the active band changes, solve its first or finite equations on that input.

[R1551](results/R1551-five-labels-on-a-coaxial-nonumbilic-spindle-with-a-stationary-backing.md) gives a five-label coaxial hard assembly with a substantially anisotropic cap. Respect the inward-heading geodesic gate before extending to the backing. Seek actual common radial g with both Cartesian second-order seams and whole-body tube; neither the eight C² annuli nor the eight geodesic shootings achieved this.

[R1552](results/R1552-closed-varying-profile-t-nets-are-class-rigid.md) closes the exact varying-profile periodic T-net route when the actual generator is everywhere nonzero and a material trajectory is simple closed. Its turning integral is analytic and nonconstant, so a continuous full-metric branch in that class is rigid. This does not exclude cylindrical zero-generator strips, changing nets, general closed-surface flexing or a stated nonzero numerical tolerance. Continue the real common-g cap/annulus equations on a different admissible physical input.

[R1554](results/R1554-two-resonant-angular-modes-give-an-axial-first-stroke-and-a-strict-second-order-obstruction.md) strictly stops the prescribed two-mode first stroke at second order on its actual unbent graph. A separate true pre-bent isometric endpoint is an admissible new fixed physical input. Solve its actual nonlinear boundary phases, develop horizontal coordinates, check the three material Gram entries, and price its own full tube and diameter. [Rigid closed sections](results/R1554-closed-rigid-material-sections-force-one-ambient-rigid-motion.md) show each prospective sweep must allow its closed slices to change shape.

[R1553](results/R1553-positive-radial-data-with-the-true-s4-rim-jets.md) pays the true positive-branch trial and complete initial scalar. Solve the remaining finite Darboux equation for one full fixed metric and develop the actual cap with its boundary pose.

The actual R1511 explicit-right original b10 words fail paired Cauchy matching and finite first-field geometry despite reference C=2.68. [Full source and original returns](notes/2026-12-10-r1511-explicit-outer-transfer.md). Retain both original b12 jobs; use genuinely different controlled continuation or finite nonlinear disk input next.

[R1556](results/R1556-single-logarithmic-angular-heights-cannot-meet-a-radial-circle.md) excludes a static height z+A log(1-b cos(mq)), constant A, from becoming radial on a positive-radius circle. This true infinite-spectrum restriction is separate from the finite-spectrum theorem. Continue freely varying full angular data and the actual core/closure, not this compactly supported single-log ansatz.

[R1557](results/R1557-a-relative-finite-rotation-field-on-the-entire-s4-direction-sphere.md) supplies an exact global relative rotation field with one of three displacement-closure equations. Find one initial body and full finite rotations satisfying both remaining normal equations and the trace simultaneously. [Original ring and trace budgets](notes/2026-12-10-r1557-finite-rotation-and-physical-control-rings.md).

- [R1561](results/R1561-twelve-material-sheets-obstruct-a-single-target-sphere-lift.md) excludes one common $L(N_0)$ rotation on the actual R1548 sheets. Continue with material-dependent rotations and one continuous development preserving all three Grams; check finite nonrigid receiver against the original triangles and true differential. [Physical sources and runs](notes/2026-12-10-r1561-normal-sheets-and-finite-midpoint-budgets.md).

- [R1564](results/R1564-a-thick-closed-initial-s4-surface-with-the-true-sleeves-and-mixed-receiver.md) supplies one complete thick initial $g_0$, genuine negative-curvature receiver and positive-width true sleeves on the same closed body. Continue the actual full connecting tensor at finite times and certify the whole tube. [Exact initial proof and two previous continuous-position attempts](notes/2026-12-10-r1564-continuous-position-and-true-sleeve-records.md).

[R1633](results/R1633-the-full-pole-chord-on-every-thick-isometric-realization-of-the-matched-sphere.md) The R1594 route needs a different material witness. Even with arbitrary glancing and independent polar disks, the two poles alone cannot give the threshold on an exact thick solution.

[R1638](results/R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md) The saddle-edged plate needs an actual full-metric extension on the two broad sides. Keep the exact face and end traces and all six material marks, and recheck the tube on any changed body.

[R1645](results/R1645-a-true-isometric-saddle-collar-across-a-moving-zero-of-the-bent-plate.md) Join the four complete common-metric saddle strips on the [extended plate](results/R1645-four-whole-longitudinal-saddle-strips-on-the-thick-plate.md) through both actual returns. The signed glancing solution allows moving simple zeros, but the free upper and lower developments do not automatically meet.

[R1650](results/R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) Join the inner boundary of the opposite folds to an actual cap. Their characteristic can be steered by one function per wedge while keeping the exterior and both rotational sectors fixed. Recover the tube and the large material motion on the same closed surface.

[R1653](results/R1653-the-explicit-saddle-disk-and-the-first-possible-closing-latitude.md) A radial filling of the R1650 disk at width $.09$ starting positive curvature by $.716$ needs a geodesic latitude of radius in $(.412,.714)$ with both normal curvature signs. A deeper mark and two opposite elliptic components remain necessary.

[R1656](results/R1656-opposite-fans-through-a-simultaneous-geodesic-neck-and-first-contact.md) Use the true post-contact annulus with a different marked arrangement. The two aligned copies give the marked displacement but their outward supports fail at the required diameter. Control the high positive trace on the later strip.

[R1663](results/R1663-three-isometric-frames-on-one-Cayley-line-force-a-rigid-motion.md) requires a second spatially independent rotation control, or a materially varying ratio between finite rotations along one axis. Recover all three Gram entries, the complete normal tube and the marked displacement on that same closed construction.

[R1644](results/R1644-the-entire-marked-conformal-broad-torus-has-the-required-normal-tube.md) pays the complete two-sided tube on the R1640 marked conformal movie. Vary the physical mother surface to cancel the remaining spatial conformal factor with all three Gram entries on one fixed material body.

[R1661](results/R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) The four marks pay registration but the physical annulus is numerical and its interior is missing. Change the axis controls or the entry width and pay both static chord tests all the way to a pole.

[R1672](results/R1672-the-two-far-normal-balls-and-an-oblique-geodesic-projection.md) For the four-mark arrangement pay the far intrinsic lower bound simultaneously on all edges. Test shorter or steered fans within the same diameter budget.

[R1669](results/R1669-an-angular-integral-forces-a-wide-collar-before-a-radial-cap-can-turn-elliptic.md) Keep the full integrated Codazzi constraint when altering the four moving sectors. The necessary test tolerates intermediate flat latitudes and does not require symmetry beyond the rim.

[R1668](results/R1668-spherical-patches-and-harmonic-area-moments-on-the-full-marked-torus.md) gives finite low-mode and complete folded-density linear control on the physically grafted mother. Match the original low-mode discrepancies through the whole stroke, control the omitted lattice frequencies in the same metric and verify the full Gram tolerance on one fixed family.

[R1674](results/R1674-the-radial-derivative-must-exceed-one.md) The characteristic coordinates now continue across unit radial speed, but the sampled extension loses the normal tube before that level. Use the moment and far-distance constraints on changed entrances.

[R1677](results/R1677-unequal-sectors-at-one-aperture-and-the-cost-of-radial-drift.md) Registration now allows unequal sector amplitudes. Full compensation still costs a strict meridian length even at nonzero radial drift. The interactions and eventual pole need joint control.

[R1679](results/R1679-a-horizontal-crossing-that-no-deep-inward-collar-can-make.md) True asymmetric entrances now need to break the horizontal covering condition, reduce the signed height margins, or use a nonradial filling with an early cut. The full cap remains open.

[R1683](results/R1683-four-far-marks-without-any-assumptions-on-the-intervening-rays.md) The asymmetric tests no longer need samples on the intervening arcs for the specified far marks. Change the far data or close with an early cut.

[R1685](results/R1685-a-closest-point-obstruction-to-closing-a-moving-annulus-in-any-genus.md) Even filling with early cuts or a different genus fails the full-time closest-label test under the stated trace inequalities. Change the motion or the entrance beyond those bounds.
