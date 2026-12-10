# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1570-e2a4ea4dd70b.md](notes/2026-12-08-handoff-before-R1570-e2a4ea4dd70b.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1570：The fixed tame weight-two Hecke component of the original first derivative

全部原primitive右核矩在全q系数上降到一个固定tame weight2空间及其p退化，精确支付非本原项 pV_pE_{L−1,c/p}。全精度有界近似给char0真实−p谱块，原F′是其指定q¹坐标；固定newform表中精确条件a_p(f)=0、εχ_f(p)=1，Eisenstein排除。向量仍由原p层矩决定，未得无穷非零。[完整证明](results/R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md)。

实际同步：2026-12-10 03:14:32 UTC，Actions run 48462791507 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e2a4ea4dd70b6dadd5de46cd366781f22fdd0336**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1570补证：Exact finite CM moments and the 108 old norm-one coordinates

完整旧evaluation上的惯素Hecke平方恒等迫全部实际even整数矩已在level3·180²的K-CM weight2空间；中心lifts给整等式，odd E整条零，故全q归一极限无p退化。原input还是真Serre weight2极限。108个固定norm-one旧坐标L_p(a)中原F′精确读L_p(1)，向量随p的值仍未证明无穷非零。[完整证明](results/R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md)。

实际同步：2026-12-10 03:21:15 UTC，Actions run 48463669631 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **24e55a1d0244665cb738ce8c97ebb3eaaae77176**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1569补证：The scalar old theta trace and a global polynomial primitive for the native residue

完整旧ray上真Aπ/π为μ6标量。全Cartier修正后得唯一affine primitive F=xyF0(x³)，极阶≤90p−7；分部消去Witt截断但保完整trace B0（次数15p−2、首系数−5H⁸⁹）。原y的两项真有理微分仍含Qc的增长移动根权重，固定旧标的单位项不能替代全部留数。[完整证明](results/R1569-old-torsion-traces-and-full-frobenius-germs-of-the-native-theta-section.md)。

实际同步：2026-12-10 03:21:18 UTC，Actions run 48463669631 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5ef0d340bded4ba7ce7772415c28bca70c2edaa5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1564补证：Split-axis divisors and rank-zero members of complete translation families

付完整原compact角色和旧位比较：E225在13的quadratic completion有固定rankzero E494325；E225及E37各自19的两个cubic completion至少一条中心非零rankzero。原轴除子计数还给分别7/13/19全正秩需degree≥78、完整13×19联合需≥930；已知非零旧jet不能无证转为全秩二有限族端点。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。

实际同步：2026-12-10 03:21:21 UTC，Actions run 48463669631 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fe877624ba59c8aff95e3bdedf8a10da3aa0d557**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 03:34–03:43 UTC 原生同步、逐条推送与完整谱校正

2026-12-10 03:34 UTC，marked-cm-0334 原生部分克隆实际 pull 到 **1922f7e50a2889cbfa51d0ddb7a4b1f1addd6b13**；根 README 与本课题 README 相对前已读提交均无差异。根工作树于 **03:35:52 UTC** 实际 pull 到 **0053372ad4da0b08471f65848b9aba1d8e316b22**，相对已读 1063c70 的两 README diff 均为空。

03:39–03:42 UTC，根接管上述 marked 工作树逐条推送已完成源，遇非快进立即 pull --rebase；各次已读 origin/main 依序为 **c8a97ce9ab7e258786171ccb38e4897bf42abcb1**、**26bc25ed1e816d068fdd9222289a4c8f9b8a2589**、**bffd3b7d8b7b594683e4dc0332692f4935e9a41f**、**ca02f28217ac0d418a0fba97e7c6f5e1a05005ef**。每次立即检查根和课题 README diff，全部为空；两完整源最终分别正常推 **9f0444dc97499e9935343869a5a2a557251616d9**、**5eb3db47bf4b90c5805c519956140a4e3237f848**。随后从 audit bare fetch 被 Killed，未拣选其两个提交；终端再次离线后由保留正文经 App 分别发布 **67e5ca2f19c387c9c8caf044efaed06a328c39f7**、**0ecf28d38b9d2d46a32a39180e884d6f15f8648e**，不得重复拣选。

完整谱校正已直接写回原源 **ed86dba27251763979a811108255c084dd80a444** 和正式 R1568 **a64711452c2fb843aaf6f9e61ae67454c028c281**；单独校正说明 **8233a36101e608463c3d629927f3039bde29b4a0**。必须区别单位frame B 与真实算术参考 R0：F=U F0、U(0)=1；完整卷积保留 U U^iota，原 F′、通常主部阶判据及17/29/41结果不变。后续正式登记将保留此校正及新完整证明。目标依旧未完成，三研究分工继续运行。

### R1568补证：The arithmetic reference and the unit frame in the complete convolution

纠正全谱的B/R0混同：F=UF0且U(0)=1，算术卷积须用R0或保UU^iota。原源及R1568全文已经回写；一导、通常主部阶、17/29/41完整球验证均保留。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 03:47:57 UTC，Actions run 48467076949 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5e7f006f5f1e797a1a4b5645ee28454810f2ed1a**；相对前次已读提交，根 README 与本课题 README diff 均为空。
