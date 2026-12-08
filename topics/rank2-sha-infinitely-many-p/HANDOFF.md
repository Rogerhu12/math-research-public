# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1412-710e36670ede.md](notes/2026-12-08-handoff-before-R1412-710e36670ede.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1412：原两行与三行Hermite行列式的联合五阶和九阶整门

三条固定原曲线的六对称rigidifier满足beta_d=d beta，完整短窗与无限尾给实际Newton函数的整Taylor估值。共同usual无限迫各原线性项精确为零；楔展开后两行p^5、三行p^9，带全部k进位的阶乘与二项修正以及72/360真实次数。证明在无穷研究素数至少一条行列式低于相应整除门仍待解决。[完整证明](results/R1412-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md)。

实际同步：2026-12-08 14:04:43 UTC，Actions run 48077150016 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **710e36670edecffba024b761737a0cfb5001c80d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

run39=48077150016/job147515049147完整日志已实读，正式R1412提交42c036758317e3ef0f3be96e913be03032581d13；14:04:43实际pull已读710e36670edecffba024b761737a0cfb5001c80d，根/课题README无差，blob仍b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。

R1412完整全型补篇现a9e186e2e6585cb54eab08d23bc84e4420700bb4（blob420016fa977afe1c5bb53131326ec995271a9189，逐字回读）：仅将D行固定乘5^(n/2)，两型使用同一固定行列式U_I(2(p−(−3/p))h)。普通全体充分大好素数由同一E1的MST c=0整sigma给原有界测度，完整非单位矩误差p^n，两次塔极限迫unit Mellin常数及首导精确零；两/三行共同bad仍迫5/9阶整门，惯型保全部carry修正。根及独审通过，尚未给无穷p的低估值。

D×D的完整四项源d6ba5e48963ab861a27416736815097b1eeea5d9（f12182642eb35a5f7a3067623bcf95714bd332fa）已根及两peer审读；CI48076404370/job147512464081实读确认三对rankzero中央质量全非零且原D′为rank2，四项含完整dyadic奇块。现已正式登记为下列R1413；继续其高阶相消及原固定行列式的研究位赋值。14:05原生终端仍502，13:19旧准备补丁保全义务见完整归档。

### R1413：双原高二进向量的完整四乘积与偶极原检验

原degree72 D行精确给mass-centered 1/x检验；完整双高输入经2处反对称奇块、3处27项及5处真Gram收缩，留下两even和两odd产品，四个系数全非零。严格Actions证书证明三对rankzero中心质量各非零且精确相消；被2处杀掉的第五候选不保留。各高阶项仍须合算，未把原D bad条件分别传给三对rankzero。[完整证明](results/R1413-the-four-complete-products-of-the-two-high-dyadic-rows-and-the-even-serre-test.md)。

实际同步：2026-12-08 14:10:22 UTC，Actions run 48078233002 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7b36b0a1d721d8fe66f4dca7a7f51c2ce6579f07**；相对前次已读提交，根 README 与本课题 README diff 均为空。

R1413 run40=48078233002/job147518878001完整回执已实读，正式提交21a63fdf9703f6442aae48540d7caf828dc463c3（blob83b6aac7357a39eed28de690dd8708cc996b9550）；最后实际pull为14:10:22 UTC读7b36b0a1d721d8fe66f4dca7a7f51c2ce6579f07，两README均无差。14:13核私有QUEUE，本课题仍为本会话/2026-12-07进行中（QUEUE blob cdd94fb8f097efa23c25f54672f499b1ea2d4de5）。14:18原生终端重试仍502。

在研：原wild theta商的同一K域下降、共轭与角色逆的真实关系及全部非p分母；共同坏素假设下固定两/三行Casoratian在研究素位的最早可非零项；双D三对非零质量高阶的完整相消。只记录已经完整核验的结论，域下降与分母稿审读完成后再登记。

实际同步：2026-12-08 14:21:11 UTC，Actions run 48080353810 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1ed101d626331ab04ff0517f79360a3ed8c06c9e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1414：原二次signed系数的有理下降、共同真实分母与整层高度

以同一个E25原参考统一两曲，p^(2m)真实Weyl相位消去moving radical，给Q_i(ζ)在K(ζ)实子域的精确Galois规律。Cayley反演把原整signed商降到Zp，完整有限trace实部为有理数并模p^m逼近同一二次系数。逐处Cartier相交给共同原分母ideal及含全部p外素数的分母整数；真实Parseval给联合高度log(p+1)+(m−1)logp/2+O(1)。尚无跨p统一分母界或原近似值低估值。[完整证明](results/R1414-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md)。

实际同步：2026-12-08 14:35:59 UTC，Actions run 48083284599 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b67166bb5a01272e28afe74cfeb2bef6025a8f70**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1415：原首系数的Gaussian整差、真实参考单位与超奇异CM取值

完整物理Hermite导数经原半整权协变导和精确p整CM插值，给真Gaussian二元harmonic theta的全局一次整差；原CM值的估值恰为v_p J_C(p+1)−1，原rankzero参考为单位。全部Maass修正、原旧处向量、p5mod12六对称分支及两Gaussian方向保留，普通权切线只在整体整延拓中出现。无穷多个原超奇异CM值非零仍待证明。[完整证明](results/R1415-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md)。

实际同步：2026-12-08 14:47:10 UTC，Actions run 48085504853 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7faa206f9b4246687a9c335054cc599bfd121da0**；相对前次已读提交，根 README 与本课题 README diff 均为空。
