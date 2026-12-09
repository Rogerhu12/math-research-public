# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-ray_split_contacts.md](HANDOFF-archive-2026-12-08-before-ray_split_contacts.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：ray_split_contacts

**R2119-ray-split-positive-contacts-and-a-common-frobenius-bound-for-the-original-levels**（已证明）：[完整证明](results/R2119-ray-split-positive-contacts-and-a-common-frobenius-bound-for-the-original-levels.md)。固定正奇三次幂类 $b>1$、有限 $S_0$ 及实际 $\sqrt[3]{J}/4\equiv5\bmod8$，先定 Frobenius 与射线类域后，允许任多正奇 $1728$ 接触素数在该域完全分裂。消去它们在纯三次域的二下降类而保所有指定局地类；同一个非零原迹整除全部实际异常整层积。进一步令 $A=\prod_{q\mid b,q\ge5}q$，把全部 $q\le C(S_0)A\log^5(3A)$ 加入射线模，按原商负根移去新接触后的 $d_0$ 分组得 $P_{d_0}^2\ll_{S_0}A\log^5(3A)$。特别 $b=p,p^2$ 的任意实际 Cartan 商下，原 $p$ 有只依赖 $S_0$ 的有效界。新增接触素数的数量、乘积及原分母不进入界。较弱的聚合射线平方条件目前只付 $M=\mathbf Q(\sqrt{-3})$；未证明任意原支持满足这些射线条件。

根完整核对 a60f98f 核心、d6de3af §5、a672950 §6 及 R2040/R2041 原证明；二进制 (1,-2) 非零行、半点与同一 E[3] 四线等变式、模二子模论证不调用错误 Maschke、原商分歧支持、q 等于原系数素数的超奇异排除均已付。定量比较保固定坏 Euler 因子成本，先解析选全小素窗口后定义射线域；同一局地 Frobenius 同时消费组内各商；潜乘仅用 ±(q+1) 与 d4 谐和污染界，不套好约化 Hasse。新范围为无界额外接触支持；固定总支持的旧 Sturm 结论不重计。非分裂/非射线平方支持仍是实际全局缺口，继续研究。

本次实际同步：run48167530304/job148195584868 actual git pull --rebase：公2026-12-09T09:39:57Z已读b09a7b33592d92080f42dd21ab9653a4c4be823e，私2026-12-09T09:40:05Z已读e0288f07709cea309f21db5e9736b6f49564589c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：prescribed_fermat_jacobians

**R2119-rational-formal-points-on-the-prescribed-fermat-twists-at-every-attained-level**（已证明）：[完整证明](results/R2119-rational-formal-points-on-the-prescribed-fermat-twists-at-every-attained-level.md)。原实际二分域 $F=\mathbf Q(\sqrt[3]p)$、已达 $p^a$、非整 $J$，由已付二进制单位方程先定至多 $5p^{\min(a,\delta)}$ 个 $D=(\kappa^\nu\epsilon^m)^{(3h)^{-1}\bmod p^a}$。同一原点给 $\operatorname{Tr}_{F/\mathbf Q}(\theta D Z^{p^a})=0$ 上有理点，及 $R=p^a[P]-\mathcal H$：在每个真实分母素数的形式群中非挠。对每个 $p^j$ 的全部可用斜率用真实对角群核及新部投影，并按 $S_3$ 轨道下降，得有理秩至少 $\sum_{j=1}^{a}((p-2)p^{j-1}+3)/6$，各投影独立且同时在全部原极点形式核中。$\delta=0$ 时至多五条预定扭曲，含未必全局 $p$ 次幂的非零二进制相位。没有以正根数推出不消失，也没有假定变化 Jacobian 的秩上界。

根逐式核对源3aab94f：迹方程为实际1+sθ，真极点处单坐标消失、Hessian证R非零、未歧形式群无挠；每个商的甲板阶p差类非挠强制exact p^j新部；S3轨道投影在全Galois下固定，扭曲的对角Kummer相位在共轭中消去；Burnside计数和各层正交已核。R1375裸Fermat旧迹不重计，删除将R1287误泛化至j=0的比较。原K任意，结论为真实必要秩条件；全局rank-zero消费者未付，立即继续。

本次实际同步：run48167530304/job148195584868 actual git pull --rebase：公2026-12-09T09:39:57Z已读b09a7b33592d92080f42dd21ab9653a4c4be823e，私2026-12-09T09:40:05Z已读e0288f07709cea309f21db5e9736b6f49564589c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：pure_cubic_actual_frobenius

**R2119-testing-the-prescribed-pure-cubic-phases-by-the-original-frobenius**（已证明）：[完整证明](results/R2119-testing-the-prescribed-pure-cubic-phases-by-the-original-frobenius.md)。原实际二分域 $\mathbf Q(\sqrt[3]p)$ 迫 $[J-1728]=[-3]$，所有实际 Cartan 商只在 $\mathbf Q(\sqrt{-1}),\mathbf Q(\sqrt{-2}),M,\mathbf Q(\sqrt{-6})$ 四域中。每个 $q\equiv-1\bmod24,\ q\equiv1\bmod n,\ 4q<n^2$ 同时在四域惰：原 Tate 迹排极点，原好化迹迫 $\bar J$ 超奇异。对预先确定的同一相位 $D$，真 Legendre 积必须落在至多 $(q-1)/n$ 元的陪集 $D_q^{-3}(\mathbf F_q^\times)^n$，同时满足 $1-4u$ 非平方或零及 $256(1-u)^3/u^2$ 超奇异；不同 $q$ 必须保留同一个相位。$\nu=0,a>\delta$ 时去掉单位坐标；若 $p\equiv11\bmod12,\ q=2p+1$ 为素，则强制 $q\mid\operatorname{num}(s)\operatorname{den}(s)$，或 $(5/q)=-1$ 且固定 $j=2048$ 在 $q$ 超奇异。$p\equiv59\bmod60$ 时只剩前者。不假定此类素数对无穷，不把有限可检验条件当作已排空。

根完整审e230789：四商分歧集合含自己的p处，q外号对全部候选K共用；q>3的全歧好化保同一个Fq，Tate只用±(q+1)，Hasse用严格4q<n²；实际三根差核对Legendre比，Norm D=1付陪集Dq^-3及其精确大小；零相位用已证明全局p次幂。证明独立于新Jacobian秩、裸Fermat相对秩及任何猜想。不做原异常p扫描，继续未排空的相位和全局缺口。

本次实际同步：run48167530304/job148195584868 actual git pull --rebase：公2026-12-09T09:39:57Z已读b09a7b33592d92080f42dd21ab9653a4c4be823e，私2026-12-09T09:40:05Z已读e0288f07709cea309f21db5e9736b6f49564589c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
