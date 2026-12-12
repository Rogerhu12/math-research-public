# noJ-primal 多请求 current576：逐请求适配器与 R273 子求解接口

类型：源码实现及接口约定；本文件没有报告新科学计算或 native 接受。

作者：`exact_refinement`。日期：2026-11-15 UTC。

## 1. 已完成的源码范围

本次新建两个独立文件，将已冻结的多请求 current576 适配器与 R273 子求解，接到新的 noJ-primal live client。旧 live 四源、第 61 轮、第 73 轮单请求源码以及 R273 因子和整数核均不改。

文件|字节数|SHA256
-|-:|-
`exact_20261114_noj_primal_live_current576_damped_system.py`|33,197|`e30e53e635f84ae4762ef045e6510c20d63524efd604ba617cec3a849bdfb3d3`
`exact_20261114_noj_primal_live_current576_damped_chain_qr.py`|22,328|`c3284d556e76f389d084bc612579c485697f15aeb4c5b7a5caa49567a9920909`

直接源基线分别为：

- `exact_20261114_live_current576_damped_system.py`，`9346c0a7e7c7f562d20b02126b82c8819c687a7575aea38258e9796cabb8db4a`。
- `exact_20261114_live_current576_damped_chain_qr.py`，`ee174e8283f3b5454a8b3dbe751dbd4f41f4f0dba1bd9d240b627bd2748f889f`。

新的 flow 身份核函数逐字复用第 73 轮单请求 adapter `48297483617c56179fdd4d6b80e9aeeb1151bf89c90fd816ca41d2e3ccc0bcb3` 的 `primal_flow_identity`。完整差异和两个源码静态回执与本接口同批保存。

科学执行仍限定 `GITHUB_ACTIONS=true` 和本公开仓库。这里只执行了标准库源码读取、SHA、AST 和完整差异检查，没有导入两程序，没有构造系统、调用 RHS/J/ODE、执行 QR、范数、作用或有理残差计算。源码静态回执不是新科学通过条件。

## 2. 配套 client 与启动初猜

[Original interface specification, lines 26–39](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-noJ-primal-live-current576-adapter-and-QR-interface.md?plain=1#L26-L39).

## 3. 每个请求和每个迭代的真实绑定

[Original interface specification, lines 41–69](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-noJ-primal-live-current576-adapter-and-QR-interface.md?plain=1#L41-L69).

## 4. 新 flow 与原 evaluate 的明确范围

本次固定 flow 源：`geometry_20261114_noj_matched_variational_engine.mjs`，SHA `f9b292c4c3f80d1d7b3030ea0350416746795377833661af8d3095e349a73ad9`。原依赖固定为：

- `product_jacobian`：`205b28dbde3b43392ef8ad0a915e9f4265264f4663b5bc2a0ea34421516cfd25`；
- `local_cusp_grid`：`b12f3626413262daf1eef6be87bf7ad27813295bd2b84e166dcb9ed6c612736f`。

`primal_flow_implementation` 保原 noJ 226 维 primal 路径、224 维 shape 切向反馈、已捕获 root 的 feed-only 局部导数，以及只替换 `flowStateWithJacobian` 的范围。原 root/rhs/rk4 引用不变。adapter 逐字核 flow 源及依赖标识，读取该 snapshot 本地复制的完整安装 JSON，核其 schema `noj-primal-live-current576-live-flow-installation-v1`、launcher/hook 源、576 stages、implementation 全字典和安装未调用科学函数的范围。

这不等于旧 with-J flow 源未改。context 与输出显式保留：

```
original_evaluate_and_flow_source_not_instrumented = false
original_evaluate_source_not_instrumented = true
same_original_noJ_primal_contract = true
flowStateWithJacobian_is_a_new_identified_implementation = true
exact_DF_of_IEEE_map_not_claimed = true
```

原 core 唯一 correction 调用替换的源往返，与新 flow 安装是分别记录的两件事。原十 noJ 试步和原 evaluate 正文仍在父进程；最终灵敏度入口没有换成已保存矩阵，但其所调用的 with-J flow 是本次新实现。

新矩阵身份同时包含全部有限 J、原 r/base/边界/σ/H、本次 request、原数值源/配置/参数、cells/graphs/gains，以及完整 `primal_flow_implementation`。新 scope 为 `noj-primal-live-fresh-current-native576-finite-binary64-complete-J-r-sigma-chain`。不同 source/request 的哈希不能冒同一个原矩阵。

## 5. R273 数学、精确读回和验收

仍使用 [R273](../results/R273-complete-native-damped-square-root-chain.md) 的完整阻尼平方根块链，且实际导入的因子源与整数核不变：

源|SHA256
-|-
`exact_20261114_native_damped_chain_qr.py`|`9b951f9525966d243c602b304dc77d48c554afa2cc003eb65665f46f8db0ad33`
`exact_20261114_native_allrows_dyadic_residual.py`|`0bc8f9782077bbae2fd4f10c4f085c00356caf5005d331b18fc4f4d949da378f`
`geometry_20261114_native_captured_band_correction.py`|`b39e9dd9068970436467ce026d38b8e12e65722376a75a49cad4bb1ab1ec8390`

每个 577 节点的 η 惩罚恰一次，完整 cut/576 stage/far 行、Householder 两次局部 QR、全部纯常数余量和全方向回代保持。`MODEL_SCOPE` 仍为 `R273-original-sigma-complete-chain-with-explicit-eta-and-sigma-column-coordinates`。η 是显式算法参数，不改变原方程或最终容差。

每次子求解保存当前未缩放有限 J/r/δ 的全部 129248 行精确整数账，再精确除原 σ。报告包括 base 与 direction 的完整最大值、578 块最大值、最坏见证原词。该精确账不包含 η 惩罚行，也不自动证明原数学 flow 的精确导数。形成时的 binary64 加权模型、原有限数组精确读回以及原非线性 noJ 验收仍是不同对象。

不以模型 L2 下降、梯度、精确线性缺陷或来源于它们的阈值阻止原试步。子程序只返回完整 577×224 δ；父仍执行原十试步、完整 guard、原 ∞ norm 比较、原收敛条件、final J 与 fresh audit。当前子程序 `native_accepted=false` 永远不代替父的真实结果。

本次没有复制单请求第 73 轮的首点 ULP 诊断到每个 live 请求；这不改变 R273 或其既有完整残差读回。将来对别的请求加该诊断须明确它属于哪个实际状态，不能把单次固定行解释成所有请求的瓶颈。

## 6. 子求解 CLI 与输出

[Original interface specification, lines 112–139](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-noJ-primal-live-current576-adapter-and-QR-interface.md?plain=1#L112-L139).

## 7. 存储与验证范围

[Original interface specification, lines 141–146](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-noJ-primal-live-current576-adapter-and-QR-interface.md?plain=1#L141-L146).

