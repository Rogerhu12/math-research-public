# R1827　原射影域的指定 Stark 单位与实际类群块的全局幂判据

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

日期 2026-12-04。只取 [R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) 的全正规化子像、在 $p>37$ 至多二次扭后好超奇异分支。$K$ 为同一原曲线的虚二次商域，$M$ 为同一原曲线的射影除法域，$\Gamma=\operatorname{Gal}(M/K)$ 阶 $n=p+1$。$K_p/\mathbf Q_p$ 未分歧二次，$M/K$ 在 $p$ 全分歧。令 $\lambda$ 为 $G_K$ 的一个 Cartan 特征，$\theta=\lambda^{1-p}:\Gamma\to\mathbf F_{p^2}^\times$。它忠实，交换两本征线只将其换成 $\theta^{-1}=\theta^p$。以 $\chi$ 表示其两个 Teichmüller 提升确定的同一个不可约 $\mathbf Z_p$ 型。以下 $e_\chi$ 是这一对的幂等元。$\mathrm{Cl}$ 均为普通理想类群。

## 1. 一个可指定的真单位

令 $\mathfrak f=\mathfrak f(M/K)$ 为实际 Artin 导子，$H_{\mathfrak f}$ 为完整射线类域，$w_{\mathfrak f}=|\mu(H_{\mathfrak f})|$。设 $a$ 为满足 $a\equiv5\bmod p$ 且素于 $6N\mathfrak f\,w_{\mathfrak f}$ 的正整数；中国剩余定理可先在除 $p$ 外的有限个素数指定为一，故 $p\mid N\mathfrak f$ 或 $p\mid w_{\mathfrak f}$ 均无碍。可取满足条件的最小正整数。设
$$
  T=\operatorname{Art}_{H_{\mathfrak f}/K}((a)),\qquad \eta=a^2-T.
$$
取算术 Artin。这里 $N((a))=a^2$。因 $(a)$ 素于 $w_{\mathfrak f}$，其 Artin 在每个根单位上作用为 $a^2$ 次方，故 $\eta\in\operatorname{Ann}_{\mathbf Z[\operatorname{Gal}(H_{\mathfrak f}/K)]}\mu(H_{\mathfrak f})$。在 $M/K$，$T$ 的限制恒等。事实上 $\operatorname{Gal}(M/\mathbf Q)$ 为二面体群；对在 $K$ 分裂的有理素数，两个理想的 Frobenius 互逆；对在 $K$ 惰性的素数，剩余次数二，反射的平方为一；若有理素数在 $K$ 分歧而在 $M/K$ 无分歧，其唯一上方素理想被共轭固定，Frobenius 自逆，平方给一。逐素相乘即得。

用 Oukhaba–Viguié (OV) §2 的 Stark 元 $\varepsilon_{\mathfrak f}$，取该文保证存在的
$$
 t=\varepsilon_{\mathfrak f}(\eta)\in H_{\mathfrak f}^\times,\qquad
 t^{w_{\mathfrak f}}=\varepsilon_{\mathfrak f}^{\eta}.
$$
选取 $\Gamma$ 的生成元 $\gamma$ 并置
$$
 \boxed{\ U=(N_{H_{\mathfrak f}/M}t)^{\gamma-1}.\ }                 \tag{1}
$$
若 $\mathfrak f$ 有两个不同素因子，Stark 元是真单位，$t$ 也为单位。若 $\mathfrak f$ 是素理想幂，因为 $p$ 在 $M/K$ 全分歧，它只能是 $(p)$ 的幂；Stark 元只有 $p$ 上可能有赋值，$M$ 的唯一 $p$ 位被 $\gamma$ 固定。故两种情形下 (1) 都是 $M$ 的真单位。OV Definition 2.1 给 $U\in\mathcal E_M$，其中 $\mathcal E_M$ 是全部模数、全部湮灭根单位的 Stark 除根的范数所生成的乘法群与真单位群的交。各选择 $t$ 的单位根歧义在下文模 $p$ 消失。$K\cap\mathbf Q(\mu_p)=\mathbf Q$，因为 $p$ 在 $K$ 不分歧而分圆域在 $p$ 全分歧；$p-1\nmid p+1$ 给 $p\nmid|\mu(M)|$。

