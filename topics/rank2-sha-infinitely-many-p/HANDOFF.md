# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1581-supplement-d5cf806a11ea.md](notes/2026-12-08-handoff-before-R1581-supplement-d5cf806a11ea.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1581补证：Synchronized divided power blocks and a polynomial bound for the actual lower capacity

把最近极圈约化成真分式，q幂截断的除幂代数乘法秩至少0.49M。对固定L全部支撑素数用同一列m，故在小公因子的大惯性q处成本≤4(τ+1/(q−1))，原下容量至多为L的固定幂。尚高于所需阈值。[完整证明](results/R1581-the-first-wild-layer-at-prescribed-inert-angles-and-the-original-hankel-ideals.md)。

实际同步：2026-12-10 08:42:00 UTC，Actions run 48507052542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d5cf806a11ead2d513dd8047643fbe84954c1f82**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1582：The second wild layer of the fixed curves by a paired projective lattice sieve

充分大p、任意环类tame、全部order p²野角色，正号即原225和5625各自中心非零。临界范数p²将两个粗糙理想相乘，逐模方向在长格行筛，另付有序分解、平滑例外和双截断。故原split首活动h≤2；惯性平tame第二层负号，仍为h≤3。[完整证明](results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md)。

实际同步：2026-12-10 08:42:03 UTC，Actions run 48507052542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **89a06b72eb214ee621883b7c4d6946e53134f060**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1583：The anticyclotomic lift and exact cyclotomic Bockstein of the original prime unit

对split p>7，d=v_p(π̄^{p−1}−1)−1，原v₀的p^d倍有实际反圆周全塔范数提升，cup回原barT；圆分无非零倍提升。n>d时j=1+(p−1)p^{n−1}的负H²为阶p^{n+d}循环群，原Bockstein生成pⁿ挠。未由单杯积推出整个严格群维数。[完整证明](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md)。

实际同步：2026-12-10 08:42:06 UTC，Actions run 48507052542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1604dbfc1fa0d616e94b5ba86f3bbe3628dfc5c1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1584：The actual child masses and the auxiliary poles of the inert angular ratio

原奇层每个父盘的子质量差属于固定旧域，全数组的精确共同分母是原商分母的收缩。相对分母范数任一正外素指数e给s≥ceil(p^{n−1}/e)，单一一次极即全父活跃。尚不知有界指数是否出现。[完整证明](results/R1584-the-physical-child-masses-and-their-actual-rank-defects.md)。

实际同步：2026-12-10 08:42:08 UTC，Actions run 48507052542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0db3e31b33825f14b80b6047b718c4b56b34a376**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1582补证：The negative tame elliptic unit line and exclusion in every original Hankel size

大惯性q的允许非平tame θ若目标L′非零，特征零二变量CM主猜想及strict零给本地原单位类非零。负号奇层外积为零，正号偶层Kato与Yang比较给同一真F_i²倍，故原比中心阶≤0，原J_m(L)每个尺寸排除此素。[完整证明](results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md)。

实际同步：2026-12-10 08:53:41 UTC，Actions run 48508961660 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **beaf081f855de35f6e4f9c656bc103c94e727cf1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 08:53:44 UTC，Actions run 48508961660 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b75c267dfff87eefae41c54b7093c692f3965717**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1582补证：A shifted prime average for the actual negative tame derivative and both positive orbits

任意固定b<1/3，g|r且6|g、g≤q^b，各阶r/g的tame轨：split有中心非零，惯性有一阶导非零。移动分裂素理想消去E₁权中log除数；未配对的全是共轭素理想乘原始方向。合负号及普通比较，两型小公因子处所有尺寸皆排除。首野正号非零范围另扩至任意b′<2/3。[完整证明](results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md)。

实际同步：2026-12-10 08:53:47 UTC，Actions run 48508961660 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d018d0b655e42b9081fe0e4f21ddd82d0cf6b08a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1583补证：The canonical anticyclotomic Robert derivative in the original obstruction

用Bullach–Hofer的反圆周公式和真正p-only Robert值，a=t k，k₀=−(91²−1)ℓγ(π̄)[v₀]/6。结合旧648标第二因子得指定除元的原barT杯、共同CM标记双Siegel符号。未由标量非零推杯生成。[完整证明](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md)。

实际同步：2026-12-10 08:53:49 UTC，Actions run 48508961660 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9fad99cff9b32c460bcb7abfeaeb36ac4ccb472b**；相对前次已读提交，根 README 与本课题 README diff 均为空。
