# R133 补篇：actual 完整 97 列径向相减 signed affine 与两帽域误差

在原帽图上，32 组共 7908 个 scalar quarters、4 个既有 pilot、128 个实际物理测试模和全 97 个输入给出有号径向相减后的 affine 结果。已知参数模型的范数小于 3.844326×10⁻¹³。把未知修正、非线性体项、左缺陷和外端误差加回后，原表两列完整 affine97 上界均小于 1.617207×10⁻⁷。归一依据、原始两个物理均值，以及外端高度和盘的假设继续适用。 [Independent theorem](R133-supplement-exact-radial-subtraction-and-complete-known-cap-affine-moments.md)

唯一 SC3 运行在 256-bit Arb 下通过全部 20 门，12 个工步完成。事件头为 `555d311ba50ab79bce0dade4f168053d0d7bc0e9`。已知 signed cancellation 的费与完整原误差在科学 JSON 中分别列出。低迹门、core 自映射、两端 BVP 逆及全局曲面仍待证明。 [Run 43754452928/1, job 132935365422](https://github.com/Rogerhu12/math-research-public/actions/runs/43754452928)

| Full recorded object | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| [actual-scientific-conclusion.json](https://github.com/Rogerhu12/math-research-public/blob/726a4327ba1effbfef28c23755f034b5aaea5f46/topics/visible-flex-exact-nearby/notes/signed_cap_affine_functional_ci/run-43754452928-1/actual-scientific-conclusion.json) | a05d881b0b160299d39cb522ee88304a45b20af0 | 23672 | f0838341d4f661714328da407c9a45f7ef137c43e8ab1ca7f4adfc2b12e7893c |
| [execution.json](https://github.com/Rogerhu12/math-research-public/blob/b464d74c21a7e0be9d5e4ba27fdd7f59e152f4ab/topics/visible-flex-exact-nearby/notes/signed_cap_affine_functional_ci/run-43754452928-1/execution.json) | 34050b25b7197fb27d886b40c8f3366726e34f08 | 43738 | 9ce9955fade952563c6d2dc2ca7650b43a3752d3b10e9051a798ffd73fe2c5e9 |
| [actual-result.md](https://github.com/Rogerhu12/math-research-public/blob/726a4327ba1effbfef28c23755f034b5aaea5f46/topics/visible-flex-exact-nearby/notes/signed_cap_affine_functional_ci/run-43754452928-1/actual-result.md) | 625a4cbfb1f00f6b41f511556bb9b2c6815a1618 | 8796 | aded5e9a2c65a9033f379ec7ed315091df0d0be4f27819949124c84037ecbde3 |

The full 24004-byte execution account at the fixed revision preserves the gate tables, directed balls, original inputs and remaining obligations. Its Git blob is `09a8cf5fdb69d07b4592601b7389e8b053df830b` and SHA-256 is `3302361eb50e9345be6fce4f1374b4e304b4b4a1741d756281e92b113d7c0ae6`. [Full original account](https://github.com/Rogerhu12/math-research-public/blob/726a4327ba1effbfef28c23755f034b5aaea5f46/topics/visible-flex-exact-nearby/results/R133-supplement-actual-complete97-signed-radial-cap-affine.md)
