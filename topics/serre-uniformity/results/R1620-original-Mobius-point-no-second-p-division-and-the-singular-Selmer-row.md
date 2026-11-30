# R1620：原 Möbius 扭点无二次连续的 $p$ 可除及同一二次域上的实际奇异类

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1614–15 的原四域、充分大 $p$、同指标全负分支，$B_p(G_d)=Z^p>1$，$N=\{\ell:\ell\mid Z\}$。保留所有原 $s,b_\ell$、单位调节子及三标记的零支。记
$$
 F_*=F^{(D_F)},\quad A_*=A^{(D_F)},\quad E=A^{(D_A)},\quad
 L=\mathbf Q(\sqrt{D_AD_F}),\quad
 \phi_*:F_*[p]\simeq A_*[p].
$$
$\phi_*$ 是同一个 R1614 运输的原模 $p$ 标记。令 $P=P_F\in F_*(\mathbf Q)$、$\beta=\phi_{*,*}\delta_{p,F_*}(P)$。则对充分大的全部上述 $p$，
$$
                         P\notin p^2 F_*(\mathbf Q).                  \tag{1620.1}
$$
$\beta\ne0$ 给 R1614 在 $E/L$ 上的反号有限类。以下精确给出 $\beta=0$ 时二级读取所得的实际全球类，及其对普通 Selmer 类的局部参数加权约束。

## 1. 驯惯性系数及精确支撑

若 $\beta=0$，Kummer 单射给 $P=pR$，$R\in F_*(\mathbf Q)$ 唯一，因为原不可约模及其二次扭均无有理 $p$ 挠。令
$$
                         \eta=\phi_{*,*}\delta_{p,F_*}(R)
                                   \in H^1(\mathbf Q,A_*[p]).
$$
任意 $\ell\in N$ 置 $m_\ell=v_\ell Z$、$n_\ell=6pm_\ell$。由 R1396 §4 的 $\log Z=O_d(p)$ 和 $\ell\equiv-1\bmod p$，
$$
                  1\le m_\ell\le C_dp/\log(p-1)<p                    \tag{1620.2}
$$
对充分大 $p$ 同时成立。$F_*$ 在 $\ell$ 分裂乘法恰是 $\ell\equiv3\bmod4$（R1615.3），$A_*$ 在此处为好未分歧扭。

取每个分裂位的一致 Tate 同构，$F_*(\mathbf Q_\ell)=\mathbf Q_\ell^\times/q_\ell^{\mathbf Z}$。设 $u_R$ 表示该实际唯一的 $R$，$k_\ell=v_\ell(u_R)$ 在 $\mathbf Z/n_\ell$ 中取值。R1614 (M2) 给 $P$ 在中间分量，故
$$
 pk_\ell\equiv n_\ell/2\pmod{n_\ell},
 \qquad k_\ell=3m_\ell(1+2j_\ell)\pmod {6p m_\ell}.
$$
这里 $j_\ell$ 在模 $p$ 上确定。定 $a_\ell=1+2j_\ell\in\mathbf F_p$，则 $2R$ 的分量角为 $a_\ell/p\bmod1$，即 R1615 §4 的同一标签；改变 Tate 同构至负则 $a_\ell$ 翻号。对非分裂位置 $a_\ell=0$，因为 $2R$ 总在恒等分量。$\ell\equiv-1\bmod p$ 使 $\mathbf Z_\ell^\times\subset\mathbf Q_\ell^{\times p}$、$q_\ell\in\mathbf Q_\ell^{\times p}$。所以在分裂位，$\delta_{p,F_*}(R)$ 恰为 $\mu_p\hookrightarrow F_*[p]$ 对 $\mathbf Q_\ell^\times/\mathbf Q_\ell^{\times p}$ 中 $[u_R]$ 的像。该子模给驯惯性
$$
                     k_\ell\,t_p=(3m_\ell a_\ell)\,t_p
                       \quad\text{在 Tate 的 }\mu_p\text{ 上},        \tag{1620.3}
