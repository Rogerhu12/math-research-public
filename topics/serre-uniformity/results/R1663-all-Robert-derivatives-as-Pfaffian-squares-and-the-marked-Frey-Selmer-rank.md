# R1663　原标记的全阶 Pfaffian 公式与变量 Frey 曲线的准确 Selmer 维数

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。取 R1649 的秩一分支，沿 R1656、1659、1661 的同一 $E=A_*$、$V=E[p]$、$\phi_*:F_*[p]\to V$、$z=\lambda\delta_{p,E}W$、$\eta=\phi_{*,*}\delta_{p,F_*}R$、同一平滑理想与满导子。$P_F=pR$，而 $R$ 不是挠点，$z_p=\eta_p\ne0$。记 $S=\{\ell\mid Z:\ F_* \text{在 }\ell\text{ 分裂乘法}\}$，故 $S$ 含真正活跃惯性集 $B$。本篇以同一族原 Robert 导数给出 $\mathrm{Sel}_p(F_*/\mathbf Q)$ 的准确维数及原点类在满导子端的系数。下述非零测试包括结果为零的分支。

## 1. 本位另一条线与规范单素类

令 $U_p=\mathbf F_p z_p$，$T_p$ 为二维局部 Weil–Tate 对称双曲平面的另一条各向同性线。在每个允许的负位 $i$，仍以 $U_i,T_i$ 表示有理未歧线与均匀元分歧线。写局部坐标 $(b_{i,x},t_i(x))$，其在 $U_i,T_i$ 分别为原 Tate 商值及惯性系数。为构造中间辅助位可取所有惰于 $K$、$E$ 好、$i\equiv-1\bmod p$、素于 $6p\mathfrak f\mathfrak a$ 的有理素数（在 $S$ 上沿原标记）。对于非原标记的辅助位任取真算术 Frobenius 正线生成元 $X_i$，令 $\zeta=e_p(JX_i,X_i)$ 并取 $i_i(\zeta)=\nu JX_i$；在所有允许位于是 $e_p(i_i(\zeta),X_i)=\zeta^\nu$，与 R1656.6 一致。一次选定生成元 $\sigma_i$ 后对包含它的每个满导子沿用。记 $c=2/\nu$、$b_i=b_{i,z}$。

