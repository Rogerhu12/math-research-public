# 真实平领的角向 Killing 通量为负，未排除新的正极尾

**启发式／数值证据。** [47323136749](https://github.com/Rogerhu12/math-research-public/actions/runs/47323136749)在同一份已恢复的 native ruler 上读取新的整体边界量。32768 和 65536 个原生角的中心通量分别为 $-.791602129573442$、$-.791602129573433$；在整个已采硬圈凸包中选择最有利的中心后，最大值仍约 $-.79143026841466$。这满足新整体必要条件的符号方向，没有排除该肩口的全部正曲率极帽。

这里既没有重发展肩口，也没有计算任何旧接收芯或径钟。先前端点支持冲突仍只适用于原两芯；[新的球半径和切口](2026-12-04-47321413886-a-new-sphere-radius-and-cut-clear-both-physical-support-directions.md)仍可继续。

## 检查的整体命题

[角向 Killing 边界定理](../results/R938-the-angular-killing-field-on-a-registered-rim-obstructs-every-convex-positive-polar-finish.md)仅以实际硬圈为输入。若它可以接成同一旋转度量的一张凸正极盘，则以 $e=X_u/P,T=X_s,N=e\times T$ 定义
$$
 \Omega=\tfrac12(e\times e_u+T\times T_u+N\times N_u),
$$
对硬圈凸包中的所有 $O$ 必有
$$
 {\cal H}(O)=\oint(X-O)\cdot(\Omega\times d\Omega)\le0.
$$
已证明的条件适用于真实等距盘；本次数值供体仍须单独控制到真实肩的误差。负读数只是没有触发排除，不是极盘存在性的证明。

## 同一完整有限函数的两种计算

恢复 47320465846 的 16384 native state 和原始三角函数约定。此次两个更密角网都求值同一个有限函数，没有以更密角网重新积分短肩。原生 $\theta$ 的材料密度为 $u_\theta>0$。先对 ruling 的每个原函数因子逐项求导，计算实际 $X_\theta,X_{\theta\theta}$ 和单位法向 $N,N_\theta$，再令
$$
 e=X_\theta/|X_\theta|,\qquad T=N\times e,\qquad
 \Omega=\frac{e\times e_\theta+T\times T_\theta+N\times N_\theta}{2u_\theta}.
$$
第二列 $T$ 是实际正交单位架；有限供体若尚有非零 Gram 缺陷，不把它自动认作某个严格旋转度量的实际 $X_s$。

同时读一张辅助场，将 $\Omega\cdot N$ 替换为原旋转连接的 $-v$，保切向分量，以检查有限角连接误差的影响。它不是另一个完成曲面。

| 量 | 32768 角 | 65536 角 |
|---|---:|---:|
| 原点通量 | −.814812743326048 | −.814812743326038 |
| 固定材料平均中心的通量 | −.791602129573442 | −.791602129573433 |
| 全采样硬圈中心最大通量 | −.791430268414669 | −.791430268414660 |
| 强制原法向连接后的中心通量 | −.791607504340773 | −.791607504340766 |
| $u_\theta$ 最小值 | .359993903811918 | .359993903811918 |
| 相对角切向长度误差最大 | 2.287e−8 | 2.372e−8 |
| $|\Omega\cdot N+v|$ 最大 | 2.035e−5 | 2.035e−5 |
| 边界 Killing 反对称式残差 | 1.128e−4 | 1.129e−4 |
| $\Omega_\theta$ 范数最大 | 169.34958 | 169.34958 |

材料平均中心约为 $(0,0,.2464119522642)$。通量对中心仿射，其向量系数为
$$
 \oint\Omega\times d\Omega
 \approx(-1.57\times10^{-14},-6.58\times10^{-14},-.0941943503119).
$$
最有利中心在肩口长轴端。两角网的通量差约 $10^{-14}$ 不是原真肩的误差上界。细网 $\Omega$ 的最后四分之一谱幅和约 $3.12\times10^{-10}$，只说明此有限函数的角求积已经解析了高频；不取代原始 PDE 误差预算。

## 三个真正有限相位的 Cayley 形式

对每个给定材料相移 $h$，用同一实际边圈和正交单位架形成
$$
 R=E(u+h)E(u)^\top,\quad
 [q]_\times=(R-I)(R+I)^{-1},\quad
 \omega_h=2q,\quad B_h=\tfrac12(X(u+h)+X(u)).
$$
相移的插值用完整非均匀材料标签上的周期三次函数，并恢复正交单位架。读取 $\oint(B_h-O)\cdot(\omega_h\times d\omega_h)$，再除以 $h^2$。它在 $h\to0$ 时接近前述无穷小量；本次三个相位均有正确的负符号。

| $h$ | 32768 角，通量除 $h^2$ | 65536 角，通量除 $h^2$ |
|---:|---:|---:|
| .009 | −.8202815234 | −.8202815221 |
| .003 | −.7974817523 | −.7974817489 |
| .001 | −.7924098784 | −.7924098753 |

矩阵正交缺陷和 Cayley 反对称缺陷均在 $2\times10^{-15}$ 内。实际图仍有有限度量残差，故这些数值不能直接充当精确等距双图的严格不等式。另一条不需小相位的完整两 jet Maurer–Cartan 边界式随后由 exact 代理读取，它是不同的检验，不重跑本文三个相位或无穷小计算。

## 复现身份和输出

- Run 47323136749，job 145007432634，trigger 9633f27aadc9ea4ca9c0988ee66877cb9ebe0013。
- 入口 scripts/r938_read_the_angular_killing_flux_of_the_complete_native_ruled_rim.py，blob 95666a908f8d3565a417c5be1d84a5947f8f5bd5；配置 computations/hard-rim-angular-killing-flux-20261204.json，blob 12c32b14cda4fe1519be5cbb0b7898ed412a4de4；工作流 .github/workflows/visible-r938-hard-rim-angular-killing-flux-20261204.yml，blob 5951b46b77a6fc25c46c9af5b763cfff84d2a3a3。
- 入口 SHA-256 3d43f6dfc6139e0afe039dfa71fab17ff16dec5bbce6120953db5faf077ffa1b；配置 SHA-256 95cdf750dbec58553155a887d9138b627278c690663a1ea590f336eb0eb73abd。
- 输出归档 15836450208，13,183,238 B，SHA-256 317624525b5a05f0306af1c551d6cc1a3b5d4c58f737ab431ae9ed01e1f190c5。
- hard-rim-killing-flux-fields-32768.npz，4,452,999 B，SHA-256 e893620e937a6a74926c4f6505e9ef46516ff5e839a139ee6e02383342ce56b0。
- hard-rim-killing-flux-fields-65536.npz，8,729,544 B，SHA-256 273883ff0465d7686ebd2c532dbc1d83b47e03fe7706c21586ca99d53854cdce。每个文件存同一 $X,e,T,N,u,u_\theta,P,v,\Omega$ 及辅助连接场，供新检验直接恢复。
- Summary 9,203 B，SHA-256 335e6c86a634faa69c3b0138e67ad615da6d194b54bf33d9bc940f9fd2e6b7c5。
- 科学 861,026,401 ns；外计 1,322,743,517 ns 包含前者。零旧肩发展、旧芯支持表、旧径钟及旧 Gauss 拟合。所有大数组仅在运行工件中。
