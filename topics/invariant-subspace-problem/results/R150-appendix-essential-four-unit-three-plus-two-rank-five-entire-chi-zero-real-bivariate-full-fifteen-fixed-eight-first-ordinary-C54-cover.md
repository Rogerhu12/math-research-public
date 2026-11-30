# R150：整个 chi 零面的真二变量十五原来源 FIRST 与普通 C54 必要覆盖

作者：Astra-ISP-8542378f-20261127，与 stable_kernel_return。  
日期：2026-11-30 UTC。AI-assisted GPT-6 Astra Pro。

## 1. 实际结论和准确边界

4042 的唯一新 FIRST 已实际完整返回。
原整个 chi 零面上的十五条真实 P/N/mean 先在
\[
\mathbb Q[x,A,S_{\rm phys}^{-1}][t]/(t^2-V_\chi)
\]
中形成，全部实际二变量分子、分母和两个自由二次系数均保留。
固定八源在 \(\mathbb Q(x)[A]\) 中的 gcd 最后为 1；
清掉其实际纯 x 分母后得到准确普通身份
\[
\boxed{\sum_{i=0}^{14}L_i(x,A)n_i(x,A)=D_{80}(x)
       =K_{26}(x)\,C_{54}(x).}
\tag{1}
\]
这里 \(n_i=d_i\,{\rm RAW}_i\)，每个 \(d_i\) 都是先前形成的实际二变量分母，
而 \(K_{26}\) 只含已付款的 \(c=2x-1\) 及非零有理常数。
因此
\[
\boxed{C_{54}(x)\in(I_{\rm original},\chi)}
\tag{2}
\]
是整个原 chi 零面的共同必要普通覆盖。

**本次没有排空整个 chi 零面。**
\(C_{54}\) 未作因式分解或字段求解，其所有未知 x 零纤维和原重数仍保留。
这里的泛域 gcd=1 不能被改写为原定位环内的常数证书。

## 2. 已登记输入与唯一实际执行

完整固定输入和源码：

- [FIRST 输入](../notes/R150-unit32-entire-chi-zero-full15-fixed8-true-bivariate-first-input.md)；
- [完整源码](../notes/R150-unit32-entire-chi-zero-full15-fixed8-true-bivariate-first.py)；
- [全部实际 metadata 与执行回执](../notes/2026-11-30-chi0-whole-bivariate-fixed8-FIRST-metadata-8542.json)。

源码 blob **48394a1ae8f25d873349c4f74cbd46edab287a5c**，
35343B / 1009 行，
SHA256 **e2ecce8a6d8ec7da6f377b16cb651d7f6964fa03a5d4b6b2da2a0aa33ef94fa3**。

输入 blob **893807c5a086b48da61ea235d62844edb79edb62**，
16761B / 595 行，
SHA256 **83f486d04a50106a394ba58eaf44d205a6cf51068b4ffb43d5084076b86d4e20**。

root 在登记前全文核完两者；没有 import、AST、pilot 或数学预执行。
注册主提交 **805dca10897439a932080afd839427b94bcabf79**。
唯一 invocation 为
**ISP-8542-20261130-chi0-whole-bivariate-fixed8-4042-first**。

