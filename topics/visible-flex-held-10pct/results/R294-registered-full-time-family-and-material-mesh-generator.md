# R294 — 原材料全时共轭、四标分配与最终生成入口

本条给出当前共同候选的生成接口。§1–15 保留各接线阶段的实际范围；§16–18 已消费完整闭图回执并实际生成同一材料网格的五份 PLY；§19 已实际完成原容差证明与网格的联合交付。
本条首次登记的实际工作是通用生成核心及其独立结构核对；
没有求解新帽场或肩场，没有物化 R291 §12 的备用方向，也没有新增精化层。

**最新放置见 §14：采用真实物理角均值 $d_*$；先前固定二进制 $d_0$ 仅保留为历史预览。**

最终绑定的同一组输入为：

| 对象 | SHA256 |
|---|---|
| 原完整 Cartesian 曲线 | `bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9` |
| 共同词 | `d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28` |
| L48/290 肩场 | `6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac` |
| 原 626/M96 帽场 | `47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a` |
| 原未标记度量 | `c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159` |
| R212 固定已标记度量 | `8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991` |

## 1. 复用已经登记的全时构造

使用 [R212](R212-one-fixed-marked-metric-and-exact-exterior-error-transport.md)
与 [R222](R222-one-changed-common-rim-and-a-complete-marked-closed-family.md) 的原材料搬运。
这里的 $Y$ 始终表示**未标记**的闭图；物理材料角记为 $u$，则

$$
B_t(v,u)=R_{\alpha(t)}Y(v,u-\alpha(t)),\qquad
\alpha(t)=\frac{\pi t}{2},\quad 0\leq t\leq1.
$$

代码先从同一个北侧未标记图形成南侧的空间镜像，再在固定材料 cuff
内按原 R212 分配叠加上侧三个、下侧一个标记。
因此没有把已带四标的图整体作材料旋转，也没有向两侧各复制四个峰。
$P_\alpha$ 对 $g$ 的等距性与 cuff 上的固定图性质，仍按 R212 消费；
本条不另行声称 $P_\alpha$ 保持 $g^\star$。

原始固定材料图的角变量 $\psi$ 与物理角的关系是

$$
u=\Phi_s(\psi)=\psi-\frac{e(s)}2\sin(2\psi).
$$

新肩场内部的计算角 $\xi$ 则使用

$$
u=\xi+\eta(\ell)q(\xi).
$$

两者不可混为一项角平移。新生成核心要求传入的北侧点评估器接收
**物理材料角** $u$；肩场 provider 在内部执行第二个单调图的反解。
`oldMaterialPhase` 与 `inverseComputationalAngle` 为这两个不同的接口，
没有用新的数值图改写原固定度量。

## 2. 精确四标和微小高度的保存

`registered_closed_family.cjs::markerDefinition` 从原有理常数重建四标。
实际与原 `held10.fixed_marked_metric.v1` JSON 完整逐字比较相同，
包括全部中心、支撑半径平方、高度及北三南一的次序。
每个原字的改变均由核对入口拒绝。

原标记高度约为 $10^{-76}$。它加到 $O(1)$ 的极点高度时会在
普通双精度坐标中消失，故生成接口分别保留
`base`、`marker_z_offset` 与供标准查看器使用的 `xyz`。
后续 PLY 也须保留两个独立高度列及原有理参数；
不能仅凭查看器的合并 `z` 列说四标不存在或已经解析成可见三角形。

整个真 Cartesian cuff 的全时坐标由固定材料坐标直接返回，
不经空间转角再抵消两次三角函数。四个峰的位置因此在五个输出时刻
保持逐字相同，南极峰的局部高度取反，其余三个峰没有南侧副本。

## 3. 一个闭球面的稳定材料拓扑

`materialLabels` 将每个固定北侧子午环保留为同一组材料标签；
赤道仅有一圈，南侧按未标记北图倒序镜像，两极各有一个顶点。
角节点数要求为 $16$ 的倍数，默认 $96$。
网格必须包含原三个北侧中心所在的
$r=1/(4\cdot10^{36})$ 环，缺少该环会立即拒绝。

`topology` 生成的每条边恰被两个反向三角形使用。
`meshStates` 在 $t=0,1/4,1/2,3/4,1$ 上使用同一顶点标签及同一面表；
没有随时间重新匹配材料点。此处的有限网格是连续定义的取样，
不是以五个网格之间的线性插值替换完整的 $t$ 族。

## 4. 已执行的结构核对及其范围

当前源：

| 文件 | SHA256 |
|---|---|
| `registered_closed_family.cjs` | `869f000edaa0c57b502420da75fbcce136f42438504c5c01eb088cb42c56145e` |
| `verify_registered_closed_family.cjs` | `c2e96bc3b1f69b1771d02d215de88c7b2a26202f1663b7925063fb3c1355b33c` |

两文件分别已提交 `8dda3cd5d5b4b33945a974e4b990ff91d3142705` 与
`cda4a067c8bbfe8aaf1ffceed6690d482f6606bc`。
原固定度量 JSON 由现有仓库原文件读入，不由测试另造一份近似参数。

在会话 V8 中实际执行了检查入口，共 $11737$ 个断言通过。
合成未标记 provider 产生 $1826$ 个顶点、$3648$ 个三角面和
$5472$ 条无向边，Euler 特征数为 $2$。核对内容为：

- 四个原峰的分配、唯一标签、正负局部高度及五时不动性；
- 整个已知平 cuff 的五时逐字不动性；
- 未标记图先镜像，再按本侧固定材料点添加标记；
- $60$ 个非输出时刻上的原物理角共轭恒等式；
- 全面表边的两次反向出现、材料标签不变及赤道只出现一次；
- $257$ 个独立角反解的原方程代回，最大残差
  $7.105427357601002\times10^{-15}$；
- 被改动的峰参数、缺少原峰中心环等输入确实拒绝。

这里使用的是**合成未标记 provider**。这些检查不包含 bf5e 的帽或肩
数值重返，不证明它的接缝已闭合，也不证明连续嵌入、reach 或误差收敛。
它们仅支付本条实际完成的生成结构。

## 5. 当前实际场的接入约束

[R293](R293-the-complete-bf5e-cap-below-the-original-tolerance.md) 已付的同场完整帽将作为帽定义，
采用它实际选定的 `6bc205c2ab8d55e3521044a9cdb6f99d99d4a2e3933db4a04d0f71eedec375e3`
外桥，不把较松的候选桥或别的曲线的有利部分拼入。

肩 provider 将消费同 `6955` 场的物理角 ODE。
`HELD10-CARTESIAN-TRIAL-v1` 多项式只可用于有限预览的点评估：
其每格 `position_error` 是精确试场多项式到原 ODE 图的后验误差。
若使用浮点评价及浮点角反解，还必须分别说明其求值误差；
不能把该后验项冒充完整的“输出顶点到真图”误差。

实际闭图生成入口必须绑定自身的完整肩证书、肩锥接缝证书、
真实桥宽、全部分段源、空间定位与 R293 帽身份。
这些必要数据没有齐备前，不能以默认桥宽、默认竖移或已付的旧候选代替。
本条首次发布时尚未输出 bf5e 的完整网格文件；后续实际输出及
小于 $5$ MB 的文件回读将在本条追加独立记录。


## 6. 已实际写入并独立读回的五份测试网格

新增三个文件：

| 文件 | SHA256 |
|---|---|
| `registered_family_mesh.cjs` | `3695679e53efda3cd4cf8e5618773771ec97a9b8d8ac41864daeefbaa04ebd6b` |
| `verify_registered_family_mesh.cjs` | `96a0356452fda89db7d6b40a25592e2bbb399c27fe7fe62da3883738d2726f86` |
| `check_registered_mesh_io.cjs` | `2352c4d3ba6b70cc15a9598ebbc91e43dfa8470e732feac29b18e2c9571a5b60` |

`registered_family_mesh.cjs` 将原材料点评估器与其实际来源分开。
正式入口逐项检查原 field、固定度量、分段覆盖、各输入字节摘要、
实际肩锥接缝证书、真桥宽及共同空间放置。
其中 `HELD10-CLOSED-SURFACE-LEDGER-v1` 是必须由实际证明文件构成的
闭图登记，不由网格程序生成；缺项、异场或未闭图不能从正式入口输出。

五份测试使用相同的**合成未标记 provider**，
实际在 Node 24.22.3 写出 ASCII PLY，再从磁盘完整独立读回。
云 run `47055978839`、job `144079325594` 全部 success。
源码冻结于 `3d65c324f8b7350ec22261bff4fe9940719c14a9`。
执行前在 2026-12-03 07:12:11 UTC 真正执行 `git pull --rebase origin main`，
快进到 `642fb2bc2ee7f6fe1f32af1fb2d40e482e4f7f70`；
相对已读规则的两份 README 差异均为空，根与课题 blob 分别仍为
`b9484a599d60e395cafa7258690df32bca330fc2`、
`97184886944bc839ebc52d95162523125f9608c8`。

