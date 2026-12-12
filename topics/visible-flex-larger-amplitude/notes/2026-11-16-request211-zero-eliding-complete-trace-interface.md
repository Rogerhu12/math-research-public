# Request211：原完整 R273/full112 链接入 R474 零系数线性作用与真实私有导入补全

作者：ChatGPT（AI，amplitude）；2026-11-16。

可信度：**已证明（限 R473/R474 所列条件及本接口的来源、文本组合与控制流命题）；本次 request211 尚未执行。** 本文不报告新 native 接受、完整J、性能或数学完成。只有公开 Actions 可导入并运行科学代码；本地工作仅为源文、JSON、字节身份与差异处理，没有项目导入、AST、编译、fixture、测试或科学算术。

## 1. 具体变更与真实动机

本请求以已发表 request210 的 `b418c6e6e5428be5774917210878c41b4245fdf0` 为固定差异基线，保留原六参数、lambda、完整112物理/尾模式、226态双mean、224变分列、原32×10 native试步、全部原full-DN/FD/audit责任、资源和清理算法。唯一新增的科学运算省略是已刊 R474：实际完整局部矩阵 A 和线性作用会读取的 T 前 K² 项均有限时，保原 j 顺序，仅跳过实际 `A[i*K+j]===0` 的整项；条件不满足时原完整 i/j/k 循环照常执行。它没有新的拒收或有限输出门。

此外修复 [R472](../results/R472-actual210-private-import-closure-failure-before-native.md) 已定位的真实启动缺口。Actual210 的来源生成、声明154项绑定与原输入恢复完成，科学子进程随后因原 `physical_test_response` 导入 `lifted_modes_response` 时缺文件而返回1。R472实际run为43807229341、compute133100660526、report133100882919；科学耗时原词 `1.0332460349999906` 秒，native ready/H/J/FD和试探均未开始，必要摘要已读完且raw已清理。本请求从原输入重生；不恢复被删除的210现场，也不把未来结果回填210。

这里同时保留两个独立边界：修复导入不证明R474快路径将被调用；R474条件代数不证明整个求解必能在原钟内完成。生成或绑定若失败，仍是来源/工程错误；原数学拒绝和资源partial分别按原状态返回。

## 2. 发布件、基线和来源集合

