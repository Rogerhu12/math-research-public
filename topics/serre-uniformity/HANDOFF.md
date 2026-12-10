# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-10-before-rotated_frobenius_lines_and_the_unique_off_cartan_plane_in_the_full_torsion_tower-fa3cedc11072.md](HANDOFF-archive-2026-12-10-before-rotated_frobenius_lines_and_the_unique_off_cartan_plane_in_the_full_torsion_tower-fa3cedc11072.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生终端可用时优先git；中断时按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：rotated_frobenius_lines_and_the_unique_off_cartan_plane_in_the_full_torsion_tower

**R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower**（已证明）：[完整证明](results/R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower.md)。原ℓ惰于K、ℓ≡−1(mod p)、ℓ+1<p(p+1)/2时，把两Frobenius本征线精确旋到b^pY（b^(1−p)=g），同原交比全p次幂迫实际几何自同构α[p]=±g^−1；故四次型也迫jℓ=1728且ℓ≡−1(mod4)，三次型迫jℓ=0且ℓ≡−1(mod3)。自证整个原p∞扭点塔任初等p正规商仅为一份End(E[p])的子商，故非平凡norm-one部分只有唯一实际首退出Φ；非标准角与全塔无交。好惰ℓ的Φ(w)=0恰为p^{h+1}|aℓ；检测到的marked Frobenius在此前件下有与全塔无交的二维商。若ν>h且全部原极阶可被p^{h+1}整除，连同原Φ给两个独立普通p分裂面，dim Cl(O_L+[1/p])/p≥4及p⁴|h(L+),h(L)。原ν=1与任意极阶的ray结论保留；没有把条件类数下界计为绝对全覆盖。

根已完整核最终稿；原R2118 §1–2、R1743 §8及type-tangent逐项核对，区分全塔唯一性与旧首退出存在性。有限域方向定理已核作者原文Theorems 4/17及证明；同实际两线、det保号、四次反演、Frattini滤子与Hasse窗口均有正文证明。未运行本地数学计算；下一个任务继续canonical精确识别及全部低阶角的原局部测试。

本次实际同步：原生 actual git pull --rebase：公2026-12-10T04:18:06.763283+00:00已读5eb7ef7e3f29fab42c57cf5e2ea68d41647995a3，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T04:20:05.827314+00:00 完成；已读 origin/main=5a0fd2f46f37f4388d625298553a4aa42de612d3，根与本课题 README blob 核对无变。

非快进后已实际 rebase；已读 origin/main=7ec7ebd5975383b1d3484e3d7fa78a261725c0fa，时间 2026-12-10T04:20:23.031393+00:00，两 README 无变。

## 本次完成：exact_one_or_two_jets_for_every_original_angular_weight

**R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight**（已证明）：[完整证明](results/R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight.md)。对原满Nns、非二次own型任ν≥1及任真分母，以通用(g−1)交比模单位格的每个Cartan角秩≤1，给出精确普通p分裂输入核：ν1四次/上三次只读原CM中心一阶jet；下三次最多读两阶，实际理性unit u的全局部行恰ūa+ū²b，故每角通过全部、无或恰一个非零模p单位类；不把嵌入系数误作单位指数。原真极只需判断是否存在浅极，若存在则以primitive通用cusp Fourier坐标的p整性精确决定；全部深极自动。任何好纤维、任剩余度的非零安全角读数检测指定(g−1)[w]普通类，免旧有限域大小窗。p=617上三次固定k=62234以严格局部估值和617|num(B20)在ν1及任原极阶均存活，且超出旧低总次数消失区；只证通用角存在，不假定实际specialization非零。同步部署p131、ℓ523/787的逐纤维逐Cartan精确诊断及完整覆盖证明，结果待Actions实际运行。

根完整核19k主稿、严格高阶余项、两嵌入tensor格、全部p位、primitive角与真极整阶；p617此前不成立的浅层消元例已舍弃，本稿仅用严格深层例。两p131脚本逐行核有限域、扭曲Frobenius、所有65/66个Cartan、signed标记与Bernoulli因子；数学代码仅在公开仓库Actions运行，未本地执行。下一步读实际CI输出并继续canonical全局识别和全体原曲线未付量词。

本次实际同步：原生 actual git pull --rebase：公2026-12-10T04:20:23.031393+00:00已读7ec7ebd5975383b1d3484e3d7fa78a261725c0fa，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T04:22:29.955253+00:00 完成；已读 origin/main=c90a898e436747d0e760ebf5e98342a9cb08ab9c，根与本课题 README blob 核对无变。

## 本次完成：canonical_marked_cross_ratio_weights_equal_the_original_second_torsion_plane

**R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane**（已证明）：[完整证明](results/R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane.md)。对任何原满Nns、任own型与任真分母，证明交比(g−1)的canonical角2/2p实际Kummer radical恰为原E[p²]/E[p]反Cartan投影。Miller除点函数给真实Weil字符，联合cusp单位格逐角秩≤1；generic p² monodromy保证Miller原始，四点Gram/Teich反射与倍点多项式证明每p存在原理性signed tuple使Σδ[z]²恰一重p，故原交比也原始，未假设cusp子格p饱和。h1恰为原Φ₁，h≥2全局specialize零；ν=h1时不能从此角造普通p分裂新面。好惰ℓ的canonical读数非零恰p²∤aℓ，特别aℓ0全零；Cartan内非标量好Frobenius也全零。此为已有扭点源的精确识别，不计新原p覆盖，撤销把局部同线相减误当两个全局独立面的路线；继续非标准角及全局实际消费者。

根完整核13k独立稿与原generic/特化两方向、signed下降、丢常数仅p′、cusp坐标的精确整原始性、四点所有端点和h1判据；Miller原刊§§3–4已直接读取。height与aux各独核。原生环境重连后离线，按根规则8用已保留的小文本GitHub路径发布；最新双库actual pull工作流48414366706/job148896076986已成功，三README无变，QUEUE原会话进行中行已核。数学计算未本地运行。 非快进拒绝后立即rerun并核实际git pull --rebase成功回执，再基于当前main重建同一提交；不force。

本次实际同步：run48414366706/job148897732742 actual git pull --rebase：公2026-12-10T04:25:36Z已读ae736519475439cffe9662ba4dad286c756780c9，私2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
