# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R21 已逐条整理发表并在 #16 附提交号；无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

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

R7–R13（完整提交及证明见 results.md）将原分点包化为固定 H/W 的加权迹、第二类核 Q、原标记有限推前及整双Frobenius算子 T、S。R9真实二步路径不能限制通常一层Selmer。R14（2afe64a6f1f0837428e6f004f16ec44a98e93146）构造原标记的唯一固定 F_a，保留全残数、全纯项和原点纤维；R15（7960e1df21d0e7d29a209c14bd70c368be4cdca6）给原Mellin二、三首位的真实算子式，但只探测3p−1/4p−1的特定组合，未给完整p²截断整性。

R16（05d0ab56bb5fb8209d1620b80694aff12c076243）在p完全分裂于Q(i,√30003)的密度1/4集合，用固定半阿贝尔AST证明原两MW群的四个反圆分混合高度在Qbar上线性独立；未给二次行列式或通常Selmer上界。R17（ceeab22f64d731f11546d9f732c84b9f3a89e42f）完整证明原Robert互评U=ε^(−15360)、卷积C_ab(Z)=R_30003(Z+C)^4及全阶F_s传播。其primitive混合x^(−1)读数对全部好惰p非零，但原两log²/log³行非零仍未付。

R18（0ada922f3003c790832aaf7196772cb43642be34）构造p≡1 mod4且(137/p)=(219/p)=−1的密度1/8集合上的真正三尖点CM家族和balanced对角类，其调节子平方为单位乘原F_219的逆变量支与F_137。已完整付2处c₁=2测试、四Katz角色、变化Gauss/导子因子及周期相对比较。全坏迫其原点阶≥4；尚无无穷p上的阶≤3。此素数集包含于R16全分裂集合，四高度可同时用；仅与#14六数增强的中心−Id子集不交。

R19（75a43edaa5d76e0bd3fddf476d316dac2b3b1655）给同一权一D4形式的第二真CM家族，整条四维分量为Ind_{k′}Q(V137⊗Θ⁻)，f-dominant局部条件正好是通常普通条件。完整核Nekovář2006任意Zp扩张的五条件/符号、1993 universal norm与de Rham比较、Besser同全局对数比较；R16四高度使原四点的Qbar系数组合无非零一阶升举、Bockstein秩≥2。未扩张成一般Qp系数的断言或Sha上界。

R20（ae5d6d4883df351b9574925e21040c19eab80a2d）对两个原Robert单位作ψ⁻¹与共轭ψ⁻¹扭曲，给真实局部Iwasawa–Tate配对。原全局余子式的首齐次系数在通常Kummer线，Tate正交性多消一次，故ord≥s137+s219−1；同时无限迫ord≥7。完整有限Hilbert公式保留角色、tame下降及群环变量。无穷p上六阶以内非零仍未证明。

R21（本次提交）完整证明每个原配对总次数≤6的modp系数等于单个O留数：Steinberg关系先拆实际Hilbert符号，逐层范数和Artin–Schreier计算固定符号，再以高有限差分消去原tame残数；四次Cartier降核指数。保留原角色、全部轨道迹和下降因子，无移动除点残项。该留数无穷非零仍缺。

共同域取 $K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、
$L_h=K(E_{137}[\mathfrak p^h])D=K(E_{219}[\mathfrak p^h])D$。
其类群到真实除点系数的等变 Hom 按二次符号分成两块。对普通及超奇异好素均有
$$h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|
\le \ell_{n,h}\le h+\log_p|\Sha(E_n/\mathbf Q)[p^h]|+c_{n,p},$$
其中常数不依赖 $h$。故原主部有限恰当某层 $\ell_{n,h}<3h$，允许有限而非零的主部。这给精确接口，**尚无无穷研究素数上满足接口的定理**。

共同固定函数 $G=G_{137}+(1+i)G_{219}$ 的系数在惰素精确读两原值估价之最小值；固定三位级数的全素扩展已见 R4。不能把固定函数非零、不同支撑或任意系数非零替代被指定的第 $p-1$ 位。

源R1082权p的c_p^+与权p²的h_{p²}是不同读数，不互换。#17的c80fb57f7d2b69bcb598e99595c49a762466a7ed已付E219全深度；42f36bc9e398705008683eb9579293ca2c53f692又付其原周期惰素权p比较。因此R4在所有大有理素数已有通往原通常群的接口。#17新R16（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192；平滑式校正8c8a7824d115b1857550c18a98eb55c1c838d168）把#14R27中央Cauchy平均的任意非零接至通常有限性；无需先证明单位，但仍无无穷非零。

专职全局代理维护 GAPS.md；notes/original-parameter-height-two-integrality-test.md（00e3d877c567974717fc9952be256978c395136b）已证明固定E1原t上完整p²整截断迫使幺幂连接平凡，并给t=w²亏格三覆盖的相反例；原坏标量到此前提的桥仍缺。当前重点是全素共同整除能否产生可用的固定全局关系，而不是继续增加有限素表。直接把 elliptic-log 图或非D-finite联合级数当固定代数群/线性连接的水平坐标存在具体障碍，未据此声称所有新构造不可行。

## 规则与执行回执

最近成功真实 pull：公开 ae7beef6a5810b4b3a78da4a8b6f679bc364e1a2；私库 21dc8d4d5aedcd4ad0ca7d812cd2ae854bfd2dce。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库17:40前真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。
