# R1457：偶除法函数的挠平移与每个原分母处的固定有理幂

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明四个固定同指标分支的全位必要条件。**

沿 [R1336 §2](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1361 (DP.1)](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) 和 [R1436 (TP.1–3)](R1436-original-Tate-parameter-and-splitting-of-the-fixed-mixed-unit-packet.md) 的物理标记。令 $d=19,43,67,163$，$G_d$ 是 $M_d:y^2=x^3+(3d)^3$ 的指定整生成元，$p$ 是原分支充分大的素数，$p\equiv-1\bmod12$。原分母 $B_p(G_d)=Z^p>1$。则在**每个** $\ell\mid Z$ 有
$$
                    2^{16}3^9\in\mathbf Q_\ell^{\times p}.                 \tag{ET.1}
$$
当 $\ell\equiv1\bmod p$ 时，这是原有理常数在 $\mathbf F_\ell^\times$ 的实际 $p$ 次幂剩余条件。$\ell\equiv-1\bmod p$ 时有理单位原已可除。结合 R1436 的两条固定混合单位，得到下面精确 $p^3$ 的 Kummer 扩张在所标记全部原分母处完全分裂。若另外 $c_0=0$，则 $2$ 和 $3$ 分别可除，相应固定扩张的次数为 $p^4$。没有据此得出有某个 $\ell\mid Z$ 必违反 (ET.1)。

## 1　偶除法函数的挠平移

令 $E/k$ 是特征零椭圆曲线，$p$ 为奇素数。取一个 $k$-有理的偶函数 $f$，满足
$$
              \operatorname{div} f=[p]^*[O]-p^2[O].
$$
亦即右侧为所有 $p$ 挠点之和减 $p^2[O]$。任意 $V\in E[p](k)$ 都有
$$
               \frac{f(U+V)}{f(U)}\in k(E)^{\times p}.                  \tag{ET.2}
$$
取平移的拉回方向为 $U\mapsto U+V$。比的除子为 $p^2([O]-[-V])$。由于 $p(-V)=O$，存在 $k$ 上的函数 $h$ 满足 $\operatorname{div}h=p[O]-p[-V]$：这个零次除子在 $\operatorname{Pic}^0(E)\simeq E$ 中为零，且系数和两端点均在 $k$ 上。也可在 $\bar k$ 取该函数，再以 $O$ 处给定局参的首系数定为一，唯一性使它在 $k$ 上。$V=O$ 时直接取一。所以比是 $c_V h^p$。$k^\times/k^{\times p}$ 注入 $k(E)^\times/k(E)^{\times p}$，因为 $k$ 在几何整曲线的函数域中代数闭。常数类 $C(V)=[c_V]$ 因而唯一。分解 $f(U+V+W)/f(U)$ 为两个平移比可知 $C(V+W)=C(V)+C(W)$，其中平移作用固定常数。拉回 $U\mapsto-U$ 并用 $f$ 偶，有 $C(-V)=C(V)$；加法给 $C(-V)=-C(V)$。因 $p$ 奇，$C(V)=0$。证明没有要求 $\mu_p\subset k$、所有 $p$ 挠点都在 $k$ 或选择任何 Weil 配对方向。

## 2　同一物理点、形式参数与有理范数

在 $E_0:Y^2=X^3+1$ 取 $P=(x(G_d)/(3d),\,y(G_d)/(3d)^{3/2})$，$A=X(P)$ 依次为 $8,80,440,53360$；改变平方根只将 $P$ 换为 $-P$。令 $e=p^2-1$，$f=\Psi_p(X)$ 为首项 $pX^{e/2}$ 的奇指标通常除法多项式。它作为椭圆函数是偶的，除子如 §1。原来的参考点严格取 $Q_6=(2,3)$，其阶为六，而 $P$ 是非挠点。R1361 (DP.1) 在特征零给出
$$
     \Psi_p(P)=\pm Z^p\Psi_p(Q_6),\qquad
     \Psi_p(Q_6)=(-1)^{(p-5)/6}\,2^{e/3}3^{e/4}.                     \tag{ET.3}
$$
故在任一包含 $P$ 的特征零域的加法 Kummer 记号内，$[\Psi_p(P)]=-[2]/3-[3]/4$。两个实符号都是 $p$ 次幂。

固定 $\ell\mid Z$。R1335 §3、R1433 §2 给 $\ell\nmid6dp$。在固定至多二次域 $\mathbf Q(\sqrt{3d})$ 的任一 $\ell$ 进完成域 $k$ 中，扭的坐标变换为单位尺度。原 $x([p]G_d)$ 有负赋值，故 $[p]\bar P=O$；$P$ 是有限整点，$\bar P$ 恰有阶 $p$。因 $E_0[p]$ 在 $\mathcal O_k$ 有限 étale，Hensel 唯一提升这个剩余域有理截面给 $V\in E_0[p](k)$。置 $D=P-V$，这是 $O$ 的形式盘中非零点，且 $[p]D=[p]P$。两点 $D,P$ 都非挠，(ET.2) 可在 $D$ 取值，得 $[\Psi_p(P)]=[\Psi_p(D)]$。没有把 $P$ 平移为六挠参考点。

