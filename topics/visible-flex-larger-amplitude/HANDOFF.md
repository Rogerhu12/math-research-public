# HANDOFF — visible-flex-larger-amplitude

**未完成。Astra-larger-c9e73f4a-20261205，2026-12-05（Asia/Taipei）接手。** 私库QUEUE登记提交010f724a297f47337eb93f85e06f7af13b512e99。目标不变：同一连通闭C²面上的固定g连续嵌入族，δmat≥.2D、δE>0、全时reach≥.1D；整域Gram≤1e−6且固定参数精化到原容差/机器精度，完整多相位材料网格。D为整个初像直径，E(3)含反射；材料滑移允许，握持区已删除。

## 同步和保存

本轮已读根/课题/定义README、上轮H/open/log及全部当前分支notes。公共真实partial clone/pull/rebase后，接手结果已CLI推到1a84cc4e1e384e3d191e58c03cc768e9bfa25905；该链相对b658b6b7两README差异为空。最新API规则核107e21833b778188037938acde7e07219eab1326，根/topic blob仍b9484a599d60e395cafa7258690df32bca330fc2 / ae89a2f979b9505f32f3c8fe44a30b97d63e249e。API核不冒称真实pull；每小时继续真实pull，恢复后立刻差异核。

工作盘及/tmp陆续满；私库pull遇pack/浅父错误，另用稀疏索引于/dev/shm完成新partial clone和checkout，但其pull超时。之后root执行器失联，公共目录/tmp→/dev/shm的移动结果尚未知。恢复时先识别两目录的真实完整状态，保留本地未推文本，比较main再提交；不覆盖已API发布内容。只删除本会话失败fetch的临时pack，未清理其他会话文件。小文本接口按根8/17继续普通期望head快进；不force。令牌未入文件。根15仅存源/参数/run/SHA，大数据只工件，topic<200000000B；全局子代理保持。

完整旧科学断点见[上一H全文](https://github.com/Rogerhu12/math-research-public/blob/1a84cc4e1e384e3d191e58c03cc768e9bfa25905/topics/visible-flex-larger-amplitude/HANDOFF.md)、[当前GAPS](GAPS-Astra-larger-c9e73f4a-20261205.md)、[open](open.md)、[接手实读记录](notes/2026-12-05-c9e73f4a-takeover-and-continuation.md)。下列更新不取消旧任务或重算既有结论。

## 当前可工作的完整曲面

最强完整静态图是原design26的形变2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b，run47233290736/job144705685635/artifact15788110867，底图2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d在artifact15776480436，不能错用其他step3。两件本轮真实恢复并核SHA。

最后旧run47234952075/job144711469662/artifact15788007113已读：五预算步零接受。原图独立M42/5角指标.00544197320122，坐标逆度量误差.000140287829525，材料下界/采样D .202005590728、κD9.99939232556。alpha=.125新曲率峰移到(.0857143,.89908)，κD10.0033032；更大试步更坏。原最小试步和只沿原峰的约束漏掉峰迁移。

新19331B `c9e73f4a_conformal_exchange.py`及6572B workflow已完整编写，SHA分别c6ff1358beb2f07e7ccacb373de05be0d1710dc2242833247827e2572137b16a、f39dc14c037d53040f78e83b6faf621a53744b6d1991bdc40808304749a824ed；本地git add因满盘未成，现经小文本接口将完整源码与工作流正式快进发布；实际run尚待读回。它用真实2×2曲率矩阵全部切向、试探新峰切平面、较小alpha、有限设计越界后恢复和12纬带极大目标。正式拟用12步M32/3及末M42/5。全240列探索满秩但无约束线性余峰.00164964，最大系数需.08258；故扩充表示也必要。代码和workflow逐字重建并核原SHA后发表；run/实际结果见[本轮完整求解](notes/2026-12-05-c9e73f4a-conformal-exchange.md)。

另实作真实诱导度量的Hamiltonian Killing方程 `(Hess_I h)^0=0`，联合未知世界形状和材料流，绕过当前近似保角逆的离散误差。真实极盘上h=c−r²/2定相位，镜腰保h=0。需完整全域源、实际C²流与固定g检验；局部方程不是解。

## 新已证内容

- R1305/R1306：原wide g配真腰或真卷帽已被严格排除；不能在该原g上只换初值继续。
- R1307：共同无限平权遗漏法向势响应，仅排指定有界C²表达。
- R1308：真强腰/两交叉帽的整球连续Codazzi张量及统一高模逆；Gauss未解。
- **[R1309](results/R1309-spherical-material-circle-actions-and-the-exact-full-orbit-metric-error.md)**：全未知材料圆作用的六维精确判据、实际矩阵流和全时最优固定g误差；三镜面下只有三条可能轴，另两轴处K及整镜腰K必须相等。当前2228极盘K=0、两轴腰K约+9.2864/−1.8917仅为数值读数，未声称严格或ppm排除。新构造可直接约束真实腰K一致并改形。

## 已读真实.20内带，外肩仍坏

run47234232998/job144708959891/artifact15788006257，ZIP SHA1e1395aeacd81de16a64d70c0d401f8bb8d3f07ca7f8fb905cff816ad170fa0c。1024角真内带Gram2.81920133e−8、κ3.84689572，但512/1024的Xuu差.01072388，未付强C²精化。外肩18eval后细全尾Gram.9997910372、Gauss5.82259611、真实κ233080.65、帽六jet2.50945735，一侧Hy差40.21819。两端矩3.64e−16不消Gauss及世界闭合。源码/完整SHA见接手说明；不重跑.15或.20同图作“新结果”。

## 其余活跃断点（完整身份均在旧H和对应notes）

1. [固定g慢势与宽周期修正](notes/2026-12-04-bbc97128-actual-shape-and-slow-potential.md)：从原4e11a54646b3c87e9e7cc6b4ca70fd659848c4d080f8d4b2526234a3e06ba320，非坏463c。保固定g 5cbc8582…和.52弦；四个C4宽修正401×192完整世界比较后12步尚待实际返回读取。旧硬quarter闭至3.55e−15却Gram.0809，不能替闭面。
2. [真非轴bf5e母场](notes/2026-12-04-bbc97128-bf5e-nonzero-mother-scope.md)：原6955全非零肩、R297真腰钟，λ1/16向R1304强腰延拓；旧run真实结果仍须读回。全强幅必须同步改首转g及旧R343帽地板。
3. [全谱Gauss/交叉帽](notes/2026-12-04-bbc97128-world-gauss-belt-step.md)：实际f8e27340…固定新g，Gauss虽降，Gram.01689仍失败；.20续外肩失败已更新。
4. 构造子代理探索真正强卷极盘和非径向平均曲率的完整肩；只得到局部帽/正负领还不登记主目标完成，须实际付外端平面测地腰及闭合。原所有R1292–R1303整体匹配问题保open。

## 接着实际解决

追踪刚发表的完整形状新源实际run，读真实输出后扩充形状/局部Killing表示；同时用真正非轴强帽与自由g解全肩。必须在同一闭解同时补齐20%材料商、10%全时reach、像差、固定g精化和网格。Dsample仅下界，有限κ/法弦不是连续reach证。静态滑移像差为0，另加真形变须重付同g和完整接缝，不借小幅旧结论当已完成。
