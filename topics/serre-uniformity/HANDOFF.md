# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d331a51b76e6f9dcc30a071a9c43c3152e7313e0。

## 近期已证明

- [**R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes**](results/R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes.md) 已证明。实际原直线差在 r 新正号精确 rp² 级也有 Eisenstein 商，阶至少 h/gcd(h,log_a r)，h 是 gcd(e,r+1) 的素于六部分。规定原根同余级同时检测两种符号的全部惯性与旋转配对，两符号总秩至少 ∑(m_s−1)(b_s−1)。用特征 s 的权二障碍去掉正号旧形式。

- [**R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support**](results/R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md) 已证明。每个 p>37 的原曲线有支撑于 p 惰性极大序 CM 点的有理整系数一次除子。任意该域类数 h 的 CM 迹在基级有模 m/gcd(m,h) 的自由 Eisenstein 支撑。每个检出的主系列满足 L′(f,1)L(f⊗χ_K,1)≠0。因此基级秩下界在没有非 CM 有理点时也成立。

- [**R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime**](results/R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md) 已证明。任意 r≥5 不等于 p，Y_r 的有理尖点子群去掉 2、3 后，负号为阶 e 和 p(r−1) 的两循环因子直和，正号为阶 gcd(e,(r+1)S) 的循环群。负号全在新对偶，正号与新对偶之交阶 gcd(e,r+1)。负号首因子过极化核恰损失 m。给出原点上两符号普通 Kummer 类。

- [**R2119-the-exact-local-kummer-class-of-every-original-isogeny-path**](results/R2119-the-exact-local-kummer-class-of-every-original-isogeny-path.md) 已证明。原有理标记出发的任意不同度数、任意长素于 p 同源路径，目标的任一零次组合 Z 的局部 T₀ 恰为 p 的 −B∑nⱼlog Φ(Eⱼ)/Φ(E₀) 次幂。模 m 次幂给出原 Jacobian 有理尖点生成元的普通 Kummer 配对。每个 q≠p 的有理迹差都给 p^{36(q−1)log q}。

- [**R2119-one-supersingular-function-for-all-original-discriminant-ratios**](results/R2119-one-supersingular-function-for-all-original-discriminant-ratios.md) 已证明。在超奇异点用 Hasse 不变量导数除 Kodaira–Spencer 配对得到 D，令 Φ=Δ^{p+1}/D^{12}。每条 r 同源都有 u_A^{p+1}=r^{12}Φ(E/A)/Φ(E)。其对数与 Lecouturier 第一高阶 Eisenstein 元相差常数及因子，质量为 Merel 对数的 −8 倍。

- [**R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra**](results/R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra.md) 已证明。原 J_ns⁺(p) 的好 Hecke Eisenstein 指数在 s≥5 整除 e 的部分恰等于 gcd(e,Merel 对数) 的 s 部。每个有理一次类的每条有理迹差在自由支撑上精确达到此上界。以两个降级扭的同时迹、钻石群环及留数定理证明上界。

- [**R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian**](results/R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md) 已证明。对原 X_ns⁺(p) 任一有理一次类 P 及每个 q≠p，T_qP−(q+1)P 在 J(Q) 的自由 Hecke 轨道都有模 m 的 Eisenstein 商，m 是 e 和 Merel 对数的最大公因数的素于六部分。于每个 s^u∥m 强迫至少 u 种 s 幂惯性阶。无辅助级及扩域损失。

- [**R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six**](results/R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md) 已证明。原 J_ns⁺(p) 几何尖点子群的有理不动部分去掉 2、3 后恰为循环群，阶为 gcd(e,Merel 对数) 的素于六部分 m。显式生成元在全部原同源目标差的普通 Kummer 配对等于 T₀ 模 m 次幂。以局部超奇异模型证满阶，不需假定有全局例外点。

## 当前缺口和工作文件

如何比较两符号的实际独立支撑与强制根数，分离非 CM 原点和普适的有理迹现象。

计算整条实际直线表示的根数，查找可限制正符号有理秩的非消失输入。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
