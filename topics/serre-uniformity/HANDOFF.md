# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：47b1ef319f9c0ce71bbf3959c95d41c401a543fe。

## 近期已证明

- [**R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel**](results/R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel.md) 已证明。非立方近二次时 T≥P^(1/5+ε)。把三循环测度中单位质量右移得到紧核平均≤3(1−exp(−2/3))/2，卷积差只付原函数超调部分

- [**R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes**](results/R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes.md) 已证明。任一实际域 K≠M 的系数 r 给 M 惰性且 K 分裂的真实迹检验。最小负层积四次方≪(rD_K)^(1+ε)，近二次迫 rD_K≥T^(12/7+a)

- [**R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings**](results/R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md) 已证明。惰性一阶核强制 Gross 格与对偶格上的二次调和 theta 同时模 p 消失，后一个由无损 Fricke 迹降到 p/2+3 后作 Shimura 谱排除

- [**R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition**](results/R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition.md) 已证明。用 ker χ_M 的逐次最小负权基与对偶子空间的导子和，证明非立方近二次时正权实际二次域至少有五个线性无关

- [**R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections**](results/R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections.md) 已证明。正二进赋值中除至少十五的三倍数外，实际标记点模四必与五个指定 CM 截面之一重合，含野稳定子及赋值十二情形

- [**R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields**](results/R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields.md) 已证明。近二次时四个最大商域以外的层积≥T^(1/6+a)≥P^(1/48+a/8)，至少五个域各承担固定正权。用两组三字符导子预算与补符号切断四域集中。

- [**R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field**](results/R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field.md) 已证明。p≡1 mod 4 且模四重合而 p 顶点不同，奇类数 m 强制固定 HF 的二类秩≥2m/3−1。用二进非分歧倍点与惯性不变量的正合性。

- [**R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition**](results/R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md) 已证明。非立方近二次过渡时 T≥P^(1/8+ε)。用四循环跳变迫三循环卷积立方根的尾密度≤1，再用有符号三次 Hecke 核的正原函数作定量微分比较。

## 当前缺口和工作文件

三次导子区间已收至 1/5<log_P T，仍需结合逐次最小权和分歧条件排除其余区间

用 1/5 下界处理小秩符号关系与正非三倍赋值处全部实际系数的公共限制

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
