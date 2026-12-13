# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：77fdf13e182e6fa8e041ae536145da712b26c1bd。

## 近期已证明

- [**R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold**](results/R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md) 已证明。双行列式退化的立方 J 分支，辅助号为偶时三旋转域判别式必超任意幂。为奇且该域多项式大时，其角色只能是 λδ_r，r 是选中三模四系数且有真实四次惯性。中心扭保留全部分母

- [**R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient**](results/R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient.md) 已证明。相同坏素数须在 H 的模 4p 射线类群全部相关初等二商分裂，秩恰为 2r_a。用连接二挠到 Lie 的同构穿过非约化 Hecke 环，两个分支的惯性限制给满 H¹

- [**R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source**](results/R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source.md) 已证明。p≡7 mod 8 在 2 扭好超奇异、p 落导子二非高斯块时，所有真极点、两种符号的奇分歧及不满足高斯表示的普通接触均须在同一 H 上初等二扩张全分裂。给出固定类中的精确比例和严格类秩二择一

- [**R2119-each-eisenstein-self-bracket-lowers-to-a-complementary-first-bracket**](results/R2119-each-eisenstein-self-bracket-lowers-to-a-complementary-first-bracket.md) 已证明。r+s=p+1 时 g_{U_p[G_r,G_r]_{s−2}}=−(s+1)[G_r,G_s]₁/3。用超奇异局部三次系数只留下两对导数，给出逐个权而非仅张成空间的等式

- [**R2119-two-level-one-tests-give-the-entire-ramified-shimura-image**](results/R2119-two-level-one-tests-give-the-entire-ramified-shimura-image.md) 已证明。对偶分歧 Shimura 像精确等于两个一级整权空间的线性像和，系数是所有 i+j=pm 的 Hecke 乘积的首项和及二次加权和。无需半单假设或 Hecke 闭包

- [**R2119-the-ramified-shintani-image-is-a-span-of-half-integral-weight-brackets**](results/R2119-the-ramified-shintani-image-is-a-span-of-half-integral-weight-brackets.md) 已证明。角向中央判别式 p* 的 Shintani 像恰是 U_p[G_{p−1−2e}(4τ),θ]_e 的张成。逐个广义系统全张成当且仅当中央符号为单位。用 Farey 路径给出非平方判别式项的有限公式

- [**R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients**](results/R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients.md) 已证明。分点塔非阿贝尔子域若漏掉任何系数外的参与分歧，则所有参与系数均三模四，漏掉的每个素数引起相同非空分歧型，且不同塔的中心像给出固定的向量值二次角色关系

- [**R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield**](results/R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield.md) 已证明。任意多个异常大素数全塔的任意非阿贝尔正规闭包子域，判别式必承受至少一个完整实际域的分歧根。全为中心残余时每个参与系数本身及其全部旋转分歧均保留，关键为两个惯性群的换位子

## 当前缺口和工作文件

奇退化号本身等于三旋转号时，其负陪集全为反射

检验所有三幂塔能否在任意多项式判别式辅助域上强迫非零迹，再考察中央值

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