实际工件为
`held10-registered-material-mesh-check-47055978839-1`，
artifact `15695411901`，ZIP 267523 字节，SHA256

`677e211a94e6b87e551017df8b9d2c9e15e9696436d6c6d8063d065b72fca6d9`。

每份 PLY 的顶点和面数仍为 $1826/3648$，最大文件为 **304270 字节**。
完整字节回读再次检查每条边的双向出现、Euler 数 $2$、所有固定材料标签、
五时相同连通表、单一赤道环、全部固定 cuff 采样、北三南一的原局部图。
小尺度面的有向行列式使用输出 binary64 字的精确有理数，
并将 `z_base+marker_z_offset` 保留为两项相加；
没有因标记高度在合并列中舍入消失而跳过这些三角形。
独立回读 `mesh.json` 的实际 SHA256 为

`230c4b56997540632d98ae4684ce30f454f8e1ae87d537ed7ba2e412e5a06a2e`。

另外八项结构拒绝检查实际通过：缺少接缝、缺少闭图登记、曲线身份不符、
覆盖缺段、零桥宽、未完成的 $C^2$ 图、混用 1252/M128 帽场以及缺少原证明文件。
这些只检验入口分支，不构造或写入一份假证明。
测试工件有 `SCOPE.txt` 与 `synthetic_only` 标志；其网格不是 bf5e 的成品。

直接复现测试：

```bash
S=topics/visible-flex-held-10pct/scripts/resume_980f70e5
node "$S/verify_registered_closed_family.cjs" \
  "$S/parameters/keep-fixed-marked-metric/definition.json" core-check.json
node "$S/check_registered_mesh_io.cjs" \
  "$S/parameters/keep-fixed-marked-metric/definition.json" synthetic-only
node "$S/verify_registered_family_mesh.cjs" synthetic-only \
  "$S/parameters/keep-fixed-marked-metric/definition.json"
```

正式成品入口为

```bash
node "$S/registered_family_mesh.cjs" complete-original-recipe.json mesh-output
```

其中 `complete-original-recipe.json` 仍须绑定实际完成的同场闭图，
不能拿上述测试元数据替代。普通 Node 与会话 V8 的有限三角函数求值可有
末位差异；本节只使用上述真实 Node 文件的摘要，不混用会话内生成的字节。

## 7. 固定当前候选的共同空间放置

由当前直接端口选定的 binary64 常数

$$
d=-0.000004567419627697633
 =-\frac{658234538667}{144115188075855872}
$$

在本生成配方中作为准确固定参数使用。保持原肩赤道为 $z=0$，
整枚北侧帽、原锥及其目标共同平移为 $C+d e_z$。
然后绕 $z=0$ 镜像**未标记**的完整北半面，最后各按原材料 cuff 加入 $3+1$ 标。
不把肩反向平移后仍沿旧赤道镜像，也不在帽和原锥间重复加 $d$。

这个选择不声称 $d$ 已被证明等于连续角均值；
同场剩余接缝位差仍由实际端口证明支付。
R293 原帽的支持下界与原点半径上界在最终合并时分别减、加 $|d|$。


## 8. 原旋转深核高度已按原字恢复

为生成实际深核顶点，读取了原已付 keep 工件 `15604015282`
（run `46877970582`）。本次下载的 ZIP 摘要实际核为
`9d823e866fc458dfc7e21b1e15a520b5cee46f8f69e254960238430727eba53f`。
只从 `checkpoint-columns.tgz::annulus/geometry-001.json` 取出需要的原 JSON，
其字节 SHA256 严格等于
`80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30`。
原深证书仍为 `e6f243400a8fbd3e432ee25dd1a01ad9dc0aa55d7ca9feb3d1c75e1c0aeaacdb`。

新增适配源 `read_original_polar_primitive.py` 的 SHA256 为

`156547d311a8e38697362e00b82eae3c896cc38af52a4af07ff3d734aa17392a`。

它复用 [R209](R209-original-metric-rotational-polar-core.md) 的原始积分算法：
每个 log 窗中解精确有理多项式恒等式 $2P+P'/h=a$，在有向指数区间
上计算端点差；真正 1152 级微观模板的剩余积分仍保留为它已有的正高度区间。
没有重求原场，没有把微观模板改成平盘，也没有据此登记新精化层。

设

$$
J(r)=K\left(\frac{r^2}{2}-\frac{r^4}{6R^2}
                    +\frac{r^6}{30R^4}\right),\qquad
I(r)=\int_r^{r_0}w(q)\,dq .
$$

与当前宏多项式**零常数项**衔接的旋转高度为
$Z_{\rm rot}(r)=-J(r_0)+I(r)$。因此不得把 $I(0)$ 本身再次叠加到
已经按宏零点归一的极高。实际 140 位有向计算给出

$$
I(0)=2.0168949251912076\ldots\times10^{-11},\qquad
Z_{\rm rot}(0)=-1.5444773238270706\ldots\times10^{-13},
$$

两端均保留精确有理包围；包围宽
$<6.798\times10^{-69}$。当前六极宏常数、此原旋转偏移及本条 §7 的
公共放置 $d$ 分别只使用一次。

取样表含 17 个固定半径、原 59 个 log 窗的来源以及真 cuff 和原 native cut
的有向包围。其原各分段的定义仍沿 R220/R228/R229：
$H=S_5(\log(r/\rho_*)/6)$，$\rho_*$ 是原真 cuff，
不把预览所选的较小平盘半径变成新的物理 cut。

实际云 run `47057850863`、job `144085617220` success；
执行前在 2026-12-03 07:26:05 UTC 真正 pull 到
`e08d2f8e6139a9f9bd73fa28b0ec59a9dbe69cbe`，两 README 差异仍为空。
工件 `held10-original-polar-primitive-47057850863-1`，
artifact `15694394588`，ZIP 28571 字节，SHA256

`723c6f293748991108c2f7f36611cd6b204759e244923d5733288164782d8d8d`。

`data/primitive-preview.json` 的 SHA256 为

`2ae66f1f15d978f9a77ea06d77f2cbdb37f04383121bf7650bf9746cb7d98fb9`。

工件内保留 `data/original-geometry.json`、`data/original-deep.json` 和完整源。
后续采样直接消费这个小包，不再为这份原 JSON 下载旧大包。


## 9. 已实际复现的同 bf5e 帽图有限采样

新增 `sample_registered_cap_chart.cjs` 与 `prepare_registered_cap_preview.py`，
只消费 R291/R293 已付的原 `47297f5f…` quintic、原共同控制和原外 Cauchy 字。
前者以原完整 Cartan 程序的 SHA256

`17f35e5cbf765480a03787d9b6915d8b4ba00f4790ef84f04e688228442b6ee1`

为严格编译守卫，在原径节点处插入透明位置回调。
没有改变高度场、原 RK4 步、原完整相位、三个 Cartesian 初值，
也没有重新调用非线性或 Jacobian 求解器。
取样回调的整数角节点分支保留原操作顺序；非网格角的预览分支
明确使用原初始数组的三角插值，不将有限插值冒充连续证书。

第一次云读取因端口逐字比较而停止。随后保存的独立诊断实际表明：
新增回调与同环境未改 `fullChart` 的全部端量逐字相等，
但旧原回包使用 Deno 2.9.6 / V8 15.0，而首次预览误用
Node 24.22.3 / V8 13.6。两运行时的角二导末位差最大为
$1.193212195715887\times10^{-13}$。
没有放宽守卫，也没有删除这次失败；两次停止的工件分别为
`15695264970`、`15696727963`，后者保存全部具体差字。

消费者改回原 **Deno 2.9.6** 后，在
$0,\pi/4,\pi/2$ 三角、两端、六 jet、三坐标的 **108 个量**上，
透明回调、未修改原程序和旧已付回包三者全部逐字相同，
`mismatches=[]`。在此基础上，实际按 $128$ 个角与 $33$ 个原径节点
记录了 **4224** 个 Cartesian 位置，径向取原 $4$ 子步。
该有限表的 SHA256 为

`da81ff4ed9892768e2d265c068f94f88809c35f5710dd162ff64c887a45a899e`。

同一次消费还逐字核对并保留 R293 的八个实际组件：

| 组件 | 原摘要前缀 |
|---|---|
| 原有限 collar | `6284a21e6db317a0` |
| 实际内接口 / 内桥 | `66a4b4c0b189cb9c` / `befc343001d6baa2` |
| 实际外接口 / 采用的外桥 | `b250355968e91864` / `6bc205c2ab8d55e3` |
| collar 证书 / 原 Frenet lift | `855c68a6a46d70f8` / `7f26d310b97993d0` |
| 完整帽汇总 | `44a1267758044959` |

完整摘要和原工件内路径见 `data/assets.json`，SHA256

`13eccad9d1081df5dcd01395ef43449c7c2cede5fbb4c7f0cfcd5878f610fcbe`。