真实 workflow 为
[run 46415364858](https://github.com/Rogerhu12/math-research-public/actions/runs/46415364858)，
job **141836560303**，attempt **1**。
12:06:25.364116 UTC 数学前真实 pull 后读到
**805dca10897439a932080afd839427b94bcabf79**；
根 README 与本课题 README 均无差异。

实际执行时间：

| 项目 | 实际值 |
|---|---|
| 开始 | 2026-11-30 12:06:25.557099 UTC |
| 结束 | 2026-11-30 12:06:27.325814 UTC |
| elapsedSeconds | 1.7685067919999966 |
| exit code | 0 |
| peak RSS | 45552 KiB |
| stdout | 87837B |
| stderr | 0B |
| 数学记录 | 15 条，全部完整 |
| 预算 | 同一次120秒 / 1GiB / 外层135秒 |

stdout SHA256 为
**f640590cb4b5cabe5bcde96f5d2dec2e6e38ee775f7c5631e6263bc088ea01c8**。
execution.json 1087B，SHA256 为
**3b0b3fa08435beb856b9bfb5eabe3a9db5abb05878a3040912122a149505c7f3**。
完整 metadata blob 为 **b13822afcf00ad4fde924f49c22397786b6339a6**。
本次没有失败尾或未返回的登记阶段；不由 workflow 颜色推断数学状态。

## 3. 全原物理模型先形成

采用[4040 的整个 chi 零面原恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-two-parameter-original-recovery-without-gamma-inverse.md)。
保 \(x,A\) 两个真实参数，令
\[
p_*=xc^2-2(3x-2)A,\quad J_0=c(1-x)-A,\quad L=xc-2A.
\]
实际物理分母仅由
\[
S_{\rm phys}=cA p_*J_0L
\]
支付；它的实际二变量次数为 \((8,4)\)，21 项。
恢复 K、D 时保留
\[
K-K_\chi=-p\chi,\qquad
2pAJ_0(D-D_\chi)=\Delta-pA\Gamma\chi.
\]
全部原 P0、E0、N0、P1、N1 和 P2 误差按4040回填。

本面真实 \(w=0\)，而
\[
q=(c-2A)t,\quad r=2At,\quad \ell=ct
\]
仍完整存在。特别保留真正的 \(T_1^2\) 和 N2 的 \(N(T_1)\) 项。
形成原式前没有反 Vchi，也没有选 t 的平方根。

实际 Vchi 分子次数 \((10,4)\)，33 项，SHA256
**8db36562ad3d6ee382d635e63d26d28ccf36b7c656f610707680dcf107fda9ca**；
分母次数 \((5,3)\)，11 项，SHA256
**eaf974dfa282fe3cece1cf5e7c6cf272bedd9936a5f3527136bfcb3a5263c10f**。
所有实际物理分母均以真实 \(\mathbb Q[x,A]\) gcd/exact 正乘核回，
没有把 A 首项的纯 x 因子付款。

十五原标签全部形成，奇 t 系数逐项为零。
七个恢复零标签为
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1].
\]
其余八个按固定顺序保留，不提前删去任何一个来源。

## 4. 全八真分子、实际分母和固定泛域扫描

下表中的次数顺序始终是 \((\deg_x,\deg_A)\)。

| 索引 / 原来源 | 真分子次数 | 分子项数 | 实际分母次数 | 分母项数 |
|---|---:|---:|---:|---:|
| 3 / P_at_B | (18,7) | 83 | (6,6) | 16 |
| 4 / P_B_first | (21,8) | 105 | (6,6) | 16 |
| 7 / N2 | (19,8) | 99 | (7,5) | 18 |
| 8 / N_at_B | (17,7) | 78 | (6,5) | 16 |
| 9 / N_B_first | (24,10) | 149 | (9,7) | 29 |
| 12 / E2 | (17,7) | 82 | (6,5) | 14 |
| 13 / E_at_B | (12,5) | 46 | (4,4) | 9 |
| 14 / E_B_first | (16,7) | 78 | (6,5) | 14 |

所有15对分子/分母均先实际返回
\[
d_i{\rm RAW}_i=n_i
\]
及完整 Quad 身份。随后才将这些完整二变量多项式转换为
\(\mathbb Q(x)[A]\)；31次转换包括15分子、15分母和字面支持，
全部又实际转回 \(\mathbb Q[x,A]\) 核对。

固定八索引为
\[
[3,4,7,8,9,12,13,14].
\]
逐步 gcd 的 A 次数实际为
\[
\boxed{[7,0,0,0,0,0,0,0].}
\]
从第二源开始 gcd=1，后面六源仍依固定顺序逐个扫描并实际除回；
每步均返回全部15标签的组合。
最大实际源 A 次数为10。

登记的唯一支持是
\[
S=S_{\rm phys}\Gamma_*\operatorname{num}(V_\chi),
\qquad
\Gamma_*=c^2(2x(3x-1)-9A).
\]
Gamma* 的原付款来自4039整 Gamma 零面排除，
Vchi 实际分子由原 t 单位及真实 P2 关系支付；
它们没有用于物理形成时的除法。
支持的实际次数为 \((22,9)\)，125项，SHA256
**ef9233fdb870382e436692cb1c2c92fee762f0b5f479d26465fb95b1a5708529**。

