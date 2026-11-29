# R1396　同指标标量一迫使相邻 Mordell 分母有平方根多个完全分裂的本原素因子

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。** 取 R1336、R1337、R1366、R1381 的四个固定 $d=19,43,67,163$，$M=M_d:y^2=x^3+(3d)^3$，原整非挠生成元 $G$，$K=\mathbf Q(\sqrt{-d})$，$H=\mathbf Q(A_d[2])$。设 $p\equiv5\bmod6$ 是充分大的素数，在 $K$ 惰性，$B_p(G)=Z^p>1$，并取 R1366 (TU.5) 的真实全局标量 $c=1$。置 $m=(p+1)/3$。在邻项 $B_m$ 定义 $e_q=v_q(B_m)$，称 $q$ 为本原，若 $M$ 在 $q$ 好且 $\bar G$ 的阶恰为 $m$。则
$$
 \sum_{\substack{q\mid B_m:\\q\not\equiv1\bmod p\ {\rm 或}\ 
                      q\ {\rm 不完全分裂于}\ H}} e_q\log q\ll_d p,
 \qquad \max_{q\mid B_m} e_q\log q\ll_d p^{3/2}.                    \tag{AN.1}
$$
而同时满足完全分裂于 $H$、$q\equiv1\bmod p$、本原三条件的不同有理素数有 $\gg_d\sqrt p$ 个，其 $\sum e_q\log q\gg_d p^2$。这三个条件施加在**同一个相邻分母**上；未假设 $B_m$ 是完幂。特别若在一列这样的 $p$ 上 $\omega(B_{(p+1)/3})=o(\sqrt p)$，则该列上充分大的原标量一候选都被排除。R1393 已另将同指标剩余限于 $p\equiv-1\bmod12$（某些 $d$ 还更严）；本证明只需上述 $p\equiv5\bmod6$。

## 1　固定域上两条独立的实际幂根

用 $E_0:Y^2=X^3+1$，$T=(0,1)$，$P$ 为 $G$ 经 $\sqrt{3d}$ 扭同构后的原点。取真实三同源 $[\sqrt{-3}]Q=P$ 的三个原像 $Q_i=Q+iT$，$i=0,1,-1$。它们在 $H$，横坐标 $a_i$ 是 $a^3+3Aa^2+4=0$ 的三根，$A=X(P)$。置 $\lambda=(1+Y)/2,\ \mu=1-\lambda$。由 R1366 (TU.5)、R1381 §1，
$$
    U_i^p=\frac{\lambda([p]Q_i)}{\lambda(-Q_i)},\qquad
    V_i^p=\frac{\mu([p]Q_i)}{\mu(-Q_i)},\qquad t_i=U_iV_i\in\mathbf Q(a_i).
                                                                    \tag{AN.2}
$$
这些 $H$ 中的根唯一，因为固定 $H$ 无 $\mu_p$。$H/\mathbf Q$ 是 $S_3$；三循环轮换三个 $Q_i$，固定 $a_i$ 的换位 $s_i$ 则把 $Q_i$ 送到 $-Q_i$，故 $s_i(U_i)=V_i$。此外
$$
            t_i^p=X([p]Q_i)^3/a_i^3,\qquad \prod_i t_i=1.
$$
前式来自 $-4\lambda\mu=X^3$；后式因 $[p]$ 仍置换三核，$X([p]Q_i)$ 满足同一首一三次式而参数改为 $X([p]P)$，常数项仍是四，故初末两组三根乘积都为 $-4$。

设 $U=U_0,V=V_0$。加 $T$ 时 $\lambda\mapsto-\mu/\lambda,\ \mu\mapsto1/\lambda$：切割弦的坡度为 $(Y-1)/X$，新纵坐标为 $(Y-3)/(Y+1)$。加 $-T$ 则取逆变换。$[p]T=-T$ 与 (AN.2) 分母的反标记相同，因此
$$
            (U_+,V_+)=(1/V,U/V),\qquad (U_-,V_-)=(V/U,1/U).          \tag{AN.3}
$$
$U,V$ 乘法独立，甚至其模根单位像也独立。取任何 $q\mid B_p$；R1336 §§2–4 对充分大同指标保证 $q\nmid6d$，亦有 $q\ne p$：原 $F_p[p]$ 同于在 $p$ 好超奇异的 $A_d[p]$，Tate 半单两条一级惯性线不可能相同（或直接用 R1361 的 $p\nmid B_p$）。在其上好位，$[p]P$ 约为 $O$，三个 $[p]Q_i$ 正好分别约为 $O,T,-T$，因三同源可分且 $p$ 在三核可逆。$\lambda,\mu$ 的零点分别为 $-T,T$，极均为 $O$，各阶三；(AN.2) 的固定分母都是全单位。轮换原 $H$ 位/三个标记，得到 $U,V$ 的两个赋值向量分别为 $(a,0),(0,b)$，$ab\ne0$，即得所称独立性。所以 (AN.3) 六根的乘法秩**恰二**。

