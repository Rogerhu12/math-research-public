# 交接：Astra-TwoSha-421b40c0-20261203

## 问题与状态

固定 E137、E219，证明无穷多个 p 处至少一条的通常 Sha[p∞] 有限；随后对同一条证明几乎所有 p 的 Sha[p]=0 和整个 Sha 有限。**主目标未完成，持续进行中。** 下列均为中间结论，不把判据、辅助群或有限表当完成。

协调：[本会话 #14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。开工已读全部同前缀 issue、其他会话 HANDOFF 和用户指定仓库来源。#16 研究共同级数/Cartier及类群分量，#17 研究 E219 通常整比较及公共 Coleman 单位。本会话研究固定输入、完整除点域、原整属类及真正 Mellin 系数。专职全局代理维护 GAPS.md，不作局部推导；新代理均显式 gpt-6.2-astra / ultra。

## 首件工作：文献现状

已查 arXiv、正式发表和作者稿、Hexagon、Zenodo、相关作者公开 GitHub、openai/math，并读私库路线审计两节。在所查范围未找到覆盖本题的完整无限素数证明；不声称穷尽文献。详细定位见 notes/LITERATURE-20261203.md；同一权一形式的 adjoint Katz 与 Taylor 定理适用范围见 notes/weight-one-adjoint-katz-and-romik-scope.md。

- Banwait 2609.08431v1 Thms A/B 为逐 p 判据；其 Lean 的 ClassicalInputs 未代替算术实例。
- Coates–Liang–Sujatha I Thm2.2 仍需逐 p 估价；II Thm1.1 上界随 p 增长、Thm1.3 为有限范围。
- Stein–Wuthrich (2013) 的相关高度非退化/主部条件未无条件解决本题。
- Chang–Xiao 2611.38422v1 为另一曲线的有限范围；Kim 2609.15328v2 Thm1.1 的非 CM/残余满像条件不符。
- Castella 的广义 Kato 类非零不是已证输入；逆向用通常 Selmer 维数二。含有限 Sha 前提的高度首项公式不能倒用。
- Howe经典weight1裸cup确为零；Pan刊本5.3.18给带N₁歧义的log Čech提升；CHJ/RC存在Cauchy系数图但weight1不在小斜率同构域。已逐条核来源，见 notes/weight-one-eichler-shimura-and-relative-cm-primitive.md；尚不识原相对端点。
- R7 另核已发表 Fuchs–Pham (2016) Thm1.1 的精确结论，得到四个固定点对数及1的代数线性无关。
- 已核Coleman全局double-index、Darmon/Gross–Stark与原D₄ adjoint公式；Gaussian有限稳定子给该cocycle log为零，R28素集的adjoint unit评价也为零，均不替代原primitive。详见notes/gaussian-cm-double-indices-and-stark-periods.md。
- 已补查RH的CM theta jet读回材料；其特定−d曲线/完整theta产品不等于Gaussian原中央角，未采用。TomasOrtega/RH 指定提交尚未用于证明。若使用须核主定理及公理；已知的 ζ/Dirichlet L 复零点控制不直接给移动 p 进值界。

## 已证结论

完整证明、范围和逐条提交号见 [results.md](results.md)。R1–R15 已补固定横向输入、原全层类群商、整属类和饱和范围、原 Mellin 来源/全权盘比较、四步 Frobenius 阻碍及保留真实余项的 Fay 式；均未证明主目标。R16–R22 已付真实中央块、全素同源求积、固定 Hecke/Gram 矩阵及全部原角首位，完整证明和 SHA 均见索引；近期结论如下。

| 编号 | 完整结论及限制 | 已发表提交 |
|---|---|---|
| R33 | 原平滑Robert列的真正整signed系数逐权精确等于已定标中央平方；全部odd角质量为零 | c56f552e5d62b4a4ae17c63ac8940f41805960e8 |
| R36 | 全球面Tp、实际移动cusps/line系数及原函数常数=同一Gaussian torus-log功能 | 1c268f15bb86c9e35830558c89da8b6f89197ba7 |
| R37 | B/U全Newton polygon穷尽原节点；全部真实留数、全盘primitive迹和带HT乘子的边界式 | 50ffecb6f4c4de764de2480733f6f8d500af29e5 |
| R38 | 原Gaussian Δ-unit全角log满秩；全部实际偶壳校正非零且跨层代数线性独立 | 436047110cbff131b1b3d9d25d5fb42216ed0833 |
| R39 | 同一原primitive对BFθ的深边界恰为固定weight2的Hecke值；整格和偶递推 | 本次提交 |

## 正在研究的准确缺口

详见 GAPS.md、open.md 和各完整证明。#17 的通常整比较、R5 原中央短块、R6 联合单位、R9 普通 Katz 商均已全文读；#16 的全素 Phi3 判据回到原通常群，仍缺无穷非整除。原联合 Mellin 阶是两原阶的最小值；无穷惰 p 上≤3 已足够，但逐 p 有限阶不够。

R33补充现把惰素短块延长到每个原参考非零的正指标：usual无限迫v_p R_{j(p+1)}≥2(1+v_pj)。与#17 R9分裂比较合用，反例在全部大素p、全部定义的原中央比强迫同一强整除；未付横向上界。R17–R22已给同一BU核、真节点、固定Hecke/Gram矩阵及角首位；坏假设尚仅加强一个中央角，固定全球额外估值仅O(n)。R23–R26已付统一signed theta来源、实际整角坐标、精确零阶4和完整移动纤维的T_p=0，详见索引。

R27的长径向signed斜率是原CM首商Cauchy均值Iθ*；原unsigned二次端点为其平方。R31又把同一端点以有误差界的整插值接回原native全层角质量。#17 R16已全文读（校勘提交8c8a7824d115b1857550c18a98eb55c1c838d168，blob c0283661eb21638efb585cde830ce228317f4443）：Iθ*任意非零即通常群有限；直接引用，不重做。R33现证明真实Γ协变、finite angular行杀twisted cyclotomic商核，原平滑signed群环系数逐权精确给C√ℓ·ℓ^(-m)R_m²，二次系数精确为Iθ*²的已定标倍数；原全部odd角质量为零，偶层留数直接读unit angular质量。

R28及两补充给同一Artin表示另CM域的固定Stark单位log、联合独立和全部非平凡p幂导子Dirichlet扭曲Katz绝对非零；Ferrara v2的符号/Gauss保留。R30付同一theta的固定尖点Cauchy组合、2πi及两refinement混合。R32现精确给相反refinement/sign的tame Fricke单位测度与完整tame twists，并证明辅助二次twist非零。R34已付同一Katz/符号period在权一解析且非零（倒p后的local-ring单位，不声称p单位），R35现证明原未tame扭的首层真实HT商点角Cauchy和非零，且相对固定Stark主质量误差估值≥p−O(p/logp)。全部Tate基写明，同Gaussian换基且保持测度会将比值从近1变成近p，故不能忘掉Hodge-line和端点作用。HT和R27的GH周期图不同，尚需真实端点比较。R36已构造真实全P¹球面符号，完整T_p原函数常数严格为S(D*)的Gaussian torus-log值；保留移动cusps、line因子和两chart。尚未证明它等于R27原CM平均。R37现付全B/U Newton polygon，原中央jet在任一第H偶壳外环的留数恰为(−p)^Hκ_m；原theta primitive在全开disk挖去真实even poles后兼容延拓，全p邻居未加权迹恒为MIθ*。首环Res(I dlogB)=MIθ*，深环则有明确Σr_v logλ_v校正，λ_v同时为同一HT线乘子。原边界分布有阶1增长；R38以B̃=B(1−z)^(1/12)把同一校正精确换成(1/12)Σr_v logU_v，U_v为原Gaussian Δ比。全导子Kronecker公式、实际惯性Gal作用和BB证明每偶壳非零，且全层Qbar线性独立。外边界随层有无限维log输入。R39对另一个同源测试BFθ已给精确−T_{p^{2H}}(Fθ²)(E0)，属于固定整Hecke模并有偶递推；该测试无odd极点，不能换成logB̃。原Iθ*无穷非零仍缺。

原整属类路线保留：ord(alpha_q) 的素因子之并若无穷即可完成母题。R3 排除 q 局部深度；R5 只证小包饱和；R6 排除普适首层高度收缩。最小标记来源、固定高权非零及 generic 曲率均未证明所需低中央 jet 的无穷非零。

## 规则、拉取及中断回执

- 两库均已部分克隆并真实 pull。私库 QUEUE 唯一登记由本会话 native push：90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”；不重复添加。
- 本题 README 由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 先创建；保留三节原文，不改。
- 2026-12-03 18:31执行端恢复后重新部分克隆；最后成功实际 public pull：ec8e3944ca3387310f197993ff2ff64df442c850；private pull：55e9b3ce4455d9b55a5b790d7c1fb927e859ede9。18:35–18:38核对两根及题面，blob均未变。
- 已读 public README blob b9484a599d60e395cafa7258690df32bca330fc2（含第18条）、topic README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b、private README blob f91824ac60d4bc6180e9920d249caacfde83f714（含第17条）。API核验不记作pull；以上18:35–18:38均为native真实pull后的核验。
- 公开 native push 遇非快进均立即 pull --rebase 重试，未强推。初次公开只读附认证被自动审查拒绝后，改无认证公开读成功；私库及写入使用已授权认证，凭据不落盘。
- 首次磁盘/执行端中断后新实例已重新部分克隆。第二次约14:43执行端 unavailable，R5本地847dc85无 push 回执，远端404后按根8/17用小文本API发表为0a9c38b4。R6同样成功发表。18:06仍不可用，18:31恢复并从最新远端重新同步，R6至R36的API发表均已取回。
- 当前副本在/tmp/rank2-two-421b40c0-{public,private}；不把未发表847dc85当成功或覆盖后续API文件。每项结论单独提交，并在相关 issue 给实际提交号。

## 文件

HANDOFF.md、GAPS.md、open.md、log.md、results.md、results/R1—R39 各证明、notes/LITERATURE-20261203.md、checks/tunnell_counts.py。来源目录只读。