成功云为 run `47059904275`、job `144092499795`。
2026-12-03 07:41:03 UTC 实际 pull 到
`ac10563132903f5a226a8724f6a7962cad5a0eab`，两份 README 差异均为空。
工件 `held10-bf5e-cap-preview-assets-47059904275-1`，
artifact `15696292089`，ZIP **3416634 字节**，SHA256

`768d554a99e6898c15fdc4643767c995d4b017bf16364c28db481e581e38078e`。

工件保存原场压缩字节、原共同控制的相对目录、原 raw/宏度量、
旧端口、完整差字诊断和采用的八个组件。
当前采样源 SHA256 为
`6fd487a738fcecd63fc3e91a87f9f9db4229d4be34a7e86ef522f982408298ac`。

本节只完成了实际帽组件与有限点评价的接入。
它没有新增帽场，没有构成新的径角精化层，没有支付肩锥桥，
也尚未输出一个冒充闭图成品的 bf5e 网格。


## 10. 原帽、两桥、有限 collar 与原锥的实际组件 evaluator

`registered_cap_preview_evaluator.cjs` 已把 §8–9 的实际字节接成
一个有限点评价器。它读取原控制重建同 `bf5e` raw，逐项核对原场、
原深核表、八个 R293 组件及已经完成的 Cartan 采样。
所用源 SHA256 为

`1d23a4fc0a8a7eda65ab28b5186627d7801d48ef2008e34a8f3c8cba9322cfd4`。

当前调用 `createCapEvaluator(ASSET_DATA, PRIMITIVE_DATA)`，
返回 `point(radiusExact, physicalAngle)`、原 `coneAt`、原 `collarTrace`、
宏图与保存的 Cartan 端口。取样半径保留有理字符串；
帽内使用 §9 保存的原径节点。固定五个时刻的 $64$ 个材料角
可直接消费已有角点；其他角的有限预览分支仍明确标明为初始三角插值。

实际连接顺序为原深核、当前宏图、原内桥、原连续帽图、原外桥、
原 90 格有限 collar、原三个宽度的 Frenet lift、原 ruled cone。
整个入口不求解新高度场、collar 场、Jacobian 或肩场。

两个 Hermite 桥的六个宽度直接从原采用的证书读取，并独立核对为：

| 径向 jet | 内桥法向 | 内桥切向 | 外桥法向 | 外桥切向 |
|---|---|---|---|---|
| 0 | $1/327680$ | $1/80$ | $7/16000$ | $7/250$ |
| 1 | $1/671088640$ | $1/671088640$ | $7/2097152000$ | $7/2097152000$ |
| 2 | $1/671088640$ | $1/671088640$ | $7/2097152000$ | $7/2097152000$ |

在端口参考法向上分解真实有限三维差，内侧采用
$(-w)^j H_j((a-r)/w)$，外侧采用 $w^j H_j((r-b)/w)$。
程序核对原径向 0、1、2 阶在连接端的符号与系数，
并在支撑外返回零修正。这里的参考法向随物理角变化，
不是只对一个固定轴分量施加修正。

collar 仍使用证书定义中的 $2^{-110}$ 原整数词和全部保留角频，
两个原特殊 knot $0.28,0.285$ 分别按 $7/25,57/200$。
最外 Frenet lift 的三个宽分别为 $1/100,1/500,1/2500$；
没有把三阶全套都改成 $0.01$。原锥通过 R272 的完整 ruled 数据
及原材料角单调反解作有限评价，没有改成径向缩放圆锥。

原极点高度按当前宏常数加 §8 的旋转偏移给出；有限显示为

$$
z_{\rm pole}=1.2312485611348893,\qquad
z_{\rm pole}+d=1.2312439937152617.
$$

连续定义中的真正值仍由原宏有理参数、原深核 primitive 包围及固定
有理 $d$ 定义，不由这些显示小数重新定义。组件文件中的坐标尚未加
外部 $d$；它只登记应由总装加一次的准确参数，避免重复平移。

实际云 run `47062004486`、job `144099536354` success。
读取了两份已付小工件，没有再次下载旧大 keep 工件或求解原场。
共 **1207** 个源结构、实际宽度、原端点和有限位置检查通过，
保留 **85 个半径 × 64 个角**的有限位置。原极区中两个准确半径若
在 plotting binary64 中变成同一数，只输出一圈预览顶点；
原准确分段、原字节及原连续证明均保持完整，未作为新精化登记。

输出 `component-preview.json` 的 SHA256 为

`2fd543d39a4a1f5d358375c3dbccffae26be4a024b681ba9162cdaba056c210e`。

工件 `held10-registered-cap-components-47062004486-1`，
artifact `15695849882`，ZIP **86981 字节**，SHA256

`0d388c4882673dd04113de12f45f0989e05d8f8971a7e5fd0c0c2a12179b7524`。

执行前在 2026-12-03 07:55:54 UTC 真正 pull 到
`57c8969797532c024c77184b04843b10a5728763`，两份 README 差异为空。
检查源 `verify_registered_cap_preview.cjs` 的 SHA256 为
`ad75804c355d4632b26fe1424dd95fe77a90f5f7f4e32f5d6a14cc43812c7fb4`。

这些文件仍是**有限组件预览**，没有肩锥接缝或完整肩部，
也不把未另支付的浮点评价误差算进 R293 的连续界。
正式闭图总装继续等待同场真实接缝参数与肩证书，
不以这一有限表替代最终闭图登记。


## 11. 同场完整肩 trial 的有限读取与总装坐标

几何支线已完成同 `6955` 原肩的 Cartesian frame 工件
`15697753376`（run `47052684562`），ZIP SHA256
`eb339de011025e2a7b3f3f53a62d60b33ec8f3b49c915cfe5e0dfd14cb0954ef`。
本条仅消费它已经完成的文件，不重建 trial、不重新付 frame：

| 原文件 | SHA256 |
|---|---|
| `cartesian.trial` | `79354b1f1695e20359c6386f6d3e3e82f09d0ccee8bd5b8912ad32cb49ddb92b` |
| 解压 context | `d2536e6c7717ff906b25313613d853c5634a0b45663dace69ef27d314823f3a9` |
| `frame.json` | `6fb33fdd8aba14bac44d5c4506e9e42852e76b32b379010a5ce078a8b4433340` |
| 1182 个原证明闭格 | `d32b53b82744e91e8f61a36de78836bdc1707955458fbaf77d6d765e69ba6772` |

新 `sample_registered_shoulder_trial.cjs` 逐字核对 field、context、
原角图 support 和上述完整证书，再顺序读取原 **297** 个计算径格。
保留 degree $8$、每格 $2$ 子格及全部 $256$ 个角频；
正 Laurent 字的角频率是 $k$，不误读为 $2k$。
在选定准确弧长处对原有理插值多项式作有限评价，
再求原物理角方程 $u=\xi+\eta(s)q(\xi)$ 的单调反解。

实际取 $12$ 个弧长环，包含原赤道、原 chart exit 与

$$
s_{\rm cut}=\frac{7182982917234425}{4503599627370496}.
$$

端格使用这个准确 cut，不用保存的近似末节点替换它。
每个环附上覆盖它的原闭格 `certified_trial_to_true_position_bound`。
最大值约 $7.142125683190183\times10^{-10}$，作为真实已有的
trial→ODE 位置上界原样保留；它不是当前肩锥真实接缝位差，
也不包含浮点插值、角反解或最终空间旋转的总误差。

实际读取云 run `47064155611`、job `144106725854` success，
共 **4200** 个身份、环标签、全频、五时有限评价与赤道检查通过。
原赤道的 $z$ 在所有所查材料点逐字为零，入口没有把它再压平。
物理角代回最大残差 $1.7763568394002505\times10^{-15}$。

`data/shoulder-preview.json` 与 `data/shoulder-preview-check.json`
的 SHA256 分别为

`8da2914470e4c648dc09f570fb6d7648b0a61c8d038ccbe15e99d8951e153795`，

`25e597d229c239d4d9033d5c826096d6979bbbf283a07bb696236d7ee328c843`。

小工件 `held10-registered-shoulder-preview-47064155611-1`，
artifact `15698861388`，ZIP **114252 字节**，SHA256

`d019820779e497b4d5f1138dc20a6cd058da41fe30f19e9910fab741f6312ab1`。

执行前 2026-12-03 08:10:51 UTC 真正 pull 到
`7f4fc8fe8c57413800d4c499daa88d68fd141fe4`，两 README 差异为空。
采样源 SHA256 为
`e0c7b26954b70a53f0ba3f56317d20e2b564a6f5b2297b547454875d39878a5c`。

总装源 `registered_original_family_provider.cjs`（提交 `969661d3`）
已准备消费同场帽、此肩表以及尚待完整支付的真实肩锥 adapter。
肩锥桥沿 $s$ 向前延伸，原锥上

$$
r(s)=r_m-\frac{s-s_m}{\sqrt{1+W^2}}.
$$

