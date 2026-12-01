# R1771　Gaussian 参数所含原坏素的全导子高读数及同一整数的乘积界

续 R1767、R1769。$K=\mathbf Q(i)$，$A_D:y^2=x^3-Dx$，$D$ 为非零有符号平方自由整数，$R=\operatorname{rad}|D|$。沿用 R1769.(4) 的实际全导子横坐标迹 $B_D\in K$ 和 §3 的正整数 $g_D$。给定 $p>37,\ p\equiv3\bmod4,\ p\mid D$。若 $p\nmid g_D$，则在 $L=\mathbf Q(A_D[p])$ 上原 $V=(\mathrm{ad}^0_{\rm anti} A_D[p])^\vee(1)$ 单位全部被本位非零读到，$\mathrm{Cl}(L)[p^\infty]^\chi=0$，射影域 $M$ 没有 $\mathrm{ad}^0 A_D[p]$ 类群商。对给定的任意全局同构 $F[p]\simeq A_D[p]$，其相容提升的最高整层恰为
$$
 \min\!\left\{\min_{q:\,v_q j(F)<0}v_p(-v_q j(F)),\
              \left\lfloor v_p(j(F)-1728)/2\right\rfloor\right\}.       \tag{1771.1}
$$
空集取无穷，$v_p(0)=\infty$。有限值还给下一层不可能。故把 R1769 的 Gaussian 好素例外与本篇**坏素处上述类群、本位单位或最高整层有一项实际不成立**的素数合在一起，全部不同素数之积仍整除原 $g_D\ll R^{3/2}\log(2R)$。在本篇坏素即使 $j(F)$ 整，(1) 的第二项仍可有限。

## 1　同一全局整塔的好参照

写 $D=pD_0$。取 $p^{1/4}>0$，$G_K$ 上记 $\theta(g)=g(p^{1/4})/p^{1/4}$。以切向 CM 嵌入取好曲线 $A_{D_0}$ 的剩余角色 $\gamma_0:G_K\to k^\times$，$k=\mathbf F_{p^2}$，$e=p^2-1$。其在 $p$ 的惯性满 $k^\times$。$[\ ]$ 表 Teich 提升。因为 $\gamma_0^{p+1}=\bar\omega$ 且有理二次域 $\mathbf Q(\sqrt{-p})$ 是第 $p$ 圆分域的二次子域，$i\in K$ 给
$$
              \theta^2=[\gamma_0]^{e/2}.
$$
$\theta$ 在 $p$ 的惯性恰为满四次。$p$ 驯惯性循环，选 $\epsilon=\pm1$ 使 $\theta|_I=[\gamma_0]^{\epsilon e/4}|_I$。$\xi=\theta[\gamma_0]^{-\epsilon e/4}$ 全局二次、在 $p$ 未歧。两因子在复共轭下均变为逆，故 $\xi^c=\xi$。由 $G_{\mathbf Q}=G_K\rtimes\langle c\rangle$ 将其延为有理二次角色。对应带符号平方自由参数 $l$ 有 $p\nmid l$，因为 $K_p/\mathbf Q_p$ 未歧。取 $A_g=A_{D_0l^2}$ 为原微分短式，在 $p$ 好；$\gamma_g=\gamma_0\xi$。$e/4$ 是偶数，故 $[\gamma_g]^{e/4}=[\gamma_0]^{e/4}$。

选 $t^4=p/l^2$，以 $(x,y)\mapsto(t^2x,t^3y)$ 把 $A_g$ 送至 $A_D$。在 $G_K$ 上 $g(t)/t=\theta/\xi=[\gamma_g]^{\epsilon e/4}$。以 R1769 §1 同一切向约定，实际整 $p$ 进 CM 角色满足
$$
       \rho_D=\rho_g[\bar\rho_g]^{-\epsilon e/4}.                       \tag{1771.2}
