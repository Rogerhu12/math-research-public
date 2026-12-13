# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5f0f0987037f83146658964ae38190503aeb5898。

## 近期已证明

- [**R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations**](results/R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations.md) 已证明。固定角 z 的度数和 pm 双同源计数逐项化为同一 Moret–Bailly 直线除一个点外 p² 个主极化曲面上范数 m 的椭圆映射计数，保留微分权。用反等距图的 p² 种提升穷尽直线

- [**R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves**](results/R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves.md) 已证明。任何杀分歧 Shimura 像的线性泛函给出所有超奇异曲线对上度数和 pm 的双同源角分布恰为 A+Bz²+Cz⁻²，端项由短 Hecke 路径决定。升权使整个超奇异模块可见

- [**R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters**](results/R2119-the-binary-word-of-a-cm-path-at-three-forces-strict-characters.md) 已证明。p≡7 mod 24、2 扭好超奇异、p 落导子二 x′_a 且二挠符号在 3 分歧时，非零严格类在 ⟨a⟩ 上必须忠实。X₀(16) 的 2 单位模 3 剩余位沿定向同源链区分全部类

- [**R2119-integrality-and-height-on-the-odd-ternary-identity**](results/R2119-integrality-and-height-on-the-odd-ternary-identity.md) 已证明。立方 J 的真实三旋转号若为 λδ_r，r 为两大系数中一个三模四素数，则 n=r₁r₂ 充分大时 J 必整且 h(J)≪n^{2+ε}。三处旧 Steinberg 与两个尖系的扭后根数为正

- [**R2119-simultaneous-trace-zero-lifts-through-complete-odd-towers**](results/R2119-simultaneous-trace-zero-lifts-through-complete-odd-towers.md) 已证明。一处实际四次惯性在辅助域和一批奇系数旋转域上均消失时，任一同时外号元素可保持辅助值、全部剩余矩阵和圆分角色，同时在所有选定完整塔上迹为零。故立方奇退化支不能仅靠加深三幂强迫非零迹

- [**R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold**](results/R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md) 已证明。双行列式退化的立方 J 分支，辅助号为偶时三旋转域判别式必超任意幂。为奇且该域多项式大时，其角色只能是 λδ_r，r 是选中三模四系数且有真实四次惯性。中心扭保留全部分母

- [**R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient**](results/R2119-both-ordinary-branches-force-the-full-elementary-ray-quotient.md) 已证明。相同坏素数须在 H 的模 4p 射线类群全部相关初等二商分裂，秩恰为 2r_a。用连接二挠到 Lie 的同构穿过非约化 Hecke 环，两个分支的惯性限制给满 H¹

- [**R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source**](results/R2119-a-common-elementary-extension-at-all-bad-primes-of-a-dyadic-source.md) 已证明。p≡7 mod 8 在 2 扭好超奇异、p 落导子二非高斯块时，所有真极点、两种符号的奇分歧及不满足高斯表示的普通接触均须在同一 H 上初等二扩张全分裂。给出固定类中的精确比例和严格类秩二择一

## 当前缺口和工作文件

单点计数仍可能很大，同一直线上有多个分解点可比较

把沿不同分解点的角分布同时写成行列式幂核，并计算有限域矩阵的核与秩

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
