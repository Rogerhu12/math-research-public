## A. root：真A2全材料在跑；准备共同坐标谱应力

**47527065421/J145695865499科学中**，trigger **553d522a217739b31ab8ff1241c08d6950c07dfd**。cfg **80092f0825f6c32434399a4c5f4fc32cc2d9de14**（solve-the-repaired-rolling-material-metric-with-every-true-spline-cell-covered-20261205.json）；司机 **590fcb0f3a5b756cb37f89e27e4500a17597fc6b**，执行支持核 **122cfbd534d297b7f18c8a4a82ee507966f82c26**。475216八个真改A2+原475206实际初I0；每真材料径knot格3Gauss+结点×64并旧1731点，两层，每LP180s后续仍进；真完整Gram接受。独31×47/41×59及每格4Gauss×97角。全部模型/新六迹保存，0旧物步/镜根。格覆盖非全域证。
A2适配器 **bffd3683/f6dc17086343078d30c284e9bbc4a194edb7d406**：严格Orbit(newcenter)∘M∘L_saved∘新Φ，L一次；core **11e92ae10c49f7e251daec2029dd276edad9313f**。全部原输入/源码/工件从cfg精确恢复，A2数据 **15932714114/9536586B/SHAac647b025a0b737f964682ee114a61d3c3f805a6375d7b9add8ab09fbe4029c9**；summary58062B/a9719daaaf093937ae5c3f58494a85f2960547f4fe24385690eed0473761967d。8保存顺序须按t键恢复。
原475227九A体24层/480迭代独网失败已正式9bfb96d6/ca766232；575六迹/1004876点art15934722811及所有摘要在前档，勿重。
[475256零新点诊断](notes/2026-12-05-47525682984-the-independent-material-peaks-pass-through-empty-working-spline-cells-while-the-exact-pullback-and-curvature-identities-agree.md) **19a75d00/98e0b692**：48/48峰经空格(.020,.035)/(.035,.055)/(.977,.988)，16首峰三层皆空。回拉1.78e−15/同点曲率1.20e−14。科学.736806689s，art15934937574，非坐标链造曲率，不把空格当唯一物形缺口。
新待用**谱模型dual/真法向力核** **3629d8d6/efe3f4b6d919bc18d132d7eb11f56fe4557078bc**，同r939_build_spectral_support_planes...；solution_capture保primal/ineq及box dual、Q/Q0、2Q:II、KKT与材料协向量一致误差。仅当前有限线性模型；尚未跑，475270仍旧122cf。
独立物理构造的纯材料core **28f01318/cb3b3752e9e4223f7447a2472175a31254d5e334**：r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet.py；Layer/compose从11e92原样取，Cached须physical definition防串场。后续接exact新共同坐标5体，未触新科学。
475210正质量应力5e99afd4/639cfa75仅属475189初末，art15933221430；未有向积分。475164/175、R894/R890及旧PDE全前档。

## B. exact：72后真初/末共同改；新帽倾自由

**47524091265/J145686586131**72真方向/1606.5s，正式 **0a2ab955/e182b10d**；工作四谱.1756/.2342/.2618/.2464，独最坏.275679，末细DN1.071337，独κ3.157828/穿.000558，未过管。5物/初末全质量场 art **15935168846/101117039B/SHAbc93e14f772e3ae66cbb850b8777da891b6cb0c20f61343d1a34715ef0bf25ee**。原恰零FD非有效曲率导验证。
475266真h/H双根正式9918f70b/85f3558f：h1.1385371718/ΔH.0137042374闭fine面积/容量，但κ3.938/穿.001373/g.60343拒。另h=.981真实末体9模1.067278、独g.28620用于下轮；原475262全数据前档。
**当前47527370240/J145696794845**，trigger2613c0164ecab82811b9c2efbefacff5777bb997；cfg **d8db8cedb34923c94b0345fafad7ee0329b2e061**（20261205-movable-true-initial-reference-and-terminal-nonround-cap-with-two-sided-metric-and-boundary-variations.json），source **c0f83abfb4382d70c0b2b81d1fd66d7733254239**。同一步变真正初体/末体，初球内C²场保D≤3.570；全部四跨时原标、两侧应力和加密径层共同接受。保存bounded-reference-endpoint-0/-4，未取官返。
新任意共同(x,u)全六迹接口 **28be15f2/3ed903e4981cc7bb50aed6ac59a436b8d34588a2**：r939_restore_the_five_physical_spindles_at_arbitrary_common_material_points_with_the_polar_change_and_the_moving_reference_surface.py。restore(cfg,folder,stage='moving-reference')；eval(x,u,True)输出X/T/acc/N/K/I。先逆native forward label+上phase，再InvJ切/Hess扣Hφ·T；72方向实为每帧一个累积c，禁18增量串乘。需要首次原档原位审计。cfg有68dep和所有restore，须另加c0源+新adapter+将返两个endpoint文件。
完整硬帽空间三角diffeo扩展至绕局部y的真内在极倾：最新定理 **860dc950/b96d5970**；旧新完整扩盘都在χ/η=1，|倾|≤.15,h∈[.91,1.14]，固定z≤.0697，Jac>.395/.09，真硬帽双.36和上下硬片隔>.95。新倾替换72后圆world的原End，不能把.981再乘一次；自由环reach/g另付。
旧475208/228与原双根曲率失败全前档。硬δmat>1.087，球定义D≤3.570；变初图后新g必须单列，不能把不同g当收敛列。