$\lambda,\mu$ 的极阶三，固定 $\lambda(-Q_i),\mu(-Q_i)$ 只改变高度一个常数；也可由 $Y^2=X^3+1$ 直接对绝对对数 Weil 高度求得
$$
             h(U_i),h(V_i)\le 3p\,\widehat h(Q_i)+O_d(1/p)\ll_d p.
                                                                    \tag{AN.4}
$$
因此 $t_i,\ U_i/V_i$ 的高度也 $\ll_d p$。它们都非根单位：按 (AN.3)，这是独立 $U,V$ 的非零整数指数向量。

## 2　每个邻项素数上的深度与分裂

以下略去一个固定有限素数集 $S_d$，含 $2,3,d$、所有固定域的分歧素数，以及各 $a_i,Y(Q_i),\lambda(-Q_i),\mu(-Q_i)$ 和所用扭微分比例的坏位。每个固定 $q\in S_d$ 对 $B_n$ 的贡献 $v_q(B_n)\log q=O_d(1+\log (2n))$。确实在 $M(\mathbf Q_q)$ 取足够深的形式开子群，使形式对数为保赋值同构，紧群的这个开子群指数有限。当 $nG$ 不在深球，$v_q(B_n)$ 已有界；在深球则 $n$ 为 $G$ 模它的固定阶 $n_q$ 的倍数，深度为 $n_qG$ 的固定深度加 $v_q(n/n_q)$。所用模型的无穷远形式参数深度在深球就是该平方分母根的深度。$p$ 可取于 $S_d$ 外，下面单列 $q=p$。

若 $q\mid B_m,\ q\notin S_d$，在同一个 $q$ 上几何好位比较各点，可添固定扭同构及三同源定义域，在这里均未分歧。$[m]P$ 在形式群且深度 $e_q$，故 $[m]Q_i$ 约化在三同源核。$[p+1]Q_i=[3m]Q_i$ 在形式群，深度也恰为 $e_q$：$[3]$ 由原三同源及其对偶复合，两者在 $q\ne3$ 于形式群均有单位微分，原扭在 $q$ 的微分尺度也是单位。于是 $[p]Q_i$ 在 $-Q_i$ 的盘，差的深度 $e_q$。以 $D=2Y\partial_X+3X^2\partial_Y$ 读首导数，有
$$
   D\lambda=3X^2/2,\quad D\mu=-3X^2/2,\quad
     D\log X^3=6Y/X,\quad D\log(\lambda/\mu)=3X^2/(2\lambda\mu).
$$
这些读数在指定基点及 $q\notin S_d$ 都是单位。好模型的整形式参数 Taylor 展开因而使四个函数 $U_i^p,V_i^p,t_i^p,(U_i/V_i)^p$ **各自减一**的整赋值都恰为 $e_q$。特别 $U_i,V_i$ 均为单位，其剩余值都是 $p$ 次单位根。

对 $q\ne p$，若一个上述函数的 $p$ 次根 $\theta$ 的剩余值为一，则 $v_w(\theta-1)=e_q$，因为 $p$ 为单位。每个不满足完全分裂和正一余类的 $q$ 可选如下固定有限列表中的一个 $\theta$ 与其上方一个 $w$。

* $q\not\equiv1\bmod p$ 时选某个三次域 $\mathbf Q(a_i)$ 的一个剩余次数为一或三的位：$S_3$ 的恒等与换位有不动根，三循环为次数三。因 $3\nmid p-1$，$p\nmid q^f-1$ 对该 $f=1$ 或 $3$；故 $t_i$ 的剩余值为一，升至 $H$ 仍同。若 $q=p$，同样所有剩余 $p$ 次根都为一；$H$ 在 $p$ 未分歧，奇 $p$ 时二项展开给 $v_w(t_i^p-1)=1+v_w(t_i-1)$，只多计一次 $\log p$。
* $q\equiv1\bmod p$ 且 Frobenius 是三循环时，在同一个 $H$ 位的剩余域，三个 $t_i$ 都在 $\mu_p\subset\mathbf F_q^\times$，同时被该 Frobenius 轮换。因此剩余值相等，乘积一和 $p>3$ 迫其均为一。
* $q\equiv1\bmod p$ 且 Frobenius 是换位时，选其固定 $a_i$ 的标记。它在同一位将 $U_i$ 换为 $V_i$，而两个剩余值都属于 $\mathbf F_q^\times$ 中的 $\mu_p$。故 $U_i/V_i$ 剩余为一。