$$
其中 $t_p$ 由均匀元相容 $p$ 次根定义；与单位无关。两曲线的 $p$ 挠在这里未分歧，所以此非零惯性不受 cocycle 代表改变。由 (1620.2)，$a_\ell\ne0$ 即该类奇异；若 $a_\ell=0$，局部类本身为零。

令 $B=\{\ell\mid Z:\ell\equiv3\bmod4,\ a_\ell\ne0\}$。在非分裂位 $F_*$ 的有理 Kummer 线为 $A_*$ 的好未分歧线（R1572 §2），故 $\eta$ 在 $N$ 上的奇异支撑精确为 $B$。R1615 §4 对同一 $R$ 已给
$$
 \sum_{\ell\in N\setminus B}m_\ell\log\ell\ll_d p^{1/3},\qquad
 \#\{\,\{\pm a_\ell\}:\ell\in B\,\}\gg_d p^{2/5}.                   \tag{1620.4}
$$
特别 $B$ 非空。若 $R=pR'$，则它的 Kummer 类到处为零，与其中任一实际位的 (1620.3) 矛盾。这证明 (1620.1) 的余下分支，且无需固定 $\#N$ 或假设固定单位有非零 $p$ 进对数。

## 2. 本位深度及限制到原二次域

$q\notin N$ 的有限条件均用 R1614 §4 对整个当地有理 Kummer 像的比较：$q=p$ 在真扭分裂域用原有限平坦群后作反迹；$q=2,3$ 及其余好位按未分歧/分歧二扭分开；$d$ 的四阶惯性元的平方仍为 $-I$；实位群为零。因此 $\eta$ 在所有这些位为普通有限，包括 $p$。进一步 $\beta=0$ 已迫 $s=\operatorname{depth}([p+1]G_d)\ge3$。在 $\mathbf Q_p(\sqrt{D_F})$ 的好未扭模型上，$P$ 的形式深度是 $s/2$。$R$ 仍落在形式核：该域剩余次数至多二，原好超奇曲线的剩余点群无 $p$ 挠。用 $1/e>1/(p-1)$ 下的形式 log 等距，$R$ 深度恰 $s/2-1$。其再除 $p$ 可行当且仅当 $s/2-2>0$，因为值群为 $\frac1e\mathbf Z$，$e=2$ 当 $s$ 奇、$e=1$ 当 $s$ 偶。形式原像唯一而随二扭反号下降。因此
$$
        \operatorname{loc}_p\eta\ne0 \iff s=3\text{ 或 }4,
          \qquad \operatorname{loc}_p\eta=0 \iff s\ge5 .               \tag{1620.5}
$$

由 $A_*|_L\simeq E|_L$ 与原 Weil 标记，$\eta$ 限制为同一个 $H^1(L,E[p])$ 中反号类。任一 $\ell\in B$ 的每个延拓 $w$ 的惯性子群指数至多二；(1620.3) 限制仍非零，按归一的 $w$-均匀元多乘 $e(w/\ell)$，它素于 $p$。其余有限性在限制下保持，故在 $L$ 仍恰在 $B$ 上方奇异。R1614 的 $\alpha_p=\delta_p P_A\in\mathrm{Sel}_p(E/\mathbf Q)$ 则在所有 $\ell\mid Z$ 局部为零：到真正次数至多二的扭分裂域后，$P_A$ 在好 $A$ 的约化上由 (M2) 给 $\bar x_A=\bar e_c$、$\bar y=0$，是二挠。$2P_A$ 在形式核，$\ell\ne p$ 上乘 $p$ 在该核可逆，再由二对 $p$ 可逆和限制/核限制即得。限制到 $L$ 仍零。$\alpha_p$ 非零且在 $s\ge3$ 的全部 $p$ 位为零。两类在 $L$ 的相反字符及奇异支撑均已确定；$\eta$ 的奇异集在真实分母位，不满足只放宽 $p$ 的 Selmer 条件。

