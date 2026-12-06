# 爱森斯坦商在四阶惯性处的范数条件与有限局部检验的界限

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。设 $K_0=\mathbf Q(\sqrt{-3})$，$M=\mathbf Q(\sqrt3)$，$J=j(E)$，$B=\prod_{q\ge5,\ v_q(J-1728)>0\ {\rm odd}}q$。以下首先给原异常点的必要条件，再构造满足这些条件的非 CM 局部比较族。后者可要求在每个预定的充分大素数有满射影像。全题的异常素数绝对上界仍开放。

## 1. 原点的范数条件

设 $p>37$，$p\equiv11\bmod12$，原非裂正规化子商域为 $K_0$。则 $B$ 的每个素因子在 $M$ 分裂。进一步，若既约分母 $\operatorname{den}(J)$ 是平方，则有 $\epsilon\in\{\pm1\}$ 及 $x\in M^\times$ 使
$$
\epsilon(J-1728)=N_{M/\mathbf Q}(x).
$$
特别地，写 $J=au^3$ 后原点给两张曲面 $\epsilon(au^3-1728)=x_0^2-3x_1^2$ 中一张上的有理点。

取 $q\mid B$、$q\ne p$。因 $q\ge5$ 且 $J$ 为 $q$ 进单位，极小短方程满足 $3v(c_4)=v(\Delta)$，$2v(c_6)=v(\Delta)+v(J-1728)$。极小性使 $v(\Delta)<12$，否则 $v(c_4)\ge4,v(c_6)\ge6$。于是 $v(\Delta)=3,9$，取得好约化所需的实际驯惯性阶为四。在 $E[p]$ 上其生成元 $i$ 满足 $i^2=-1$。$K_0$ 在 $q$ 未歧，故 $i$ 在所选原 Cartan 内；这里未从其非裂特征多项式反推它在 Cartan 内。算术 Frobenius 满足 $g i g^{-1}=i^q$，而 $i$ 的中央化子恰为原 Cartan，外陪集把 $i$ 送至 $-i$。因此 $\chi_{-3}(q)=\chi_{-4}(q)$，即 $(3/q)=1$。若 $q=p$，由 $p\equiv11\bmod12$ 直接有$(3/p)=1$。[真正有限惯性的忠实比较见 R1318 §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)。

在平方分母假设下，$J-1728$ 的所有负赋值为偶。故所有 $v\notin\{2,3,\infty\}$ 上的 $(3,J-1728)_v$ 都为一，且无穷位范数满。Hilbert 互反使 $2,3$ 两号相同。因 $(3,-1)_3=-1$，互反还给 $(3,-1)_2=-1$。选定 $\epsilon$ 后所有局部范数条件成立；对二次范数二次型用 Hasse–Minkowski 即得结论。[既有原 $AB$ 界及其范围见 R2040](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md)。

## 2. 固定立方类、任意大的全裂 $B$、预定局部挠标记

固定任一正非立方整数 $a$、有限个有限地方 $S$、每个 $q\in S$ 的有限挠阶 $n_q$。存在无穷多个非 CM $E/\mathbf Q$，满足以下所有条件。

- $J=a u^3$ 为负整数，$u\in\mathbf Z$，且 $J-1728$ 本身为 $M$ 的范数。$B$ 在这个族中无界。其立方根基 $\prod_{q\ge5,\ 3\nmid v_q(J)}q$ 只依 $a$。
- 每处 $q\in S$ 有保持 Weil 配对的 $G_{\mathbf Q_q}$ 同构 $E[n_q]\simeq A_a[n_q]$，其中 $A_a:y^2=x^3-a/4$ 是同一个 $j=0$ 曲线。无穷位也可保留任何预定有限挠阶。
- 可同时要求每个预定有限集中的素数 $\ell>37$ 上原曲线有满 $\mathrm{PGL}_2(\mathbf F_\ell)$ 射影像；可把这些 $\ell$ 自身列入 $S$。逐处同构均按实际局部 Galois 模理解，不预设一个能同时实现它们的全球配对同构。

