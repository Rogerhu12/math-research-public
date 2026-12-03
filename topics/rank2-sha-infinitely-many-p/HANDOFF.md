# 交接

会话：Astra-rank2-Sha-e59f2d70-20261204。主目标未完成。

## 目标与接手

寻找固定 $E/\mathbf Q$，$\operatorname{rank}E(\mathbf Q)\ge2$，对无穷多个素数 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族的并集无穷也足够，但有限素数、变曲线、条件非零、数值结果均不算完成。

前会话最后的完整交接逐字保存在 [接手快照](notes/2026-12-04-e59f2d70-handoff-at-takeover.md)，所有旧档链及已登记证明保留。[open](open.md) 保留未解决问题；[GAPS](GAPS.md) 用标准数学语言记录本次实际缺口。已有结论不因接手或归档而变成已复核的新定理。

## 当前研究

1. CM 超奇异路线：从最后的两中央共振平方类结果继续，核对其完整算术比较，尝试证明所需无穷素数非零。已有排消结论没有排除两个指定平方根同时多除一位。
2. 固定级数路线：检查 R1082 的固定有理挠点除子与椭圆对数系数公式，是否可用其真实微分方程取得无穷素数结论；不能把整个级数非零当成第 $p-1$ 项模 $p$ 非零。
3. 通常 Selmer 路线：保持同一个辅助域上的限制、核限制与 Cassels–Tate 配对，检查辅助群有限与基域可除部分的关系，不将不同域的核与像混用。
4. 全局代理持续对照目标、兄弟课题和原始文献审视路线。两名局部代理分别做中央值与通常 Selmer；模型按现行根规则指定。

前会话报告的固定曲线 $E_{137}:y^2=x^3-137^2x$、$E_{219}$ 与 $389a1$ 的具体前沿、式子、来源均在接手快照。引用未公认来源必须补足本仓库证明。

## 文献核对

已读 Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication II*, arXiv:1005.4206v2, Theorems 1.1、1.3：前者是随 $p$ 增长的余秩上界，后者只覆盖 $p<30000$ 的有限范围。Banwait, arXiv:2609.08431v1, §1、§7 同样没有给本题所需的无穷素数结论。未将这些有限范围结果外推。

## 规矩、状态和读点

两库部分克隆；真实终端 git 已恢复。根 README 的新增全局代理规则已读并执行。公开根/课题 README 全读；私库根及迁移课题 README 全读；open 全读，log 近期和 notes 接续索引已读。私库只改本课题 QUEUE 状态，研究文件只写公开库。至少每小时且发表前真 pull；每次 pull 后比较根及本课题 README，变化则先读差异；每条有意义结论单独 commit/push，非快进立即 pull --rebase 后重推，禁止 force。

<!-- RULE_RECEIPTS_BEGIN -->
公开已读：37dd8d5d35c1c86c6c84d56f72a76c214d27987a；本次真实 pull 完成于 2026-12-03 UTC（接手日期按 Asia/Taipei 为 2026-12-04）。
私库已读：184f14b408f0dcddf77f2645d10f24e4c8fa5e29；本次真实 pull 完成于 2026-12-03 UTC。
公开 README blobs：b9484a599d60e395cafa7258690df32bca330fc2、2f3b3c9264fbba8189f85716e68f768830e921bc。
私库 README blobs：f91824ac60d4bc6180e9920d249caacfde83f714、452d0127a4c3879807d70550d3eafd46c8fac642。
<!-- RULE_RECEIPTS_END -->

令牌仅命令行临时环境，不入文件、提交或日志。数学计算沿原要求用公开 Actions；目前未启动新计算。不保存可重算大输出。
