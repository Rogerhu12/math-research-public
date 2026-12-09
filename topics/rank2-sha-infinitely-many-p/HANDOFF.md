# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-RR1534-supplement-7bb3b3a03b56.md](notes/2026-12-08-handoff-before-RR1534-supplement-7bb3b3a03b56.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

实际同步：2026-12-09 13:29:21 UTC，Actions run 48312781336 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7bb3b3a03b561b9a51393ec33394eb525dc1a9f7**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1534补证：原division域的高阶Fitting理想与整个通常主部有限

在较小的V_n=K(E[p^n])上，真实物理类群商对偶于严格Selmer，并有elementary divisors S_n^{1+b}⊕D_p[p^n]，其中b是通常Sha主部余秩。整个通常主部有限等价于某层Fitt₁非零，也等价于Fitt₂非零或length<3n；有限时稳定Fitt₁=(p^{m_p+log_p#Sha})。给出保留可能非零有限Sha的判据；未取得无穷研究素数的上界。[完整证明](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)。

实际同步：2026-12-09 13:29:29 UTC，Actions run 48312781336 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e48dd9dd3ae68a554317224594aa248c6ceabaf8**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1535：两个固定构造读取原ordinary Mellin四阶零

对同一完整648点原G构造K(Z,W)上的固定Gauss方程及Q上的固定Bernoulli标量级数。任一充分大ordinary p处，两者各自整性均与原C_p在X=0有四阶零等价，不需Artin生成或非Wieferich假设。Gauss方程在inert p的半径损失O(p^{-2})可求和，复加法坐标为1/8阶整函数，但有移动水平分母；标量Bernoulli级数确实消去周期和Euler因子，却是Gevrey四阶、复收敛半径零。任一原ordinary非整性足证整个通常主部有限；尚需这种研究p无穷。[完整证明](results/R1535-two-fixed-tests-for-the-fourth-order-zero-of-the-original-ordinary-mellin-transform.md)。

实际同步：2026-12-09 13:29:31 UTC，Actions run 48312781336 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **28806a327d400b7c70d8d75d6d074a972fa0490b**；相对前次已读提交，根 README 与本课题 README diff 均为空。
