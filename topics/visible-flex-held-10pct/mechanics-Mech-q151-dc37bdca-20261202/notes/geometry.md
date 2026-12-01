# q151/M20 几何、自然子午面与夹具量纲

本工程使用 R152–154 的 q151/M20（R151 给平化方法，但其数表是较早的 q120）。材料坐标统一为肩 `s` 从赤道到缝、帽 `r` 从极点到缝，公共角 `u` 向同一方向增加。上下半面由反射得到，四个标记分别附在三个上盘、一个下盘。原始肩 SHA-256 为 `8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07`，帽场为 `0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77`，接帽基为 `96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e`。见 [R152](../../results/R152-q151-material-chord-and-whole-phase-geometry.md)、[R153](../../results/R153-q151-complete-fixed-physical-metric.md) 和 [R154](../../results/R154-q151-whole-material-and-image-distance.md)。

## 可复算的嵌入

- `scripts/recover_inputs.py --cache $CACHE` 复取 46445950602/15391678210、46446943906/15391484434、46447447763/15390973981，校验 ZIP 和实际数组。原生 `regular_tensor_cap.py --angular 127 --radial 24 --order 8` 重建上述 SHA 完全相同的接帽基。此处的 24 是笛卡尔水平发展基的阶数，原帽场为 64 模、32 阶。 已在同机比较四种 OpenBLAS 内核（Haswell、SkylakeX、Zen、Sandybridge），均逐字节返回上列哈希。禁用 NumPy 的 AVX-512 分派后，315 个拟合系数末位发生变化，最大绝对差 $1.356\,10^{-20}$，准确复现另一台 Actions 主机的错误候选 SHA-256 `c67790dbd778df1ae18dadcedf66e87f2a18c7d6e9ed44d6376289f0fb0178b0`。脚本遇到任何不匹配都只接受原五网格运行 46635492522 的 artifact 15480168552（ZIP SHA-256 `caeb8374193b014e8937d519fd6687615fd3eaaf0beacfe72697689760190735`）内的 `joined/cartesian-cap-basis.npz`；可传 `--archived-basis` 直接走此路径。本工程实际下载并分别核验了 ZIP、原基和原接缝定义。
- `scripts/q151_geometry.py` 调用原肩的共享二阶 jet Hermite 五次（855 跨）。反解 $u=\psi-e(s)\sin(2\psi)/2$ 后，隐微分给出 $\psi_s,\psi_u,\psi_{ss},\psi_{su},\psi_{uu}$。赤道按凸支撑函数准确反解弧长并叠加原宽 .04 的恢复项。帽由原精确有理接缝多项式生成，最高径向次数 192、角频 128。先消去轴点高度常数再计算平化，避免 $10^{-9}$ 邻域的高度差在双精度下消失。运行时同时给出位置及五项一、二阶材料导数，同一物质点在所有相位有相同标签。
- 未标记域 $F_\alpha=R_\alpha X(q,u-\alpha)$，R152 的 $t\in[0,1]$ 对应 $0\le\alpha\le\pi/2$。半转对称给出延拓周期 $\pi$。原标记永远在实验室固定的平极图，`marker_height()` 另给小于绝对 $z$ 一个 ULP 的竖直偏移。平盘半径 $10^{-9}$ 模型单位在 150 mm 总高时为 0.06088 nm，过渡带外缘 $10^{-5}$ 对应 0.6088 微米。四个标记每个半径 3.805 pm。标记同相位完全相消，不能作为实际制造夹具的接触面积。
- 原始上极高 $1.2319179644836905$，两极距 $H=2.463835928967381$。四标记给实际总高的增量小于 $4.174\,10^{-27}$ 模型单位。统一换算 $1$ 模型单位 $=60.8806772547$ mm，$181.4168<D<181.4279$ mm、$h=0.6$ mm。不得对 A、B 分别缩放。R153 认证原有限代表对共同材料目标的全相位度量相对误差 $<5.590867\,10^{-7}$，同一有限代表的积分加密只检验力学积分。

## 旋转自然形

若 $g=E(q)dq^2+2F(q)dqdu+G(q)du^2$，取 $\theta=u+\int F/G\,dq$ 消去混合项。设 $\rho=\sqrt G$，则旋转沉浸的子午高度导数须满足 $z'^2=E-F^2/G-\rho'^2$。本例无标记域的 $F=0$。R153 的肩有 $g=h'^2ds^2+a(h)^2du^2$，真实子午弧长 $\ell=h(s)$，预设转角 $\gamma$ 给 $a_\ell=\sin\gamma$、$z_\ell=\cos\gamma$。肩段 $|a_\ell|\le0.997961388515$，$z_\ell\ge0.0638205847153$。帽有 $\rho=r$、$E=1+[(\chi B)']^2$，选上帽 $z=z_{\rm pole}-\chi B$，平盘达到等号。两肩峰角、两段渐变转速及终锥全部按原 R153 参数；该旋转面极点之间模型高 2.4847009089707073，同一缩放下为 151.270274 mm。与 A 在两极位置逐点固支时，B 必须在两侧各适配约 0.635137 mm 的天然高度差。

