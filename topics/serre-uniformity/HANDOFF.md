# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cb574f1c696c3ab1b2db3717d476feb19c905192。

## 近期已证明

- **R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts**（已证明）：[完整证明](results/R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts.md)。p≡5 mod 8 的带号 4p 系统，真极 r₀≡7 mod 8，正判别式 d=r₀R，R 是奇数个满足文中条件的正接触。若辅助域分裂数 s 满足 (−1)^s=(r₀/p)₄，则同源提升失败迫实际因子秩零，排除原点。

- **R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle**（已证明）：[完整证明](results/R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle.md)。任意变化虚二次域 k 诱导的二重、平凡中心 CM 新形式，在同一整周链上的全部系数嵌入周期要么全零，要么最大值 ≥exp(−C(log(2N)+√D log²(2D)/h(k)))。常数不依赖链长度、系数域次数及导子。

- **R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant**（已证明）：[完整证明](results/R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant.md)。N 为任意实际非分裂素幂积，三次接触和在各层均为线性的四次接触的赋值对数和分别 ≪2^{ω(N)−1}h(J)/N。另核同一实际角的精确外导子。单层及合成层均给出独立证明。

- **R2119-quadratic-torus-projections-at-arbitrarily-many-primes-of-the-signed-steinberg-form**（已证明）：[完整证明](results/R2119-quadratic-torus-projections-at-arbitrarily-many-primes-of-the-signed-steinberg-form.md)。p≡5 mod 8 的真实带号 4p 系统，排除 −8R 及有一个指定极的 d,−4d 等多素判别式族。R 的正奇接触可任意多；另由带号 Brandt 同余确定两个相邻剩余格。

- **R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant**（已证明）：[完整证明](results/R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant.md)。p≡11 mod 24 且 K=I，二标导子去 p 后 ≤p^{1−ε}，实际高斯四次靶参数 b 的平方类只能是 ±1 或 ±disc F；p 在 F 歧只余后两类。反向二挠差异还钉死普通约化自同态环的二部。

- **R2119-the-three-halves-scale-by-dual-conics-and-two-cosets-at-each-discriminant**（已证明）：[完整证明](results/R2119-the-three-halves-scale-by-dual-conics-and-two-cosets-at-each-discriminant.md)。固定 d,w 的离实双范数方程在所有剩余方向上 N(H)/H ≪ p^ε(p^{-1/3}+(H/p^{3/2})^{2/3})。对偶截面的每个非零判别式只给两个陪集，配合三元锥界达到 H≤p^{3/2−ε}。

- **R2119-a-rational-oldform-at-the-sole-pole-of-a-true-elliptic-cm-comparison**（已证明）：[完整证明](results/R2119-a-rational-oldform-at-the-sole-pole-of-a-true-elliptic-cm-comparison.md)。若二扭后整 W 层与固定有理 CM 椭圆曲线真同构且 CM 参照在 p 好超奇异，分母根积有效 ≫W²。唯一极点两种分裂型均允许。

- **R2119-ramified-binary-cm-periods-for-the-negative-discriminants-minus-four-d-and-minus-eight**（已证明）：[完整证明](results/R2119-ramified-binary-cm-periods-for-the-negative-discriminants-minus-four-d-and-minus-eight.md)。p≡5 mod 8 的实际带号 4p Steinberg 系统，在真极或高斯接触触发降层时排除二标判别式 −8 和 −4d（d 为正素判别式且 (d/p)=−1）。二进局部角色与取向相消。

## 当前缺口和工作文件

分裂与惰性接触可任意混合，仍余反向奇偶及其他极型。

考察二次配对的另一非平凡行能否判别反向奇偶。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。连接中断及限流期间改用远端稀疏检出，现已恢复终端推送。