特别地，$p\equiv1\bmod12$ 时，[R58 §1](R58-ring-class-splitting-and-small-split-primes.md) 对任意原有理 $j$ 已证 $\mathfrak f=(p)$。可以恒取 $a=5$。确因 $H_{(p)}/K$ 在 $5$ 不分歧，而 $\mathbf Q_5(\mu_5)/\mathbf Q_5$ 的分歧指数四，任意二次 $K_w/\mathbf Q_5$ 都不足以消除它，故 $5\nmid w_{(p)}$。

## 2. 指定字符格由一个范数生成

置 $U_M^*=\mathbf Z_p\otimes_{\mathbf Z}\mathcal O_M^\times$、$C_M^*=\mathbf Z_p\otimes_{\mathbf Z}\mathcal E_M$。有
$$
 e_\chi\mathbf Z_p[\Gamma]\simeq \mathbf Z_{p^2}=:\mathcal O,\qquad
 e_\chi U_M^*\simeq\mathcal O,\qquad e_\chi C_M^*=\mathcal O e_\chi U.             \tag{2}
$$
第一式来自 $\theta$ 的阶 $p+1$ 而 $p\equiv-1\bmod(p+1)$。第二式用 Dirichlet 单位定理。固定一个 $K$ 的复嵌入，$M$ 在其上扩展的 $n$ 个嵌入与 $M$ 的复位一一对应，形成 $\Gamma$ 的正则集。其增广核包含 $\chi$ 恰一次，上一节已排除 $p$ 挠，故该 $\mathcal O$ 格秩一。

为核第三式，先延拓至含 $n$ 次根单位的 $\mathbf Z_{(p)}$ 的正规闭包 $\mathcal R$，取与 $\chi$ 对应的忠实复一维角色 $\psi$。其原始导子就是 $\mathfrak f$。按 OV 的群环对数 $\ell_M(x)=\sum_{\sigma\in\Gamma}-\log|x^\sigma|\,\sigma^{-1}$，归一 $|z|=z\bar z$。OV Lemma 3.1 给出
$$
 \mathcal R\, e_\psi\ell_M(\mathcal E_M)
     =\mathcal R\,e_\psi\,\mathcal F_M
                   L'_{\mathfrak f}(0,\overline\psi)
     =\mathcal R\,e_\psi L'_{\mathfrak f}(0,\overline\psi),
$$
其中 $\mathcal F_M$ 为根单位湮灭理想，含 $p$ 单位 $|\mu(M)|$。另一方面，把同文 Stark 公式 (2.1) 的 $\operatorname{Gal}(H_\mathfrak f/K)$ 求和按 $\operatorname{Gal}(H_\mathfrak f/M)$ 的陪集分组，正好得到范数的群环对数。由 $t^{w_{\mathfrak f}}=\varepsilon_{\mathfrak f}^\eta$，Stark 公式的 $w_{\mathfrak f}$ 恰好相消，得
$$
  e_\psi\ell_M(U)
   =(\psi(\gamma)-1)(a^2-1)L'_{\mathfrak f}(0,\overline\psi)e_\psi .
$$
这项相消在复对数的等式中进行，没有在 $\mathbf Z_p$ 中反除 $w_{\mathfrak f}$ 或 $[H_{\mathfrak f}:M]$。$\psi(\gamma)-1$ 为 $p$ 单位，$a^2-1\equiv24\bmod p$ 同样是单位。故 (1) 生成该 $\psi$ 部的完整对数格。Dirichlet 对数在单位模根单位后延拓至 $\mathbf C$ 仍单射，故可把格等式拉回原单位模。取 $\mathcal R$ 的所选 $p$ 处完备化，并合并互为 $p$ Frobenius 共轭的两项，即得 (2)。更换 Stark 元的合法选择或 $\gamma$ 仍给同一个投影格。