对每个实际非一的 $\theta$，所分配的素数之和 $\sum v_w(\theta-1)\log q\le[H:\mathbf Q]h(\theta-1)$，因为剩余次数至少一。对上述固定六个 $\theta=t_i,U_i/V_i$ 求和，以 (AN.4) 及坏位、$p$ 的补偿，即得 (AN.1) 第一式。

## 3　循环剩余群中的短关系

对任一 $q\mid B_m$ 在固定集及 $p$ 外，取任一 $H$ 位。$U,V$ 的剩余值位于循环群 $\mu_p(\kappa_w)$ 中，大小至多 $p$。令 $s=\lceil\sqrt p\rceil$，把 $(s+1)^2>p$ 个 $U^aV^b$（$0\le a,b\le s$）约化。两个相等给一组不全零的整数 $i,j$，$|i|,|j|\le s$，使 $\theta=U^iV^j$ 剩余为一。第 1 节的真乘法独立性给 $\theta\ne1$。第 2 节还给 $U^p,V^p\equiv1\bmod\mathfrak m_w^{e_q}$，负指数保持该同余，遂有 $\theta^p\equiv1\bmod\mathfrak m_w^{e_q}$。$q\ne p$ 故 $v_w(\theta-1)\ge e_q$。乘积公式及 (AN.4) 给
$$
 e_q\log q\le [H:\mathbf Q]\bigl(|i|h(U)+|j|h(V)+\log2\bigr)\ll_d p^{3/2}.
$$
这里允许不同素位选不同短关系；每个素数的上界是统一的。固定坏位和 $q=p$ 由第 2 节已有更小界。即得 (AN.1) 第二式。

## 4　原始质量与实际个数

对固定 $G\in M(\mathbf Q)$，有
$$
       \log B_n=n^2\widehat h(G)+O_d\big((\log(2n))^{C_d}\big).
$$
确实，写 $x(nG)=a_n/B_n^2$ 为既约坐标，$2\log B_n=h(x(nG))-\log^+|x(nG)|$；第一项为 $2n^2\widehat h(G)+O_d(1)$。第二项用固定椭圆对数与周期的非零线性形式下界，给 $\log^+|x(nG)|\ll_d(\log(2n))^{C_d}$，正是 [R1378](R1378-original-equal-index-Fermat-zero-scalar-exclusion.md) §3 已用的 David 原定理对 $O$ 的情形。固定复格、点及 $V_i,E$，最近周期系数 $O_d(n)$，David 的 $\log B\ll_d\log(2n)$；非零由 $G$ 非挠。参见 [S. David, *Minorations de formes linéaires de logarithmes elliptiques*, Théorème 2.1，印刷 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf)。

对 $q\notin S_d$，若 $q\mid B_m$ 非本原，其阶 $h_q$ 真除 $m$。选素数 $\ell\mid m/h_q$，则 $q\mid B_{m/\ell}$。在这个好奇素位，形式群的 $\ell$ 倍给 $e_q=v_q(B_{m/\ell})$ 若 $q\ne\ell$，若 $q=\ell$ 则再加一（在非分歧 $\mathbf Q_q$ 深度至少一的形式群，用对数或标准参数展开）。因此非本原及固定坏位总质量至多
$$
      \sum_{\ell\mid m,\ \ell\ {\rm prime}}\log B_{m/\ell}
                          + O_d(\log(2m)).
$$
对和式各项也可直接用 $\log B_j\le j^2\widehat h(G)+O_d(1)$。而 $\sum_{\ell\ {\rm prime}}\ell^{-2}\le\sum_{j\ge2}j^{-2}\le3/4<1$。从全质量减去此上界，得本原质量 $\gg_d m^2$；再扣 (AN.1) 第一式的 $O_d(p)$，仍余 $\gg_d p^2$。这些是同一个 $B_m$ 中满足全部三条件的素因子，(AN.1) 第二式逐素分摊后给至少 $\gg_d\sqrt p$ 个不同素数。现无相反的同一 $B_m$ 素因子个数一致上界足以排除所有 $c=1$；$c\ne1$ 也不在本篇假设内。全文纸面，未运行数学程序。