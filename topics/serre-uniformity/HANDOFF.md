# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-ordinary_cm_depth.md](HANDOFF-archive-2026-12-08-before-ordinary_cm_depth.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：ordinary_cm_depth

**R2119-effective-upper-bounds-for-the-compulsory-ordinary-cm-contact**（已证明）：[完整证明](results/R2119-effective-upper-bounds-for-the-compulsory-ordinary-cm-contact.md)。d=19/43/67/163，取同一原CM参考的普通小素数ℓ=(d+1)/4=5/11/17/41。对每个p>37惰k及每个实际同[6p]非CM有理F，两Weil乘子均有可计算B(d,p)，满足1≤vℓ(j(F)−j_d)≤B。下界沿原小位迹/最大CM序，新增上界审遍Xν,n在±G上方每个Qℓ中心：正则CM Frobenius迫p标记属Cartan正规化子；反射交换χ和χ⁻¹日志而不能落全局MW张成空间，旋转仅2s=0时为±W。参考逆角色日志比超越使该空间没有非零代数切向量；非零常数或首个非零代数jet可用显式尾界分离所有CM中心。原EDS重建范围内同一正素指标唯一η=±1满足r≡η mod(ℓ+1)，且vℓ(j(F_r)−j_d)=e_d+vℓ(r−η)，e_d=(2,2,1,1)。故可计算排除r≡±1 mod((ℓ+1)ℓ^{B−e_d+1})两整个等差类。全p Chabauty的有限点数本身不提供此有效隔离；仍未控制B随p的增长、原指标最大值或原p。

root与kummer均全文独审af5bcfbae3ccf41001114c443b75a552c813ce03；两人分别用精确BigInt群律重算ord(Gbar)=6/12/18/42、半指数y modℓ³=25/1210/119/63017及深度2/2/1/1，全部一致。Sutherland原文§2.8已核最大CM序类群作用；已核所有局部有理中心、正规化子条件、反射与even n半周、非一阶jet和有限精度有效尾界，不把非零日志当单位。

本次实际同步：run48167530304/job147869536234 actual git pull --rebase：公2026-12-08T22:30:01Z已读bfdbe688f80a05e4e1b45ba7c634df0d12e78909，私2026-12-08T22:30:07Z已读10475b7ada1a8bccc6ca0abac67b756e0272d772；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：integral_normal_bases

**R2119-integral-normal-bases-of-the-two-actual-marked-orbits-and-all-pole-tests**（已证明）：[完整证明](results/R2119-integral-normal-bases-of-the-two-actual-marked-orbits-and-all-pole-tests.md)。四原CM序列p≡1 mod6。每个ℓ≥5、n=ℓ^a∥p+1、ℓ∤a_p，原CM n色和S_i(A)生成Md(D_n)/tors的完整Zℓ正规基；ℓ≠r时真F同样，实际换基f∈Zℓ[C_n]为单位，f(1)=r且f(σ)=f(σ⁻¹)。关键是原G在H自由部分ℓ-primitive、每个角色非零后Nekovář给总秩n，以及Fℓ[C_n]的唯一socle；ℓ≡5 mod6时ℓ∤a_p自动。每个真q|Z上，Md(D_n)所有点的约化阶均素于ℓ；可用全部参考和直接测试，不只一条G。令P=Q(A[p])、B0=P·Q(√−3)、Bt=B0(Md[ℓ^t])，完整同时除点域Nt满足Gal(Nt/Bt)=(O/ℓ^t)^n，该除点结论也覆盖ℓ≡1 mod6、ℓ≠d且ℓ∤a_p：两个普通CM位的惯性填满两个互补因子。已付P/H标量交域、整格饱和、分裂或惰性CM惯性与高层central−1消上同调。四个明确有限Frobenius fiber的全部返回比例为ℓ^{−t(2n,n+1,n,n)}，扣除原G已知返回后另需ℓ^{−t(2n−2,n−1,n−1,n−1)}；这是有限域测试比例，不是固定r真实分母的密度。任ℓ的实际缺层≤vℓ(a_p)+vℓ(r)，r∤p+1且无共同非二阶角色则p+1|2a_p²，只落三固定Pell方程、至X有O(logX)候选；v2(p+1)≥4给参考n≤16，≥6给真A/F共同n≤64。两种不同5 mod6素因子即覆盖任意r；仍未界所有原p或原q。

root/height/kummer均全文审2772418bffafa07f76d53857093b0fe613857ae7；逐项核原G各ℓ饱和、各实CM角色秩、Fℓ群环socle、真F的基与全部q返回、D_nK整CM独立、P的全部ℓ部已抽出、ℓ^t torsion层H¹=0、四fiber的lift²及扣G满射、Pell数值与order2例外。没有假定候选q进入指定fiber，没有把任何正密度改写成有限性。最终b92f4a45bdb1807794a2777faba50d17b69f2de2的分裂ℓ扩展与−I说明由root/kummer另核，两普通位及残余幂等完整支付。

本次实际同步：run48167530304/job147885169282 actual git pull --rebase：公2026-12-08T22:55:23Z已读0ed7203eeee8e59200d852babfa788a99fdd3db3，私2026-12-08T23:00:45Z已读2a1f8afdf265acdc192b52ac7c505b533d74b878；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：all_rotation_characters

**R2119-every-nontrivial-rotation-character-of-the-actual-prime-index-markings-beyond-a-denominator-threshold**（已证明）：[完整证明](results/R2119-every-nontrivial-rotation-character-of-the-actual-prime-index-markings-beyond-a-denominator-threshold.md)。四原CM序列、全部原p>37惰k、任意真Z素支撑、r=p及两Weil乘子：若同一真F的p+1个实际Mordell邻点缺任一阶n>1旋转角色，则单个非零整数D_{p,n}满足Z^{6φ(n)}|D_{p,n}≤(p+1)^{(p−1)φ(n)/2}。统一torus移动∞后余图只差affine频率与单位相位；同一q的全部φ(n)系数共轭可在同一频率同时取6v_qZ，全部q合入同一个范数；Parseval的p²−1给上界。故12logZ>(p−1)log(p+1)时真F单轨道的p个非平凡角色全非零，单一真pole的v_qZ≥⌈(p−1)/12⌉亦足够。Bosser–Surroca固定rank1的有效椭圆对数界给缺失时r²hhat(G)≤p(p−1)log(p+1)/12+C_d log(2r)loglog(3r)。因此r>C_d p√log(p+1)时全部非平凡角色同时出现，尤其每个已由CM参考支持的n>2都给真A/F同一real-cyclotomic秩一空间里的非零比例。此前小核eigenpacket范数及单q日志行列式不包含这整个实际循环表示；r小支及全体原p仍未排除。

完整证明99d6d817f9a4213e7598d68f9555be67dd6aa1ae由root/global核通；root查Bosser–Surroca原PDF Prop4.1/Th4.2及旧superpolynomial全文对应Appendix范围。核n=2、n=p+1、even n、两ε共同eta相位、同frequency全部系数共轭和全部q一个physical范数，没有错误再乘p−1重数；height误差为log r loglog r，单pole推论按q≥2p−1直接加强。

本次实际同步：run48167530304/job147885169282 actual git pull --rebase：公2026-12-08T22:55:23Z已读0ed7203eeee8e59200d852babfa788a99fdd3db3，私2026-12-08T23:00:45Z已读2a1f8afdf265acdc192b52ac7c505b533d74b878；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
