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
