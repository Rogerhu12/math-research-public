# R9011 的三个真实候选网格

对应完整物理系数253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630，固定g两网谱误差约.0032466844，尚未达1ppm。解析场自己的全时几何见R9011；STL是该连续场的有限三角采样，不把多面网格称为C²或转移其reach。

各相同用7632个材料点、15264个三角；边均双向配对、Euler数0、体积正，ASCII保13位小数以保留极小标记。三个相位h=0,π/6,π/3，读回逐点坐标差≤5.01e−14。

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| r9011-fixed04-phase-0.stl | 3682619 | 0cae0f3787e0b4e22685005e721ef9c8f4b5ba98ec29ff76d36c9469b99dccdf |
| r9011-fixed04-phase-1.stl | 3684270 | f50ab6c09b68dca3d45bd78622172835194cf38ac1b6558ff0528ba380e8aed2 |
| r9011-fixed04-phase-2.stl | 3685120 | 729d36e597c55bdd706eacc04f924f0630b952fe31ec065080042729ef6da572 |

每份都小于5MB，三文件已在会话作为候选附件交付。材料见证三元组的端态变化浮点值 .06910648498247218；两识别中心的端弦变化3.4217362276933727e−9。严格下界由连续场证明给出，网格读回不取代它。

生产源 forced_field_mesh.py SHA-256 6a9f7a8a37ae361a4eb78ef0fdfe18d8a6a959fccf81b45fe32ae8fe1d762c7c。在已重生四步系数的工作目录外，令S为本会话resonant-torus源目录、W为含window_fixed_fit.py/reference_audit.py的目录，运行：

```sh
OPENBLAS_NUM_THREADS=1 python "$S/forced_field_mesh.py" "$S" "$W" "$W/window-fixed01-4.npz" r9011-meshes
```

大数组、STL及可再生收据不进入Git；保留小生产源、参数和标量身份。


## 真积分点位更正（2026-12-02 11:30 UTC）

旧GL64位置原函数与所用解析切线不一致；连续法管本来使用真积分。保持相同2533系数、相位、网格拓扑和标记定义，采用每1/32片GL32重新生成并读回三帧，附件已替换。每帧仍7632顶点/15264三角、13位ASCII、边配对/χ=0/正体积，读回点差≤4.999e−14；两端材料 .06910648498247207，标记弦3.4217362277e−9。下表取代上文旧点位文件身份，历史旧哈希仅保留溯源：

| 相位 | 字节 | 新SHA-256 |
|---|---:|---|
| 0 | 3681582 | a3dcf9645a4358abb649d93ab2fd0a6858a10a765aa02ba2fb639a96c7f21fa0 |
| π/6 | 3683353 | 4ab65aa0609c1e698e73da8bbad65ea1249a8916005ea0a0a03f0ffbb104ffe4 |
| π/3 | 3684239 | 9a211a9a044349d9b34895cd48fcd470f7358a25c19c2899c327372acc1b33e0 |

新manifest SHA91fadfe87806872ec6c4e098fa623e5e48fc9c85b5ec2396fed031e837c26ca1；入口forced_field_mesh_true.py，依赖meridian_piecewise_evaluator.py，两源的完整SHA见同期积分纠偏稿。它们调用原生成器；其历史误差字段已显式更名为historical_GL64_fixed_metric_sample_error，不能当作新求积误差。只保存源码/身份进仓库，STL不入Git。
