# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1475-c2ca3741f304.md](notes/2026-12-08-handoff-before-R1475-c2ca3741f304.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1475：原Hamilton除点数首残余与两有理点的精确校准

fullold正射线保Hamilton/E400及quartic/E−1800两原参照。k≥3h时两表c1无条件被p^h整除，坏情形二阶index≥ceil(h/2)，正号充分门由6改4；k≥4h给c1²/nℓ≡C_iB_i·原E二阶Robert值mod p^h。全部24生成元及右λ例外零权给自身Vℓ的真指数D_H=24s c1/δ；再接R1452目标层，D_H²/nℓ≡C_H,p bℓ²到h−b(p)，usual无限则C=0、有限则v(C)=v#Sha。深CM/Kummer射线有bℓ单位，且nℓ/y²≡3模p^(2h)，故3C是有理p进平方；仍须跨研究素证明C非零。[完整证明](results/R1475-the-original-hamilton-residue-divided-by-the-point-count-and-its-mordell-weil-calibration.md)。

实际同步：2026-12-09 03:08:30 UTC，Actions run 48218560517 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c2ca3741f304d428a45249aae89adb1c4b78758e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1476：原本原系数格与其环类的精确阶

primitive系数的两行Smith因子为(1,Δ)，局部unit pivot给M=x(Z_p+p^rO)，幂content精确为min(v((x/xbar)^e−1),r+v(e))，同阶因非恒首约化不能抵消。原左μ6全轨给真F=A/Abar且A=B^6。惯壳系数格I_n=M(A)+nO是proper可逆O_n理想，其环类是同V_n的各局部norm-one值模全局diagonal μ3；pure n=p^(2m)的平方类阶恰p^max(0,m−v(A_p))，非零原导数等价于这些阶无界。普通CM除点field读取是linear，尚须原affine MW方向的额外关系。[完整证明](results/R1476-the-primitive-coefficient-lattice-and-the-order-of-its-native-ring-class.md)。

实际同步：2026-12-09 03:39:19 UTC，Actions run 48222483279 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **491b55673077f783b5a0583bfbf6852a83d6a497**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1477：混合Hamilton壳的两个真端点与同一个环类

全部24生成元给F_nℓ/F_n²的真Gauss约化Vℓ^c(n)，c(n)保每一重复素幂的primitive Hecke减项；两端完整群环含右λ/λbar例外列，安全坐标处分解P+=cΘ+A P+、P−=(A+2)P−，故真V_nℓ=V_n²Vℓ^c(n)。原系数构造proper可逆分式环类同时读取p^(2m)与ℓ，两分量阶精确保留aℓ−2和c(p^(2m))损失。固定多壳raw残余可由不同私素独立Kummer指定，但减去2d(V_n)后仍同原C_H,p；局部p主ambient直积不额外强迫C非零。[完整证明](results/R1477-two-true-marked-endpoints-and-one-ring-class-for-the-mixed-hamilton-shell.md)。

实际同步：2026-12-09 03:42:21 UTC，Actions run 48222865551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5ca8e96b3a3a2807353ab8a903815a21fee80c5b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## Root 复核与恢复回执（2026-12-09 03:44 UTC）

R1473、R1474、R1475、R1476、R1477 的全文、四方复核与 Actions 完整日志均已逐项核实；正式正文除相对链接正规化外与不可变源一致。R1475 正式提交 a42463f158042c924c5b009706157426bedf4e50，R1476 为 34bf8e78ba7fcacac3c062372f95b3976c63e647，R1477 为 1f06c6420dc4a0bf7f9802281f0a1a87f5fbc751。最新实际 pull 与两 README 差异回执在上方。

03:14:37 UTC 起 GitHub 报用户速率限额，统一暂停各 agent 的 API；03:16、03:23 探测仍拒绝，03:38:19 单次探测恢复。其间继续手推与缓存全文复核。03:38 及 R1477 请求非快进时再次尝试原生 git pull --rebase，终端仍报 Selected environment unavailable；随后读取新请求 blob，退避重试推送成功。注册工作流继续执行真实部分克隆与 pull，没有将读取 API 冒充 pull。

已完整核准并排队：指数一的积分值格及真 Hecke 递推源 f16aa7380c4d558dff3745b595d7a671b2e55d9c（15121B）；固定 E1296 一阶角矩非零和五进无界频率源稿（22143B）。全旧 split 射线的坐标对换又严格去掉 R1477 端点的安全坐标限制，并给完整辅助素幂塔，另稿正审。未提交的“全旧射线上非零私素塔”推测已撤回：精确对换证明该射线的所有原 V_N 赋值皆零，R1442 私素须在别的旧射线。所有这些结论均未证明跨研究素的原 C_H,p 非零。

[两额外候选的非挠点](notes/2026-12-09-nontorsion-points-on-two-additional-hamilton-reference-candidates.md) 已推 5c519cb4d30d585a6f8bf766440bad1897b14de6 并全文核对：E80、E2000 各有显式非挠有理点，故不能把 (1125,80)、(45,2000) 用作两中心值非零的参照。继续实际两点 Kummer 与联合 2/3/5 标记变换；不以非原分支的非零角矩代替题目结论。

### R1478：无需取幂的原Hamilton分子与两种真Hecke递推

实际值格在Z上张量精确保留帽根单位，D_m=H_m/H_(m−2)无torsion损失。真球递推末系数p，杀完整残余用末系数1的Q，其unit-root响应(1−p)/α²仍非零。所有偶惯深V_n本身≡1模p，左μ6轨给每个原G_n精确primitive A/Ā，故直接c=gcd虚部系数、trace content3c²，不再取六次或随n增大的幂。rad(n)^8及原odd mask给全n与pure塔等价的两原导数零测试和同参absolute Frobenius式，原几何次数O(n^(1+ε))；还须横向content/非零输入。[完整证明](results/R1478-the-unpowered-hamilton-numerator-and-the-two-hecke-recurrences.md)。

实际同步：2026-12-09 03:45:14 UTC，Actions run 48223229927 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e65991393b1d7677815dd29e1d9f5093dbc8e7a6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