## 3. 指定类群块的等式及模幂

在 $\mathcal O$ 秩一格里写 $e_\chi C_M^*=p^b e_\chi U_M^*$，$b\ge0$。则
$$
  \boxed{\ p^{2b}=\# e_\chi(\mathbf Z_p\otimes\mathrm{Cl}(M)).\ }         \tag{3}
$$
这里直接用 Rubin 自己的有限层结果而无需假定 $H_K\subset M$。其专著 *Euler Systems* Chapter III §3 Theorem 3.1 对虚二次基域、有限 $p'$ 阶角色 $\psi$、$p>2$、全部 $v\mid p$ 满足 $\psi(v)\ne1$，给出该角色部的 $p$ 类群阶整除椭圆单位指数。书中 III §2.2 的约定在分歧素位取 $\psi(v)=0$。这里 $p$ 在 $M/K$ 全分歧，每个非平凡角色均在惟一 $v\mid p$ 分歧。可取 $K$ 的分圆 $\mathbf Z_p$ 扩张以满足该节对辅助塔的设定：有限素位 $v\nmid p$ 的正整数范数 $Nv>1$ 在 $\mathbf Z_p^\times$ 中不是单位根，故不完全分裂。分圆塔与所取 $p'$ 域不交。书中椭圆单位构造指向 Rubin 1991 的 §§1–2；OV Remark 4.3 给 $\mathcal E_M$ 与 Rubin 的导子范数 Robert 单位群在反除 $[M:K]$ 后相同，故此处确是同一 $p$ 进群。对任一束复共轭系数的有理不可约角色，OV Theorem 3.5 给整个有理角色部的指数与类群阶相等。取 $p$ 部并分解为 $p$ 进角色部，所有单项已有同方向整除，故每项相等，得 (3)。这也给出 Rubin III Remark 3.3 的本例逐项论证。特别没有用 1991 Theorem 3.3 的较强 Hilbert 类域前提，或将 OV 专为 $p\mid|\mu(K)|$ 证明的 Theorem 1.1 直接用于此处。

选整数 $h_\sigma$ 满足
$$
 h_\sigma\equiv n^{-1}\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
                   (\theta(\sigma)^{-1})\pmod p,\qquad
 V=\prod_{\sigma\in\Gamma}\sigma(U)^{h_\sigma}.
$$
则 $[V]=e_\chi[U]$ 于 $\mathcal O_M^\times/(\mathcal O_M^\times)^p$。因为 $U$ 生成 (2) 的椭圆单位格，有完全双向判据
$$
 \boxed{\quad V\in(\mathcal O_M^\times)^p
  \quad\Longleftrightarrow\quad e_\chi(\mathrm{Cl}(M)/p)\ne0.\quad}    \tag{4}
$$
左侧是原域 $M$ 的一个实际单位为全局 $p$ 次幂，并非只在某个局部域或完备化上的陈述。选不同 $h_\sigma$ 只改变一个全局 $p$ 次幂。由二面体反射的半线性作用，右侧也等价于 $\mathrm{Cl}(M)/p$ 有 R1724 的 $W$ 型等变商。具体地，阶素于 $p$ 的全二面体群半单；在代数闭包上 $\theta,\theta^{-1}$ 两条不等角色线被交换，它们的诱导是唯一含该轨道的二面体简单模，且已在 $\mathbf F_p$ 定义为 $W$。因此对 $\Gamma$ 取 $\chi$ 不会混入另外的全群简单模。

## 4. 对原曲线的推论及余缺

设 $n_0(E,p)$ 是 [R1724 (1724.5)](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) 的首个整 Cartan 退出前最高层。其 $S_{n_0}$ 是所有满足 $v_q(j)<0$ 且 $v_p(-v_q(j))=n_0$ 的素数 $q\ne p$。在 $S_{n_0}=\varnothing$ 时，R1724 (1724.10) 从原非 CM 曲线给上述 $W$ 满商，故 **(1) 的同一个 $V$ 必为全局 $p$ 次幂**。这适用于全部整 $j$ 的指定局部好扭分支。若一次算得 $V$ 非全局 $p$ 次幂，则该候选 $M$ 不可能支持这里的整 $j$ 非 CM 曲线；非整 $j$ 则须有 $S_{n_0}\ne\varnothing$ 且 $n_0=\min_{v_q(j)<0}v_p(-v_q(j))$。两条件均可单向用一个局部非幂证实，例如 $\mathfrak P\mid p$ 的 $V^{p^2-1}\not\equiv1\bmod\mathfrak P^2$，或 $w\nmid p$、$p\mid Nw-1$ 且 $V^{(Nw-1)/p}\not\equiv1\bmod w$。前式由剩余域为 $\mathbf F_{p^2}$ 及 $(1+x)^p\equiv1\bmod\mathfrak P^2$。后式是有限域循环群判据。

更精确地，单位 $U$ 在 $\mathfrak P$ 的一次系数本身就是 (4) 的充分反证：映射 $u\mapsto u^{p^2-1}-1\bmod\mathfrak P^2$ 是 $\Gamma$ 等变的加法映射至 $\mathfrak P/\mathfrak P^2$，且杀掉 $p$ 次幂。此二维 $\mathbf F_p$ 空间恰为 $\chi$ 型。惯性对一致化元商 $\sigma(\pi)/\pi\bmod\mathfrak P$ 的作用是 $p+1$ 次温和基本角色。在 $\overline{\mathbf Q}_p$ 选取 $p$ 的 $(p^2-1)$ 次根，则取其 $(p-1)$ 次幂给 $p$ 的 $(p+1)$ 次根。根本身可以只在最大未分歧基变换后与 $M_{\mathfrak P}$ 的一致化元相差单位，惯性固定该单位的剩余类，故所求角色为 $\omega_2^{p-1}$。好超奇异扭的 $\lambda$ 惯性是 $\omega_2$ 或 $\omega_2^p$ 乘一个二次号，该号被 $1-p$ 杀去，故上述角色为 $\theta^{\pm1}$。从而一次系数上 $e_\chi$ 作用为一。于是只需 $U^{p^2-1}\not\equiv1\bmod\mathfrak P^2$ 即可排除。反向没有从此一次局部系数为零推回全局幂。

去重上，[R1426 §6](R1426-original-full-adjoint-ray-and-same-generator-local-constraints.md) 对四个预定类数一 CM 数据用固定同余理想消去指定类群，推出单位非零。[R1733](R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md)、[R1735](R1735-original-Siegel-Kato-integral-unit-index-and-first-Cartan-exit.md) 在原非 CM 线性除法域用 Miller、Siegel 单位及扭后对偶型。本式用实际变化 $K$ 的射影域、该域实际导子和一个 primitive Stark 范数，给指定普通类群块是否为零的单个全局单位判据。尚无对所有变化 $(K,M,p)$ 一致的局部非幂证人；式 (4) 本身相当于单个类群块的重写，不能由此宣布绝对上界。

root 已按期刊原文核 OV Definition 2.1、Lemma 3.1、Theorem 3.5、Remark 4.3，并按原书核 Rubin III §§1、2.2、3；实际原曲线的局部零与普通类群商回读 R1724 §§1–5。这里不把两篇不同范围的 Theorem 3.3 混用。

### 原始文献

- K. Rubin, *Euler Systems*, Annals of Mathematics Studies 147 (2000), Chapter III §§2.2, 3, Theorem 3.1 and Remark 3.3，原书纸页 39–40；可取 PDF 内全文定位。https://swc-math.github.io/aws/1999/99RubinES.pdf
- H. Oukhaba and S. Viguié, *On the Gras conjecture for imaginary quadratic fields*, Canad. Math. Bull. 56 (2013), 148–160，Definition 2.1，Lemma 3.1，Theorem 3.5 与 Remark 4.3。https://doi.org/10.4153/CMB-2011-173-1 。[期刊全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf/on-the-gras-conjecture-for-imaginary-quadratic-fields.pdf)

