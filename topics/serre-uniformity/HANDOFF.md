# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：8675be769ccee5fd1fd41e4f65d44cdc4867be8b。

## 近期已证明

- [**R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field**](results/R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md) 已证明。B2且3∥p+1时，在每个 q∤6p 的正三次缺陷素数处，实际 κ_p 的完整局部类为 (d p*)^s，含此前未定的单位部分。两条实际扭曲的局部类恰为 p* 与 d/p*，同点下降又迫互补支的指定三次剩余条件，覆盖全部此类 q。

- [**R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point**](results/R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md) 已证明。对每个充分大 p，可在看原 E 之前选 r∼(logp)^(2+ε) 及一个唯一基本 rp² 商。所有实际整原点在该同一商上都有非 CM 来源的真实 St_r 非挠分量，r-line 域 Kf 秩至少一。证明统一控制 growing r 的两对数常数、exact cuspidal p 类、旧部和全部有限型。

- [**R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level**](results/R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) 已证明。任意 r≠±1 modp 且 v_p(r^(p−1)−1)=1 时，精确 rp² 的基本尖点型 Eisenstein p 进系统恰有一个，a_r=1、w_{p²}=1，其已选基本片整 Hecke 像为 Z_p。任意四元数理想类数均可处理，伴随权由 Hasse 不变量与另一尖点常数排除。

- [**R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces**](results/R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md) 已证明。B2、3∥p+1、v₃u=0 时，两条实际形式群三分之一点的下降类在 Q₃ 都为立方，乘积精确为 κ₂^mκ_p^(−m/s)。至少一条真实迹为 3 倍点且非 9 倍点。J 整时同一对下降类至多三种，其局部范数测试成为单变量 F₃ 线性系统。

- [**R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point**](results/R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point.md) 已证明。每个充分大整原点在 37<r≡1 mod6 且 r≤p^(1/23−δ) 的全部辅助素数处都有满像。尤其 r 在 (log p)^(2+ε) 的半长区间内，除比例 O((log p)^(−ε/2)) 外又都非 Wieferich。这消去同时选择小满像辅助位与非零 Fermat 商的障碍。

- [**R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces**](results/R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md) 已证明。B2 且 3∥p+1 时，两条真实三次特征迹在指定有理 Mordell 曲线上均为 6 倍点。各自唯一的三进形式群三分之一点为有理偶点，并精确相加等于原细块。这给同一个原轨道实现的两条对角三次及确定的下降类乘积。

- **R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order**（已证明）：[完整证明](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)。B2 的每个真实三次细块在所有允许 p、全部高度和两种 v₃u 情况下都位于 A₁ 的无挠三进形式群，并且 Kummer 值非零。因此每块无限阶，3∥p+1 时至少一条指定有理 Mordell 特征迹无限阶，全部旧整高度例外和挠点候选已消去。

- **R2119-two-actual-kummer-detections-share-an-eisenstein-newform**（已证明）：[完整证明](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)。完整二标记 Jacobian 满足 J(Q₂)[m]=F_pD。细三级覆盖的分量群 p 部至多阶 p，主极化及局部 Tate 对偶迫 D 落在每个 Hecke 二分的一侧。因此两组已排挠的非零实际 D 检测共享基本新形式。变量复三次域唯一二进位且 p 不除类数时，整原点与同域 CM 除子现已落在同一标准秩一商。

## 当前缺口和工作文件

这些同时剩余条件尚未证明普遍冲突。惰性素处仍没有单位剩余障碍，必须保留原点的全局同时有理性或寻找统一高度约束。

联用实际 Cartan 局部谱与同点三下降，并继续精确同源 Selmer 群对变化类群及原标准点的限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
