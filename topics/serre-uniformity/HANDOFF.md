# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1ddd5f2edefe6c2bcfcf6804a9556163197661d2。

## 近期已证明

- **R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion**（已证明）：[完整证明](results/R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion.md)。Eisenstein 真实共同伴侣且 V=1，伴侣二挠三次角色非平凡。若原二标域 F 不等于有理域或 M，得 UD≫P^{4−ε}；若 F=M 且两个非平凡二挠三次域不同，推广 R2114 到 U≫P^{4−ε}。

- **R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group**（已证明）：[完整证明](results/R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group.md)。带号 Steinberg 降层的同源 Selmer 群上，对任意奇数个指定真极，Cassels 配对的 p 行在 q_j 列的符号为 −(q_j/p)₄(−1)^{s_j}。一极时全二 Selmer 维数精确为 1 或 3。

- **R2119-the-dyadic-condition-removes-the-residue-modulo-eight-of-the-true-odd-pole**（已证明）：[完整证明](results/R2119-the-dyadic-condition-removes-the-residue-modulo-eight-of-the-true-odd-pole.md)。二处未分歧 Kummer 提升排掉有理因子 2，判别式排掉四次域的 χ_{−8} 分量。原真极 r₀≡7 mod 8 的二降判别推广至所有 r₀≡3 mod 4，两种模 p 极型均适用。

- **R2119-the-half-power-window-for-external-support-on-the-actual-gross-system**（已证明）：[完整证明](results/R2119-the-half-power-window-for-external-support-on-the-actual-gross-system.md)。固定实际域的 Gross 平均在 √B≤p^{1/2−ε} 非消失，也允许二分歧且实际角在二未歧。p≡3 mod 8、二惰三惯、二标号在二未歧的所有原曲线必有 U₀S_odd≫p^{1/2−ε}。无需预设支撑或非整性，正奇 1728 接触全部消去。

- **R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class**（已证明）：[完整证明](results/R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md)。所有实际 p 及任意原 K，指定 Gross 系统或三配对系统缺任意一个允许旋转阶，必有 h(J)≪p^{1+ε}，包括整不变量。由 R2065(11)，类数一的九域对充分大 p 在每个指定系统上都必须出现全部允许阶。

- **R2119-sparse-nonrational-traces-across-all-attained-levels-of-a-class-number-one-normalizer-field**（已证明）：[完整证明](results/R2119-sparse-nonrational-traces-across-all-attained-levels-of-a-class-number-one-normalizer-field.md)。类数一域全部实达层合积 P 的同时迹稀疏界。相应差角色均非主时，高斯及其余非 Eisenstein 域 U≫P^{4exp(2/3)−ε}，Eisenstein 及其余非高斯域 V≫P^{4√e−ε}。高斯 U>1 和 Eisenstein V>1 自动激活。

- **R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts**（已证明）：[完整证明](results/R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts.md)。p≡5 mod 8 的带号 4p 系统，真极 r₀≡7 mod 8，正判别式 d=r₀R，R 是奇数个满足文中条件的正接触。若辅助域分裂数 s 满足 (−1)^s=(r₀/p)₄，则同源提升失败迫实际因子秩零，排除原点。

- **R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle**（已证明）：[完整证明](results/R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle.md)。任意变化虚二次域 k 诱导的二重、平凡中心 CM 新形式，在同一整周链上的全部系数嵌入周期要么全零，要么最大值 ≥exp(−C(log(2N)+√D log²(2D)/h(k)))。常数不依赖链长度、系数域次数及导子。

## 当前缺口和工作文件

二挠真匹配和任意多个不同伴侣仍须处理。

在同一真实伴侣上利用匹配后更高挠层和二进局部约束。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
