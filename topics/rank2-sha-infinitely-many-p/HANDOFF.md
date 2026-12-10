# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1593-supplement-24ed21c07591.md](notes/2026-12-08-handoff-before-R1593-supplement-24ed21c07591.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1593补证：An integral normal basis and exact opposite Fourier law

反向射线半局部整正规基给原商真迹对偶及二重差分整性等价，所有本原傅里叶值的两标记关系精确保留原导子相位。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 11:50:31 UTC，Actions run 48539398805 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **24ed21c075918cdc60fae0da07774fde5d76e31d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1591补证：Normal bases from the same fixed Rankin second derivative

原固定非平Rankin包的系数共轭，在普通研究素数的二导给局部正规基；惯性平方根在相应符号空间给正规基，平凡分量仍缺。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:50:33 UTC，Actions run 48539398805 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f3c53b72c742ff812a300c615118fa38319ca6fb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1595：The rank-zero companion with the full original residual Selmer group

在p≡−1 mod360的相对密度一素数上，权二共轭残表示的指定伴随中心非零。以两条自灭线和奇偶性得原Sel_p等于其有限BK群的p挠，尚需在无穷p把该维数压至二。[完整证明](results/R1595-the-conjugate-residual-companions-of-the-original-curve.md)。

实际同步：2026-12-10 11:50:36 UTC，Actions run 48539398805 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4c6d7abc47132958a67984996351093c7dcc87fc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1595补证：All large primes in the two progressions and both original local lines

去掉除数条件：所有充分大p≡−1 mod360都适用。普通p≡1在非反常条件下伴随恰秩一，换自灭线使原Sha[p]的维数等于伴随有限商p挠维数或少二；参考的有限商为零。[完整证明](results/R1595-the-conjugate-residual-companions-of-the-original-curve.md)。

实际同步：2026-12-10 12:01:01 UTC，Actions run 48541159428 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **81f4f91a8e6bd5f01b9070cd9cd808b069e9e314**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1593补证：An unweighted trace on just the opposite p-isogeny

首阶真实对数位化为单独反向p同源非零核上的无权迹，不用二层点，且同一相对变换给全部0至p−1次矩。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 12:01:04 UTC，Actions run 48541159428 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **743fcee2d13e3453f0f306fc003e2af60a4f3f94**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1593补证：The native first digit from special-fibre data alone

完整首位仅需长度(p−1)/6的特殊纤维代数、两个度O(√p)的CM除法微分与固定原多项式。不再需要Fermat商或Witt提升。[完整证明](results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)。

实际同步：2026-12-10 12:01:07 UTC，Actions run 48541159428 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5cbdbe649f33bdcaaa41c960cb7dac3e6ed2d44f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1591补证：The true common elliptic summand and vanishing of the diagonal

三权二张量有原曲线为共同直和因子；全局符号和局部三线性条件迫相应不定四元数曲线的对角投影为零。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 12:01:10 UTC，Actions run 48541159428 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5290873e384fdbf51ca9a4bd8ee99dd003a75405**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1596：Finite linear ray sums and one simultaneous graph moment

任意固定维数、任意普通射线加法子群（含非自由）归一化全和仅取有限个数。原C与V的同一整斜率表一阶矩同时给两个素位的精确分母，逐位不丢归一。[完整证明](results/R1596-finite-linear-ray-sums-and-the-two-prime-graph-moment.md)。

实际同步：2026-12-10 12:01:13 UTC，Actions run 48541159428 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6574a4fe8bc6c0f5bc0e92436b3230b574e2194c**；相对前次已读提交，根 README 与本课题 README diff 均为空。


2026-12-10 UTC，本地协作部分克隆在 12:10:46–12:14:29 间完成 git pull --ff-only，已读 d63559263df96a3c3e0f8cc0bf199a5576692c93；根 README、本课题 README 内容哈希与已读版本相同。12:10 起小文本通道一度限流，主终端重连及失联期间保留完整证明；随后恢复时逐条推送。

当前直接入口：固定倍数 L 的 n 次幂模形式在所有充分大 p 的 r_p|n 时，至 1+v_p(n) 层与原 Selmer 群整相同。以全部全局 H² 矩阵的奇数位或原除点域类群的奇数位恢复整个群。任意一层 b 上，原严格类群商的第三大指数小于 b 就证明该 p 的整个通常主部有限；仍需无穷个不同 p。新源见[同权比较](notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md)、[原类群](notes/2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md)。
