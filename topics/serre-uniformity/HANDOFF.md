# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c2d7af0a8734fdb47c33f6828689c175c7e53857。

## 近期已证明

- **R2119-the-half-power-window-for-external-support-on-the-actual-gross-system**（已证明）：[完整证明](results/R2119-the-half-power-window-for-external-support-on-the-actual-gross-system.md)。固定实际域的 Gross 平均在 √B≤p^{1/2−ε} 非消失，也允许二分歧且实际角在二未歧。p≡3 mod 8、二惰三惯、二标号在二未歧的所有原曲线必有 U₀S_odd≫p^{1/2−ε}。无需预设支撑或非整性，正奇 1728 接触全部消去。

- **R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class**（已证明）：[完整证明](results/R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md)。所有实际 p 及任意原 K，指定 Gross 系统或三配对系统缺任意一个允许旋转阶，必有 h(J)≪p^{1+ε}，包括整不变量。由 R2065(11)，类数一的九域对充分大 p 在每个指定系统上都必须出现全部允许阶。

- **R2119-sparse-nonrational-traces-across-all-attained-levels-of-a-class-number-one-normalizer-field**（已证明）：[完整证明](results/R2119-sparse-nonrational-traces-across-all-attained-levels-of-a-class-number-one-normalizer-field.md)。类数一域全部实达层合积 P 的同时迹稀疏界。相应差角色均非主时，高斯及其余非 Eisenstein 域 U≫P^{4exp(2/3)−ε}，Eisenstein 及其余非高斯域 V≫P^{4√e−ε}。高斯 U>1 和 Eisenstein V>1 自动激活。

- **R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts**（已证明）：[完整证明](results/R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts.md)。p≡5 mod 8 的带号 4p 系统，真极 r₀≡7 mod 8，正判别式 d=r₀R，R 是奇数个满足文中条件的正接触。若辅助域分裂数 s 满足 (−1)^s=(r₀/p)₄，则同源提升失败迫实际因子秩零，排除原点。

- **R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle**（已证明）：[完整证明](results/R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle.md)。任意变化虚二次域 k 诱导的二重、平凡中心 CM 新形式，在同一整周链上的全部系数嵌入周期要么全零，要么最大值 ≥exp(−C(log(2N)+√D log²(2D)/h(k)))。常数不依赖链长度、系数域次数及导子。

- **R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant**（已证明）：[完整证明](results/R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant.md)。N 为任意实际非分裂素幂积，三次接触和在各层均为线性的四次接触的赋值对数和分别 ≪2^{ω(N)−1}h(J)/N。另核同一实际角的精确外导子。单层及合成层均给出独立证明。

- **R2119-quadratic-torus-projections-at-arbitrarily-many-primes-of-the-signed-steinberg-form**（已证明）：[完整证明](results/R2119-quadratic-torus-projections-at-arbitrarily-many-primes-of-the-signed-steinberg-form.md)。p≡5 mod 8 的真实带号 4p 系统，排除 −8R 及有一个指定极的 d,−4d 等多素判别式族。R 的正奇接触可任意多；另由带号 Brandt 同余确定两个相邻剩余格。

- **R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant**（已证明）：[完整证明](results/R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant.md)。p≡11 mod 24 且 K=I，二标导子去 p 后 ≤p^{1−ε}，实际高斯四次靶参数 b 的平方类只能是 ±1 或 ±disc F；p 在 F 歧只余后两类。反向二挠差异还钉死普通约化自同态环的二部。

## 当前缺口和工作文件

类数一满支撑已足以得到原曲线上的排除；较大外支撑、其他二进型和一般变域仍不能统一排除。

区分二惰的六个类数一域，隔离仅由 CM 单位贡献的活动支，再寻不付外导子的正号系统。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
