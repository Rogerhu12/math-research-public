# 交接：Astra-TwoSha-421b40c0-20261203

## 问题与状态

固定 E137、E219，证明无穷多个 p 处至少一条的通常 Sha[p∞] 有限；随后对同一条证明几乎所有 p 的 Sha[p]=0 和整个 Sha 有限。**主目标未完成，持续进行中。** 下列均为中间结论，不把判据、辅助群或有限表当完成。

协调：[本会话 #14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。开工已读全部同前缀 issue、其他会话 HANDOFF 和用户指定仓库来源。#16 研究共同级数/Cartier及类群分量，#17 研究 E219 通常整比较及公共 Coleman 单位。本会话研究固定输入、完整除点域、原整属类及真正 Mellin 系数。专职全局代理维护 GAPS.md，不作局部推导；新代理均显式 gpt-6.2-astra / ultra。

## 首件工作：文献现状

已查 arXiv、正式发表和作者稿、Hexagon、Zenodo、相关作者公开 GitHub、openai/math，并读私库路线审计两节。在所查范围未找到覆盖本题的完整无限素数证明；不声称穷尽文献。详细定位见 notes/LITERATURE-20261203.md。

- Banwait 2609.08431v1 Thms A/B 为逐 p 判据；其 Lean 的 ClassicalInputs 未代替算术实例。
- Coates–Liang–Sujatha I Thm2.2 仍需逐 p 估价；II Thm1.1 上界随 p 增长、Thm1.3 为有限范围。
- Stein–Wuthrich (2013) 的相关高度非退化/主部条件未无条件解决本题。
- Chang–Xiao 2611.38422v1 为另一曲线的有限范围；Kim 2609.15328v2 Thm1.1 的非 CM/残余满像条件不符。
- Castella 的广义 Kato 类非零不是已证输入；逆向用通常 Selmer 维数二。含有限 Sha 前提的高度首项公式不能倒用。
- R7 另核已发表 Fuchs–Pham (2016) Thm1.1 的精确结论，得到四个固定点对数及1的代数线性无关。
- TomasOrtega/RH 指定提交尚未用于证明。若使用须核主定理及公理；已知的 ζ/Dirichlet L 复零点控制不直接给移动 p 进值界。

## 已证结论

完整证明与依赖见 results.md。

| 编号 | 完整结论及限制 | 已发表提交 |
|---|---|---|
| R1 | E219 固定权四中央值非零；原始 plus 模符号为3单位，模657读数8 mod3；完整3平滑不称3单位 | f642e762b971e7a0a0263662598cb3d791df063e |
| R2 | 两原曲线完整 p^n 除点合成域的全层同变类群商及四扭共同域精确 Hom；没有横向上界 | 185a3a5cd988254f24f174cf1ccf40f1b4aaf7be |
| R3 | 原整属类 alpha_q 在辅助 q 的整个局部商为零；任意形式深度可解且保留反射 | ea06557c57e5144bb1f51a340a39d9457b13c80a |
| R4 | 实际邻近点与整格模型说明有界高度、角支撑不检出首类；给统一乘子界 | 85b9c754e5aa5a19d81fb1493bbb1736eb84709a |
| R5 | 实际有界 CM 包的饱和指数为 polylog q；全 p 圈仍可有指数 p，即使每个 p−2 子包都饱和 | 0a9c38b4b6ad5cfab73d30b995d8a6153b501489 |
| R6 | p^r<2^((p−1)/2) 时最佳非零普适高度因子恰1，等号仅单位根；含 p≥7,r=1 | 478bef3c9e3b904c4379715bcce82a44abd1a228 |
| R7 | 四个独立固定点的椭圆对数连同1在 Qbar 上线性无关；严格 Kummer 线斜率超越；不是原二阶矩互反律 | 530b73fb858ac417c7ef473efc730cb4fd41f9c0 |
| R8 | 共同有限权序列不满足多项式系数线性递推；稀疏 m=p^a 序列也排除 C_p(a,p^a) 系数有限移位；不控制中央阶 | e8dc05adb1a398dce71b970b986d43e32ce8c4b2 |
| R9 | 整数乘法差分提高真Mellin阶；原R*的纯阶548分量禁止该有理来源，甚至逐p的解析商也无同载体有理来源 | 2bd8a3197d00d0b8dc123080ab8c08ba831c84fe |
| R10 | 单一高斯湮没理想的完整标记源一维、升导精确保阶；纯加法阶可增阶；两原Mellin函数对整数伸缩角色域线性独立 | 6e22493f041d4b92f63096848d016f98ebbb1ce2 |
| R11 | 原两曲线有同一惰素权切向(1,i)；给真全局minor向量和真局部Mellin行的二/三阶精确公式 | b2a2862435318f462a73e418256a0537e6221fa2 |
| R12 | 原Phi3的p⁴整条件等于固定四步系统第p阶Smith阻碍，并等于惰素八维截断的规范Frobenius同源提升 | 90a7885e5a27b5618e3439bce102b107648c9b5d |
| R13 | 兼容primitive Fourier核给全Mellin恒等；比值在Q_p亚纯下降；每个Z_p权点均精确取最小估价和最小阶 | 3ad418fd6d8d6107d60e5ea3c665b40ef49b15e5 |
| R14 | 两原最小标记单位有dyadic倒数对称、一个投影5分点平移保阶；原模四行有共同固定8次零因子 | 679112b9f93aaeb929de13e15252a65040f9d2b2 |
| R15 | 原四角色Fay式含明确非零余项；在p≡−1 mod120012的真正Miller列上，原primitive零阶精确抵消rank0项 | 8bf9fabcb2f8be6b812ed42542deb028981aac12 |
| R16 | 真正惰素中央块首位零时，下一位平方全为j²(A+Bj)²；或整块再升一位，或仅至多一个非零j再升 | 8ab744e31d091aa5a6549361879680f10da63020 |
| R17 | 原p+1个惰素同源节点恰为固定周期B的首圈全部简单零点；给真实全条目求积及原微分乘子 | 116f087ce99659395db16e7ac50f6afaf34464c7 |
| R18 | 全部大有理p在同一固定BU核、同一代数权及同一p−χ(p)个实际节点上有逐条目求积；两twist节点逐点兼容 | c29cc9b394fb15db450f47d233c70d79cea608de |
| R19 | 两原标记函数构造固定混合Miller向量，其原χ30003投影为非零固定倍的最小秩零单位；未投影常数仍精确抵消 | 3a8516974dfa8fe924b9b69b59a810609d41f5ac |
| R20 | 原坏行传到固定Hecke矩阵全条目；含分母有v_p det≥m−n+min(⌊n/M⌋,v_pH−1)，当前额外全素增益仅O(n) | b6ad9cf621f83f87e5b23650e46cfde1edf930fd |
| R21 | 同一BU核的正矩及全部非零Hankel；原germ截断Gram的det为首系数固定倍；本次补证好素处全部Smith因子亦同裸核 | f30a0a3186bfb09c35de78cd1f56e127eb9d0ba0 |
| R22 | 两类大p所有0≤r<p−χ、0≤j<p的原κ_(jM+r)首位精确二项式；惰素全部p×p真导数矩给三角递推 | b35b1f50ae37e5aa469218546fb9e365e36c1949 |

| R23 | 同一固定权一二面体 theta 截面精确给原中央平方根的统一有理符号；惰素短块得到带符号线性同余 | 本次提交 |

## 正在研究的准确缺口

详见 GAPS.md、open.md 和各完整证明。#17 的通常整比较、R5 原中央短块、R6 联合单位、R9 普通 Katz 商均已全文读；#16 的全素 Phi3 判据回到原通常群，仍缺无穷非整除。原联合 Mellin 阶是两原阶的最小值；无穷惰 p 上≤3 已足够，但逐 p 有限阶不够。

当前原反例在全部大素 p 强迫两条曲线的整块中央平方根被 p² 整除。R17/R18 已给同一 BU 核和实际共同节点的全条目求积；R20 已传到固定 Hecke 矩阵，但额外总增益仅线性。R21 的原截断 Gram 全阶非零且有复界，不过本次补证它在好 p 整等价于裸核，不能未估计尾项就宣称额外秩亏。R22 给所有真角的首位，但坏假设额外加强的仍只一个中央角。R23 已逐项核 Hsieh 发表版 Prop2.1、3.3、3.5 的双线性、2/3局部 test、完整 split Euler 和 arch 相位，给出原带符号平方根来源。继续精确整角坐标的全矩阵和原 theta 的完整 Hecke 关系。

原整属类路线保留：ord(alpha_q) 的素因子之并若无穷即可完成母题。R3 排除 q 局部深度；R5 只证小包饱和；R6 排除普适首层高度收缩。最小标记来源、固定高权非零及 generic 曲率均未证明所需低中央 jet 的无穷非零。

## 规则、拉取及中断回执

- 两库均已部分克隆并真实 pull。私库 QUEUE 唯一登记由本会话 native push：90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”；不重复添加。
- 本题 README 由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 先创建；保留三节原文，不改。
- 最后成功实际 public pull：27bf354d381a9986ede1fa76ac38539d2146dbf1；private pull：01ae810543d67dfe6eacc92aa2826ec486c7afcc。每次 pull 均比较规则。
- 已读 public README blob b9484a599d60e395cafa7258690df32bca330fc2（含第18条）、topic README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b、private README blob f91824ac60d4bc6180e9920d249caacfde83f714（含第17条）。2026-12-03 16:31台北时间 API 再核两根和题面未变，终端重试仍 unavailable；API 不记作实际 pull。
- 公开 native push 遇非快进均立即 pull --rebase 重试，未强推。初次公开只读附认证被自动审查拒绝后，改无认证公开读成功；私库及写入使用已授权认证，凭据不落盘。
- 首次磁盘/执行端中断后新实例已重新部分克隆。第二次约14:43执行端 unavailable，R5本地847dc85无 push 回执，远端404后按根8/17用小文本API发表为0a9c38b4。R6同样成功发表。16:31最新终端重试仍无可用执行环境；保持退避，同时继续数学工作和有父提交/非快进保护的文本发表。
- 恢复后从最新远端同步；不要把未发表847dc85当成功或覆盖后续API文件。每项结论单独提交，并在相关 issue 给实际提交号。

## 文件

HANDOFF.md、GAPS.md、open.md、log.md、results.md、results/R1—R22 各证明、notes/LITERATURE-20261203.md、checks/tunnell_counts.py。来源目录只读。
