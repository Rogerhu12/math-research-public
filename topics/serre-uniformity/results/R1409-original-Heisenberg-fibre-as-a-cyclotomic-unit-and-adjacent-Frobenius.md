# R1409　原 Heisenberg 第二提升的圆分单位、逐相邻素位的同一 Frobenius 等式

取 R1408 的充分大同指标原完幂，$d=19,43,67,163$，$H=\mathbf Q(A_d[2])$，$\epsilon=\epsilon_d$，$J=\mathbf Q(\sqrt{-d},\zeta)$，$E=H(\zeta_d)$，$\zeta=\zeta_p$。保 R1366 的同一三标记、固定全单位 $\alpha=\lambda(-Q),\beta=1-\alpha$ 和 $x=\lambda([p]Q)=\alpha^{c_0}U^p,\ 1-x=\beta^{c_0}V^p$。写 $a^p=\alpha,\ b_0^p=\beta$，以及
$$
 D_\zeta(z)=\prod_{k=1}^{p-1}(1-\zeta^kz)^k,\qquad
 \rho=\prod_{j=1}^{d-1}\prod_{k=1}^{p-1}
           (1-\zeta^k\zeta_d^{\,j/p})^{d k\epsilon(j)}.              \tag{CB.1}
$$
$j/p$ 在模 $d$ 中取。$\rho$ 是 $\mathbf Q(\zeta_{dp})$ 的显式全单位，因为每个根的阶恰为 $dp$，$\Phi_{dp}(1)=1$。它的 $p$ 次幂类来自 $J$ 的 $\epsilon\omega^{-1}$ 线，且对充分大 $p$ 非零。$c=1$ 时 R1402 的原中心纤维 $e_P$ 切出的扩张，在 $E(\zeta)$ 上恰为加 $\rho^{b/p}$；$b$ 是 R1408 (BL.3) 的同一个标量。故原全部循环商的指定**第二次**提升同时成功当且仅当 $b=0$。固定 $\rho$ 在所有 $p$ 位同时为 $p$ 次幂恰当且仅当 $p\mid B_{p-2,\epsilon}$。该数被 $p$ 整除时固定线本身给小域的非平凡、处处未分歧且在 $p$ 全分裂的扩张；还需 $b\ne0$ 才是原点的非平凡纤维。

R1133 §11 的 universal 根积与 R1155 §1 的两步根作用已给 (CB.3) 未取基点比之前的函数模型；R1147/R1177 另处理原椭圆有限矩的 proper 提升与 syntomic 方向。本篇在同指标的原三尖曲线按 R1402 的 $(B_0,P_0)$ 取同一根积的比，识别 R1408 的固定域 Bloch 线与原第二连接，再得小域实际根扩张和所有相邻正一位的同标量式。$h\mapsto\zeta h$ 是对几何点的正 Kummer 坐标，交换子号在下文按映射作复合核定。

## 1　原 Bloch 标量在真正有限 Kummer 域的等式

Calegari–Garoufalidis–Zagier，*Bloch groups, algebraic K-theory, units, and Nahm's conjecture*，Ann. Sci. ENS 56 (2023)，Theorems 1.2、1.7，(8)–(9)，Proposition 2.5、其证明 (26) 及 Theorem 2.11（五项关系），给从 $\mathcal B(E)/p$ 到 $(E(\zeta)^\times/E(\zeta)^{\times p})^{\omega^{-1}}$ 的单射 $R_\zeta$。对固定 $E$ 可除固定的 $6|\Delta_E||K_2(\mathcal O_E)|$ 的素因子；再除 R1408 的有限格指数、$p\mid [E:\mathbf Q]$ 及 $p$ 在 $E$ 的分歧。此时 $\mu_p(E)=1$，$\operatorname{Gal}(E(\zeta)/E)=\Delta\simeq\mathbf F_p^\times$。原文的 modified Bloch 群与本处 $p>3$ 的规范相同。该映射还定义在模 $p$ 外积边界为零的符号组合，兼容五项关系；不需先让组合的**整**边界为零。[作者正式版 pp. 384–386、393–398](https://math.uchicago.edu/~fcale/papers/CGZ.pdf)

