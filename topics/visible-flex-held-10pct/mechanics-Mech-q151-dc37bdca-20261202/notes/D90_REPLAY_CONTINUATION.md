# D150/90°局部径向续算的输入复核

原算例46760602972已驻点，E48→E96的夹圈压应变相邻差2.244625287%，未达原2%目标。续算使用相同的全局K96/M20和局部M10，两个固支片的既定位移和转角约束沿用原内核。归档输入来自源码 `712fe2dc6e670efa5dd9e789fabb058b0b4130a9`，E192工作流源码为 `1d238e3146ee71f64c96b2cf61b4f0cc491476a9`。

| 输入 | SHA-256 |
|---|---|
| 工件15551987997 ZIP | `9e1da9aae0bac9fe537de466b73ad0548f43fdecccc97411cb41999026298673` |
| C1-E96.npz | `60b14fbfcc4035a2e383f5d1a6af94a5ece4a7c876ab05f90407474b5f192e5b` |
| solve-C1-E96.json | `dd0917201681ec162cfc620fba8f96b1f173023ffb16e014ef2d45f5fd21094d` |
| C1-E96-peak.json | `565221253b5336bad349c6b0060da54c25de36aa095a6f6082ca82e8a634ecf1` |
| C1-controlled-comparison.json | `2c714ae415b8d53ab82ddf06da0843dd66fb24fdd299a3f3917a9ea01e815729` |

在工程目录运行，`Q151_CACHE` 使用 REPRODUCE 中的原始三场及已发布接帽基，`Q151_OUT` 存放本次各级结果。历史归档可用时，先核验不求解，再续算：

```sh
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192 --check-only
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192
```

已有本地E96时，第6.5节 `controlled-trace --size D150` 的完整输出目录可作为 `--previous-directory`，代替历史工件。该路径也接受 `--check-only`。两种入口已实际读取同一E96 NPZ以及上述三份JSON，并核对相位、系数维度、基底、驻点余力和G4峰/迹对应关系。以真实E96场调用原 `clamped_edge_modes.transfer`，相位/幅值及全局系数逐项相同；两套径向B样条在包含新旧结点的660个位置进行对照，场值、一阶及二阶导数的最大绝对差除以相应全场最大绝对值，分别为 $3.96\times10^{-16}$、$7.03\times10^{-15}$ 和 $4.71\times10^{-13}$。这是温启动传递检查；平衡及相邻误差另以当次运行结果验收。

```sh
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192 --previous-directory "$Q151_OUT/D150-controlled-trace"
python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E384" --elements 384 --previous-directory "$Q151_OUT/D90-E192"
```

如E96→E192已满足原驻点、1%能量、2%峰迹及固定侧零值条件，第二条记录跳过。云端E192和E384为独立作业，E192已驻点但该相邻比较未通过时才启动E384。每级从明确的原始状态联合松弛全局及局部自由度，保存自己的NPZ、求解JSON、独立G4峰迹、相邻比较、输入身份与输出SHA。

## 每一物理面的完整迹核对

原摘要的跨面包络保留；另外对保存的两面、两半球、固定/自由两侧共24条应变/VM数据逐项核验。D150 E48→E96的12条非零迹最大相邻差2.5736837%，原2%标准仍未通过；固定侧12条为0。H150对应最大1.8343034%，接受状态不变，无需重算。新入口同时保留edgeEnvelopeAccepted和逐项比较，旧摘要亦从最后两级读出全部迹，以免只因跨面包络通过就跳过必要的E384。数值求解主体未改。[标准库独立审计](../scripts/check_controlled_faces.py) · [原两尺度审计回执](../results/controlled_physical_face_trace_audit.json)。
