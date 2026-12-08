# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1406-5d7f934942df.md](notes/2026-12-08-handoff-before-R1406-5d7f934942df.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1406：第三固定秩二曲线的完整原旧行与三角正型比较

加入经严格下降及独立点证书核验的固定E225；逐处证明其原2、3、5旧向量和degree90实标架。D×E324的完整27点正型比较恰为(−20000,225)与(−200,22500)两产品，三条参考均真rankzero；两轴分别只读原D′与E225。保留相同物理位、primitive90及signed/ordinary控制，给第三整通常Sha主部的原首位充分判据，跨无穷研究素数的非零仍未证明。[完整证明](results/R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md)。

实际同步：2026-12-08 12:21:52 UTC，Actions run 48058841963 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5d7f934942df0a206fa824a506f2fda02df25853**；相对前次已读提交，根 README 与本课题 README diff 均为空。

正式登记回执：run35=48058841963/job147451310975成功，R1406正式提交8b1954990649e02efbcf59840e4cfc995e9e78d7。最后实际pull为上记12:21:52 UTC；两README保持已读blob b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。前次原生断连的未发布补丁与恢复步骤在本页归档链中，尚未删除或丢弃。

三条固定秩二曲线现为D=E−648、D′=E−200、C=E225；54曲完整精确证书见[原表](notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md)。R1406的全部有限归一、原位平方及signed/ordinary通常Sha比较已付；三条原首位是否在无穷不同素数不同时为零仍待证明。

已完整合入R1406同号补篇（0063dec909f5db05a22455e86882d63a16b289ea）：第三曲degree10真vacuum、degree90整行、同一旧R标记的Wronskian、完整三挠角投影与六sigma因式分解。新六因子为3δ、2δ、2δ、5、2+3ω、2+3ω²，重复2δ核必须保留。根手推的整数多项式为X(X+1)(X−8)²(X+4)L Ψ5(7X²−4X+16)，degree14、首项35z6；global独立Actions48060219713/job147456098172成功，根实读日志；两个整截面有理展开至z252相等、degree90即证全局恒等式；13素数的三原j_(p+1)/p均另以v坐标双验。全文与[完整CI证书](notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md)已入正文，未以有限素数表代替无穷非零。

最新对齐边界：E81/E324的原参考vacua构成H⁰(O(2O))的两真实基；两轴在这两个基上分别落到同一D′行和新的225行。第三Wronskian恢复到相同标记后给x、1、−2y/x三种局部试验，但更大的双点极空间仍缺偶分量1/x，而且两轴的覆盖参数与图权尚须逐项对齐。不得由完整小空间基或非零Wronskian直接断言原Serre拉回类非零。

### R1407：固定三挠点上的两原整Serre类与完整双覆盖去极判据

在完整degree2原测试空间上精确保留两个degree360轴及12、−6真实缩放；其Serre对偶由同两固定三挠点的整主部给出。最高极相消，p极由真实f^p消去，全部余极经固定二重覆盖化为两个严格充要条件。修订源说明早期漏6且逐式重算；非零极项不冒充类非零，原两类在无穷研究素数不同时消失仍待证明。[完整证明](results/R1407-the-two-original-serre-classes-at-the-fixed-three-division-points.md)。

实际同步：2026-12-08 12:56:16 UTC，Actions run 48064741542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d3f75376e751affb1941bcc75cf2d5f2c595503e**；相对前次已读提交，根 README 与本课题 README diff 均为空。
