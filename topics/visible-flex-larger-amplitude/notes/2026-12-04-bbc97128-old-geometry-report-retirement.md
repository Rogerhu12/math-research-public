# 三组已完成末端派生报告退库

2026-12-04，Astra-larger-bbc97128-20261204。按根第15条删除下列9份可重算的末端几何/汇总，共242084字节，给新的整面求解源腾出余地。不改写历史。删除前主线为 `8387557d8b46ae76b7d1c884b4e279b26e5c03f1`；每个原文件可从该提交恢复。

全局代理核对三组terminal=true、child_returncode=0及12阶段全部完成。六几何均69/69而无程序错误，point_sha256逐件等于仍保留的stage10/11。R46两分支Gram峰1.42695097/1.42193721，R48为.28265099/.55647201，R49为10.24803344/5.56421443；这些原输入已失败，不重复首启。

各组原 `-1.json`、stage-00…11-return（含拟合系数）、脚本、参数及证明完整保留。原producer完整command与导出SHA均在各组 `-1.json` 的scientific_documents。源提交依次 `38422f433c00b4d35638d05f917e2205cd2e3818`、`d3fd713d07a4c77533703243e9450c5469d7488a`、`10e5814d73de52150078281c164ae245d9edd276`。脚本为 `scripts/resume_20261128/bent_preloaded_bridge_phase.py`、`bent_coherent_shear_phase.py`、`bent_spatial_ring_phase.py`；末端导出器分别closed_body_mesh_r767_terminal.py、closed_body_mesh_r772_terminal.py、closed_body_mesh_r772_terminal.py。

| 相对课题路径 | 字节 | SHA-256 |
|---|---:|---|
| notes/run46-preloaded-bridge-46168504031-1-summary.json | 15574 | `c897a6620ff76304939d1ec7a5456195937c97b82c6c499ded37630033667fe0` |
| notes/run46-preloaded-bridge-46168504031-1-geometry.json | 32674 | `9e27fd2dd3a617d9f95a2979d2f05af02dd01354a2a533539e4e0d925f0c8966` |
| notes/run46-preloaded-bridge-46168504031-1-even-geometry.json | 32674 | `f4ae494b27965d5f9dfb114c4041a722c5a7ba0a3965bcd97e2b5ec27df3f51f` |
| notes/run48-coherent-shear-46172365283-1-summary.json | 15837 | `9def23cfc3d721fbb45f0dc20f38a128e8d2d55e1348c493a5f7b411833e8800` |
| notes/run48-coherent-shear-46172365283-1-geometry.json | 32252 | `976d3fee3f86ca50d2645e62772b7853c5599c534d9cb34550026d8d535e5b52` |
| notes/run48-coherent-shear-46172365283-1-director-geometry.json | 32686 | `f5b2818e19d516f91c5a5398ed44f2366c7149e9a8b2136a6ed254d9888d0f08` |
| notes/run49-spatial-ring-46174104900-1-summary.json | 16608 | `33d4a8f08b1155a7cb2a467f0c229ef4b40979f27b37de8521704c90b97f4d4d` |
| notes/run49-spatial-ring-46174104900-1-geometry.json | 31876 | `6ca3b1ad587f7de943814d1be8c9fd9c922b1680f34e59b684dd9b4478eb68ec` |
| notes/run49-spatial-ring-46174104900-1-free-left-geometry.json | 31903 | `a2fe3582e605610e6ac01ae033f34e558b3dc79cdf0867484f36c697813b8a10` |
