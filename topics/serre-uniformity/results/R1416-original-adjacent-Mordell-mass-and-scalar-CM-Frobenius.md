# R1416　相邻 Mordell 分母在非标量 CM Frobenius 位的总质量

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume，root 全文纸核。**已证明以下条件命题；原 Serre 目标仍 OPEN。**

令 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$A=A_d$ 为 R1336 的固定 CM 曲线，$j_0=j(A)$，$M=M_d$、$G$ 为原 Mordell 曲线和整生成元。取原同指标 $p$，即 $B_p=Z^p>1$ 和同一 $F[p]\simeq A[p]$，$p$ 在 $K$ 惰性，$j(F)=J([p]G)$，$J(W)=(-4x(W)/d)^3$，$j_0=J(G)$。原剩余 $p\equiv-1\bmod12$。记 $m=(p+1)/3$、$e_q=v_q(B_m)$。下式本身不需要 R1366 的标量一。除去一个只依赖 $d$ 的固定有限素数集，所有满足 $q\mid B_m$、$q$ 在 $K$ 分裂、$q\ne p$、$\operatorname{Frob}_q(A[p])$ 非标量的素数的总质量有一致界
$$
                 \sum_{q\ {\rm 如上}}e_q\log q\ll_d p\sqrt{\log p}.           \tag{CM.1}
$$
结合 R1396 真标量 $c=1$ 的原邻项定理，得到这些原本原素因子中有 $\gg_d\sqrt p$ 个同时满足 $q\equiv1\bmod p$、在 $H=\mathbf Q(A[2])$ 完全分裂且 $\operatorname{Frob}_q(A[p])=\pm I$，其质量为 $\gg_d p^2$。这些 $q$ 还在 $K$ 的模 $p$ 射线类域完全分裂。论证使用真正 $p$ 标记及两个固定 CM 定向点的高阶消失。

## 1　邻项在模曲线上的实际接近

记 $X=X_{\rm ns}(p)$ 为 R1414 的转置约定下的 Cartan 曲线，$C$ 为物理 $A[p]$ 的非分裂 Cartan。$X$ 上 $K$ 定义的实际点为 $R$。在 $j=j_0$ 的几何纤维中取把满 $p$ 标记送到 $A$ 的恒等 Cartan 类 $P_0$ 及其正规化子反射 $P_1$。$P_0,P_1$ 各定义在 $K$，互为二次共轭；这是 $A$ 在 $G_K$ 的像在 $C$、外陪集的像在 $N(C)-C$ 的直接结果。两点不同，因为 $j_0\ne0,1728$，$A$ 的几何自同构仅有 $\pm1\subset C$。$R$ 不在这两点上：$J([p]G)=J(G)$ 将给 $[p]G=\pm[\zeta_3]^aG$，与 $G$ 非挠及 $p>1$ 矛盾。

去掉 $2,3,d$、$j_0(j_0-1728)$ 的素因子及固定模型坏位。对 $q\mid B_m$，$[m]G$ 的原点形式参数深度是 $e_q$；$[p+1]G=[3][m]G$ 有同深度，因为 $q\ne3$。因此 $[p]G$ 与 $-G$ 在好模型中同余到深度 $e_q$。$J$ 在 $-G$ 正则（$G$ 是整非挠点），在固定模型上求值给
$$
                  v_q(j(F)-j_0)\ge e_q .                            \tag{CM.2}
$$
这里下界已足够，无需反除微分。$A$、$M$ 在此好；$F$ 也好。确实 $j(F)$ 整且有限惯性，实际 $F[p]$ 的惯性与 $A[p]$ 同为平凡。$q\ne p$ 且 $p>3$，$1+pM_2(\mathbf Z_p)$ 无非平凡有限阶元，故 $T_pF$ 惯性平凡，再由 Néron–Ogg–Shafarevich 得好约化。原同构在这个好位可按有限 étale $p$ 挠群作专化。

