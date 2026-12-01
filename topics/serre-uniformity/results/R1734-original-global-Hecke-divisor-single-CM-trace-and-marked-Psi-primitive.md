# R1734　原全同源对应的双次数 $p+1$ 截面、单 CM 二类迹与标记 $\Psi$ 原函数

2026-12-01。用 R1486、1498、1651、1682–83、1693/99、1727、1730、1732 的同一原物理图。$p=6k-1\equiv11\bmod12,\ p>37,\ q=p+1,\ a=q/3,\ h=q/2,\ m=(p-1)/2=3k-1$。源、靶各记 $F_i:b_i^3+v_i^3=1$，取 $Q_i=(1,0)$，$\omega_i=dv_i/b_i^2$（**底曲线**微分）。$\gamma^3=-4v_0^2,\ v_0^2=-108$ 属于原 R1486 短式；$\omega_0=dU/(2V)$ 是那一篇 $E_0$ 的底曲线微分，与纤维 $\omega_f$ 及本篇的 $\omega_i$ 不同。以下允许先作包含原满六标记及相位的有限未分歧基变 $W$。只在原饱和共同根的合并行上于 $I$ 内除 $p$。

## 1. 原对应与两个标记的椭圆除子

R1486.(8–9) 的四次满射影三挠再盖在 $F_i$ 上是可分无歧盖；在有向 Weil 分支上，遗忘的四元群是 $\operatorname{PSL}_2(\mathbf F_3)$ 中的正规 Klein 四群（三条二二分组的核），模二点基仍全保留。改变一套源六标记以此群中的元素，同时改变商的搬运标记，靶的改变仍在同一四群：有向 Weil 配对的固定行列式修正通过 $\mathrm{GL}_2(\mathbf F_3)$ 共轭，而此四群在 $\mathrm{PGL}_2(\mathbf F_3)=S_4$ 中正规。中心 $[-1]$ 对射影三线与二点皆平凡。故真正的带循环 $p$ 核对应下降为两张上述 Fermat 曲线间的对应 $\Gamma$；也可以先在满六曲线上作迹，再沿这一同变性下降。源、靶投影在特征零一般点各有 $q$ 个点，反向是实际对偶及原定 tame 回程。R1730.(1–3) 在源 CM 邻域给出全部 $q$ 个不同标记靶 $P_C(z)$，故取在乘积中的像后一般次数仍为 $q$，没有把不同核带来的重数去掉。下文的源靶允许在两个不同 Weil 分支上，不把两张图的短式符号强行认同。

由光滑曲线的有限态射对微分的迹，$T\omega_t=(\pi_s)_*(\pi_t)^*\omega_t$ 全纯，包含所有尖；例如在分歧点可用逐幂局部参数迹证明没有新的极。因此 $T\omega_t=c\omega_s$。取 $\zeta=\zeta_3$，R1730 给 $v_s(\zeta z)=\zeta v_s(z)$，而 $F(v_t^3)-\zeta z v_tG(v_t^3)=0$ 的全部标记根就是 $\zeta^{-1}v_C(z)$（$b_i$ 均在常项一支）。在这个非空特征零圆盘，左侧作为微分的拉回乘 $\zeta^{-1}$，右侧乘 $\zeta$。故 $c=0$。特别由 R1730.(1) 及 $v'_C=-b_C^2g_C^2$，
$$
 \sum_C g_C^2=\sum_C\lambda_C^2=0                                              \tag{1}
$$
在该盘为字面特征零等式。源点的除子类映射 $P_s\mapsto [\sum_C P_C-qQ_t]$ 到 $\operatorname{Pic}^0(F_t)=F_t$ 的不变微分拉回恰为此迹；特征零非恒曲线映射可分，故为常数。取 $z=0$，整点类专化到零，且由 $v\mapsto\zeta v$ 固定。这个椭圆自同构以 $Q_t$ 为原点，非恒等三阶，$1-\zeta$ 的核被 $3$ 杀；素于 $p$ 挠在形式群中为零。遂得
$$
 D(P_s)=\sum_C[P_C]\sim q[Q_t].                                                \tag{2}