## C. global：明确固定问题未收敛，转可选真实硬速度

**47525618712/J145691400995**同一475240真中帧，正式 **5ecbd545/4893563d**；三层900/5544/36432维，67真幅，前两层.22、第三0。17独网g .1088834→.1085724→.1085724；工作κ1.399038仍超.716，未收敛。797.109s，全3整矩阵/实际场art15936165146。覆盖每格不代连续界。
**47527698643/J145697806908**改为actual初I0，完整25时站47真扫，正式 **4113bb05/dd412dbe**；三个全时独网g .229948/.230376/.230525，κ1.4509–1.4585/球+.0019~.00258。t1/24小残差不代全段；有限初速度LS rms .05429非连续下包，hard_mask含过渡不能当硬帽不等距。
**新47528844342**自由硬姿/两h/极距l0→7.30首算仅因ellipeinc(h²>1)返回NaN在Schur前停，0 Schur/新世界；实支已改7450ed35/94b7353d，唯一触发f613f6c2继续首次八列。南盘商刚姿固定、北盘3轴/极线可变，初世界不动；两硬极实距2.5459983573，末7.30给δmat>2.377。有限Schur非连续下包，内路上界非可达。
新四内部材料点严格物理邻域门 **8c3dbf4c/c5454fe1**（R939-four-interior-material-positions-force-a-positive-physical-change-in-any-thick-realization-of-the-sixteen-layout-spindle.md）：6点1ppm至少一处移>.0043371；4点固定硬极r>.25459亦排小邻域。仅指定对应、未来完整reach实现，非假定拟合体已过管。
原真两硬帽宏幅 **fbb7c58a/ccdad07c** 保末弦>8.0404207、D0<7.156447804⇒δE>.44198664003、δmat>2.2889031645006488；换硬路径须用新硬点界。安全球475184 c849e480/41b59dc4。
R520私库全频小flex真Newton存在；无可迁当前宽初g的大幅/管逆证。旧R9037厚窄族<.00821D、固定径刚性及所有旧方向前档，不重。

## D. cap：真实高度/密度继续；连续时间图须真认证

第三receiver原档15933831304，所有hash前档。严格2e2a3135/40a753d8：同初物D0≤2.97908560508、原D₂两镜弧差>.04排纯改标；52镜不代全管。encoded数组已af9f4bfd/f16c1dc6普通改为15工件成员hash。
475255真yaw/正截面16步后 **47526812266/J145695073664**真实高度8面积根；正式 **c8b43c8c/723b6450**，art **15936265386/SHA83176644092c859a0d8f72d0e886f367de4cd2c0942894459eb8c290ceebb062**。工作面积根≤1.78e−15、独半面积差≤4.013e−5；旧61×109前六两球负仅有限门。
**47527835462/J145698247114已新4体5真步返**：加入全部角密度/height/两标，两导FD G5.24e−9/area2.31e−11。新独71×127的.30球穿t.625 −.00003797，.75 +.00034866，.875 +.00560684，1 +.00793043；终独g[.39586,3.09052]。新积分格发现**旧475268同一.625体SC−1.81921**，先前−1.66945非全域下界；新物SC−1.680135、外κ−3.38765仍未安全.298。
初l≡1/labels0/yaw0/密度0，原初D保持；达标管可用r_req=.298>.1D（center阈−1/.598），.300仅额外裕度，后三实穿仍须改。后继全时用原完整mirror widths的log按时间凸插+全段quintic Hermite补当时两硬口0–2迹，保正/真领；其他密度、高度、标同步。新四实体中间态SC/两球/全谱须实付，非插样点XYZ即证明管。
root已全文核共享水平叶分类0730275a/80cb7b6e与高度面积凸可达窗8e642c/0e755515：前者只同一水平材料叶，后者measurable relaxation非光滑曲率可达；不排全二维自由。
硬盘共同g=S²(dθ²+sin²θdu²)，θ≤q+开领保留；辅助receiver余部trim。真正δmat由保留waist旧界，不迁不同实体D/reach。

仅全部完成标准满足后收尾。

新回执：47527370240/J145696794845已12/12双实物真步成功/1116.46s，art15936751230/112789606B/SHAaa359197e2f233845aa656262b74e2f64d756e976185d62a309a36a24b7f9bab；两个endpoint为2448B/56fb77cc7e10acb59dc73f6fc66a5e0289e29a60fac5205232f7091abb6b220d及1979B/d557f4ca1e3c7b7c98562f432692aa8e9d9bd2e1f3dea3adc2b4ecde682679f5。root下一固定这个新实际I0作共同坐标全谱，不串前g误差。cap475278正式a783f83f/9b15c0ec；新全时8非节点47529077692。
