# R1420　非实邻元零纤维的精确原始质量与两个 CM 射线条件

仍取 R1336–1337 四个 $d=19,43,67,163$，$M=M_d:y^2=x^3+(3d)^3$，真整生成元 $G$，$A=A_d$，$K=\mathbf Q(\sqrt{-d})$，$H=\mathbf Q(A[2])$。给充分大的素数 $p\equiv5\bmod6$，在 $K$ 惰性，设原同指标 $B_p(G)=Z^p>1$，且 R1366 (TU.5) 的全局单位标量 $c=1$。R1393 已将同指标剩余进一步限于 $p\equiv-1\bmod12$（部分 $d$ 还更严）；本篇的局部论证只需上述 $p\equiv5\bmod6$。定
$$
 K_0=\mathbf Q(\zeta),\quad \mathcal O_0=\mathbf Z[\zeta],\quad
 \pi=1+2\zeta,\quad \beta=(p+\zeta)/\pi,\quad
 u=N\beta=(p^2-p+1)/3,\qquad \zeta^2+\zeta+1=0 .
$$
在 $M$ 上取实际作用 $[\zeta](x,y)=(\zeta x,y)$。

本篇取 $[\beta]G$ 约化至 **原点** 的有限位，其局部深度为 $e_q$。R1418 取同一 $\beta$ 的两个非零 $\pi$ 挠点。本篇从零纤维给一批同时满足下列条件的不同有理素数：

* $q$ 在 $K_0$ 与 $H$ 完全分裂，$q\equiv1\bmod p$，$\operatorname{Frob}_q(A[p])=\pm I$；
* 在产生该纤维的指定 $K_0$ 位，$\operatorname{Ann}_{\mathcal O_0}(\bar G)=(\beta)$，有理点 $\bar G$ 的阶**恰为** $u$，真正的 CM Frobenius $\varpi_{M}$ 满足 $\varpi_M\equiv1\bmod\beta$；
* $q\ge c_d p^3$。它在 $K$ 模 $p$ 的射线类域完全分裂；$K_0$ 中指定的 $q$ 上素理想在模 $(\beta)$ 的射线类域完全分裂，其共轭对模 $(\bar\beta)$ 同样成立。

这些素数的总质量 $\sum e_q\log q\gg_d\varphi(u)\gg_d p^2/\log\log(3p)$，并实现 $\gg_d p/(\sqrt{\log p}\log\log(3p))$ 条不同的 R1400 原 Fermat 剩余斜率，因而至少需要这么多不同素数。两种射线条件施加在同一个有理素数，未取得相反的数量或质量界。

## 1　各个 CM 子理想的分母总量

$\mathcal O_0/(p+\zeta)=\mathbf Z/(p^2-p+1)$，由 $\zeta\mapsto-p$ 得到；故 $\mathcal O_0/(\beta)$ 的加法由 $1$ 生成，阶为 $u$，这个商环就是 $\mathbf Z/u$。特别 $(\beta)$ 的理想因子格与正整数 $u$ 的除数格同构，$\tau((\beta))=\tau(u)$，其理想 Euler 函数为 $\varphi(u)$。例如 $p=-1+3j$ 即给 $p^2-p+1=3(1-3j+3j^2)$，所以 $3\nmid u$。

永远除去一固定有限集 $S_d$，含 $6d$、坏约化、固定扭微分与 R1396 §2 所列各固定基点的坏位、$j_0(j_0-1728)$ 以及 $[\pi]G$ 约至 $O$ 的固定素数；可以增大这个集合而不依 $p$。对理想 $J\mid(\beta)$ 取任一生成元 $\gamma_J\in\mathcal O_0$。对 $w\nmid S_d$，若 $[\gamma_J]G$ 约至 $O$，记 $e_w(J)=v_w(t_M([\gamma_J]G))>0$（$t_M=-x/y$）；否则取零。固定曲线上单位 endomorphism 保持深度。令
$$
 L(J)=\frac12\sum_{w\nmid S_d}e_w(J)\log Nw
       =NJ\,\widehat h(G)+O_d\big((\log(2NJ))^{C_d}\big).            \tag{NR.1}
