# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1484-6945ba594378.md](notes/2026-12-08-handoff-before-R1484-6945ba594378.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1484：两有理点的混合高度非零与原225普通有限性的精确判据

明确CM普通高度的理想项与theta局部项；在E²上用非退化交叉极化和刚性化cube构造真代数半阿贝尔扩张。若b_p(δP,Q)=0则theta值代数，σ倍点和ω对称给扩张平方中两代数点；p-adic解析子群定理及非扭扩张类矛盾，故每个良好split p>5该混合高度非零，原反循环MW高度非退化。补齐两one-sided Leopoldt与Perrin-Riou阶数公式，得原J_w非零当且仅当整个通常Sha(E225/Q)[p∞]有限。尚未证明无穷研究素上的J_w非零。[完整证明](results/R1484-the-nonzero-mixed-height-and-the-exact-ordinary-finiteness-criterion-for-e225.md)。

实际同步：2026-12-09 04:45:59 UTC，Actions run 48230919484 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6945ba594378d0a344c9e695a8b5b37721893f14**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1485：原225曲线上的除点范数与正权Hamilton系数

原V_N是E225上g=−x/y的完整有限有理函数比值在原点的刚性化值；保δI而非δq的标记、全部24生成元与Robert常数，证真除点范数。六次对称的高权harmonic theta来自所有整壳，primitive去content保d^k。惯p的真实积分Lubin–Tate坐标与p除点trace给pb_(p²−1)≡1，进而(1/p)U_p²Θ_(p²−1)≡−12A_p/δ·f300^(30p) mod p，含p³和更深层的准确消失。高权迹与原native A是同一读数，尚不推出无穷p非零。[完整证明](results/R1485-division-norms-on-e225-and-the-native-positive-weight-hamilton-coefficient.md)。

实际同步：2026-12-09 04:49:04 UTC，Actions run 48231289301 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **be6a6edb9f9502b980e3a82edb519d0ace177f61**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1486：两个非零对角环质量与完整普通平凡线

在π1296=π−48完整12维三型中精确求单位固定平面和δ的两线。全平凡toric线因determinant genus在整个split研究树（含parents与有限characters）为零。改为χ−2∘N的深2真自对(E6,E6)与χ5∘N的第一5自对(E−6000,E−6000)，逐项norm8十二影和norm5六影保完整相位，得到质量−3(1−α^-1)^2与2δ(1−α^-1)^2，native J均因真j正号而零。所有norm2/6最短移回原225时三处δ号不合，深2donor也不能被单一移位塞回第一层；有限加权全移位的消尾仍待解决。[完整证明](results/R1486-two-nonzero-diagonal-masses-and-the-complete-trivial-ordinary-line.md)。

实际同步：2026-12-09 04:52:52 UTC，Actions run 48231752567 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **86ba8edcffdac357a8a260f05160b4236a442a24**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1487：原普通Hamilton对数的双CM族投影与固定射线上的几何类

任意good split保全部旧左移周期和中心化log，两个真输入列消元为双p删除unary族的同总权差导，Vonk/Hida普通模保证真超收敛；精确投影为48α^(e+1)(1−α^-e)J_w fα。独立于J未知，Hurwitz单位及全局toric Fourier给固定两个cuspidal权一角色，三伴随中心值全非零；至少2/9有理素数满足Castella真实regular假设。在该集合上母类非扭、指定κ_p专化非零恰等价原J_w非零及整个通常Sha主部有限。密度只数适用素数，母类非扭并未证明κ_p在无穷研究素非零；仍须实际专化非零或非循环互反公式。[完整证明](results/R1487-the-ordinary-hamilton-logarithm-in-two-cm-families-and-a-geometric-class-on-a-fixed-ray.md)。

实际同步：2026-12-09 04:59:50 UTC，Actions run 48232594316 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e316b20fd60f74be9064ac04f302238ff98ec67f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 04:59:54 UTC，Actions run 48232594316 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b0286292715077667284fd16a147aa6d5a012835**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 不可变全文复核、推送回执与继续工作（2026-12-09 05:07 UTC）

