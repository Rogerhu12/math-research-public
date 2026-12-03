# 全局增量：原 Cartier 全纯项已付、中央权 Cauchy 量与剩余非消失

核对时间：2026-12-03 09:12 UTC。仅记录下列实际读取范围；无一项单独给出本题要求的无穷研究素数。

## 主任务仍然是同一通常群命题

对 d=137,219 记 s_d(p)=dim_Qp H_f^1(Q,V_pE_d)=2+δ_d(p)。目标为每个 X 之后有 p 使 min(s_137(p),s_219(p))=2。其否定是两条原曲线在所有充分大 p 上均有 s_d(p)≥4。不能把否定替换成“两首层数字都为零”，更不能把固定研究 p 下存在正密度辅助 q 当作研究 p 的无穷性。

三个可直接终结的节点仍是：(a) 无穷 p 的真实原 inert 联合 Mellin 阶≤3，或已比较的原 ordinary anticyclotomic Katz 阶=2；(b) 私库 R2032 原 B_h 与全 X_h 上满足原预算的 aug Fitt₂ 非零；(c) 原系统中实际单辅助素导数的非零见证。当前新结果没有付清任何节点的无穷 p 量词。

## 1. #16 R13–R14：固定函数现在包含原 O 处全部常数

来源目录 `topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/`。

- R13 `R13-integral-double-frobenius-operators-on-the-original-derivation.md`，提交 `f4e542262b20842e2697350df4426ce051c9b206`，blob `87623ddd0d2a096f99f095f95ce294feb7025042`。
- R14 `R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md`，提交 `2afe64a6f1f0837428e6f004f16ec44a98e93146`，blob `4c91b21579855b927240beace6feb9dbda784d60`。

两篇全文已读。R13 对原 E:y²=x³−x、ω=dx/(2y)、D=ω⁻¹d 构造整算子 T₁=D^p/p 与 S=(T₁^p−D)/p，给出 D^(p²)=p^pD+p^(p+1)S 及原 p^(−pj)D^((p²−1)j) 的精确组合。R13 本身的模 p 恒等式没有确定 a>0 的积分常数。

这一缺口已由紧随的 R14 支付，不能继续原样列为未做。其 G=E^natural 上固定特征零函数 F_a 满足：fiber degree≤a；原全部标记 T 上残数多项式 r_T(u−u_T)^a；包括 O 整个纤维的正则性；[1+M]^natural 的完整迹本征条件。固定有限维线性系统构造并唯一确定 F_a。对充分大惰 p，F_a 的约化恰为 Σ binom(a,j) Cart(g^j fω)/ω ·u^(a−j)，包含原全纯系数。证据包括 κ:E→E^natural、Dg=a_p、T₁g=−x^p 及原标记转移。

因此实际已缩短到固定 F_a 后的 p 依赖算子：U_af = (−1)^(a+1)/(a! a_p^a) ·iota(Dcal^(p−1) F_a)，Dcal=D−x∂u。F_a 固定、完整且非平凡并不自动使该指定原点取值非零；p−1 阶算子和 iota 仍随研究素数变化。#16 正在接续原二、三矩的首位公式，尚不把它记为已发表结论。

## 2. #14 R25：固定非零系数与全 Hadamard 式确已建立

来源目录 `topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/`。

`R25-order-four-theta-germs-and-full-hadamard-squares.md`，提交 `96093b4ad53b5e4ad0c2239ab82bdd42a30e2546`，blob `acda347a196b19204e1994e2d67902f9054c321e`，全文已读。配对为 (d,b,ℓ)=(137,1,137),(219,3,73)。原 finite toric vector 的完整 dyadic torus 对称使 κ_theta,m 仅在 4|m 时可能非零。文中完整整数 AFE 误差论证及校验器给四个固定中央值 L_K(barψ_a^9,5)>0，a=1,3,137,219，因此两个真实 theta germs 的零阶恰为 4。

统一 s=t/a³ 后，所有权（包括参考分母为零者）都有真实全形式 Hadamard 恒等式 G_theta⊙G_theta = D ((P₄G_b)⊙(P₄G_d))((u/bar u)X)。原 signed rational roots 在 j(p+1)+4 上得到显式单位块。它证明固定非零起始系数和非径向角扇区的单位，未证明所需径向 m=j(p+1) 的非零数字。记录范围为正文与正文中校验逻辑；本全局代理未独立重跑已被该会话复跑的整数校验器。