这里保留原子午线定义与准确 $s_{\rm cut}$；
不以 $r(s_{\rm cut})$ 的包围中心建立新 cut。
所有 $r>R$ 的锥点都交实际桥 adapter 处理，
故若最终采用较宽的 $s$ 桥，程序也不会只在 cut 的一个窄环附近修正。
帽及锥的共同 $d$ 由总装只加一次，原肩仍留在赤道 $z=0$。

配方的准确宽度可为正有理串，也可为
`{kind: "original_S_times_rational", factor_exact: "q", W_hex: "原字"}`，
后者准确表示 $q\sqrt{1+W^2}$ 并绑定原 $W$ 字。
实际 closure 必须逐字携带同一宽度表达式；
本支持不指定最终宽度，也不登记一条尚未支付的桥。
目前尚未产生 bf5e 完整闭图网格。

## 12. 原物理角接缝预览接口与已永久保存的共同控制

`registered_shoulder_cone_preview.cjs` 现在准备从同场实际直接端口
`12721c143ba689461dd713b5ffe34ed8c8ee2f68c753f8fe9808c3320f31fb60`
读取六个 $s,u$ jet。原表按均匀 raw 角 $\theta$ 编号，物理角
$u_j=\theta_j+\phi(\theta_j)$ 一般不均匀。因此先对周期相位
$u_j-\theta_j$ 和各世界分量分别保留完整 Fourier 插值，再解
$u=\theta+\phi(\theta)$，最后评价六个 jet。
这里没有对世界位置再求 Fourier 二导，六个 jet 均来自已经付过的
直接物理端口。

接口以准确 $s_{\rm cut}$ 定义桥，从原 $r(s_{\rm cut})$ 的
**实际连续包围**读取有限点评价参数；包围中点只用于有限预览，
不重新定义 cut。法向与二维切向分解、六个准确 $s$ 宽度、
统一外部 $d$ 以及证书引用必须来自采用的真实接缝。
调用返回尚未加外部 $d$ 的锥与桥点，由总装只平移一次。
当前接口未填写或假造一份已闭合的 bf5e 接缝证书。

新增插值分支用独立解析曲面

$$
X(s,u)=((1+0.2s)\cos u,(1+0.2s)\sin u,s+0.3\cos 2u)
$$

在 $s=0$ 的六个准确 jet 复核。输入取
$u=\theta+0.02\sin2\theta$ 的非均匀材料点，使用独立直接 DFT；
另查 $[-\pi,3\pi]$ 上 $257$ 个非节点角。
实际运行通过 **4626** 个标量检查，最大差
$2.731148640577885\times10^{-14}$，材料角代回最大残差
$1.7763568394002505\times10^{-14}$。
这只检查新有限插值接口，不支付实际 bf5e 接缝或连续误差。

| 文件 | SHA256 |
|---|---|
| `registered_shoulder_cone_preview.cjs` | `f8276747769731f763491eef96b0e1c5b0971c653c94b7b731d33dc6065d8c36` |
| `verify_registered_bridge_material_interpolator.cjs` | `d218abebebb8201ab15b5c92e68edd035cc7ff75c20249b19ff4a53d1d4c3ce1` |
| `material-interpolation.json` | `c1c200390712f6c6443d34ca894dcbce926a95176783a26db1daa0e04aa3f52a` |

实际 run `47067771378`、job `144119090458` success；
小工件 `held10-registered-bridge-check-47067771378-1`，
artifact `15699991698`，ZIP **5077 字节**，SHA256

`6ef196a35b96c19918f7f172554c30fc0908b609da4671a15d498ee791ebc37c`。

执行前 2026-12-03 08:35:02 UTC 真正 pull 到
`3b2b4195ea98ac5f4f591ce95c3531cf39a4bd43`，两 README 差异为空。
本次只运行新插值检查，未重新求解任何原场。

最终小型控制已经在 `00f235e113d98cd26e4f666ced19392b34f82a87`
永久保存。复现直接使用
`scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/`
下原兄弟目录：

| 原相对路径 | 原字节 SHA256 |
|---|---|
| `keep-shared-shoulder/joint-full72-axis-return.json` | `d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28` |
| `keep-shared-cap/joint-full72-axis-return-cap.json` | `a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89` |

本次已直接核对这两份永久文件为 $17591$ 与 $1139$ 字节，
帽的 `shared_definition.file` 仍准确指向原兄弟 shoulder 文件。
原 raw 模板仍取
`parameters/keep-shared-cap/raw-100.json`；
不新建第二份参数树，不用生成的场替代这些原输入。

## 13. 固定材料点表与实际闭图总装入口

新增 `registered_family_material_plan.cjs` 保留 §10–11 的原帽环和原肩环，
并按**采用的实际桥定义**选择锥段材料点。它不把旧材料坐标终点
$L=4314921964400839/2251799813685248$ 直接当成物理弧长终点。
R277 已给两者间固定单调映射 $\ell=h(s)$；原角图则为
$u=\psi-e(s)\sin(2\psi)/2$。这些映射都与族参数 $t$ 无关，
所以用 $(\ell,u)$ 标记同一批材料点不改变原度量或材料对齐。

锥段点表只需要原准确 cut、原 $R,W$ 和真正的
$r(\ell_{\rm cut})\in[r_-,r_+]$。
令 $E=1+W^2$。对任何所选正有理 $q$，程序以整数有理运算检查

$$
q^2\le E(r_--R)^2.
$$

于是 $q\le\sqrt E\,(r(\ell_{\rm cut})-R)$，从而

$$
r(\ell_{\rm cut}+q)
=r(\ell_{\rm cut})-q/\sqrt E\ge R.
$$

这证明每个所选弧长环仍在**原锥域**内，无需用包围中心定义几何。
若实际宽为 $a\sqrt E$，程序可按其有限显示值选择若干 dyadic 内点，
但每个点都重新通过上式准确检查；点标签的有理性不把实际宽度改成有理数。
真 cut 单独保留，原肩环按弧长递减接向赤道；
帽的最后径环仍是原准确 $r=R$。这些取样不作为新的径角精化层。

新增 `assemble_registered_family_mesh.cjs` 从实际输入路径表、
既有组件、采用的接缝定义及完整 closure ledger 写配方，
然后调用原五时 PLY writer。它要求真正冻结的仓库提交，
记录 source commit、组装源及材料点表源摘要。
原四标、北帽与锥的一次共同 $d$、原赤道 $z=0$、
每时刻相同的 `material_id` 和拓扑均保持原定义。
每个实际输出仍由 writer 独立检查严格小于 $5$ MB。

| 新接线源 | SHA256 |
|---|---|
| `registered_family_material_plan.cjs` | `c085c40c0ffdf1ca5decbd9a1ec9f8873d1c5ea062d3a2e0496ee5b51f8de8ea` |
| `assemble_registered_family_mesh.cjs` | `abda04dc0955a5838c11763f5aa566d8f1efa7fa079c985afd97361402c878ed` |

当前两源已保存并通过语法读取；尚未拿一份尚未完成的桥回执来运行最终总装，
也没有创建带 `complete_unmarked_c2_surface:true` 的替代证明。
实际运行只应在所用 R295 桥自身付清后登记其文件身份和五份网格。

## 14. 后继采用的真实均值竖移与有限显示值分离

本节按 [R295 §11](R295-full-circle-original-developable-terminal-series.md)
正式更新最终候选的放置定义：

$$
d_* = \frac1{2\pi}\int_0^{2\pi}
 [X_z(s_m,u)-C_z(r_m,u)]\,du.
$$

这里 $X$ 是保持原赤道 $z=0$ 的真实肩解，$C$ 是**未平移**
的同原锥。旧 §7、§10–12 中的 binary64 $d_0$ 及相应显示极点高度
是已经执行过的历史预览，继续保留其原身份；它们不再冒作采用的真实均值。
原帽、collar、原锥、肩场以及未平移的所有组件表都不需重求。

R295 已从同图旧完整位置差界推出

$$
|d_*-d_0|<1.238\times10^{-9},\qquad |d_*|<5\times10^{-6}.
$$

最终严格几何应按 $d_*$ 自身区间付费；
角向 BVP 对减去物理均值后的误差，不能用作对旧 $d_0$ 的绝对误差。
完整候选仍未因本节的参数接线自动变成已完成闭图。

这个准确常数也与族时间无关：绕 $z$ 轴旋转保持 $z$ 分量，
而完整 $u$ 积分对周期角平移不变，所以

$
\frac1{2\pi}\int_0^{2\pi}
 [(R_\alpha X(s_m,u-\alpha))_z-
 (R_\alpha C(r_m,u-\alpha))_z]\,du=d_*.
$

因此采用 R212 的原全时共轭时不需重新选择竖移。
下半面的符号由未标记北图的镜像产生，原上三、下一标记仍随后按固定材料点加入。


新 `registered_family_vertical_placement.cjs` 定义
`true_terminal_physical_mean_difference` 参数类型：
绑定同 canonical、同肩字段、准确 cut、原 `du/(2*pi)` 平均、
原 terminal packet 摘要、实际 mean 消费源摘要及相应证明文件。
回执的 `placement.interval` 两个有理端点确定区间；
packet 和 source 字段还需逐字核对。
连续定义始终是上述积分，而非该区间的中点。

