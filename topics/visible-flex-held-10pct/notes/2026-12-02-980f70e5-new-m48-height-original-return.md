# 同一a253目标的实际48高度改变量：原环、原肩与自己的新1152阶段

本入口使用已完成 run46927406557 的全部48高度方向。新的角/径环和独立肩都取实际选择的1/8步，固定原度量25b77868…及原全部边界条件。预检的910442原环行最大残差约.00695706、78783原肩行约1.076e−5，仅是新非线性求解的起点；LP预测的坡/二阶缝不冒实际返回。

`held10-980f70e5-new-m48-height-return.yml` 同时运行原环和独立原肩，再以两个实际返回重建共同全圈位置/二jet。环原残差数组与field、target、径网一起保存在Actions，重新装配时逐行比较；接受需原未加迫方程残差<2e−9、原D和全径角S严格为正。

`held10-980f70e5-new-m48-height-native.yml` 监听上述工作流完成。先检查真正正常返回，才恢复原1152阶段工厂，对新的真实内U解自己的原根、全部F/J和binary128切向系统，再用新非线性切口重新装配原环。原环逐行回放差<2e−12只是重建一致性条件；改变内U后的新非线性边界仍须单独通过原2e−9阈值，不能沿用旧J作为接受值。失败会保全自己的完整输入和中间返回。

原数据：48H设计artifact15631432361/run46927406557，父M48环15622161326/run46909068630，父实际native 15626439616及15628616012/run46917810107，父原肩15626850497/run46917810110。完整绑定和固定target SHA由源码保留。原R204坏S=0分支不参加新native。

## 入口SHA256

- `topics/visible-flex-held-10pct/scripts/resume_a1252693/geometry/radial_m48_H_return.py`: `a3368bda3ff5789a8bbc7ad7154350206ccea98f79f0a658782b3991424e72f3`.
- `topics/visible-flex-held-10pct/scripts/resume_a1252693/twofold/radial_m48_H_shoulder.py`: `0fb5768efbc4170d3959bce82d7d22a0a910d2cf06498d6a29e62252149a6a34`.
- `topics/visible-flex-held-10pct/scripts/resume_980f70e5/radial_m48_H_new_native.py`: `123385fa72bb9bee8acf4e9d1a8683d673c45f90f103045cd788a1afa61a1b7d`.
- `.github/workflows/held10-980f70e5-new-m48-height-return.yml`: `8af6eea9523414973c913ace2984f55829b7daf7015b877e053189380f3696f8`.
- `.github/workflows/held10-980f70e5-new-m48-height-native.yml`: `126928e85cbd4306342caed6fe6690a0aeadcbbcb48a3620856e7ddef9b3799e`.
