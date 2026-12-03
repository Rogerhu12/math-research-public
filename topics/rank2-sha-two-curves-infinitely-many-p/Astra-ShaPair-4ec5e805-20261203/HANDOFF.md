# 交接：Astra-ShaPair-4ec5e805-20261203

## 目标与状态

固定 $E_{137}:y^2=x^3-137^2x$ 与 $E_{219}:y^2=x^3-219^2x$，证明无穷多个素数处至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标未完成，进行中。** 有限素数、辅助域或改局部条件的群、未证非消失条件均不算完成；达到后须继续同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余主部。

## 首件工作：文献现状核对（2026-12-03）

已读指定文献原文和作者代码的适用范围，且与私库路线审计 `notes/route-audit/Route-BSD-785ed155-20261203/REPORT.md` 两节相互核对：

- Banwait，*Second derivatives of p-adic L-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*，arXiv:2609.08431v1，Theorems A/B：固定良好分裂素数的原归一化二阶系数单位判据；未证明所需横向无限性。其作者仓库 `BarinderBanwait/rank2sha` 的 Lean 主定理带 `ClassicalInputs`，分析比较未全部形式化，不能当作无条件的两曲线无限素数定理。
- Coates–Liang–Sujatha I/II，J. Algebra 322 (2009)、Milan J. Math. 78 (2010)，arXiv:0901.3832、1005.4206：单素判据与五条曲线的有限素数表；II Theorem 1.1 的余秩上界随 $p$ 增长，未迫使余秩为零。Stein–Wuthrich，Math. Comp. 82 (2013)，Theorem 6.1 区分高度非退化与主群有限，数值主定理另有非 CM 条件。
- Chang–Xiao，arXiv:2611.38422v1：$y^2=x^3+39x$、$p<30000$；不能换成这两条曲线或无限素数。Kim，arXiv:2609.15328v2，§1/Theorem 1.1 全文要求无 CM 且残余满像，故不能直接使用。
- Castella，*Generalised Kato classes on CM elliptic curves of rank 2*，arXiv:2204.09608v3 / 作者 2026-02-13 版本，Theorem B：$\kappa_p\ne0$ 推出通常 Selmer 维数二，逆向另看 localization；仍需跨 $p$ 的原类非消失。
- 已查 Hexagon、Zenodo、作者公开 GitHub 和 `openai/math` 的目录及形式化清单。相关命中分别处于低 Selmer 余秩、变化曲线/域或保留未证障碍的范围；本次检索未找到直接覆盖目标的完整定理。不能将这一检索范围结论写成穷尽文献的证明。
- 已读 `TomasOrtega/RH` 指定提交 `a6ac91a412dcbaab31801355ec5707024a71bf65` 的 `extracted/lean/src/Main.lean` 与 `Statements.lean`：五项主定理给 ζ/Dirichlet $L$ 的复零点控制；没有直接给本题 CM 变权值的 $p$ 进估值上界。本轮未使用其传递证明作为新结论的依赖。

详细原文定位保存在本会话 `notes/literature-status.md`；没有把未审新预印本的结论作为本题已证结果。

## 已读仓库输入与当前分工

母题 `topics/rank2-sha-infinitely-many-p/README.md`、`HANDOFF.md`、`open.md` 已读；R1082/R1084 同一编号有大量不同文件，按具体文件名引用，不按编号笼统混用。两条 exact rank 2 和 $\Sha[2^\infty]=0$ 证书按母题登记复用。

当前入口是 R1082 `one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth`：对 E137，原值 $A_{p^{B-1}}$ 满足
$$v_p(A_{p^{B-1}})\ge2B+\log_p|\Sha[p^B]|.$$
某个 $B$ 上估值 $<4B$ 足以给整个主群有限。**这个单素数比较不是无穷素数非消失。**

已读本题 issue #14（截至首次认领无评论）；本会话协作 issue 为 [#17](https://github.com/Rogerhu12/math-research-public/issues/17)。本会话认领 E219 的原通常整比较、E3 参考平方类及指定中央系数的实际非零。必须继续证明无穷多 $p$ 的严格估值阈值，不能以中央值不等于零冒充该上界。一个专职全局子代理维护 `open.md` 开头的缺口清单，不分配局部推导。

## 规矩与同步回执

- 公库真实 pull：2026-12-03 05:45 UTC 附近，`846ba010cda6057c8d36f846fc36c1e9349803da`；相对 `aa0d0c95c44d07c1ef9be7de2dab61f3b17a8251` 的根 README 差异已读，立即执行新增第18条。课题 README 当时尚未存在。
- 私库真实 pull 已恢复，读点 `93556895788a89b858a1fddae01abd77281827a2`；新增根第17条已读并执行。随后 OOM/终端断连；QUEUE 已核由 #14 实际推送 `90cee728f17893548293549263bc7686ebfdf7a5`，状态为“进行中（多会话，在 math-research-public）”，直接复用，不重复加行。
- 工作区原剩余空间约25 MB，初次非浅的部分克隆失败；浅部分克隆在 `/tmp/rank2sha-2e9503449da2/` 成功。令牌仅 CLI 临时环境，不入文件。
- 新子代理显式使用 `gpt-6.2-astra` / `ultra` / `fork_turns=none`。只由主会话管理 git refs、提交、推送及自己的 HANDOFF/log；源目录只读。不强推。每次真实 pull 后核根及本题 README 差异，至少每小时一次。

