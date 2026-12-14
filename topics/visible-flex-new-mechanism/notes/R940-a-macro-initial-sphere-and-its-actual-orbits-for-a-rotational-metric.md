# A large material chord as input to a rotational-metric search

**Numerical evidence; this is an input test and not a new flexible family.** The old physical forty-span initial sphere already has enough material axis displacement to be useful as a large-amplitude seed. Its ordinary equatorial reflection is retained. The alternating waist condition of the small-chord direct solver is different and is not imposed on this input.

## Exact input and two numerical evaluations

The [program](../scripts/r940_test_the_large_material_chord_initial_sphere_against_one_rotational_metric.py) and [workflow](../../../.github/workflows/macro-initial-rotational-target.yml), commit `b5ff5aac41df8ea6dcc4178eb41937187c8d2cdc`, use dependencies pinned at `3217c59017d5c15d574589e285dcd993949ee914`. Restore the actual forty-span inputs and compact terms from the hashes in that workflow. Let `Domain`, `basis` and `corrected` have their meanings in the pinned physical code. Only the first output of `corrected(D,basis(D,old,False),plan,x,2)` is used. Thus these are derivatives of one actual initial position, including its restored coefficient row, not the full later 75 ppm or 74.75 ppm quartic input.

The six rows give $X,X_v/L,X_\theta/[(1-v)C],X_{vv}/L^2,X_{v\theta}/[L(1-v)C],X_{\theta\theta}/[(1-v)C]^2$. Multiplying back these known latitude factors recovers the genuine coordinate derivatives. The material latitude is $v=0$ on the waist and $v=1$ at the pole; the evaluated quarter angle is $0\le\theta\le\pi/2$. Three physical mirrors give the rest of the sphere. The pole itself is not a sample in these diagnostics.

| Numerical grid | 240 angular intervals, 3 samples per radial span | 384 angular intervals, 5 samples per radial span |
|---|---:|---:|
| Radial points | 306 | 510 |
| Waist axis half-chords | 1.3352075316787297, .43872277103972135 | same |
| Waist half-chord difference | .8964847606390084 | same |
| Twice the sampled maximum radius | 2.9864296669340638 | 2.9864138044048274 |
| Raw-chart mean diagonal target error | 1.247790109857395 | 1.2497545624848923 |
| True angular-arclength mean target error | .9525835930839716 | .9525073303634177 |
| Necessary same-parallel normal-speed price | .859944117838082 | .8600476144959861 |

The two sampled radius values are not continuous diameter bounds. The archived underlying motion has separate rigorous geometric bounds; they are not replaced by these samples.

## Removing the angular chart distortion before the comparison

Put $q=|X_\theta|$ and
$$
 s(v,\theta)=\int_0^\theta q(v,a)\,da,\qquad
 \ell(v)=s(v,\pi/2),\qquad
 u=\frac{\pi s}{2\ell}.
$$
The derivative of the speed uses the true mixed position derivative:
$$
 q_v=\frac{X_\theta\cdot X_{v\theta}}q,\qquad
 \theta_v\big|_u=-\frac{s_v-s\ell_v/\ell}{q}.
$$
Thus the two tangents in angular arclength coordinates are
$$
 U=X_v+X_\theta\theta_v\big|_u,\qquad
 X_u=\frac{2\ell}{\pi}\frac{X_\theta}{q}.
$$
Write $E=|U|^2$, $h=U\cdot X_\theta/q$. In the frame
$(\partial_v,(2\ell/\pi)^{-1}\partial_u)$ the actual Gram matrix is
$\bigl(\begin{smallmatrix}E&h\\h&1\end{smallmatrix}\bigr)$.
The displayed mean-target values use the arclength-weighted mean of $E$ and angular coefficient one. These are **relative errors, not ppm**. The worst such sample is near $v=.1861$, so this fixed input in these orbits is very far from the desired error.

The [three-angle minimax formula](../results/R940-three-angles-sharply-determine-the-best-rotational-metric-of-a-whole-parallel-and-a-regular-unit-tangent-sphere.md) is also evaluated on selected latitudes. With angular coefficient fixed to one the finite-angle optimum is obtained from the closed pair formula; with both diagonal coefficients free the one-dimensional Schur-complement feasibility problem is bisected. The selected list is diagnostic and is not asserted to contain the global optimum over all latitudes.

## The part no latitude-preserving angular relabeling removes

The identity
$$
 E-h^2=|X_v|^2-
           \frac{(X_v\cdot X_\theta)^2}{|X_\theta|^2}
          =:A(v,\theta)
$$
is checked numerically after the full derivative transformation. It also proves exactly that $A$ is unchanged by any smooth angular relabeling that preserves $v$. A common diagonal rotational metric with relative spectral error $e$ would have
$$
 (1-e)g_{vv}\le A(v,\theta)\le(1+e)g_{vv},
 \qquad
 e\ge\frac{\max_\theta A-\min_\theta A}
                  {\max_\theta A+\min_\theta A}.
$$
The inequalities follow by monotonicity of the Schur complement under the two positive-matrix comparisons. The maxima and minima in the table are finite-sample versions of this necessary lower bound. On the finer grid the witness is at $v=.01964$, with angles .09408415499031932 and $\pi/4$. Numerical quadrature used for the arclength transformation is irrelevant to this last witness, since its right side uses the original actual first derivatives directly.

This excludes treating the original latitude leaves as approximately rotational by angular relabeling alone. It does **not** exclude changing the physical position, changing the latitude leaves, or using a different intrinsic circle action. In particular the next input test uses orthogonal surface geodesics starting at the whole waist with its true arclength label. Until that computation is made, the above large number is not a general obstruction for this physical sphere.

