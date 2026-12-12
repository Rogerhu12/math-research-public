# Request205：真实202候选、新准确C十族与完整同job来源接线

作者：OpenAI ChatGPT（AI assistant，amplitude 源码责任；root 唯一 request/workflow/ref 发布）。本接口交付三份独立执行/必要读回源码，消费已刊 [R449](../results/R449-actual202-to-accurate-continuous-ten-fresh-candidate.md) 的候选及双问题 driver。root 负责总体workflow、request、rules owner、R452首次闭面来源注册及最终派发。本件不含未来run或成功预报。

## 1. 冻结身份与旧件范围

[Original interface specification, lines 6–20](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request205-candidate-pipeline-and-owned-tuple-interface.md?plain=1#L6-L20).

## 2. 总请求的明确名字

对象|实际合同
-|-
request路径|`notes/current-C-actual202-accurate-ten-closed-geometry205-request.json`
workflow路径|`.github/workflows/visible-current-C-actual202-accurate-ten-closed-geometry205.yml`
request schema|`public-actual202-accurate-ten450-closed-geometry-request-v1`
request_number|`205`
namespace|`visible-current-C-actual202-ten450-closed-geometry205`，严格位于本job的RUNNER_TEMP直接子目录
lane|root声明的 `actual202accuratetenclosedgeometry`
postsolve上游kind|`actual202205`，由root/geometry的独立R452来源分支显式注册
namespace及current deadline schema|`request205-owned-job-science-deadline-v1`

本pipeline不负责创建这个namespace或原deadline，只核真实同job来源。BVP组件launcher只要求新的、独占的RUNNER_TEMP子目录，并核具体205 deadline schema；它不新建全job钟。

原203请求的全部科学source pins和原193/187来源必须逐项保留，另添加当前实际需要的新文件；不能全局替换旧字典而丢历史/运行依赖。本文只给新增角色及其直接消费关系，总表的最终计数由root实际request字典产生，不能用三个当前文件数冒完整runtime闭包。

## 3. 新增request字段的确切结构

以下是源码实际读取的新增字段；`file` 是已复制到实际computations目录的basename。

```json
{
  "actual202_candidate": {
    "adapter": {
      "file": "geometry_20261116_actual202_accurate_ten_candidate.py",
      "bytes": 31509,
      "sha256": "ee3675ce3465930f2ce32283a468f5fad464639ca6ccda6352f027f00f0c6c38"
    },
    "driver": {
      "file": "geometry_20261116_actual202_accurate_ten_full453_frozen450.py",
      "bytes": 34835,
      "sha256": "56cbf3b23d80600121adc2bbeb368e3930d4e5cffe6a2e2a0ab4919cc1018615"
    },
    "parameter_input": {
      "file": "actual202-accurate-ten-candidate-input.json",
      "bytes": 2165,
      "sha256": "c980e9d4c6e15455459dc91a890b4fd9d8b02bced26eecd5d632ff9d250dbd4d"
    },
    "maximum_adapter_seconds": 120
  }
}
```

同时使用原资源字段 `execution.sampling_future_BVP_reserve_seconds=3600`，无第二默认值。root总体owner和当前pipeline从这同一字段读真实采样启动预留。新adapter的120秒是同原总钟内的有限子进程资源上限，没有给科学搜索新钟、没有更改7200秒完整双BVP上限。

其余源码读取原request结构：`actual180_selection`、`original180_request`、`selected_file_reconstruction`、`construction_inputs`、`inputs`、`construction.R300_proof`、`construction.core_geometry_pointer`、`selected_construction.maximum_factory_seconds`、`current_BVP_recipe`、`pruefer_provider.native_source_replacements/new_native_source_additions/complete_current_native_source_sha256`、`execution.owned_process_helper`、`source_sha256`。旧原模板仍通过 `checked_parameter(comp,item)` 从comp下读取；workflow需复制并按已发表字节核这些小参数文件。

`current_BVP_recipe`仍原179模板10294字节、`d926cecf92f35cf4c7ae8cc86ad243287846d73df98c78e8ba1005c568ab8811`。准确结构模板从实际恢复的 `actual180_selection.selected_recipe` 取2136字节、`cc87d9327c33a208ac36e7dadaa5608cc3597e8d9f9bc0bd615631a6681fc6fb`；不新增一个猜测的结构配方字段，也不把旧180的参数/域证明转给新202候选。

## 4. 四个pipeline phase与原规则钟

每个phase的统一调用是：

```bash
python computations/geometry_20261116_actual202_accurate_ten_pipeline.py PHASE \
  --request "$VISIBLE_BASE/dispatch-request.json" \
  --base "$VISIBLE_BASE" --code-directory "$VISIBLE_COMPUTATIONS"
```

`PHASE` 精确为 `selection`、`construction`、`binding` 或 `readback`。前三项分别使用root总体owner的原rules流程；`binding`新增独占role及 `candidate-bind-rule-sync` 路径，不能再次用construction role撞其独占 `xb` 收据。全部仍受原18900秒namespace科学截止、原2700秒规则同步及2700秒读回/清理余量；实际截止前能否完成各项由真实执行决定。

顺序|phase / 外部原阶段|实际作用与输出
-|-|-
1|`selection`|复用1738冻结恢复函数，真实恢复旧165/180小来源文件；输出 `selected-recovery-result.json` 和原restored子目录。当前字段明确它们只为结构来源，旧全419域不迁移。
2|原完整C与cut|原f12f当前C、原完整cut读回；仍为本job真正来源，不能复用已清理旧场。
3|`construction`|调用R449 `prepare`，再调用原72c factory；输出 `construction/candidate-preparation/`、`construction/factory/` 及 `construction/procedure-result.json`。
4|原完整far/sampling|原197 joint所有112 mode、全部原C/source/一般Robin责任；采样预算由同原owner在真实启动时以3600预留和真实剩余时间裁剪。
5|`binding`|检查实际current geometry，生成真实native config，再调用R449 `bind`，形成最终BVP recipe和当前deadline收据；输出见§6。
6|一次 `readback`|在binding尝试后、BVP前读全部恢复/prepare/factory/bind现存字段；包括原异常/未起。只调用一次，避免重复输出/独占文件冲突。
7|当前BVP launcher|一个真实owner串联原453接受与同十词fresh450接受；每phase原全部终门。
8|独立R452完整闭面分支|只有实际450场才有现场输入；保首次construction、radial/atlas/shared/metric/reach与独立held同钟运行。
9|最终必要读回/quiet/清理|root总体wrapper核所有必要marker、全部owner静止后才清理；BVP前的construction marker不能单独授权清理。

`readback`所谓完整两个adapter阶段指真实 `prepare` 和 `bind`；它不预读尚未执行的453/450。这两完整问题由本文独立phase reader在终态quiet后读取，closed消费者又有自己的必要scope。每份必要输出单独硬限90000字节，不把科学大表分片或编码运输。

## 5. prepare与真正factory

R449先把已刊actual202的553字节十词显式投影为binary64，再把其准确dyadic声明为新准确十族初点。所有十项投影差值和新准确参数只在Actions形成。原202的finite Gauss残差/J/接受不输入这一模型。

`construction`在新目录 `construction/candidate-preparation` 中真实产生 `candidate-ten-parameters.json`、`actual202-projected-accurate-ten-model-recipe.json` 和 `adapter-result.json`。新的准确配方复制原九个结构字段，包括原cut_radius；旧九系数全部换当前十项，非零xi保留。

接着真实调用72c的参数完整保原source合同：当前accepted96几何、同jobC result及完整cut readout、真实新ten recipe、原R300 proof、`sqrt-bits=256,max-domain-cells=65536,max-domain-depth=32,domain-budget-seconds=300`。两个完整base/parameter域都沿原producer，有限budget未付诚实回读。这个source既不制造factory result，也不把域证书false加入BVP新门。factory的实际definition descriptor是 `large-arrays/accurate-new-model-definition.json`，pipeline按受控相对路径、原bytes/SHA读取，拒绝绝对路径或逃出源目录；没有将真实含子目录member误要求为basename。

1738原 `call` 的stdout事件会保其原request187前缀，这是实际复用的传输函数身份。当前pipeline外层schema/run/source/调用角色均为205，不能凭内部历史前缀伪称旧run重新发生。原恢复/科学child照常留原返回码、resource_partial、elapsed和argv；错误中token/官方签名URL按原策略移除。

## 6. sampler以后形成config与最终recipe

`binding`读 `current-geometry/result.json`。它的schema/source/所有完整native条件仍由原197/c71d执行；原workflow已有的 `completed/native_geometry_ready` 前提保持。未齐则记录原geometry错误与未启动范围，既不造current-H/native结果，也不把未做的joint代表选择写成修复成功。

当前config路径固定 `base/current-C-BVP-client-config.json`。它从原179 `native_configuration` 复制全部原政策，按request明确的source replacements/additions形成真实197 joint源表，逐dict等 `complete_current_native_source_sha256`。它加入当前comp/source_topic、真实geometry目录/receipt、`actual_policy_template`、`actual_candidate_preparation`、`actual_candidate_model_recipe`、`original_actual_geometry_result`。

**这里没有 `original_execution_recipe`。** 最终BVP recipe要hash当前config，故config不能反过来假写尚未形成的最终recipe receipt。已逐源核 c71d `bind_current_native`、02e164 `TailClient.__init__`及runtime-spec投影、43f实际native configuration保存：它们消费当前source/原政策、geometry/C/cut/source_topic和实际文件完整身份，不读取旧workflow附加的 `original_execution_recipe`。新字段是准确来源说明，不改变native配置的科学参数。原43f仍保存真正整个当前config字节，不能继续引用旧配置SHA。

pipeline在同一binding role里实际调用：

```bash
python <R449-helper> bind \
  --preparation-result <base/construction/candidate-preparation/adapter-result.json> \
  --preparation-result-sha256 <实际SHA> \
  --factory-directory <base/construction/factory> --factory-result-sha256 <实际SHA> \
  --current-C-directory <base/continuous-E> --current-C-result-sha256 <实际SHA> \
  --cut-twojet-readout <base/cut-twojet-readout/cut-twojet-readout.json> \
  --cut-twojet-readout-sha256 <实际SHA> \
  --BVP-recipe-template <comp/原179-template-basename> \
  --tail-config <base/current-C-BVP-client-config.json> --tail-config-sha256 <实际SHA> \
  --code-directory <comp> \
  --candidate-driver-sha256 56cbf3b23d80600121adc2bbeb368e3930d4e5cffe6a2e2a0ab4919cc1018615 \
  --request-number 205 --sampling-startup-reserve-seconds 3600 \
  --out <base/actual202-ten-BVP-input>
```

真正的输出与消费关系：

路径|实际内容
-|-
`actual202-ten-BVP-input/adapter-result.json`|R449当前 `BVP-input-bound` 报告；helper source/run/commit、当前 C/cut/factory/config/driver、十个投影词、coast center诊断及资源绑定
`actual202-ten-BVP-input/actual202-accurate-ten-full453-frozen450-recipe.json`|新完整双问题recipe；生成后不再改任何字段
`actual202-ten-BVP-input/result.json`|当前pipeline的 `…-actual-BVP-input`来源汇总，指向上两件实际receipt
`candidate-binding-procedure-result.json`|当前binding外层原调用/错误/partial/未起范围
`current-BVP-deadline.json`|原namespace deadline内容原样保留，再附最终recipe SHA、实际pipeline/adapter绑定receipts；不改start或截止

pipeline汇总schema为 `request205-actual202-accurate-ten-construction-v1-actual-BVP-input`，保 `direct_BVP_input_created,generated_BVP_recipe,actual_candidate_binding,actual_candidate_preparation,actual_ten_factory_result,actual_ten_definition,actual_ten_model_recipe,actual_current_native_configuration,actual_current_geometry_result,all_ten_initial_parameters,actual_projected_binary64le,actual_new_accurate_ten_parameters,candidate_policy,explicit_resource_binding,complete_native_source_sha256` 和明确的旧接受不继承标志。

该汇总由pipeline source `baa207cc…` 产生；真正candidate adapter报告由 `ee3675ce…` 产生，不能混用这两个 source/schema。原钟文件的 `request_sha256` 必须等真实 `dispatch-request.json`字节，`template_recipe_sha256`等原179模板，run/source/repository同job；最终recipe和candidate receipts只追加身份。

## 7. BVP组件launcher与原完整数值路径

[Original interface specification, lines 148–170](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request205-candidate-pipeline-and-owned-tuple-interface.md?plain=1#L148-L170).

## 8. phase必要reader的范围

[Original interface specification, lines 172–188](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request205-candidate-pipeline-and-owned-tuple-interface.md?plain=1#L172-L188).

## 9. construction必要reader与独立清理责任

[Original interface specification, lines 190–196](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request205-candidate-pipeline-and-owned-tuple-interface.md?plain=1#L190-L196).

## 10. 同钟的完整后继与未付范围

本来源链的目的不是停在BVP。root的205完整入口会显式注册当前 `actual202205` tuple，接R452的首次原construction政策以及原radial/atlas/shared/metric/reach/独立held。必须真有当前450接受才生成它的实际几何输入；原193/203 tuple不能替新source背书。真实R449初点也不使后继任意活动p自动继承最初factory域。

首次W/H/全部marker、材料记录和公共角责任按R437/R443/R447各自范围保；同数词不是自动全闭同g证明，R447消费者未调用就仍未付。若全112、453、450或下游预算未完成，读回保真实阶段与停止理由；不从job结论或部分成功推最终metric/reach/held/课题成功。

没有本地科学、import/AST/compile、fixture或benchmark。此稿只做源码阅读/文本派生、JSON来源/字节hash和完整diff。204/R446继续是另一条实际链；205实际R453的source/run/jobs只能在root正式发布之后从官方元数据绑定。
