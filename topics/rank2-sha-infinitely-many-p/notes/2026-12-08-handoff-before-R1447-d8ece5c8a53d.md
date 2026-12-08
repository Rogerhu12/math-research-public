# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1444-supplement-e5b0d77c9fe1.md](notes/2026-12-08-handoff-before-R1444-supplement-e5b0d77c9fe1.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1444补证：两个固定Euler乘积的精确惯素半径与真实分裂损失

从原完整乘积构造F、G，在每个好惯素处原导数为零恰给半径至少一；若赋值为ν，两个半径分别精确为p^{−(2+1/(p−1))/p^{2(ν+1)}}及p^{−(2+1/(p−1))/p^{ν+1}}。两者有复单位圆自然边界。固定权一theta的变层Petersson范数给所有分裂赋值O(N^{2/3+ε})，从而F在分裂处零点被排除，且原private primes强迫分裂处log半径损失的和发散。没有把该损失忽略成全局容量证明；无穷研究素数的原导数非零仍待证明。[完整证明](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)。

实际同步：2026-12-08 21:39:55 UTC，Actions run 48167620312 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e5b0d77c9fe1a1407418c7a9af4ea4ca3b9c1d52**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 已核正式提交与当前继续点

根已读run48164178214/job147824433714完整日志：R1445在8097bcbafa8201f0f59e3c6fe1faf19279594b8d正常推送，R1446在f338e92054367bad53aadcd13b01b41d5cc638e8逐条推送。两次真实pull分别为21:21:17 UTC读8c6b2253d20bf8a19b143a0d5d0bca545888f86c、21:21:21 UTC读8097bcbafa8201f0f59e3c6fe1faf19279594b8d；根及课题README diff均空，完整回执仍在上方逐字归档。

R1445源blobffce7149702c61e90628ea6ab01e24c8bfdc18ab（24421字节）、R1446源blob8bdef437ee4ec63954ebe5e89dbd40e70f54ff21（15535字节）均已由根及两独立复核者全文核证。前者付清固定进列中每个固定纯深的密度一私人分裂除子，不能升级为固定研究素数的全深同余失败；后者付清真实原积分变化的有限首阶，中心值仍未知。

R1444 Euler补证源提交8ebba998c8627d4f1d113b371838f493940df141、blob4c6a3bd364849abb46800a82e635915f5e942b69（9646字节），根完整读取immutable源并核对SPY Theorem12及其范数归一，两复核者全文通过。正式补证635485cb8e7706c5a3ad59cc77a54742a443f5bb；根完整读run48167620312/job147836648496日志，实际pull与已读README基准为上方21:39:55 UTC的e5b0d77c9fe1a1407418c7a9af4ea4ca3b9c1d52。**下一次实际pull最迟22:39:55 UTC。** 已读根README blob b9484a599d60e395cafa7258690df32bca330fc2；课题README blob b886e004cde6a04de19351954aca986d939db3bb，未变不重读。

21:23出现GitHub403后全组停止API，手推继续；21:38根单次探测恢复，随后集中读日志及源。原生终端21:38:51 UTC再试仍明确unavailable。当前工作树/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717，持续退避重试；没有把API读取冒称git pull。实际拉取和正式结论正常推送由部分克隆Actions执行。私有QUEUE此前已核为本会话进行中。

open已逐字归档为[截至R1444原页](notes/2026-12-08-open-through-r1444-b7b7c46f4aec.md)，随后更新到R1446及Euler补证，当前29563字节、blob48ed5a19f5111c29cf8d223173b522793846939d；results.md为93594字节。继续新增须先保持open约30KB、每Markdown小于100000字节及HANDOFF小于10000字节。

尚在逐式审稿、未登记为定理的工作：global从完整两标记flag空间的概率范数和全cuspidal Hecke谱建立split且$\ell\nmid N$时平方根赋值上界；又以保留惯部分的稀整数序列排压缩G的分裂位亚纯零极，拟结合R1445量化其损失。lit构造同一辅助split素数第一层的两个真实标记和完整有理滤器，保留旧位与全部角角色，试把原中心值与有限谱算术限制直接比较。audit复查R1412原两行、三行Hermite行列式能否进入真正共同二变量截面的混合微分；单行次数校准不等于一个额外Lie方向。根核定R1412惯性修正必须同时含阶乘项与binomial项。所有已证结论仍未给主目标；继续证明原完整导数在无穷不同素数处非零。

### R1444补证：两标记线的平方根界与压缩乘积的亚纯半径损失

完整有限flag空间中两端概率范数相抵，所有一维范数字符被真标记差排除，给ℓ∤N时原split赋值的统一平方根界。压缩G在保留惯素部分的稀序列上有次指数对数导数系数，最近零极与Vandermonde排除单位盘内全部亚纯零极；Taylor半径低于一时亦为亚纯半径。R1445纯p²私人素给其分裂log半径累计损失至少√Y/logY，保留全局代价，未给惯素原导数非零。[完整证明](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)。

实际同步：2026-12-08 22:00:06 UTC，Actions run 48169239183 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bf15e59ada5f8e5f7b152cf426845b32b30e9c23**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 22:00:11 UTC，Actions run 48169239183 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d08a1ad9a894d12d583d967bc5f01b9a6a353a47**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 22:00:19 UTC，Actions run 48169239183 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9ad83d3407bfdc5c000bfe5c7927d90227b4315c**；相对前次已读提交，根 README 与本课题 README diff 均为空。
