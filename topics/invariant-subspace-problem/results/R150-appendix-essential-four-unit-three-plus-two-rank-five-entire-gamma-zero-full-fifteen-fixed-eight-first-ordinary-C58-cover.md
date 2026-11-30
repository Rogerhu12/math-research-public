# R150：整 Gamma0 的全十五原值、固定八源 FIRST 与普通 C58 必要覆盖

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

本篇记录4031唯一实际 FIRST 的完整返回。结论是整个原 Gamma=0 面的 **58次纯x必要普通覆盖**。它保所有未知零纤维及重数，**没有关闭整个Gamma0、一般3+2或普通ISP**。

## 1. 原范围、已经发布的输入与唯一调用

采用[4029整Gamma0两参数原恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-delta-zero-entire-gamma-zero-two-parameter-original-recovery.md)，实际主提交4c89e0593749f83afe30463cf4b2e4497cf1b7eb。原p、A、c及旧规范单位已付；4016整t0的普通排除使t为原单位，真实Delta*t关系给Delta属于原理想。Gamma0中的x、3x−1、R2和6x−5都有4029所列的原单位来源，不能把这些单头迁至一般Gamma非零图。

- [唯一 FIRST 源](../notes/R150-unit32-entire-gamma-zero-full15-fixed8-QQxK-ordinary-first.py)：blob 1ec2effdff563ae4b38207f34b6932251bf58d53；29516 bytes / 854拆行；SHA256 826fcb6c3433b4f5e58e6a5b5708d1e252e30545682a556c1a56511b0e2bdffb。
- [完整数学输入](../notes/R150-unit32-entire-gamma-zero-full15-fixed8-QQxK-ordinary-first-input.md)：blob 091e2cbe69d1f76c83d2d6315b7ae51d57a9edb5；15523 bytes / 463拆行；SHA256 28458772b49291db554af830fd24700c5f192c16ab3b21d5eb3bee009526dbda。
- [事前登记](../notes/2026-11-30-unit32-entire-gamma-zero-fixed8-FIRST-registration-8542.md)：4031实际主提交25f440608c510983d26a988019978669a2546a25。根全文读全部新增源码与输入，并逐字符确认旧Rat和完整Loc/物理块；无pilot、import、AST或数学预运行。
- [完整十四个数学记录和执行回执](../notes/2026-11-30-unit32-entire-gamma-zero-fixed8-FIRST-metadata-8542.json)：不可变blob 0f5078247000a032506e26c9cc1ea5c6f3e3e0e1。
- 唯一调用名：ISP-8542-20261130-unit32-entire-gamma-zero-fixed8-4031-first。
- 实际run46407488773 / job141809498242 / attempt1。

预算120秒 / 1 GiB address space，外135秒，Python3.12.14 / python-flint0.9.0。源码START后的导入、定义、完整物理形成、扫描和普通回返全部计同一个预算。

执行前的真实pull发生于2026-11-30 11:14:55.588617 UTC，读到25f440608c510983d26a988019978669a2546a25；两README仍为根99c5ad8d06e939e6cfbbab1afdeffa5463f15f18与本题5fbd905291dd044c88d35bd9c07ac0e586ff795a，无规则差异。

实际运行2026-11-30 11:14:55.755400—11:14:56.020355 UTC，耗时0.264770063秒，exit0，峰值RSS35032 KiB。stdout66617 bytes，SHA256 adbf70dca1f9e68fec439a63d5d16ed29e2bae0c7f3216b964c7cfb80f3d5a60；stderr0 bytes。execution.json1091 bytes，SHA256 81a88a2ee143392ed162c26d8b7774a37d25cdb8339bf9244db9fe51dcb97b97。

全部14个数学记录完整返回，没有本次资源失败或未返回目标。外包装的通用unreturnedWorkFrozen字段不是失败判定。

## 2. 完整十五原值先形成

使用同一真实系数环
\[
R_\Gamma=\mathbb Q[x,1/(xc(3x-1)R_2(6x-5))][K],
\qquad
R_\Gamma[t]/(t^2-V_\Gamma).
\]
完整物理代数是epsilon^3与delta^2的直积。原五行、真实Frobenius算子、全部P/N及五个mean坐标都先实际形成；N2保真正的T1平方及全部回项。

固定十五项顺序为
\[
[P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},E_0,E_1,E_2,E_B,E_{B,1}].
\]
十五个t奇系数全部实际返回0，恢复零索引
\[
[0,1,2,5,6,10,11]
\]
也全部实际返回0。

八个剩余来源写成实际规范分数
\[
R_i={n_i(x,K)\over d_i(x)}.
\]
每个真实DEN都通过五个已付x因子的gcd及精确除法返回，未把QQ(x)当成可随意丢失x纤维的基域。

| 原索引/来源 | NUM双次数(x,K) | NUM项数 | 实际DEN次数 | DEN项数 |
|---|---:|---:|---:|---:|
| 3 / PB | (17,3) | 60 | 14 | 13 |
| 4 / PB1 | (17,4) | 72 | 12 | 12 |
| 7 / N2 | (13,3) | 48 | 8 | 9 |
| 8 / NB | (18,4) | 76 | 14 | 13 |
| 9 / NB1 | (19,4) | 81 | 13 | 13 |
| 12 / E2 | (14,3) | 51 | 10 | 10 |
| 13 / EB | (13,3) | 44 | 10 | 9 |
| 14 / EB1 | (15,3) | 52 | 10 | 10 |

其余七个来源的实际NUM为0、DEN为1。所有15个标签一直保留。