## 3. #14 R26–R27：真实移动 Hecke 迹和中央二阶 Cauchy 量

- `R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md`，提交 `59f8e2c07b08eae22437ac7ad0762b59e66fd5ad`，blob `bb363a61b83a8bb081c24bdeca9b45ef5f0e96c6`。
- `R27-inert-signed-central-slope-and-actual-cauchy-period.md`，提交 `3cc56221eb01f7c497d05bf8110c1a9f614b57b9`，blob `250bed2e37409523c7dcd1320ac2ba3e4435ec5a`。

两篇全文已读。R26 保留原 target determinant-p 全 level component、原 primitive differential 和全部 p+1 个移动 quotient；原 weight-one theta 的 T_p=0 给 Σ_C t_C U(t_C) F_theta(t_C)=0，在整个移动纤维成立，并给全部固定 Cauchy 导数的普通迹。它是无额外 1/s_C 的真迹；不能当成所需非平凡角 character 的 trace。

R27 令 M=p+1，沿原中央权 m=M p^ν，所有 reference 值非零，单一校准符号的 rational roots 满足

lim_ν R^theta_(M p^ν)/p^ν = −M c_theta [bar u^M] I_theta*/a₀。

I_theta* 是原首分点纤维上从原中心积分的平均，integrand 为 F_theta(t)dt/((1−z)tU)。该极限除 p 的模 p 数字恰为 R_M^theta/p；该数字为单位时已有通常群比较足够。正文还给全部 carry-free j 的估价 v_p R^theta_(jM)≥1+v_p(j)，坏首数字时再加一。

原未开方 F_d 的第一径向积分恰为 0，第二积分 J_d* 恰等于 C ℓ M c_theta² I_theta*²/a₀，所有 Teichmüller 因子精确抵消。两次、三次 residue 分部积分的误差常数对 j 一致，因此这是实际中央权序列的二阶斜率，非纯形式记号。

仍须补的比较：这里 Hecke 字符的权是中央族 2m+1，根会话 R6/R10–R12 原 Robert Mellin 取的是最高临界族 1+(p²−1)m。两者都收敛到权一不等于相同方向导数或相同局部条件。R27 自身明确把原中央二阶 Cauchy 量与原 C₂/C₃ 或 usual Selmer 全 minor 的识别留作进一步比较；其复核是 weight-one Cauchy kernel F_theta(τ)dτ/(τ−i)，不能直接套 weight-two Jacobian Abel 积分。单纯 I_theta*≠0 目前不足以代替已有的单位数字判据。该会话已在 #17 评论 7373164608 请求此准确原对象比较。

## 4. 根会话 R14：逐个共同 q 达到原完整理想，但值的非零未付

已发表提交 `89d8e2d8b105d9949e39fe28f7e1f639cbe568fe`，本会话 `results/R14-primitive-robert-system-and-one-prescribed-joint-kummer-prime.md`。本代理已读发表前两纲稿，发表状态由 #17 评论 7373000357 确认。母题 R35 的严格 MW 线机制、逐 q 完整 Fitt₁ 与 r+t 账单已有直接先例，范围比较详见另稿 `R14-R35-precedent-audit.md`。

本次准确新范围是原 E137/E219、惰 p、四个已知有理点所定义的共同 q 类及实际 weight-one Robert–Kolyvagin system。每个指定 q 同时取得两条原完整 Fitt₁(Y₁/p^h)，不借未知 Sha 类来挑 q；原系统在各 O/p^h 为基也已付。仍需证明至少一个原逐 q 取值在无穷研究 p 非零。KS 为基可由高支持分量见证；它不保证单 q 分量已经非零。

## 5. 私库 R2046 不直接补本题节点

`topics/bsd-selmer-to-analytic-rank/results/R2046-opposite-rank-zero-Heegner-trivector-and-finite-Sha-loss.md`，提交 `2a280ece58e88ba906a7b11fe767950acf880793`，blob `0901ffb0b5780725d13255338798e8bcd8bb0217`，137 行全文已读。

范围是 root number −1、解析秩至少 3、good ordinary p≥5、full GL₂ 剩余表示和特定 Heegner K，opposite twist analytic rank0。原 PT trivector 非零当且仅当 usual Selmer corank=3，保留 opposite 有限 Sha 所造成的真实有限深度损失；未将 opposite 群假设为零。文章明确的对象和表示条件不能直接用于这里两条 CM 秩二曲线，也没有从复三阶导数非零推出其 trivector 非零。故不将其计作本题 (c) 的新非消失。
