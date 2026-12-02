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
