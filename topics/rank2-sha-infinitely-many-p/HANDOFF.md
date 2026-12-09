# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1470-c1f6dfa45c67.md](notes/2026-12-08-handoff-before-R1470-c1f6dfa45c67.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1470：二次序导子与两原对数的算术Frobenius检测

泛端点保原全旧字符和两轴相位，在每个有限位的Gauss值均为零。primitive分子A及P=A^e给c_n=gcd其ω系数，c_n>0时Z[P_i]=Z+c_nO_K，t_n的精确Gauss content为3c_n²；因此全整数H_n的逐p整除等价于原A_p/J_w零。d_n(3+Z^n+Z^(−n))使同时(Z,X)↦(Z^p,X^p)的真正算术Frobenius与该条件等价，复单位圆仍统一收敛。纯惯平方壳的水平支分离及char0 Vandermonde另严格证明relative Euler半径损失发散；尚缺这些真实导子在无穷研究素上的深度上界。[完整证明](results/R1470-quadratic-order-conductors-and-an-absolute-frobenius-test-for-the-original-logarithms.md)。

实际同步：2026-12-09 02:31:51 UTC，Actions run 48213806478 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c1f6dfa45c673f9e12ac18129c5381442267bce5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1471：真实实圆分端点高度与两项原系数的分母

对纯惯N=p0^(2m)及q>1300N²+2、q≡3 mod4，primitive线性因子的det界和奇局部度严格排专化分子母共同整除，所有真分母仅在split K且r≡±1 modq。b的真对称保pole，区间[1,5]的Jensen势给按域次已归一的高度≥(arcosh(3/2)/2−CN/q)degF_N。真实absolute Frobenius两系数D_N、D_(N/p0)由σ_p0对齐，其分母height和至少再乘2(p0²−1)。这是同一个q的低指标全窗，未以小密度推出小半径损失，亦未忽略Norm后可能抵消。[完整证明](results/R1471-real-cyclotomic-endpoint-heights-and-the-denominators-of-two-actual-frobenius-coefficients.md)。

实际同步：2026-12-09 02:31:54 UTC，Actions run 48213806478 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **af355b4e708e21d0b5d90891c765b576b1849965**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1472：真实零中心非零质量截面与七、十三的完整读数

两处分离λ投影构成真实D12不变G，M=−M_A/12非零、原J=0；(wc)^2=−21给三态原J=(1,−1,0)log(z7)M。完整7相位的X7精确消一个自由参考J，留3J_+−δlog(z7)M_A/12；左边未被原坏条件迫零。原13奇角的四个primitive12逐个中心乘积非零，Hecke域恰Q√3，不能删除或当有理椭圆twist。全部7/13好球有明确代表，旧格真降60维；7全8邻无λ只消完整study投影，n-even仍逐inverse角色抵消J_+。[完整证明](results/R1472-a-zero-centered-original-distribution-and-the-complete-seven-thirteen-readings.md)。

实际同步：2026-12-09 02:49:02 UTC，Actions run 48216046816 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4234f33189864923cd62f3b7d5944d2e7f4cddd1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 02:49:05 UTC，Actions run 48216046816 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **05161c8443ff18e5420d78fabdca013f0e027485**；相对前次已读提交，根 README 与本课题 README diff 均为空。
