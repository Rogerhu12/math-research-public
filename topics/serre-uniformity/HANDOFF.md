# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-09-before-ordinary_mirror_ranks_and_type_jet-c7a343dfc9d0.md](HANDOFF-archive-2026-12-09-before-ordinary_mirror_ranks_and_type_jet-c7a343dfc9d0.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生曾在22:54和23:17恢复，23:26完成终端推送后再次离线；当前按根规则8用小文本接口及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：ordinary_mirror_ranks_and_type_jet

**R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value**（已证明）：[完整证明](results/R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md)。整 $J$ 原曲线令 $r=\mathrm{mult}_W\mathrm{Cl}(F)[p]$、$r'=\mathrm{mult}_{W^\vee(1)}\mathrm{Cl}(\mathbf Q(E[p]))[p]$，则 $\mathrm{mult}_W\operatorname{loc}_pV=1+r-r'$、$|r-r'|\le1$。$r>r'$ 保证一个真实理想幂生成元的非零类型读数，强 $\nu\ge h+1$；孤立自身首层必须 $r=r'$。同一生成元的精确本位读数为 $c_\tau[Z^{N-\theta N-p}](\bar U'/\bar U)$，按原标记跨 p 位相加，上分歧 break 恰 $N-\theta N-p+1$。另付规范单位可除性给同一 cyclotomic 底上的普通 $p^b$ 平面商，及与小 Gaussian 分歧素的指定 ordinary class 关系合用的点态排除。

完整核对真实分解群含足够标量、W与mirror均无局部平凡/μp分量、Cl[p]和Cl/p仅重数相同、全部 p 位及 Kummer 双对偶、唯一 m=p 的 anti 投影和精确 tame trace、跨位 Artin 度数的共同规范、高层根的独立性。未从局部一位非零推出全局和非零；r=r'且单位局部零时仍须算真实 class lift，所有变化域的秩差没有全局符号保证。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

本条终端已恢复，接续 native actual pull/push；先前离线小文本提交留在归档。Gaussian 原分歧素读数已推 6671d0a0b386621f69fd8a4cb0536fc9c2d544cc，本文末节消费其真实 ordinary class 关系。
终端补充回执：2026-12-09T23:42:33.827314+00:00 actual git pull --rebase；public 已读2256d727a6ed5704e82411f81e87c380e545bb79；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

## 本次完成：mirror_ring_classes_and_ten_integral_invariants

**R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field**（已证明）：[完整证明](results/R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field.md)。整 $J>1728$、指定 $p\equiv5(12)$ 与 $[J]_3=[2p^j]$、原 $K=\mathbf Q\sqrt{-3D_0}$ 支中，同一 $\mathfrak p\mid p$ 在全部小惰探针的乘积 conductor 上属于 $3\operatorname{Pic}(\mathbf Z+f\mathcal O_{\mathbf Q\sqrt{-D_0}})$。由 $(p,D_0)$ 列出至多 $|\mathrm{Cl}(\mathbf Q\sqrt{-D_0})[3]|$ 个真实二分域候选，类数不被3除时唯一显式；每个须通过既有普通 p 类群平面商。每候选三次域的真实整元满足 $(u)=\mathfrak l_2^2\mathfrak P_p^j$，在该理想的迹零格上得到一条整二元三次 $H=1$，每域至多十个原 $J$。实际三次域内 p 是唯一≥5全歧素，故每域十个的界跨所有系数素仍成立；变化域尚未界。

完整核对所有小惰探针的实际好二扭、二分域的 Cardano 立方类、2/3/分母的理想指数、同时 ring-class 主化、Cl[3] 扭子及规范 norm-one 代表、原 Legendre 普通商、两处唯一局部因子、迹零理想格的整范数式和解到 J 的确定性。Bennett (2001) Th1.4 p1509 原文已核；仅用每一 H=1 至多十解，不宣称每个候选无解或 D0 绝对有界。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

ordinary mirror/实际 jet 已终端推送 2494485317aa5c439462c953a95443bd8c6f04ab。本条正 J 稿完整，与尚在去重的负 J 稿分开；每域有限候选不替代任变原域的绝对界。
终端补充回执：2026-12-09T23:47:46.314972+00:00 actual git pull --rebase；public 已读5bb2ae698fc3346ccd47f967fa430dc3c628177c；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

## 本次完成：ordinary_unit_regulator_deep_valuation

**R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation**（已证明）：[完整证明](results/R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md)。对所有整 $J$、满 Nns、非二次自身 p 型，候选原 projective 域的同一批普通单位给两个实际角色对数 $A_\pm$；Baker–Brumer 使其比 $\lambda_F$ 非代数。有限局部表仅依 p：原邻接模函数的两角色解析比 $R(T)$ 非常数，$R_0,R_m$ 代数且 $1\le m\le p(p^2-1)/12$。每个实际深原点精确满足 $m(\nu+\theta)=v_p(\lambda_F-R_0)-v_p(R_m)$，并来自至多 m 个同一 p 位的具体根。故固定标记 F 每表项至多一种深 ν；阈值 D 不随 F 漂移，浅支仍保留，未给变化域上监管量的统一界。

完整核对单位指数矩阵及代数角色系数、实际 W 的一重性、4/6 次单位规范的有限表、几何 norm-one Cartan 两不同角色、每个 Tate cusp 的准确阶、X(p)微分零点总度、含 p|m 的解析等距逆与有限精度终止。只用已刊 Brumer 对数定理，不假设任意 p进系数的独立性、Leopoldt 或一般 regulator 上界；原有理整性和指定标记仍是最终检验条件。

本次实际同步：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

正 J 的 simultaneous ring classes / 每实际三次域≤十 J 已终端推 d3e299cac1495fc4911e31e89deb0e7c95f44594。此新单位对数结果使用全 p进读数而非已经恒零的 residual τ 单位行；只读出固定原域的深接触，不将其误当任变域绝对界。

23:54 UTC 原生 git add 因共享磁盘写满失败，完整正文及五表均保留，未生成提交。随后可用空间恢复约640MB；本克隆仅78MB，无需重建。逐文件确认七处未推改动皆为本条稿后恢复干净工作区，继续终端实际 pull/push；另一实际pull工作流已同步启动。
终端补充回执：2026-12-09T23:59:01.954423+00:00 actual git pull --rebase；public 已读08ad7900a0e7596d6ea3f7a04a6822a4b8df80a7；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。