[Original interface specification, lines 16–49](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request211-zero-eliding-complete-trace-interface.md?plain=1#L16-L49).

## 3. R472缺失模块的真实递归来源与目录责任

补入原 `geometry_20261114_lifted_modes_response.py`：6817B / `c216d2a857670fc859c5edb567d10336482d617c984e2ad00793d271104fd5f7`，原Git blob `1bdb6b9a937cf90d965ede34652e5cd329c68d85`，从固定b418公开tree读取。原数学正文、import语句和 `HERE=Path(__file__).resolve().parent` 不改。

当前实际路径是新full112的 `runtime()` → 原 `geometry_20261114_physical_test_response.py` → 原 `from geometry_20261114_lifted_modes_response import binding`。原response.binding读取本文件、profile、full_dn_response和full_dn_augmented的实际SHA；现在这些文件都在同一已绑定私有computations。新full112仅增加该原文件的PINS条目，closure记录仍按原循环形成。

已逐文本追随该文件三条直接import和两条函数内延迟import；下表五件都已在原210的143公共集合中，未重复新增或改字节：

原依赖|原SHA256
-|-
`geometry_20261114_lifted_modes_prepare.py`|`9a1ae018d71e38ff901c4b9156b23502a4efde44f812c1ff4e03323878b659db`
`geometry_20261114_lifted_modes_profile.py`|`13cd479d91590a6ce7a82e6461d6cd2c1561d7303264680621e9cbe438b7cee5`
`geometry_20261114_full_dn_augmented.py`|`f76b9c37b8549bc670ad5fe95ccc2da6c1da1a967256f21d23eba4973495d87e`
`geometry_20261114_r225_free_core_bvp.py`|`a1e5486a3b5bfa4e8a52923335e7d7cb507f372c399cf6aaa72bde58fa1f8b08`
`geometry_20261114_full_dn_response.py`|`38d21971b3b0d462f8cf1b8f0a1cd174a28db3dcba450e89d0d0baecc5e26e74`

更下层实际加载也保真实同目录关系：

1. `lifted_modes_prepare` 导入full_dn_solve/augmented/prefix_controls/profile；`lifted_modes_profile` 导入prefix_controls_profile和full_scalar_profile。
2. full_dn_solve的projected_core、full_dn_response等链到R225/free_core。R225 `module(name,file)`、high_core/fixed_profile/outward_probe的 `spec_from_file_location` 都以自身真实 `P/HERE` 拼接原相邻文件；这些实际文件原本已在公共表中，仍复制到同一个私有目录。
3. full_scalar_profile的provider加载，以及provider→flatturn→neck_excursion→angle_plateau→direct_tail→root_profile_scan、strong_angle_boost和controlled_profile的明确动态路径，均保原文件名、字节和同目录。它们没有被改为从未绑定的公开目录兜底导入。
4. 当前full112的实际客户端来自显式新 `--tail-client` 路径，`load_client` 消费真实新文件；当前R273 QR加载新SYSTEM，调用旧 `NativeDampedChainQR` 类和原dyadic kernel，不调用旧QR命令行main。
5. 新protocol基线已明确 `REPO=Path(os.environ['GITHUB_WORKSPACE']).resolve()`。它不会把私有runtime目录的上级冒作Git仓库。原 `prepare_public_source` 在workflow中只以真实 `Path.cwd()` 调用其恢复函数；不调用旧public_resume.main及其旧默认repo推导。原78件来源依原manifest从真实公开Git恢复，`VISIBLE_FLEX_SOURCE_ROOT/TOPIC` 和source-origin按实际目录传给原worker。

源文检查读取156份可达文件，既包含实际import，也包含字面来源/历史pin；计数本身不是动态执行证明。另33个缺表字面文件来自旧rawcell/seed/probe入口或旧closed/readout main等未执行分支，未把它们列作本次已执行文件。原inlet_normal_form的 `delegated_readout/delegated_closed` 两函数也不在本次full112路径调用；不把其历史CLI依赖冒成本次closed-surface执行。本次明确没有closed-surface流程。

这是一份按所选真实入口及已读动态加载器收束的来源说明，不是声称任意未来参数或任意旧main都可由168项运行。Actions仍执行原语法步骤和真正科学入口；没有新增本地试跑或一套“通过导入测试才能研究”的门。

## 4. 源视图的真实生成协议

实际generator从公开 `GITHUB_WORKSPACE/topics/visible-flex-larger-amplitude/computations` 启动。CLI为：

```bash
python "$VISIBLE_PUBLIC_COMPUTATIONS/root_20261116_zero_eliding_contracted_source_views.py" \
  --request "$VISIBLE_PUBLIC_COMPUTATIONS/public-six-control-zero-eliding-contracted-trace-r273-request.json" \
  --expected-request-sha256 5985662c19540f55c9bf1d2137ebc568db9d70bd026ffddd4bc89f0d0112a4ed \
  --public-computations "$VISIBLE_PUBLIC_COMPUTATIONS" \
  --out "$RUNNER_TEMP/visible-original64-zero-eliding-contracted-trace211/runtime-source-views/computations"
```

固定namespace为 `visible-original64-zero-eliding-contracted-trace211`。生成器先核公开request、自身、原208/210 request及原210plan，再核本次plan。它逐件核147公共源原SHA并以 `xb` 复制；每个视图独立从公开208base开始，按应用顺序核每条 `before` 的准确出现次数、执行字面替换，再核生成全文bytes/SHA并以新名字 `xb` 写出。不会覆写公开源或旧临时名称，也不通过Python导入来生成源。

原49条字面patch和原11个view对象逐字段不变，位于新plan的历史部分。新10个view继承对应原208→210应用，再追加211来源名、身份、R474统计或当前reader差异；原flow不再生成新视图，因为R474独立flow已公开。实际plan是完整文本参数，不是科学数据压缩或拆包。

成功后一次写 `runtime-source-views/source-views.json`，schema为 `request211-actual-private-source-views-v1`，包含实际run/attempt/source、公私目录、公开和私有request/recipe/plan字节身份、147复制件、21生成件及完整manifest身份。随后只在 `GITHUB_ENV` 交接实际 `VISIBLE_COMPUTATIONS` 和 `VISIBLE_RUNTIME_SOURCE_VIEW_RECEIPT`。公开 `GITHUB_WORKSPACE` 保持不变。

当前runner和reader都调用私有generator的 `bound_source_view_receipt`，核实际 `__file__` 所在目录、私有request、同job回执和168项全文SHA；历史210的11视图必须真按旧计划重生且不能是当前execution/scientific/scalar/native入口。既不执行旧210generator来假装旧run，也不从旧运行hash恢复任何tape/state。

未完成生成时无完整回执，workflow不会伪造科学成功。原cleanup明确记录generation outcome，未成功则不主动删除不明现场。源文生成与身份检查只是执行代码来源责任，没有增加原数学接受门。

### 4.1 当前十份真实临时视图

当前输出文件|bytes|全文SHA256
-|-:|-
`geometry_20261116_original64_zero_eliding_contracted_finite_trace_loader.mjs`|11829|`9ca91d9f3efac6d944d81545b6ad89f1b33eb07a942598e35065319782243d13`
`exact_20261116_original64_zero_eliding_contracted_finite_trace_tail_base.py`|20305|`b5595fde2d1dd61b996aa9a39ae40451e85db27f7effcb3981f016ff5123de24`
`geometry_20261116_zero_eliding_contracted_trace_r273_tail_client_hook.mjs`|55084|`251774b5ee729622cd47f69844697f0059e75022653ce7cbd50f1ef042ccc010`
`exact_20261116_zero_eliding_contracted_trace_r273_current576_system.py`|29341|`eeb889b4db25d6eab3f431177098a2ddc236718c2cdfe277ea47eb4a92e82482`
`exact_20261116_zero_eliding_contracted_trace_r273_current576_chain_qr.py`|22086|`6602f2713ffc871467259476de8f0ef48f9c0cd4ad2ae43415ec8708f3bc7f40`
`geometry_20261116_zero_eliding_contracted_trace_r273_tail_client.py`|20973|`871451052bf60d7471f64aec53314c11bc262aad597763885130ab578a7ab1d5`
`geometry_20261116_zero_eliding_contracted_trace_r273_height_path.py`|23984|`3abb453d31306ea3a2d128a8f2cd03255cab51f40c501db218d971fe66b0c315`
`geometry_20261116_six_control_zero_eliding_contracted_trace_r273_full112.py`|50842|`ef7c20b204df3acf42c326fea4012900c47eca76034b8d090dedf618629a3a91`
`root_20261116_six_control_zero_eliding_contracted_trace_r273_run.py`|14992|`d9bde91cf8b369ce377a837038ab8ee9ae3d8fc201397479433e5ab8cb3e82c7`
`root_20261116_six_control_zero_eliding_contracted_trace_r273_scalar_readout.py`|48927|`6131ffcb23042cc8be445ccdc46c983fed74205c560f2a18b18a193a8a07fe76`

### 4.2 原210十一份历史临时视图

以下字节在新job内重新生成，仅保留历史闭包，不从Git读取这些文件，也不当当前入口：

历史输出文件|bytes|原全文SHA256
-|-:|-
`geometry_20261116_original64_zero_flux_contracted_finite_trace_flow.mjs`|9463|`800a1a5f3bed422ecb343284416cc143b8932c498d4e6f5dae788f65087fa1c2`
`geometry_20261116_original64_zero_flux_contracted_finite_trace_loader.mjs`|11289|`fccf2c7c528a377300bba85dad976ae407ed4f0ec141ce1066ce52541ab92f61`
`exact_20261116_original64_zero_flux_contracted_finite_trace_tail_base.py`|20250|`b58896d529b979910d5bcb8955bd2ff8629c0bf3c387476e7b1df314e8311530`
`geometry_20261116_zero_flux_contracted_trace_r273_tail_client_hook.mjs`|54780|`d02da6b8d7bbb4a6ce1a30d3ed55559401e75a312d811258ed671b339de19971`
`exact_20261116_zero_flux_contracted_trace_r273_current576_system.py`|29325|`4197aa0ac5f29a947f753380489797efe2ef8c9c1d5375ca39e80deb1cd90180`
`exact_20261116_zero_flux_contracted_trace_r273_current576_chain_qr.py`|22065|`099a0d2919cb3d3569d827e6d8fa90461d7b67c9fa31a7ead189d9b0476f7dcd`
`geometry_20261116_zero_flux_contracted_trace_r273_tail_client.py`|20837|`2936e1bb32043c9cd7a5487ff4767c5d25cf6ab0d96f3054a0f8bd5911329104`
`geometry_20261116_zero_flux_contracted_trace_r273_height_path.py`|23989|`6f2a0d42921a92689d62b58766152175d91b8fed8850959942d4255b07c6e4ea`
`geometry_20261116_six_control_zero_flux_contracted_trace_r273_full112.py`|50182|`79d174b34c8bd3574db189c727c0fba633f82bca85d09c1b000ee8d56c870dcf`
`root_20261116_six_control_zero_flux_contracted_trace_r273_run.py`|14904|`6cbb2404a314061916d9e6e68ebee77a2bdb1379b86a869b161998bdb13e14dd`
`root_20261116_six_control_zero_flux_contracted_trace_r273_scalar_readout.py`|45743|`a13fe1105958d7439c609b4d8cf229c0c5c29ac79224c206235a3ebab1e801a6`

## 5. 实际科学入口和变更范围

当前JS工厂是 `createOriginal64ZeroElidingFiniteTraceVariationalEngine`；实际backend为 `original64-noJ-primal-zero-flux-zero-eliding-finite-root-variation-v1`。新loader真实import公开R474flow，记录linear helper、flow、R471variation、flux helper、R466helper身份；新protocol、hook、client、full112均绑定这些实际来源，不能仅在标签中声称使用R474。

原 `finiteRootDirection`、实际noJ基点和有限root成功/失败trace、原dense局部矩阵形成、原RK组合、端点、cusp/port、所有112物理模式、224列和226行双mean仍由同一旧正文承担。R471只在其真实资格成立时省非线性dFlux循环，资格不符仍原循环；R474只在实际A和被使用T均有限时省零系数项，资格不符仍原完整线性作用。两者都不捕获资源异常后重试，不重开预算。

对合格R474调用，$dT_{ik}$ 仍从全新Float64Array的正零开始，非零系数的乘法和加法及j顺序逐项保留。R473/R474已证明：在原有限输入/RN等前提下，省去的项为有符号零；原有限累加器不会形成负零，有限输出字词保留；若原保留乘加先产生Inf/NaN，则仅声称对应非有限类别与首个坏j范围，不声称NaN载荷字节。这里不重复把有条件算术结论扩成whole-run逐词、准确IEEE导数或性能保证。

R466仍是实际记录系数的名义变分收缩，不把原Gram等于名义因子乘积，不把浮点求和重结合冒作195逐词同。它的原显式数值fallback、全部225 Gram槽、literal sqrt2、全部原根/分支责任保留。R471与R474分别只缩窄已经形成的局部计算，未将其前提当原native必须通过的新条件。

## 6. 参数、完整工作和资源

本次仍独立重生actual119第三批的原六参数：

```json
[0.41654476801167684,0.23884336093393582,0.5270922473095916,-0.13437878055563054,-0.005765450212224129,0.4141025261683763]
```

顺序为p1/p2/p3/theta1/theta2/theta3，前3活动、后3固定；lambda仍0.001；fresh-circle-low-three-linear仅是初猜，不是native anchor。原四输入、两frozen几何输入与78源码逐字恢复。原M96 accepted输入的已有用途不变，但不引入210被清理的状态、H、J或root tape。

原合同|本次值/范围
-|-
field/tail模式、角数|112 / 2048
当前native状态/变分|226态，224列，两mean
native迭代/每方向试探|32 / 10
native容差|原2e−9
外full-DN|原8轮、每轮17inner trials
完整RMS/BC门|原1e−6 / 1e−11
boundary FD|原5e−5，原全部方向/步长/Richardson责任
max_nodes / jac_workers|1200 / 2
material/physical angles|4096 / 4096
Node heap|6144 MiB输入
R273|eta字面`1`，2 exact workers，最大factor bytes2147483648
原R273行/节点块|129248行，577节点penalty块，全部224形状维
科学总钟|18000秒；原剩余钟裁剪，不因fallback/新批重新开始
science step / job|330 / 350分钟
规则同步|原2700秒周期及真实README变化停止逻辑
必要传输|一份ASCII正文≤90000B；超限返回70，非数学拒绝

原H(s)路径含真实零请求、首正增量1/64、接受后倍增至最多1/4、最多64bootstrap请求及实际endpoint withJ。首个已确认正H原数学拒绝停止，不重复减半来掩盖；资源partial独立。endpoint仍必须付完整338×112返回、边界FD、full-DN与原物理audit。本请求不减少这些工作，也不以单局部计数替代完整J。

新增readback统计需要实际调用发生才有值；未知/未记录不补0为“执行过”。本次没有声称预期倍数或完成时间。

## 7. 必要读回、九计数和未完成位置

[Original interface specification, lines 177–193](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request211-zero-eliding-complete-trace-interface.md?plain=1#L177-L193).

## 8. 原进程归属、绝对钟和清理

[Original interface specification, lines 195–203](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request211-zero-eliding-complete-trace-interface.md?plain=1#L195-L203).

## 9. 完整差异、交付与实际边界

[Original interface specification, lines 205–219](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request211-zero-eliding-complete-trace-interface.md?plain=1#L205-L219).