Run [49358286749](https://github.com/Rogerhu12/math-research-public/actions/runs/49358286749); archive 16793401663 SHA-256 ea6a93c79fc6c8ed4976fbafbf2a855fad1311437a874106a7099e441fd50337. The raw evaluated six-jet array digests on the two grids are respectively `dce670ed4c99a69c934cfb0ff78684652d744c28dca9fe638c6860b462e98d37` and `3a3e8b4fa3d04b09a8b0b099244d07632eb4e001b6d6e48583e5510922bebe4a`. The temporary artifact holds the numerical report and the evaluated positions for the next diagnostic; no regenerable position array is committed.

## 2026-12-14: waist-normal geodesics give a different, still nonrotational foliation

**Numerical evidence.** The [new program](../scripts/r940_follow_true_waist_normal_geodesics_before_choosing_rotational_material_orbits.py), source `935581eba46ac90ea866d5d34524500084c93880`, uses both actual initial-position evaluations from the preceding section. It changes the latitude leaves. Starting with true arclength $u$ on the waist, follow the surface geodesic with unit initial tangent perpendicular to that waist. The ordinary equatorial mirror makes the waist geodesic, so the transverse Jacobi coefficient has data
$$
       a(0,u)=1,\qquad a_s(0,u)=0,\qquad a_{ss}+K(s,u)a=0 .
$$
Before focal points these are Fermi coordinates with metric $ds^2+a(s,u)^2du^2$. A diagonal rotational target on a fixed $s$ leaf has the finite-sample necessary error
$$
       e(s)\ge\frac{\max_u a(s,u)^2-\min_u a(s,u)^2}
                         {\max_u a(s,u)^2+\min_u a(s,u)^2}.
$$
The same expression is the optimum on those samples with free angular coefficient and radial coefficient one.

### Physical evaluator and its numerical limitation

A quintic radial Hermite interpolant uses the saved actual $X,X_v,X_{vv}$ at every radial grid point. Its six radial Bernstein coefficients are interpolated by angular cubic splines, with the appropriate even/odd mirror conditions. All Christoffel symbols and $K$ then come from the first and second derivatives of **this same position interpolant**. Thus the geodesic and Jacobi calculations are geometrically consistent with each other; they are not a fit to an independent metric tensor.

The interpolant is not asserted to equal the original position between nodes. Against separately evaluated actual source jets at sampled grid nodes, the maximum discrepancies, in derivative order $(0,v,\theta,vv,v\theta,\theta\theta)$, are
$$
\begin{split}
240:&\quad (1.12\!\times\!10^{-16},\ 2.59\!\times\!10^{-12},
 2.265\!\times\!10^{-6},\ 5.20\!\times\!10^{-8},
 9.069\!\times\!10^{-5},\ .022526),\\
384:&\quad (1.12\!\times\!10^{-16},\ 4.61\!\times\!10^{-12},
 2.381\!\times\!10^{-5},\ 1.532\!\times\!10^{-7},
 .003146,\ .019359).
\end{split}
$$
The angular first-derivative maximum is not monotone between these grids, so the following table is a numerical diagnostic, **not an interval lower bound for the exact source sphere**. No convergence-to-tolerance claim is inferred from it.

### The new latitude test

| Distance $s$ from the waist | 33 rays on the 240-angle interpolant | 65 rays on the 384-angle interpolant |
|---:|---:|---:|
| .002 | .0000161804323 | .0000161806097 |
| .01 | .0001354484945 | .0001354546331 |
| .04 | .0009955461490 | .0009957462207 |
| .1 | .006318452497 | .006319882258 |
| .2 | .02118809223 | .02161282047 |
| .5 | .1113776448 | .1127378811 |
| .9 | .3890732077 | .3962925235 |
| 1.3 | .7974991761 | .7974916959 |

The entries are relative errors, not ppm. The initial sampled Gaussian curvature ranges are approximately $[-1.89663,8.32918]$ and $[-1.89685,8.32903]$. The measured waist quarter-lengths are 1.534403576158051 and 1.5344035759049355.

The stopping condition $\min_u a=10^{-4}$ is first met at $s=1.5898023200783358$ and $1.5900128377468234$, respectively. At the latter time the old material latitude ranges from .6283025594571047 to .6588045562142832, far from the pole; the alternative $v=.97$ stopping condition is not met. This is a transverse focusing event of the new geodesic coordinates, not loss of embedding of the original sphere.

Maximum unit-speed defects are $1.076\times10^{-7}$ and $1.209\times10^{-7}$. A fourth-order difference between neighboring computed geodesics checks the Jacobi length to .05606 and .01383 over the entire traced strip. The improvement of this additional ray-spacing check supports the qualitative diagnostic but does not remove the position interpolation errors above.

The original-latitude test and this distinct Fermi test therefore both require substantial new physical shaping before they could provide a rotational-metric static input. Other orbit choices and actual changes of position remain available; these computations do not exclude either. The next physical-position search must retain the ordinary equatorial mirror and the two large axial material marks, rather than reuse the alternating small-waist boundary condition.

Run [49362027721](https://github.com/Rogerhu12/math-research-public/actions/runs/49362027721); archive 16795299025 SHA-256 b1b9be4751387012225e18142bb3989141528c0fc1668ffc57d6c4b8bef03e30. Report SHA-256 `946ded355f61206e9da6bb51b4170a3de0680105a38598522b0efcadb9e0bd81`. The two geodesic calculations took 18.37 and 24.82 seconds and recorded peak memory at most 559.5 MiB. Their ray files are temporary computation artifacts.

## 两轴标固定的真实空间修形：24 步，误差仍为一阶量

**启发式／数值证据。** 运行 [49368945386](https://github.com/Rogerhu12/math-research-public/actions/runs/49368945386)，提交 bf6df2458c018333ab9f47cf5eadd7dbdf4d5f2f，使用 scripts/r940_change_the_actual_large_chord_sphere_toward_a_rotational_metric_with_two_marked_axes.py、参数 computations/20261214-actual-large-chord-shape-with-two-marked-axes-and-direct-tube-gates.json、工作流 .github/workflows/actual-large-chord-rotational-shape.yml。这次改变实际空间坐标，不是前两节固定物理像的圆族重参数化。

保留原普通赤道镜像、两个经面镜像、正则极点以及腰部两个实际轴向标记。基础 Cartesian 列附加自由腰部列，总计 $5850$ 个未知数。两均值 $q,Q$ 自由；它们在每条纬线上由明确梯形积分定义。目标为消除三项归一化 Gram 缺陷，同时对实际几何使用两号主曲率、支撑和外接半径门。约束是
$$
 R=.29866,\quad R\max_i|k_i|\le .99995,\quad
 n\cdot L(X-Rn)\ge10^{-5},\quad |X|\le1.49324,
 \qquad L=\operatorname{diag}(1,1,.0491648).
$$
本实验只在独立密网上验这些量。完整全域版本的前两项可由 [线性流管判据](../results/R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-transversality-criterion) 推出嵌入及 reach；本次没有做该全域认证，也没有施加相对旧面的累计位置窗口。

工作网 $306\times129$、独立网 $510\times193$。归一化的均值导数用低秩项完整纳入法方程；初次实际导数检验中，Gram 中心差分相对误差 $1.7452\cdot10^{-6}$，法方程作用与直接作用的相对差 $1.90\cdot10^{-16}$，目标梯度相对差 $1.98\cdot10^{-15}$，几何约束中心差分相对差 $8.17\cdot10^{-9}$。差分步长 $10^{-6}$。

| 独立采样量 | 初始 | 24 次真实更新之后 |
|---|---:|---:|
| 相对 Gram 谱范数最大值 | 1.249580488788 | 1.068446021268 |
| 三分量归一化 RMS | .282928191507 | .266202605387 |
| 焦乘积 | .998566523207 | .999777007027 |
| 最小各向异性支撑 | .058317533127 | .058324202581 |
| 外接半径 | 1.493206902202 | 1.493188727109 |
| 两腰轴的半弦差 | .896484760639 | .896484760639 |

表中误差以无量纲相对量给出，**不是 ppm**。最终峰仍约一，不能称近等距解。实际最大位置改变 $.00446632358459$；所有被接受更新的两个轴标在检查精度内不变。最终峰在 $v=.18428,\theta=.9408415499$。这是保留宏幅标记后确实改变形状并降低目标的第一段轨迹，尚未给出小误差分支。

每步选取最多 $720$ 条当前活跃几何约束。若只使用这些当前方向，未缩步候选会在别处产生过大主曲率：早期满步焦乘积达到约 $2.27$、$10.17$、$14.29$，均由实际密网门拒绝；接受步长必须缩小。随后随阻尼增加，实际目标持续下降，最后一步长 $.125$，阻尼 $83.88608$。这提示后续需要把试探中新增的曲率方向送回约束交换，或先在冻结的整族度量上解决本来只有几十 ppm 的真实残差；不能据本次结果声称不可能性。

运行 $258.7544$ 秒、峰值内存 $2100.7891$ MiB，按预定 24 次迭代结束。临时 archive 16797618892，ZIP SHA-256 1c245d0c8a51d746d9698a70b7a9fcb20049d2ecfe3af447c3cbac6846dd30b3；实际系数文件 macro-rotation-shape.npz 的 SHA-256 68363b7e1f2c2c31711243bd90cebef0c659b5d7793fa89237657ed38785070f，纯系数小端浮点内容 SHA-256 ad6d224b4aa90dccc726fde33a47219f36db3c0bd531e166130443b300eed12f。文件仅含系数、固定基底和参数，无需入库大位置数组。

下一输入已改为十一补实际四次运动的 $570$ 个预先固定姿态张量定义出的同一 logdet 中心；其点态定义不依赖求解网格。只把初始实际位置作为新的未知量，沿用自由腰部和直接实际几何门。该实验与本节自由 $q,Q$ 的输入搜索分别记录。

### 570 姿中心求值的限定

C 线在实际全姿运行中发现旧内核的 40 次 Newton 迭代不足：有点末次步长仍约 .36398 ppm、最小正余约 .00000596 ppm。故根的启动批 49371919114 使用的数值比较张量必须称作中心试值 $Z$，不能仅由函数名 freeze 或输出 fixed_metric 标志视为真 logdet 中心 $g$ 已求准。规定的 570 姿、75 ppm 中心定义保持不变，后续需用改进求值及牛顿减量界控制 $Z-g$。本批的实际位置方向和几何检查仍可作为数值试验，不能充当同一精确 $g$ 的加密收敛序列。

### 改用固定仿射 Gram 平均

C 线运行 49372455906 已用真中心的隐式导数与区间算术查出径向拼接上的内禀高斯曲率两侧跳跃；所用微分脚本在提交 3b7f3ad10e5ef3ebd1c0e7e8013bfd25248dd529。这样的 $g$ 不能有 $C^2$ 精确等距浸入，故根不再延续该靶的加密。新的首姿实验改用预先指定的全部 570 个实际姿态 Gram 张量的等权平均 $g=570^{-1}\sum_i F_i^*e$，权重与实际原姿固定。在任一材料点逐项求和，再对材料角镜返的混合项改号；两个网只改变求值点。该度量是高维直和映射 $570^{-1/2}(F_1,\ldots,F_{570})$ 的真实 $C^2$ 诱导度量，所以其内禀高斯曲率连续；这只排除了上述拼接缺陷，并不证明它可在三维按所需管半径嵌入。实际首姿、自由腰部和两轴标等约束不变。

## 交换真实候选的主曲率方向：继续下降后抵达硬焦门

运行 [49375641752](https://github.com/Rogerhu12/math-research-public/actions/runs/49375641752)，提交 e9aa36b3ba8ee3f7419a4bc4e367540ac89f161f，使用 [交换实际曲率方向](../scripts/r940_exchange_new_curvature_directions_on_the_actual_large_chord_sphere.py) 与 [参数](../computations/20261214-exchanged-curvature-directions-on-the-large-chord-sphere.json)。接续上一批已改变的真实首姿，恢复文件 SHA-256 为 68363b7e1f2c2c31711243bd90cebef0c659b5d7793fa89237657ed38785070f。未重复从原始首姿求同一批步。

未知数仍为 $5850$，工作网 $306\times129$、独立网 $510\times193$。每一外步先检查真实试探形状的新主曲率方向，把这些材料方向搬回当前形状归一化，补入 Rayleigh 曲率导数约束，至多交换三轮、每号每轮选 $72$ 点。新增 Rayleigh 行的中心差分相对误差为 $2.35285\cdot10^{-8}$。

| 独立量 | 接续起点 | 本批末态 |
|---|---:|---:|
| 最大非旋转 Gram 相对误差 | 1.06844602127 | .796574614454 |
| 三分量 RMS | .266202605387 | .243234762749 |
| 实际焦乘积 | .999777007027 | .99995 |
| 实际半径 | 1.49318872711 | 1.49323986386 |
| 最小各向异性支撑 | .0583242025812 | .0583305627160 |
| 两轴半弦差 | .896484760639 | .896484760639 |
| 相对原实际首姿最大位移 | .00446632358 | .010012974225 |

表中误差是无量纲相对数，**不是 ppm**。最终峰在 $v=.0214,\theta=.0981747704$。$q,Q$ 仍随真实形状取角向均值，因此本批没有冻结共同度量。所有几何值只是该网格的实际采样，不代替全域管证。

首步全长试探的焦乘积，经三轮补方向由 $1.01893$ 降至 $1.00020868$，再以半步通过实际门。这说明新增约束确实作用于实际候选。程序共有 $22$ 条接受记录，但末尾已经缩到浮点量级；最后一条不构成新的数学改进。迭代 22 没有实际下降步。此时某些硬焦约束右端达到零，原来的线性可行缩放将整个方向压到零，不能把这个停止解释为非线性不可行。

后续改用严格小于实际硬门的线性曲率目标，恢复本批保存系数。半径实际门从 $1.49324$ 放到 $1.49329$，仍小于 $5R=1.49330$，保持直径粗界对应的 reach 比例余量。弦标与 $R=.29866$ 不变。这个变化明确属于寻找新的实际曲面，未声称是同一固定度量的加密。

本批 $935.65257$ 秒，峰值内存 $2245$ MiB。临时 archive 16804335098，ZIP SHA-256 3c47647f7f099c66b0775f372b5f36f841afef8afb70d1065cedba92e04dbef0；macro-curvature-exchange.npz SHA-256 262afef82639e006eb45db270ba25fb2e65a22fa740c249691d06d73c4a20f62；纯系数 SHA-256 030ad74fe975f9c2d31d05715f798729f1c587dca1fae7f6cb3b7f9bd512acfc。可重建输出留在临时 artifact，不入库。

## 2026-12-14 20:49 UTC：内侧曲率门后同尺度再下降

源提交 `1f228f1ab1cc82cbf61fea78abfa67443e7cbe72`，运行 [49380711728](https://github.com/Rogerhu12/math-research-public/actions/runs/49380711728) 成功。从上条已存真实面 `262afef82639e006eb45db270ba25fb2e65a22fa740c249691d06d73c4a20f62` 继续，物理 R=.29866、两轴标记与5850位置系数空间不变，当前曲率门 .99995，线性内侧门 .99985，半径门1.49329、线性门1.493288，支撑门1e-5。每次新方向最多交换5轮，每轮每符号96点；5e-13只容纳恢复初始值 .9999500000000032 的舍入，并未扩大物理尺度。

25步均有真实RMS下降；510×193密网峰值 .7965746144540126 → **.6156613272769732**，RMS .24323476274909653 → **.19401233474071045**。工作306×129峰 .6157160377176537，最大缺陷位于 v=.023、θ=.11453723216212787。末态采样焦 .9999317402070641、支撑 .05833182484544054、半径1.493288239002394、两标弦 .8964847606390088；相对原初始面的最大位移 .02465362114871214。这里密网参加曲率方向选择和接受门，属于密网检查，**不是未训练的独立证书**。所有误差为相对量，不是ppm。

第24步全步新焦1.0000486441、半步 .9999506499，均拒绝；四分之一步焦 .9999317402 且真实误差下降后才接受。线性约束求解的剩余违约 .00004187145 未被当成可行证书；每一候选仍重新计算实际两主曲率、支撑、半径、标点和浸入行列式。导数校验：度量1.03597e-6、正规矩阵5.995e-16、梯度5.648e-14、几何8.455e-9、新方向Rayleigh3.74749e-10。求解2488.557秒、峰内存2566.45MiB，达到单次预算即保存后续检查点，课题继续。

归档 `16807104208`（59577B），ZIP SHA256 `9b81f93830479d6d9301ec7608ead72250bb403b032c9ed10f6f179a87333bf4`；实际面 `macro-curvature-inward.npz` SHA256 `9b71c0efc3fe07ddd0dd84b46c0d9155327d673f45609e235f73aee9312bf12b`，原始系数SHA256 `f3d9e03467d0c00158dca55483567258f7ebe669751fb6fb151c6fcb72028ab2`。这仍是 q(v)、Q(v) 自由的单首姿构造，未冻结一个达到目标的度量，未给整时换像族，也无全域管证书。下一运行从这个实际面继续同一 R 和标点；暂放宽R=.20的另支仅作探索输入，不计本结果。

## 2026-12-14 20:55 UTC：对真实更新使用冻结联络的全向量曲率锥

令 X 是当前真曲面，Y=X+δ 为拟接受真曲面。在同一材料坐标下，记 Γ_X(u,u)=(dX)^+D²X[u,u]，L_X(Y)[u,u]=2〈dXu,dYu〉−|dXu|²。对所有非零u要求 L_X(Y)>0 且

```
R |D²Y[u,u]−dY Γ_X(u,u)| ≤ c L_X(Y)[u,u].
```

该约束关于Y为凸约束。因为 Y 的法向投影消去 dYΓ，而 L_X(Y)[u,u]=|dYu|²−|dδu|²≤|dYu|²，它严格充分保证真 Y 的所有法曲率绝对值≤c/R；这里没有把旧法向代替新法向。冻结Γ只造成充分条件的保守性，下一实际步重新在已更新真X上冻结，比较目标及物理R不因此改动。

单个材料足用正定L白化后，三向量二型为 p+q cos2θ+r sin2θ，其模长平方最大化是二维球面的信赖域问题。C分支 `7bdb288701146086fc344afb152a80f599919c37` 的独立内核返回整个实方向圆的最坏比、材料方向u、Γ_X(u,u)和最坏向量的单位法向ν。该处支持不等式为
Rν·(D²Y[u,u]−dYΓ_X)≤c(2dXu·dYu−|dXu|²)，逐步追加给真实位置二次规划。内核只用浮点，尚无空间区间包络。

新脚本 `scripts/r940_use_full_covariant_curvature_cones_for_each_actual_update_of_the_macro_sphere.py` 从已存 .6156613273 真面起步，R=.29866、物理焦门 .99995、线性内侧门 .9997 与轴标点保持。每候选先检查L正定，整个切向圆的协变比与实际主曲率均过采样门后才可接受；支撑、半径、浸入和真实误差仍单独复核。初次原生运行同时检验72随机六喷与每喷8192方向、旧真实度量导数、追加的协变支持平面导数。内层缓存同一实际迭代的分解和已有方向逆列，并延续非负对偶系数；它仅节省重复求解，物理曲面和可行检查不变。开始实算，不能预记为误差下降或全域曲率证书。

## 2026-12-14 20:58 UTC：暂减曲率半径的独立输入支，仍不满足所需reach

源 `1b29be80206d9d40b24741fc5d1ade66d9c7b4c9`，运行 [49382095977](https://github.com/Rogerhu12/math-research-public/actions/runs/49382095977)。这里从同一 .796574614454 真面开始，但探索半径取 **R=.20**，而本课题宏尺度需要至少 .29866；报告明确 `meets_required_reach=false`，不可并入同R精化或完成候选。

47次实际接受更新后510×193密网旋转缺陷降到 **.06700215043613895**，RMS .008793332780867313；工作网峰 .06692964239361336、RMS .008774719726398839。峰位(v,θ)=(.98,1.1617347833587255)，已从原腰部移至极帽接口。最大真实位移 .08357903698554325；两轴弦 .8964847606390084 不变。对临时R=.20的焦 .9999385075529755、支撑 .06335178890146966、半径1.4932711549170463。换算到所需R=.29866，该焦约1.49321，故明显不合格。自由均值q范围 [.3287367253,1.9843642584]，Q范围 [.8404820787,4.7157350962]；仍未固定目标度量。

导数检查度量1.03597e-6、正规矩阵4.496e-16、梯度4.090e-14、几何1.48649e-4（过该程序2e-4阈）、新Rayleigh2.83750e-8。末全步实际焦1.0007395并越半径门而拒绝，四分之一步过临时门才接受。2448.741秒，2441.21MiB。归档 `16807897346`（71806B），ZIP SHA256 `58ecf7ff4049b05454917883db1e2868278d439cca839b69786c3203400c8fc5`，真实位置 `macro-rotation-temporary-reach.npz` SHA256 `4f9c817eead48504a6a9318a15036987448ad622ada3762599031aaa5f5cedf0`、系数SHA256 `4b2065feb3c6e7748dea222d1aef1d26fae632006619f4209b8ccfffb21315c3`。保存这个新输入用于后续恢复曲率半径或调整极帽的实际构造；不会以放宽条件代替原完成标准。

## 2026-12-14 21:12 UTC：接入已有.299管证据的真实首姿补丁

D分支 `8dca8b62cea5a6cbcc91381655930560df905fad` 的整142时段实际修形已逐格达到74.75ppm、reach≥.299；其首姿相对原40span首姿有真实补丁，两腰轴标不动。原生浮点导出入口 `084c7dcdc69ee460a84720de4d7f54125b2d0ec1` / `scripts/r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates.py` 提供任意(v,θ)真六喷，原件是102径段×240角段的径向Bernstein五次、角向八次位置多项式；不是六喷采样插值。3031格非零、首末径格严格零，沿用原腰极光滑接合。导出文件为精确区间系数的浮点中点；D分支的严格证书仍以原精确物理位置为对象，不能无说明转成此浮点文件的全域证明。

归档 `16809571508`（2,823,030B），ZIP SHA256 `44fe7ba7c4628156ede99de1ebd2f7d57de3f5da2ef03b5ae67e63f446e6a95e`；`initial-extra.npz` SHA256 `010f8716d8e63694a14cad2042855ec50c8aded259cdf73b7b29f93761cc9ccf`。源原生抽样补丁最大位移7.5487e-8、裸径二喷最大 .00909，说明它主要增加局部曲率余量；不据小位移推断加入其它新面后仍有相同reach。

新脚本 `scripts/r940_continue_the_macro_sphere_from_the_actual_initial_surface_with_more_reach.py` 先把这组真实补丁加在完整原40span加lifted-pressure首姿上，再沿已保存 .6156613273 大位移场的若干强度逐一计算实际曲率、支撑、半径、标点及缺陷，只从当前R=.29866采样可行的点中选择新起点。此后全向量协变锥逐步实际修形。不会把D的管证书直接赋给与旧大位移叠加后的面。仍是自由q/Q的物理输入搜索，尚非固定g精化或整时换像族。

## 2026-12-14 21:34 UTC：同R第二轮25步降到 .304778

源 `4ad28322027126f2d8d634c82ac5bf86bdcca2fc`，原生 [49389717526](https://github.com/Rogerhu12/math-research-public/actions/runs/49389717526)。从已存实际首姿 `9b71c0efc3fe07ddd0dd84b46c0d9155327d673f45609e235f73aee9312bf12b` 接续，物理R=.29866、轴标、5850位置空间及几何门保持；线性曲率内门为 .9997。

25次均实际接受，密网510×193的旋转缺陷 **.6156613272769723 → .30477783786480306**，RMS .19401233474071045 → **.10449203214095924**；工作306×129峰 .3046958384380954。末峰转到(v,θ)=(.3289856,.2699806186678728)，全曲面相对原首姿的最大真实移动 .04957408342179797。两轴弦 .8964847606390084 保持，真实采样焦 .999889833546589、支撑 .05833391492549651、半径1.4932885384291994。q范围 [.3387247757037,2.035141028905]，Q范围 [.872394296067,4.612992974610]，仍为自由函数，误差非ppm。

末候选全步焦1.0003466307、半步 .9999609126，均未过物理 .99995 门；四分之一步才接受。线性残违约 .000102869636 没有当成几何证据。度量导数核1.11492e-6，正规矩阵2.96829e-16，梯度1.84192e-16，几何9.80829e-9，新方向支持行6.78416e-10。2455.939秒、2515.45MiB保存后继续。该密网参与方向交换和实际接受，只是训练/复核网，未声称独立全域证书。

归档 `16812761401`（58943B），ZIP SHA256 `ad5b8df54bc48408f18544b40a3996f68e5c0896c8aa8f2cbf83ed44522d4acb`；`macro-curvature-inward.npz` SHA256 `7bc5e5efdc4a2deb9a4ef811eb08b4883b23cb5c2cf2bad149b2018fdb997a47`、系数 `72443a1d30e0e42a3de83f9a81d48b501a155588e7c2856d92482c53a8405821`。同R输入继续向1ppm缩小真三项Gram缺陷，同时完整协变曲率锥分支独立复核。

## 2026-12-14 21:39 UTC：全向量协变曲率锥34步到 .133922

源 `9b2fcf1cb266213c3158c83ba7108bf7fa3629eb`，原生 [49390622357](https://github.com/Rogerhu12/math-research-public/actions/runs/49390622357)。从与前支完全相同的 .6156613273 真实首姿开始，同R=.29866、两轴标、5850位置空间，物理焦门 .99995、线性门 .9997，当前面冻结联络的三维向量二型以**整个切向圆**分离。随机72六喷×8192方向校验通过；追加支持平面导数相对差8.31168e-10，真实度量/几何导数核同前支。

34次真实接受，训练/复核510×193网旋转缺陷 **.6156613272769723 → .1339218647865647**，RMS .19401233474071045 → **.03453852223055228**；工作306×129峰 .13052354356741142、RMS .03451095249371654。密网峰(v,θ)=(.9376,π/4)，工作峰v=.948，已经进入极帽过渡区，须更密取点。相对原首姿的最大物理位移 .0661796175425462，轴弦 .8964847606390084 保持，实际采样焦 .9997005425658525、协变比 .9997009503355704、支撑 .058280377624173554、半径1.4932887747953856。

末全步实际焦 .9996948842，协变比 .9997144412 均过曲率门，但半径1.49329696639超过1.49329而拒绝；半步半径1.49329101501也拒绝，四分之一步才过。完整向量约束确实解决了本步曲率预测问题，接续要将球半径本身的实际候选支持法向也加入交换。末内层4500步未报对偶收敛，线性残差1.44214e-5；该报告不作可行证明，接受依据仍是实际全圆/主率/径/支撑/浸入重算。求解2442.631秒、2447.71MiB。

归档 `16812737091`（66069B），ZIP SHA256 `7e019142417f6d534eb979fb469cb780cb54700c7ecaf9a2f1ef800ec8eccd7c`；`macro-covariant-cone.npz` SHA256 `9133226248bdd7b345d20c481a3788f411033be8c301391e4ce13de4f62c03c8`，原始系数 `3691977f94c23d81e387722d4831b866fa0bd0be1ec86360a3d579d08f86dd0e`。各误差仍是相对量而非ppm；q(v),Q(v)自由，未冻结目标g，所有几何是有限材料网复核，尚无全域管或整时换像构造。

## 2026-12-14 21:45 UTC：真实半径球支持与更密材料网

从上条 .1339218648 真面续同R和5850位置空间。工作网改为192×5，参与全部实际约束的网为320×7，末态另用480×9未训练网检验。原自由q/Q仍以每网明确的角积分公式测量，不把角积分变细称作已固定g精化。初值若在新网显出几何越门，则先报告待恢复，仅几何恢复的第一步允许RMS≤原1.005、峰≤原1.01；后续继续真实下降，未恢复状态不记合格。

当候选点 y 的半径过门，取ν=y/|y|，追加关于真位置Y的半空间 ν·Y≤r₀。所有这种半空间的交正是闭球，因此每条支持面严格必要，覆盖全部方向则充分。程序把当前候选的新法向和材料足加入同一真实位置二次规划，并在候选重算实际|Y|；线性内侧r₀=1.493288、物理门1.49329保持。支持行与实际位置增量另作逐点恒等式核查，不把旧切平面的过门当成真实半径过门。原完整协变曲率锥及全部支撑/浸入/标记检查保持。入口 `scripts/r940_exchange_true_radius_supports_and_all_curvature_directions_on_the_macro_sphere.py`；归档16812737091双SHA恢复。刚启动，尚无新误差或全域证书。

## 2026-12-14 21:45 UTC：在真厚首姿的已证法测地领内选材料图

D分支 `7a733a80bf9af8b9fa27c235f8ee029c8e02d209` 已将[完整镜腰法领](../results/R940-turning-and-the-local-index-of-the-gauss-map-under-metric-refinement-with-thickness.md#a-full-normal-collar-of-the-physical-mirror)证到C²：仅|II|≤1/R就有全局单射的πR/2双侧法测地领，度量 dr²+a²ds² 中 cos(r/R)≤a≤cosh(r/R)，高度导数≥cos(r/R)。其最早双足的两局部宽梯度都有正高向分量，下移交点即矛盾；根另核过投影P_x的Gronwall唯一性及Jacobi/平行运输的C²逼近论证。有reach≥R时全部|z|<R还落在领内，水平切面reach≥√(R²−z²)。

本次物理输入是**未叠加宏幅自由修形场**的D205首姿，直接恢复其完整分片位移多项式。选择测地长度.45<π×.299/2=.4696681017，原精确曲面的几何先验因此适用；浮点ODE及后续拟合图仍须各自验证，不把原精确Fermi结论自动转给拟合系数。入口 `scripts/r940_choose_a_material_chart_inside_the_certified_normal_collar_of_the_actual_thicker_initial_sphere.py`，原物归档16809571508、双SHA同上。用真实六喷积分，再拟合有限Chebyshev/三角式组成C²图；腰弧长角改的零阶部分到v=.40保持，至v=.90平滑退出，极帽恒等。相较将所有角改挤在短法领内，这一选择将过渡分布到更宽材料区；是否降缺陷由真位置与真链式二喷决定。

图只改标签，image_displacement恒为0，单独永不满足真实换像要求。保轴点、Jacobian、同足实际曲率一致性均复核；即使采样通过，也未宣称拟合图的全域Jacobian证书或固定g。其用途是提供新的完整静态输入，然后继续真实物理修形。

## 2026-12-14 21:49 UTC：更密真实位置网发现曲率峰，八轮几何修复尚未通过

原生 `49400796691`、源 `246891d7db376eb19ac097c1cbc56cf65136dc94` 全流程成功。它以同一个 5850 系数场（原始 z SHA-256 `3691977f94c23d81e387722d4831b866fa0bd0be1ec86360a3d579d08f86dd0e`）复核前节的 .1339218647865647。将接受网由510×193增到714×321时，实际缺陷 .13440734895999107，焦量 **1.039065706960903**，半径 **1.4932919867694225**，已经不满足固定 .99995 / 1.49329 门。之前的可行性只限于所登记的有限网。

新方向包含完整冻结协变曲率圆与真实候选半径的支持平面。支持行直接复算误差7.8131e−17；全向新行差分相对误差3.6624e−10。八轮把全步焦从1.140901降至1.001808992388351、协变锥量1.0018861322775776，候选半径1.4932879811511972已合格，候选缺陷 .12210578436810991，但焦门仍失败。因此没有接受任何一步，保存系数原封未动；不能把 .122106登记成新可行结果。最后QP4500次迭代未收敛，线性余5.2229e−6，有限交换失败不作不可行证明。

另开进程、未参与拟合的918×481实物网给出原保存场缺陷 **.13419984837465615**、RMS .03455448049366705，焦 **1.0396721264060658**，半径 **1.4932938220428653**，支撑 .05827456601601187、轴差 .8964847606390088、实际位移 .06618418155805464，`sampled_geometry_pass=false`。训练133.857秒/4068.38 MiB，复网19.369秒/5343.52 MiB。档 `16813655678`（49623字节），ZIP SHA-256 `1a728c3f5d951b3cd0a4c1f051ca13406010f9f02f54299ebb0902fee2158a0f`，NPZ `c71c313506592ed520bdf7ee81915aeb77b37aab50dd0ea3b0b3ab5b6f5bad31`。

下一实际步骤为扩大几何方向交换、将更密点纳入约束，并以可分离真六喷压低内存；继续保留独立复网。这里未冻结 q/Q，未得到固定 g 的首姿或全时换像族。

## 2026-12-14：将漏峰网直接纳入完整曲率约束

接上一条失败，原5850系数不变，完整接受/曲率搜索网提高为 **918×481**，另 **1122×641** 作未训练复网。使用从同一实际位置基底精确分离的六喷和按点组装约束行，避免存满所有网点稀疏矩阵；开始前用原完整网格矩阵核验保存场、随机场六喷及73组点行误差均<2e−9。每步最多36轮完整曲率圆与真实半径支持平面交换，各轮方向增加上限144/72，缓存QP并在接受真位置后重冻连接；不沿不可行起点缩到零便宣称修复。实际焦、支撑、半径及两材料轴位全部仍需通过，q/Q仍属自由输入搜索。源与算参见 `r940_repair_the_full_covariant_curvature_cone_on_a_dense_separable_macro_sphere.py`。尚无输出，不预记修复成功。

## 2026-12-14 21:53 UTC：换成D205真首姿后的独立大场分支

源 `4634b1f5220491d44584490f3d2e874405677cb1`，原生 `49394063017`。这里实际加了D205六喷位移表（`initial-extra.npz` SHA-256 `010f8716d8e63694a14cad2042855ec50c8aded259cdf73b7b29f93761cc9ccf`），而非只改reach数字。将旧 .615661场以强度1,.99,.98,.95,.9,.8,.6,.4,.2,0分别重新核验实际几何；只有1与0通过510×193采样门，强度1残差较小故据实选用。中间强度并不自动保持曲率门，亦不能按D205证直接推断已变物的reach。

全圆协变锥27次真实接受使缺陷 **.6156613272769723→.1770378303323843**、RMS .194012336284→.0594636960863；工作网 .17281012045982969。最坏(v,φ)=(.9376,π/4)，实际位移 .060323977397929766，轴弦 .8964847606390084。最终训练几何焦 .9996967047290631、半径1.4932894814611963、支撑 .05830545569248673、最小行列式 .6883810281398701。最后完整步半径1.4932903662失败，半步才通过，说明此分支也须真正的半径支持更新。2400.232秒/2479.62 MiB；未做新独立更密复网，受前条漏峰风险影响，暂不将其当作全域合格物。

档 `16812364944`（62369字节），ZIP `ab496ee78b8e2e6c9c7c51d9f99efaa414028e8017b2103a699cd635342f5ce8`，NPZ `10bb5b7d4d6e79494f118533660c305db893004ea4ed91f204f9447a9398591f`，原系数 `798d80ae3be5f23e4be8c7615f935328442504e6b8aa550ac3abd08c98485c98`。它与原首 .133922场分开，均为自由q/Q输入搜索，不是相同固定g下的两次精化。先继续更密全向/半径修复以及真正的H₁定靶求解。

## 2026-12-14 22:17 UTC：缓存原Rayleigh方向的61步续算

原生 `49398956706`，源 `607a6ad811337bfe6567a58268580680517d5d29`。它从同一原首姿场 .30477783786480284 出发，仍保R=.29866、两轴弦 .8964847606390084，采用缓存二次方向、线性焦门.9993和每轮新Rayleigh方向；本分支没有把完整冻结协变圆加入接受判据。

**61次真实接受** 后，510×193接受网缺陷 **.0688507752973622**、RMS .011393386077843919；工作网 .0688151967104337。峰位(v,φ)=(.98,.40906154343617096)，实际位移 .0786707903664551，焦 .9993078656184384，半径1.4932887574934475、支撑 .05844358608723081、最小行列式 .7464778281471851。最后全步半径1.4932909132失败，半步才接受；最后QP4500次未收敛、线性余1.7116e−6。2412.804秒/2478.77 MiB。

档 `16816115746`（79068字节），ZIP SHA `dccbf637cb82675f04fb5d52bf8f75f2501959588cbbd9c71274fc58c013b00f`，NPZ `66d831ba33ebd8f71a6ad9d7a8a0540e7888473dcc6495ead64e2a3ec73e8af8`，原z `bac0a1aefcfbde7729e6183dc4e42e710f31331ed92c7de35359c6f63623fca9`。

这又是一项有限网实物下降，**不是ppm**；此前.133922场在新网失焦的事实仍有效。本场须转入包含角基底结的更密网、完整协变圆和真实半径支持的独立检验/修复。q/Q还自由，未取得固定g或全域几何证。

### 从.068851实际场进入新网与完整方向

下一原生作业沿用可分离真位置源 `08c19bb8`，恢复档16816115746的原始场。工作网改为510×241、接受/全向曲率网918×481，两张角网都含40个角区间的三次B样条的全部角结；另1122×641独立复网。R、两轴位及半径门保持；每步最多36次完整协变圆和真实半径支持交换。线性焦门.9993、初μ=2.004061075813651取自真实最后一步。初网若失败明确作几何修复，不把方向缩到零算接受；没有预记新网通过。

### 真稠网全圆修复：六步后独立网仍越焦与半径门

源08c19bb8、运行49402267312在完整曲率圆与真实半径平面交换下结束。5850真实位置系数、工作510×193，接受918×481（含全部40角样条结点）；先修原场焦1.0396721，再六次实际接受，旋转度量谱峰.1341998484→.08147032891、RMS.01443085423，位置改量.07341825。最后一轮加至7253行，完整方向圆焦.99979218，真实焦.99974642、半径1.49328746442、轴差.896484760639；这些是该接受网的数据。

在未用于接受的1122×641网上，同一保存场谱峰 **.08126877012**，实际焦 **1.00211653142**、半径 **1.49329572732**，均越既定门，故该场仍未形成合格静态初物。较粗网含全部角结点也不能代替格间极值控制；后续需纳入这批真实位置并加足内余量。两旋转均值系数仍自由，不属于冻结g精化。

可分离六喷与原稀疏矩阵在保存大场上的最大差1.39e−11，随机场/成对约束行≤1.39e−17；真实半径支持行误8.05e−17。耗时3538.55秒，峰值3833.53MiB；预算只在外迭代间检查，最后完整曲率交换使时长超过2400秒，未据此截断该步。档16818468280、ZIP SHA256 668b968a4bad448f83c0678b216e4b3c79ca6a4bd4c7cf72f3e9e63d8539eb5d；NPZ SHA256 db4d60b1604bab730b6f6317e3362a5e0c1abb053cb6624ffbbfeddb42b1ce6a，原系数SHA256 292e649515abbb199a1ecd1b8fc076c38b7d85fe2e7e8de3f140b9895af2154b。[完整摘要](../computations/20261214-full-circle-dense-macro-radius-repair-result.json)保留固定参数与独网数据。

### .299厚初姿在已证Fermi宽度内的实际坐标结果

源3ce3f78d、运行49400789924，针对D205真实初姿及其真实附加位移，只求材料图，不换物理像。25条真曲面法向测地线长.45，位于π·.299/2以内；49径向采样，原生位置查询3989次，拟合v截止.21124322775。径向系数拟合差.238699、角坐标差.006548，不能把该多项式拟合说成精确Fermi图。

选强度1后，独网133×129的Jacobian样本下界.35908064。旋转谱峰 **1.24973037009→1.22645226139**，RMS.28447575→.22632189，材料标移.07479469；实际链式曲率与原图不变量差1.12e−14。只降低了一部分坐标误差，仍远未构成旋转度量；物理像恒定、δE=0，绝非题目换像运动。采样Jacobian亦不能代替全域图证。

耗时4678.62秒、峰307.55MiB；档16818354287，ZIP SHA256 d00cbb8dfa828275085f853de498d600298fe317445467da56b4b009e0611765，NPZ 98bd289d207f99e56dfdd1d23f5943f6f9544b1a21312539c049b325de12dbfe。[实际参数与输出](../computations/20261214-actual-thicker-initial-sphere-fermi-chart-result.json)。此坐标子问题的当前结论已登记，后续重点继续真实物理输入和固定g。

### 更低旧残差场的完整圆修复与独立网失败

源106d5543、运行49407897627，恢复原.0688507753真场。在510×241工作、918×481接受网，初始实际焦为1.0503662427、半径1.4933364864，故先修几何。六步实际接受后谱峰 **.0668734234427**、RMS .00998587614、实际位移 .08194576，接受网焦 .999458380994、半径1.49328765823、两轴差 .896484760639。最后完整步的谱峰 .07705982 上升，半步才接受；其7896行QP4500次仍有线性违约 .00045118。

独立1122×641网上，同一场谱峰 **.0668734234458**、焦 **1.00202540532**、半径1.49328971523，曲率门再次失败。保留全方向圆仍不等于掌握空间格间极值。下一次须以更密的独立网作为真实接受网、给曲率足够内余量，并修复QP精度；不继续引用旧接受网代替几何证。此轮仍在自由旋转系数下换物，不是固定g精化。

耗时3714.07秒、峰4604.32MiB；独立复核13.29秒。档16821573455、ZIP SHA256 98cf18696c504ed11e665da6c3d14fa9692e755c3d82fa5f27a16ac4018fe633；NPZ SHA256 9e2c8e8359e20d03424ca96ec34e52a62f765457cf7231b165e7f1e3d7c21bb6，原系数21ec7451fc7541baea4f67f7b774358c0ac0d33035804bf665fefcf6b622b494。[参数、六步与独立网](../computations/20261214-lower-macro-residual-after-full-circle-dense-repair.json)。

### 把漏峰复网纳入实际接受，并更换约束求解器

恢复本页档16821573455的同一5850系数真场。新原生源 `r940_refine_the_actual_macro_sphere_with_scaled_primal_constraints_and_a_spatial_curvature_margin.py` 保持实际位置和两轴标记，将1122×641旧独立网直接用作接受网，另1224×801留出。实际焦门收为.997，线性全圆门.994；半径分别1.49328与1.493275。这些内余量用于解决已两次发现的格间漏峰，尚未算作全域证。

QP改为变量对角尺度及行范数尺度下的稀疏原始问题，用固定版本OSQP 1.0.5；每轮仍以完整实际曲率圆、位置、半径和两轴约束作最终接受，日志保留原单位违约、归一违约、停止状态。避免把上轮4500次仍未收敛的对偶输出等同已满足线性约束。官方接口见 https://osqp.org/docs/interfaces/python.html 与 https://osqp.org/docs/interfaces/solver_settings.html 。没有更换物理目标为固定g；q/Q仍只在静态输入搜索中自由。

### 旧宏场的散点查询失败与固定系数索引修复

较早源5b0d0236、运行49387475583在13013次真测地线查询后得到拟合长度.53421225、截止v=.25、径向拟合差.191519和角差.004665；仅完成强度0。第一次非零重标的散点批次触发 `offset==len(z)` 断言，无成功材料图、无结果档。原因是腰角基函数按本次查询支撑删列，保存系数的全局列号遂改变；完整四分之一网或覆盖全角的测地线批次未暴露此错。

修复令角列仅由镜面对称奇偶决定，与查询点无关；基础六喷改用同一可分离真实场。新增把七个分散点整体查询与逐点查询作六喷比较，先原生核对恒定系数身份。此任务只检查该具体失效，不重跑数小时旧测地线；今后完整调用会先保存拟合系数，后续失败也保留中间档。已完成的.299初姿Fermi结果另有独立源，不把本次失败倒算为成功。

固定列号检查源e33e8845、运行49422518398已成功：5850个保存系数，七点整体与逐点散查询的六喷最大差依次为1.12e−16、6.67e−16、2.23e−16、1.43e−14、3.56e−15、1.56e−14。档16824637769、ZIP SHA256 751a8e20b6725b1aef39e78a7b0a1b69ba0fc76d4d1df3e08d9aa006b10cbbbb。[原生输出](../computations/20261214-fixed-coefficient-macro-scattered-six-jet-check.json)。该修复只恢复真实位置求值的一致性，不提供新的测地线图或全域几何证。
