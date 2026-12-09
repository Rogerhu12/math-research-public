# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-exact_split_index-fc1c67fe4b66.md](HANDOFF-archive-2026-12-08-before-exact_split_index-fc1c67fe4b66.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：exact_split_index

**R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks**（已证明）：[完整证明](results/R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md)。两原有理 CM 标记的新分裂极点在实际好约化处有 w_LN|d_q，故原 p^t 除法的高度首常数由 1/2 提升为 Mordell 3、Gaussian 2。进一步任 m、任充分大分裂 r|m，找到同一 G 约化精确阶 r 的真极点 q_r，精确 d_q/w_L=u+v_q(m)、(N−⟨v_q(m)⟩_N)log q_r≤2r ĥ(G)+C；不同 r 给不同 q_r，含 q=r 时 étale 腿证明。Gaussian 最大分裂 r 强 q_r>r 且 q_r∤m，故任惯性素因子、任指数都满足 N log max(r,Q_N)≤2r ĥ(G)+C。直接排除 h(J₀)<(w_L/2−η)log p 的真实 Lattès_m(J₀) 的 split p（p|m，P⁺m<2p−1 或 m 平方自由），无 missing-character/秩前提；并给任 N 次幂×squarefree 指数及高余数补偿消费者。一般大源高度与无合适分裂指数仍未排。

根全文与 auxiliary 独立逐项复核：q=r 必为 étale 腿、真实好约化的整数深度、全实际 N、任 m 精确指数修正、Gaussian 最大分裂因子和非空直接消费者均通过；示例补 [2]G=(9/4,−21/8) 的非挠证明。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：six_marked_cm_divisor_gap

**R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime**（已证明）：[完整证明](results/R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md)。四个真正六阶标记的固定 Mordell 序列中，B_r=Z^p>1 且 r≤Dp 时，n=|εr−1|/6 的每个除数 u 都满足 u≡b_u mod h，h=ord_p(G)/gcd(ord_p(G),2)，b_u 属固定有效整数表。定向喷射的 arch 预算由 j log l 改进为 j log(el/j)；六个真实 CM 标记的纤维在 k 真同构 A，排掉负二次 twist 障碍。两个 norm-one 测试 V(uG)、V(uG+T_M) 的所有非标量 Frobenius 因子深度统一有界，由 h(k)=1 得固定模 p ordinate 表，并用精确有理反演恢复固定 M_d(Q) 点表。直接排除 n 含 B<u<c√log p 的任意除数，含相应固定同余类和光滑指数；同指标 r=p≡5 mod6 时又 h|n，且所有真除数须有界，故 h 必须是趋大的素数，t 只能为 ℓ 或 2ℓ。无需预置接触/支持数或 τ、c 分支；剩余素数阶情形仍未排，尚非 G2 全闭合。

根逐节核对原方向喷射母稿、整模型与全局图权重、fine6 中央化下降、U∘η=V³、两 ordinate 反演及固定有理群生成元；height 另独审 §§2–4。完整消费者只在 r≤Dp（特别 r=p）范围，明确保留 ℓ/2ℓ 大素数阶。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：two_local_digits_ordinary

**R2119-the-two-local-digits-and-ordinary-division-extensions-at-an-original-unit-invariant**（已证明）：[完整证明](results/R2119-the-two-local-digits-and-ordinary-division-extensions-at-an-original-unit-invariant.md)。结构结果，未新增 G1 排除：原 own-unit 残值 u≠0,1728 的每个 CM 标记至多一个 p² 特殊位，精确 R_L∈p^bB_L(Q_p)⇔J≡j*_L(u) mod p^(b+1)，其余至少 p−2 个位使两原点全局 p-primitive，含 ordinary anomalous 分支的 étale CM 补空间。p≡11 mod12 时，两原好超奇异形式群的 [−p] 同属统一 Lubin–Tate 系，唯一 derivative-one 比较下降 Z_p；由较小局地指数的实际除点域为基，另一实际点给普通不分歧 full2、pD 全分裂。另从两个只依 p 的显式 rational CM 锚点选一个与两原模非同构，得到普通 Cl(T_b)/⟨pD⟩↠(Z/p^b)^4。此普通化也适用任给 CM 点，非原像专属矛盾；不把移动类群可非零或残值比例当排除。

根及 auxiliary 全文复核；根亲读 Lubin–Tate (1965) Lemma1、Th1、p383 的有限扩张兼容，并核对 Pollack–Rubin (2004) §1 的 supersingular uniformizer −p。精确异构、ordinary étale 退化、实际全局非同构与塔内交均逐项检查；只登记结构接口。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：two_cubic_geometric_upgrade

**2026-12-09-two-cubic-cuspidal-rows-as-fourier-transforms-of-elliptic-traces**（已证明）：[完整证明](notes/2026-12-09-two-cubic-cuspidal-rows-as-fourier-transforms-of-elliptic-traces.md)。结构结果，未新增原 p 排除：两条三次 cuspidal Cartan 行仍由显式 E_z、C_z 的 Frobenius 迹 Fourier 和表示；新附 X:x³=y^p−y 的实际 PGL₂ 作用、C² 商 H:Y²=T⁶+4 及 F_p 下降，准确两椭圆商为 E16 的 D 二扭和 E4。固定点公式直接恢复同一 cubic cuspidal 角色；degree (p+1)/2 与 (2,2) 同源在允许 pole q 上整分裂。X/F_p² maximal 给 Fr²=−p，cup∘Fr 产生完美对称格，反射使 T_ε(a) 是原始投影坐标平方乘单位。由此两行同位共同单位精确等价 N 平移生成 e_C²Λ 全格（G12）；整个商的饱和、正定性和表示不可约均未证明该 N 生成，保留为明确缺口。

根独立核算实际群作用、n/2 次商与非平凡下降、六固定点迹和 maximal 点数；亲读 Stacks 64.14.4、Milne AV II Lemmas1.2–1.3/Remark1.4。原文旧 Fourier 恒等式完整保留，新结构不计 G1 覆盖，不把整极化分裂误作 N-生成。

本次实际同步：run48167530304/job148348767913 actual git pull --rebase：公2026-12-09T13:51:22Z已读f28ee7427dec702d7c52843407043d00ec16bce1，私2026-12-09T13:51:29Z已读9391770ade9dfbb4d59b4fc3bb31687670652d87；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
