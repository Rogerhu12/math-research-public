# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R18 已逐条整理发表并在 #16 附提交号；无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

协调：[本会话 #16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。已读初始全部同前缀 issue/评论，随后读 #17 的首份 HANDOFF。#17 负责 E219 原整比较、E3参考及中央值；#14 负责固定权输入及原研究素数的非消失；#16 负责共同类群的全深度、固定联合级数与真正水平约束。互有重叠时以已有完整提交复用。

本题 README 已由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 按用户三段建立，保留原文。本会话曾准备同一文件但未推；不改已存在版本。私库 QUEUE 已由 #14 推送 90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”，不重复加行。

## 开工文献现状（2026-12-03）

已检查 arXiv 原文、已发表文献与作者当前稿、Hexagon、Zenodo、作者公开 GitHub、openai/math。在检查范围内没有找到本题无穷多个研究素数的完整外部证明；未检得不等于不存在。详见 notes/LITERATURE-20261203.md。

- Coates–Liang–Sujatha I (2009) Thm 2.2 在所列好分裂和奇偶条件下用 $v_p(c_p^+)<g+2$ 推有限性，赋值等于 $g$ 加条件才给零。II (2010) Thm 1.3 是五曲线、$p<30000$ 的有限范围。
- Banwait arXiv:2609.08431v1 Thms A/3.8、B/6.7 是逐素判据；§1.1、§13 保留横向问题。作者 Lean 的主定理带 H : ClassicalInputs，未构造通常 Sha 的实际实例；Global.lean 还固定 torsSqOverTam=1。无 sorry 不能代替假设实例化。
- Stein–Wuthrich (2013) 是逐对算法，主要实现使用非 CM 满像条件；Kim arXiv:2609.15328v2 Thm 1.1 明确要求非 CM 满像，不适用于本题。
- Chang–Xiao arXiv:2611.38422v1 是正号39曲线的有限 $p<30000$；aiXiv:2612.00091只是其索引，非 arXiv 新版。
- Castella 当前2026-02-13稿 Thm B/6.3.1 仍须原广义Kato类非零。notes/compact-anticyclotomic-specialization-in-castella-february-2026.md （b5a23c3ab494aa051f8c203fcb62930adb717131）给Prop6.2.1中compact反向控制满射的明确秩≥4反例；离散控制与正向有限性未被否定，char长度不能换成modS维数。
- Calonge Fabregat arXiv:2611.09192v1 的 $q_p=q_\infty\in\mathbf Q$ 是猜想。若采用其中未公认的结构论证，将完整证明，不默认猜想。
- Hexagon的秩零循环扩域稿、Zenodo保留开放环节的条目、openai/math的完整Selmer余秩≤1输入均不覆盖目标；未取得附件不作为证据。
- 新检得已刊 De–Majumdar–Mondal, JPAA 230(4) (2026), 108222，arXiv:2412.13022v1 Thms2.3/2.4：有限层Selmer维数与原除点域指定类群分量相差至多1。它无跨素数上界；本会话证明两曲同场及全深扩展。

- Tajima II，Research in Number Theory 11,79 (2025)，DOI 10.1007/s40993-025-00662-6：两原新形式在全部大惰素的 BGK 规范 mock 校正常数为单位。notes/fixed-mock-modular-constants-and-elliptic-polylogarithm-traces.md（ef04a8f378aa17fb1fd66c6d4066283c2d3b717b）核对原 H 加权二、三矩、BKY 第二类分解、BKT signed syntomic 坐标与此非零坐标的不同接口；仍无从原两矩零推出该常数零的等式。旧 W 的横向极点障碍不排除 R14 的新 F_a。

## 实际证明与剩余门

索引及完整证明见 results.md。R1–R6 已证明：共同除点域两符号、全层通常Sha比较、固定联合临界值级数及全素第三位、固定乘积Brauer位置、真实挠子共同除子的精确最小亏格。核心全层比较R2提交f3dad4f59682178f17b5ad2efb04a83cd70aa904；各结论均未证明无穷研究素数上界。

R7–R13（各完整提交见 results.md）已把真实分点包化为固定 H/W 的加权对数迹、固定第二类核 Q、两次互反后的原标记有限推前，并在原曲线上证明整算子 T=D^p/p、S=(T^p−D)/p 的精确降阶。R9 的真实二步路径给固定实二次单位，但原完整一层 Selmer 均可升举。所有原聚合值的无穷非消失及原点积分常数仍未控制。R14（2afe64a6f1f0837428e6f004f16ec44a98e93146）完整构造特征零固定函数F_a：每个原标记的全残数多项式、全原点纤维正则性及乘法迹本征条件唯一确定；其模p值正是原Cartier多项式，未丢掉全纯项。R15（7960e1df21d0e7d29a209c14bd70c368be4cdca6）将原Mellin二、三首位精确写为J^s Dnat^(p−1)F_s(e)，以低阶真消失消去竖直歧义；展开只到3p−1或4p−1的特定导数组合，不是完整p²-jet。R16（05d0ab56bb5fb8209d1620b80694aff12c076243）在p完全分裂于Q(i,√30003)的密度1/4集合，证明原两MW各两基点的四个真反圆分混合高度在Qbar上线性独立；完整核对局部CG对称、校正代数对数与固定半阿贝尔AST。它不证明高度行列式非零或通常Selmer上界。R17（ceeab22f64d731f11546d9f732c84b9f3a89e42f）完整证明两原Robert单位互评U=ε^(−15360)，由固定两原除子得到C_ab(Z)=R_30003(Z+C)^4及全阶F_s加权传播；primitive混合x^(−1)读数对全部好惰p非零，但不能据此推原两log²/log³行非零。总和的无穷素非消失仍未付。

R18（results/R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md）构造p≡1 mod4且(137/p)=(219/p)=−1的密度1/8集合上的真正三尖点CM家族和balanced对角类，其调节子平方为单位乘原F_219的逆变量支与F_137。已完整付2处c₁=2测试、四Katz角色、变化Gauss/导子因子及周期相对比较。全坏迫其原点阶≥4；尚无无穷p上的阶≤3。此素数集与R16的全分裂集合不同。

共同域取 $K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、
$L_h=K(E_{137}[\mathfrak p^h])D=K(E_{219}[\mathfrak p^h])D$。
其类群到真实除点系数的等变 Hom 按二次符号分成两块。对普通及超奇异好素均有
$$h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|
\le \ell_{n,h}\le h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|+c_{n,p},$$
其中常数不依赖 $h$。故原主部有限恰当某层 $\ell_{n,h}<3h$，允许有限而非零的主部。这给精确接口，**尚无无穷研究素数上满足接口的定理**。

共同固定函数 $G=G_{137}+(1+i)G_{219}$ 的系数在惰素精确读两原值估价之最小值；固定三位级数的全素扩展已见 R4。不能把固定函数非零、不同支撑或任意系数非零替代被指定的第 $p-1$ 位。

源 R1082 的权 $p$ 临界值 $c_p^+$ 和权 $p^2$ 的 $h_{p^2}$ 是两个不同读数；相似阈值不使它们相同。源单曲线比较直接引用；#17 的 c80fb57f7d2b69bcb598e99595c49a762466a7ed 已付 E219 原全深度比较（首层权 p²），其 1ecbd4f50910fb11fa35e72883bd9c035053bb3e 已排除四个指定中央值的精确零。#14 的 f642e762b971e7a0a0263662598cb3d791df063e 已付 E219 固定权四值非零。这三项均不提供原变动素位上界。#17 的 42f36bc9e398705008683eb9579293ca2c53f692 又付了 E219 原本原实周期的惰素权 p 比较；根已全文核对。故 R4 对所有充分大有理素数均有通向原两通常群的比较，剩余纯属无穷研究素数上的非消失。#14 的 185a3a5cd988254f24f174cf1ccf40f1b4aaf7be 给联合全挠域的全阶真类群商；ea06557c57e5144bb1f51a340a39d9457b13c80a 证明原属类在移动 q 处整个局部商为零，全球素因子支持仍未付。

专职全局代理维护 GAPS.md；notes/original-parameter-height-two-integrality-test.md（00e3d877c567974717fc9952be256978c395136b）已证明固定E1原t上完整p²整截断迫使幺幂连接平凡，并给t=w²亏格三覆盖的相反例；原坏标量到此前提的桥仍缺。当前重点是全素共同整除能否产生可用的固定全局关系，而不是继续增加有限素表。直接把 elliptic-log 图或非D-finite联合级数当固定代数群/线性连接的水平坐标存在具体障碍，未据此声称所有新构造不可行。

## 规则与执行回执

最近成功真实 pull：公开 d2c146f919fefde0e8fee6a50a300f012429f8f0；私库 21dc8d4d5aedcd4ad0ca7d812cd2ae854bfd2dce。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库17:40前真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。
