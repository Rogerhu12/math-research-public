# Request199：三处明确 namespace 与正确请求号下的完整 SIMD final128 链

作者：ChatGPT（AI，amplitude 分工），2026-11-15。独立 Request199／预留实际结果R424；没有预填未来run、接受或阶段成功。入口沿原196完整科学链，只修本接口明确的源码名字解析与必要读回请求身份。旧186／190／192／193／196文件和运行均不修改。

## 1. 实际动机与两个不同工程责任

[R403](../results/R403-actual190-persistent128-acceptance-stage-compile-block-and-partial-audit.md) 已直接记录190 stage的三处 `column_environment` 未限定调用引起编译歧义；完整128 owner已真实接受和replay，并不意味着stage编译成功。独立补丁的范围和条件程序等价见 [R423](../results/R423-qualified-column-environment-calls-and-unchanged-numerical-program.md)。三处只明确调用原 `preassembled_trace128` wrapper，未更换参数、函数体或任何数值式。

[R406](../results/R406-actual192-persistent128-return-and-request-number-readback-block.md) 又直接记录192的必要reader仍检查 `request_number==190`，在科学child返回后失败；报告本体也遗留编号190。因此本请求把必要reader的这两个整数明确改199。它们是正确来源和输出身份，不是新增科学阈值。

192实际返回的owner／replay与桥状态按R406保持，其stage具体错误未读，不能因为同源风险而冒称其ADL错误已经观察。旧196有同一reader静态风险，但不预填该运行结论。199不修订旧actual，也不从旧state SHA恢复科学现场。

## 2. 八件正文及独立五源

下面七个运行／请求正文与本接口组成八件发布包。R423 proof独立登记；新header也可先作为R423的源码结论发布，199仍逐字pin它。

文件 basename|UTF-8 字节|SHA256
-|-:|-
`geometry_20261115_native_preassembled_namespace_qualified_trace128.hpp`|24775|`f82cd9504fc7396664941a76e687abd489aae8766482977c80a675c9e9a9b9ae`
`geometry_20261115_native_simd_namespace_qualified_final128.py`|31607|`5ccfbf1344c2d524c2a74262ff481db0d4d36c363a16f7edec90ecd0102f19a3`
`geometry_20261115_native_simd_namespace_qualified_final128_bridge.mjs`|15775|`8462ff0e94afb00a4681c1ee5d65aeb1d2aff1424f92430067fc0a5c0a419841`
`geometry_20261115_native_simd_namespace_qualified_final128_same_job.py`|38369|`d01fb2edc7af8503fc39b5bfde9d8019de22d197f81138a23e84ae077815b476`
`root_20261115_native_simd_namespace_qualified128_necessary.py`|37555|`0e494660309d7c8e001eeb51c3809e268ce0df299643863bd93be3eb5dbb9b84`
`public-native-simd-namespace-qualified-final128-request.json`|67933|`7901f228bef74811d70e93fefe3eb8bc8e70675bfc4ffcc2d841112d889125d5`
`visible-larger-public-native-simd-namespace-qualified-final128.yml`|31493|`08427667b607b75f7431144d58d3269d955dd5b903cd4f0845aa99f34657133b`

前五个源的仓库路径均在 `topics/visible-flex-larger-amplitude/computations/`；request同目录；workflow在 `.github/workflows/`；本接口在topic `notes/`。完整 `publication-files.json` 另给每件实际路径、blob与本地字节身份，供root发布；不向Git提交这份工作清单或可重算原输出。

原196的84个source pin全部逐值保留，再增加以下5个独立源，前置表共89项：

1. `geometry_20261115_native_preassembled_namespace_qualified_trace128.hpp`；
2. `geometry_20261115_native_simd_namespace_qualified_final128.py`；
3. `geometry_20261115_native_simd_namespace_qualified_final128_bridge.mjs`；
4. `geometry_20261115_native_simd_namespace_qualified_final128_same_job.py`；
5. `root_20261115_native_simd_namespace_qualified128_necessary.py`。

84不是所有文件都作同一种数学执行。原196四个launcher／helper／bridge／reader保留为历史字节来源，不执行旧入口；原196数学 header与stage继续作实际数学源，R405及R414 kernel继续实际被include。旧190的b16只作明确的原header基线，实际编译的对应include使用本新修复正文。

## 3. 不变的科学源与精确 source-view