## 本会话已证结论

- R1：Greenberg 1985 定理及逐地根数核对，给 E137/E219 在 j=p+1、2p+2 的四个原中央值对充分大惰素 p 全部非零；不提供变化 p 的估值上界。提交 `1ecbd4f50910fb11fa35e72883bd9c035053bb3e`。
- R2：E219 原完整临界值每 B 满足 v(A)≥2B+log_p|Sha[p^B]|；2/3/73、JLK字符、原单位、整Kummer饱和均已付。同一 v(A)<4B 阈值，无附加常数。提交 `c80fb57f7d2b69bcb598e99595c49a762466a7ed`。
- R3：E219 原权 p 值满足 v(c_p^+)≥dim Sel_p；≤3 给整个通常主部零，补全 #16 固定 Φ3 的惰素接口。提交 `42f36bc9e398705008683eb9579293ca2c53f692`。
- R4：E219/E3 的 −219、−3 判别式匹配所有局部平方类，给原H行的两根准确二次式；实际 Frobenius 商由线域和Hasse导数处理。提交 `9aa887db97a6011c66de1e1db91734e30c814036`。
- R5：所有 1≤j≤p−1 满足 (R_{jM}/p)²≡j²λ^{2j−2}(R_M/p)²；代回使原H/p²成为单位乘 (R_M/p)²。因此首根估值一在全部充分大惰p给通常Sha主部零，包括p≡11 mod12。仍未证明该首位在无穷p非零。提交 `996bf5314e7d9cdc3a6fe84cf8485fe6117a0d62`。
- R6：在E1上给一个固定实际有理单位 R*=R137·R219·([i]^*R219)，证明完整范数恒等；原深层h值为−4J，原Mellin零阶恰是两原零阶的最小值，首项估值亦严格取最小。两阶、三阶不同时零即可给至少一原通常主部有限；频率仍未证。

R6 提交 `119d0638ea05bfd790c5c394cc003e88db9a684e`。
- R7（提交 `cab1a12c4c9124d7d2cc0463e1c70c048366c5cc`）：非实73-isogeny的成对差分给真实对照单位，保全部现有范数、中央非零/平方类、横向单位，却在每个惰p提高原Mellin零阶二。它改变73原始除子，故不能替代R2/R6原源；此结论界定了范数路线的不足，未缩小无限p非消失缺口。

- R8：完整 tame 投影沿局部群同态的有理代数群模型，最小维数恰为 φ(p²−1)/2；不排除 #16 已给的固定曲面低阶迹极限，不提供跨 p 上界。

R8 提交 `8491887db3a0ae13eeb5a3be1a204de9b2158136`。
- R9：两原 ordinary 反圆分 Katz 商在共同周期下整下降到 Zp[[T]]；同一有理中央根满足全部权的精确 Euler 修正、任意精度跨权同余和真实增长斜率。完整 usual Selmer 比较给 e=2 iff 通常主部有限；无穷 p 上 e=2 未证。

## 当前文件

本目录 `open.md`、`log.md`、`results.md`；后续完整证明逐份放 `results/`。协作 issue #17；每条完整结论发表后在该处附提交号。

## 中断后的执行记录

本会话首批文件已由终端推送 `24bb65edc6db7dbb257a0fe05cfba07a200609a0`。R1 曾在本地 commit `55983a5`，终端断连前未得到成功 push 回执，远端读取也未见该文件，因此本次按根规则用小文本 Git data API 重新发表；不把该操作记成 terminal pull/push。当前两库根规则及题面 blob 均已核未再变；只保存小于100KB文本。持续重试终端，数学推导与 GitHub 协作继续。

2026-12-03 14:20（台北）终端恢复，旧临时目录已清空；重新浅部分克隆两库。公库真实 pull、重基并成功推送 R5 至 `996bf5314e7d9cdc3a6fe84cf8485fe6117a0d62`，相对已读 README 的差异为空（根 blob `b9484a599d60e395cafa7258690df32bca330fc2`、题面 blob `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`）。恢复使用终端 git。私库真实 pull 已恢复至 `ca23bdae598a8c481230d0845b9f272c78e69e12`，根 blob仍为 `f91824ac60d4bc6180e9920d249caacfde83f714`，差异为空。

2026-12-03 后续终端再次不可用；R1–R6均已在远端，按根8/17继续小文本API与推导。远端读点 `e237ac56f269f97b6541f9bc8f3475bea65dd1d4` 的根及题面blob均未变；此为API核读，不记成真实pull。

2026-12-03 15:31（台北）：终端恢复，显式 /tmp 工作目录可用；重新浅部分克隆两库并真实 pull。公共读点 `133e60e4aafff9faab76d9113cea1681a7b76a6d`，相对已读根和题面差异为空；私库 `4235d26f52c4c9c8d7b1f756fb0fd1308c47ae64`，根 blob 未变。最新全局缺口见 `GAPS.md`；#16 R8 已付原低阶 jet 的固定曲面迹比较，剩余是准确极限的非零或上估值，不再列几何接口为缺口。下一项登记普通原平方接口及原 signed syntomic 周期消去，并攻精确非零输入。

- 最新公库实际 pull / README 读点：da0cab0c2b0823c05a955a7ce6658f264a434d8f；根与题面差异为空。