三个离轴标记使 $g_{uu}=r^2+(\partial_u b)^2$ 依赖 $u$。即使换图，四个标记中心也是内蕴高斯曲率非光滑集的四个孤立点，其他拼接奇性沿整圈出现。局部径向图 $b=C d^{2+j/5}+O(d^{4+j/5})$ 的 $K$ 以非零常数乘 $d^{2j/5}$ 起始。任意连续旋转群作用都必须逐个固定四点，而平滑的嵌入旋转球面只有两极固定点。故原**完整四标记度量没有精确旋转球面**。工程计算可选 `reference='revolution', markers=True`，其准确旋转主体加四个原标记图，实现完整目标度量。选择 `markers=False` 得纯旋转面，两者度量差的算子范数在标记处小于 $7.06\,10^{-27}$，其余处为零；这两种建模应注明。

## 近极运动的直接校核

原帽缝上 $u=0$ 的材料点由 $\alpha=0$ 到 $\pi/2$ 的模型坐标依次为 $(0.29511092511622505,0,1.2212436915822922)$ 和 $(0.2948287816696104,0,1.2160631426995403)$。它们直接来自原张量最后一个共享位置 jet。角参数在两轴取精确四分之一整圈，所有频率的正弦余弦是 $0,\pm1$。平方位移可由二进制系数作有理数运算。位移 $0.005188226252877695$，即 0.3158627280 mm，大于 $0.00174098D$。该点到极点沿径线的长度至多 $0.295\sqrt{(1+W^2)(1+5.590867\,10^{-7})}<0.295603<0.1D$。径向目标数值积分为 0.29534181458。

因此“近极半径 $0.1D$ 内位移 $\le0.0017D$”若取作严格夹具间隙，将与原相位族冲突。按固定目标度量扫到 $0.1D$ 外圈，原形的最大完整相位运动约 $0.0052590$ 模型单位，即 $0.32017$ mm 或 $0.001765D$。这是相对固定实验室材料标号的运动。硬限位会在完整 $\pi/2$ 行程前接触；其后的压靠变形与反力应由夹具模型处理。点态严格反例与扫网格的最大值应分别引用。

## 微分几何回读

以 97 个角点以及内核、肩、缝、帽、平化环的实坐标与原 `phase_mesh.py` 分开放大比较，两图位置最大误差分别为 $8.89\,10^{-16}$、$6.67\,10^{-16}$。把帽侧 $r_s=-4494418537445871/4503599627370496$ 的一、二次因子转入肩坐标后，位置和五个导数的缝误差都低于 $3.55\,10^{-16}$。中心差步长 $10^{-4},5\,10^{-5},2.5\,10^{-5}$ 给肩 $X_{ss}$ 最大交叉误差 $4.95\,10^{-7},1.24\,10^{-7},3.10\,10^{-8}$，帽 $X_{rr}$ 分别为 $6.75\,10^{-8},1.69\,10^{-8},4.22\,10^{-9}$。原两端同视角的标记导数由 Cartesian Hessian 链式法则算入。

`python scripts/q151_geometry_audit.py --cache "$CACHE" --out results/geometry_audit.json` 重算以上回读、全角/径向细化、逐个原肩五次跨的高斯积分、$\int K\,dA$ 和夹具见证。原场靶度量偏差的采样最大值，在均匀径向 64 点、周向 128 点时为 $9.23\times10^{-10}$，在逐原跨 G3、周向 128 点时为 $3.28\times10^{-7}$，全域几何上界见 R153 的连续认证。

在全部 855 个实肩跨分别取 2、3、5 点高斯，角向取 96、128、192 点，整面面积分别为 23.160265107540592、23.160265108675247、23.160265108675276。对应 $\int K\,dA$ 为 12.566370594882814、12.566370614357721、12.566370614359162，末次距 $4\pi$ 约 $1.1\,10^{-14}$。采样最大 $|\kappa|$ 从 3.04493 至 3.04523 模型单位倒数，R152 全域证书给 $<3.25$。在按 $D$ 的保守下界选择的最外握持圈，用 1024 个角点从初相位扫到末相位，约 $74.47^\circ$ 时第一次越过按 $D$ 上界给出的 $0.0017D$ 间隙。此角度是扫点的工程估计。可复算数值见 [geometry_audit.json](../results/geometry_audit.json)。

## 原场的生产与离线恢复

原运行用 Ubuntu 24.04、Python 3.12、NumPy 2.3.5、SciPy 1.17.0、mpmath 1.3.0，BLAS 和 OpenMP 各一线程。下表中的提交是生产该工件时的源码。历史工作流给出恢复上游输入、装配固定版本源码和运行程序的完整顺序。