## 3. 同一个全球奇异类在整个普通 Selmer 群上的行

对 $z\in\mathrm{Sel}_p(A_*/\mathbf Q)$ 及 $\ell\in B$，用 $\phi_*^{-1}$ 将 $z_\ell$ 写成 $F_*[p]$ 的未分歧类，取其算术 Frobenius 值再投至同一 Tate 商 $F_*[p]/\mu_p=\mathbf F_p$，记作 $b_{\ell,z}$。此有理线的 Frobenius 为恒等，故 $b_{\ell,z}$ 与 Frobenius 提升和余边界无关。选 Tate 分裂单位根的标记不影响商的规范 $q^{1/p}$-指数，改变全 Tate 同构符号则 $b_{\ell,z}$ 和 $a_\ell$ 同时取负。这里 $b_{\ell,z}$ 是 $p$ 层读数，不是 R1613 的二标记 $b_\ell$。

用同一个原 Weil 配对和全局杯积互反律，得到
$$
        \sum_{\ell\in B}3m_\ell a_\ell\, b_{\ell,z}=0
                   \quad\text{于 }\mathbf F_p,
             \qquad z\in\mathrm{Sel}_p(A_*/\mathbf Q).                 \tag{1620.6}
$$
具体地，$B$ 外两类都在同一局部有限 Kummer 子空间，它在 Weil–Tate 对偶下自正交。$B$ 中第一类来自 Tate 子群 $\mu_p$，与第二类配对只读后者的常数商 $\mathbf F_p$。对未分歧特征 $\chi$ 和均匀元幂 $\ell^{k_\ell}$，未分歧循环代数的不变量为 $\pm k_\ell\chi(\operatorname{Fr}_\ell)/p$；用一个固定的算术互反与两个杯积变量次序，则相同的符号用于全部 $\ell$。等价地这就是当地乘法群的赋值和未分歧 Artin 指数配对。原 $\phi_*$ 的 Weil 乘子也是一个全局固定的非零标量（二维交替型的比例），在总式中可整体除去。代入 (1620.3) 即得 (1620.6)。行向量实际有 (1620.4) 的非零支撑；例如若普通 Selmer 的这些未分歧值满映某一单坐标且其余 $B$ 坐标为零，就排除 $\beta=0$。本文没有断言这种满射已经成立；固定 $\alpha_p$ 的当地零值也不能充作该检验。

## root 独立核验

root 从同一中间分量直接解 $p k_\ell\equiv3pm_\ell\bmod6pm_\ell$，核 $k_\ell=3m_\ell(1+2j_\ell)$，故 R1615 的 $2R$ 标签确给 (1620.3)。原 $\log Z=O_d(p)$ 与每个实际 $\ell\ge p-1$ 统一给所有 $m_\ell<p$；这一步之后，标签非零才推出驯惯性非零。单位及 Tate 参数都是本地 $p$ 次幂，故无需另选未付的单位根输入。

在本位的真正次数至多二分裂域，剩余群无 $p$ 挠先迫 $R$ 在形式核，log 等距才允许把深度准确减一。再除 $p$ 的值群条件在奇、偶 $s$ 分别给阈值五、六，合为 (1620.5)，包括 $s=4$ 的非零端点。其它位逐用已付的完整 Kummer 条件比较，未将这里只放宽 $N$ 的类说成仅放宽 $p$ 的类。原 $\alpha_p$ 的约化二挠、形式核中 $p$ 可逆及二次下传付全部 $N$ 位零，而不是只付奇赋值位。

最后，root 核分裂 Tate 商的 Frobenius 恒等，所以 $b_{\ell,z}$ 读数不依赖余边界；局部 Weil–Tate 配对只剩均匀元赋值与这个未分歧值。全局固定 $\phi_*$ 只有一个共同 Weil 乘子，杯积次序的号亦全处一致，故它们可在互反式中共同消去，准确得到 (1620.6)。普通 Selmer 是否能给所需指定局部值尚未证明。全文纸证，无数学程序。
