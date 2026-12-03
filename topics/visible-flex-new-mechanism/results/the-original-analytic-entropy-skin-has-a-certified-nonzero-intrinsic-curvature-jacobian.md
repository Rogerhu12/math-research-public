# 原始解析熵皮的一个严格非零内在雅可比，及保留开片的圆作用路线排除

**状态：已证明。** 结论针对原来已经证明为连通解析环面的那一个全站点熵零面，使用原始有限中心及更正后的平方半径；没有换成局部截断 Gibbs 模型。实际有向计算为 [run47051433264](https://github.com/Rogerhu12/math-research-public/actions/runs/47051433264)，job144064060040。

## 对象与结论

令 $c_j$ 是已保存的852个中心，$q_j$ 是更正后的平方半径，均按保存的 binary64 数解释为精确二进有理数。定义

$$
d_j=\frac{|c_j|^2}{2}-q_j,\qquad \tau=\frac1{100000000},\qquad
L(a)=\tau\log\sum_{j=1}^{852}\exp\frac{c_j\cdot a-d_j}{\tau},
$$

$$
S(x)=\max_a\left(-|x|^2+2x\cdot a-\frac{|a|^2}{2}-L(a)\right),\qquad
\Sigma=\{S=0\},\qquad g=\left.\langle\ ,\ \rangle\right|_{T\Sigma}.
$$

这里 $d_j$ 由精确中心、平方半径重新作有理运算，不能把一次浮点点积的舍入结果当作它的定义。原 [解析熵皮定理](an-entropic-analytic-skin-with-an-exact-genuine-ribbon-replacement.md) 与 [首次真实熵接入的解析初载体](the-first-entropic-graft-is-a-closed-C2-carrier-of-the-macroscopic-genuine-ribbon.md) 已经证明这个**整个**零面正则、紧致、连通且为解析环面；所用原始中心、修正权态与本次输入逐字节相同。特别地，本次认证的真实零点属于该连通解析分支，不只是某个可能无关的零层分支。

令 $K$ 为 $g$ 的 Gaussian 曲率，$J=|\nabla_gK|_g^2$，并令

$$\Omega=dK\wedge dJ.$$

**定理。** 在由原 disk4／原网格节点5016给出两个固定 Cartesian 坐标的唯一已认证真实图点 $p\in\Sigma$，若 $(x_i,x_j)$ 按程序保存的有序图坐标取向，则

$$-15916<\Omega_p(\partial_{x_i},\partial_{x_j})<-15915.$$

因此 $\Omega$ 不恒为零。每个非空开集 $U\subset\Sigma$ 都含有 $\Omega\ne0$ 的点。任何另一闭曲面，只要在某个非空开片上与 $(U,g)$ 局部等距，就不可能具有自由的内在等距 $S^1$ 作用。特别地，保留任何原始解析熵皮开片、仅修改肩或其余补域的自由圆流静态载体路线被排除。

这里没有排除真正改变空间像的一般连续等距形变，也没有排除把全部原始外皮重做为另一个度量。它是路线排除结果，不符合题 README 的完成标准。

## 同一解析函数的二、三、四阶导数

写 $\pi_j=\exp((c_j\cdot a-d_j-L(a))/\tau)$，$\mu=\sum_j\pi_jc_j$，$v_j=c_j-\mu$，$C=\sum_j\pi_jv_jv_j^T$。唯一最优点满足

$$a+\mu(a)=2x,\qquad A=(I+C/\tau)^{-1}.$$

因此

$$\nabla S=2(a-x),\qquad D^2S=4A-2I.$$

对向量 $u_r$ 记 $b_r=Au_r$，以及

$$
U_{rs}=\sum_j\pi_jv_j(v_j\cdot b_r)(v_j\cdot b_s).
$$

以中心随机变量 $v$ 的累积量记号，有

$$
D^3S(u_1,u_2,u_3)
=-\frac8{\tau^2}\,\operatorname{Cum}_3(v\cdot b_1,v\cdot b_2,v\cdot b_3),
$$

$$
D^4S(u_1,u_2,u_3,u_4)
=\frac{16}{\tau^4}\sum_{(rs)(tu)}U_{rs}^{T}A U_{tu}
-\frac{16}{\tau^3}\operatorname{Cum}_4(v\cdot b_1,v\cdot b_2,v\cdot b_3,v\cdot b_4).
$$

和取三个无序二二分割。第四累积量为四阶中心矩减去三个协方差乘积。证明直接微分 $a+\mu(a)=2x$：$D_ua=2Au$，$D_uC=(2/\tau)\operatorname{Cum}_3(v,v,Au)$，$D_uA=-A(D_uC)A/\tau$。再微分三阶式，一项为第四累积量，另三项分别来自三个 $Au_r$，正好给出所列系数与符号。所有852项均参与每个和。

## 四变量真实点认证

固定 disk4 中两个保存的精确二进有理坐标，选第三坐标 $x_k$ 为未知量；$k$ 由旧法向仅用于选择初始图方向。四个未知量为 $y=(a_1,a_2,a_3,x_k)$，方程为

$$
f(y)=\left(a+\mu(a)-2x,\ -|x|^2+2x\cdot a-\frac{|a|^2}{2}-L(a)\right)=0.
$$

其精确 Jacobian 是

$$
Df(y)=
\begin{pmatrix}
I+C/\tau&-2e_k\\
-(a+\mu-2x)^T&2(a_k-x_k)
\end{pmatrix}.
$$

程序先用120位普通多精度运算给出候选，再把中心 $y_0$ 及预条件子 $P$ 转为115有效数字的**精确有理数**。候选计算不是证明。对整个闭盒 $B=y_0+[-r,r]^4$，Arb 有向运算计算

$$
E=I-PDf(B),\qquad
\mathcal K-y_0=-Pf(y_0)+E[-r,r]^4.
$$

返回严格 $\mathcal K\subset\operatorname{int}B$ 且 $\|E\|_\infty<1$，于是 $y\mapsto y-Pf(y)$ 在盒上是自映射压缩，给出盒内唯一真根。$PDf$ 可逆又保证 $P$ 可逆，所以不产生预条件伪根。还在整个盒上证明 $|\partial_{x_k}S|>1/10$，故真实零面具有所用解析图。

两次实际证书为256 bit／$r=2^{-150}$ 与384 bit／$r=2^{-210}$。第二次收缩上界小于 $10^{-48}$；两次均认证真根及严格同号 $\Omega$。两精度是同一真点的包围精化，不是重新定义曲面。

## 从隐式图得到内在不变量

写零面为 $x_k=q(x_i,x_j)$，$T_a=e_a+q_ae_k$。由隐式方程逐次微分，

$$
q_a=-S_a/S_k,\qquad q_{ab}=-D^2S(T_a,T_b)/S_k.
$$

三阶式含 $D^3S(T_a,T_b,T_c)$ 和三个 $q_{ab}D^2S(e_k,T_c)$ 项。四阶式含一个 $D^4S$、六个 $q_{ab}D^3S(e_k,T_c,T_d)$、四个 $q_{abc}D^2S(e_k,T_d)$、三个 $q_{ab}q_{cd}D^2S(e_k,e_k)$ 项，整和除以 $-S_k$。程序逐个完整枚举这些分割，没有有限差分。

设 $W=1+q_1^2+q_2^2$、$B_q=q_{11}q_{22}-q_{12}^2$，则

$$
g^{ab}=\delta_{ab}-q_aq_b/W,\qquad K=B_q/W^2,\qquad
J=g^{ab}K_aK_b.
$$

程序从上述图四阶 jet 直接微分得到 $K_a,K_{ab}$，并用

$$
J_c=(\partial_cg^{ab})K_aK_b+2g^{ab}K_{ac}K_b,\qquad
\Omega_{12}=K_1J_2-K_2J_1.
$$

384 bit 的实际有向端点为

$$
-15915917390584529368772856788449288880751981068\cdot10^{-42}
\le\Omega_{12}\le
-15915917390584529368772856788449288879884951031\cdot10^{-42}.
$$

两个端点严格位于 $(-15916,-15915)$，只需整数比较。相应 $K\approx13.790137322915706$；这些显示用中点本身不参与证明。另两个 disk0、disk6 的真根均通过，但它们的 $\Omega$ 区间含零，不能据此宣称零值或对称性；一个严格非零点已经充分。

## 为何任意保留的开片都会阻止自由圆作用

$S$ 全空间解析，零面正则，所以 $K,J,\Omega$ 在连通解析 $\Sigma$ 上解析。解析张量若在一个非空开片为零，沿解析坐标链的恒等定理迫使它在整个连通面为零；与上面真点矛盾。因此每个非空 $U$ 中都有 $\Omega\ne0$ 的点。

在这样的点，$dK,dJ$ 线性独立。任一局部等距流都保持 $K$ 和 $J$；其生成向量场 $V$ 满足 $dK(V)=dJ(V)=0$，因此该点 $V=0$。自由圆作用的生成场处处非零，矛盾。更强地，在任意开片上定义的 Killing 场都在 $\Omega\ne0$ 的稠密开集为零，再由连续性在整片为零。此处只用内在不变量保持性；不假定内在圆作用一定由空间刚体转动产生。

Boris Kruglikov, *Invariant characterization of Liouville metrics and polynomial integrals*, Journal of Geometry and Physics 58 (2008), 979–995，Theorem 1 / Remark 1，[DOI](https://doi.org/10.1016/j.geomphys.2008.03.005)，给出了相关完整 Killing 判据。上面需要的仅是其中第一雅可比消失的必要性，已在本节直接证明，没有把充分性或另一条件当作输入。

## 实际输入、复现及费用

入口：[原始熵皮内在雅可比认证脚本](../scripts/torsion_helix_certify_the_original_entropy_intrinsic_curvature_jacobian.py)，blob 1a75afcb6b7233b39fc860ad1ec1e35dc22a4e9d，实际 SHA256 32c2a34e65159342f43b28564707d6a8e4a11576c33a73298862c5a51486ebf1。[完整配置](../computations/certify-original-entropy-intrinsic-curvature-jacobian-20261203.json) 锁定每个输入、依赖源码与两精度。

| 输入 | 字节数 | SHA256 |
|---|---:|---|
| 原有限中心 exact_finite.npz | 89809 | b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f |
| 更正权 corrected_entropy_regular_state.npz | 34493 | 4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce |
| 解析初载体原 summary | 6475 | 8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8 |
| disk4 原候选坐标 | 3001 | b5858ca5b8fd0d2cde5e8767d0593074d41a14cfba28e9029e0b4b215b95043d |

原初载体源码 ce8a7fe7eeef15b3dbe0a1af3d6a3b8298a15248 将 $\tau$ 以有理字符串保存；本次直接 Fraction 恢复。更正权文件内部父中心哈希与原 graft 摘要的权态哈希均重新核对。旧网格节点只提供两个固定坐标与初猜，结论不是关于近似网格顶点。

成功 run 的源码提交 f84b1e133f8760b433e9cf06a7f1cb72dafeda88；summary 118332B、SHA256 50e41d06c2277520bce4fc3071ccc4eec1bef7d195234f312cb36a3e202ec991。官方 artifact15692158591，ZIP16395B、SHA256 21062442d209de00752c203cf09580c296da86ff89e2fae9b0119bf69d7e0031。完整精确根盒、预条件子、图四阶 jet 与三个点的全部包围保存在该 summary；按根规矩15不把可重算数据再提交。

首次 run47051175126 因原 graft ZIP 有两份字节相同 summary、恢复器误要求唯一成员而在科学之前失败。只修改为允许同字节别名，保持字节数、全部哈希和输入定义不变，未重复任何旧科学结果。成功实际外计时2731384244ns，包含内计时1708388649ns，不能相加。没有重做整网格投影、FEM、旧圆盘搜索或旧 shoulder 数值。

固定原开片但允许其度量作趋零 $C^0$ 改动的圆作用序列，也受 [局部内在不变量的正缺口定理](a-local-isometry-invariant-separates-an-analytic-patch-from-nearly-isometric-torus-circle-actions.md) 排除。那个缺口只有定性正常数，尚未给出与 $10^{-6}$ 比较的数值；本结论不能伪装成有限误差门的数值反证。