R1484最终源 f2f246295b7efdaf8866651fb9f55aeb19f3789a（18902B）、R1485源 04c15cd83256ed5244e3f88c20655e7ebca8370c（15741B）、R1486源 7003bfbec7389bc496d5c55b0d218e0359d68c17（13751B）以及R1487最终源 4d038164132d4c26eca252dbf100998e7b73b364（27625B），均完成root及三个peer的完整独立审读。R1484最后三句Leopoldt补充、R1487唯一AIP书目更正均已逐字核对；AIP应为Le halo spectral，Vonk的Theorem 1.1、§1.5及Proposition 2.1已直接核原文，不依赖误引的Siegel论文。

R1478–R1487的已登记正文与各自完整源已核一致（仅正式目录的相对链接作相应重写），完整Actions日志均已核。最近正式提交：R1481 ed85461e4f8ecfc424a5afb39f40580d807abe53；R1482 c4a46fa15f177fcd118b1af578b5ca60ea1c0596；R1483 c7ee783a1b3c49728d9f9d281d6e7753b94344eb；R1484 a7b66f6118d5e75d6a3d28423588722e5ef55e16；R1485 eb6d0617d6fe052e5eca82c0523ac7c1375daa90；R1486 e1bf7ddfbbf769b1701d4bf766c575a0f422c808；R1487 36830ae524ab73cf4162e0b59d63984ed3b7a736。对应最新job为148035313587、148041365039、148042258087、148054215940、148055490589、148057039137、148059877219。R1487首次push遭main前移拒绝后，日志确认实际pull --rebase、重新检查两README、正常推送成功。

最后已核实际pull为上列04:59:54 UTC / b0286292715077667284fd16a147aa6d5a012835。两README的已读blob仍为根 b9484a599d60e395cafa7258690df32bca330fc2、课题 b886e004cde6a04de19351954aca986d939db3bb；每次实际pull的差异均为空，回执全部在本页及归档链。继续按至少每小时实际拉取与每次比较执行。

open旧全文已完整保存于[前档](notes/2026-12-09-open-before-R1484-93f20194e93e.md)，当前open约12KB，已把R1484–R1487和真正未决原非零置前；GAPS保留全部旧公式并补新前沿。旧结论不重做，旧未决命题也未被删去。

当前并行工作：literature与global在完成V4权一真实可见输入及第二虚二次CM族的整篇源。已发现必须保物理Y槽和系数2；把它换成X槽后得到的“第二反对称切向全消”不能用于原输入，尚未发布这种错误断言。实际新分层的未投影系数非零仍须经过原普通、原$\pi_{300}$投影，不能以首个$q$系数非零代替。global同时核对真正能算$\kappa_p$比例的互反公式，凡预设Selmer维二或只在高派生层作用的公式仍缺本题输入。

audit继续完整旧算子控制。近对角$6r$精度与更大Teich精度本身不能跨过真实有限character障碍；改用同tame轴差后的有限群环插值已把问题定位到$(X^{p^n}-1)S_n$的原点质量。正研究非交换旧算子对该项的作用，保实际辅助旧深度与所有$p$分母；单一ordinary Hida分支的固定level控制不代表companion分支与升模extension指数已经付清。root继续校准原除点范数、混合高度和几何类的同一标记。

环境：2026-12-09 05:06:45 UTC原生终端重试仍报selected environment unavailable；保留恢复工作树 /workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717。GitHub接口04:18:34–04:39:22 UTC曾限流，04:39后恢复；期间继续手推，未把故障当停工理由。所有数学程序只在Actions运行；接口仅保存已核小文本。05:06:45 UTC复核私有QUEUE（blob a3b0a2a8ed8cb895202efd3b95a6ae4ab51dd5f2），本课题仍为“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）；已迁至 math-research-public”。

主目标依旧是固定曲线、无穷不同研究素、整个通常主部有限。当前继续实际非零论证，不把上述判据或阶段登记作为结束。
