# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-two_independent_marked_node_coordinates-590c17c63afd.md](HANDOFF-archive-2026-12-09-before-two_independent_marked_node_coordinates-590c17c63afd.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生22:01恢复，22:15短暂磁盘满后22:16终端push恢复，随后环境再次offline；22:54终端恢复，现已接回原生git pull/push。最新双仓actual-pull见下文。旧run48167530304第50次startup_failure不再使用。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：two_independent_marked_node_coordinates

**2026-12-09-two-independent-coordinates-in-each-cartan-marked-kummer-point**（已证明）：[完整证明](notes/2026-12-09-two-independent-coordinates-in-each-cartan-marked-kummer-point.md)。统一大原p的每个Cartan标记节点取canonical双倍Z=(x,y)，其Kummer域恰H=K(E[p])/{±I}。真实外元σ经K内调整满足RσZ=±Z，故σ²Z=−Z，两个坐标同正高度且正交，在同一非平凡δ扭E^δ(H)上线性独立。原label另给ρ(σ)²=−I、det1；H(Z)/H^h为cyclic quartic且base含μp，不误认H(Z)为division field。变化域上的秩上界仍缺，未给绝对p界。

根端核canonical doubling消Weierstrass选择，三点torsion packet排不同节点的torsion差；由实际外元作用导出高度Gram矩阵与δ非平凡。已核Le Fourn–Lemos已刊Th1.2(a)阈值/全像，quartic两域只并列不等同。

本次实际同步：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

22:54原生恢复，接回终端。最新pole-type多因子稿a7fe52225eb6d0c116b947080abb626f7a9dc736已推。紧接mirror Cl/3、cubic Cl/2以及合并small-inert ray/S4稿a24e0a646b4445890eb4d6531613308a0c248a85（取代未发9fbf单稿）；最后一稿给密度约束，仍无原r点态界。height正在付crossratio全部τ消失的θ1/3最后LT精度，尚不计已证；global保持全量词方向。
终端补充回执：2026-12-09T23:02:37.422942+00:00 actual git pull --rebase；public 已读12b05d9fcc92d92a95b24caa1c98117150dff6a4；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

## 本次完成：actual_coefficient_mirror_ordinary_class

**R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field**（已证明）：[完整证明](results/R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md)。指定原[J]₃=[2p^j]在mirror F=Q√((1728−J)/27)给真实α=8+√d、tr16、normJ/27。p处分裂的选定𝔭满足[𝔭]∈3Cl(F)，除2split且v₂J≥13时精确改为j[𝔭]+[𝔩_val4]=0；所有真分母和3价均付。整J>1728、K=−3D0时F=−D0、2ram，另ord[𝔭]>2ω(D0)。这是实际原不变量的ordinary Artin必要条件，Cl/3=0时自动，未排任大D0或孤立p。

核分裂/惰性/分歧素的实际principal fractional ideal及dyadic两价，区别旧p-primary division-field类群。正整支用原r≥4p²+1和整数环Z[√−D0]取得order下界。同步补回前一canonical节点结论的GAPS索引，正文与证明不变。

本次实际同步：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

canonical节点两坐标稿已由终端推a49a57c5026310968d2d54f73114cdfa37b78244，四次并发拒绝均立即pull --rebase后成功。此项后继续cubic resolvent ordinary Cl/2及合并ray稿a24e0a6；密度不能作点态界。局部τ交比/neighbor消失稿a4e05316已完整读取，Flórez已刊Th5.5.1和单位导数公式已核，接着记录路线限制并换单位源。
终端补充回执：2026-12-09T23:04:35.917378+00:00 actual git pull --rebase；public 已读79fb38db5db9a80acb98cd07ce684934dcebe989；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

## 本次完成：actual_rotation_ramification_cubic_ordinary_class

**R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent**（已证明）：[完整证明](results/R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent.md)。原指定cube class的三次预解域L=Q∛(2p^j)，ω=nθ−12m的principal ideal精确给Σ_{r>3|dK}[𝔯]=δ₃[𝔳₃]于ordinary Cl(L)/2；δ₃是原J的明确3-adic分支，每𝔯为实际选定degree-one prime。任真分母均计入；K=−3D0且r5(12)时由(p,r)唯一决定。若有合格非零class字符，S4诱导域与Gaussian ring-class域分离，单r旧比较素恰一半不合格。未假定类数偶或原靶rank，ordinary Cl/2=0时测试自动。

核ω在2、3、p及每真实r的准确价和ordinary而非narrow类群；S4 sign product由principal(t)与Chebotarev消去，实处分裂排S3退化，Gaussian扩张degree prime-to3且无3ram给disjointness。区别旧three-not-local-cube的two-descent前件，本支J恰为3-adic cube。

本次实际同步：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

mirror普通3类已推，当前cubic普通2类仍只是原输入测试。下一条合并small-inert ray稿不再假定ordinary类数偶，允许所有有理J；其有限筛仍有无穷comparison primes，需新的逐点消费者。private native pull在45秒超时，已有22:51:31双仓workflow真实回执仍在小时内，退避重试而不停止研究。
终端补充回执：2026-12-09T23:05:34.644689+00:00 actual git pull --rebase；public 已读41b878e339e13adac0f7a6518946b2074c5fc74c；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。
