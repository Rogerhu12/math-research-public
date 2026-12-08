# 三十步真实父的样条端点序列化修复

**类型：实现修复及数值记录；不主张新等距步。**

原30步父由47951337682完整保存，四个新步见[原记录](2026-12-08-four-actual-finite-focal-steps-retain-the-complete-thirty-step-sphere.md)。随后47963523611/J147131613432恢复了该工件，但在新模型构建中、任何新锥以前，HardLockedRadialDensity的精确clamp检查拒绝输入。42.582413119秒返回错误 `The spline interval does not match the declared hard boundaries`。失败工件16124623087，1280B，SHA256 `e0dcc4efd5fea5452bc134d546e93072e0c788b5864d962d97a3e6c8c1513131`。

原snapshot分别用 `eta1=reference_eta1+alpha` 和 `eta0+(reference_knots-eta0)*(1+alpha/L0)` 保存同一个数学端点。这两个二进制浮点表达式不保证逐位相同；原读取器要求逐位相同。修复读取器只在最大端点差不超过 `4*eps*max(1,abs(eta0),abs(eta1))` 时，把四重端点赋成声明的同一个浮点值，否则继续拒绝，并输出实际改动。后续写出器也用赋值保存同一个端点。这不是改变任何硬形参数、共同度量目标或物理验收门；恢复后原完整父度量重建门和全几何/硬片门继续检查。实际舍入幅度将在新的native日志记录，不能在运行前虚构。

读取源[脚本](../scripts/r940_read_a_released_radial_snapshot_with_exact_clamped_endpoints.py)，commit4525eb62348d54cc39e788783280227ce44ef365，blob02640c79d3243232d4fda0e2658fbb3fd13652a3。
写出源[脚本](../scripts/r940_store_the_true_released_modulus_with_exact_clamped_spline_endpoints.py)，commit85307689d35ce0d6293d8d3bcdce57da1dc02df7，blobf8b4d6d47191723a6d8a240cec49fedeaf2b3bd6。
原驱动3f2d14466cce71319fc9300bdc218012d19d21c1与导出基8b06778f4524967bc3b20417bb37408f339ba398不改；仅上述依赖更新。新触发e3a99da5ad808d6ec20ff76768d44cb3ecdea7e7，配置blob52b205cb92d398d0f82285bf6af049da2d8cb0b0，原30步不重做。
