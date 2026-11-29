# 从G=.012实际4904节点返回场修复局部残差

输入唯一绑定run46283203558/job141410022791的真实未接受完整末态。原raw SHA为8dfbe697b0efe01112aa8fb0dec80abebb70b61abd389119af34fb0442cae0af，原run SHA为6ab43e42af353073a3e6f90c5f8b0c164351102bad717976e004157d27d70f8a。该场4903格最大RMS3.5243327841818696e−7，未过2e−7。完整物理a与p见[原回执](2026-11-29-f9f458c8-numeric-slow36-g012-4904-return.json)。

## 不改变原物理问题的初猜修复

先原样回读全部24p、23pscale、73×4904场，逐位核模型pscale与原全24物理a。诊断全部坏区、原最大格的六个主要状态残差及ulp/h，重算原全部4903格与97BC。原步失败的19次J/QR不再重建用于诊断。

每一坏区先只取其原节点子集，保所有原profile knots和两端原场；每个粗化候选仍用原完整73维ODE和SciPy五点定义逐格评估。若仍超原tol，才在受控局部区间分别从两个原端点积分原73维非线性ODE，使用DOP853；在同一对真实积分曲线上试quintic与原flat-turn两种C²权重。两端原值逐位保留，区外原x/y不动，拼接网格严格递增。此过程只造热启动，不被称为原BVP接受。

改动场和原场都再付全网格原五点RMS、全部97BC。先完整落盘并上传3日artifact，再各自用原1168角independent.audit重建C²物理场、测metric/曲率/域等。只有确实改场、两份审计可读、97BC逐项完全相同、完整新RMS严格小于原存档及同函数重评值，才进入原完整Newton；初猜metric无需已达最终门，但最终原solver_success/2e−7/物理BC2e−9/metric1e−6均照旧。

物理审计对象与原portable_prefix_continue完全相同：x是chart给出的真实s，y仍是求解器尺度；flow.c2_interpolant及audit内部显式乘q。预先再乘q会错缩，这里没有该操作。所有原24控制均继续参与Newton，6000节点预算不变。

## 状态与源码

本条是已审可执行输入和原实际返回的记录，未宣称该修复已运行或通过。工作流先repair再native，只在真实全场改善后开放第二步；保两份完整场、原源SHA及原run/raw/physical，审计中断也不会丢失前一步场。独立G=.001和S58/q20当前任务不受影响。

- scripts/resume_f9f458c8_slow36_local_residual.py：23997b2f08125a018403d2d3dc220d6fdf1b789c。
- .github/workflows/held10-slow36-repair-4904.yml：5d6ece8b784def77f10b12af3a830db8047dcf4e。