| 生产环节 | 生产源码及原运行 | 原输入或产物 |
|---|---|---|
| 冻结非线性肩帽、保留同一真实帽场 | [9c6a066 的工作流](https://github.com/Rogerhu12/math-research-public/blob/9c6a066277d3a462ad4de05fa2832304f4cad1ec/.github/workflows/held10-605683e0-q20-new-metric.yml)，run 46445950602 | 输入 run 46438971886 / 15387699461 的 design-012。依次冻结 M14、16、18、20。取 `frozen-020`，即工件 15391678210 中的 `cap-field.npz` 和同一套 `physical.npz`、`state.npz`、回执。 |
| 定义肩的共享二阶 jet 张量 | [ad75924 的工作流](https://github.com/Rogerhu12/math-research-public/blob/ad75924c5d23f2e3f011d3b97b0ba0f36ba86cbf/.github/workflows/held10-605683e0-q151-geometry.yml)，run 46446943906 | 从上一行同一完整 `frozen-020` 包读回。工件 15391484434 中的 `tensor.npz`。 |
| 展开锁定的实际帽场 | [cf86628 的工作流](https://github.com/Rogerhu12/math-research-public/blob/cf866288a86e1a157174ca437119f160780d56e6/.github/workflows/held10-605683e0-q20-new-metric.yml)，run 46447447763 | 从同一冻结包生成工件 15390973981 中的 `unjoined-fit-data.npz`。 |
| 接合肩帽的两阶 jet | [fa41cc7 的工作流](https://github.com/Rogerhu12/math-research-public/blob/fa41cc773fad349edd4f7b1323a707f288c1be25/.github/workflows/held10-a1252693-q151-meshes.yml)，run 46635492522 | 三件原输入共同生成 `joined/cartesian-cap-basis.npz`。五组网格工件 15480168552 同时保存了原接帽基。 |

以下命令按生产顺序列出。`$S0`、`$S1`、`$S2`、`$S3` 分别指上表四个提交的 `topics/visible-flex-held-10pct/scripts` 目录。`$TMP_Q151` 是库外输出目录。`$NATIVE` 是按前两个历史工作流中的三份 manifest 逐文件校验展开后的 `turn-native/bundle/topics/visible-flexible-closed-surface`，`$SEED` 是 design-012 原工件解压后的目录。该种子 ZIP 的 SHA-256 是 `529181bb8409ad856cee553f21f1e4b461a90ca41a0c5327d4db63e94df30118`。其上游生产步骤保存在 [d04a4fc 的工作流](https://github.com/Rogerhu12/math-research-public/blob/d04a4fc4ae907d96e0ab9f6c329e60a6c15d3aa2/.github/workflows/held10-605683e0-q20-new-metric.yml)。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python "$S0/resume_605683e0/q20/regular_lock_large_amplitude.py" \
  --source "$NATIVE" --seed "$SEED" --out "$TMP_Q151/fields"
joint="$TMP_Q151/fields/frozen-020"
python "$S1/resume_605683e0/regular_prefix/prepare.py" \
  --source "$NATIVE" --packet "$joint" --out "$TMP_Q151/shoulder" \
  --max-frequency 127 --angular 1536 --radial 2049
python "$S2/resume_605683e0/q20/regular_locked_cartesian.py" \
  --joint "$joint" --out "$TMP_Q151/developed"
python "$S3/resume_605683e0/q20/regular_locked_cartesian.py" \
  --joint "$joint" --representation "$TMP_Q151/shoulder" \
  --developed "$TMP_Q151/developed" --out "$TMP_Q151/joined"
```

| 原工件 | 原上传 ZIP 的 SHA-256 | 工程读取的成员及其 SHA-256 |
|---|---|---|
| 15391678210 | `0f9c787abcf06f5961522d07114b4d9905a601b12d6e3170cd09ea6f88106ed4` | `cap-field.npz` · `0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77` |
| 15391484434 | `b5997cb3f2c0419ea33d4ef2c00e68b107d474284a0a023cfff90aaa8c009e02` | `tensor.npz` · `8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07` |
| 15390973981 | `1f4f6677b90d608b2d100aae7a8202b5bbfcec34f23459e55a030442e9b9d10f` | `unjoined-fit-data.npz` · `61512aaf2d4ab1524f3a1aef623ac98dca8af438d153145e43d1017156cb0a9e` |
| 15480168552 | `caeb8374193b014e8937d519fd6687615fd3eaaf0beacfe72697689760190735` | `joined/cartesian-cap-basis.npz` · `96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e` |

ZIP 哈希验证原下载包装，其中包括回执和压缩元数据。恢复同一场的判据是表中对应 NPZ 成员的完整字节哈希。重新打包的 ZIP 可能因文件时间、顺序、压缩实现或回执耗时而有不同哈希。工件到期后，可把原存档或生产后逐件验证相同的 NPZ 放入 `$CACHE/15391678210/`、`$CACHE/15391484434/`、`$CACHE/15390973981/` 和 `$CACHE/joined/`；随后用 `python scripts/recover_inputs.py --cache "$CACHE"` 验证。如果保留了以工件 ID 命名的原 ZIP，脚本还会核对它的包装哈希。`--archived-basis` 路径需要取得 15480168552 的原 ZIP。非线性生产链需要原种子与 manifest 中指定源码，硬件差异可能改变末位，工程只把四个成员哈希都通过的恢复结果标作同一 q151 场。当前工程由原档案恢复了四个准确成员，并已在一台机器上从原三个中间场逐字节重建接帽基；最上游非线性冻结链未另行重跑。