$$
反向用对偶同一论证，$D^\vee(P_t)\sim q[Q_s]$。两边对整条光滑射影曲线按除子类延拓，包括特征零分歧纤维的实际重数。

于是 $\Gamma$ 属于 $\left|\,\mathcal O(qQ_s)\boxtimes\mathcal O(qQ_t)\,\right|$。确实扣去两拉回后，在每条竖纤维上的线丛平凡，由纤维上 $H^0$ 恒一维及评价映射，从源曲线拉回；再于任意横纤维用反向 (2) 即平凡。等式也给实际乘积上的整截面（整体单位除外）。取两完整曲线的光滑整模型，将一般纤维的截面在自由 $W$ 模的两组 Riemann–Roch 基上清分母并取本原，特殊乘积几何不可约，故差异至多是一整条竖纤维的倍数，已由本原归一去掉。

在每一 $F_i$ 写
$$
 x=\frac v{1-b}=\frac{1+b+b^2}{v^2},\qquad y=\frac{1+b}{1-b},
 \qquad 3y^2=4x^3-1,\qquad \omega=-dx/y.                                     \tag{3}
$$
二者仅在 $Q$ 有极，首项 $3v^{-2},6v^{-3}$。对 $j\in\{0,2,3,\ldots,q\}$ 取 $j=2d+3\epsilon,\ \epsilon=0,1$ 的唯一非负表示，$L_j=x^d y^\epsilon/(3^d6^\epsilon)$。这些函数由极阶给出整个 $\mathcal L(qQ)$ 的整基：依序消最高系数后，未消的单极系数须为零（乘 $\omega$ 取全留数，或用属一曲线唯一的 Weierstrass 缺数是 1）；常项再单独取。特殊纤维同基，故无指数损失。

一般源纤维有唯一椭圆函数
$$
 W_D\sim v_t^{-q}(1+\mathfrak a(P_s)v_t+O(v_t^2)),\qquad
          \operatorname{div}W_D=D(P_s)-qQ_t .                                  \tag{4}
$$
这里 $\sim$ 指完整 Laurent 首两项如列。$\mathfrak a$ 就是整双次数截面上 $L_{q-1}(P_t)$ 与 $L_q(P_t)$ 两个系数的比：$L_q$ 自身没有下一槽，因 $xv^2=1+b+b^2$ 只含 $v^3$。分母作为 $\mathcal O(qQ_s)$ 的截面在一般纤维的零除子恰为 $D^\vee(Q_t)$。因此 $\mathfrak a$ 在源上的总极阶至多 $q$，且只在有某核之商为原 $Q_t$ 的地方可能有极，包括实际标记。在特征零，这些普通有限模点对应于导子 $p$ 的 CM 曲线：从极大阶的 $j=0$ 曲线倒取度 $p$ 核，$p\equiv2\bmod3$ 惰，无一核为极大阶稳定，所得乘子阶正为 $\mathbf Z+p\mathcal O_{\mathbf Q(\sqrt{-3})}$（在 $p$ 处由指数 $p$ 子格、在其余处相同）。全部源尖正则。

对于源上的任一导数 $\partial$，在一般特征零靶上对
$$
    (\partial W_D/W_D)\,(x_t/3)\,\omega_t
$$
取全留数。在 $Q_t$，(4) 给 $\partial\mathfrak a$；各简单 $P_C$ 给 $-(x_C/3)\omega_t(\partial P_C)$。故在一般点、从而作为全域有理微分，
$$
        T\alpha=-d\mathfrak a,\qquad \alpha=-(x_t/3)\omega_t .                  \tag{5}
$$
此证明不须选复周期、Weierstrass $\zeta$ 的准周期或任一个单独核的对数。

## 2. 单 $Q$ 的全部整主部及指定饱和读数

保 R1732 的 $B_0=p[ X^a]F$、$\tau=vG/F_{<a}$。对该文的任一整 $J(z)=\sum_{i=0}^N c_i z^i,\ N+1<p$（本节实际使用 $N\le h+2$），令 $\Pi_J=\mathrm{pp}_{v<0}\sum_i c_i\tau^{-i-1}/(i+1)$。其在 $Q$ 的唯一 Mittag–Leffler 遗漏量是
$$
  r_J=\operatorname{Res}_Q\Pi_J\omega_t
     =\sum_i\frac{c_i}{i+1}[\tau^i]F(v(\tau)^3)^2 .                            \tag{6}
