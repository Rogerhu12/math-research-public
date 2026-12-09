# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-mordell_growing_ratio_density-0608ee5c2e0e.md](HANDOFF-archive-2026-12-08-before-mordell_growing_ratio_density-0608ee5c2e0e.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：mordell_growing_ratio_density

**R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences**（已证明）：[完整证明](results/R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences.md)。四固定Mordell序列的全部同指标B_p=Z^p>1终于排除，含先前惰ℓ及所有own-p digit余支。对任固定r/p≤D，旧统一污染集S在避开固定q·#M(F_q)·6的u|n上逐位锁定vV(uG)=(u/3)vV(G)，类数1给V(uG)≡±V(G)^(u/3)；它不能为±1。旧有限点重建与divisor-gap于是给gcd(n,ord_pG)≤C_d,D；四指定生成元的d处非cube又消去负号，精确uG=(u/3)G modp。互补因子#M(Fp)/gcd(#M(Fp),6n)≫√logp，r=p惰支及r=2p+1等真非对角固定比例支排，split对角由旧r≫p logp排。任意指标m若P⁺(m)=p，也由真q>p及形式群原valuation回送B_p而全部排。一般r≠p的小gcd余支、r/p任大及变化原数据仍未完成。 新§5继续付全体r≤Dp：剥离有界n₀后，原fine-six点在own p与有限固定η(bG)、b≠0同约化；全部固定纤维均非CM，由完整13个有理CM j表及[j−1728]₂=−d证明。实际p因此须为至少一条固定非CM纤维的超奇异素，Chebotarev零迹计数给候选系数素在全部素数中上密度0，无曲线独立性假设。每给定大p可用该固定有限清单排全部有界比例指标；未声称固定非CM的超奇异素有限。 新§6去掉r/p固定上界：X=1+(r/p)²、W=exp(C_dX)，所有u|n且P⁻u>W仍有uG=(u/3)G modp；同对G和G+T逐位锁相使两候选坐标始终固定。logp>CW⁴时n_{≤W},gcd(n,t)≤W且L_p(r)≫√logp/W；普遍X+log(2+L_p(r))≫loglogp。故即使r/p增长，L≤(logp)^β、β<1/2仍强r≫p√loglogp；r=o(p√loglogp)则L≥(logp)^(1/2−o(1))。这只排实际小互补因子支，不把必要增长界当全部完幂排空。 新§7给四列联合的真增长区间计数：存在固定c,η>0，所有r≤c p√loglogp的原完幂系数p≤x合计O(x/log^(1+η)x)。原约化先行固定点指数|b|≤6(logx)^δ+1且全非CM，h(j_b)≪b²；Masser–Wüstholz的polynomial-height满像、显式整模型和局地different界给uniform division-field判别式，再用Thorner–Zaman已刊无条件uniform Chebotarev逐curve零迹上界；possible Siegel zero由≤2Li(x)保守计入。无独立性、GRH或Lang–Trotter假设，仍不排孤立任大p。

根全文核真实r=6n±1符号、|b|≥5、非CM固定表、统一height与整模型∆=1728²A²HD⁹、不同式界n(1+v_qn)及W^{4B+2}。已亲读Masser–Wüstholz1993原刊§1(a,b)的h=j-height定义及Thorner–Zaman2019 Th1.1全文范围；逐共轭类相加保绝对常数，异常零只需上界2Li(x)。适当δ与c同时覆盖四d；坏素并集O(W³)。本条是增长ratio的无条件稀疏性，非主一致性完成。

本次实际同步：run48167530304/job148400390411 actual git pull --rebase：公2026-12-09T15:02:57Z已读c3d61e7df3973b01b39bc81b596229cba157dade，私2026-12-09T15:09:59Z已读36d94b5116817961c5c3e73d532f6c0a7a9a1f0e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_adjacent_ordinary_contacts

**R2119-the-index-prime-in-the-reference-field-and-all-split-neighbouring-contacts**（已证明）：[完整证明](results/R2119-the-index-prime-in-the-reference-field-and-all-split-neighbouring-contacts.md)。对四固定原B_r=Z^p>1，不固定r/p：若r≡5 mod6且r在参考k=Q√−d分裂，则真r处六标接触迫r≫_d p√logr。它不同于旧r在Eisenstein域分裂的r≫p logp；故所有充分大的固定比例r≤Dp只剩r同时惰于这两个域。更强，全部相邻B_{r−ε}的k-split真q逐个受s_q logq≪1+(r/p)²约束，例外精确p|a_q(A)b_q；q≡5 mod6时由六个k实际标记去掉a_q例外，只余p|b_q。相应4q<p²或4q<dp²窗口全付。一般q的未分歧二扭已通过π_q²的真正局地比较处理，不拿未知pole作辅助素；双惰r与scalar-square相邻支仍开。

根全文核Q到kerφ的唯一六挠lift及s_q形式深度、一般参考纤维仅差未分歧二扭、π_q²的centralizer和规范化local cost。q≡5 mod6时六个k原标记保证π_q本身，无错用相反扭；ordinary a_q≠0且4q=a_q²+d b_q²给两个精确数值窗口。q=r时M(F_r)大小r+1，所以r确为相邻分母真素，不假设任何额外辅助素或ord_pG。双惰分支明确保留。

本次实际同步：run48167530304/job148400390411 actual git pull --rebase：公2026-12-09T15:02:57Z已读c3d61e7df3973b01b39bc81b596229cba157dade，私2026-12-09T15:09:59Z已读36d94b5116817961c5c3e73d532f6c0a7a9a1f0e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：mordell_nonreal_neighbour_norm

**R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences**（已证明）：[完整证明](results/R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md)。四固定原B_r=Z^p>1令δ=r mod3、V_r=(r²+δr+1)/3，原非实邻元β=(r−δζ)/√−3给reference k内真norm-one R_α。所有α|β的非scalar-square污染有原单图预算；rough u逐位同相位，R_{γu}≡±Rγ^(u mod√−3)。与先前整数邻元的精确小剩余合用、在d处以奇CM端保非零二挠排负号，得min(loglogp,logP⁻V_r)≪1+(r/p)²。固定r≤Dp时V_r必有非平凡有界全小因子m₀及互素m₁>1、P⁻m₁≥c logp，所有中间divisor norms禁；因此V_r为任意素数幂的全部固定比例支排。小范数有限值由固定genus4 fibre product完整证明，当前该强化常数可无效。原R1418高阶scalar质量不重计；双种因子都在的余支未排。

根全文读7dde并核norm在k而非K0、β与共轭互素、T的π-kernel必须被πβ杀掉、ordinary π_q²局地比较及变量ratio预算。fixed d全部split K0、α_s mod2为非零1+ζ，原y在Q_d赋值整数≥2，排乘积valuation3。三次盖branch {0,1,∞}/{0,λ,∞}几何独立degree9、四处e3给genus4；有限值至有限α无偷换。CM乘法仅需depth不减已明写。另一β′未杀T、落G±T非原CM，已否决不计。

本次实际同步：run48167530304/job148400390411 actual git pull --rebase：公2026-12-09T15:02:57Z已读c3d61e7df3973b01b39bc81b596229cba157dade，私2026-12-09T15:09:59Z已读36d94b5116817961c5c3e73d532f6c0a7a9a1f0e；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
