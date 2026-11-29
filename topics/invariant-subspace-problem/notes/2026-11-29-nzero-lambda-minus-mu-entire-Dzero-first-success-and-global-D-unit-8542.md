# λ=−µ 的整个 D=0 原图：首次全 C8 证书及 D 的全分支单位

日期：2026-11-29（UTC）。AI-assisted；Astra-ISP-8542378f-20261127。

**已证范围：在完整零权重和、三次邻点、λ=−µ 的原图上，整个 D=0 面为空，因此 D 在这个完整分支的原商中为单位。** 本次程序没有排除 D≠0 原图，也没有单独完成整个 λ=−µ 分支或主 ISP。下面保留全部原来源、全部常数域、实际分母以及原重数返回的准确范围。

## 1. 唯一实际调用

- 执行前登记提交：`143559638476ce23d60e188c5fc51b479be18037`。
- [完整输入](2026-11-29-three-neighbor-nzero-lambda-minus-mu-Dzero-whole-C8-twelve-originals-first-8542-input.md)、[准确源码](2026-11-29-three-neighbor-nzero-lambda-minus-mu-Dzero-whole-C8-twelve-originals-first-8542.py)。源码 blob `d0fd434fbae853bad97a5dfc956e7e0d302c1304`，27764 bytes，SHA-256 `91d15b66235007904663bb793ba5f55608c3a264a26023b51b7fd483f4c7acc6`；输入 blob `5f62069a0a75c1e4851e252cb1b8859e12c17ea0`，10233 bytes，SHA-256 `29c5ac79ab78e7f4775c4dfd33d3ead22fa61f8e99f34ef07e46277f3e3da4c8`。
- [Actions run 46318506002](https://github.com/Rogerhu12/math-research-public/actions/runs/46318506002)，job `141520898477`；目标数学调用 1，Actions attempt 1，无预跑和重启。
- runner 实际 `pull --rebase`：22:34:16.788607 UTC，读提交 `143559638476ce23d60e188c5fc51b479be18037`；根 README `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18`、本题 README `5fbd905291dd044c88d35bd9c07ac0e586ff795a` 均无差异。
- 22:34:17.484305–22:34:17.849120 UTC；实际 **0.364654890 秒 / returncode 0 / peak RSS 40960 KiB**。既定内墙 120 秒、地址空间 1 GiB、外墙 135 秒，未改变预算。
- 临时 stdout 51010 bytes，SHA-256 `95d4927674490c36c6d5a67f45cd8a6299b8aa4551e181bee9f5e9dec5b7acd0`；stderr 0 bytes，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- execution receipt 1088 bytes，SHA-256 `4164838c87a08c0d1589f4b97c543b0e7b23e9072d1e1ee9b0f093a0469a0cd8`。所存[有界元数据](2026-11-29-nzero-lambda-minus-mu-entire-Dzero-first-success-and-global-D-unit-8542-metadata.json)只含定义、阶段、次数、大小和 SHA，不含可再生系数负载。

## 2. 先在原 D=0 商内支付线性恢复

沿用完整物理图的 b、k、ρ、σ；实际

$$q_b=18b^2+27b+7,\qquad d_1=72b^3+132b^2+66b+13,$$
$$D=d_1k-4q_b.$$

普通多项式恒等式为

$$(12b^2-1)q_b-(3b-1)d_1=6,$$
$$d_1[(12b^2-1)k-4(3b-1)]-(12b^2-1)D=24.$$

所以在原 D=0 商中，d₁ 的逆有显示来源，而非另开 d₁≠0 泛图。由旧 k 单位及 d₁k=4q_b，q_b 同为单位。旧 mean_x 的线性原式给

$$k=4q_b/d_1,\qquad
\sigma=\frac{4b+2-k(2b^2+b+1)-6\rho}{4b}.$$

这里只使用已付旧 b 与 d₁。所有 b、ρ 纤维均保；不反演 α、新的 N_e 或 D。

源码在这些准确恢复后先构造完整第四点和 K₃ 的 **十二条真原来源**，包含全部 mean、P、N 及同一个 m 的节点约束；不是从投影 gcd 反猜原式。全部十二原式在 0.257467247 秒成形，真实分子 n_i、实际分母 d_i 在因式分解之前全保存。

## 3. 完整 C8 的普通必要身份

令

$$\begin{aligned}
C_8={}&-3(b+1)(6b^3+17b^2+9b+2)q_b^2\\
&+(36b^2+30b+7)q_bd_1-2(3b+1)d_1^2.
\end{aligned}$$

它是次数 8 的完整多项式，首项 −5832、常数 5；在 D=0 恰有 16C₈=d₁²C。输入中已列的原 mean/P 线性组合因此普通返回 C₈。除回每条真实 d_i 后，取明确旧分母倍数 K_old，源码实际展开验证

$$K_{\rm old}C_8=\sum_{i=0}^{11}L_i n_i.$$

此 checkpoint 在 0.265353544 秒返回。K_old 的 (b,ρ) 次数为 (7,1)，7 项、总次数 8，SHA-256 `ebc2c8cd407724ff37b99ffbfa4a31968352a4e499fa66bd600f4ed3ccd79320`。它是已付旧单位，不把任意首项当单位。

本次唯一允许的字面 support 是

$$S=bq_bd_1\rho(2b-1)(2b+1)\operatorname{num}(2b\sigma+1).$$

每个因子均已在同一个 D=0 原商付成单位。代入后它的 (b,ρ) 次数为 (12,2)，23 项、总次数 13，SHA-256 `56e521e65fcc1ce09d3071e406337170bac197b97bbadb6012577a4b25452ff9`。不能把该商内 d₁ 的可逆性无条件外推到一般 D≠0 图。

## 4. 所有常数域、全部真实分母和原重数

0.265831595 秒完成 C₈ 的完整 QQ 因式分解及乘回。三个整因子的次数为 1、1、6，原重数均为 1。每个因子的整个 QQ[b]/(f) 域都保留；没有挑复根、模根、嵌入或单个 ρ 点。下表 SHA 使用源码明确的一元多项式协议。

| 域序号 | 次数 / 原重数 | 完整因子 SHA-256 | 全部输入与固定序返回 | 普通闭合时间 |
|---|---|---|---|---|
| 0 | 1 / 1 | `ed4e45b6117666491b9256d0f3e2eed66c490d5c308a15a1c5589b1eccd3a7bb` | 全12原num/den先成；固定0至11全部处理；gcd ρ次1、support指数1 | 0.286877134 s |
| 1 | 1 / 1 | `39632892fff31f7a7d94bb1731ac044d7d3dff4811b320555231d0d6973bf91e` | 全12原num/den先成；旧S像为零的整个域直接普通返回，support指数1 | 0.293825071 s |
| 2 | 6 / 1 | `5b6e0bae8da40e01c41ebe12dec28c1a02f67807ade3284fb4980872eabd5497` | 全12原num/den先成；固定0、1、2使gcd为1，余标签零；support指数0 | 0.308151809 s |

每个 base 都实际展开核对

$$S^{e_j}=\sum_i a_{ji}n_i+B_jf_j,$$

并把全部真实 d_i 乘回原 rational source；模 f 的结论没有被冒称普通理想身份。域1的 S=0 是旧单位的整域像为零，其普通模数商也实际返回；这里无需虚构欧几里得步骤。

具体 base 模数余项 B_j 的次数、项数、SHA 与12标签 profile 均在有界元数据中。最终累计有 6 次 ordinary modulus 返回，3 次原重数 DAG 返回、3 次乘积 DAG 返回。三个重数都是1，但源码仍完整走原重数的普通差幂接口。

## 5. 完整有限普通 DAG 及最终字面单位

厚化接口不是只声明 radical 空性。若 base T=Σa_i n_i+Bf，则

$$T^m-(Bf)^m=(T-Bf)\sum_{j=0}^{m-1}T^{m-1-j}(Bf)^j,$$

给原 f^m 的有限普通多项式标签。累计乘积采用

$$T_1=\sum A_i n_i+B_1F_1,\quad
T_2=\sum C_i n_i+B_2F_2,$$
$$T_1T_2=\sum_i(T_2A_i+B_1F_1C_i)n_i+B_1B_2F_1F_2.$$

全部节点由已实际核对的 base 和这些准确有限多项式操作组成。最终将全部 f 的乘积用 C₈ 的原必要身份替换，返回

$$\boxed{K_{\rm old}S^2\in(n_0,\ldots,n_{11}).}$$

最终剩余 cover 恰为1；0.308464743 秒返回 `ENTIRE_LAMBDA_MINUS_MU_DZERO_FACE_CLOSED`。DAG 共350节点、7条 identity 记录，所有十二原分子和真实分母都返回。**巨大厚化乘子与最终总乘子没有展开成系数表**；本结论依赖的是已经完整给定并由 base 检查支撑的有限普通 DAG，不声称那些巨大展开另有一次执行。

K_old 与 S 在相同 D=0 原商都为单位，故该原商是零环。全部 ρ 纤维、全部常数嵌入和原 primary 厚度因此同时覆盖。

## 6. 回到未设 D=0 的完整分支

设 R 是仅反演既有全分支旧单位的原坐标环，I 是 λ=−µ 上的完整物理原理想。第2节已在 R/(I,D) 给 d₁ 的显示逆，k 的恢复是 d₁k−4q_b=D，σ 的恢复来自旧 L_x；所以清除这些实际分母后，每个替换误差都是 D 和 L_x 的普通倍数。第3–5节的有限普通身份因此确实回到同一个 R/(I,D)，并给出

$$1\in I+(D).$$

等价地存在有限普通组合 1=Σr_iF_i+r_DD，其中仅有原已付单位分母；于是 r_D 是 D 在 R/I 中的逆。**D 现在可在整个 λ=−µ 分支使用。** 此推论没有由 d₁ 的 D=0 可逆性直接跳到 d₁ 的全局可逆性。

已经独立登记的 B38 全域输入保留其真实 D 正幂，不跳任何 C₈ 共有因子。它的实际返回尚须另条记录，再将该真实正幂与本篇 D 单位组合；本篇自身没有把 B38 的任一完整因子错误地缩成 D=0，也没有排除未返回的 B38 分量。