$$
等式只用严格低于 $v^q$ 的同一安全整窗。以 (3) 的 $L_j$ 从高到低消去 $\Pi_J$ 的 $j\ge2$ 负项，取常数项规范为基中的 $L_0$ 系数零，得只在 $Q$ 有极的整有理函数 $f_J$。所有 $L_j\omega_t$ 在全曲线仅有一个可能的极，因而在 $Q$ 留数为零。$\omega_t(0)=dv$，所以未消的首负项恰为 $r_J/v$：$f_J$ 的主部等于 $\Pi_J-r_J/v$。这一步保留 (6)，未从 $\Pi_J$ 的三 CM 留数和为零推出各项为零。

任一在靶 $b(0)=1$ 盘有整展开 $u(v)dv$ 的微分，沿原移动源的迹在 $z$ 坐标有
$$
         \sum_C u(v_C)v_C' \equiv \frac p{B_0}[v^{p-1}]u(v)\pmod{p^2}.         \tag{7}
$$
详证：对于任一整正则函数 $V(v)$，其迹模 $p^2$ 的变参部分恒为零。事实上 R1732.(3) 前的 Newton 式对任意整 $V$ 均给 $-p[v^{q-1}]V'\bar L_z$；$\bar L_z=B_0^{-1}([A/G]_{<q}-zv)$ 的含 $z$ 项读 $[v^{p-1}]V'=0\bmod p$。故能整积分的正则项之导数迹皆为零模 $p^2$。对 $u$ 从次数 0 至 $2p-2$，恰 $v^{p-1}$ 这一项缺整原函数，由 R1730.(4–6) 的 $(\sum v_C^p)'/p$ 得 $p/B_0$。次数 $i\ge2p-1$ 的逐根项由 $v'_C=-b_C^2g_C^2$ 有赋值至少 $(i+2)/q>1$；总和属未分歧整 Tate 环，故实际系数逐一在 $p^2$。对所有 $i$ 的和在此盘收敛。这给 (7) 且与 $C_{\rm abs}$ 的取根和外系数线性均分清。

在 $Q$，
$$
  \alpha=-\frac{1+b^{-1}+b^{-2}}{3v^2}\,dv,\qquad
  [v^{p-1}]\alpha/dv\equiv-e_p,\qquad e_p=\frac16\binom{2a}{a}\in W^\times . \tag{8}
$$
确 $q=3a$，在 $X^a$ 窗 $(1-X)^{-1/3}$ 给 $\binom{2a-1}a$，$(1-X)^{-2/3}$ 给零（模 $p$ 指数分别 $2a-1,a-1$，且 $a$ 偶）。$\alpha-d(v^{-1})$ 整正则。故 $df_J+r_J\alpha$ 与 $d\Pi_J$ 有同一负部，二者之差在 $[v^{p-1}]$ 槽给 $-e_pr_J$（整正则函数的导数在此槽为 $p$ 的倍数）。R1732.(6) 和 (7–8) 因而给
$$
 \alpha_J=df_J+r_J(1+p e_p/B_0)\alpha,\qquad
   T\alpha_J\big|_{\rm disk}\equiv J(z)dz\bmod p^2 .                         \tag{9}
$$
因 $\Pi_1=v^{-1}$ 的迹导数为一，(7–8) 给 $T\alpha=(1-pe_p/B_0)dz$，所以补项确为上述正号。靶 $\alpha_J$ **仅在原 $Q$** 可有至多 $N+2$ 阶极，其余两个 CM 点、所有尖均正则。由 (5) 真实全局原函数取为
$$
  {\cal H}_J(P_s)=\sum_C f_J(P_C)-r_J(1+pe_p/B_0)\,\mathfrak a(P_s),
  \qquad d{\cal H}_J=T\alpha_J .                                               \tag{10}