用 [R2046 源稿 §4](2026-12-07-two-rankin-factorizations-and-the-original-octahedral-prym-orbit.md) 的有理族
$$
R=1-au^3/1728,\qquad E_u:y^2=x^3+\frac{au}{16R}x-\frac{a}{4R}.
$$
它在 $u=0$ 等于 $A_a$，在 $R\ne0$ 有 $j=au^3$。给定有限地方的有限阶辛同构挠子是特征零光滑基上的有限平展覆盖，恒等同构在 $u=0$ 上的有理点经局部逆函数定理提升。因此只须让 $u$ 在 $S$ 任意接近零；在无穷位，$u\le0$ 整个实半轴光滑，有限标记沿它保持同一实 Galois 模。

置 $m=1728/a$。取充分大正整数 $z$，在 $S$ 及 $q\mid 6a$ 处均有任意高赋值，令
$$
s=3mz^2,\qquad t=3mz^3,\qquad D=m-s^3=m(1-3t^2)<0.
$$
可令 $s,t$ 均为整数。对 $\theta^3=m$ 置 $v_\theta=-s^2/2+s\theta+\theta^2$。直接平方给
$$
 v_\theta^2=s^4/4+2ms+D\theta,\qquad
 u_n=(n^2/3-s^4/4-2ms)/D .
$$
有理共轭置换三个 $\theta$，故 $L_n=\prod_{\theta^3=m}(n+\sqrt3 v_\theta)\in M$，并有
$$
 a u_n^3-1728=\frac{a}{(3D)^3}\,N_{M/\mathbf Q}(L_n),\qquad
 \frac{a}{(3D)^3}=\left(\frac{a^2}{72^3}\right)^2 N_{M/\mathbf Q}(1+\sqrt3 t)^{-3}.
$$

