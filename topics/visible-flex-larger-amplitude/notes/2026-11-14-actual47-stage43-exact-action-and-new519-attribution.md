# Actual47：同一步四级矩阵的精确作用与 new519 原残差账

## 已完成的实际计算

公开 Actions [run 43630351235](https://github.com/Rogerhu12/math-research-public/actions/runs/43630351235) 已成功执行四级局部矩阵捕获、三个完整方向的精确有理 RK4 作用、以及同一真实方向的 new519 全部 224 行残差归因。运行源码提交为 `c9c466f468d49e3f4699d0e0247109e83047bdb5`。artifact `14127582983`，名称 `visible-mainline-stage43probe-43630351235-1`，ZIP 共 3,530,956 字节，SHA256：

`02973eefffbd82f57dcee02776f2ed7a28c41fe750f73ec7930ff07d2f9fa400`。

本记录只摘录该次 Actions 已保存的数值、精确有理数记录及恒等式布尔结果；没有在本地重新计算矩阵作用、范数、比值或有理残差。下表中的十进制数均是 producer 已保存的 40 位有效数字显示值；完整分子、分母以十六进制整数保存在相应 JSON 中。

**结论是：旧 actual41 矩阵与本次同调用复现矩阵完全相同，而把这一块换成四个已保存局部矩阵的精确有理 RK4 作用后，固定 actual43 方向的该块残差反而增大。** 因此，当前方向不能因局部作用表示得到改进就被视为有效方向；更换表示后必须形成一致的新系统并重新求解，最后仍须经过原非线性试步与全部原验收。

## 三个对象及原坐标

本次固定 old stage 43、原 flow step 11、new shooting stage 519；输入节点为 520，输出节点为 519。全部 112 模保持，形状变量顺序为 112 个 Q 与 112 个 Pi；另保留两行均值输出，但均值不进入原 native 的 224 行 stage 残差。

记：

- $J_{\rm old}$ 为 actual41 已保存的完整 short J；
- $J_{\rm obs}$ 为本次同一原函数、同一四级 state/geometry 产生的浮点 short J；
- $J_{\rm RK}$ 为把本次四个完整 $226\times224$ 局部矩阵 $A_1,A_2,A_3,A_4$、原 binary64 $h$ 与出口 port 当作精确有理数，按同一 RK4 递推定义的线性映射。

$J_{\rm RK}$ 并非新的 RHS/J 求值，也不是连续 ODE 精确流。每一级只让前 224 个形状分量反馈至下一局部矩阵；最后保留全部 226 个输出，只对出口 Pi 行施原 port，两个均值行不缩放。原 $h$ 的字节为 `555555555555b53f`，原 port 为 1，字节 `000000000000f03f`。本次原 $\sigma_{519}$ 为保存值 `3.0069370042341896e-16`，字节 `27c23cdad1aab53c`。

捕获报告逐项确认四级 state、geometry、x/h 和 root scalar 与 actual41 的原记录一致。实际 $A_2$ 与 $A_3$ 的 SHA 不同，不能把它们合并成同一个“中点矩阵”。旧与同调用复现的完整 shape J 和两行 mean tangent 均逐字相同；shape J 的 SHA256 为：

`422109745d733e4dfba2c1ce76354facd80e069fedaf6e540e178d69607bafc0`。

捕获原件有 21 个数组、2,453,424 字节；对应 result SHA256 为 `da9715ef1685c04210d5c3d8bbfb40629fd4bf810455b497e5e25630ac0aa403`。这里的一致性确认有限保存对象的身份，不证明局部 $A_i$ 对真实导数的误差为零。

## 三个已执行的精确作用

对每个方向，producer 同时计算 $J_{\rm old}v$、$J_{\rm obs}v$、$J_{\rm RK}v$。三个方向上的 $(J_{\rm old}-J_{\rm obs})v$ 全部精确为零。以下列出 $d=(J_{\rm obs}-J_{\rm RK})v$ 的 producer 原记录；“相对值”是 $\|d\|_\infty/\|J_{\rm RK}v\|_\infty$，不把单位向量当作非线性试步。

输入方向|最大差的行|该行带符号差 $d_i$|已记录相对值
-|-|-|-
Q112 单位方向|Pi112，row 223，频率 224|`-1.120041244498046959847289237670676512766E-2`|`2.455227429793266438668396825738510447295E-13`
Pi112 单位方向|Pi112，row 223，频率 224|`-4.076104028687084514347480170750502088035E-12`|`1.264152462613178228226722100465309173615E-13`
actual43 最佳方向的原输入节点 520|Pi110，row 221，频率 220|`+2.146266789064170580201943041764605808016E+9`|`1.069526384082190901707235160123972215423E-12`

三个形状作用差除以同一个原 $\sigma_{519}$ 后，记录的无穷范数分别为：

- `3.724857697121261937775675336005325086858E+13`；
- `1.355566818642145690655006609316021703939E+4`；
- `7.137717837260725921371685101783569096997E+24`。

第三项是 **两个映射对同一输入方向的差**，不是新519完整残差；完整残差还含同一出节点方向和原残差，必须保留它们的符号与相消。

三个 exact case 的文件分别为 `case-00-exact-action.json.gz`、`case-01-exact-action.json.gz`、`case-02-exact-action.json.gz`，SHA256 分别为：

- `5e075938137fae929bdeef7005d96a322d69dd5c10dba2e464cf51cab00f359f`；
- `fd791b504fba05980b9655362b728ef73038627f4d029e86b47201c176e4d39c`；
- `91c6f50db8f8d29706afa069525980e7c5e61f2d20f50b213cb488c468514ad9`。

完整三作用 result.gz SHA256 为 `f145cf0efea702964413abf5490df5f2ef584b373afb9b8213f001774e9ea33b`。producer 完成时间为 0.7798123809999993 秒，max RSS 96004 KiB。

## 同一 actual43 方向的全部 224 行残差

本次直接复用三个已保存的精确作用，不再次乘 $A_i$。对 $x\in\{{\rm old},{\rm obs},{\rm RK}\}$，逐分量形成

$$
 e_x=\frac{J_x\delta_{520}-\delta_{519}+r_{519}}{\sigma_{519}},
 \qquad N_x=\sum_{i=0}^{223}(e_x)_i^2.
$$

$\delta_{519}$、$\delta_{520}$、原 $r_{519}$、原 $\sigma_{519}$ 对三个对象完全相同；它们分别来自 actual43 原方向、actual41/28 原残差布局与实际原端口。没有换用新 G 坐标的方程行。

对象|全部 224 行的精确平方范数 $N_x$，十进制显示|最大残差的行及带符号值
-|-|-
old41|`1.114857642959875262239085842488592479594E+43`|Pi112/row 223，`+3.258066977785574130660655122783393002795E+21`
同调用 observed|`1.114857642959875262239085842488592479594E+43`|Pi112/row 223，同上
四局部矩阵 rational RK|`6.740892644242700208799912819728862866302E+49`|Pi110/row 221，`-7.136992775315283644979232593114886646042E+24`

这项比较采用完整平方和，而非拿两个不同位置的最大值相减。令

$$
 d_{\rm rep}=e_{\rm old}-e_{\rm obs},\qquad
 d_{\rm prop}=e_{\rm obs}-e_{\rm RK}.
$$

实际记录给出 $d_{\rm rep}=0$，并逐分量验证两种差与三作用文件中的差一致。其完整平方账为：

$$
 N_{\rm old}=N_{\rm RK}
 +2\langle e_{\rm RK},d_{\rm rep}\rangle
 +2\langle e_{\rm RK},d_{\rm prop}\rangle
 +\|d_{\rm rep}\|_2^2+\|d_{\rm prop}\|_2^2
 +2\langle d_{\rm rep},d_{\rm prop}\rangle.
$$

三个含 $d_{\rm rep}$ 的项均精确为零。其余 producer 原记录是：

项|已保存的 40 位显示
-|-
| $\|d_{\rm prop}\|_2^2$ | `6.744541553295444636233811416968850762582E+49` |
| $2\langle e_{\rm RK},d_{\rm prop}\rangle$ | `-1.348543308268050188515846199761187114029E+50` |
| $N_{\rm obs}-N_{\rm RK}$ | `-6.740891529385057248924650580643020377709E+49` |

相应 exact identity 标志全部为 true。负交叉项的大小说明：对这份已求得的方向，原浮点传播差与 rational 残差发生了强烈相消。不能把 $\|d_{\rm prop}\|$ 单独称作原残差的正向“贡献”，也不能把它从原残差范数中直接减掉。

## 与 actual43 原 exact oracle 的口径

actual43 的 exact oracle 对原保存数组先精确形成 $r+J\delta_{\rm next}-\delta$，然后精确除以实际保存的 $\sigma$。它没有先把 $J/\sigma$ 或 $r/\sigma$ 舍入成 binary64 再求点积。因此本次 old41 分支确实复现同一原方程行的量；新增加的只是该块全部 224 行的精确平方和与分解。

源码位置如下：

- `geometry_20261114_native_equilibrated_band_correction.py::ExactOriginalResidual.evaluate` 调用原输入矩阵/残差/方向的整数核；
- `exact_20261114_native_allrows_dyadic_residual.py::stage_job` 先把原 $r-\delta$ 与所有 $J\delta$ 形成共同单位 $2^{-2148}$ 的整数；
- 同文件 `sigma_denominator` 与 `fraction_record` 才对原 $\sigma$ 作精确有理约分；
- G driver 对该读回器传入的是 original1372 系统。另行舍入以形成误差修正 RHS 的步骤不替代原 exact ledger。

相应整数核 SHA256 为 `0bc8f9782077bbae2fd4f10c4f085c00356caf5005d331b18fc4f4d949da378f`；均衡 consumer SHA256 为 `8f5cb5da0826e3deedf935eca2e62b91c6628861804b2e66c6f853e9459e1dd3`。G 形成/恢复及 LU 的舍入仍会影响得到的 $\delta$，本节不排除这些误差来源。

## 原件与边界

new519 完整 result.gz SHA256 为 `cfddfa001bb0d88614d2827d004ee62a6339d77f2c0830192ab1578d681e96ed`；全部精确行 `all224-exact-rows.json.gz` 为 195,030 字节，SHA256 `6521672f36c18db184b716f31b035274786bcf7e14373370e1208bcb6e21aeb6`。其输入绑定 SHA256 为 `e6ba391dbce30362269550fffcf28689042d77ac3dbd4790e470d54324e2768e`。四个原 raw 行的 SHA256 是：

原件|SHA256
-|-
输入 $\delta_{520}$|`3951690d00c3de08e9bc9179603fc18eab1dc7c9b43f804c30944a4495be908a`
输出 $\delta_{519}$|`e5313f489abfc5bb116720947cc806b382372da9615608c8e53003dd546e78a6`
原 $r_{519}$|`bbc3dd8bd320884916372d9cb8ae1d83e96998a856965c2cb211346ce8e18ae0`
原 $\sigma_{519}$|`88cd3628904cfa9c0de0f683107193ac402a904a7d96e123e0aedd711f775a21`

精确三作用 producer 为 [9c429 源](../computations/exact_20261114_single_step_rational_action.py)；逐行归因为 [c762 源](../computations/exact_20261114_new519_rational_residual_attribution.py)。各自 SHA256 为 `9c42982291bd1a7b7cf21c472d8aae877136fb884708a8310ca6bb882c1d103e` 与 `c76206ba6efebdaadbda2f9633722772fd7e1bd434a382ac37074bc133affa7b`。全部结果位于本次 artifact 的 `native-stage43-exact-action/` 和 `new519-residual-attribution/`。

这次结果不建立完整矩阵算子范数界，不证明局部 root/隐式导数本身准确，不证明其他 1371 个 stage 的表示误差，也没有产生新的有效 native 方向或已接受闭曲面。

## 有证据支持的下一项计算

下一项只消费这次保存的四个 $A_i$、原 $h$、port 与完整来源，不重算 RHS/J：对全部 224 个输入列形成同一 $226\times224$ 有理 RK4 参考，并把每个精确元素一次正确舍入至 binary64，给这个新矩阵单独的身份和舍入账。同时将 R271 的离散协变、频率平衡候选恢复到同一原坐标后逐元素及按这三个方向比较。所有四级间的 $G_iG_j^{-1}$ 因子必须保留；重新积分连续 $G'$ 方程是不同的有限对象。

该比较回答哪种形成方式更忠实于这一明确的有限 RK 映射。它不能以旧 actual43 方向的残差变小作为目标或成功条件——本次已经实证该方向在 rational 替换下更差。即使局部新矩阵形成改善，完整一致系统的重解与原非线性试步仍是之后必须实际执行的步骤。