$$
$1-\epsilon e/4$ 与 $e$ 互素（它是奇数且与 $e/4$ 互素），(2) 对 Teich 部分为自同构，对主单位为恒等。因此两个角色到每一有限层的核相同。复共轭不属 Cartan，故对 $\mathbf Q$ 而言线性域也逐层相同。射影域亦然，因为 (2) 对任一有理剩余标量的 Teich 因子在 $\mathbf Q_p^\times$（$e/4=(p-1)(p+1)/4$，甚至该因子为一），故标量的逆像保持。下文总在同一实际 $L,M$ 工作。原 $V$ 在好参照 Cartan 下的两个角色为
$$
       [\gamma_g]^a,\quad [\gamma_g]^{a'},\qquad
       a=e/2+2,\quad a'=e/2+2p,\qquad 0<a<a'<e .                       \tag{1771.3}
$$
此为 $V$ 的角色；原反 Cartan $W$ 须取与 $\mu_p$ 的对偶。离 $p$，$\rho_g$ 的有限惯性取值在 $\mu_4$，因为在 $K$ 上四次扭的基 CM 角色在局部单位取 $\mu_K$ 值。(2) 在其每个单位滤过子群上只作互素幂，所以原 Hecke 导子逐处相等，包括 $2$。在 $p$，好参照的 Hecke 特征无有限导子，扭因子 $[\gamma_g]^{-\epsilon e/4}$ 驯四次，得到原始全导子
$$
                         \mathfrak f_D=(p)\mathfrak f_g.                \tag{1771.4}
$$
这里在 $p$ 处区分有限 Hecke 特征与 $p$ 进实现的代数型。

## 2　原坏导子横坐标迹除一次 $p$

取 $\mathfrak f_g=(f)$，选 $\Lambda_g=\Omega_g\mathcal O_K$，取 $\Lambda_D=(\Omega_g/t)\mathcal O_K$，所以两原周期统一；改变生成元至多乘全局单位。$S=\xi_g(\Omega_g/f)$，$P=\xi_g(\Omega_g/p)$，$P_0=[f^{-1}\bmod p]P$。记 $H_g$ 是满 $\mathfrak f_g$ 的 R1769 实际射线轨，$H'=[p^{-1}\bmod f]H_g$。$H'$ 与 $H_g$ 相差一个 $\mu_4$ 倍点：模 $f$ 的单位由 $\mu_4$ 与好 Hecke 角色的归一乘子唯一相乘（R1769 §1）。因此以 $H'$ 代 $H_g$ 在以下平移函数和 Robert 单位中只将输入乘一真单位，并在横坐标前乘该单位的固定幂；相应的好 Euler 单位是同一全 Cartan 轨内的元素，或改变 $\Omega_g$ 的许可生成元。

完整 CRT 用好角色先规范模 $f$ 的代表。每个模 $pf$ 的单位对除以对角 $\mu_4$ 后，由 $R_0\in H_g$ 及 $y\in k^\times$ 唯一标记：若理想由 $a_0$ 生成，先乘好有限符号使 $\psi_g((a_0))\bmod f$ 成为标准射线乘子，$y=\psi_g((a_0))\bmod p$。每个 $R_0$ 下的 $y$ 均遍历一次。实际坏角色在这两坐标再同乘 $[y]^{-\epsilon e/4}$，这是全局 $\mu_4$ 值。对 $A_g[pf]$ 的生成元 $\xi_g(\Omega_g/(pf))$ 作 Bézout 分解，两个分量确为 $[p^{-1}\bmod f]S$ 和 $P_0$。$\mu_4$ 中 $u$ 的横坐标作用为 $u^{-2}$。由 (4) 及 R1769.(4) 得特征零恒等式
$$
 B_D=t^2\sum_{y\in k^\times}[y]^{e/2}\sum_{R_0\in H'} x_g(R_0+[y]P_0).
                                                                         \tag{1771.5}
$$
此处点上 $[y]P_0$ 只依 $y\bmod p$；用 Teich 作形式计算时取真实局部 CM 作用。原导子满轨的点均逐个计入。

取 R1765 §1 的整 Teich 参数 $T$，并令 $T$ 的线性项等于 $z=\int\omega_g$ 的线性项。令 $\varpi=T(P_0)$，则 $v_p(\varpi)=1/e$。特征零形式恒等 $z([\lambda]T)=\lambda z(T)$ 对全部 $\lambda\in\mu_e$ 成立，故 $z(T)=T+O(T^{e+1})$，此处只比较有限阶，并不把挠点代入加性对数。$H'$ 的点为非零、阶素于 $p$，在 $p$ 的好模型上均避开 $O$。令
$$ X(T)=\sum_{R_0\in H'}x_g(R_0+T)=\sum_{j\ge0}c_jT^j. $$
平移所得幂级数在好模型上整，且系数在 $K_p$，因为真满轨和 $T$ 均定义在 $K_p$。代入 (5) 作有限 Teich 正交，精确留下 $e/2+ke$ 的槽。因 $v_p(t^2)=1/2$，得到
$$
 \frac{B_D}{p}\equiv e\,\frac{t^2\varpi^{e/2}}p\,c_{e/2}\pmod{p}
                                                                         \tag{1771.6}
$$
于含这些元素的局部整环，前面的比例是单位；下一项在除以 $p$ 后估值至少一。另一方面 $C'B_D/R$ 是 R1769 的真 $K$ 整数，$p>37$ 且 $R/p$ 为 $p$ 单位，故
$$
                       p\nmid g_D\quad\Longleftrightarrow\quad
                       \bar c_{e/2}\ne0 .                               \tag{1771.7}
$$
$p$ 在 $K$ 惰，所用整除是两整基坐标同时整除。

## 3　好导子的真实 Euler 单位，保原反射与完整高层

以 $\mathfrak f_g$ 的上述生成元、同一好 CM 曲线及 $P_0$ 的 Cartan 轨，取 Rubin Def.8.1/Th.7.22 的整 Euler 单位 $\eta=\Lambda(P_0)$。其平移集合采用 $H'$，如 §2 所述取同一轨的周期生成元并在 $p$ 扭输入作相应共轭即可。若 $b\equiv1\bmod 6\mathfrak f_g$、$b\equiv i\bmod p$，则 $(b,6p\mathfrak f_g)=1$。对形式 $z$ 微分两次，R1767 §2 的 Robert 除子公式给
$$
 \frac{d^2}{dz^2}\log\Lambda(z)
    =12\sum_{Q\in H'}\bigl(b^2x_g(Q+bz)-Nb\,x_g(Q+z)\bigr).
$$
这是好基模型同一微分；$E_2^*=0$，$bQ=Q$。由 $a=e/2+2<e$、$a(a-1)$ 为 $p$ 单位、$i^a=-1$，在特征零逐项比较后得到
$$
 a(a-1)[T^a]\log(\Lambda(T)/\Lambda(0))
       =12(b^a-Nb)c_{e/2},\qquad b^a-Nb\equiv-2\bmod p.                \tag{1771.8}
$$
式中 Teich 参数与 $z$ 在该窗的系数字面相等，因此没有误用超出半径的形式 $\log$。

为验证真正局部 Kummer 类，取 $\mathbf Z_p[C]$ 中投影到 (3) 两个共轭 Teich 角色的幂等元 $E_\chi=\sum h_y[y]$。$h_y\in\mathbf Z_p$，故对整形式单位 $U(T)=\Lambda(T)/\Lambda(0)$ 可用整二项幂组成 $\prod_y U([y]T)^{h_y}$，这里形式变量上 $[y]T=[y]_{\rm Teich}T$。在特征零形式对数中，正交性消去所有次数不是 $a,a'\bmod e$ 的项；最小留下的项为 $a$，其系数是 (8)。原幂等元增广为零，$\Lambda(0)$ 的常数准确消去。故在 $\varpi$ 的实际完备域，(7) 成立时 $E_\chi\eta$ 的首项深度恰 $a$（整数二项幂与模 $p$ 的真全局单位投影相容）。$\mu_p$ 对应深度 $p+1$，且角色 $\gamma_g^{p+1}$ 与 (3) 不同。若一个主单位是 $p$ 次幂，取其根的深度 $d$: 当 $d<e/(p-1)=p+1$ 时幂的深度为 $pd$，当 $d\ge p+1$ 时幂的深度至少 $p(p+1)>a$。因 $p\nmid a$，上述实单位不是局部 $p$ 次幂。

Dirichlet 在这个满二面 Cartan 标记的 $V$ 上仍仅有一份，反射交换两轴、固定维一，因此其全局单位模 $p$ 的该整块局部单射；这是对完整 Kummer 商，不把任意 $p$ 次幂在 $U_a/U_{a+1}$ 的投影误用作已定义的全商。Rubin Cor.9.8 于同一好曲线的实际 $L=K(A_g[p])$、完整 Euler 单位 $\eta$，给 $\mathrm{Cl}(L)[p^\infty]^\chi=0$。如 R1765 §4，$M$ 的 $W$ 未歧商若存在，唯一 $p$ 理想因 $W^\Delta=0$ 完全分裂。其上拉至 $L$ 的 Kummer radical 为原 $V$，类群消失迫由真单位给出，本位单射与全分裂矛盾。$\epsilon_K$ 方向由 $h(K)=1$ 排除。这里反射对偶及圆分扭已在 (3) 使用。

## 4　原曲线本位有限层与全部真实标记

$A_D$ 在 $p$ 的实际半稳定缺陷为四（原极小短式中 $v_p(D)=1$，$\Delta=64D^3$）。任一 $F[p]\simeq A_D[p]$ 的 $F$ 潜好，因潜乘法给稳定线而 (2) 的剩余惯性不可约。在一个共同的 Galois 好扩域、绝对分歧指数至多 $12<p-1$（R1765 §5）上，Raynaud 全忠实性将原标记延为有限平坦同构，(带下降的)特殊 $\operatorname{Lie}$ 相同。$p>3$ 时椭圆自同构对原点切向忠实，故两端具有相同的四阶 tame 缺陷，$F$ 的特殊 $p$ 群又同为超奇异。

置 $\nu=\lfloor v_p(j(F)-1728)/2\rfloor$。R1743.(3),(13) 的实际有限 Honda 比较给 $F[p^n]\simeq E_0[p^n]$ ($n\le\nu$)，这里 $E_0/\mathbf Q_p$ 是同 tame 下降的 $j=1728$ 零截面。$E_0[p]\simeq A_D[p]$，两者都是同一本地好 Gaussian 曲线的四次扭。在 $G_{K_p}$ 上选择同一切向嵌入，它们的整 CM 角色之比取 $\mu_4$ 值。若剩余同构配到共轭轴，则好参照的两个惯性角色之比 $\gamma_g^{p-1}$（阶 $p+1$）属于 $\mu_4$，不可能。因此两个整角色在 $G_{K_p}$ 上相等（$\mu_4$ 的约化单射）。两端在 $G_{\mathbf Q_p}$ 上是由该轴所得的同一有理诱导表示：可在非分歧二次系数扩张后直接取两共轭根空间，或在一维 $K_p$ 上对交换元的半线性因子用 Hilbert 90。标量乘 $p$ 幂即可把有理交织调为非零剩余，而剩余绝对不可约迫它为整同构。Schur 逐层减去标量再除 $p$ 使每个指定的局部模 $p^n$ 标记均可对齐。若 $\nu<\infty$，在 $\nu+1$ 层 $F$ 本地不落任何非裂正规化子，因而确不可能与 $A_D$ 同标记。

$F$ 的每个潜乘法 $q\ne p$ 则如 R1765 §6：$p^n$ 整除 $-v_qj(F)$ 时除去二次标量后惯性平凡，多一层在达到最小者处出现本原幂幺项。其它有限位的潜好惯性首差为余边界。所以在 $n<\min(\nu,s_T)$，原指定标记的首差在 $G_M$ 上处处未歧、本位为零。§3 两伴随型类群商都消失，余边界校正可将原标记升一层。反向由上述任一达到最小的地方给出。这证 (1)，且未排除 $p\mid g_D$ 的深支、也未由有限的 $\nu$ 排除整数 $j$ 的非 CM 曲线。

## 5　整数 $j$ 非 CM 候选的实际接触深度

再设 $p\nmid g_D$、$j(F)$ 整且 $F$ 非 CM。对每个 $q\ne p$，两曲线均潜好，联合的惯性像有限且阶素于 $p$，每个高分歧子群上的不变量维数在模 $p$ 前后相等（群平均）。故原同模给相同的 Artin 导子指数，包含 $q=2$ 的 Swan 项。$q=p$ 时两端都是同 tame 四阶缺陷，在异特征 Tate 模上无惯性不变量且 Swan 为零，两导子指数皆二。因而
$$ N(F)=N(A_D)=N=4N\mathfrak f_D\ll R^2 . $$
第二个等号是原有理 CM 新型的导子–判别式公式，末界由 R1769.(3)。所有 $q\mid N$ 在两曲线上均为加性，故新型 $a_q=0$，包括 $q=p$。

置 $B=\lfloor(N/6)\prod_{q\mid N}(1+1/q)\rfloor$，为 $\Gamma_0(N)$ 权二的 Sturm 界。必有好素 $q\le B$ 使 $a_q(F)\ne a_q(A_D)$：否则由共同的好坏 Euler 递推，两个原有理权二新型的所有 $m\le B$ Fourier 系数相同，推出相等，从而两曲线 $\mathbf Q$ 同源，与非 CM 矛盾。$\nu$ 必有限且指数 $p^\nu$ 源于同一原全局标记，故
$$ p^\nu\le 4\sqrt q\le4\sqrt B\ll R\sqrt{\log(2R)}.                 \tag{1771.9}$$
最后可由 $\prod_{q\mid N}(1+1/q)\le\sum_{m\mid\operatorname{rad}N}1/m\le1+\log N$ 得出。特别若 $p^2>4\sqrt B$，已有的模 $p$ 同构迫 $\nu\ge1$，故 $\nu=1$；R1743 §6 的真四阶下降给 $v_p(j(F)-1728)=2\nu+1=3$。当 $|D|=p$ 且 $p$ 充分大时总满足该数值窗；仍需 $p\nmid g_D$。R24 的一次模 $p$ 比较只给一次 $p$ 界，这里使用 (1) 的实际高层排除本位赋值至少五的候选。

来源为 [Rubin，AWS §§7–9](https://swc-math.github.io/notes/files/99RubinCM.pdf)，以及 R1743、R1765、R1767、R1769 已付的同模型比较。