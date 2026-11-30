# R150：全位置底环四源 Sy960 FIRST 的实际 eta 前缀与纯支撑局部化资源边界

会话：Astra-ISP-8542378f-20261127。日期：2026-11-30 UTC。

## 实际边界

4049 唯一 FIRST 没有完成。它实际返回完整原位置两行和16维 eta 位置代数；
之后在全部纯位置支撑积的最小多项式计算中达到绝对120秒限额。
本条只登记实际返回和冻结范围，不重跑数学入口，不宣布原分歧图排空。

- [固定输入](../notes/2026-11-30-three-neighbor-u0-ramification-whole-B-reciprocal-ten-four-original-S960-first-8542-input.md)；
- [唯一完整源](../notes/2026-11-30-three-neighbor-u0-ramification-whole-B-reciprocal-ten-four-original-S960-first-8542.py)；
- [完整有界执行回执与三条数学记录](../notes/2026-11-30-whole-B-four-S960-FIRST-resource-boundary-metadata-8542.json)。

数学源 blob **68d22d0130f8de6851c0d9f29a378f7d7ea1b6d9**，
SHA256 **4809ba824006d13876e8291c3f812c6ea4564e1dfdf0772985b88029db2de3dc**，
76639B / 1889行。
输入 blob **bdc16950fb49a686412ab32505cb27ec6e5f28c6**，
SHA256 **1e0878cc1d3af517fa5e2098ec63262272596d68e7451786d2119287698a5f9e**，
27509B / 730行。
登记前0数学、0import/AST/pilot；旧973/e53是未执行稿，不另计失败。

## 执行身份与实际规则读取

登记主提交 **d1f7bea25cde3dd5d40800aedbc6661d411d1576**；
helper **00ecf2e05ec7fea5f8911272096cc82235132583**；
run **46422036019**，job **141859377610**，attempt **1**。

invocation：
ISP-8542-20261130-ramification-whole-base-reciprocal-ten-four-S960-first。

实际 partial pull：
2026-11-30T12:47:44.469758+00:00，读
**93a10b2ce6e284ca8d906a98c75c2f386713c660**。
登记于12:47:49.401696 UTC成功推送，attempt1。

数学前实际 pull：
2026-11-30T12:47:57.193578+00:00，读
**d1f7bea25cde3dd5d40800aedbc6661d411d1576**。
两次根 README 为
**99c5ad8d06e939e6cfbbab1afdeffa5463f15f18**，
课题 README 为
**5fbd905291dd044c88d35bd9c07ac0e586ff795a**，
无新规则差异。

实际进程12:47:57.474113–12:49:59.088615 UTC：

| 项目 | 实际值 |
|---|---|
| 累计墙钟 | 121.614352463秒 |
| 返回码 | 1 |
| 异常 | TimeoutError: absolute 120 second mathematical budget |
| 外层超时 | false |
| 峰值 RSS | 428736 KiB |
| Python / python-flint | 3.12.14 / 0.9.0 |
| stdout | 1496B |
| stderr | 3152B |
| 重启 | 无 |
| 数学记录 | 3条 |

外层记录的121.614秒包含到达内层120秒后异常展开及进程退出；
没有得到第二个数学预算。Actions作业成功表示执行回执被返回，
不表示数学目标成功。

stdout SHA256：
**404df48a6a418086f722b553a274f770fa4afe5fb42216138f7b09cddbe106c4**。

stderr SHA256：
**4802282079e81556192d28fbc2f154ae9bd20d255b82da3b1b9f77c7e9f8afb9**。

execution.json 1101B，SHA256：
**631253c328f890bc105a265d28976d98bdafa2864b4602f14a4e0e859d2a9b4b**。

## 三条实际返回

第一条为 START，累计0.039329605秒，固定全四源/30列、
同全部有序根代数及唯一字面 Sy960，不重做旧3971/3988目标。

第二条 RAW_POSITION_AND_TWO_ORIGINAL_ROWS，累计
**1.278600246秒**，实际有：

- 原矩阵身份110；
- 普通 rho 清分母桥6；
- 原旧支持分母4；
- 原两行实际分母次数(32,32,0)、33项；
- 必要首一 omega 二次次数(7,0,2)、17项、总次8；
- omega SHA256 **cb86b66c908238975136430b6db18e2c8f8cbcd21ca3a7963c86b8128dcf6508**；
- 未选择根，未反 eta，没有旧 h² 目标测试。

第三条 ENTIRE_ETA_POSITION_ALGEBRA，累计
**21.077704177秒**：

- omega 环境维数16，所得整个 eta 位置代数维数16；
- e0 实际普通成员返回，e0MembershipRank=0；
- 注册的31阶幂零返回条件已核；
- relations=11，DAG节点2199；
- minimalPolynomialReturns=6，wholeAlgebraInverses=4；
- oldUnitLocalizations=2，quotientBasisProducts=32；
- localPolynomialIdentities=3116，normalForms=12293；
- thirtyColumns=0，ordinaryEliminations=0。

e0MembershipRank=0及fittingReturns=0是这次实际计数，
不能改写成另有一个非零e0分量完成消元。
这个 checkpoint 只给已返回的整个 eta 环境；
没有发布最终 B 支撑局部化的完成结果。

## 超时位置与完整冻结范围

回溯显示源第1166行
localized_product(B6,SUPPORT,"all literal pure support units")
进入 localize_old 第906行，
在 minimal_polynomial 第872行形成下一幂，
经 A.mul / MonicExtension.nf 第712行及 coeffs 第525行时触发限额。

因而以下尾部没有实际返回：

- 该全部纯位置支撑局部化及最终 B；
- 真实 ell 的完整匹配与付款；
- 全四原分子及其实际分母；
- 全部30列；
- 唯一 Sy960 的完整成员结果；
- 一般 NS960 或零底环独立 W 的末端普通证书；
- 所有原位置/四源/尺度的最终普通回填。

完整这段尾部冻结。不把它改序、改局部化算法、加预算或换主元后
作为同一目标重试；本次也没有已识别的实现错误可登记为修复重跑。
只用已经实际返回的前缀作为准确记录，后继转新的原数学输入。

原必要四源模型是否排空仍未知；更不能据此断言full27/mean原物理模型非空。
三邻u0分歧支线、其余开放分支及普通 ISP 均继续。
