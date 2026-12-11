# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：def614fb1bbf01f744e1d4ad62ed105ad0888ac1。

## 近期已证明

- **R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent**（已证明）：[完整证明](results/R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md)。对每个基本非裂型且剩余半单化为 1⊕χ_p 的精确 level 2p² 新形式，无须 Wieferich 排除或 Hecke 系统唯一性，证明实际 S₃ 标准 Mordell–Weil 重数由三次预解域的单位秩及两个普通 p 类群秩控制。复三次域在 2 仅一素且 p 不除其判别式和类数时，重数至多一。

- **R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md)。B2 的真正 p 线按 3 的全幂分块后，每块的原始三下降类均非零。所有非整 J，以及 H>6p log((p+1)/3^v₃(p+1))+O(p) 的整 J，都使每块无限阶。3∥p+1 时，其中至少一条指定有理 Mordell 曲线具有由原轨道构成的无限阶点，覆盖 p≡11 mod12 的相应部分。

- **R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers**（已证明）：[完整证明](results/R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md)。在 B2 且 p≡5 mod12 时，真正 p 线半轨道在固定 j=0 曲线上给出无限阶点，下降为同一个指定 Mordell 曲线 y²=x³+p³J⁴ 的有理无限阶点。其二下降、三下降同时满足文内精确方程，并把 B2 二进深度进一步收紧为 v₂J≥15、u/24≡±1 mod256。

- **R2119-a-generic-supersingular-local-point-with-both-legendre-parameters-pth-powers**（已证明）：[完整证明](results/R2119-a-generic-supersingular-local-point-with-both-legendre-parameters-pth-powers.md)。精确有限域计算在 p=937、j≡882 处给出超奇且非 0、1728 的完整六点轨道，同时满足有限对数为零。由 Teichmüller 提升构造真正的 Q_p 局部点，其两个 Legendre 参数均为未分歧二次域中的 p 次幂，局部 p 像仍在非分裂正规化子。

- **R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch**（已证明）：[完整证明](results/R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)。在所有变化的实际二分点域上，Legendre 两参数同时为 p 次幂时有 log⁺|J|≪(1+H/p)log p。原分母除 O(H/p+1) 的质量外都在二分点域无歧、与 Cartan 同号且深度为 2p 倍数的素数上，故这些素数承载 (1−O(log p/p))H，并排除大 p 的整 j 零 Kummer 支。

- **R2119-the-full-ternary-marking-fixes-the-trace-kummer-class**（已证明）：[完整证明](results/R2119-the-full-ternary-marking-fixes-the-trace-kummer-class.md)。实际 B1 半迹在 C_dp 的完整二下降类恰为 (d,λ)。Hesse 的 V₄ 标记逐个交换两个平方类，故设想的非平凡 Rédei 分解只能是平凡分解。给出该固定类仅凭已有局部条件就处处可解的完整证明。

- **R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic**（已证明）：[完整证明](results/R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic.md)。对实际 B1 且 p≡5 mod12，从定向 level-six 曲线的 T_p=0 和真正的半个 p 线轨道，构造 C_{dp}(Q) 上第一二下降类恰为 d 的点，因而指定四次方程有有理点。保留同一个原 d 和完整 Galois 下降。

- **R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four**（已证明）：[完整证明](results/R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four.md)。完整处理 p≡1 mod4、p 在 F 裂时所有基本 CM 域的 KF 范数，含高斯例外。三处由 Legendre 深度恰三及奇次下降消去，二处用互反律，另证明高斯中心值平方类为 −p。

## 当前缺口和工作文件

秩上界给出了真正的 Chabauty 维数余量，但尚须对所有变化域处理 p 类群和各剩余圆盘。实际点与 CM 点的比较不能仅凭秩一直接判为相等。

继续补齐从原 Legendre 非零类到指定基本 Eisenstein 型的桥梁，并把秩一条件转化为原曲线真实极点处的定量限制。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