以 $T_p$ 代替 $U_p$、其余地方仍为原 $E$ 的普通有限条件。这一结构处处自对偶且 Selmer 为零：只在 $p$ 全放宽的原有理群为 $\mathbf F_p z$，其非零元在 $p$ 全落于 $U_p$。据全局对偶，单在 $i$ 进一步放宽到全局部 $H^1$，所得群到 $i$ 的奇异商是同构；这是 [Mazur–Rubin，*Kolyvagin Systems*，§2.3，Th.2.3.4](https://doi.org/10.1090/memo/0799) 比较这两个结构的直接应用。令 $x_i$ 为该群中 $t_i(x_i)=1$ 的唯一元。在 $i$ 外的自配对均零，故 $x_i$ 在 $i$ 纯分歧。其余允许位在未歧线上。

沿 R1661.5 定义 $\mathcal U_p\in T_p$ 与 $\alpha=\langle z_p,\mathcal U_p\rangle_p\ne0$。真均匀元系数 $1$ 与真未歧值 $1$ 在任一允许位的有理局部配对都是 $-\alpha/c$；其独立于 $i$ 由相同 $\nu$、算术 Artin 和 $[D_w:\mathbf Q_i]=2$ 给出。因此 $x_i,z$ 的全局互反给
$$
                 x_{i,p}=(b_i/c)\mathcal U_p .
$$
对于不同允许位，置 $A_{ij}=b_{i,x_j}$，$A_{ii}=0$。用 $x_i,x_j$ 配对时本位同在 $T_p$，只在 $i,j$ 有贡献，取得 $A_{ij}=-A_{ji}$。这些是可读取的实际数：若 $b_i\ne0$，R1656、1661 给 $x_i=K_{\{i\}}/(c b_i)$。若 $b_i=0$，R1659 的共同辅助素数及二导数给 $x_i$，只需取目标惯性系数 $1$。该篇的 Chebotarev 证明仅需 $i$ 为允许位、$b_i=0$ 和一个非零规范的单素严格类；此类就是已由全局对偶给出的 $x_i$，所以也适用于 $S\setminus B$ 及任意有限个辅助位。全体有限维局部幂剩余计算不使用 $q$ 依赖的原单位。

在任有限集 $C$ 只放宽 $p,C$、其它位保持原普通，得到的全域群有基 $z$ 与 $\{x_i:i\in C\}$。因为它们的惯性坐标是单位基，任一其它类在减掉惯性后属于只放宽 $p$ 的 $\mathbf F_p z$。记 $\ast$ 为一个额外指标，增广矩阵 $A_{i\ast}=b_i$、$A_{\ast i}=-b_i$、$A_{\ast\ast}=0$。对有序不同素数组 $C=(i_1,\ldots,i_s)$ 定义
$$
 P_C=
 \begin{cases}
    \operatorname{Pf}(A_C),&s\ \text{偶},\\
    \operatorname{Pf}(A_{(C,\ast)}),&s\ \text{奇},
 \end{cases}
 \qquad P_\varnothing=1 .
$$
取 $\operatorname{Pf}\left(\begin{smallmatrix}0&a\\-a&0\end{smallmatrix}\right)=a$。删元素后余项的次序继承 $C$；$P_C$ 对这些素数交替。在以下整类公式中所有最终项对重新排序不变。

## 2. 满导子的全域公式

对同一原始椭圆单位的 Rubin 全阶导数 $K_C$，有
$$
 \boxed{\ 
 K_C=c^s P_C\left(
     {\bf1}_{2\mid s}P_C z+
       \sum_{k=1}^s(-1)^{k-1}P_{C\setminus i_k}x_{i_k}
                     \right).\ }                                        \tag{1663.1}
$$
特别是全部端点，不论阶数和局部零读数，都有
$$
 K_{C,p}=
 \begin{cases}
    c^sP_C^2 z_p,&s\ {\rm even},\\
    c^{s-1}P_C^2\mathcal U_p,&s\ {\rm odd}.
 \end{cases}                                                            \tag{1663.2}
$$

先以 $X_C$ 暂记 (1663.1) 的右侧，核其实际局部递推。若 $j\notin C$，将 $j$ 加在原有序 $C$ 的末端（$\ast$ 仍最后），沿 $j$ 展开偶矩阵 Pfaffian：
$$
 {\bf1}_{2\mid s} P_C b_j+
      \sum_{k=1}^s(-1)^{k-1}P_{C\setminus i_k}A_{j i_k}
                  =(-1)^sP_{(C,j)}.                                    \tag{1663.3}
$$
确实 $s$ 偶时与 $\ast$ 配对的项为 $b_jP_C$，其余系数是 $(-1)^{k-1}A_{j i_k}$；$s$ 奇时没有 $\ast$ 项，从最后一行展开后因 $A_{i_kj}=-A_{j i_k}$ 整体多一负号。同一式把 $j$ 取为 $C$ 中已有指标时，右边为具有重复行列的 Pfaffian，等于零。由此 $X_C$ 在 $C$ 全纯分歧，而
$$
     b_{j,X_C}=c^sP_C(-1)^sP_{(C,j)},\qquad
     t_j(X_{C\cup j})=c\, b_{j,X_C}.
$$
$X_C$ 在 $p,C$ 之外满足原有限条件。用 $x_{i,p}=b_i\mathcal U_p/c$ 对右侧求值：奇数阶时沿 $\ast$ 展开得到 $\sum(-1)^{k-1}P_{C\setminus i_k}b_i=P_C$，偶数阶该和为具有两个重复 $\ast$ 行列的 Pfaffian 的展开，为零。这里和式的 $b_i$ 取 $i=i_k$。遂得到对 $X_C$ 的 (1663.2)。

再证这些本地递推在本问题中唯一。令 $Y_C=K_C-X_C$，则 $Y_\varnothing=0$；由 R1659.(D2)、R1661 §2，它们在 $C$ 全纯分歧且 $t_i(Y_C)=c\,b_{i,Y_{C\setminus i}}$。假设存在非零 $Y_C$，令 $s$ 为最小非零阶。对**所有** $s$ 阶集 $J$，每个真子集残差已零，故所有惯性为零，$Y_J=e_J z$。若 $J$ 含某个 $b_i\ne0$ 的指标，则纯分歧同时迫 $e_Jb_i=0$，故 $Y_J=0$；这个结论对该阶全体含此类指标的集合已同时证明。只须排除一个全部 $b_i=0$ 的非空 $C$，设 $Y_C=e z$。固定其中一个 $i_0$。R1659 的检测给 $q\notin C$ 使 $b_q\ne0$、$b_{i_0,K_q}\ne0$：其 Chebotarev 与 $x_{i_0},z$ 的联合平移域相容，又可避开任何有限集。对每个 $i\in C$，$(C\setminus i)\cup q$ 是含活跃 $q$ 的**同一 $s$ 阶**集合，故刚证的那部分给其残差为零。于是 $Y_{C\cup q}$ 在 $C$ 全部惯性为零，在 $q$ 的惯性为 $ce b_q$，与 $eK_q$ 相同。由此 $Y_{C\cup q}-eK_q\in\mathbf F_p z$。在 $i_0$，$Y_{C\cup q}$ 同时纯分歧且惯性为零，整个当地值为零；右侧任何 $\mathbf F_p z$ 的 $i_0$ 值亦零。故 $e b_{i_0,K_q}=0$，即 $e=0$。此步用的是 $s+1$ 阶类的既有递推，未预设该阶残差消失。矛盾证明 (1663.1) 及 (1663.2)。

据此 $K_C\ne0$、$K_{C,p}\ne0$、$P_C\ne0$ 三个条件等价。其检验只需同一原满导子 Robert 值在 $p$ 的实在局部幂类：$D(C)/D$ 在 $p$ 未歧且当地次数素于 $p$，因为 $\psi((p))=-p$ 在各 $k_i^\times$ 中为有理标量，阶除 $i-1$。各局部限制均单射，Rubin 的 Hilbert 90 幂类此时可直接由原 $\eta_1(C)^{\mathsf D_C}$ 读取，并施相应的共轭投影、$J^s$ 与原 $\iota$。这不需确定 $D(C)$ 或 $D$ 的理想类群。

## 3. 回到同一变量曲线与原 Mordell 点

$S$ 中 $F_*$ 的局部点条件正是 $T_i$，在 $N\setminus S$ 为原 $U_i$，与好 $E$ 一致；在其余有限与无限处的两套 Kummer 条件也一致。逐位来源为 R1572 §2 的分裂/非分裂 Tate 计算及 R1614 §4 的同一实际二扭比较，另见 R1634 §4 对 $2,3,d$、扭分歧位及 $p$ 处的局部证明。在 $p$ 这里用 $s=4$ 的原射影整标记有限运输。在 $S$ 取 $r_i=3m_i a_i$，$i\notin B$ 时为零。因 $\eta_p=z_p$，且 $\eta$ 在 $i\in S$ 的未歧坐标全零，§1 的基给
$$
           \eta=z+\sum_{i\in S}r_i x_i,\qquad
           A_S r=-b,\qquad b^\mathsf T r=0 .                           \tag{1663.4}
$$
这里 $b=(b_i)_{i\in S}$。第一式由减去全部惯性后只剩 $t z$，在 $p$ 的 $U_p$ 坐标给 $t=1$；第二式逐一读取实际 $i$ 的有限坐标，第三式读取 $p$ 处的 $T_p$ 坐标。此处使用了已有的实际 $\eta$，而非假设某一抽象矩阵允许这样的解。

设 $x=t z+\sum u_i x_i$，则 $x\in\operatorname{Sel}_p(F_*/\mathbf Q)$ 恰需
$$
                      A_S u+t b=0,\qquad b^\mathsf T u=0 .
$$
由 (1663.4)，首条件等价于 $u=t r+v,\ v\in\ker A_S$，且该条件下第二式自动成立：对这样的 $v$ 有 $b^\mathsf T v=r^\mathsf T A_S v=0$。故
$$
 \boxed{\quad
 \operatorname{Sel}_p(F_*/\mathbf Q)=
      \mathbf F_p\eta\ \oplus\
      \left\{\sum_{i\in S}v_i x_i:v\in\ker A_S\right\},\qquad
 \dim\operatorname{Sel}_p(F_*/\mathbf Q)=1+\operatorname{corank} A_S .
       \quad}                                                          \tag{1663.5}
$$
后面的直和项在 $p$ 严格。一个交替矩阵的秩是其可逆偶数阶主子矩阵的最大阶：若矩阵非零，取一个非零非对角项作二阶可逆主块，同合同步消行列，剩余交替 Schur 补降秩二；归纳选出的补中指标与原二指标合并，主行列式为两块行列式的积。故 (1663.2) 把**全部秩**化为原支撑子集的有限导数检验：
$$
 \dim\operatorname{Sel}_p(F_*/\mathbf Q)
  =1+|S|-\max\{\,|C|: C\subseteq S,\ |C|\ {\rm even},\
                                             K_{C,p}\ne0\,\}.            \tag{1663.6}
$$
空集总在可选集之内。

当 $|S|$ 偶，有全域等式 $K_S=c^{|S|}\det(A_S)\eta$。若行列式为零，两边皆零；若非零，(1663.1–2) 给 $K_S\in\operatorname{Sel}_p(F_*)$ 及其本位准确倍数，再用 (1663.5)。因此该端非零当且仅当 $\operatorname{Sel}_p(F_*)=\mathbf F_p\eta$；在此分支 $R$ 实际非挠，Kummer 正合列给 $\operatorname{rank}F_*(\mathbf Q)=1$ 及 $\Sha(F_*/\mathbf Q)[p^\infty]=0$。偶 $|S|$ 但该端为零时，$\dim\operatorname{Sel}_p(F_*)\ge3$。若 $C\subseteq S$ 为奇数且 $B\subseteq C$，则 $b_C=-A_C r_C$；增广偶矩阵有非零核向量 $(r_C,1)$，故 $P_C=0$ 且 $K_C=0$ 在**全域**成立。特别奇 $|S|$ 时满端为零，$\dim\operatorname{Sel}_p(F_*)\ge2$。这些判据没有将未求值的某个 Pfaffian 当作单位，也未排除原完幂。