# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-resonant_inert_first_exit_cusps-290597e99164.md](HANDOFF-archive-2026-12-09-before-resonant_inert_first_exit_cusps-290597e99164.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生22:01恢复，22:15短暂磁盘满后22:16终端push恢复，随后环境再次offline；当前按根规则8用GitHub小文本及实际pull工作流。最新双仓actual-pull见下文。旧run48167530304第50次startup_failure不再使用。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：resonant_inert_first_exit_cusps

**R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window**（已证明）：[完整证明](results/R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window.md)。同一原首逃p^{h+1}，split浅极D保留St，惰浅极R满足v_p(q+1)>h时其q²中间与两端cusps全部保留相同最低π阶和首单位项。因而B*=⌊I(L)/(6·2^{e0+|D|}∏_{q∈R}(q+1))⌋，真实good惯性首逃或深pole共振必在此窗，同K层积2N_K−1≤B*，小pole被排时N_K²≤4B*。给出任U⊂R的同时中间cusp矩阵、翻转误差在p|L时的积分控制及全部width，未把inert St商误当整个W切空间；原导子和浅极仍变化。

根端逐式检查同时cusp的e_j/j CRT、q∤n的单位乘子及q|n的原p^{h+1}消失，极端W_q²误差在中间cusp仍可整除；以primitive首列准确求width Q，逐coset DVR正规化处理p|Q。正式消费者仅真实有限点，整W-ray需后续marked-uniformizer条件；不声称绝对p界。

本次实际同步：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 当前工作与已保存稿

原结点及统一低秩消费者已推60fcd9baf4c5e4a812f77d3175a6419bf2c227f0；外q两行乘积窗已推5b92d68cc3fb973356a3d3ced05dd5f0a1dd3669。下一条为各浅极全部cusps精确表75bba2205f636beb6f35ec1d20ffafb86a14f20b，marked inert整W稿869ea3287922fbe305dd4b547a1ef36fe7348324；原两物理宽度32b995c646a8e91f3bcc1b3adca428f458f773dc；canonical doubled节点双坐标939cca7610ed55b4c346c67a9931ac0bf880267c。新多S同Mordell靶a781ad14335ba47465ee0eea3001b3a610a1e83d与多pole-type母阶a223bb58b843de0f29c5113acaea71e6d9b481c2待根端读取。height继续own-p类型一维切线接回无ν限制的原首逃；aux继续一般p外q共同单位/真极冲突；global专职全局，三槽均显式gpt-6.2-astra/ultra，变化域秩上界及孤立p未付。
终端补充回执：2026-12-09T22:12:22.773624+00:00 actual git pull --rebase；public 已读3ceae489f192b825dae45820a67bfa17e49d1dae；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

## 本次完成：all_shallow_cusp_coefficients

**R2119-the-first-nonzero-coefficient-at-every-shallow-steinberg-cusp**（已证明）：[完整证明](results/R2119-the-first-nonzero-coefficient-at-every-shallow-steinberg-cusp.md)。每个浅St极的∞/中间/0三种局部Fourier乘子统一为显式η无关表。选定K的非共振惰浅极J精确贡献Σ_{B⊂J}(∏B q)min({s}∪B)，共振极贡献∏(q+1)；因此小窗可能检测真浅极而不是界住good首逃。全实际sign fibres允许任D,Z互斥，把此前加权sum再乘∏_{Z}(q+1)，无需共振深度。保全部split浅极、消其余后有效因子为split(q+1)/2、其余q。逐cusp最低π阶与原Tate M|q+1保证适用于原p^{h+1}，仍为原导子依赖界。

核3×2表在exact St各分量均成立，非共振q的q+1/q与q^{-1}−q都恰有p价h；最小首项为min(s,B)而不偷换成s。联合characters在每cusp继续由原整数系数、保留bad β及Tate约束分配实际全部M(a)，good单位项使每cusp在有限精度非零。没有引入整个W切空间的无根据St条件。

本次实际同步：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

本次resonant稿已推aab217ecaa3932c60e77d8184a6375a9e772714c，遇4次非快进均立即actual pull --rebase、核根/题hash再推成功。下一项marked全W稿已根端完整读，随后own-p实际两点差稿7037c8e5f8f70114273635e02d9fa42b0f661364将去掉非quad系数素ν限制；其局部型切线仅多至一个W，原strict商边界不改变。全局覆盖仍按GAPS.md，不计绝对p已解。
终端补充回执：2026-12-09T22:16:06.651303+00:00 actual git pull --rebase；public 已读85fd66844ccd5af06d2fb2676bd2da27c84b5dd5；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

## 本次完成：marked_inert_uniformizer_ray_generation

**R2119-marked-inert-uniformizers-and-squarefree-cost-ray-generation**（已证明）：[完整证明](results/R2119-marked-inert-uniformizers-and-squarefree-cost-ray-generation.md)。整个原p-split W-ray允许惰浅极q的无分歧/St±三支局部商O[[t,x,y]]/(xy,(t−q−1)x,(t+q+1)y)，经z=t+x+y成秩3自由CM代数，保全部W切线。原理想类Frob加至多每q一个W的标记u_w=Frob_q²，统一生成阈值B=⌊I(L)/(6·2^{e0+|D|}∏Z(q+1))⌋；只需标记q≤B。给三支共用的cusp积分trace多项式及同一O线性λ，标记零恰杀非∞cusps的额外正指数项。无单ray multiplicity假设；原Φ在该strict商的读回仍守原own-p条件，后续type扩大商另证。

根端核三支局部ring、reflection固定uniformizer的无选择性及trace pairing；逐式核unram/St共同H_j表，所有cusp系数均在同一有限平坦R'中，故λ可同用且整，未偷把任意Fourier lift当处处整。原生22:15遇No space left on device，随后重试22:16实际pull并完成上一结论终端push；当前环境再offline，按根规则8用小文本API，新的双仓actual-pull已成功且三README未变。

本次实际同步：run48414366706/job148715067668 actual git pull --rebase：公2026-12-09T22:20:15Z已读0b9645544d82ae6f936b701650a59710c0c5f857，私2026-12-09T22:20:20Z已读5386e2a33bae2b30bd0f763a9fe20a1a6bdd8ad6；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

当前原生offline，已保留全部正文和终端manifest；按根规则8小文本API续写。各浅极cusp稿已推5f29c45a1c5250ac4d410492476e8190d29749d5。下一条own-prime type tangent 7037c8e5f8f70114273635e02d9fa42b0f661364已核完整；以实际两同型点之差去ν条件。虚单位测试5997e5151497f20190ee6a74287e4d6bd2b673c7待读。global专职量词，aux在共同K的多S parity/3P-6P同位消费者，height在指定127/k=−163原余支找真实冲突输入；不得重计旧族或空族。
