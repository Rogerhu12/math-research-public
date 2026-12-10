# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-10-before-finite_field_even_moment_lower_bound-fa56de7a700a.md](HANDOFF-archive-2026-12-10-before-finite_field_even_moment_lower_bound-fa56de7a700a.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：finite_field_even_moment_lower_bound

**R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments**（已证明）：[完整证明](results/R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md)。有限域引理：p≥7、q=np+1均素，z∈F_q阶p，令(1−z^s)^n=z^{f(s)}。若全部d=2,4,…,p−5的∑s^d(f(s)−f(1))为零，则q≥p(p+3)+1。偶矩消掉插值的全部≥4偶项，反射关系迫f=A+ns/2+Cs²；有限Fourier的Gauss值二阶乘差恒定，排n≤p−4并逐式排n=p−3,p−1,p+1。原曲线须另证这些矩同时为零，本引理本身不计新增原异常素覆盖。

根纸笔核对插值指数、零频补项H_k=1+pz^{-A}F_k、Gauss非零及三阶乘差；三个边界所余常数分别2p+1、6231=3·31·67、1147=31·37，均给严格矛盾。显式保留原pole矩前件，不把在有限域中可定义的log函数直接认作原圆单位的实际消失。检索旧chirp与cyclotomic-moment条目无同一引理；与旧有限Whittaker迹恢复不同。

本次实际同步：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：fixed_original_mordell_target_and_cancelling_prime_count

**R2119-a-fixed-rational-mordell-target-for-original-primes-with-cubic-cancellation**（已证明）：[完整证明](results/R2119-a-fixed-rational-mordell-target-for-original-primes-with-cubic-cancellation.md)。在原 K=E[2] 符号域、v₂J=v₃J=0、3∥p+1 的活跃own-p支，将原旋转三类迁到不随p变化的 A:y²=x³+d³J² 的同一三同源Selmer群。二处检验恰2T³−6T+3在F_p有根；各q≡1 mod3的正三次支撑处另用p^e/2立方条件。自身e+v_pJ抵消时，原二除类分歧而旋转类平凡，故两类必独立：rank A≥2或实际Sha(A′)[φ]非零。对同一E的n个此类抵消异常素，平方局部评价使Sym²Sel满射F₃ⁿ，得n≤s(s+1)/2；删除全部局部测试仅损真实失配地方数b，仍n≤(s+b)(s+b+1)/2。任多任大真极保留，旧非挠判别式点只作输入，不重计。

根核同一目标A/A′及核χK，原显式点的L反不变性与其非零下降排有理挠；旧判别式点已有出处。二处Frob比的迹−3/2与u³=w互为充要条件，根不在Fp保证范一环面，不能略过dyadic测试。p活跃时2J生成本地全部立方类，故包括此前遗漏的抵消行。多素评价的对角零/非对角±1和z₂每行±1均来自同一原各处惯性，F₃平方给真正单位矩阵；失配的局部商每处至多一维，未偷换成任意重选目标。Selmer维数仍可随原E增长，未推出绝对异常素界。

本次实际同步：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：all_even_moments_at_original_split_poles

**R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles**（已证明）：[完整证明](results/R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md)。任意原有理J、满Nns、任变K、全部三种非二次own-p型及ν≥h≥1，若原L=Q(E[p])普通类数不被p除，则每个K裂真极q（必q≡1 modp）的全部内部偶圆单位矩∑s^d f(s)=0，d=2,4,…,p−5；因此f=A+ns/2+Cs²，q≥p(p+3)+1。任一原split pole一矩失败即迫同一L的指定高镜面普通p类，且p处全裂。每矩取同一原高角j=−a−bp与Frob伴角；严格Gauss盘及角同余给所有p处真p可除，Tate仿射矩与标量矩各贡献一p，杀整ρ与universal ζ相位，余下恰原分裂极的(1−ζ^s)矩。未界普通类数，无split pole（包括整J）此结论不产生排除。

根审完整源与新稿：亲读all-depth Gauss盘和angular congruence来源，核下三型b区间长≥3、k两阈值严格超过p+1、所有高阶尾项>1+1/(p−1)，并从严格exp盘推出真local p次幂。手推theta shift的ρ指数和ζ项；B²/AB按同一整数lift消去，teich lift误差因标量次数d+2<p−1消失，仿射多项式次数d,d+1给两个必要p整除。每个d都有真正四标签非零tuple，d=2/4的有理函数极点与次数均核。全局用原S-unit的modp注入及虚单位valuation p倍，得到everywhere unram/p-split Kummer商，不把S-unit误作ordinary unit。有限域界已在9bcb304独立完整证明，此处首次补全其原曲线前件。

本次实际同步：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

原生实际 git pull --rebase 已于 2026-12-10T02:38:51.518750+00:00 完成；已读 origin/main=4f033738258d56a2e38bbcf61a1853948f537ad1，根与本课题 README blob 核对无变。

非快进后已实际 rebase；已读 origin/main=a798d344d1e523030f3aa5c261474295ca96a45f，时间 2026-12-10T02:39:07.486224+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=3fa666fdba2ee7024eef871c6a87ce4e0fd8e7b7，时间 2026-12-10T02:39:21.370636+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=d2c593eb1839b82db138be2f3993615c9852a4f7，时间 2026-12-10T02:39:35.287293+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=97468d0006c7e1c7208b3c054f9b878ae8ab523b，时间 2026-12-10T02:39:49.590700+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=0a86a145c532cd201f4afd87842ee7802ccb5c8a，时间 2026-12-10T02:40:02.858647+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=e2ddaf6a49910bda47955896f10e16cda624ebfd，时间 2026-12-10T02:40:16.846801+00:00，两 README 无变。

## 正在运行的同一原CM数字计算

完整稿在[notes/2026-12-10-marked-cm-ring-class-norms-pending-computation.md](notes/2026-12-10-marked-cm-ring-class-norms-pending-computation.md)，脚本scripts/marked_cm_original_digit_20261210.py，workflow serre-marked-cm-original-digit-272e.yml。参数p=59,71,79,83,103,107；运行之前有限表只作候选，不计已证覆盖。根已核标记消除反射、p导子CM格的nilpotent比较多一层、Hensel唯一digit；仍须实际Actions输出及script hash。后续原单位域全深稿、下三浅惰极稿、镜实环类稿已另存远端blob，继续逐项处理。

原生实际 git pull --rebase 已于 2026-12-10T02:42:21.559314+00:00 完成；已读 origin/main=1fecd15de3f1444ff747bfd253b7e2188a82d034，根与本课题 README blob 核对无变。

非快进后已实际 rebase；已读 origin/main=319b74a25f09c662c9ee46eca5773a00dd419a86，时间 2026-12-10T02:42:46.382705+00:00，两 README 无变。

非快进后已实际 rebase；已读 origin/main=03fd5bbd4cacc6be03f1cc037f233ca9345b7e3f，时间 2026-12-10T02:43:03.767285+00:00，两 README 无变。