取 $t=-X/Y$，$X=t^{-2}(1+O(t))$，$t([p]D)=p\,t(D)(1+O(t(D)))$。除法多项式系数整，$p$ 是 $\ell$ 单位。于是 $\Psi_p(D)=p\,t(D)^{-e}(1+O(t(D)))$。每个剩余一因子为当地 $p$ 次幂。因为 $-e\equiv1\bmod p$，
$$
                 [\Psi_p(P)]=[p]+[t(D)]=[t([p]P)].                  \tag{ET.4}
$$
原模六曲线在同一 $P$ 上的粗坐标为 $j(F)=-1728X([p]P)^3$。所以 $j(F)t([p]P)^6\equiv-1728\bmod\mathfrak m_k$，左边为单位。R1436 (TP.2) 已从原 $F[p]\simeq A_d[p]$ 的 Tate 扩张分裂证明 $j(F)\in\mathbf Q_\ell^{\times p}$。代入得
$$
              [t([p]P)]=[-1728]/6=[2]+\tfrac12[3].                   \tag{ET.5}
$$
比较 (ET.3–5)，乘十二得 $16[2]+9[3]=0$。该项来自 $\mathbf Q_\ell$，取 $k/\mathbf Q_\ell$ 的范数得到乘 $[k:\mathbf Q_\ell]\in\{1,2\}$ 的相同等式，故成立于原有理完成域。这里 $t$ 是 $[p]P$ 的参数；R1436 的十二尖参数在 $[p]W$，其微分换算为 $2\sqrt{-3}$。两种写法相容，因为 $(2\sqrt{-3})^6=-1728$；上面计算无需添 $\sqrt{-3}$。负一分母的有理单位 $p$ 次幂由剩余域阶互素及 Hensel 自动，未作为新的非平凡负一筛。

## 3　与原两个纯包及固定混合扩张合用

保留 R1435 §6 与 R1436 (TP.3) 同一个 $H_6$ 位和同一个连通标记。原 (MJ.9) 是 $3c_j[U_j]-4c[\lambda_*]=16[2]-9[3]$，有非平凡左边。新的 (ET.1) 是有理常数的**加号**零式，配合 $c_j[U_j]=-3[3],\ c[\lambda_*]=-4[2]$ 给
$$
                     3c_j[U_j]+4c[\lambda_*]=0
                      \qquad(j=0,1,2).                                \tag{ET.6}
$$
单用原 (MJ.9) 不能将其右侧置零。若 $c_0=0$，(TP.3) 先给 $[3]=0$，(ET.1) 再给 $[2]=0$；两有理数分别在 $\mathbf Q_\ell$ 中为 $p$ 次幂。此支 (TP.3) 的两纯包亦可逐原标量使用，包括 R1433 已证 $c_{12}\ne0$ 和 R1378 已证 $c\ne0$。不对一般支反除任何标量。

设 $L=H_3\mathbf Q(\sqrt{-3})$，$J=L(\mu_p)$。R1436 §§1–3 证明固定真单位 $g_0,g_1$ 在 $J^\times/J^{\times p}$ 独立，且于每个 $\ell\mid Z$ 的所有 $J$ 位同时可除。令 $u=2^{16}3^9$。$J/L$ 在 $2,3$ 都不分歧。取 $2$ 上任一位，以整数值群归一，$v(u)=16e(w/2)$，其中 $e(w/2)$ 整除固定 Galois 度 $[L:\mathbf Q]=12$。这在充分大的 $p$ 下为单位，而两 $g_i$ 的所有有限赋值都是零。因此 $u,g_0,g_1$ 模 $p$ 次幂独立。同理在 $2,3$ 分别看赋值给 $2,3,g_0,g_1$ 四类独立。Kummer 理论于是给
$$
 [J(\sqrt[p]{u},\sqrt[p]{g_0},\sqrt[p]{g_1}):J]=p^3.
$$
在每个 $\ell\mid Z$ 上 (ET.1) 与 (TP.1) 使其在 $J$ 的每一位完全分裂；$c_0=0$ 时改用分别添 $\sqrt[p]2,\sqrt[p]3$ 的次数 $p^4$ 扩张。这里只说明固定 $d,p$ 的必要分裂与新增的有理方向；尚无给定 $Z$ 必含违反分裂的素因子的证明。全文纸证。