$$
等式的归一由 $h(x([\gamma_J]G))=2NJ\widehat h(G)+O_d(1)$ 得到：每个好分母位满足 $-v_w(x)=2e_w(J)$，而绝对高度在 $K_0$ 上的权为 $\log Nw/2$。在两个复嵌入，原点的极由 David 定理给 $\log^+|x([\gamma_J]G)|=O_d((\log(2NJ))^{C_d})$。确实写 $\gamma_J=a+b\zeta$ 时 $|a|+|b|\ll\sqrt{NJ}$，同一线性形式仅用固定的 $G,[\zeta]G$ 与两周期，非零来自 $G$ 非挠。固定坏位另在足够深的形式盘上作固定整数倍 $[B]$，用 $\log([B\gamma_J]G)=\gamma_J\log([B]G)$；原点附近的深度至多 $O_d(1+v_w(\gamma_J))$，盘外分母已有定界。上述各 $w$ 均含入多对数误差。该证明在 $J$ 的所有因子上统一。参见 R1418 §1 及 [S. David, *Minorations de formes linéaires de logarithmes elliptiques*, 1995, Théorème 2.1, 印刷 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf)。

若 $e_w((\beta))>0$，则 $[p+\zeta]\bar G=O$。若 $q$ 惰于 $K_0$，对有理 $G$ 取 Frobenius 共轭得到 $[\pi]\bar G=O$，与删去的固定集矛盾。分裂 $q$ 的两个位若都贡献也给同一矛盾。故每个出现的 $q$ 在 $K_0$ 分裂，且只一个 $w$ 贡献，记 $e_q=e_w((\beta))$。$p\equiv2\bmod3$ 自身惰于 $K_0$，所以 $q\ne p$。每个子理想的分母位也属于总纤维，因为 $J\mid(\beta)$。

## 2　精确原始部分

给总纤维的每个位 $w$，令 $I_w=\operatorname{Ann}_{\mathcal O_0}(\bar G)$。它是 $(\beta)$ 的理想因子。$e_w(J)>0$ 当且仅当 $I_w\mid J$，并且在此条件下
$$
      e_w(J)=e_w(I_w)+v_w(J/I_w).
