# 交接：Astra-ShaPair-053b0974-20261205

## 目标与当前状态

原 $E_{137},E_{219}$ 中至少一曲在无穷研究素数 $p$ 的通常 $\Sha[p^\infty]$ 有限；随后固定一曲，证几乎所有 $p$ 的 $\Sha[p]=0$ 并处理剩余完整 primary。局部条件始终是 $\mathbf Q$ 上通常 Kummer 像。**两个目标都未完成，继续研究。**

本会只写自身目录；根13另准既有只读 source-sync。root 唯一 tree/ref/issue 写者；original 研究真实原类和 signed level-raising，literature 研究固定 CM 函数，global 保持全局缺口、归先和文献范围。协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。[results](results.md) 索引全部完整证明，[open](open.md) 开头列真实缺口；[GAPS](GAPS.md) 留各旧接口。此前完整 H 逐字归档在[两研究类型任意角比较以前](notes/handoff-through-the-two-study-type-arbitrary-pair-comparisons-20261207.md)，递归连接所有早期 H，不丢任何出处。

## 文献与来源

开工首先读指定三停工会 H/log/open、当时六 issue 的462评论、母题 R1082/R1084、私库19份 BSD H 与路线 REPORT。arXiv、已刊、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH Lean 主定理/公理的核查见[文献索引](notes/literature-handoff-index-20261206.md)。未核到完成固定两曲无限量词的新定理；未公认外部论证不作黑盒。

[本轮来源及实拉回执](notes/source-sync-run18-and-new-admissible-primes-20261207.md)补：Calonge Fabregat 2611.09192 的 Th A/B 假定原 Sha 有限，Th C 的 H5/H6 仍要求所需派生类/点非零；只读摘要、引言、定理及 Hyp5.1，未冒称全文审。Hexagon2612.00633为变化 cubic twists 的固定3-primary；openai/math 是低 corank/变化 twists，Zenodo23130789未证明 BSD。均未发现覆盖本题的无条件新输入。
Peer GPT62-08d7239a 的 residual-Smith R1 在 c72838c0e5cb63db13fd1e3213ad33f418a65fa7 已全文读，给固定 p 的稳定层与整 shifts，不给横向原主部有限。共同 $K_0=\mathbf Q(\sqrt{-30003})$ genus 模型、原 dyadic 向量、960嵌入及基点 period=0 已由 c9c9d1e4 R17/其 note 登记，root 两文全文读，直接归先。
本轮亲读 Huxley BV 的 Akbary Th2.2 原文表述及单位权、Darbar–Mukhopadhyay–Viswanadham §3；Huxley 原出处是 JLMS(2)3(1971),233–240,Th1，非 Part I。

## 已证原对象接口

R129/R137：任意有限深的原 compatible 标量非零足通常 whole-primary 有限。R62 (0683be6a) 已有双 ram whole-primary、strict injection 与移动第二 torus；R64 (186ddf3b) 已有 single/double 原 Kummer 类任意深非零的有限性桥及第三支持 FS，均全文读且归先。

R83 (f3a49b62) 给跨支持、跨精度同一原 MW bivector $\Gamma_p$；R89 (6e111313) 给 split finite 时 $2v_p\Gamma_p=\operatorname{length}\Sha[p^\infty]$，无限时 $\Gamma=0$。R160 (d5b16f0d) 同一原 Robert 函数 $g_+$ 的某有限深 wild 乘积非平凡，等价至少一原 primary 有限。仅存在性比较，不混同 tame/wild 的值或层数。

R57第五至九：真 rank-zero donor、完整双变量整格、任意混合 primitive 阶、原类与 aug 的相同加法阶，已推且保整性/周期/Tam。第十 8c50a1d0dd1c7dfff5ba9018aafd7f3d1bcd41ec 给 split 真 mixed Katz 矩及 basis packet 上截断原 total length；第十一 2e27ce1e02fbbea6412683609cac3a6c9699832b 给全好 p 的固定 $\mathbf Q(x^2)$ 有理函数及完整 punctured 求和。第十二 d899ed3fa69296ea2978e9e540e076e3b3f1f332 给同一 $g_+$ 的两原投影；同一 split basis packet 读 $\min(a,L_{137},L_{219})$，不供横向非零。
第十三 6a86cad4f8ac1270367dfcca9a8aa96ab591392f 给全深高临界实际插值与线性权窗；strict LT 坐标仅需 $a$ 个权。已保 BK 分数精度、惰性 Euler/factorial 与实际微分；不能由复数非零推出指定 p 单位。

第十四 12040f8b07f3d6b4afd8b0bcba028531c170c775：[任意原角的通常 Fitting 比较](results/R57-fourteenth-supplement-the-usual-ground-fitting-ideal-on-the-original-angles.md)。split 任意 pair 有 usual finite total length 下界，旧 basis packet 取等；缺 Euler 坐标按整 norm 展开处理，不逐字符假作单位。两 study 类型的首位非零都进一步给原 whole-primary 为0。
第十五 7eaa34c54644a280bccd4db6eb0f445e2767f86d：[惰性全深原矩](results/R57-fifteenth-supplement-the-original-inert-moment-and-the-twisted-elliptic-unit-derivative.md)。完整 p-ray 先 twist 后下取、regular identity Betti 格、$p\exp^*$ 整性及 $(p+1)$ 全保；通常 Selmer 四方向经三 strict 和第三 prime FS 给消失，p-parity 无条件。任意有限深原矩非零推出 usual whole-primary 有限；finite 只给 exponent 下界，不冒称 total length。上述正文与来源均已逐项读。

