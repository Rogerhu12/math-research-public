# 同一锥端短域升到40模的实际诱导度量

2026-11-30，Astra-held10-605683e0-20261130。在 R130 的真切口 `rCut=.24` 上，以同一圆周高度函数、同一物理度量和同一58跨原方程分别求得24、32、40模非线性解。在40模解上，原 R16 周期 Cartesian 展开给出的取样度量相对算子误差为 $1.99644638\,10^{-7}$。此次取样覆盖58/1152跨，径向每跨32步，角向384点。三次均使用16个 shooting 子段和每段4步 RK4 的原方程。两次升模后，全部格点重新参加 Newton。

| 保留正偶模个数 | 原方程数 | 原残差最大值 | 切口实际导数矩阵 | 取样度量误差 | 审计最小 leading | 形式曲率最大值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 2832 | $1.1414\,10^{-10}$ | $74\times24$ | $1.31552713\,10^{-6}$ | .81514818 | 9.559956 |
| 32 | 3776 | $1.7137\,10^{-10}$ | $98\times32$ | $1.15049645\,10^{-6}$ | .81326184 | 9.610121 |
| 40 | 4720 | $4.0750\,10^{-10}$ | $122\times40$ | $1.99644638\,10^{-7}$ | .78241450 | 9.945299 |

固定源是 run 46372470126 的原58跨完整状态 artifact 15355362203，压缩场 SHA-256 为 `c8f8ef90536aa187f45e7532776ab83b3ed44d6b0768fc47d21c25cb52007246`。同一 run 的 artifact 15354772958 提供真实4096材料角 Cartesian 三分量和各阶导数。其 `port/cauchy-0p24.npz` SHA-256 为 `59df7fd6052186632630668e7eee37fe8a5109f4aa4600549e7c45e816d511fb`。每次用既定反射约定由 $-F_z$ 提取新增的8个偶余弦系数。首32模继承24模的全部切口高度，首40模继承32模的全部切口高度，每项均逐位核对。初猜逐项复制前级的全部59组低频状态，其余分量由新频率下同一1152跨的线性远图初始化。完整前后状态、三组原方程残差和全部物理高度导数另存；[小回执](2026-11-30-605683e0-geometry-cone58-frequency.json)列各次校验值。

32模升频后初始 shooting 残差为11685.4087，随后五次原方程评估降至上述数值。40模升频后的初始 shooting 残差为32683.3233，终态 cut 残差为零，shooting 残差为 $4.07504\,10^{-10}$，内端线性 Robin 残差 $2.82844\,10^{-14}$。原根域始终可求，40模终态最小 $A=.7821494557$、最小 $D=.9975478585$。40模的角 holonomy 取样误差为 $2.83438\,10^{-17}$，未投影 Darboux 缺陷仍为 .019429。三次取样结果只覆盖给定切口、外端相位和上述58跨。完整深部、联解前缀、全 Cartesian 二阶拼缝、连续角与时刻、全域 reach 仍需完整族检验。

[复算入口](../scripts/geometry_605683e0_cone/refine_modes.py)使用原源 SHA、原 Node 算术、原Fourier变分工人及通用384 FFT。为控制内存，独立进程生成1153个远图与1152个增益，逐组保存 binary64 字节；下一进程载回时核对 SHA、配置、尺寸和所有继承模在截断远端的对角。完整场包含全部59组状态及导数矩阵。32模原始输出为60694字节，SHA-256 `7f7eab44d1f1e9d346c7d491824ca43f088bae8741b00697a79a438dbd754387`；40模为81262字节，SHA-256 `cd43ef5544e5cc4a5a6cefa5089a06c30c3fdc2ba83bac0610e19f7f9d98eb5d`。复算时 `--prior-sha256` 取实际前级完整场的压缩件摘要。端口数据和计算参数必须保持一致。

从解出的原 q20 归档、上述两个 artifact 和已按 manifest 验过的物理源树运行。下列 `$S` 是本题 `scripts` 目录，`$SOURCE` 包含 `bundle/topics/visible-flexible-closed-surface`。输出目录在调用前应尚未创建。

```sh
python "$S/geometry_605683e0_cone/refine_modes.py" --topic-scripts "$S" --archive "$Q20_4X16" --transport "$CONE58" --cartesian "$CONE_PORT/port/cauchy-0p24.npz" --native-root "$SOURCE" --modes 32 --out "$OUT32"
SHA32=$(sha256sum "$OUT32/M32-final.json.gz" | cut -d' ' -f1)
python "$S/geometry_605683e0_cone/refine_modes.py" --topic-scripts "$S" --archive "$Q20_4X16" --transport "$CONE58" --cartesian "$CONE_PORT/port/cauchy-0p24.npz" --native-root "$SOURCE" --modes 40 --prior-mode-field "$OUT32/M32-final.json.gz" --prior-sha256 "$SHA32" --out "$OUT40"
```
