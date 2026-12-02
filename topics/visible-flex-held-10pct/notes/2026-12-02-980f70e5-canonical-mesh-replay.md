# 原网格回放的处理器算术来源与完整本地返回

原输入、控制、固定度量和全部原场哈希不变。本次恢复使用原两个付费工件15604015282、15623825128；`single_chart_mesh_inputs.py restore`补回原清单中漏取的`shoulder-bound/shoulder-dn.json`，原SHA `bf8daee43d44c6a9eee17d347dc5ca7a8b2276cf60b1d6342dc05057948a1c35`仍核对。

`held10_portable_math.py`取NumPy SVML固定提交`3a713b13018325451c1b939d3914ceff5ec68e19`的高精度双浮点pow/exp指令流，验证两个原件与LICENSE的SHA，以标量IEEE运算逐条转译并保留显式舍入模式；生成物和许可只存运行输出。使用-O0、-frounding-math和显式fma，避免编译器跨舍入设置重排。它不含任何场值替换表。AST入口处理实际加载的源码，包括动态生成的两折flow，主脚本通过`held10_portable_main.py`执行。复数、精确有理算术及标量幂保留原实现。

实际禁用NumPy所有AVX512分支后，完整原tensor、physical_height_jets、联合有限场和两个最终笛卡尔场都字同：

| 对象 | SHA-256 |
|---|---|
| tensor | f1839a492d63abee6cb2ddb15f28a398f4325ca5716a9dcebf10f9fdf447f170 |
| physical_height_jets | 7f9b2a4dee488f66096f14b5e39224973a527e95f40023dc78c50ac0e441c9cb |
| closed-metric-trial | fe2622bd01ed7e75a6eb051aaa1a71ad8a4765c4bf3a4486a557c7a95d20f1f2 |
| shoulder | c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83 |
| cap | 3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c |

整个七步重建以及两最终场来自真实运算，所有原绑定检查均通过。原NumPy/BLAS自动路径也独立返回同fe26。强制`OPENBLAS_CORETYPE=Haswell`会改变某些小矩阵解、奇异值和角方向字，故该强制项没有进入新工作流；便携标量pow/exp并不声称统一全部BLAS实现。工作流保存实际Python/NumPy/BLAS/CPU信息，并继续要求所有原哈希；不同平台若不复现，仍会明确失败，不给其结果套用旧证明。

旧容器尝试46935097861在git所有权和host/container临时路径差异处中断，不能用作数值返回。新工作流恢复原Ubuntu主机和setup-python，安装固定依赖与上述标量运行时；原trial/pair检查点布局不变。源码修改涉及`.github/workflows/held10-980f70e5-single-chart-mesh.yml`，采用根README第13条授权的本库Actions。

## 2026-12-02 19:10 UTC 本地完整网格生成

五个同材料标记PLY、全区间时间检查及独立读回均实际返回；每个网格小于5MB。16/32/64时间细化的六项误差逐级接近四倍下降。这是已定义同一连续族的时间离散验证，不能代替固定g*全空间细化。生成数据不入仓，以下为真实输出标识：

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| README.md | 5907 | 0acacbb8bd4a9c06da502adf791853730fbdedb2206fd7d987fd33a2f9be3bd0 |
| equator-time.json | 1128 | 9112c74ce34eba575a51d58e43d1d9b80bd74ad8b342701846f37dd2ea72a08c |
| mesh-readback.json | 1733 | 6d8e9a2c5859323ba6e22abeca2b3ebe11613ee69249582efb18fdfc7ac9bd25 |
| mesh.json | 5987 | b29207d910af16c3d29fe57f882449aa909f79f4b69b8deebc21680e2ebdc9bf |
| t-0-of-4.ply | 2361309 | 8b3fa14e62a6c5cda1855340adabac1c20aca174d8baeaf91106fa5183d87f6f |
| t-1-of-4.ply | 2364146 | 993fad8216acf24daebb1d29b471ac2c3b31340af3f6da4fe1424bf42b863ef3 |
| t-2-of-4.ply | 2364119 | 53fa2666043e73c81a6490dfcf656a415bd4afc737f1c74a1c66308f17d5a3f1 |
| t-3-of-4.ply | 2364167 | a11d68c621693094cbb31583748539be4f351cab3f1352113cb48a4201786c36 |
| t-4-of-4.ply | 2364495 | e7aaaebf844b0e1a609c91981e979960c12628d9f49967236058c87f29043c18 |
| time.json | 3614 | de09d870a2cfd9c498ef6c80f57fa9f959cb2dc6df25a6b402467af6dfbcc19f |