$$
和式是对应函数域的真迹。它只在 $D^\vee(Q_t)$ 可有极，极阶逐点有界于 $(N+1)D^\vee(Q_t)$。这是一条实际的特征零有理原函数公式。以同一源尖减其值可取常数规范；对微分读数不改变任何首位。

R1732.(5–6) 锁定实际 $J=J_\pm^{\rm tot}=-\widehat K_\diamond{\cal J}_\pm+p\widetilde G_{\star,\pm}^{\rm rat}$，保 R1683 真临界/上尾与 R1699 两低次数整列。以这两个 $J$ 代 (6–10)，在指定有理根把原 whole 向量的各整项合并，于 $I$ 内对完整 $(\partial_z{\cal H}_{J})(z)$ 除 $p$，即原 $N_y$；同时仍可用相同的 $p\delta D$ 测父文同一导数线。对 (1672.2) 的 $t=l$ 或 $l+1$，未包含在两个分离端的实际 $\Omega_{H_v}$ 必须按原权加入；不把两端本身一概放进 $\mathcal M$。P2/P3 仍按 R1732 的整 Hasse 迹与全节点同一个 $\chi$ 限制同一 $r$。这里新增的是上述完整 $N,D$ 能留在一个标记 CM 的全域二类微分上，及强制而可算的 $r_J e_p/B_0$；单独 $e_p$ 的单位性并非 $r_J$ 或 $N_y$ 的非零。

求 $\mathfrak a$ 的原函数还须消掉微分看不见的 $p$ 倍指数。记 (8) 的本地特征零积分
$$
 {\cal Z}(v)=v^{-1}+\sum_{j\ge1}a_{j-1}v^j/j,\qquad d{\cal Z}=\alpha .
$$
$a_i$ 整，非零的 $j\equiv-1\bmod3$，在 $v_C$ 的赋值 $1/q$ 上全和收敛。由 (5)，$\mathfrak a=-\sum_C{\cal Z}(v_C)$ 加一常数；$z=0$ 时零集由三阶作用保持，积分各项的字符非平凡而 $\mathfrak a(0)=0$ 也由 (4) 及 $3\mid q$ 得，故常数为零。对 $p\nmid j$ 的整正则原函数用 (7) 证明中更强的整函数**迹差**为零模 $p^2$。$j=p$ 项真为 $a_{p-1}\operatorname{Tr}v_C^p/p$；$j=2p$ 因 $2p\equiv1\bmod3$ 没有，而对 $j\ge3p,\ p\mid j$ 有 $\lceil j/q\rceil-v_p(j)\ge2$（$v_p(j)\ge2$ 时用 $j\ge p^{v_p(j)}$）。负一次项的迹差为 $z\bmod p^2$，见 R1732.(6)。遂得该标记**有理函数本身**
$$
                  \mathfrak a\big(P_s(z)\big)
                        \equiv -(1-pe_p/B_0)z\pmod{p^2}.                       \tag{11}
$$
这不单从 (5) 的模 $p^2$ 导数及一个零值作积分。

## 3. 全域特殊纤维与原 $\Psi$ 的标记运输

记 $\mu'$ 为实际**反向**普通相对 Frobenius 在这套闭标记上的三次因子，准确为 $v_s=\mu' v_t^p,\ b_s=b_t^p$。它由 R1498.(MC.5) 的同一反向 $\rho_{\rm dual}$ 给 $\mu'=\rho_{\rm dual}^4$：短式 $L_i=3b_iv_i,\ M_i=\epsilon_i(1-2v_i^3)$，$L_s=\rho_{\rm dual}^4L_t^p,\ M_s=\rho_{\rm dual}^6 M_t^p$，在反向靶 $Q_t$、源 $Q_s$ 同时取值先锁 $\epsilon_s=\rho_{\rm dual}^6\epsilon_t^p$，因此 $v_s^3=v_t^{3p}$，而 $b_s/b_t^p$ 在 $Q$ 为一。此处不要求把反向的 $\rho_{\rm dual}$ 等于任一未标记十二次根。