若 $q$ 在 $K$ 分裂，$\pi=\operatorname{Frob}_q(A[p])\in C$。设 $\pi$ 非标量。在几何特殊纤维上选同构 $\phi:\overline F\longrightarrow\overline A$，存在性由 (CM.2)；$\phi$ 的 Frobenius 共轭只可能是 $\pm\phi$。将原 $\overline A[p]\to\overline F[p]$ 标记与 $\phi$ 合成 $T$，则
$$
                    T\pi T^{-1}=\pm\pi .
$$
非标量 $\pi$ 生成 $\mathbf F_{p^2}$，其完整中心化群就是 $C$；改变符号不改中心化群，故 $T\in N(C)$。即使 $\operatorname{tr}(\pi)=0$ 且 $\pi^2$ 标量，结论相同。因此 $R$ 在该位落入 $P_0$ 或 $P_1$ 的同一几何约化，两个方向均保留。对 $j\ne0,1728,\infty$、$q\nmid6p$，$X\to X(1)$ 有限 étale：满 $p$ 挠标记在好族中有限 étale，除掉共同的中心 $\pm1$ 后额外结构的旋转是自由的，商的常数有限群作用也给 étale 商。在必要的未分歧扩域上，该位完成局部环遂为基底的 $j-j_0$ 圆盘。$R$ 与相应的完整 $P_i$ 处于同一圆盘，(CM.2) 就是其准确可用的基坐标深度。对分裂的 $q$，两个 $K$ 位都满足“两个点中之一”，绝对局部权合计一。

## 2　一个在全部有限位整的有界函数生成系

