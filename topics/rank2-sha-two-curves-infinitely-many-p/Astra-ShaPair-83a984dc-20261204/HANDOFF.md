# 交接：Astra-ShaPair-83a984dc-20261204

## 目标与状态

固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标未完成，正在研究。** 后续同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余有限例外的主群有限亦未完成。保持通常 Kummer 局部条件。

协调 [#55](https://github.com/Rogerhu12/math-research-public/issues/55)。自己的全部研究文件只在本目录；源目录只读。本题 README 与私库 QUEUE 已有正确多会话登记，均不修改。

## 首件工作：文献现状（2026-12-04 台北）

先读三前会话的文献交接和记录，复用它们对 arXiv、已刊文献、Hexagon、Zenodo、作者公开 GitHub、openai/math 及指定 RH 档案的核查。它们已核的部分不冒称本轮重新逐项执行。本轮增量又打开 Banwait 官方 PDF、Chang–Xiao arXiv 原文、Kim 作者稿及 openai/math 目录，并核新已刊邻近结果。详见 notes/literature-status-20261204.md。

- Banwait 2609.08431v1 的 Theorems A/B 是逐个好分裂素数的归一二阶系数单位判据；第三个分析等价未完全形式化，Lean 的 ClassicalInputs 不能代替算术实例。没有无限研究素数定理。
- Coates–Liang–Sujatha I/II、Stein–Wuthrich、Chang–Xiao 2611.38422 的已核结果仍为单素比较、增长界或有限素数范围。Chang–Xiao 对另一曲线 $y^2=x^3+39x$、$p<30000$；不替换本题曲线和量词。
- Kim 2609.15328v2 Theorem 1.1 的 non-CM/残余满像前件不适用；Castella 原广义 Kato 类非零仍是待证输入。源会话已核的普通主猜想、低余秩逆定理不自动补该非零。
- 新核 Marannino（RMS 13,70,2026）的非 CM/大像条件；Jia（Acta Arith.224,2026）及 Li–Xu（JNT,2026）的变化反圆分角色/固定 $p$ 高层秩增量，均不控制这两条固定曲线的平凡角色通常主部。
- 新核 Newton–Thorne（JEMS 25,2023）Theorem 5.5(2) 包含 CM 曲线，适用于本题真实 mixed Hom 的另一个问题；其全局有限局部条件与原两条曲线的 Selmer 群必须区分。
- 在所查范围没有发现覆盖本题的现成完整证明；这不是穷尽文献的断言。指定 RH/Dirichlet GRH 的五项 Lean 结论只按其复零点范围使用，本轮尚未调用。

## 已读接续与分工

已读两库根 README 全部规矩、本题 README、三前会话 HANDOFF/log/open；#14/#16/#17 的 87/94/131 条评论共312条分工逐条读完，正文均已读。母题 README/HANDOFF/open 和本次实际引用的 R1082 原文件、私库19份 HANDOFF、路线审计两节均已核。#14 最新 R67–R70 增量保留，不能仅按旧交接的 R66 截止。

开工期间另有 #52（94578025）与 #53（371d49f5）加入，正文与当时评论均已读；#52 的 HANDOFF 已读，#53 的 HANDOFF 当时尚未检得，随后已于其发表后全文读取。二者在做 R67 共同800及 R68–R70；#52 主代理另做原 $D=-959$ 单属类。为免重复，本会明确负责：

1. 原四维 mixed Hom/Tate tensor 的 Bloch–Kato 有限群及 $p$ 处放宽的全局方向；检查能否给原通常群施加实际约束。
2. 新共同 Heegner 场 $F=\mathbf Q(\sqrt{-150015})$ 的两个完整属包，分别用 $\chi_{137},\chi_{-219}$。两秩一补曲线 $E_{1095},E_{685}$ 的严格导数可引用 #14 R67；必须重新付共同场的全旗、符号及通常整比较。
3. 研究同一个环类点格中两原类阶的素支撑联合无限，允许最后再选研究素数；共同对象和新判据自身不算完成。

专职 global 子代理只维护 GAPS 和全局路线，另两代理分别做上述 mixed Selmer 与共同属包。新代理均按根要求显式 gpt-6.2-astra / ultra。主代理负责 refs、提交、主文件及 issue。

## 已证结果与当前缺口

本会 R1 已给完整四维 mixed Hom 有限 Selmer 消失、对偶 Tate tensor 恰为原交叉单位线，以及 p 处松弛空间的两条全局线；证明见 results.md。Newton–Thorne 5.5(2) 和 Bellaïche 2.2 原文已逐项核验。R2 又用同一个重量三 CM newform 的 Kato 类，在每个好 p 上明确生成其中角向线，固定有理归一的双指数非零且Euler分子为p单位；已亲核Kato12.5(1)、14.10。这不直接控制任一原 Sha。R3 将两原属类严格置于同一 F=Q√−150015 环类塔，并对任何正p阶给通常Sha指数界；新共同场的原旗与奇角色符号、全部通常局部条件已独立核准。R4 进一步证明纯角扩张保持两原通常Kummer条件，并得到真实∂_z:S137→S219*及原MW严格行的compact cup公式；中项非de Rham的period-ring步骤与端点Poitou–Tate已独立二审。∂的秩/杯积非零仍未付；即使单项非零，还需约束中间Selmer或连接秩与原Sha余秩的定理。R5由原Fricke全旗得到α137=4(1+τ)U、α219=4(1−τ)U，两者联合奇阶等于同一半属迹U的奇阶。R6算出两真实导数的联合除点群，在全CM torsion域上仍为两个实际阶的直积，未假定跨p Cartan无交。R7用固定秩一补点把已非零原类的通常Sha指数界加强为p^(e−b)，并给每一有限集合外的补点局部阶供应；反向b>0仍未证。R8进一步核Kato14.2/14.16/14.21/14.22与CM15.23，得除固定有限p外、所有深度同步的角向整Selmer零、局部奇异同构和compact检测；原椭圆格的比较逐p取保格，仅到当地单位。R9证明两原usual Selmer的absolute tensor cup除有限p外所有深度均零，保留compact局部标记不受此结论约束。R10核KLZ8.1.7及真实CM族，证明原ordinary BF角投影在两权和圆分的全部形式阶均零；固定两权后整份原类适用#17R22的除因子，但只有原奇二次方向。R11逐cochain给cross rational equivalence到原compact杯积的完整标记公式，并用唯一Frobenius-fixed局部lift固定减项；原cross cycle仍缺。R12将固定已播种p的所有深度原一次类写成同一个整交替双向量的收缩，给补点/原点约化阶的精确公式；不移除原种子假设。当前精确未证命题见 GAPS.md 与 open.md。已有 #16 R42 的 $\min_d\tau_d(p)=0$ 和 #17 R16 的原中央平均任意非零入口直接复用，不再重做原通常比较。尚无无穷多个研究素数的见证。

## 同步与环境

- 重置前公开真实 partial clone/pull：bda408ce00c638dbcb20789159ea13c543d4c2f3；私库真实 pull：1f4445b27c990d1ea34642820f9eb6a66c12636d。
- 执行环境重置后，公库重建并真实 pull 至37dd8d5d35c1c86c6c84d56f72a76c214d27987a。私库非锥稀疏索引副本在pull时merge被signal9终止；改建根目录锥稀疏索引副本后，真实pull成功至74178505af2e6fa84f59589382a42d08eb2fa0cf（根README blob不变）。
- 已读规则 blob：公根 b9484a599d60e395cafa7258690df32bca330fc2；题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次 pull 后核差异，至少每小时实际拉取。
- 首次工作盘仅余13MB导致部分克隆失败，转 /tmp 浅部分克隆成功；随后运行时重置丢失本地副本，已恢复公私副本并继续。未删除其他会话文件。当前副本实体已移到 /workspace/scratch/83a984dcaa3f/rank2-repos/{public,private-root}，旧 /tmp/rank2-shapair-83a984dc 路径保留symlink。另一次/tmp空间满中断rebase，已从原本地提交恢复并abort/rebase成功推送；未丢研究文件。旧private只读可重算副本已清理。
- 仅提交研究小文本/必要脚本；不存可重算数据。每篇完整结论单独推，非快进立即 pull --rebase 再推，不强推。HANDOFF<10KB、单MD<100KB；凭据不入文件。

public_read_commit: 84ac8a4fdc2fa19a103f0e2ca165d7fd425da786
public_pull_utc: 2026-12-03T18:14:36.059219+00:00

private_read_commit: 74178505af2e6fa84f59589382a42d08eb2fa0cf
private_rule_blob: f91824ac60d4bc6180e9920d249caacfde83f714
