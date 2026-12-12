# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5cab58df0a5295386d5c366741fb0831e44bf269。

## 近期已证明

- [**R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared**](results/R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md) 已证明。对每个 p≥5，权二平凡特征 p² 新形式不存在模 p 迹 T_q≡1+q 的系统。控制中间尖点的严格分母，再以低于 Hasse 滤过的权作一级迹。故 p>37 时原 Jacobian 的全部素于六有理扭点恰为阶 m 的有理尖点循环群。

- [**R2119-the-kummer-self-pairing-of-the-rational-cusp-generator**](results/R2119-the-kummer-self-pairing-of-the-rational-cusp-generator.md) 已证明。有理尖点生成元 Q 的 Kummer 自配对在 p 的赋值模 m 恰为 −6B(e/m)∑i²l_i，其中 l_i 是除法单位的各尖点阶。故在 J(Q) 整体去扭后可保留的最大检测模数为 m₀=gcd(m,(e/m)∑i²l_i)，且仍满射。对任意奇偶 e 用首项和驯分歧显式下降。

- [**R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal**](results/R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md) 已证明。在原 J_ns⁺(p) 上，素于 6p 的全部有理扭点恰等于有理尖点子群的相应部分，为阶 m 的循环群。以模 s 的 Cartier 不动微分、Steinberg 单子模及双陪集上的二阶差分控制生成元个数。排除 s | p+1 的奇阶超尖表示。

- [**R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes**](results/R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes.md) 已证明。实际原直线差在 r 新正号精确 rp² 级也有 Eisenstein 商，阶至少 h/gcd(h,log_a r)，h 是 gcd(e,r+1) 的素于六部分。规定原根同余级同时检测两种符号的全部惯性与旋转配对，两符号总秩至少 ∑(m_s−1)(b_s−1)。用特征 s 的权二障碍去掉正号旧形式。

- [**R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support**](results/R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md) 已证明。每个 p>37 的原曲线有支撑于 p 惰性极大序 CM 点的有理整系数一次除子。任意该域类数 h 的 CM 迹在基级有模 m/gcd(m,h) 的自由 Eisenstein 支撑。每个检出的主系列满足 L′(f,1)L(f⊗χ_K,1)≠0。因此基级秩下界在没有非 CM 有理点时也成立。

- [**R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime**](results/R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md) 已证明。任意 r≥5 不等于 p，Y_r 的有理尖点子群去掉 2、3 后，负号为阶 e 和 p(r−1) 的两循环因子直和，正号为阶 gcd(e,(r+1)S) 的循环群。负号全在新对偶，正号与新对偶之交阶 gcd(e,r+1)。负号首因子过极化核恰损失 m。给出原点上两符号普通 Kummer 类。

- [**R2119-the-exact-local-kummer-class-of-every-original-isogeny-path**](results/R2119-the-exact-local-kummer-class-of-every-original-isogeny-path.md) 已证明。原有理标记出发的任意不同度数、任意长素于 p 同源路径，目标的任一零次组合 Z 的局部 T₀ 恰为 p 的 −B∑nⱼlog Φ(Eⱼ)/Φ(E₀) 次幂。模 m 次幂给出原 Jacobian 有理尖点生成元的普通 Kummer 配对。每个 q≠p 的有理迹差都给 p^{36(q−1)log q}。

- [**R2119-one-supersingular-function-for-all-original-discriminant-ratios**](results/R2119-one-supersingular-function-for-all-original-discriminant-ratios.md) 已证明。在超奇异点用 Hasse 不变量导数除 Kodaira–Spencer 配对得到 D，令 Φ=Δ^{p+1}/D^{12}。每条 r 同源都有 u_A^{p+1}=r^{12}Φ(E/A)/Φ(E)。其对数与 Lecouturier 第一高阶 Eisenstein 元相差常数及因子，质量为 Merel 对数的 −8 倍。

## 当前缺口和工作文件

尚须从局部 Kummer 检测中区别全局非 CM 原点，尤其 m=1 时没有这项扭点。

考察无特征零同源关系的超奇异原点与 CM 提升之差，并在辅助正号层继续比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