对 R1408 的 $C=[x]-c_0^2[\alpha]$ 与 $\mathcal G_d=d\sum_j\epsilon(j)[\zeta_d^j]$，后者的各 $p$ 次根已在 $E$，其 $\Delta$-逆角色代表正是 (CB.1)，因 $\sum_j\epsilon(j)=0$ 归一常数消去。改变 $\zeta\mapsto\zeta^t$ 后重排因子，指数模 $p$ 乘 $t^{-1}$；$\zeta_d\mapsto\zeta_d^h$ 则给 $\epsilon(h)$。$\mathcal G_d$ 是 R1408 的固定有限指数符号线生成元，单射保证 $[\rho]\ne0$。这些变换也使 $[\rho]$ 在 $\operatorname{Gal}(E(\zeta)/J)$ 下不变，用素于 $p$ 次数的范数除以次数即在 $J^\times/J^{\times p}$ 唯一下降。资料并未要求 $R_\zeta$ 与 Chern 类比较的未定比例用于不同的两边，本篇两边用完全相同的 $R_\zeta$。

在 $L=E(\zeta,a,b_0)$ 有准确关系
$$
 \frac{D_\zeta(a^{c_0}U)\, D_\zeta(1)^{c_0^2-1}}
              {D_\zeta(a)^{c_0^2}}=\rho^b
                      \quad\bmod L^{\times p}.                        \tag{CB.2}
$$
这里 $b$ 取任一整数提升，并保原 $p$ 次根而非任意独立重标。具体看原文在 universal Kummer 域先证明的等式也足够：取 $\mathcal K=E(\zeta,\sqrt[p]{E^\times})$，$L\subset\mathcal K$。在 $L^\times/L^{\times p}$ 限制到 $\mathcal K$ 的核由 $E^\times$ 在 $L$ 的像生成，这是 $\mathcal K/L$ 的 Kummer 定义。$\alpha,\beta$ 模 $p$ 独立，固定素于 $p$ 次数扩域保独立，故 $[L:E(\zeta)]=p^2$，并有一组 $\Delta$ 提升固定 $a,b_0$（$[E(a,b_0):E]=p^2$ 且与 $E(\zeta)$ 线性无交）。上述核为 $\Delta$ 平凡型，而 (CB.2) 两侧的比通过 $k\mapsto tk$ 都在 $\omega^{-1}$ 型，故 universal 等式已经是 (CB.2)。这一步保留了缩回有限域时可能出现的核。

## 2　把 $c=1$ 的符号确认为原带基点盖

在 $L$ 上写 R1402 的原阿贝尔盖为 $u^p=t/\alpha,\ v^p=(1-t)/\beta$，删 $t=0,1,\infty$，保 $B_0=(1,1),\,P_0=(U,V)$。再添
$$
                        h^p=D_\zeta(au)/D_\zeta(a).                   \tag{CB.3}
$$
$1-\zeta^k au$ 在此开曲线上都是单位，故这是有限 étale 盖，$B_0$ 上指定 $h=1$。在几何点坐标上取
$$
 X:(u,v,h)\longmapsto(\zeta u,v,(1-au)h/(b_0v)),\qquad
 Y:(u,v,h)\longmapsto(u,\zeta v,h).
$$
点映射满足 (CB.3)，因为 $D_\zeta(\zeta z)/D_\zeta(z)=(1-z)^p/(1-z^p)$；$X^p=Y^p=1$，且 $XYX^{-1}Y^{-1}$ 把 $h$ 乘 $\zeta^{-1}$。这里须保证盖**几何连通**：若右边在几何阿贝尔盖的函数域中为 $p$ 次幂，则其 $p$ 个连通分支被中心轮换。$X$、$Y$ 与中心交换，于是在这些分支组成的正则 $\mathbf Z/p$ 集上二者都只能作平移，交换子应作用平凡，与中心轮换矛盾。因此其几何次数为 $p^3$、群为指数 $p$ 的二生成两步群（$p$ 奇，中心及两生成元均阶 $p$）。原 R1402 §2 的特征商 $\Gamma/\overline{\Gamma^p[\Gamma,[\Gamma,\Gamma]]}$ 刚好阶 $p^3$，故两者有同一几何核。指定 $B_0$ 上相同基点后，唯一带基点同构下降到 $L$，没有把原 $s_B$ 的算术 IA 作用改成线性作用。

