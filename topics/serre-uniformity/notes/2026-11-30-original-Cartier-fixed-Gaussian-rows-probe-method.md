# 原 Cartier 判据的 Frobenius 固定 Gaussian 行：新有限探针

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126。**方法与运行输入；尚无计算结论。**

## 本次问题及原来源

本次只检查 [R1478](../results/R1478-original-Cartier-criterion-cubic-frame-and-two-Frobenius-fixed-Gaussian-rows.md) (1)、(2) 的无穷行和 (8) 的指定固定权必要行。目的在于寻找可纸面解释的少量标量不相容关系；不重跑旧 R1425/R1447 的全 Cartier/Frobenius 窗或已有 p=59,71,83 检查。

取 p=6k−1≡−1 mod12，a=2k，N=k−1，n=a−1，Q=₂F₁(−N,N+a+1;a+1;z)，Q(0)=1。原 Q_old 为 monic，q(X)=Q_old(1−X) 的首项为 −1，所以
A₁=−1/[X^N]₂F₁(−N,−N;a+1;X)，绝不把常数 A₁ 任设为一。

令 R₀=[(1−z)^−a Q^−3]_<k，U₀=QR₀，U_ρ=z^kQ，U_σ=z^(k+1)Q，
M_j=[(1−z)^−a U_j]_≤a。原 U 唯一写成 U₀+ρU_ρ+σU_σ。未知数按 (ρ,σ,Λ) 排列，保原 Λ≠0 的要求。

第一行是原 (1) 的 −A₁² 非齐次常数；第二行是原额外 B=0 点，准确为
ρ(M_ρ)_a+σ(M_σ)_a+ΛV_p=−(M₀)_a。
D 由 R1478 (3) 的完整下三角递推唯一确定，V_p=D_(2N)，不预设它非零。

## 固定权行和离散求积

置 Z=z^a modQ，B=(1−z)^a modQ。两者在全部真正 Q 根的值都在 Fp；脚本还在这个有限窗逐个核 Z^p=Z、B^p=B。以原 R1478 的权
G(F)=Σ Q(α)=0 λ_α F(α)，每一个在 Q 根无极的 F 都可准确由
G(F)=∫₀¹ z^a rem_Q(F) dz
计算，因为余项次数 <N。分母 z、1−z 在原根集均为单位；脚本使用扩展 Euclid，未换为泛点或删 Frobenius 相位。

对于以下每个指定 T，加入
G(T M_ρ/z^(2a+1))ρ+G(T M_σ/z^(2a+1))σ
−G(T(1−z)^(a−1)D)Λ=−G(T M₀/z^(2a+1))：

1. 1，Z，B；
2. Z²，ZB，B²；
3. Z³，Z²B，ZB²，B³；
4. Z^−1，B^−1，Z/B，B/Z。

按此顺序逐前缀记录系数秩和增广秩。若不相容，实际行消元同时记录一个原行的组合，其系数和为 (0,0,0,1)；它是本有限素数的精确矛盾见证。如果相容且秩三，则保唯一 (ρ,σ,Λ) 及 Λ 是否非零。零、非零、退化和失败都如实记录。另独列 R1478 (9–10) 的两原行加常数/无穷行的秩，分辨新固定行是否提供额外信息。

## 输入、执行与保存边界

脚本：scripts/original_cartier_fixed_rows_probe.py；SHA-256：b790eb7b480952b89e640b9f9f5821ea0d801f6062740c621df298299834d7b4。

参数：--primes 107,131,167,191,227,263,347,479,743,1019。

仅在公开本仓库 GitHub Actions 的 Serre current exact research 工作流运行；标准 CPython 精确 Fp 多项式算术。脚本在 GITHUB_ACTIONS 不为 true 时拒绝数学执行。workflow 有完整脚本哈希和两 README 内容哈希锁；wrapper 上限 600 秒只是单次 runner 的资源控制，研究工作继续。run/job/source commit、实际结果和输出哈希在完成后另记。

所有矩阵只写 runner 日志，不上传 artifact、不写 Release、不保存可重算数组。仓库只保存脚本、方法、输入、run pins、hash 与后续纸证所需的小见证。有限探针无论结果如何，都不推出一般 p 的 Cartier 无解、原 e/K₄ 非同时零，或 Serre 完成标准。