本原截面特纤维精确是前向及反向相对 Frobenius 两图之和，各重数一：在稠密普通开集可分别用相对 Frobenius 核及对偶构造这两图；前、后图的双次数是 $(1,p)$ 和 $(p,1)$，总和已耗尽一般纤维的 $(q,q)$，故无额外竖/横或其余一维分量。两图包括 R1498 的实际 tame 相位，不要求在 SS 处有 ordinary lift。特别 $L_q(P_t)$ 的系数在源的模 $p$ 一般点非零，作为线丛截面的零除子恰为 $qQ_s$；从而 (4) 的比在普通一般点整，$\overline{\mathfrak a}\in\mathcal L(qQ_s)$。这是对完整乘积特纤维的极界，并非只从 (11) 的缩放盘猜约化。

可在普通一般点对 (5) 作微分迹的约化。前向图拉靶微分为零；反向图的对偶化迹为相对 Cartier。这里不需要把不可分的**函数迹**用作微分迹：用本原截面与 (5) 中相同的靶留数，反向图局部方程 $V^p-v_s/\mu'=0$，对源微分后的对数极项是 $-\mu'^{-1}dv_s/(V^p-v_s/\mu')$。将靶系数展开于唯一几何根处，留数恰取 $V^{p-1}$ 所在 Cartier 槽，局部单位的对数导数正则。前向图因相对 Frobenius 在源微分为零。故按相对 Cartier 的约定保留外标量，在整个函数域
$$
       d\overline{\mathfrak a}=\frac{e_p}{\mu'}\,\omega_s .                     \tag{12}
$$
具体 $\alpha$ 只在 $Q$ 有二阶极且留数零，Cartier 于是处处全纯；其在反向 $Q$ 的常数正是 (8) 的 $-e_p$。$b_t^{-2p}=b_s^{-2}$ 与 $\mu'$ 的导数尺度给 (12)。所用的是特征零留数恒等在一般整点的约化，或等价的局部对偶化迹计算；没有在 SS 约化普通分裂。

这一个 $p$ 阶 primitive 可直接在 (3) 的实际曲线上写出。令
$$
 I(x)=3^{-m}\sum_{j=0}^m\binom mj4^j(-1)^{m-j}\frac{x^{3j+1}}{3j+1},\quad
 c_x=4^{(2p-1)/3}\frac{(-1)^m m!}{\prod_{j=0}^m(3j+1)},\qquad
 {\cal T}=\frac{c_x x^{2p}-I(x)}{y^p}.                                       \tag{13}
$$
所有分母为单位（$p\equiv2\bmod3,\ 3m+1<2p$）。若 $4\beta^3=1$，则由部分分式
$\sum_{j=0}^m(-1)^{m-j}\binom mj/(j+u)=(-1)^m m!/\prod_{j=0}^m(u+j)$，取 $u=1/3$ 得 $I(\beta)=c_x\beta^{2p}$。因为 $I'=3^{-m}(4x^3-1)^m=y^{p-1}$，在该点 $I-I(\beta)$ 对 $x-\beta$ 至少 $m+1$ 阶、对局部 $y$ 至少 $p+1$ 阶；$(x^{2p}-\beta^{2p})$ 对 $y$ 更高。因此三处 $y=0$ 分母完全消去，$d{\cal T}=-dx/y=\omega_s$。在 $Q_s$，$x^{2p}/y^p$ 有准确 $p$ 阶极且 $c_x$ 单位，而 $I/y^p$ 在此正则。其余点无极。$v_s\mapsto\zeta v_s$ 使 $x\mapsto\zeta x,\ y\mapsto y$，$\mathcal T$ 乘 $\zeta$；从 (4) 和靶的逆三阶作用，$\mathfrak a$ 亦乘 $\zeta$。故
$$
              \overline{\mathfrak a}=\mu'^{-1}e_p\,\mathcal T .                 \tag{14}
$$
确实 (12) 之差是 $p$ 次幂，极阶 $\le q$ 迫其根在 $\mathcal L(Q_s)$，即常数；该三阶角色消掉常数。

最后说明这真接到之前的标记 primitive 而不是另选同一微分的常数倍。取 (3) 上的整同构 $\iota:F_s\to E_0$，
$$
 U=\gamma x,\quad V=c_y y,\quad c_y^2=-3v_0^2,\qquad
             \iota^*\omega_0=-\frac{\gamma}{2c_y}\omega_s .                    \tag{15}
$$
$\iota(Q_s)=O$。R1061/R1275 的 $\tau_0=\Psi/\delta$ 满足 $d\tau_0=\omega_0$，只有 $O$ 处至多 $p$ 阶极，归一为反演奇。因 $[-1]$ 在 (3) 的坐标为 $(x,y)\mapsto(x,-y)$，(13) 同为奇；两个 primitive 之差仍由同一极界为常数，再由奇性消掉。故 $\mathcal T=-(2c_y/\gamma)\iota^*\tau_0$。$\iota$ 是 (15) 的同构；R1486.(7) 下降物理 Weierstrass 族所用 $(U,V)=(\gamma b_sv_s,v_0(b_s^3-v_s^3))$ 则是三同源及平移，送 $Q_s$ 到 $(0,v_0)$。两条箭头在正文分列，没有把旧 $\Psi$ 的其它槽擅自搬到三同源的另一点。

(11) 是缩放 CM 解析盘的真正首 $p$ 位，而 (14) 是源 proper 曲线上带 $Q_s$ 的全域特殊纤维。后者作为有理函数在 $Q_s$ 有 $p$ 阶极；两种约化取在不同模型/尺度，不可在 (14) 直接代 $v_s=0$。式 (9–10) 与 R1732 的指定 $N,D$ 保留全部整外因子。在这些全域约束下尚未证明原有理共同根处的指定楔积非零。

## 4. 在另外两个真实 CM 标记读回原 $e,K_4$

式 (15) 在 $v_s=0,\ b_s=\zeta,\zeta^2$ 处给 $U=0,\ V=\pm v_0$，正是 R1061 的两 CM 点。取 $V=+v_0$ 所在一支，并写原 R1076 参数
$$
 Z=(1-V/v_0)/2
   =\frac{(v_0-c_y)-(v_0+c_y)b_s}{2v_0(1-b_s)},\qquad
 \sigma_M=-\gamma\mu'/(2c_y e_p).
$$
$Z$ 在 $b_s=(v_0-c_y)/(v_0+c_y)$ 有简单零，在 $F_s$ 则因 $v_s^3=1-b_s^3$ 而为三阶；$\overline{\mathfrak a}^3,\overline{\mathfrak a}^6$ 均在 $b_s$ 的不变子域。R1061 §21 与 R1076.(4–13) 给原 $\mathscr T(Z)=-2v_0(\Psi/\delta)^3$，它是次数准确 $p$ 的固定多项式，保最高 $Z^p$ 项。合 (14–15) 有 $\mathscr T(Z)=-2v_0\sigma_M^3\overline{\mathfrak a}^3$，故
$$
 e=\frac{k\delta^2}{2}\sigma_M^3[Z^k]\overline{\mathfrak a}^3,\qquad
 K_4=-\frac{k\delta^3}{40}\sigma_M^6[Z^k]\overline{\mathfrak a}^6
                              -\frac{2v_0 e}{\delta^2}.                       \tag{16}
$$
这是同一原 $\Gamma$ 的单一系数比在实际 CM 三挠处的两个短读数，另一端 $-Q$ 对应 $Z=1$ 并按 R1076.(3–5) 反射。这里的 $Z$（目标标记的旧商参数）与 $z$（真正 Hensel 源盘）分别定义，未从 $z=0$ 的初始斜率推 (16) 中的短系数。即使该对应已同时给出 (9–11) 的实际整 $N_y$ 与 (16) 的实际 $e,K_4$，两者的指定非零仍待证明。

来源复核：R1061 §6–8 的 $\Psi$ 奇性、唯一 $p$ 阶极及其加法律；R1076.(1–13) 原 $Z$、最高 $Z^p$ 补偿与短两读数；R1275 §2 的 $d(\Psi/\delta)=\omega_0$；R1486.(5–10) 实际满二与射影三标记；R1498.(MC.2,5,7) 的真实普通相位及 fine 节点；R1699.(12,17–20)、R1730、R1732 的原整输入与回程。全文纸证。