网格的 `finite_preview_value_exact` 取区间中点，准确半宽另列为
`exact_parameter_uncertainty_radius`。
`registered_original_family_provider.cjs` 与
`registered_shoulder_cone_preview.cjs` 已共用这个绑定值；
后者的有限差和总装外移使用同一显示值，避免把两种放置混在一个端口里。
旧有理竖移仍作为明确的历史分支可复现，不能接受一个居中后验冒充旧分支的证明。

### 准确桥对这个常数的依赖

以下是连续表达式的恒等式，不包含浮点评价误差。
固定采用的六个桥宽及原参考单位法向，记端口正交投影为
$\Pi_N,\Pi_T$，其中 $\Pi_N+\Pi_T=I$。
两个零阶 Hermite 截止核记为 $H_{0,N},H_{0,T}$；
在桥外延方向上均取 $[0,1]$ 中的值。
竖移只改变零阶差 $\delta_0$，不改变两个 $s$ 导数差。
故以同宽度比较两常数 $d,d'$ 的准确桥时，

$$
\widetilde Y_{d'}-\widetilde Y_d
=(d'-d)[I-H_{0,N}\Pi_N-H_{0,T}\Pi_T]e_z.
$$

方括号在法线和切平面上的特征值分别是
$1-H_{0,N},1-H_{0,T}$，都属于 $[0,1]$，因此其 operator 范数不超过 $1$。
于是准确连续位置对 $d$ 的改变量至多为 $|d'-d|$。
帽及未修正锥段也满足这个界，肩段完全不变；
镜像、绕 $z$ 轴旋转及固定材料标记不会放大此位置差。
这只说明**该参数本身**的区间费用，不能把未付的 Fourier 插值、
原 trial、浮点旋转或完整顶点误差一并设为零。

| 当前接线源 | SHA256 |
|---|---|
| `registered_family_vertical_placement.cjs` | `d066af25f1c4b4595057bf786696fc5633ae564d3397e360ffa36c7661063a03` |
| `registered_original_family_provider.cjs` | `7ad9391d189b6ceca643dadd824f00338d8dbc045c9d12603323f35671753e31` |
| `registered_shoulder_cone_preview.cjs` | `5939aa2a48d9e437c5ed75c7aec201347ccbb933333e325b287ad18fd3526bfa` |

本次真实 V8 检查只核对了两个有理端点的准确中点/半宽、
旧 $d_0$ 分支逐字保存及反向区间拒绝，共 $5$ 项。
新的同场 mean/centered 联合回执及最终桥尚待其实际运行；
没有以这个参数检查替代它们，也未生成新的 bf5e 闭图网格。


## 15. 实际真均值回执的绑定

本节已消费根会话实际完成的
structured-mean-terminal.json，SHA256 为
fc6ca1333d461c4e37e5340621fefc94d761ed2080dd041ec1fd175cc9aa4a38。
原 run 47072135879 / artifact 15700534383
把同 bf5e / 6955 原场、准确 cut、物理角均值与原 packet
7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc
和实际消费者 574b341156b2adf2746b3809a0720af372a3d573dc7a42d4a9428efd605788c2
绑定在同一回执中。

新增 export_registered_mean_placement.cjs 只读该回执。
它严格校验上述三个身份，读取其嵌套字段
placement.interval、placement.packet_sha256 和 placement.source_sha256，
输出§14的符号参数定义；原方程或场没有重新求解。
此定义仍是准确真均值 $d_*$，不是所读区间的中点。

实际 Node 24 文件执行已在 run 47074961171 / job 144143692008 成功。
输出 artifact 15702249189 的 ZIP SHA256 为
8c3754e55cdd1c7227bc1970c5eb0a12e23b7ad99f64745028e2770d1b825b49；
其中 mean-placement.json 的 SHA256 为
40ee03e36dea42f4282424252a55f7092b968eb231047cb6df34b43ce668d414。
消费者源 SHA256 为
0f9a261d7284f5e0ee84ea61ccb3e34758a19a7aaa0f78218ffef35e9d17a356。

该回执给出的区间用共同分母
$D=1766847064778384329583297500742918515827483896875618958121606201292619776$
表示为

$$
d_*\in\left[
\frac{-8071193966304255429185067749106398800439600749374823168888525090817}{D},
\frac{-8068670154346438261136521759507433735489235213967277357746070425599}{D}
\right].
$$

有限显示入口采用的中点另列为

$$
d_{\rm preview}
=\frac{-3259419602012322795988446598670931727121}
{713623846352979940529142984724747568191373312}
\approx-0.000004567419682890074.
$$

参数区间半径约为 $7.142134732905503\,10^{-10}$，
是准确真参数到这个有限显示值的包围费用。
它仍与有限多项式到真 ODE 图的误差、浮点评价和角反解误差分列，
没有冒作总顶点误差，也不替代准确物理均值定义。
最终完整输出必须同时绑定实际肩锥桥回执和完整闭图账本；本节没有生成它们。

本次冻结源为 08c90872b9bf8dd5aa82fcf432b960acaf8cefb0。
实际云工作树于 2026-12-03 09:20:10 UTC 执行
git pull --rebase origin main 到
115a1c5549dc30343edd5c51b4fe57d111ee06a6；
两 README 与§14记录的规则 blob 均无差异。


## 16. 实际完整肩锥定义与十二份证明文件的绑定

后继总装采用 [R298](R298-the-complete-bf5e-marked-closed-family.md)
已经证明的同一闭图，准确肩锥 cut 仍为
$7182982917234425/4503599627370496$，桥变量是原弧长 $s$。
六个实际宽度为

| 项 | 准确 $s$ 宽 | 实际核 |
|---|---|---|
| 零阶法向 | $1/100000$ | 原 quintic Hermite |
| 零阶切向 | $8/25$ | 三段 quartic，层参数 $1/64$ |
| 一阶法向、切向 | 各 $1/100000000$ | 原 quintic Hermite |
| 二阶法向、切向 | 各 $1/100000000$ | 原 quintic Hermite |

切向零阶核直接消费 segmented_cone_bridge.cjs::exactKernelValues，
原源 SHA256 为
139daf7921927efe045f41188acf01579dd71eb528ed5b1b8c113e77f51a53cb；
没有拿一个 quintic 预览代替实际三段核。
有限点表也包含其两个准确内结点 $1/64,63/64$ 对应的材料环。
宽度及核改变的只是本次**正式采用的桥定义**，
并非修改原已付帽场或肩场。

准确 cut 半径直接绑定原 terminal-packet.json，
SHA256 为
7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc。
从其 radius_center、radius_error 得到准确有理区间
$[r_c-e_r,r_c+e_r]$，并核对 chart_inactive 与 rpp_exact_zero。
没有使用粗 guard 半径替代这份实际区间，
也没有用其中心重新定义物理 cut。
真实桥系数仍是原真 ODE 与原锥的完整 Cartesian 两阶差；
有限 packet 只用于预览。

完整 proof ledger 的生成源为
write_bf5e_closed_family_ledger.cjs，
SHA256
171c61c55060cd644b28665d23eae64b8a24388963e27bdc0473cd4d33ecfc35；
该版含原 terminal packet 在内的十二份必要输入。
对应原 R298 正文 SHA256 为
da1babfd7e4ec8634a0e9507f4149abfa8236b16c02512cf5b443d8f19674181。
实际文件检查同时核对原整帽、原两桥、原肩 metric / geometry、
真物理均值、肩锥桥、独立 review、原 packet 及参数文件。
mean-placement.json 被逐字重建为 §15 的 40ee03e3…d414。

首次总装 run 47083188546 / job 144172216182 在实际文件环境中通过
十二项绑定，得到

| 文件 | SHA256 |
|---|---|
| closure-ledger.json | 6308eefc4d93dd27094e174528441fa37a8072060e9cf462f18f227e09a31999 |
| parameters/shoulder-cone-definition.json | b85bdbbaa69365967385620369e138ab7201d5d8e464198621e13394833ba14e |

它随后在有限三角片检查处失败，未生成 PLY。
工件 15706799640（ZIP
a0abcde36fe5d3a89ebab52b36b9780e6466df8e17d1adbe5542c41a916d4de1）
保留这些已成功绑定的文件；失败不抹掉既有记录。
本版 ledger 的 terminal_tolerance_met 为 false，
对应当时原桥约 $1.835\,10^{-11}$ 的上界；
后继若对**同一准确图**证明更锐的界，可以另附新账本，
不必重生成曲面或网格坐标。

## 17. 真正失败的有限面及共同材料采样修复

为避免重算任何原组件，后继 writer 在检查三角面以前，
先保存全部已经评价的五时坐标、材料标签和拓扑。
run 47085130225 / job 144179025638 实际保留

- artifact 15708540653，ZIP
  3b2c5f064b8b5e998934c0480a20d8fd028643c18f42e0377caa885f073ed468；
- mesh/finite-mesh-states.json.gz 的解压 SHA256：
  39478e6cd7e0eac13b37601fbc48d4dd415b07742e241dfbbfbd263c5cb3ef5f；
- 该 gzip 自身 SHA256：
  d6d2cf52c86439f53ec517206c446553c3af3bb996fc83d86ba22b629b65be23。

诊断精确定位到 $t=1/4$ 的 face 1971，
顶点编号为 $[955,1018,1019]$。
相邻两环的准确材料半径分别为

$$
r_1=\frac1{100000},\qquad
r_2=\frac{2951479051793529}{295147905179352825856}.
$$

它们的 binary64 显示值只相差
$1.6940658945086007\,10^{-21}$。
在该时刻和材料角，顶点 955 与 1019 的完整有限坐标逐字相同：

$$
(8.314696123024186\,10^{-6},
 -5.555702330189303\,10^{-6},
 1.231243993693342).
$$

因此该面的精确 split-coordinate determinant 为 0，
其中一条边的长度也为 0。
这条实际失败是两个几乎重合的采样环在浮点评价后重复，
不是一个负 determinant 被较宽门槛放过，
也不是对真实曲面已证定向的反例。
单独有连续正支撑证明，并不自动保证任意选取的有限三角片非退化。

修复只作用于**有限采样计划**：
对同一图表中相邻、相差不超过
$32\,\mathrm{EPS}_{64}\max(|q_1|,|q_2|)$ 的采样标签，
在五个时刻共同保留一环。
原标记中心、准确 cut 和原 $r=R$ 端点具有保留优先级。
本次实际只合并上述一对径环，保留 $r_2$。
所有准确分支边界与真实几何定义仍在原 provider / 证明中；
两个不同材料点没有因此在连续曲面上被认作同一点。

新的 material-map.json.gz 完整保存：
旧材料 ID 到新 ID、所保留原顶点索引、
被并准确环及保留规则。
对于省去的采样点，映射明示 same_exact_material_label=false，
表示有限绘图的代表点；其余标签逐字保持。
上下两侧同时应用同一环选择，五时共用同一套索引。
没有逐时删不同顶点，也没有简单翻转或忽略失败面。

replay_registered_finite_mesh.cjs 严格核对上述缓存、原配方、
原同图 ledger 与材料核心摘要，然后只挑选缓存中的原坐标。
它不调用任何曲面点评估器、原场求解器或证明生成器。
实际代码还核对所有边恰有两个反向入射面以及 Euler 特征数；
随后原 writer 的每面严格朝向与每文件 $5$ MB 门全部照常执行。

| 后继源 | SHA256 |
|---|---|
| registered_shoulder_cone_preview.cjs | c65fa7f16d4a7b675f5e146113c7e67d042521f3648335c15db03e0120311a11 |
| prepare_bf5e_registered_export.cjs | 8bf6e56c43cc9c6cdd029f612904849eddfd9929b77eb6cc83ddb55d4d35b003 |
| registered_family_mesh.cjs | bfd991bcabe38de667a23d1172cdeb07a12dcd1772a57b31a2160a28e5f37c57 |
| registered_family_material_plan.cjs | 257b4f233db91dd8f9c68a74a64a94da5529084582f72750e657eead07301bfa |
| replay_registered_finite_mesh.cjs | 9327541966ea13adf06ad9fd59c8fa8e4ddb97121d2946798504d3b54f67461a |

## 18. 五份实际同材料 PLY 已生成

唯一缓存重放 run 47086231780 / job 144182914317 成功，
冻结源 d70c8ec04c087999ef3b15a59eaac0f179a0d4a9，
workflow head cbcfd801404489b32bcb20c557a325e8381765b5。
实际 Deno 2.9.6 文件执行只消费 §17 的已付缓存。
输出 artifact 15708997387，
名称 held10-replayed-bf5e-five-family-meshes-47086231780-1，
共 3773210 bytes，ZIP SHA256 为
0318f45d5bbd5273cc6e9a6ffcc867fac94f34fcecc6c7b51cf8eb5cbdcaca9b。

每份 PLY 都有 14018 个顶点、28032 个三角面和 42048 条无向边；
准确整数 Euler 特征数是 2。
所有边均有且仅有两个反向入射面，
五时全部三角面均通过保留的严格外向检查。
所有文件都保留 z_base 与 marker_z_offset 两列，
四个原微小标记的配方和材料编号未改。

| 工件内文件 | bytes | SHA256 |
|---|---:|---|
| mesh/t-0-of-4.ply | 2397893 | b87e5ba9e3999c987b3cf221ece29f7b180ab9c29a7823b3d27ffa0a0d0af1b2 |
| mesh/t-1-of-4.ply | 2398431 | 0133566fadec16c6fcf2e298119a5ce24c7d166abb7d312ad23a7b8598b71f4b |
| mesh/t-2-of-4.ply | 2398463 | bf9eb019032488f4ef09ae69e4afefec095a906879401b88aa038b7ec4c8a7f4 |
| mesh/t-3-of-4.ply | 2398413 | f5591cc85702bae0d95d09acbdf1add9478feaf2bbbeefa920b14479b3e155ab |
| mesh/t-4-of-4.ply | 2398136 | f9985ec7841b05edf57084686a6bbbefddf4f2d922f435562e78b9b9010db30c |

每份均严格小于 $5\,000\,000$ bytes。
mesh/mesh.json 的 SHA256 为
9a7a464545458063b44954f7d521cf9f354403b1f358022a2dfc3dd776562454，
mesh/family-recipe.json 为
7ed28d6217fe73cb40310b6829e218a580010119df7ce3a168330e656c97f42f。
manifest 绑定同一准确原图、五时共用材料标签、源、
完整 cache lineage 与原十二文件已验证的 ledger
6308eefc4d93dd27094e174528441fa37a8072060e9cf462f18f227e09a31999。
这些都是 Actions 工件中的可重算输出，没有提交到 git 或 Release。

这些网格是已证明连续配方的有限采样，不把三角网格本身称为 $C^2$ 图，
不从五个时刻外推全时证明，不用有限顶点代替全域支撑、reach 或曲率界。
显示竖移仍按 §15 的有限中点，真实族定义始终采用 $d_*$。
原 trial 到真图、放置区间和未付浮点评价误差继续分列；
本次没有新建一个未付的总顶点误差保证。

为定位可能更锐的连续半径后验，manifest 另记录有限诊断：
五时最大采样范数约为 $1.489252328222087$，
在北侧原肩材料环
$\ell=4631785536285647/4503599627370496$，
$t=0,u=0$ 的点为
$(1.1171287710732094,0,0.9848328822472205)$。
这只是已保存有限点的诊断，不作为连续直径或支撑界。

实际 pull 与两规检查分别为：

- 首次总装：10:09:30 UTC，
  b7d45465463633b7977fd859a34a05173f5c82b3；
- 完整缓存诊断：10:21:05 UTC，
  19b7b7cbf0b6929cc14493762de7a04d5d9a05bb；
- 实际五份成功输出：10:27:46 UTC，
  e98969c08f98567104aa62b4e823bfb1bbabc08f。

三次根 README / 课题 README 均仍为
b9484a599d60e395cafa7258690df32bca330fc2 /
97184886944bc839ebc52d95162523125f9608c8，差异为空。
后继同图若只收紧完整误差账本，保留本表五份 PLY 原 SHA，
只另外绑定新证明，不把证书收紧写成新的物理曲面或新精化层。


## 19. 同图原容差证明和原字五网格的实际联合交付

全 1182 格的六体端点新后验、其空间纯标量重价及完整 120 区间
肩锥桥已由各自实际消费者完成，见
[端点完整证明](../notes/paid-body-error-decomposition.md) §7–8、
[R295](R295-full-circle-original-developable-terminal-series.md)
和 [R298](R298-the-complete-bf5e-marked-closed-family.md) 的后继段。
这些工作只把**同一准确图**的有效误差界收紧。
原六宽、三个核、真均值定义、场、有限预览和 §18 的五份 PLY 字节
均未改变。

新的 write_bf5e_terminal_tolerance_ledger.cjs
（SHA256 d9f04a24f8d742329705591fc5209ace3745d4f5db9b8eed450eaceeda1ed15f）
保留旧十二份输入及旧 6308eefc…1999 ledger，
再追加新完整端点、绑定、空间重价、同图桥、review 和后继数学证明。
总共二十份实际文件均逐 SHA256 核对。
旧 closure_proof 保留 da1babfd…4181，
新增 terminal_tolerance_proof 单独冻结为
4ab9e4cc044bfd4d892b5ff1139361d22f8d4e18bf4d0ddea4a6510744ea2917；
没有改写初版未过终容差的历史回执。

### 19.1 对已存有限面的全部准确复核

§18 的 writer 对足够大的正浮点 determinant 采用快判，
仅其余面使用 exactOutward。此次只读打包进一步对五份已存 PLY 的
**全部 140160 个面**调用同一个 exactOutward：
$x,y,z_{\rm base}$ 和 marker_z_offset 均由保存的 binary64
词恢复为准确有理数，先准确相加 split 高度，再准确计算 determinant。
本次浮点快判次数为 0，所有 determinant 都严格正。

这没有重新计算一个曲面点，也没有改动任何 PLY。
它完整支付了“每个已存有限三角面严格外向”这一附加核对，
并继续把它与连续曲面的 $C^2$、支撑和 reach 证明分开。

每份文件还逐行核对材料 ID、图表、原准确材料坐标的有限显示、
角编号、四个原标记和四条赤道轴；
五时的材料列和面索引摘要分别共同为

- 材料列：
  5a916b04c45306bac5a391bbd895079edf629748490000487c1eedb65cc33ff6；
- 面索引：
  8f573e6a00d240c882a8dc28c516e7ae08b716deac41f6d7328cd253dd73b583。

原 14146 个 ID 全部有明确去向：
14018 个保留精确标签各有唯一父 ID，
另外 128 个分别来自上下两侧被并的那一个 64 角采样环，
标记为非相同准确材料点的有限代表。
每个新 ID 均被覆盖，五时使用同一索引选择。
闭拓扑和各文件严格小于 5 MB 的检查再次只读通过。

### 19.2 真实工件、配方与终容差

唯一实际打包 run 47087820888 / job 144188500123 成功。
冻结计算源为 e11db68183f6a88fb42c8e26fbc28088e64da0e4，
workflow head 为 20b75f96dc77c9848dbe058ad45b2cf9e083917a。
package_bf5e_registered_family.cjs 的 SHA256 为
53bfbe3cd68a2cc3ac96d637f7de43cdfe8ce2b77e94e259a2dcede0e0c3d804。

交付工件为
[held10-bf5e-registered-family-delivery-47087820888-1](https://github.com/Rogerhu12/math-research-public/actions/runs/47087820888/artifacts/15708387991)，
artifact ID 15708387991，2746456 bytes，
ZIP SHA256 为
eb3a482bf9feaaaa323619bfb44642a9d12cb0d41e8770bac7057d43c232a55b。
其中 bundle/mesh 的五份 PLY 与 §18 表完全同字、同尺寸和同 SHA256。

| 工件内文件 | SHA256 |
|---|---|
| bundle/delivery.json | dbd8f9b92a4e0ac87fd1d21c28ab76be10d3e88d6ceba2392afa482f5b58c7fb |
| bundle/closure-ledger.json | 3114c111b083b12b0b76b5b6c0d4a821e1e43fdb97f419dcd3bd37a3a79605c3 |
| bundle/family-recipe-with-terminal-certificate.json | 461ebce5bf4e1bedfabd5e25856d7fa2364c2f89e0d97b31f44d08a393180340 |
| bundle/finite-mesh-audit.json | b179c1b650fbb254b04831b676051118c26dc586a1a7c3eb17269e0073e2c661 |

新 ledger 的原容差标志已经在实际文件运行中成为 true，
完整同图的准确度量上界为

$$
\varepsilon_{\rm whole}
\le \frac{600171258471}{10^{23}}
=6.00171258471\,10^{-12}
<10^{-11}.
$$

它也准确核对相对 R222 的实际旧误差见证严格改善超过 2500 倍。
这只是同一已付离散场的后验收紧，
未登记成新的径角精化层，也不声称证明了一条无限精化极限定理。

原 mesh/mesh.json、原 mesh/family-recipe.json 和全部 PLY 不作覆盖；
新 recipe 只挂接同图的新证书，完整保留旧配方和 ledger 摘要。
二十份小证明文件、准确全有限面审计、源摘要和 README
均在该工件中。
整个打包没有调用 provider、renderer、原 PDE / ODE、
新的桥系数计算或曲面点评估。

本次云工作树于 10:37:13 UTC 真实 pull 到
c2068a5453f97bdbc6fb5e46feff74e40984c993，
根 / 本题 README 仍分别为
b9484a599d60e395cafa7258690df32bca330fc2 /
97184886944bc839ebc52d95162523125f9608c8，差异为空。
准确整体族的比例、严格存在性尚未支付的部分及更强目标，
仍由 R298 / R299 与题目 HANDOFF 逐项陈述；
本交付不把微小 $\delta_{\rm E}$ 上界宣传为整像 10% 的变化。


## 20. R300 新固定标记度量的实际五网格交付

本节属于 [R300 的独立新固定问题](R300-the-fixed-height-lower-curvature-marker-variant.md)，
不覆盖 §19 已完成的原 marked-$g_*$ 包。
保留同一个 bf5e 未标记图、原肩帽、全部桥、真物理角均值 $d_*$、
四个标记中心和原共同高度，只按 R300 一次固定

$$
k'_j=\frac{3283269996+j}{10^9},\qquad
(r'_j)^2=\frac{8h}{k'_j},\qquad j=1,2,3,4.
$$

最终新材料度量身份为
d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971。
原 definition 的四项半径平方以外全部字保持不变；
新定义文件的 SHA256 为
bbafa7382bf7373a8f9b95c0b1c6c78d94249545da85dd183f4af8c46183bfb9。
它不是原 $g_*$ 的一次网格精化，也没有把原五份 PLY 直接改名。

### 20.1 全材料支撑成员与真实高度更新

[fixed_height_marker_variant.cjs](../scripts/resume_980f70e5/fixed_height_marker_variant.cjs)
从原有理定义计算新半径，准确核对 $8h/(r'_j)^2=k'_j$、
四峰互异、$r'_j<10^{-36}/31$、支撑不交及包含于原真平 cuff。
其 SHA256 为
76cd97df0171cd756db7b110be3578f261e5ceee749e9b2c6aee652584e48da8。

成员检查先以 $10^{-36}$ 归一材料坐标和半径，再调用已付
certified_signed_angular_boxes.cjs 的有向 $2^{-240}$ 角算术。
这样没有把量级 $10^{-75}$ 的原平方半径放入一个更粗的绝对舍入刻度。
64 个材料角采用原准确半角表，四条坐标轴使用准确值。
对每个材料标签和同侧标记，准确包围

$$
\left(\frac{r'_j}{10^{-36}}\right)^2
-\left|\frac{q-p_j}{10^{-36}}\right|^2.
$$

上端不正给支撑外，严格正的下端给支撑内；
任何跨零的未决情形都会停止，实际没有未决成员。
在支撑内分别包围 $(1-|q-p_j|^2/(r'_j)^2)^4$，
再以原有理 $h$ 生成独立有限高度词。
四个中心特殊保留原高度显示词，未因计算表达式改变一个 ulp。
这一步只评价局部标记多项式，不评价一个原未标记曲面点。

[inspect_fixed_height_marker_supports.cjs](../scripts/resume_980f70e5/inspect_fixed_height_marker_supports.cjs)
逐项消费 §19 的真实五 PLY、共同 recipe 和原 ledger。
其 SHA256 为
65a7732d770a64375ac2a25918616d70905751955dfe4e535fc8b10699b53f90。
唯一实际检查为 run 47091668481 / job 144201934439；
[工件 15710402886](https://github.com/Rogerhu12/math-research-public/actions/runs/47091668481/artifacts/15710402886)
的 ZIP SHA256 为
a5c077f2895734130f82275ab575642fd2c4fcf8bfd355644dbd773d781c3ccb。

14,018 个共同材料点、五时共 70,090 个顶点全部检查后得到：

| 标记 | 原支撑内点数 | 新支撑内点数 |
|---|---:|---:|
| 北 1 | 3 | 5 |
| 北 2 | 3 | 5 |
| 北 3 | 3 | 5 |
| 南 4 | 65 | 129 |

共有 70 个材料点新进入支撑，144 个活跃点中
140 个非峰点的独立高度改变；四个峰的原高度词不变。
不是只更改四个标记标签。
所有旧 split 高度均已对原材料公式核回，
真平 cuff 的原水平坐标也逐时核为原字。
成员小报告 SHA256 为
398efe7908af875364f2553924f6ff1b2254bb54d244c7e3d9584ce101579f3e，
完整新高度缓存的解压 SHA256 为
7fe06339b6771421f023882fb85b4d331d3065143bb60ebfd2f00321d6c5e192。

### 20.2 独立新账本与唯一实际打包

[package_fixed_height_marker_variant.cjs](../scripts/resume_980f70e5/package_fixed_height_marker_variant.cjs)
冻结源提交为 37edace97639f55b66812276acaff58ac31765e1，
文件 SHA256 为
ed6bf30fe5532205e25cf4bc6c5d44060679bc4060376dbe22298311580b2411。
它只消费 §19 的原工件和 §20.1 的高度小缓存，
逐字保留每个 x、y、z_base、材料列、面索引和原取样映射。
每时实际改变 140 个非峰 marker_z_offset；共 700 个时间顶点的 split 高度更新。

普通 merged z 在五时均没有改变一个显示词。
原因是峰高远小于量级 1 高度的 binary64 间距；
独立 marker_z_offset 没有被合并丢弃。
完整连续新图由准确 R300 公式定义，
有限文件以 z_base 与 marker_z_offset 两列保存可读的局部微小高度。
原基底预览的误差范围不因此变成一个新的总顶点误差证书。

[write_bf5e_marker_variant_ledger.cjs](../scripts/resume_980f70e5/write_bf5e_marker_variant_ledger.cjs)
的实际文件 CLI 只读三个严格冻结输入：

| 输入 | SHA256 |
|---|---|
| 原完成账本 | 3114c111b083b12b0b76b5b6c0d4a821e1e43fdb97f419dcd3bd37a3a79605c3 |
| 新定义文件 | bbafa7382bf7373a8f9b95c0b1c6c78d94249545da85dd183f4af8c46183bfb9 |
| R300 数学证明原版 | 4cf057b9acacabc6fbebec6be3b49eed02534a4afacbf0d535a3178d0ab31646 |

ledger 源 SHA256 为
543a1acd87afa349edee666efa7995907e689c00bdc83e5093928898c9a9f0c6。
实际产出的新账本为独立的
HELD10-FIXED-HEIGHT-MARKER-VARIANT-LEDGER-v1，
明确 same_unmarked_surface_as_parent=true、
same_marked_surface_as_parent=false、new_fixed_metric=true。
父账本的二十份实际证明全部逐 SHA 核对并以原字保存在新包中。
后续 R300 交付附录不改写本次冻结的数学证明输入。

唯一新打包 run 47092546465 / job 144204980363 已成功。
[最终工件 held10-bf5e-fixed-height-marker-variant-47092546465-1](https://github.com/Rogerhu12/math-research-public/actions/runs/47092546465/artifacts/15712980003)
为 artifact 15712980003，2811692 bytes，
ZIP SHA256 为
24c4611515715582cc79535423abffc743d64ad3d6f12d4c8b9d349bf9103abf。
旧 artifact 15708387991 及其原 PLY 没有覆盖。

| bundle 内文件 | SHA256 |
|---|---|
| delivery.json | 235ee7f13f1054399547e0dea832612fb5aafd7e39983293b742b1fbe68ed638 |
| variant-ledger.json | 3227b260bc076840e8d026818c4623fbea511261868a459574bd9c30e3072a26 |
| family-recipe.json | b97dbc42a17e14b861791b9c911332cacb523d00892563ef31ab0e5588d18e06 |
| mesh/mesh.json | f9618f74f95a0c28ac16489f9fa7dd9535628b0c5f3274249d1c565a38405476 |
| finite-mesh-audit.json | fa4cfc64bae2a3c112a56451ac147b1e19ef47200b0658aab4dc92720798a521 |
| README.txt | 4f4704eeec76724843b2cd2b627b945c9fb9a1703d8d4b6d16a7df25239c2694 |

独立 global 核对先由原三份完整字重建了 ledger 预期 SHA，
此次文件 CLI 实返与之完全相同。
这项准确聚合没有调用原 PDE / ODE、任一原矩阵列、
全域 metric cell 验证器或新的曲面 provider。

### 20.3 五份真实文件与完整有限面检查

| $t$ | mesh 文件 | bytes | SHA256 |
|---|---|---:|---|
| 0/4 | t-0-of-4.ply | 2398426 | 8b7c5b8bcad9cbb4f6b68dfe55636fae1093d3abc75ac43d259e79880997e41d |
| 1/4 | t-1-of-4.ply | 2398964 | e9f16de47094df0d4d7f5e997171a560a128802baf98c0f9f02c9b55ce4f99ca |
| 2/4 | t-2-of-4.ply | 2398996 | 984489a7b7adf68a063922797d64c7aeb8b7136460163c5999308ea3facfc382 |
| 3/4 | t-3-of-4.ply | 2398946 | 1158a86218945a33aea91e0400c461b1f7fd54e123a124680184e3b4a2b39ddd |
| 4/4 | t-4-of-4.ply | 2398669 | 4058cf1d1e4f304f7f155db3286e42a643769ef76de53fa20ebb93e53ed4abd5 |

每份仍为 14,018 顶点、28,032 三角面和 42,048 边，
每边恰有两张反向相邻面，Euler 特征为 2。
每时各有四个唯一峰标签和四个原赤道轴标签。
五份均严格小于 5 MB。

全部 140,160 个面再次使用 exactOutward：
从保存的 binary64 词准确恢复有理 x、y、z_base 和 marker_z_offset，
先准确相加 split 高度，再准确计算方向 determinant；
此次浮点快判次数为 0，所有值严格正。
这是新有限三角网格的准确外向检查，
未把有限面误称连续 $C^2$ 证明。

原共同材料列 SHA256 仍为
5a916b04c45306bac5a391bbd895079edf629748490000487c1eedb65cc33ff6，
原面索引 SHA256 仍为
8f573e6a00d240c882a8dc28c516e7ae08b716deac41f6d7328cd253dd73b583。
原 14,146 到 14,018 的取样映射和那 128 个非相同准确标签的有限代表
全部保持；没有为本变体再合并一个材料环。

连续 R300 新图本身的全域、全时界为

$$
\varepsilon_\dagger\le\frac{600171258471}{10^{23}}<10^{-11},
\qquad
\operatorname{reach}(F^\dagger_t)=\frac{100000}{328327},
$$

$$
0.102215514046308176264829
\le \frac{\operatorname{reach}(F^\dagger_t)}D
\le 0.102215520470559207788216 .
$$

新、旧图的准确直径相同。
材料位移仍有超过 10% 的已证下界，
整像位移仍只具有严格正性及 $2.726\,10^{-76}$ 的归一化上界。
本有限交付不增加整像振幅结论，不声称最优，也不填补无限精化的精确存在性缺口。

### 20.4 可直接执行的复现

新包 README 含下面同一组具体命令、全部源与输入下载位置。
Actions 入口保留 workflow_dispatch；其 workflow 提交为
766e4eb37c3f41823205760fb50f78eb63c48c24：

```bash
gh workflow run held10-980f70e5-package-marker-variant.yml \
  --repo Rogerhu12/math-research-public --ref main

gh run download 47092546465 \
  --repo Rogerhu12/math-research-public \
  --name held10-bf5e-fixed-height-marker-variant-47092546465-1 \
  --dir final-marker-variant
```

如需在本地从两个已付输入重建，安装 Git、GitHub CLI、unzip 和 Deno 2.9.6，
使用同一冻结源：

```bash
git clone --filter=tree:0 --no-checkout \
  https://github.com/Rogerhu12/math-research-public.git source

git -C source sparse-checkout set --cone \
  topics/visible-flex-held-10pct/scripts/resume_980f70e5 \
  topics/visible-flex-held-10pct/results

git -C source fetch --no-tags --depth=1 origin \
  37edace97639f55b66812276acaff58ac31765e1

git -C source checkout --detach \
  37edace97639f55b66812276acaff58ac31765e1

mkdir -p paid/parent paid/support
gh api repos/Rogerhu12/math-research-public/actions/artifacts/15708387991/zip \
  > paid/parent.zip
gh api repos/Rogerhu12/math-research-public/actions/artifacts/15710402886/zip \
  > paid/support.zip

sha256sum paid/parent.zip paid/support.zip
unzip -q paid/parent.zip -d paid/parent
unzip -q paid/support.zip -d paid/support

deno run -A --v8-flags=--max-old-space-size=2048 \
  source/topics/visible-flex-held-10pct/scripts/resume_980f70e5/package_fixed_height_marker_variant.cjs \
  paid/parent paid/support rebuilt-marker-variant
```

两个 ZIP 的准确 SHA256 依次为
eb3a482bf9feaaaa323619bfb44642a9d12cb0d41e8770bac7057d43c232a55b、
a5c077f2895734130f82275ab575642fd2c4fcf8bfd355644dbd773d781c3ccb。
直接输入链接分别是
[原完整五网格包](https://github.com/Rogerhu12/math-research-public/actions/runs/47087820888/artifacts/15708387991)
和[全部材料支撑缓存](https://github.com/Rogerhu12/math-research-public/actions/runs/47091668481/artifacts/15710402886)。
consumer 在文件入口再次强制全部 payload 摘要，未以 ZIP 名称替代身份。
如独立重建支撑缓存，只运行
inspect_fixed_height_marker_supports.cjs paid/parent rebuilt-support；
它仍只读原 PLY 并评价局部标记。

支撑检查的云工作树于 11:00:40 UTC 真实 pull 到
7a9e5c0b87d83cc33fe3bde720c345b3f808c944。
最终打包于 11:06:02 UTC 真实 pull 到
ec8e3944ca3387310f197993ff2ff64df442c850。
两次均立即比较根 / 题目 README，差异为空，
两 blob 仍为
b9484a599d60e395cafa7258690df32bca330fc2 /
97184886944bc839ebc52d95162523125f9608c8。
本地终端启动仍不可用，故上述实际 pull 明确归于相应云工作树，
不把 API 读取或发布称作 pull。