在 $c=1$ 可取 $c_0=1$ 与唯一原 $U,V$，对 (CB.3) 在 $P_0$ 特化，$h$ 的 $p$ 次幂正是 (CB.2) 左边。以 $h\mapsto\zeta h$ 取中心坐标，$e_P|_L$ 因而是 $\rho^b$ 的 Kummer 类；若以有序交换子 $[X,Y]$ 为一，指数取反。此比较也确定小域，不只在扩域后判零：$E(\zeta)/J$ 次数素于 $p$；$L/E(\zeta)$ 的 Kummer 对偶在 $\Delta$ 上为两份 $\omega$，而 $\epsilon\omega^2|_\Delta=\omega^2$。故从 $H^1(\mathbf Q,\mathbf F_p(\epsilon\omega^2))$ 限制到 $L$ 的核为零，先由 $[E(\zeta):\mathbf Q]$ 素于 $p$ 限制，再由 inflation–restriction 的 $\operatorname{Hom}_\Delta(\omega^{\oplus2},\omega^2)=0$。反向从 $J$ 的 Kummer 根及 $\epsilon\omega^{-1}$ 特征，得到其上同态按 $\epsilon\omega^2$ 变换，并唯一延为 $\mathbf Q$ 的相应 $H^1$ 类（商群次数素于 $p$）。因此两条全局类及其小域扩张在所选中心坐标上一致，原第二提升的充要式随 R1402 §3 而得。即使这个箭头通过，后续更高连接仍须逐一处理。

## 3　固定单位在临界 $p$ 位的充要式

任选 $E$ 的 $p$ 位（未分歧），先到 $E_w(\zeta)$，$\pi=\zeta-1$，$v_\pi(p)=p-1$。写 $t_j=\zeta_d^{\,j/p}$，其剩余非一。把 (CB.1) 除去真 $p$ 次幂常数 $\prod_j(1-t_j)^{d\epsilon(j)p(p-1)/2}$。剩下是主单位；在 $\bmod \pi^{p-1}$ 的截断环特征 $p$，置 $l=\pi-\pi^2/2+\cdots$ 截至次数 $p-2$，则 $\exp(kl)=(1+\pi)^k$ 在该截断中成立。对 $m\ge1$、$m\le p-2$，展开
$$
 \log\left(\frac{1-t_j\exp(kl)}{1-t_j}\right)
 =-\sum_{m=1}^{p-2}\frac{\operatorname{Li}_{1-m}(t_j)}{m!}
                        k^m l^m\quad\bmod l^{p-1}.
$$
这里负整数阶 $\operatorname{Li}_{1-m}(t)=(t\partial_t)^{m-1}t/(1-t)$ 是有理函数，等式可先对不定元按 $t$ 展开再代入单位。再按 (CB.1) 的 $k$ 权求和，$\sum_{k=1}^{p-1} k^{m+1}$ 仅 $m=p-2$ 非零，值 $-1$。在剩余域 $\operatorname{Li}_{3-p}(t)=L_2(t)/(1-t^p)$，由幂级数系数按模 $p$ 分组；$(p-2)!\equiv1$。因 $l^{p-2}\equiv\pi^{p-2}$，得到已除去真 $p$ 次幂的 $\rho'$ 满足
$$
 \rho'\equiv1+dS_d\pi^{p-2}\pmod{\pi^{p-1}},\qquad
 dS_d=-d\epsilon(p)\bar\tau\,B_{p-2,\epsilon}/(p-2)                \tag{CB.4}
$$
于剩余域。右边是 R1408 §4 同一标记与 Gauss 和；此处用了截断形式对数，没有把收敛 $p$ 进 $\log(\zeta)=0$ 当形式变量。