$$
这里 $w$ 是分裂好位，$q\ge5$，整形式对数在完整深度 $\ge1$ 的域等距，作用在对数上的乘数是所取嵌入中 $J/I_w$ 的生成元。对 (NR.1) 作理想 Möbius 反演。常数 $e_w(I_w)$ 只有 $I_w=(\beta)$ 留下；对于 $D=(\beta)/I_w$，赋值项的卷积 $\sum_{J'\mid D}\mu(D/J')v_w(J')$ 当 $D=w^a,\ a\ge1$ 时为 $1$，其余为零。这可由素幂差分 $a-(a-1)=1$ 及每个不同素因子的常数卷积 $1-1=0$ 直接见到。因此所有非原始残差的绝对总量至多 $\frac12\sum_{w\mid(\beta)}\log Nw\le\frac12\log u$。原始总质量为
$$
 \frac12\sum_{I_w=(\beta)}e_q\log q
 =\varphi(u)\widehat h(G)+O_d\big(\tau(u)(\log(2p))^{C_d}\big).       \tag{NR.2}
$$
这里 $\sum_{J\mid(\beta)}\mu((\beta)/J)NJ=\varphi(u)$。$\tau(u)=u^{o(1)}$，$\varphi(u)\gg u/\log\log(3u)$（可用 R1295 引的 Rosser–Schoenfeld 1962 的 Euler 函数界，或由 Mertens 乘积取到 $\log u$、大于 $\log u$ 的素因子至多 $\log u/\log\log u$ 个立即推出）。在原始位，$\mathcal O_0\bar G$ 恰为 $\mathbf Z/u$ 加法群，故 $\operatorname{ord}(\bar G)=u$。$q$ 在 $K_0$ 分裂，$\varpi_M\in\mathcal O_0$ 是该好普通实际模型的 Frobenius，其范数为 $q$，固定 $\bar G$ 给 $\varpi_M-1\in(\beta)$。此时指定的 $w$ 与 $(\beta)$ 互素：若 $w\mid(\beta)$，$\varpi_M\equiv1\pmod\beta$ 与 $\varpi_M\in w$ 矛盾。因此 $(\varpi_M)$ 对模 $(\beta)$ 的射线是主类；此处 $(\varpi_M)=w$：其范数是 $q$，而 $q$ 次 Frobenius 在所取纤维上微分为零，故 $\varpi_M$ 在指定微分嵌入落于 $w$。

## 3　原三标记的全部读数与同一标量 Frobenius

取 R1396 (AN.2) 的原 $E_0:Y^2=X^3+1$，$P$ 为 $G$ 经 $\sqrt{3d}$ 扭同构后的标记。$[\pi]Q_i=P$，$\lambda=(1+Y)/2$，$\mu=1-\lambda$。在 $H$ 中的真根满足
$$
 U_i^p=\lambda([p]Q_i)/\lambda(-Q_i),\quad
 V_i^p=\mu([p]Q_i)/\mu(-Q_i),\quad t_i=U_iV_i .
$$
固定总纤维的指定 $w$，在容纳 $K_0,H$ 和扭同构的任一共同延拓中比较；在 $S_d$ 外均未分歧。因为 $[p+\zeta]Q_i=[\beta]P$，点 $[p]Q_i$ 和 $[-\zeta]Q_i$ 的形式差恰有深度 $e_q$，所有 $i$ 同时如此。$[\zeta]$ 保持 $Y$ 及 $X^3$，所以在三个基点 $[-\zeta]Q_i$ 的 $\lambda,\mu,X^3,\lambda/\mu$ 常数值分别等于 $-Q_i$ 的原常数值。在这三个固定非尖基点，R1396 §2 的四个导数
$$
 D\lambda=3X^2/2,\quad D\mu=-3X^2/2,\quad
 D\log X^3=6Y/X,\quad D\log(\lambda/\mu)=3X^2/(2\lambda\mu)
$$
都是单位，$D=2Y\partial_X+3X^2\partial_Y$，扭微分的变化也为单位。故每个 $H$ 位在上式的未分歧共同延拓读到
$$
 v(U_i^p-1)=v(V_i^p-1)=v(t_i^p-1)=v((U_i/V_i)^p-1)=e_q.            \tag{NR.3}
$$
原 $q$ 在 $K_0$ 分裂，且每个 $H$ 位都可与指定 $w$ 同时延拓：这里 $H$ 是 $S_3$、唯一二次子域 $K=\mathbf Q(\sqrt{-d})\ne K_0$，两 Galois 域线性无交。添 $\sqrt{3d}$ 亦只作未分歧延拓。故 (NR.3) 确供所有需要的 $H$ 位使用。

R1396 §1 给 $U=U_0,V=V_0$ 模根单位乘法独立、$h(U_i)+h(V_i)\ll_d p$、$\prod t_i=1$，三循环轮换 $t_i$，稳定 $a_i=X(Q_i)$ 的换位交换 $U_i,V_i$。若 $q\not\equiv1\bmod p$，选一个三次域 $\mathbf Q(a_i)$ 的剩余次数一或三位；$3\nmid p-1$，故 $t_i$ 在该位约化为一。若 $q\equiv1\bmod p$ 而 $H$ 的 Frobenius 为三循环，三个剩余 $t_i$ 在 $\mu_p\subset\mathbf F_q$ 相同，乘积一迫它们为一；若为换位，取其固定 $i$ 便有 $U_i/V_i$ 剩余为一。所有这些固定数均非一；(NR.3)、$q\ne p$ 及其 $O_d(p)$ 高度界使不合格 $q$ 的**总质量**至多 $O_d(p)$，与 R1396 §2 的逐类分配完全相同。

余下的 $q$ 在 $H$ 完全分裂，故在 $K$ 分裂，并且 $q\equiv1\bmod p$。$[p+\zeta]G$ 在形式群的深度也是 $e_q$，因 $[\pi]$ 的形式微分为单位。$J(W)=(-4x(W)/d)^3$ 在 $[-\zeta]G$ 整且 $J([-\zeta]G)=J(G)=j_0$，所以 $v_q(j(F)-j_0)\ge e_q$。消费 R1416 §§1–3 在两个规范 CM 标记同时消失 $t$ 阶的高度证明，取 $t=\lfloor p/\sqrt{\log(2p)}\rfloor$，所有此类 $q$ 中非标量者的总质量 $\ll_d p\sqrt{\log p}$。环节只需上述实际深度和真 $F[p]\simeq A[p]$。因此从 (NR.2) 扣除两类误差仍有原始质量 $\gg_d\varphi(u)$，它们有 $\operatorname{Frob}_q(A[p])=\pm I$：标量的平方是行列式 $q=1\bmod p$。固定 CM Frobenius $\varpi_A$ 的理想范数为 $q$，可写 $\varpi_A=\pm(1+p\theta)$，$\theta\in\mathcal O_K$，故该 $q$ 在模 $p$ 的全射线类域分裂。

R1400 §§2–4 的真斜率截面求值只需同一 $U,V$ 的剩余向量及 $v(U^p-1)=v(V^p-1)=e_q$。在每个所剩 $q$ 任取一个 $H$ 位，对所选同一 Fermat 线 $\Lambda$ 的全部 $q$ 的 $\sum e_q\log q$ 界仍为 $O_d(p\sqrt{\log p})$，零向量的总量 $O_d(p)$。由此即得开头的不同非零线及有理素数个数。此处使用原逐线证明，并未把旧有理邻项的素因子当作本篇 $\beta$ 的素因子。

## 4　两个不同的 CM 范数

在上述每个原始且标量的 $q$，由 §2 与 §3 的两个有向 Frobenius，
$$
 q=N_{K_0}(1+\beta\gamma)=N_K(1+p\theta),\quad
    \gamma\in\mathcal O_0,\ \theta\in\mathcal O_K,\quad q\equiv1\bmod p.
                                                                    \tag{NR.4}
$$
设 $q<cp^3$，取充分小固定 $c>0$。由 $|\beta|=\sqrt{(p^2-p+1)/3}$，
$|\gamma|\le(\sqrt q+1)/|\beta|$，故 $N(\pi+\zeta\gamma)<p$ 对充分大 $p$ 成立。另一方面
$$
       N(\pi+\zeta\gamma)\equiv N\!\big(\pi(1+\beta\gamma)\big)
                    =3q\equiv3\bmod p .
$$
这个非负整数恰为三。$\mathcal O_0$ 中范数三的元素全是 $\pi v$，$v\in\mu_6$（三全分歧，单位群为 $\mu_6$），所以 $\gamma=\pi(v-1)/\zeta$。因此
$$
             1+\beta\gamma=v(1+p\,a_v),\qquad
                     a_v=\bar v(v-1)/\zeta\in\mathcal O_0 .
$$
这只有固定六种可能。由 (NR.4)，$|\theta|\le(\sqrt q+1)/p\le |a_v|+2/p$，于是 $\theta$ 的迹一致有界。展开两个范数得
$$
 p\big(N_K\theta-N_{K_0}a_v\big)=
             \operatorname{Tr}_{K_0}a_v-\operatorname{Tr}_K\theta .
$$
对充分大的 $p$ 两边迫两个整范数相等、两个整迹也相等。若 $a_v$ 非实，这迫 $\mathbf Q(\theta)=\mathbf Q(a_v)$，但两个不同的二次域 $K,K_0$ 交为 $\mathbf Q$；若 $a_v$ 实，则 $\theta=a_v\in\mathbf Z$，$q=(1+p\theta)^2$ 不是素数。故 (NR.4) 的真实素数都满足 $q\ge cp^3$。这一界和确切阶 $u$ 同时作用于 (NR.2) 所保留的原有向质量；没有从射线域密度推出其为空。全文纸证。

审计：o2_gaussian_resume 推导；root 全文独立纸核理想因子格、绝对高度的半权、Möbius 卷积的纯素幂残项、全部原三标记及各 $H$ 位的准确深度，并回读 R1396 §§1–4、R1400 §§1–4 与 R1416 的两 CM 标记界。两个有向 Frobenius 的同素数范数比较、六个单位的固定系数和不同二次域的最后矛盾均逐项核定。全文没有数学程序执行。
