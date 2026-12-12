# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b905548c69b132f665210680f30f21707750c8b6。

## 近期已证明

- [**R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions**](results/R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md) 已证明。p≡1 mod8 时给出任意有理点对的有理二挠 Kummer 平方类。符号由实周期两端决定，p 指数由有理超奇异类在二类群中模四的位置决定。特别 p≡17 mod24 时，整 j 也须在每个 v_r(j) 非三倍的 r≥5、r≠p 上满足同一个显式二次检验。

- [**R2119-exact-inert-prime-traces-and-all-principal-dyadic-twist-ranks**](results/R2119-exact-inert-prime-traces-and-all-principal-dyadic-twist-ranks.md) 已证明。p≡1 mod8，原曲线模二 Eisenstein 局部化中每个 2ʲ 阶主系列恰有 2^{j−2}(e−1) 个嵌入。对每个 r≡1 mod4 且为 p 的非平方，v₂(a_r−1−r)=2^{2−j}，含四次型；任意多个这样的素数给出的每个实扭都恰为秩一。利用剩余表示与普通二进格去掉模八限制。

- [**R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs**](results/R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs.md) 已证明。所有 p≡1 mod8 的实际真极点 r，其实四次子域中四个指定圆单位的二次剩余符号不能交替。这个可直接计算的禁式在 r≡±1 mod p 两类中各排掉恰 1/8。记录实际尖点时，由实分支唯一确定必须同号的相邻两项。

- [**R2119-twist-ranks-from-a-single-local-valuation-on-every-eisenstein-branch**](results/R2119-twist-ranks-from-a-single-local-valuation-on-every-eisenstein-branch.md) 已证明。对每个 p≡1 mod8 和原曲线上任一模二 Eisenstein 提升 f，任取有限个奇素数 r≠p 满足 v₂(a_r(f)−r−1)≤1，其素判别特征乘积对应的扭曲恰有解析秩为奇偶性所迫的最小值。包含非二次局部型、非整闭 Hecke 环与等号边界。条件可在实际曲线之前检验。

- [**R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field**](results/R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field.md) 已证明。p≡9 mod16 时对任意多个互异的 3 mod4 非剩余素数取负平方根并添 √p，素级 Eisenstein 因子恰在 ε_p 乘偶数个负素判别特征上有秩一，其余全零。用原曲线整格和 CM 除子符号分解去掉导子因子个数限制。

- [**R2119-infinite-multiquadratic-rank-zero-for-the-prime-level-companion**](results/R2119-infinite-multiquadratic-rank-zero-for-the-prime-level-companion.md) 已证明。p≡9 mod16 时，由全部 3 mod4 非剩余素数的负平方根生成的无限多二次域上，每个素级二进 Eisenstein 因子只有有限多个点。再添 √p 后所有虚特征方向仍为零秩。一般 p≡1 mod8 时给出满足此结论的分支数下界。四个二次特征的秩表适用于所有奇类数惰性域。

- [**R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision**](results/R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision.md) 已证明。每个有理超奇异好约化的全部有框提升，在每个模 pᴺ 精度恰为同一素数 r 的一条 CM 下降同源射线上以 p^{N−1} 为周期的一整圈。允许改变初始导子时全体顶点可共用同一 CM 域和 r。所有有理轨道迹属于同一循环 Hecke 模。

- [**R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors**](results/R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors.md) 已证明。任意 p≡1 mod8 和不同的 q,r≡3 mod4 非剩余素数，全部二进 Eisenstein 提升扭以实特征 χ_{qr} 后均有单零。更一般地按分歧理想类在二类群中位置的加权和判定，含共导子；p≡9 mod16 时还强制每个素级二次扭再扭以 χ₈ 有单零。

## 当前缺口和工作文件

同一二次条件只控制一部分相遇素数，需把不同 CM 基点的限制与实际符号域、局部惰性及总高度合并。

比较非交换旋转特征上的实际点和 CM 轨道对数，继续加强好素数上的相遇约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
