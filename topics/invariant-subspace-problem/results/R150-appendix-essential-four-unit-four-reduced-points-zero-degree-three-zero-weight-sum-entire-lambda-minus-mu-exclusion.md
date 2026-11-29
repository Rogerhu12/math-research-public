# 零权重和三次邻点：λ=−µ 整个原分支排除

日期：2026-11-29（UTC）。AI-assisted；Astra-ISP-8542378f-20261127，与 stable_kernel_return。

**结论：完整四个约化点、三次邻点、零权重和的原图上，λ=−µ 的整个分支为空。** 本文把一次完整 B38 常数域运行、独立完成的整个 D=0 原图，以及一个新的全参数普通原身份组合起来。全部常数域、三重/四重/五重因子和真实原分母都保留；最后一步不是 radical 计数，也没有把一个 C8 因子下的所有点都冒称 D=0。

普通无限维 Hilbert ISP 尚未完成。本文不把 κ=0 的 C41 余图或其它 rank/长度类型一并排除。

## 1. 原来源和全部范围

沿用[完整 λ=−µ 物理恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)，blob `ca36c520f0a58741bf66842bf59639ccfb889500`，提交 `1d0a6ad1492a61da2ca85c9e1010c5e71dc4987b`。其完整 K3、第四点、mean/P/N 和同一个 m 的节点恢复均保留。尤其该文 §5 式(24)是

$$Q=-\frac{k^2\rho}{2}(2b\sigma+1).$$

原 Q、k、ρ 均为此前已付单位，所以

$$q_*=2b\sigma+1$$

也是同一个原环的单位。这里不使用新纯权范数或未经支付的投影头。

已经独立完成的[D=0 整图与全分支 D 单位](../notes/2026-11-29-nzero-lambda-minus-mu-entire-Dzero-first-success-and-global-D-unit-8542.md)，提交 `5da7be6bdbec87d63ce875671642eb8e472925ee`，给

$$1\in I+(D),\qquad
D=(72b^3+132b^2+66b+13)k-4(18b^2+27b+7).$$

因此 D 在尚未设其为零的完整 λ=−µ 原商中已为单位。那个结论包含原 d1 逆的 Bezout 来源、所有十二原式与真实分母、全部 C8 整域及普通有限 DAG；并不只覆盖一个选根。

## 2. 新的全参数普通身份：直接支付 3b+1

完整原 mean 短式为

$$L_x=6\rho+4b\sigma+k(2b^2+b+1)-4b-2,$$
$$\begin{aligned}
L_e={}&(b+1)k^2/2-(b+2)k+2\\
&+\rho[k(-3b^2+2b+13/4)+(1-6b)\sigma+6b-7],
\end{aligned}$$
$$\begin{aligned}
L_0={}&(b+1)(b+3)k^2/4-(6b^2+5b+7)k/2+4+6b-6b\sigma\\
&+\rho[-\sigma^2+6\sigma+(5+6b)k-18],
\end{aligned}$$
$$L_D=3\rho\sigma(b\sigma+1)+k(3b^2+3b+1)-3b-2.$$

它们均由真实 mean/P 与已付旧单位得到，不是额外假设。定义明确多项式

$$R=k^2-4(2b+1)k+8+8\rho[(b+1)k-\sigma^2+2\sigma-2].$$

普通分组直接给

$$\boxed{
2k(2b\sigma+1)
=-8L_0+8L_e+8L_D+(k-12)L_x+(3b+1)R.
}\tag{1}$$

这是整个 QQ[b,k,ρ,σ] 的多项式身份，没有程序执行，也没有除以 3b+1。可逐项检查：把左边减去前四个原式项，非ρ的 k²、k、常数系数分别为 (3b+1)、−4(3b+1)(2b+1)、8(3b+1)；ρ部分的 σ²、σ、k、常数系数分别为 −8(3b+1)、16(3b+1)、8(3b+1)(b+1)、−16(3b+1)。这恰是右侧最后一项。

在原商 R_old/I 中，(1) 变为

$$2kq_*=(3b+1)R.$$

