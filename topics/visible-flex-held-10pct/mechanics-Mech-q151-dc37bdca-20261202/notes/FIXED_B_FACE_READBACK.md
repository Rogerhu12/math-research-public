# 自然 B 双端固定的逐物理面复核

原求解回执给跨两面的全域、夹圈包络及两半球的两侧迹。为区分外表面和内表面，把同一份已存平衡位移代回原四点 Gauss 全面的积分与峰值搜索；在每个已算的材料环同时记录外、内表面的有符号主应变和 von Mises 应力。每面最大绝对主应变取其最压值与最拉值的绝对值较大者。两半球仍完整积分。夹圈为距近极测地半径 $0.10D$–$0.15D$ 的肩部。每份输出给出两个面的峰值、面内材料坐标、NPZ 成员与 ZIP SHA-256，并与原 G4 能量和跨面峰值核对。这个步骤只查冻结波形；它不改变求解自由度，也不调用优化器。

在本工程目录设置 Q151_CACHE、Q151_OUT，按 [复现说明](../REPRODUCE.md) 恢复几何。下表的第一列也是 `--case` 参数。将完整工件放在 `$Q151_CACHE/<工件号>.zip`。原工程归档恢复脚本可按号获取；已过保留期时，须从原参数和前代重新生成、另记新机器的状态身份，不能把自行重建的 NPZ 写成这里列出的官方哈希。

| 状态 | 工件 | 原运行 | ZIP SHA-256 |
|---|---|---|---|
| H72E48 | 15542720801 | 46743339795 | bf869c707a63488b13d879b8ab689dcf2a9a23c8d631bbfaf1d132f58124cc32 |
| H104E48 | 15542817719 | 46749608839 | b47790e2f9f69016d216762d3188c7f52973c8209983e618087bf16924b5a630 |
| H104E96 | 15552026455 | 46761461471 | 97e050637bfcdeadd68791380de401f00b0b1a041235fd81c36931b574c52abd |
| DK72 | 15586061227 | 46840612420 | 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375 |
| DK104 | 15586061227 | 46840612420 | 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375 |
| DE96 | 15589760480 | 46840612420 | cf5466da048e5f430953702e2b83327bb44bbbf82d3ca2e0e8a66332ab9936b5 |

各状态的 NPZ 成员哈希由相应工程运行的 `run.json` 读取，实际成员和已有原 G4 回执都核验后才回放。存储的源 SHA 和工件身份见各 [状态回执](../results/fixed_b_faces/)。H 为高 150 mm；D 为直径 150 mm；D150 先将 jets 和 Cartesian 位移系数置于 D150 的物理毫米，保留 0.6 mm 壁厚、无量纲相位与幅值。

```bash
mkdir -p "$Q151_OUT/fixed-b-faces"
while read -r q151_case q151_id q151_sha; do
  OPENBLAS_NUM_THREADS=1 python scripts/fixed_b_face_readback.py \
    --case "$q151_case" --cache "$Q151_CACHE" --artifact "$q151_id" \
    --archive-sha256 "$q151_sha" --out "$Q151_OUT/fixed-b-faces/$q151_case.json"
done <<'Q151_CASES'
H72E48 15542720801 bf869c707a63488b13d879b8ab689dcf2a9a23c8d631bbfaf1d132f58124cc32
H104E48 15542817719 b47790e2f9f69016d216762d3188c7f52973c8209983e618087bf16924b5a630
H104E96 15552026455 97e050637bfcdeadd68791380de401f00b0b1a041235fd81c36931b574c52abd
DK72 15586061227 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375
DK104 15586061227 0f53a56306ad3545e2713070da5addc79e294d82550b57dddbd22f86f7191375
DE96 15589760480 cf5466da048e5f430953702e2b83327bb44bbbf82d3ca2e0e8a66332ab9936b5
Q151_CASES
python scripts/fixed_b_face_readback.py --compare-root "$Q151_OUT/fixed-b-faces" \
  --out "$Q151_OUT/fixed-b-faces/comparison.json"
```

每个尺寸先固定 E48 比较 K72→K104，再固定 K104 比较 E48→E96。每个比较均以细级值为分母；`maxAbsStrain` 为无量纲应变，`vmMPa` 为 MPa。[四个逐项差值表](../results/fixed_b_faces/comparison.json)

## 球谐基的等值批处理

回放入口对一个径向块调用 `scipy.special.sph_harm_y_all(k+m-1,m,polar,0,diff_n=2)`，再给原 `Basis` 逐项提供相同的 $(n,m)$ 球谐值与导数。数值求解器及归档系数保持原样。加入 `--scalar-harmonics` 可使用逐度数、阶数调用的原路径。以 SciPy 1.17.0、$K=104,M=16$、64 个等距极角 $[0.9,1.3]$（弧度）检验所有非负阶，球谐值、一阶、二阶数组的最大绝差均为 0。同一负载下该单块实测耗时分别为 37.49 s 和 2.73 s。另用原生产 `Basis`、极角 $.73,1.1,1.5,1.7,2.0$ 弧度、128 个均布方位和恒等窗比较，构造出的三张径向基矩阵的最大绝差同样全为 0。原有能量与包络的同场复核还覆盖每个最终回放的全部原环。

```python
import numpy as np
from scipy.special import sph_harm_y, sph_harm_y_all

polar = np.linspace(.9, 1.3, 64)
m = np.arange(17)[:, None, None]
n = m + np.arange(104)[None, :, None]
original = sph_harm_y(n, m, polar, 0., diff_n=2)
table = sph_harm_y_all(120, 16, polar, 0., diff_n=2)
for a, b in zip(original, table):
    print(float(np.max(np.abs(a-b[n.squeeze(-1), m.squeeze(-1)]))))
```

## 逐面结果

下表使用同一面的应变绝对值峰与该面各自的 VM 峰。对于这六个冻结场，全部这两项全域最大值均落在所查夹圈，较小的有符号主应变极值可出现在其他区域。H/D 两个 K104/E96 的最终回读如下。

| 尺寸 | 外面最大绝对主应变 | 外面最大 VM（MPa） | 内面最大绝对主应变 | 内面最大 VM（MPa） |
|---|---:|---:|---:|---:|
| H150 | .35368236% | 4.84692978 | .30564495% | 4.19683104 |
| D150 | .42213510% | 5.78685296 | .37191110% | 5.10556811 |

| 同尺寸相邻级别 | 两区、两面最大绝对应变及 VM 的最大相对差 | 所有逐面有符号应变、VM 的最大相对差 |
|---|---:|---:|
| H150 K72→K104，固定 E48 | 1.78223% | 1.78223% |
| H150 E48→E96，固定 K104 | .0396591% | .222706% |
| D150 K72→K104，固定 E48 | 1.82917% | 1.82917% |
| D150 E48→E96，固定 K104 | .0419934% | .0894137% |

六份回放相对原总能、能量分解、最小面积比及原跨面热点的最大相对偏差为 $3.47\times10^{-13}$。原驻点、能量和单边迹门槛见相应 Actions 求解记录；本表补齐每一物理面各自的指标。限制仍为给定有限试形的静态终态及原跨度 G4 上的极值搜索。
