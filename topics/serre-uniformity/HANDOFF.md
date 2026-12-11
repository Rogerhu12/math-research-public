# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：474b5163208a2ad80e3c56180657f3467f4c643c。

## 近期已证明

- [**R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level**](results/R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) 已证明。任意 r≠±1 modp 且 v_p(r^(p−1)−1)=1 时，精确 rp² 的基本尖点型 Eisenstein p 进系统恰有一个，a_r=1、w_{p²}=1，其已选基本片整 Hecke 像为 Z_p。任意四元数理想类数均可处理，伴随权由 Hasse 不变量与另一尖点常数排除。

- [**R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces**](results/R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md) 已证明。B2、3∥p+1、v₃u=0 时，两条实际形式群三分之一点的下降类在 Q₃ 都为立方，乘积精确为 κ₂^mκ_p^(−m/s)。至少一条真实迹为 3 倍点且非 9 倍点。J 整时同一对下降类至多三种，其局部范数测试成为单变量 F₃ 线性系统。

- [**R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point**](results/R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point.md) 已证明。每个充分大整原点在 37<r≡1 mod6 且 r≤p^(1/23−δ) 的全部辅助素数处都有满像。尤其 r 在 (log p)^(2+ε) 的半长区间内，除比例 O((log p)^(−ε/2)) 外又都非 Wieferich。这消去同时选择小满像辅助位与非零 Fermat 商的障碍。

- [**R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces**](results/R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md) 已证明。B2 且 3∥p+1 时，两条真实三次特征迹在指定有理 Mordell 曲线上均为 6 倍点。各自唯一的三进形式群三分之一点为有理偶点，并精确相加等于原细块。这给同一个原轨道实现的两条对角三次及确定的下降类乘积。

- **R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order**（已证明）：[完整证明](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)。B2 的每个真实三次细块在所有允许 p、全部高度和两种 v₃u 情况下都位于 A₁ 的无挠三进形式群，并且 Kummer 值非零。因此每块无限阶，3∥p+1 时至少一条指定有理 Mordell 特征迹无限阶，全部旧整高度例外和挠点候选已消去。

- **R2119-two-actual-kummer-detections-share-an-eisenstein-newform**（已证明）：[完整证明](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)。完整二标记 Jacobian 满足 J(Q₂)[m]=F_pD。细三级覆盖的分量群 p 部至多阶 p，主极化及局部 Tate 对偶迫 D 落在每个 Hecke 二分的一侧。因此两组已排挠的非零实际 D 检测共享基本新形式。变量复三次域唯一二进位且 p 不除类数时，整原点与同域 CM 除子现已落在同一标准秩一商。

- **R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level**（已证明）：[完整证明](results/R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md)。对 p≥7，X_ns⁺(p) 的全部特征零组成均无模 p 的 1⊕χ_p Eisenstein 系统。主系列的正规化子反射迫 χ(−1)=1，连同尖点型的温和好化及常核下降，使假设的有理 p 挠与零 Selmer 群矛盾。因此整个二旧 Tate 模的相应局部化为零。

- **R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family**（已证明）：[完整证明](results/R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md)。B2 且 v₃u=0 时，对所有充分大 p，真实三次块挠点强制 J 整、3∥p+1、v_pJ>0、v_pJ≡(p+1)/3 mod3 及 u/8≡5或7 mod12。特别是 9∣p+1 或 3∣v_pJ 的整个高度范围均已证明每块无限阶。

## 当前缺口和工作文件

唯一 p 进系统尚未限制原点在变化 r 分点域中的自由秩、p 类群或局部深度。不能把这一局部系数结论解释成全局新形式系数域为 Q。

把多项式对数大小的预选辅助素、唯一系统和原点统一检测联用，继续寻找实际点的全局高度约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