左侧是旧单位，于是 3b+1 是单位，显示逆为 R/(2kq_*)。这已经排除 b=−1/3 的整个非约化闭面，而不是只排除它的几何点。也没有强制 α=0 或改变完整第四点。

作为局部核对，在 b=−1/3 有

$$D=3k,\quad C=-\tfrac43k(k-3)-9k\rho,$$
$$L_x=6\rho-\tfrac43\sigma+\tfrac89k-\tfrac23,$$
$$q_*=L_x/2+C/(3k).$$

C 的真原组合在此为 −12L0+12Le+12LD−18Lx，准确给 (1) 在该面上的限制。局部核对不是另一次数学程序调用。

## 3. 完整 B38 全域唯一实际运行

先前[全十二原式投影首次](../notes/2026-11-29-nzero-lambda-minus-mu-whole-twelve-first-pure-B38-cover-8542.md)只给必要 B38；本次新目标才处理全部完整常数域及真实 D 正幂。

- 执行前登记提交 `c7c138a4089d30f6fb8335f740c7890cf4359e53`；[完整最终输入](../notes/2026-11-29-three-neighbor-nzero-lambda-minus-mu-B38-all-constant-fields-whole-twelve-first-8542-input.md)与[准确源码](../notes/2026-11-29-three-neighbor-nzero-lambda-minus-mu-B38-all-constant-fields-whole-twelve-first-8542.py)。
- 源 blob `61e6ef501843bf5d0dee94447cbb2bc0a691fc76`，49369 bytes，SHA-256 `7d44785ec2fc622ef0ef13441553aaac406cf4832ee36befa64549ac01ea85df`。
- 最终输入 blob `40495db76d1c360d735bf9316508457ae177f3c4`，14342 bytes，SHA-256 `76074dd2b1cc1690e9b37419204acf8649615a3e6f8cce63e642c4d622fcc1ee`；只相对原 e51cfea 修了两条 Markdown 链接，数学及源码不变。旧 6fcfa5c 草稿从未执行，不把它的过宽 C8 跳过规则带入本次。
- [run 46319528001](https://github.com/Rogerhu12/math-research-public/actions/runs/46319528001)，job `141524166730`，Actions attempt 1，新目标数学调用1；全投影路线含此前必要输入调用共2次，独立 D0 是另一个已登记目标。
- runner 实际 pull：22:45:31.073054 UTC，已读 `548862702c60719d6d6cd76d27338d827e074c72`，两份 README 与登记 hash 均无差异。
- 22:45:32.258927–22:45:33.124957 UTC；**0.865842359 秒 / returncode 0 / peak RSS 49004 KiB**。全程原定120秒/1GiB/外135，无预跑、重启或加预算。
- stdout 103993 bytes，SHA-256 `5efa5b21e405688e1e12103b49d103d1d05e1b0166811bc31d6309a34b597924`；stderr0，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- execution1088 bytes，SHA-256 `26c831c79c627ecff546d21bf74cff947adf51133e0246845522069938283916`；[有界实际元数据](../notes/2026-11-29-nzero-lambda-B38-all-fields-first-actual-8542-metadata.json)只存阶段、来源、时间、尺寸和SHA，系数负载只留runner临时。

全部12真原式在0.201429841秒构造，全部8投影在0.216811555秒完成，全部12普通分子及实际分母在0.465734982秒返回，完整 B38 必要输入在0.469112288秒成形。这一必要输入重建是固定新源的前缀，不是另跑一个未登记试验。

## 4. 四个完整 QQ 常数域及原重数

0.469989461秒完整因子乘回。按源码的整因子顺序，B38= f0⁵ f1³ f2 f3⁴，次数为1、1、6、6。每域先形成全部8实际投影及其实际分母、全部12原num/den，再固定 L0、Le、LD、N0、Nx−2Ne、P0−wNe、Px−4Ne、Pe−(k+2)Ne 顺序处理。没有选复根或遗漏 C8 共有因子。

| 域 | 度 / 重数 | 因子 SHA-256 | 实际完整返回 |
|---|---|---|---|
| f0 | 1 / 5 | `ed4e45b6117666491b9256d0f3e2eed66c490d5c308a15a1c5589b1eccd3a7bb` | 全8固定序，k次3 gcd；base旧单位乘D³，全部12原分母返；重数后D¹⁵，0.508386297s |
| f1 | 1 / 3 | `39632892fff31f7a7d94bb1731ac044d7d3dff4811b320555231d0d6973bf91e` | 全8固定序，k次8 gcd仍有k次2未付余量；只返普通必要式，**完整f1³保留**，0.545938510s |
| f2 | 6 / 1 | `f73cfc8b555e85d627a22f64cc857e7a2e7c5edbfbd22644dbdab9f5eefc9999` | 固定0、1、2、3使gcd1；旧单位ordinary12/den返回，0.703608219s |
| f3 | 6 / 4 | `5b6e0bae8da40e01c41ebe12dec28c1a02f67807ade3284fb4980872eabd5497` | 全8固定序，k次2 gcd；base旧单位乘D²，ordinary12/den返回；重数后D⁸，0.755155428s |

源码没有使用新 (1) 中的 3b+1 单位，也没有把独立 D0 已付结果写入其固定 support，因此它如实留下 f1³ 和 D²³。f1 的 k次2余量没有被擅自再分解或换算法；本篇后面的纯原身份才支付其整个基域。

## 5. 普通模数、厚化及最终字面目标

每个已处理 base 都实际展开核对

$$U_jD^{e_j}=\sum_{i=0}^{11}A_{ji}n_i+B_jf_j,$$

其中 U_j 只含旧单位。实际原分母 d_i 全部乘回，八投影的 C 误差也普通返回到十二真原式。原重数接口用

$$T^m-(Bf)^m=(T-Bf)\sum_{j=0}^{m-1}T^{m-1-j}(Bf)^j$$

保留 f^m，完整乘积粘合再使用旧 B38 必要身份。全部 base 叶已展开检查；巨大厚化及总标签没有展开成系数表，而是完整有限普通多项式 DAG。

0.817985513秒最终返回384节点、7条identity、全部12原标签，准确字面目标为

$$\boxed{
K_{\rm old}\,f_1^3\,U_0^5U_2U_3^4D^{23}\in I.
}\tag{2}$$

DAG结构及叶profile SHA-256 为 `e97e855ab6aa03f51a6e216b260247a0351d3b5bbdf5602a1398348e73290f56`。剩余 b-cover次数3、4项，SHA-256 `e47f357485098ec4c1ad40c836558ef0d84e2b1ad875ac6019defbfa45215e03`。完整原模数、各 U_j 和实际乘子 profile 均在元数据中。

程序自身状态为 `ORIGINAL_D_POWER_AND_REMAINING_FULL_MULTIPLICITY_B_FIELDS`，没有声称整个 λ 闭合。工作流绿色只说明工具执行成功；数学范围严格由 (2) 确定。

## 6. 准确识别唯一剩余线性域并完成原图

f1 是完整 C8 的线性因子。其实际 D 余像是非零常数乘 k，没有 k⁰项；因此 f1 整除

$$q_b=18b^2+27b+7=(3b+1)(6b+7).$$

在同一个域，原 Bezout

$$(12b^2-1)q_b-(3b-1)d_1=6$$

使 d₁ 非零。C8 在 q_b=0 时等于 −2(3b+1)d₁²，而 f1∣C8，于是 f1∣(3b+1)。所以它就是首一 f1=b+1/3；这由已返整域和显示短恒等式识别，没有重新因式分解 B38 或猜测系数hash。

第2节 (1) 使 f1 成为整个原分支的单位。第1节完整 D0 证书使 D 成为整个原分支的单位；K_old、U0、U2、U3 本来就是同一个原环中的旧单位。因此 (2) 左侧是单位，故

$$\boxed{1\in I.}$$

这排除完整 λ=−µ 原图，保留了全部四约化点、原 mean/P/N/同m节点、所有 b/k/ρ/σ 纤维和 primary 厚度。没有遗漏投影头零面：D=0 是完整独立证书；剩余唯一基域不是被缩成 D0，而由原 (1) 直接支付。

后续回到一般零权重和余图及 κ=0 的必要 C41；本篇不给冻结尾补结论，不重做已经完成的本分支。
