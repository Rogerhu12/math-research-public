# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-rotation_refine.md](HANDOFF-archive-2026-12-08-before-rotation_refine.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：rotation_refine

**R2119-the-rotation-field-discriminant-at-a-second-layer-with-a-rank-zero-mordell-target**（已证明）：[完整证明](results/R2119-the-rotation-field-discriminant-at-a-second-layer-with-a-rank-zero-mordell-target.md)。同一实际p若有指定Mordell靶rank0又达到p²，则J必整；¼-height与正接触质量给U≪p^(1/(2√2))、K外奇接触V≪p^(1/(3√2))及D₂≪|discK|V。平凡k₂排；一般k₂≠K有|discK|≫εp^(24/5−14/(15√2)−ε)。进一步直接接已登记R2090：k₂≠Q,Qi且K不包含于k₂(i)时，指数升为8−1/(3√2)−ε，常数仍无效。k₂=K直接接旧R2095、整J令其V_e=1，得有效|discK|≫p^(4−1/(2√2))/log⁵p，保首脱m=2/3/4。故每个固定K的全部own reduction与整/非整J在rank0前件下充分大p无第二层；变化K、孤立第一层及双正秩仍未界。

在825f653结论的同一正式页补强，未重计旧筛法。主代理亲读R2090全部证明、R2095全部原证明及适用前件，核对P_K实际含p²、K不包含k₂(i)的不可省条件、整J使V_e=1、U指数与D₂≤|discK|V。精算8−1/(3√2)与4−1/(2√2)，分D_K≥p⁴/小于p⁴两支保持有效log⁵界。旧一般三循环/四循环推导保留，G1仍开。

本次实际同步：run48167530304/job148100759078 actual git pull --rebase：公2026-12-09T06:35:04Z已读28057c8fd999649197cd03df0689f2e159221f95，私2026-12-09T06:35:09Z已读35235d562d2349caa8547b6ad2680283ea5970ce；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：selmer3_scope

**R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets**（已证明）：[完整证明](results/R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md)。两实际Mordell靶的3同源下降已完整付清：J为cube且d₂=dK、K负奇基本D并与6p互素时，twisted行d₃≤2r₃(ClK)+1；untwisted行d₃=2含真3挠点。3∤hK则两靶3∞-Selmer corank均恰1，log den(J)>L(p)/2由原点迫两rank恰1且Sha[3∞]=0；四CM d=19/43/67/163皆在此范围，不能误由奇偶推出小高度的正MW秩。另给真实扩大：p2/5 mod9、width3 A_(4m)^(D_K)，m=[p^jJ]正cube-free，p∤6Dm、每q|m为1mod3且惰K、3∤hK，原d₂任意；两下降的valuation总维≤1，明确mod9/(D/3)的W+行迫full Sel₃=0。真log den≤L/2、全N/p<(p−1)/4，且每q|m必为原pole，m^p|den，m≤[p(p+1)/(p−1)]^((p−1)/4)。D及m素支撑可任大但孤立p仍未界。 新§6补实际source范围：变量m的三W+行在3处分别迫m1时tame C4、p3mod4、v3J≥6，m4时ordinary good二扭且v3J=0与−11/−8非剩余，m7允许两号；wild3的原K/E2共轭号逐项排除。以D=−7/−47、同一J=(m/p^j)u³弱近似构造2/3/p/D/m全部指定处相容的局部模型，证明这些有限局地检查不自行清空新输入；未构造全局非满表示，不计G1/G2完成。

主代理全文核9038字源9bc14ac68feecf567490ae0391f6d38b6bd33814：wild C3在原p与2两模上动作的同一二号；u=2/4/5/7 mod9的J−1728平方类；good SS模型J/27≡1mod9；tame4的有理2点根差、A=3a/B=3b及Δ立方类精算。所有局部相容性保留同一J立方类和原K的指定有限处角色，p处用有限étale/Krasner只保modp，D处两不同Frob轴，q处Tate unit为p次方。弱近似仅得到这些有限处检查，绝不声称global exceptional或覆盖全部p。原零Selmer和高度消费者不改。

本次实际同步：run48167530304/job148100759078 actual git pull --rebase：公2026-12-09T06:35:04Z已读28057c8fd999649197cd03df0689f2e159221f95，私2026-12-09T06:35:09Z已读35235d562d2349caa8547b6ad2680283ea5970ce；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：width_six_selmer

**R2119-the-width-six-three-isogeny-test-and-even-original-poles**（已证明）：[完整证明](results/R2119-the-width-six-three-isogeny-test-and-even-original-poles.md)。真实width6指定靶A_(s/J)^(δ)，δ=d₂dK允许任正负奇基本判别式：p2/5mod9取s=2p²/2p，p8取p或p²；令m=cf⁺(s/(4J))，m素支撑皆1mod3且惰δ、(m,6)=1、两镜像域的虚域h不被3除，则Sel₃≤1，明确m1/4/7及δ符号、三符号W+行给零Selmer/rank0。每q|m由原C3共轭号必是真pole，无需预设K(q)；δ/K未歧再迫阶偶，−v_qJ=p t_q且t_q≡2v_qm(6)，故m^(2p)|denJ。rank0得logden≤L/2、m≤[p(p+1)/(p−1)]^((p−1)/8)，m>1时同曲线全N/p<(p−1)/8。p处取消强v_pJ≡j>0与δ_p裂，¼-height排整/非整二层且p唯一最大。负号行若logden>L/2则真rank1与Sha₃=0；局部相容示例只付指定有限处，不造global例，任大首层仍未界。

主代理全文核15551字826c01源，亲读R2102原dyadic表、Cohen–Pazuki Def1.3、Watkins§1.1实际根号/导子及DD 3∞-parity；正δ的Scholz取实δ、负δ取实−3δ均方向正确。重算δ=d₂dK宽六角色、m=cf(s/(4J))反向立方类、q正接触时d₂裂/K惰的反交换、真pole偶阶与2p/2N精确系数。补负号行仅在原分母过阈才得正MW rank与Sha₃=0。对δ=−7,−47,17,73的class数由完整reduced forms核，2/3/p/δ/K/m所有模型同一cubeclass且局部squareclass吻合；weakapprox不升级为全局d₂相等或异常表示存在。新增真实原width6而非把原width3改名，m1重叠明确不重计。 上次ref写入被拒后，run48167530304/job148115975417已实际pull --rebase，3 README无变，按新head重新成提交并续推。

本次实际同步：run48167530304/job148115975417 actual git pull --rebase：公2026-12-09T07:08:42Z已读591cb9b904e5c5164cab2abc72f85fb10471ac52，私2026-12-09T07:15:13Z已读a6621ff3359d00d7179407229a0fcaed586ee720；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
