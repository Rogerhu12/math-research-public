# 共定向闭腰的 16、32、64、128 跨真实固定度量计算

GitHub Actions run 46501046419，job 142138832199，运行提交 `2dc17e22e0a515761e172c033415e4b12e525dd3`。以下数值读取自各实际科学步骤的最后回执。母位置为 13b7 共定向闭腰；每层采用原 R395 完整材料度量及其静态标记。径向五次 B 样条作实际结插入，新增角 Fourier 通道零填，然后对同一个目标进行实际位置优化。

| 径跨及最高角模 | 真实接受步 | 最大选线网峰值 | 求解以外观察网峰值 | 系数 SHA-256 |
|---|---:|---:|---:|---|
| 16 / 13 | 4 | 0.00439159390358 | — | `8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a` |
| 32 / 21 | 5 | 0.00274052600560 | — | `64b01409d5b9cbce51a26a1953c88f8013fcf5c47338f64bd3b9f294d3bcbcff` |
| 64 / 31 | 18 | 0.00224102324772 | 0.002251586737392469 | `c88fc814f2ab86efffa3ee2b6dd1dc25f4ecae5639cccdf9344630bdfe9e81d8` |
| 128 / 41 | 10 | 0.00223161423030 | 0.0022407834716595557 | `8375c69fdc63053520a29de12e1d1275f76399b788f2cfff2b5b61bdc11e344f` |

64 跨归档 `2dcd3e784f80671af8fd3f2b7087cf378f30ce9b0731514a73967569350426a2`，128 跨归档 `7c483e19f50f8524c59818d1263acd9e70340a8cf5425c8c920a1d74559f5cd7`。两场在各自独立观察网上的主曲率最大值分别为 2.6984387699701893 和 2.6984511416374337。真赤道材料见证给出全欧氏刚体下界 .18689608626 和 .18689612270。这些系数归档分别属于本次 CI 的真实运算。R418 的实际 `00e5` 归档与本次 `c88f` 分别绑定各自证书。

64 跨的有向检查覆盖了首层 2,048,000 个闭胞，给出完整连续 Gram 上界 0.034632293992569334。几何首层有 380 个未决径批，仅将这些径批细分后又核 389,120 个闭胞，余 144 个未决径批。回执中 `complete_geometry=false`。这两个归档的有限网下降还需要其各自的连续上下界分离才可转为严格全域下降。

## 原运行入口

在题目录的 `scripts` 下执行，取单线程 BLAS。32 跨重生后，`parent` 取该实际归档内 `c` 字面字节的 SHA-256。本次它逐字等于 `64b01409d5b9cbce51a26a1953c88f8013fcf5c47338f64bd3b9f294d3bcbcff`。

```bash
python -u "3f95_short_waist_complete_jets_compare.py"
python -u "3f95_strong_waist_cooriented_full_seed.py"
python -u "3f95_short_waist_material_rigid_witness.py"
python -u "3f95_short_waist_cooriented_full_xyz.py" --spans 16 --degree 13 --steps 8 --rad 33 --angles 74 --out "fixed16.npz"
python -u "3f95_short_waist_material_rigid_witness.py" "fixed16.npz"
python -u "3f95_short_waist_cooriented_full_xyz.py" --warm "fixed16.npz" --spans 32 --degree 21 --steps 9 --rad 53 --angles 103 --out "fixed32.npz"
python -u "3f95_short_waist_material_rigid_witness.py" "fixed32.npz"
python -u "3f95_short_waist_cooriented_priced.py" --expected "$parent" --warm "fixed32.npz" --spans 64 --degree 31 --rad 75 --angles 111 --sites 9 --steps 18 --out "fixed64.npz"
python -u "3f95_short_waist_material_rigid_witness.py" "fixed64.npz"
python -u "3f95_short_waist_cooriented_priced.py" --warm "fixed64.npz" --spans 128 --degree 41 --rad 117 --angles 151 --sites 9 --steps 10 --out "fixed128.npz"
python -u "3f95_short_waist_material_rigid_witness.py" "fixed128.npz"
python -u "3f95_short_waist_cooriented_child_cover.py" "fixed64.npz" --rad 1000 --angles 256 --arc 128000 --receipt "bound64-a.json"
python -u "3f95_short_waist_cooriented_child_cover.py" "fixed64.npz" --rad 2000 --angles 512 --arc 128000 --continue-from "bound64-a.json" --receipt "bound64-b.json"
```