实际VΓ分子双次数(6,1)、13项，SHA256 62aa409a36a8254933899cc7e81ffbdd7dbae1efe2e64ca383e184517c20d590；分母次数5、6项，SHA256 8d056991bdb53a29c118d4770aa2eca00417242a81d0efcd7e03c496ffcaa7fb。CV准确是P2/3的V系数，实为c(v−p)，不是P2的系数。

## 3. 固定八步完整标签与唯一目标

扫描顺序固定
\[
3,4,7,8,9,12,13,14.
\]
八步完整gcd的K次数依次为
\[
3,0,0,0,0,0,0,0.
\]
从第二步起gcd为1，后续六个来源仍按登记顺序实际扫描并核除法、保同一十五标签；没有提前退出。

登记的字面支持为
\[
S=S_x\,V_{\rm num},\qquad
S_x=xc(3x-1)R_2(6x-5).
\]
Sx次数6、6项，SHA256 de16bb1d8c4bced44fc8c3ad01cb97b6645147aaa7e258f2dbce10104a7147e8。S双次数(12,1)、23项，SHA256 7bdf6953652ce30c145c4484b45eb4c69067b33267b0669a209194c0692f580c。

唯一目标是S的完整gcd次数次幂。实际次数为0，所以这一次的目标准确是
\[
S^0=1.
\]
实际商为1、余式0。这里没有升幂搜索、因式分支或额外来源，也没有在物理形成中反VΓ或选择t的平方根。Vnum本来有4016原t单位来源，但最终字面目标的指数为0，并不需要以该支持删除任何额外x纤维。

## 4. 未知泛域分母完整乘回

完整QQ(x)[K]标签先给
\[
\sum_{i=0}^{14}R_i^{\rm tag}n_i=1.
\]
代码取这些乘子的所有真实系数分母的最小公倍数Dclear(x)，并实际形成
\[
A_i=D_{\rm clear}R_i^{\rm tag}\in\mathbb Q[x,K].
\]
逐项返回所有Ai的分母为1，且
\[
\boxed{\sum_{i=0}^{14}A_i n_i=D_{\rm clear}(x).}
\tag{1}
\]

Dclear次数64、62项，SHA256
95491d886659650208f0984c100ba115701430033b7583900a53acb68fb43fb1。

随后十五项都乘回真正d_i，实际返回
\[
\boxed{
\sum_{i=0}^{14}(A_i d_i)R_i=D_{\rm clear}(x).
}
\tag{2}
\]
(2)既在QQ(x)[K]，又在整个自由二次代数中返回同一字面目标和零t系数。没有用泛gcd1代替这个普通恒等式。

最终非零乘子仅有PB/PB1，但其余13个原标签和真实DEN均保留在完整证书：

| 来源 | NUM乘子双次数/项数 | 真实RAW乘子双次数/项数 |
|---|---:|---:|
| PB | (47,3) / 181 | (61,3) / 229 |
| PB1 | (47,2) / 138 | (59,2) / 171 |

PB原RAW乘子SHA256 83b02e3197256ce9d95e3d49e47af5b279786a4d00060daa079a2ed1447bce39；PB1原RAW乘子SHA256 9187351f64601324e62883aaa384dbbb913514c39c867c0cdf73b8dff4ca930f。

## 5. 整 C58 必要覆盖，不删任何未知零面

只用Sx从Dclear依次剥去共同因子，三步所去次数为4、1、1；每步都返回精确商和乘积。最终
\[
\boxed{D_{\rm clear}=K_{\rm paid}C_{58}.}
\tag{3}
\]
Kpaid次数6、4项，SHA256
61577682a946a6aed56f19a0d498476883cc8653ee33641429b5f14e54b7e4f2；
它的全部因子只在已付Sx支持中，并实际重新支付。

整C58次数58、59项，SHA256
70dfc1579799c44eb90699cecc618906dd933398e5701d522048efdb53f5e1ee。
没有作QQ分解、取平方自由部分、字段计算或根评价。C58的所有未知不可约因子、所有共轭及原重数都仍在目标内。

结合(1)–(3)，在准确恢复模型中
\[
\sum_i(A_i d_i)R_i=K_{\rm paid}C_{58}.
\]
因为Kpaid有原单位来源，C58属于原理想加Gamma，而不是仅属于其radical或泛域扩张。

## 6. 从真实模型返回原环

4029已逐层给出P0/Gamma的四坐标差、Delta的完整负A*Gamma*K项及D恢复、P1的epsilon、N1的w−chi*t、E0/N0的正确符号、P2/3的完整CV(V−VΓ)及低阶差。对有限多项式逐变量作幂差；对分数先用实际已付分母清算，(2)遂普通返回原十五来源及这些恢复来源。

自由二次1,t基全保，取常数系数下降；原u/κ/η规范和rho平方扩张也沿已刊模型保两基系数下降。没有假设原商约化，也没有选平方根或以点集非零代替单位。

最后获得
\[
\boxed{C_{58}\in I_{\rm original}+(\Gamma).}
\tag{4}
\]
尚未获得1属于这个理想。

## 7. 实际计数与后继

最终实际计数：原奇系数返回15、恢复零7、固定源扫描8、全15标签gcd返回8、普通多项式除法12、唯一目标返回1、真实纯x清算1、完整RAW返回1、已付分母返回28、ordinary NUM返回52、物理定义返回38、精确多项式乘积返回17910。

最终普通证书SHA256：
7082e7c4151148ea5a65fe12e63b7268c963e5276fb173e226c4da1369f4f431。

本次所有已登记目标正常完成，无失败尾。真正的新后继是整C58的全部不可约字段与原重数普通回返；须有独立完整静态输入、事前登记和唯一预算，若需要成功前缀生成C58，也必须计入该新预算。没有许可在预算外预因式或筛掉字段。

一般3+2的Gamma非零图和其它分拆继续开放；普通ISP仍未完成。
