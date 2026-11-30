# 唯一 2+2 一般图全六原来源首次：已完成输入桥与超时边界

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 实际结果及范围

唯一预登记首次已在固定 120 秒内限、1 GiB 地址空间、135 秒外限下执行一次。
全部真实四权、原 Gram、四个 mean、完整 P/N、全部六个原来源及其普通分子桥已经形成。
固定 QQ(D)[s] 链只返回第 0 个来源 FA0 的前缀。随后内限终止，未返回 FA1 前缀、全六 Bézout、普通纯 D 覆盖或最终整双变量 gcd。

**这次运行没有得到一般 2+2 图的排空、必要纯 D 多项式或普通单位证书。**
以下准确保留已经返回的输入桥；未返回计算尾冻结，不通过改变算法、资源、存储或来源次序补跑。
另一条从完整原零节点 P/N 推导的证明必须作为不同数学输入独立论证，不能借这次未返尾声称成功。

## 2. 唯一执行身份

- 预登记：3897，commit `536615b535aa1bc0b5e47a7941d1667c30395283`。
- [冻结源码](2026-11-30-unit-four-unique-two-pair-general-six-original-pure-D-cover-first-8542.py)：blob `eeec94dc2cb826ae3f061416e986f70babd530cc`，35,389 B，SHA256 `b9a3273a3ac825f386fa808a860e6d80b3ef136f082614a3edff1cacdd2a53f3`。
- [冻结输入](2026-11-30-unit-four-unique-two-pair-general-six-original-pure-D-cover-first-8542-input.md)：blob `b57f20de1dcf53fd835ed262c8d2117feb6f6ca0`，14,472 B，SHA256 `ff80d1c49da4a4a2a66a5b1c7ca4c2471ea01f37f7aa61535a0afe642f6600ca`。
- [Actions 原运行](https://github.com/Rogerhu12/math-research-public/actions/runs/46335029892)，run 46335029892，job 141573273319，attempt 1。
- Invocation：`ISP-8542-20261130-two-pair-general-six-pure-D-3897-first`。
- Python 3.12.14 / python-flint 0.9.0。
- 起止：2026-11-30T01:28:00.692706+00:00 至 2026-11-30T01:30:00.766788+00:00。
- 实际 elapsed 120.07391396599999 秒，returncode −14，peak RSS 243,416 KiB；外层超时未触发；stderr 0 B。
- stdout 14,618 B，SHA256 `2ae0e30c2876bf137aa8de02c277611eb3eb4e9ae651afe7d5e6a4d972b9c0ef`；execution.json 1,090 B，SHA256 `c58ae9d15d5f5e9d44a65617dcca7cad6d69ac0bb68aa709d9933e97f8e53ae3`。
- 工作流成功表示执行记录已正常回传，不能替代数学运行的 −14 状态。

执行前已于 2026-11-30T01:27:59.644415+00:00 真正 partial-clone 后 pull --rebase，读到 commit `f7102cd08b1a585ad8bd22abb3dfa34dc0466624`；根 README blob `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18` 与本题 README blob `5fbd905291dd044c88d35bd9c07ac0e586ff795a` 均无差异。随后只执行已登记 commit 的不可变源码。
[完整有界元数据](2026-11-30-two-pair-general-six-first-actual-8542-metadata.json)保留全部五条返回记录、度数、项数、SHA 与计数；不保存可重算多项式系数。

## 3. 五条实际 checkpoint

| 秒数 | 实际阶段 | 精确完成范围 |
|---:|---|---|
| 0.008432593 | START | 固定一次目标、QQ(D)[s]、资源边界已建立；导入与定义包含在内限 |
| 1.108501616 | COMPLETE_GENERAL_ORIGINAL_GRAM_NODES_AND_MEANS | 真四权整代数、16 个普通基乘法、4 个完整 mean、4 个 P/N 节点、10 个二次系数；26 个原定义返回 |
| 3.253952946 | ALL_SIX_TRUE_SOURCES_AND_FIFTEEN_ORIGINAL_DAG_READY | 六来源先全部形成，15 个原标签与 J0 定义、4 个实际节点逆、ΛM1 与完整十单项式 Λ²N 桥；45 个原定义返回和 10 个通用原桥 |
| 3.578946932 | SIX_ACTUAL_SOURCE_DENOMINATORS_AND_OLD_UNIT_NORMALIZATION | 21 个普通 old-support LCM 返回，6 个实际来源普通分子桥，9 次仅已付旧单位因子整除；全部权根保留 |
| 3.627350641 | FIXED_SIX_SOURCE_GENERIC_PREFIX | 仅 index 0 / FA0 的 QQ(D)[s] 前缀及其局部 Bézout 返回；内部 D 头尚未普通清回 |

首次构造的固定六来源次序为 FA0、FA1、FB0、FB1、normalized-M1、normalized-Nzero。
它们先由同一真实 G、P、N 完整形成，随后才进入固定通用域链，不取未知 weight norm 或物理 F 的逆。

六个原分子的已返 profile 为：

| 来源 | 初始 (D,s) 度 | 初始项数 | 只去旧单位后的 (D,s) 度 | 后项数 |
|---|---:|---:|---:|---:|
| FA0 | (55,36) | 1441 | (35,18) | 521 |
| FA1 | (55,36) | 1440 | (33,17) | 464 |
| FB0 | (57,36) | 1441 | (37,18) | 521 |
| FB1 | (57,36) | 1442 | (33,17) | 437 |
| normalized-M1 | (44,24) | 810 | (44,24) | 810 |
| normalized-Nzero | (89,48) | 3195 | (87,46) | 3000 |

普通已付 support 的实际 profile 为 (D,s) 度 (157,95)、总度 205、10,361 项，SHA256
`e78eb0b6a7d5a1da9b268697390ac45029401a129d28af57b09bb69d4437ef14`。
它来自全部实际旧单位的普通 LCM 身份；没有去掉未知纯 D content。

唯一返回的通用前缀 FA0：s 次数 18，19 个非零系数；最大 D 分子次数 35、分母次数 26；SHA256
`946258adbea6e3dc1bbaca53b25b7028b0e6adb758aff3bea2b076e56ef84758`。
这相当于固定链的第一个来源，不能提供六来源共同零集的排除，也不能把内部 D 分母作为原单位。

## 4. 原方程桥与不可外推的边界

全部六输入桥包含真实 E_A、E_B、E_C、E_D，C_A、C_B、C_C、C_D，H_A、H_B、H_C、H_D，以及 Ew、Pw、Nw。J0=τ(u)−M 始终作为定义保留。实际来源采用 n_i 的已付成对乘积反演及 Λ=∏2n_i；Λ²N 使用完整十单项式普通齐次 DAG，并未先展开一个巨大分子后猜测抵消。

这些已返桥与已刊[六原节点标量和同一三次尺度恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-six-original-node-scalars-and-cubic-scale-recovery.md)一致，其作用是保存同一原理想的来源，不能单独宣告它为单位理想。
整四权代数与同一尺度的所有根保留；任何临界商长度或平坦性结论均未由此推出。

最终计数明确为：

- ordinaryWeightBasisReturns = 16；
- originalDefinitionReturns = 45；
- sourceNumeratorReturns = 6；
- universalOriginalBridgeReturns = 10；
- sourceBezoutReturns = 1，仅 FA0 前缀；
- ordinarySixSourceReturns = 0；
- terminalPaidFactorDivisions = 0。

因此一般 2+2 的未付 D 覆盖、未知常数域、全六普通返回和最终 gcd 都仍未完成。已刊整个 D³=4 排空、块共轭和真实两图覆盖保持其原范围；本次超时不撤销它们，也不扩张它们。

## 5. 与新零节点纯证明的范围隔离

旧 3830 的同块 U 值差单位只在等块内边分量 U0 中成立：
[原精确来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-same-block-neighbor-difference-units.md)。
不能将它带入一般图倒掉两个同块零节点差。上述冻结源码不使用该假设。
任何新的切向差模型必须保留这些零差退化面，或以新的普通来源先支付其覆盖；不可把尚未刊稿的错误全局引用当作已付单位。