若 $dS_d\ne0$，主单位不可能是 $p$ 次幂：单位之 $p$ 次幂若剩余为一，则原单位剩余为一，二项式给其 $p$ 次幂至少在 $U_p=1+\pi^p\mathcal O$。若 $dS_d=0$，类已在 $U_{p-1}$；在商模 $p$ 次幂中，$U_{p-1}/U_p$ 为平凡 $\Delta$ 型，$U_p/U_{p+1}$ 为 $\omega$ 型，且 $U_{p+1}\subset (\mathscr K^\times)^p$（$\mathscr K=E_w(\zeta)$，对数在 $U_2$ 与 $\pi^2\mathcal O$ 之间同构，乘 $p$ 达 $\pi^{p+1}\mathcal O$）。两层均无 $\omega^{-1}$，而 $[\rho]$ 始终属 $\omega^{-1}$。所以此时它确实是当地 $p$ 次幂。$J$ 位及 $E(\zeta)$ 位间的当地次数素于 $p$，结论下传。$\rho$ 在非 $p$ 位为单位，取 $p$ 根给未分歧扩张，因主单位上 $p$ 次幂可逆。小域 $J$ 的相应类经素于 $p$ 的 $E(\zeta)/J$ 限制不会消去任何非零惯性 $p$ 像，故此未分歧性也下传。当 (CB.4) 为零，$J$ 的非平凡固定根扩张于是处处未分歧且所有 $p$ 位全分裂，无需假设 $e_P\ne0$。若此数非零，上述计算给出实际非零本地类，原 $c=1$ 的 $e_P$ 在 $p$ 位分裂则迫 $b=0$，与 R1408 的 Coleman 读数相合。

## 4　同一相邻分母每个完全分裂位的实际读数

仍限 $c=1$。取 R1396 中 $q\mid B_{(p+1)/3}$、$q\equiv1\bmod p$ 且 $q$ 在 $H$ 全分裂的任一好位，除去固定有限个 $q$（对大 $p$ 与 $q\equiv1\bmod p$ 亦自动相离）。取同一个 $q$ 上几何标记和剩余 $\zeta$；R1396 §2 给 $[p+1]Q=O\bmod q$，故 $(U,V)=(\zeta^i,\zeta^j)\bmod q$，$\alpha,\beta,1-x,x$ 均为单位。定义
$$
 \alpha^{(q-1)/p}=\zeta^{A_q},\qquad
 \beta^{(q-1)/p}=\zeta^{B_q}\quad\bmod q.
$$
令 $f$ 为所取 $E(\zeta)$ 位的剩余次数，$f\mid [E:\mathbf Q]$，$p\nmid f$。原几何点移动沿 $h\mapsto\zeta h$ 的 Frobenius 值给
$$
       \rho^{\,b(q^f-1)/p}
          =\zeta^{\,f(A_q j-B_q i)}
                \quad\text{于同一 }\mathbf F_{q^f}^{\times}.          \tag{CB.5}
$$
该式没有从三尖未分歧性直接假定基点作用平凡。实际在 $a,b_0$ 上记算术 Frobenius 为 $\sigma$，其幂数分别是 $A=fA_q,\ B=fB_q\bmod p$。它固定 $u,v,\zeta$ 的定义；将 (CB.3) 原函数系数施 $\sigma$ 必给 $\sigma h=F_A h$，其中
$$
 F_A(u,v)=v^{-A}\prod_{k=0}^{A-1}
                         \frac{1-\zeta^k a u}{1-\zeta^k a}.
$$
因为两边 $p$ 次幂相同，且在原基点都等于一。$A$ 选 $0,\ldots,p-1$；加 $p$ 的差由全因子乘积恰抵消。在目标约化点取特定根 $h_i=\prod_{k=0}^{i-1}(1-\zeta^ka)/b_0^i$。这确满足 (CB.3)，且参与的因子都是单位，因 $\alpha,\beta$ 均为单位。Frobenius 移动点的 $h$ 坐标除原 $h$ 坐标等于 $\sigma(h_i)/(F_A(\zeta^i,\zeta^j)h_i)$。两个矩形边乘积由
$\prod_{k<i}(1-\zeta^{k+A}a)/(1-\zeta^ka)
=\prod_{k<A}(1-\zeta^{k+i}a)/(1-\zeta^ka)$
完全相同，余因子是 $\zeta^{Aj-Bi}$。此算来自整单位式与 $q\ne p$ 的 étale 根扩张，故确计算原纤维的未分歧特化。由 §2 全局等式得到 (CB.5)。

特别若 $b=0$，则所有这些原始或非原始相邻位同时满足 $(i,j)$ 与 $(A_q,B_q)$ 的行列式为零；若 $b\ne0$，各位用同一固定圆分单位及同一个 $b$ 检验。R1396 给其中本原的不同 $q$ 有 $\gg_d\sqrt p$ 个，R1400 还给真正同一条线的质量上界。本式不假定这些已知相邻素数在另一有限扩张中均匀分布，因而不据此宣告这列素数不存在。全文纸证，无数学程序。