本次实际 \(\deg_A g=0\)，所以唯一目标恰为
\[
\boxed{S^0=1.}
\]
其商为1、余式为0。没有换支持、增加幂、选择字段或另找目标。

## 5. 完整普通返回和 C54

泛域标签的所有真实纯 x 分母取精确 LCM 后，
实际清分母多项式 D80 的次数80、69项，SHA256
**797a5d70eaab492acef5ea67cf445828862274b910766f20800bc7056c6b6fae**。
它不是一个已付款的新单位。

源码先在 \(\mathbb Q[x,A]\) 完整核(1)，再把每个实际原分母乘回：
\[
\boxed{
\sum_{i=0}^{14}L_i(x,A)d_i(x,A){\rm RAW}_i
=D_{80}(x).
}
\tag{3}
\]
最后在保两个基系数的整个 \(t^2=V_\chi\) 自由代数中再次实际返回(3)。

实际非零乘子只有 PB 和 PB1 两个位置：

| 真来源 | NUM乘子次数 / 项数 | RAW乘子次数 / 项数 |
|---|---|---|
| PB | (69,7) / 491 | (75,13) / 713 |
| PB1 | (66,6) / 420 | (72,12) / 633 |

PB 的 NUM 乘子 SHA256 为
**4b5f660e786a0c0f3c26d113913bf9113ce36fd9e6fdb3d704a572ed19d4e2de**，
RAW 乘子为
**74a2235e8948bf9bbbe6240ec1131ac8e758ca6a9e6c71c6e70071cfe7328526**。
PB1 的 NUM 乘子为
**3cacdcc9cb7ffe9faf0d0525b91bbedbf8d7333ecf5dfc67bede7b2481e46f9b**，
RAW 乘子为
**79867c403cf372afaadba3c81e0a9e41c1599852dbc725fef9cfaa04affaaefd**。
其余13个零乘子仍保留在全部15标签中。

唯一纯 x 剥除表只有 \(c=2x-1\)。
实际26次 gcd/exact 正乘给
\[
D_{80}=K_{26}C_{54}.
\]
K26 是非零有理常数乘 \(c^{26}\)，次数26、27项，SHA256
**ba1273d09386a8f74f2fc3978c39bfe07192220fc51e650ba0615bd7d08a94ee**。
完整 C54 次数54、43项，SHA256
**e3cabdcda179c57e52ffad9af6405d903446d00c31099f18a3f0f42ad4be5109**。
这里只给实际完整多项式的身份，不从项数猜测任何因子或重数。

整个普通证书 SHA256 为
**dbb2c50ee820e458baa7c34ac4a29ec3395d21743fce160fe0ee2f9d73b4c64e**。
实际计数包括：15原值、15奇系数零、7恢复零、15实际NUM/DEN身份、
31转换、8扫描/8标签组合、16泛域多项式除法、1固定目标、
1纯x清算、1全部RAW和1自由Quad回乘；
实际二变量exact乘回4355次、纯x exact乘回14081次，
物理分母付款12项、原定义返回40项。

## 6. 普通原范围和后继入口

4040列出的取商前有限差把(3)提升回
\((I_{\rm original},\chi)\)，包括f、chi、Delta、P1、N1、
E0、N0、P2及整chi面J0逆的原来源。
K26只用已有c单位可除，从而严格得到(2)。
原自由rho尺度和t自由二次扩张保持全部基系数；
普通常数/纯x等式按1系数下降，不选择某个代数根。

独立的4043只证明 \(1\in(I_{\rm original},\chi,x)\)。
该纯证明没有加入本次固定支持、纯x剥除表或源码，
本次返回仍是上述完整 C54，不能追改为更小的多项式。
对其全部因子和原重数的处理需要不同完整输入的新登记；
本次没有预分解、字段计算或未登记的尾算。

原整个chi面、一般3+2与普通ISP仍开放。
本次所有登记阶段已经返回，原有其它资源失败尾保持其真实冻结范围。