$\mu=\deg(j:X\to\mathbf P^1)=p(p-1)$，$D_\infty=(j)_\infty$。考虑 $\mathscr L=\mathcal O_X(D_\infty)$，其完整有理截面就是极不超过 $D_\infty$ 的函数。几何上除以 $\Delta$ 将满水平权十二形式与该极界相互识别，再由 Cartan 不变量及真实行列式下降到 $X$。取下列有理张成集 $g_i$：在 $(2p)^{12}\zeta^a E_{\alpha_1}\cdots E_{\alpha_{12}}/\Delta$ 上对整 Cartan 的模函数右作用求和，$0\le a<p-1$，$\alpha_i\in\mathbf F_p^2-\{0\}$。各 $g_i$ 属于 $\mathbf Q(X)$，并张成 $H^0(X,\mathscr L)$；这是 [David Zywina，*Improved bounds for integral points on modular curves using Runge's method*，§6，Lemmas 6.3–6.6](https://pi.math.cornell.edu/~zywina/papers/Runge.pdf#page=14) 的权十二情形。尤其这里是完整函数空间，不是先选了一个可能在 $R$ 有基点的小族。

每个全级尖的 Fourier 系数均在 $\mathbf Z[\zeta]$，展开自 $q_T^{-1}$ 起。$\prod E_\alpha$ 的固定次系数界及群和仅 $p^2-1$ 项给出：对每一固定紧的上半平面盘，全部 $g_i|\gamma$ 在盘上 $\ll p^{C}$（常数可依盘），并且整个标准基本域上至多 $p^C\max(1,|j|)$。直接看权十二乘积：抽去 $\Delta$ 的一个尖极，余项由固定次卷积系数 $(p(n+1))^{O(1)}$ 乘 $|q_T|^{n/p}$ 的和控制，$\Delta/q_T$ 在基本域有正下界。全部矩阵搬运、圆分共轭只置换 $\alpha$ 和单位根。有限位由整展开的特征多项式给 $g_i$ 整于 $\mathbf Z[j]$（允许先取全部满级及圆分共轭）。在 $|j|_v>1$ 的位，由任一尖的整 Tate 展开有 $|g_i|_v\le |j|_v$。特别对 $\sum c_i g_i$，其中 $c_i\in\mathbf Z$、至少一项，得到对原点的界
$$
 h\!\left(\sum c_i g_i(R)\right)
 \le h(j(F))+\log\max(1,\sum_i|c_i|)+O_d(\log p).                  \tag{CM.3}
$$
系数共同乘整数无需引入任何有限位坏分母。

## 3　两个真实 CM 点的全位 Taylor 系数

记 $z=j-j_0$，$a_{i,h}(P_\sigma)$ 是 $g_i$ 在 $P_\sigma$ 的 $z^h$ 系数，$h\ge0$、$\sigma=0,1$。它们属于固定域 $K$，两点的系数按二次共轭对应。所有复嵌入皆满足
$$
               |a_{i,h}(P_\sigma)|\le p^C C_d^{h+1}.                 \tag{CM.4}
$$
选 $j_0$ 周围避开 $0,1728$ 的固定闭复盘，将其稍扩后固定一个到上半平面的逆支 $\tau(j)$；所有水平 $p$ 标记在这盘上仅用不同但常值的矩阵斜作用，适用上节固定紧盘界。Cauchy 系数估计给 (CM.4)，盘及半径与 $p,i,h$ 无关。

再令 $L_d=|j_0(j_0-1728)|\ne0$。全部有限位的统一整性为
$$
    p^h h! L_d^h\,a_{i,h}(P_\sigma)\in\mathcal O_K .                 \tag{CM.5}
$$
具体取模函数
$$
 G_{i,h}=p^h [j(j-1728)]^h\, (d/dj)^h g_i .
$$
它在所有 $j$ 有限的特征零点正则。在 $0,1728$ 上，若 $j-j_*=t^e$ 乘一个局部单位，作 $h$ 次 $d/dj$ 降低局部阶至多 $eh$；所乘因子正能补足。其余有限点无分歧。每个尖上 $d/dj=(q_T\,dj/dq_T)^{-1}q_T d/dq_T$，前因子是整 Laurent 级数（首项 $-q_T$），而 $q_T d/dq_T$ 在 $q_T^{1/p}$ 的整系数环内只需乘 $p$ 清分母。故 $G_{i,h}$ 的全级共轭都有整 Laurent 展开。取全部共轭的单首多项式，系数是仅在无穷有极的整展开模函数，依 $j=q_T^{-1}+744+\cdots$ 的最高次逐次相减得 $\mathbf Z[\zeta][j]$，再取圆分共轭即可。代入固定整数 $j_0$ 给 $G_{i,h}(P_\sigma)$ 整，除以 $h!$ 的 Taylor 规范正给 (CM.5)。此处没有假设 $p$ 处 CM 点为普通或 $j$ 在特殊纤维于该点不分歧。

## 4　全核的小子式与原点分离

曲线 $X$ 的 $j$ 映射只在 $0,1728,\infty$ 分歧，两个有限分歧指标至多 $3,2$。Riemann–Hurwitz 给 $2g(X)-2\le\mu/6$。取任一 $t\ge1$ 使 $\mu-2t-1>\mu/6$。特别 $t=\lfloor p/\sqrt{\log p}\rfloor$ 对充分大 $p$ 适用。$\deg(\mathscr L(-tP_0-tP_1-R))>2g-2$，故其 $H^1$ 为零；实际 $R$ 不在两个 $P_i$ 中，所以在两点至少 $t$ 阶消失的完整线性系求值于 $R$ 满射。可先在 $\overline{\mathbf Q}$ 作此论证，再用特征零域基变换。因 $P_0,P_1$ 是一对有理共轭，本线性系定义在 $\mathbf Q$，存在一条有理截面在 $R$ 非零。

为在上述存在性同时控制高度，固定 $K$ 的整基。对 $0\le h<t$ 只在 $P_0$ 写 $\sum_i c_i a_{i,h}(P_0)=0$，由 $c_i\in\mathbf Q$ 自动包括另一点。每行乘 (CM.5) 的因子并取两个整基坐标。得到至多 $2t$ 行的有理整数矩阵。由 (CM.4) 和固定整基上两个嵌入与两坐标的等价，各项绝对值至多
$$
           \exp\!\left(O_d(t\log(pt)+\log p)\right).
$$
令秩为 $s\le2t$，选 $s$ 个独立行和列及非零子式 $D_0$。对每个非枢轴列分别用 Cramer 将它表示为这些基列的组合，再乘 $D_0$。这些整数核向量各支撑至多 $s+1$ 项，且张成整个有理核（若 $s=0$ 即用标准基）。Hadamard 给每条
$$
           \log\max(1,\sum |c_i|)\ll_d t^2\log(pt)+\log p .
$$
这里没有取模曲线全部空间的大行列式，也没有假设某个任取的短解避开 $R$：因为这些短向量张成全核，且已证明同一线性系在 $R$ 无基点，至少一条给 $\Phi=\sum c_i g_i$ 且 $\Phi(R)\ne0$。这是实际选定的一条截面，供下文同时用于所有素数。

在 §1 的每个好位，$\Phi$ 整于 $\mathbf Z[j]$，在该 étale 正规模型的局部环内整且正则：正规环等于其分式域中对自己的整闭包。其在相应 CM 圆盘中的 Taylor 系数因此在局部整数环。由于特征零的前 $t$ 项严格为零，有 $v_q(\Phi(R))\ge t\,v_q(j(F)-j_0)\ge t e_q$。不必反除 $D_0$，故任意整除所选 Cramer 子式的素数也保相同估值。将 $K$ 上绝对局部度归一求和，非零数 $\Phi(R)$ 满足
$$
 t\!\!\!\sum_{q\ {\rm 如}\ \S1} e_q\log q
 \ \le h(\Phi(R))
 \ \le 6p^2\widehat h(G)+O_d(t^2\log(pt)+\log p).
$$
末式用 (CM.3) 和原 $h(j(F))=6p^2\widehat h(G)+O_d(1)$。代入上述 $t$ 得 (CM.1)。

## 5　标量余支

R1396 (AN.1) 已给 $c=1$ 时不同时满足 $q\equiv1\bmod p$ 和完全分裂于 $H$ 的质量 $O_d(p)$；在同时满足这两条并为本原的素数上质量 $\gg_d p^2$，而任一项 $e_q\log q\ll_d p^{3/2}$。完全分裂于 $H$ 蕴含分裂于 $K$，$q\equiv1\bmod p$ 且 $p$ 大避免所有固定坏位及 $p$ 本身。因此从这批本原素数中扣除 (CM.1) 后质量仍 $\gg_d p^2$，留下的不同素数至少 $\gg_d\sqrt p$ 个。在每个留下的素数，标量 Frobenius 的行列式为 $q\equiv1\bmod p$，故正是 $\pm I$。

更具体，$A$ 在分裂好素数 $q=\mathfrak q\bar{\mathfrak q}$ 普通，固定最大整环 $\mathcal O_K$ 作用的 Frobenius 是生成 $\mathfrak q$ 或其共轭的 $\pi_{\mathfrak q}\in\mathcal O_K$，$\pi_{\mathfrak q}\bar\pi_{\mathfrak q}=q$；这是 CM 在好分裂处理想 $q$ 的 Frobenius 描述，见 [J. S. Milne，*Complex Multiplication* (2020)，Theorem 8.1(a)–(b)、Remark 8.6(a)，pp.66–69](https://jmilne.org/math/CourseNotes/CM.pdf#page=66)。本例也可直接核对：全部 $\mathcal O_K$ 自同态在 $K$ 定义，故于分裂的 $q$ 在 $\mathbf F_q$ 上专化；Frobenius 与它们交换。$K$ 在特殊纤维 endomorphism 代数中的中心化子仍是 $K$，而其整环已最大，故 Frobenius 属于 $\mathcal O_K$；它的次数就是二次范数 $q$，所以生成 $\mathfrak q$ 或其共轭。标量 $\pm I$ 正给 $\pi_{\mathfrak q}\equiv\pm1\bmod p\mathcal O_K$。换一个生成元的号使其同余一，共轭也同余一。射线类域的 Artin 判别给 $\mathfrak q,\bar{\mathfrak q}$ 均完全分裂于模 $p$ 射线类域。作为整数范数的直接后果，写 $\pi_{\mathfrak q}=\pm1+p\alpha$，$\alpha\in\mathcal O_K-\mathbf Z$，于是 $q=|\pi_{\mathfrak q}|^2\ge dp^2/4$。这里没有给这种变化射线类域的分裂素数在一个变化邻项中的总质量上界；标量分支及原 Serre 结论仍待处理。全文纸证。