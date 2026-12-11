# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：30a941d7cc0063156b0597f1b9fbf38c74e78f27。

## 近期已证明

- [**R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class**](results/R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md) 已证明。对任意三次原域，全部整数标准 CM 除子的二标记单位值均受同一个普通类数因子控制。非零 D 检测存在当且仅当域为复三次、唯一二进位且p不除类数。两二进位时全部 a₂=1 新商上的 CM 标准像还在有理数系数下消失。

- [**R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace**](results/R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace.md) 已证明。整 B2、v₃(u)=0、3∥p+1 时，至少一个实际 primitive 三下降类给 F=M∛(2ξ) 上处处非歧三次扩张，且完全分裂 F/M 的全部歧素。该特定 genus character 提升出 M 上 Heisenberg 阶27非歧层，并强制实际纯三次 U=Q∛(2ξ) 的3类群非零。

- [**R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group**](results/R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md) 已证明。实际 fundamental cuspidal p 同源的局部常值核条件恰为 conductor≤e_v，双核恰为 U_e。全局两侧 Selmer 精确等于射线类群字符与同一 p 单位映射的核，p 不分歧时普通 S 类群项完全保留。无惯性不变量的实际 Galois 类型在 p 处局部 p 次幂。

- [**R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field**](results/R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md) 已证明。B2且3∥p+1时，在每个 q∤6p 的正三次缺陷素数处，实际 κ_p 的完整局部类为 (d p*)^s，含此前未定的单位部分。两条实际扭曲的局部类恰为 p* 与 d/p*，同点下降又迫互补支的指定三次剩余条件，覆盖全部此类 q。

- [**R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point**](results/R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md) 已证明。对每个充分大 p，可在看原 E 之前选 r∼(logp)^(2+ε) 及一个唯一基本 rp² 商。所有实际整原点在该同一商上都有非 CM 来源的真实 St_r 非挠分量，r-line 域 Kf 秩至少一。证明统一控制 growing r 的两对数常数、exact cuspidal p 类、旧部和全部有限型。

- [**R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level**](results/R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) 已证明。任意 r≠±1 modp 且 v_p(r^(p−1)−1)=1 时，精确 rp² 的基本尖点型 Eisenstein p 进系统恰有一个，a_r=1、w_{p²}=1，其已选基本片整 Hecke 像为 Z_p。任意四元数理想类数均可处理，伴随权由 Hasse 不变量与另一尖点常数排除。

- [**R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces**](results/R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md) 已证明。B2、3∥p+1、v₃u=0 时，两条实际形式群三分之一点的下降类在 Q₃ 都为立方，乘积精确为 κ₂^mκ_p^(−m/s)。至少一条真实迹为 3 倍点且非 9 倍点。J 整时同一对下降类至多三种，其局部范数测试成为单变量 F₃ 线性系统。

- [**R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point**](results/R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point.md) 已证明。每个充分大整原点在 37<r≡1 mod6 且 r≤p^(1/23−δ) 的全部辅助素数处都有满像。尤其 r 在 (log p)^(2+ε) 的半长区间内，除比例 O((log p)^(−ε/2)) 外又都非 Wieferich。这消去同时选择小满像辅助位与非零 Fermat 商的障碍。

## 当前缺口和工作文件

换 CM 阶、二同源、p 标记或 CM 二次域不能消去 p 类数障碍。结论不涉及 CM 子群的 p 饱和，实际点仍需高阶下降或统一局部对数约束。

转向同一实际点的明确高阶 Kummer 模块与相容下降，继续处理变化类群和全部真极点深度。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