在 $q\in S$ 或 $q\mid6a$ 取 $z$ 后再取 $n$ 充分高整除，使 $v_q(D)=v_q(m)$ 而 $u_n$ 满足全部所需整性和邻近零的条件。在这些素数之外，唯一潜在分母来自 $1-3t^2$。取其正的素于上述素集的部分 $D'$；$t$ 模 $D'$ 可逆且 $t^{-2}\equiv3\bmod D'$。因 $s^3\equiv m\bmod D'$，选
$$ n\equiv(3/2)s^2t^{-1}\pmod {D'} $$
便使 $n^2/3-s^4/4-2ms\equiv0\bmod D'$。中国剩余定理给一个完整整数进程。沿该进程 $u_n\in\mathbf Z$，且 $|n|$ 充分大时 $u_n<0$。负 $J$ 无穷变化，删去有限个有理 CM 值即可。

若 $B$ 有界，$a u_n^3-1728$ 的平方类只有有限多（负号及 $2,3$ 各有限）。对每个固定非零平方自由整数 $d$，$dy^2=a u^3-1728$ 的光滑射影模型亏格一；Siegel 定理只许有限组整数 $(u,y)$。统一删去这些有限 $u$ 即证任何无限参数子集的 $B$ 也无界。

最后在 $\overline{\mathbf Q}(j)$ 上，泛射影 $\ell$ 级的几何群是 $\mathrm{PSL}_2(\mathbf F_\ell)$。上述 $n\mapsto j=a u_n^3$ 的次数六，$\overline{\mathbf Q}(n)/\overline{\mathbf Q}(j)$ 的 Galois 闭包次数整除 $6!$。对 $\ell>37$，非阿贝尔单群 $\mathrm{PSL}_2(\mathbf F_\ell)$ 不可能是此闭包的商，所以拉回的几何射影像仍满 $\mathrm{PSL}_2$。同 $j$ 模型的二次扭不改射影像。算术行列式的平方类来自圆分特征，故算术射影像是 $\mathrm{PGL}_2$。以进程步长 $M_1$ 重写 $n=n_0+M_1h_1$ 后，对所需有限多个 $\ell$ 的有限模场合成应用整 Hilbert 不可约定理，得无穷整数特化保住合成原群，因而各投影均满。[Serre，《Topics in Galois Theory》，§§3.3–3.4](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=39)；[整参数的 Hilbert 不可约定理](https://arxiv.org/abs/1602.00314)。

若只要正整数 $J$ 且只指定有限地方，取 $u=a n^2$ 即足：$J=a^4 n^6$，$J-1728=N_{M/\mathbf Q}(a^2 n^3+24\sqrt3)$。同样可令 $B$ 无界且在指定素数有满射影像。此时 $n$ 大时的实二挠型会随 $J>1728$ 改变，故保留实标记应使用上面的负整数族。

这族也给线性高度尺度的实测界线。令 $q_{\rm nz}$ 是最小的 $K_0$ 惰性、好约化且整数迹非零的素数。非 CM 时它有限，可用开像和 Chebotarev，如 [R6 §4](../results/R6-fixed-character-frobenius-obstruction.md)。对固定上述 $a$，令 $P_X=\prod_{q\le X}q$。在正支用 $n=c_aP_X$，取固定 $c_a$ 支付所有 $q\mid6a$ 的局部条件。在其余 $q\le X$，$u\equiv0\bmod q$，局部整模型的良好约化就是 $A_a$。在 $q\mid6a$，若 $A_a$ 好，可在同一好方程邻域保持约化；若坏，取一个素于 $q$ 的有限挠层检测非平凡惯性，再用上文平展局部同构。因此 $q_{\rm nz}>X$，而 $h(J)=6X+o_a(X)$。

负支同样取 $z=c_aP_X$，在所选进程中取 $n\equiv0\bmod c_a'P_X$；$c_a,c_a'$ 是负责小素的固定整数。在 $q\nmid6a$ 且 $q\le X$，$D$ 是单位，$s,n$ 都被 $q$ 整除。另一个模数 $D'$ 与 $c_a'P_X$ 互素（可让 $c_a'$ 的素数均在 $6a$ 中），且 $D'\le|1-3t^2|\ll_a z^6$。故可选 $n$ 超过 $C_a(1+s^2)$ 又不大于 $C_a(1+s^2)+2c_a'P_XD'$。取足够大 $C_a$，有 $|u_n|\gg_a s$ 且 $u_n<0$。用 $\log P_X=X+o(X)$、$|D|\asymp_a P_X^6$ 得 $\log|n|\le7X+o_a(X)$、$h(J)\le24X+o_a(X)$；仍有 $q_{\rm nz}>X$。这两条显式序列上 $B$ 都无界：对于任意固定非零平方自由 $d$，$dy^2=a u^3-1728$ 是光滑亏格一仿射曲线，Siegel 只许有限组整数 $(u,y)$，而上述 $|u|$ 无界。此数量估计保留所有 $q\le X$ 的迹窗口，先前可另指定任意有限挠阶及全射影像的 Hilbert 选择没有同时被要求满足这条高度上界。[R6](../results/R6-fixed-character-frobenius-obstruction.md) 及 [R7](../results/R7-simultaneous-local-frobenius-approximation.md) 已在 $\mathbf Q(i)$ 与变动非整 $j$ 上证明相应的局部窗口现象；这里是同一固定非立方类、$\mathbf Q(\sqrt{-3})$、正负整 $J$ 及全裂四阶支撑的联合版本。

### 所有四阶碰撞素数及全部实际坏素数

对以上任一固定 $a$、任意有限组 $p>37,\ p\equiv11\bmod12$ 和所选局部比较，可把定性的结论加强为：每个 $q\ge5$ 整除 $J-1728$ 都在 $M$ 分裂，不限其赋值。并可取一个全局二扭，使曲线在全部坏素数、所有 $q\ge5$ 上 $J\bmod q\in\{0,1728\}$ 的地方，以及预定有限处，真局部项目 $p$ 像各自包含于非裂正规化子且商特征为 $\chi_{-3}$ 的局部限制。仍可在每个所选 $p$ 有满全球射影像。

正族的式 $(a^2n^3)^2-3\cdot24^2$ 直接支付全支撑。对负族先将 $2,3,5,7$、$a$ 的素因子和所选 $p$ 都并入 $S$，对每个原 $p$ 保留所需的 $p$ 挠标记。固定上节的 $z$ 后，$F_\pm(T)=\prod_{\theta^3=m}(T\pm\sqrt3v_\theta)\in M[T]$ 无共同根：若 $v_\theta=-v_{\theta'}$，平方后得 $D\theta=D\theta'$；于是 $v_\theta=0$，给 $\theta=u_0\in\mathbf Q$，违背 $m$ 非立方。在 $6aD$ 的素因子之外，这两个首一多项式整。若 $q$ 在 $M$ 惰，则经过有理整数 $n$ 的根被剩余 Frobenius 从一多项式送到其共轭，根 $n\bmod q$ 自身不变。故 $q\mid J-1728$ 只可能在固定非零结式的有限个素因子中。$6a$ 外的 $D$ 的每个分子素因子都在 $M$ 分裂。在 $S$ 中已令 $J$ 在 $q\ge5$ 为零模 $q$。对剩下的每个惰性结式素数 $q>7$，$a u_n^3-1728\bmod q$ 的六次首系数不消失，可择剩余类避开至多六个根。这些素数与先前的进程模数互素，故可同时施加。沿新进程的 Hilbert 特化与 Siegel 论证相同。对负族这个附加进程可随 $z$ 变化，因此不将这个加强的全支撑结论并入以上 $24X$ 的定量界。

将模型二扭为 $E_u^{(R)}:y^2=x^3+(auR/16)x-aR^2/4$，判别式是 $-27a^2R^3$。在预定有限地方已可令 $R$ 充分接近 $1$ 而为局部平方；在负实支 $R>0$ 也保留实标。于 $q\nmid6a$ 此模型整且只可能在 $q\mid J-1728$ 坏。取 $q\ge5,\ q\ne p$，约化 $J=1728$ 时，潜好特纤维的几何自同构群含 $\mu_4$。在好化后经下降作用，惯性在此群上平凡、任何算术 Frobenius 使 $i\mapsto i^q$：可由自同构在原点切线的忠实导数看出，选取特殊纤维的同构不会改变这个交换群的导数。与 $E[p]$ 的素于 $q$ 好约化识别给全分解群保存 $\mathbf F_p[i]\cong\mathbf F_{p^2}$，正规化子商恰为 $\chi_{-4}$ 的局部限制。全支撑分裂结论给该限制等于 $\chi_{-3}$。约化 $J=0$ 时用同一论证的 $\mu_3$，直接得到 $\mathbf F_p[\omega]=\mathbf F_{p^2}$ 及商特征 $\chi_{-3}$。$p$ 自身及 $q\mid6a$ 已由真实的局部 $p$ 挠同构与母曲线 $A_a$ 支付：$\operatorname{End}(A_a)$ 的 $\omega$ 在 $K_0$ 定义，复共轭反演，$p$ 在其中惰。这项逐处分解群的陈述允许各地选择非裂 Cartan 的共轭，整体满射影像正好阻止将所有共轭同时选为同一个。

## 3. 哪些完整几何小层可以去掉全部四阶支撑

还有一个独立于模数大小的界线。取有限的有效射影模标记，在复 $j$ 线上仅于 $0,1728,\infty$ 允许模曲线型分歧，并要求 $1728$ 的几何惯性在整个标记集合上恒等。有效几何单值群是 $\mathrm{PSL}_2(\mathbf Z)=C_2*C_3$ 的有限商，其中 $C_2$ 的生成元是 $1728$ 的几何惯性。杀其正规闭包只余 $C_3$。故连通几何覆盖至多为 $\overline{\mathbf Q}(j^{1/3})/\overline{\mathbf Q}(j)$：在 $0,\infty$ 分歧的三次循环 Kummer 覆盖由其局部单值决定。算术常数扭或相应常数扩张仍可保留；在 $j=a u^3$ 后这整个几何部分已成为常扩张。[模曲线群与标记体系见 R1160](../results/R1160-original-explicit-arithmetic-descent-and-unsmoothing.md)。

这给出两项逐字界限。要求整个标记在 $1728$ 无惯性的几何小层只能提供上述立方角色。[R2042](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md) 在 $K\ne K_0$ 时可用它取得原异常深度界；在 $K_0$ 上原三分划判别式号已经是 $\chi_{-3}$。保留完整四阶惯性时，§2 又表明固定立方类、所有 $B$ 分裂、整性以及预先选定有限处的局部标记仍可与全局满射影像并存。另一个全局配对、依原曲线变化的见证或额外的算术约束仍可能读出原正规化子。

