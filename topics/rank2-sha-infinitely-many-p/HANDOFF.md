# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1494-dd0b85d93643.md](notes/2026-12-08-handoff-before-R1494-dd0b85d93643.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1494：真实Robert首导、两点Kummer除法域及其精确次数

在实际AH-II扭椭圆单位上证明全局可整除t，原首导始终落在通常strict Mordell–Weil直线，并以R1493非零混合高度给其系数等于原Rubin二阶项；额外Sha方向存在时整个首导为零。以真实Robert范数兼容单位、χ扭及有限群导数写出两项显式乘积U0,n、U1,n，证明其联合根式域恰为同一首导两点组合的p^n除法域，次数p^{2max(n−v_p(d),0)}；Sah注入、联合Kummer满射、全部局部无分歧及实际Frobenius残余式均保留。不把primitive Mordell–Weil组合的非零域冒充原Robert单位域，也未证明d在无穷研究素数非零。[完整证明](results/R1494-the-global-robert-derivative-and-its-actual-two-point-division-fields.md)。

实际同步：2026-12-09 06:45:48 UTC，Actions run 48246291877 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **dd0b85d936433c5c464fa677e6baee756b734135**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1495：原始列塔ordinary测度、真实谱分量及全部条件消失坐标

保留原列测度与Sym^k系数证明实际Igusa U_p=α^{k+1}[α]及tame Hecke，双步完整邻接含回溯给真实中央Weil因子的projective谱；原完整旧图各落单一norm-twist轨道，固定旧纤维上每个实际等型分量等于原表的固定比例，故完整条件首阶可转移到该代表而不擅自旋转。两单位首阶为积分I²条件，近对角转动有无有限Fourier分母的定量界。进一步由真unit-mask的代数germ、复Hermitian界及Haar一致下界把全部p依赖补方向限制为实际椭圆零线；真六阶式证明H_X仅(0,1),(2,1)，H_S仅(0,1)。径向非单位环与一个实际混合矩证明任何完整条件log消失坐标都无非零shear，包括允许任意中心标量的情形。不把条件传播到未控制的old状态，也未证明无穷研究p上的首导非零。[完整证明](results/R1495-the-native-ordinary-column-tower-and-its-complete-vanishing-charts.md)。

实际同步：2026-12-09 06:47:42 UTC，Actions run 48246552061 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c71f53102e6ab82c9d22a5c7cb3fee687e3c9eb3**；相对前次已读提交，根 README 与本课题 README diff 均为空。
