# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f63757aa4460a9c7258fc9388571fec0fb6ab398。

## 近期已证明

- [**R2119-pairing-arbitrary-local-points-on-the-original-normalizer**](results/R2119-pairing-arbitrary-local-points-on-the-original-normalizer.md) 已证明。任意两个 X_ns⁺(p)(Q_p) 点之差的普通 Kummer 配对为 p^{−3log(Φ₁/Φ₂)} 模 m 次幂。无特征零同源和原域好约化要求。利用 p 级惯性排除形变参数赋值小于一，再在闭圆盘上比较。全局有理点对给出所有相遇素数上的幂剩余条件。

- [**R2119-the-rational-cusp-invariants-including-two-and-three**](results/R2119-the-rational-cusp-invariants-including-two-and-three.md) 已证明。计入 2、3 后原曲线的几何尖点子群有理不动部分仍为循环群，精确阶 gcd(e/d,dθ′(1))，d=12/gcd(12,p+1)，θ 为 Carlucci 元。由主除子模的余不变量及分母精确阶得到。

- [**R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared**](results/R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md) 已证明。对每个 p≥5，权二平凡特征 p² 新形式不存在模 p 迹 T_q≡1+q 的系统。控制中间尖点的严格分母，再以低于 Hasse 滤过的权作一级迹。故 p>37 时原 Jacobian 的全部素于六有理扭点恰为阶 m 的有理尖点循环群。

- [**R2119-the-kummer-self-pairing-of-the-rational-cusp-generator**](results/R2119-the-kummer-self-pairing-of-the-rational-cusp-generator.md) 已证明。有理尖点生成元 Q 的 Kummer 自配对在 p 的赋值模 m 恰为 −6B(e/m)∑i²l_i，其中 l_i 是除法单位的各尖点阶。故在 J(Q) 整体去扭后可保留的最大检测模数为 m₀=gcd(m,(e/m)∑i²l_i)，且仍满射。对任意奇偶 e 用首项和驯分歧显式下降。

- [**R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal**](results/R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md) 已证明。在原 J_ns⁺(p) 上，素于 6p 的全部有理扭点恰等于有理尖点子群的相应部分，为阶 m 的循环群。以模 s 的 Cartier 不动微分、Steinberg 单子模及双陪集上的二阶差分控制生成元个数。排除 s | p+1 的奇阶超尖表示。

- [**R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes**](results/R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes.md) 已证明。实际原直线差在 r 新正号精确 rp² 级也有 Eisenstein 商，阶至少 h/gcd(h,log_a r)，h 是 gcd(e,r+1) 的素于六部分。规定原根同余级同时检测两种符号的全部惯性与旋转配对，两符号总秩至少 ∑(m_s−1)(b_s−1)。用特征 s 的权二障碍去掉正号旧形式。

- [**R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support**](results/R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md) 已证明。每个 p>37 的原曲线有支撑于 p 惰性极大序 CM 点的有理整系数一次除子。任意该域类数 h 的 CM 迹在基级有模 m/gcd(m,h) 的自由 Eisenstein 支撑。每个检出的主系列满足 L′(f,1)L(f⊗χ_K,1)≠0。因此基级秩下界在没有非 CM 有理点时也成立。

- [**R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime**](results/R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md) 已证明。任意 r≥5 不等于 p，Y_r 的有理尖点子群去掉 2、3 后，负号为阶 e 和 p(r−1) 的两循环因子直和，正号为阶 gcd(e,(r+1)S) 的循环群。负号全在新对偶，正号与新对偶之交阶 gcd(e,r+1)。负号首因子过极化核恰损失 m。给出原点上两符号普通 Kummer 类。

## 当前缺口和工作文件

统一排除满足全部相遇素数条件的非 CM 原点，并在 m=1 时寻找不消失的辅助正负号约束。

把比较扩至 CM 迹并用有理扭点自配对控制非 CM 差的全部特征零支撑。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
