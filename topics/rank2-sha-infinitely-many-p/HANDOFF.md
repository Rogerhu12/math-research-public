# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1383-1406561384d8.md](notes/2026-12-08-handoff-before-R1383-1406561384d8.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定秩二曲线 $D:y^2=x^3-648$ 与 $D':y^2=x^3-200$ 的整个通常 $\Sha[11^\infty]$、$\Sha[13^\infty]$ 均已证有限（R1376、R1380）。当 $p$ 为惰素，若 $D$ 的通常主部无限，原权二值的指定估值至少为 $4+1/(p+1)$。在分裂、惰性两类好素数上，对 $m=(p-1)/2$、$p^*=(-1)^m p$，同一原二次值的估值必须至少为五（[R1381 原普通加权同源全迹](results/R1381-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md)），参考值的估值恰为一。R1382 给出负主单位塔；R1383–84 给出两条原权二值同时非零及比值次数的定量例外界。Galois 共轭可移动素位，尚缺无穷多个原素位突破阈值。另可继续高斯 C34 的反循环首导数及 $\mathbf Q(\sqrt{-7})$ 上 $\pm506$ 的整界。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的完整原 note、原 result、整数脚本和历史交接均已在 main 保存并回读一致，原索引及日志新增条目已合并；Actions run 47990571750 的独立 Machin π 界与完整整数证书成功。05:30 UTC 执行环境重置后旧本地工作树和备份目录消失，关键完整原稿及历史回执已在远端。已重新部分克隆并建立 rank2-sha-active 窄稀疏工作树，Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；05:33:26 UTC 原生 git pull 成功至 74d977c7a73d9a325d1c023736a3eb1e2b87c47d，两 README diff 空，详见交接归档。后续实际拉取逐次记在下方。

## 本次继续登记

### R1383：研究素数处原单个驯权二中央值的密度一非消失

全旧 mark 的 Galois 共轭及有限首壳 Picard–Fuchs 展开，把固定非零 H(M) 接到单个原权二值的特征零非消失；得到惰素相对密度一，尤其所有充分大且 13 不整除 p+1 的惰素。共轭可移动 p 上素位，故不声称原素位估值上界。[完整证明](results/R1383-density-one-nonvanishing-of-the-individual-tame-weight-two-companion-at-the-study-prime.md)。

实际同步：2026-12-08 07:10:47 UTC，Actions run 48008319065 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1406561384d8882fb29dfcddcd77063e999a8682**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1384：两条原驯权二值比值的无界代数次数及定量例外集

在共同 360 层和 F=Q(√−3,∛15) 中严格同步两行共轭，用固定 13 插值的非恒定比值构造非零有理行列式。对每个固定 r，p≤X 的惰素除 O_r((1+log log X)^2) 个外，两原值均非零且其比值在 F(μ_(p+1)) 中次数大于 r；此结论仍不控制原 p 素位深度。[完整证明](results/R1384-the-unbounded-algebraic-degree-of-the-two-primitive-weight-two-values-at-the-inert-prime.md)。

实际同步：2026-12-08 07:10:50 UTC，Actions run 48008319065 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **080cb8a6b8ad9826a3a150a4a0481348b8dedff7**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1385：原分裂环面周期比值的正规化子相位与普通参考单位

在同一算术张量规范下逐处证明复共轭由有理正规化子控制，完整旧六个评值留下固定非零代数相位，p 与无穷两端严格相消。原分裂中央值比的指定估值因此等于单个原周期比估值的两倍；权二普通参考的真实因子为 1−α^−1，故在固定正密度素数类上为单位。[完整证明](results/R1385-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md)。

实际同步：2026-12-08 07:24:11 UTC，Actions run 48010286279 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **efd9fadbf8503d84ac901a256c6b964212795c36**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1387：完整立方包的统一四零点界及通常五、七主部有限

固定 7 处三个真正 Euler 因子全等，原整 Katz 级数与已认证的六、十二阶值给闭圆盘上的 Weierstrass 次数界：任一非零完整三行代数组合在全部正六倍权至多四零点，两秩二行的组合至多二零点。同时核完小素数全部局部条件，证明 D 的通常 5、7 主部及 D′ 的通常 7 主部有限。[完整证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)。

实际同步：2026-12-08 07:24:15 UTC，Actions run 48010286279 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **338dcf27b55360381f1f5a6654a459b34ac35b81**；相对前次已读提交，根 README 与本课题 README diff 均为空。