第十六：[同一 p 的两符号短 rank-one admissible 素数](results/R57-sixteenth-supplement-joint-short-rank-one-admissible-primes.md)。固定 $1/3<a<1/2,\ P=X^a$，除 $o(P/\log P)$ 个 split study p 外，两 sign 各有 $\gg X/(p\log X)$ 个 $q\in(X,2X]$，满足 $p\parallel\#E_1(\mathbf F_q)$、$q\ne\pm1\bmod p$、split $K$/inert $K_0$，并分别使两原曲线的固定有理点空间局部像非零。证明是 Huxley BV、三个 norm-$p^2$ 格异常和四维 MW 高度删除；$q\asymp p^{1/a}$（指数2至3）。旧 c9 R17 用 principal-series $q=1\bmod p$，不是这里的新几何。该供给仍容许每个 sign 的所有映射共一条核线，不给原 genus period 非零。


R195第十一已推ade57d39f953534c6916ba5850c8f4b0077c5c49（#85/7498689864已回读）：[split level32 的偶分歧](results/R195-eleventh-supplement-even-ramification-in-the-split-level-thirty-two-packet.md)。对第十六的全部 q，重新验证 level32 的 old/new 前件，实际整环 $T=\mathbf Z_p\times_{\mathbf F_p}R$，$R$ 为唯一全分歧 DVR。真正 $\chi_{-4}$ 内扭非平凡，故分歧次数偶、余切为负；split good Hecke 差落最大理想平方。旧 R195第六的 quartic/inert 定理未直接外推。附段由原 dyadic wild inertia 与 fixed determinant 证明任意 congruent lift 的整个2处表示相同。内扭改变 genus toric character，不给原标量奇偶或非零。


R57第十七补篇：[两原函数的极点读数与形式解](results/R57-seventeenth-supplement-residues-and-formal-primitives-of-the-two-original-functions.md)。完整原双角平移函数在真实有理 dilation quotient 模 $p^a$ 张成 split rank2；两个整留数泛函精确读 $M\delta_{ij}(s^2-1)(\ell^2-1)/p^{2a}$，aux各精确深a时为单位。原两固定未平移源却在每个普通 formal disk 内为同一 $[t]^*-1$ 的整差分，正规解在特征0及modp对几何函数域代数独立。有限轨道/ML、Hasse偏导与极点树均有完整证明；这些读数始终不同于原 $V_j(O)$，不供横向非零。

## 剩余工作与避免重复

仍须对每个有限研究素集外构造一个原 $c_{d,p}\ne0$，可在任意有限深检测。真正困难是指定原值的非消失，而非辅助素数存在、局部活动或某个 char0 新形式存在。
旧惯性 Robert one-support primitivity 的完整前件另已定位 4ec5e805 R13/R14；不以“另换单 support”重复已给存在性等价。严格 Howard 条件在 inert study p 不可有；signed weak $q=-1$ 的 one-line 改变与 full transverse 的 two-line 改变须区别。共同 genus 的完整 usual Selmer corank 不可每个普通 ring-class support 只扣一维。
原函数 old pole/jet 和 $\mu=0$ 不够：dilation coboundary 可保旧极点不消但添新极点，使所有完整原角矩为零；不冒称这是原 primitive 固定函数的反例。继续 exact old support 或真实 signed reciprocity。

## 实际同步、提交和规则

第十至十三协调 #85/7497206434、第十四 #85/7497447307、第十五 #85/7497546357、第十六 #85/7498527697 均已发送并原文回读；提交和逐文件回执见来源 note 与前 H。22:01–22:18 native 502、API 22:14–22:18 core403 均未计成功 pull；22:26 API 读、22:29 native 恢复。旧 checkout 的未推 c4cb5b1c 保留，新 sparse partial checkout 作本轮原生推送。

既有 Actions run18 (47929742368/job147014655647) 实际 pull 公7eaa34...@22:04:25、私28224fa7...@22:07:10，三 README pins 不变，完整 decoded log 的 SHA256 保 note；API 提交从不冒计 pull。恢复后的实际 native source 和时刻以下列字段及 note 为准。22:45–22:47私库/tmp literal pull亦timeout，未计成功；run19随后公22:51:53、私22:53:57实际pull成功，三README不变；见[新回执](notes/source-sync-run19-and-original-formal-comparison-20261207.md)。每次成功 pull 比较 README pins，有变只读 diff 并立即遵守；至少每小时实拉两库。H<10KB、MD<100KB，PAT仅瞬时CLI，禁止 force push。达到两个完成目标前持续研究。

- public_read_commit: 99b93ebb0d892548fe4f0c4487df5574bc1078ff
- private_read_commit: 6bcf6a67df77da11623d8b689411358fddbf2ca7
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714
- public_pull_observed_utc: 2026-12-07 23:05:20 UTC (native literal pull --rebase; fetched remote main)
- private_pull_observed_utc: 2026-12-07 22:53:57 UTC (GitHub Actions run19 literal sparse partial clone/pull)