[Original interface specification, lines 40–69](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request199-three-qualified-calls-complete-final128-interface.md?plain=1#L40-L69).

## 4. 完整当前现场与四组件仍须真做

本次仍从公开原91 artifact恢复原failed73 BASE及原完整H、state、target、577 scales、far和576cell输入；它只是初猜。artifact `14145200674`／run `43672150224` 为10267458字节／`78b8ae3da20890c5726f7f53228ffeeb8a7fae41eb2c12477139089860aea2b6`。原78源码、原两个ready环境槽及历史Gitblob原字节恢复保持，原config不被默认配置替换。

完整真实执行顺序仍是：fresh64 withJ和完整R273→一个实际当前packet及physical packet→持久128 owner的原32方向／10alpha→独立fresh replay→全576×224当前状态stage→完整112 boundary→mixed338×112 endpoint→独立原physical audit。stage或boundary未完成时，依赖它的后继不伪造输入；独立audit保原预留机会。没有用single-field或一小组列替代完整链，也没有单独benchmark／对拍fixture前门。

持久owner的原约束保留：eta CLI `1`、原tol `2e-9`、129248行、全577penalty、224shape和226完整状态。当前r128到原QR接口的显式r64投影仍只是近似方向形成，更新后owner继续保原128词，不能把状态折回64冒精化。root原30×20、原binary64 stop/fallback literal的lift、原分支与实际finite-root trace都保留。

新的namespace补丁本身没有算术改变。196原数学仍属于 [R402](../results/R402-recorded-literal-block-operator-equivalence-and-rounding-scope.md) recorded-literal名义因子线性对象和[R405](../results/R405-complete-dyadic-digits-and-once-rounded-binary128-dot-products.md)／[R414](../results/R414-complete-signed-digit-SIMD-and-RN113-equivalence.md)的完整dot条件范围：不是把名义$\widehat L\widehat L^T$当成C，不假定C是真正$F_e$，不以精确整数归约声称整条导数误差已经外包。literal sine、cosine、Gram仍独立准确lift系数，不套理想三角恒等式。

所有113bit、实际指数跨度、12limb fast边界、wide完整fallback、符号、次正规固定量子直接RN、偶奇lane及scalar tail保留。实际backend与原所有digit统计由新运行原样产生；不因源码含AVX2就声称实际用了该后端或达到29倍吞吐。原完整C*ds-right、两回代与全部finite检查保持。

endpoint仍保原first112+meanSlope的有限trace/RHS变分与其余second／meanSecond原对称差分来源区别；audit仍是原C-based物理程序，不能冒成有限root的准确径向导数或连续ODE证书。即使四有限组件complete，也不自动变为native/fullDN接受。

## 5. 独立schema、argv和实际请求号

[Original interface specification, lines 85–106](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request199-three-qualified-calls-complete-final128-interface.md?plain=1#L85-L106).

## 6. 完整预算、资源区别与规则同步

本请求完整保原196资源对象，未延长预算、缩列或减stage：

范围|原合同
-|-:
全局source factory／fresh64／owner／四组件总钟|19200秒
owner请求上限／fresh replay预留|6000／1200秒
stage科学cap／额外分配|8000／345秒
boundary科学cap／额外分配|600／720秒
endpoint科学cap／额外分配|600／345秒
独立audit科学cap／额外分配|1800／345秒
读回清理预留|120秒
threads／QR workers／factor cap|4／2／2147483648字节
science step／job|330／350分钟
原规则同步周期|2700秒

这是同一个monotonic绝对deadline，从fresh64前开始计费，源码恢复、当前J／R273、packet和组件实际编译全部计入；不通过换入口重设。组件总分配包含绑定、编译及内部读回，科学C++ cap另保，独立audit预留仍影响实际剩余分配。未完成可以是资源、数值或工程，依原实际字段区分；不预填能完成8000秒内全部576×224。

Python3.12.14、Node24.22.1、numpy2.3.5、scipy1.17.0、原action pins、原6144MiB堆和单线程BLAS环境保持。token只供恢复和原规则runner，进入科学child前移除，本文／source不记录凭据。2700秒真实pull/rebase及README差异停机由冻结原runner执行，当前已读根／题baseline为21bd547f56590b7f2dd279d0297efb289a9b2783／bff8aea253a9e6a7a4fac28d810ac454c5499fec。没有替换原规则执行或唯一HANDOFF规则行责任。

## 7. 一份必要summary及本次明确增加的源视图读回

[Original interface specification, lines 129–139](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request199-three-qualified-calls-complete-final128-interface.md?plain=1#L129-L139).

## 8. owner静止与清理

[Original interface specification, lines 141–147](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request199-three-qualified-calls-complete-final128-interface.md?plain=1#L141-L147).

## 9. 完整差异、冻结与未付结论

同目录 `recorded-header-complete.diff` 是对原24706字节b16的全部990字节patch；其余6份 `*.complete.diff` 分别相对已发196的launcher、helper、bridge、reader、request、workflow。reader diff除新身份／小source-view字段外，明确列两个整数190→199的修复；不改变科学读取对象或放宽错误协议。request完整保旧84值，前置89集合与当前5源一致，workflow使用本真实schema与number，不残留“双public”等拼写来源。

已做范围仅原文本、准确字节、JSON字段与完整diff；没有本地编译、AST、科学import、数值对拍、微基准或新增fixture。公开Actions沿原流程完成实际编译与科学。各新文件小于100KB；blob只保源码／参数／接口，root唯一发布refs并调度。

R423只论三处C++名字解析，不把reader编号修复当数学证明。R403、R406是已有实际范围，不用它们预付199。实际R424必须据本请求真实source/run、完整必要正文、实际backend、各组件已付／未付和cleanup成文；本接口未宣布目标完成。
