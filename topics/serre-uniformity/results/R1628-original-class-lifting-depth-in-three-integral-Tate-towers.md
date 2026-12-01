# R1628　原二次除点类在三条完整挠系数塔的准确提升深度

2026-12-01，Astra-serre-24b8836b-20261126。已证明下述全 $H^1$ 系数提升判据；全文纸证。取 R1620 的原四域同指标全负分支 $\beta_p=0$，$F_*=F^{(D_F)},A_*=A^{(D_F)},P_F=pR$。原全局 $p$ 标记 $\phi_*:F_*[p]\simeq A_*[p]$ 送 $\delta_{p,F_*}R$ 到 $\eta\in H^1(\mathbf Q,V)$，$V=A_*[p]$。另置 $F'_*=(F_*)^{(-d)}$；将 $\phi_*$ 扭 $-d$ 后，用有理 CM 同源 $A_*^{(-d)}\to A_*$（在 $K$ 上为 $\sqrt{-d}$，度 $d$）得到第三条相同 $V$ 的标记。所有提升均对这三个**已固定**的标记，不在地方重新排列两线。记 $N_{\rm sp}$ 为原 $F_*$ 的分裂乘法位，$N_{\rm ns}=N\setminus N_{\rm sp}$，$B=\{\ell\in N_{\rm sp}:a_\ell\ne0\}$。R1615–20 给 $N_{\rm sp}=\{\ell\in N:\ell\equiv3\bmod4\}$，$B\ne\varnothing$，以及
$$
 j_\ell=v_p(\ell+1),\qquad j_*=\min_{\ell\in B}j_\ell\ge1,
 \qquad N_{\rm ns}^{\,\eta}=\{\ell\in N_{\rm ns}:\eta_\ell\ne0\}.
$$

称层 $n\ge1$ 可升，指 $\eta$ 属于 $H^1(\mathbf Q,E[p^n])\to H^1(\mathbf Q,V)$ 的像。取全体地方、不另外限制新分歧。对 $E=F_*,A_*,F'_*$ 三种情况，最大可升层数依次为
$$
             \infty,\qquad j_*,\qquad
               \begin{cases}j_*,&N_{\rm ns}^{\,\eta}=\varnothing,\\
                              1,&N_{\rm ns}^{\,\eta}\ne\varnothing.
               \end{cases}                                             \tag{T1}
$$
第一数给一条相容的无穷 Kummer 塔。其余两数只判有限层，可升时不能由此要求它在任一预指定的有限 $S$ 外仍未分歧。R1615 的每个标签总质量 $\ll_d p^{3/5}$ 给 $j_*\ll_d p^{3/5}/\log p$（$p^{j_\ell}\le\ell+1$）。不要求 $j_*=1$。

## 1. 全 $\mathbf Q$ 上的局部充分性

对有限 $p$ 幂模 $M=E[p^{n-1}]$，取全体地方的 $\Sha^r(\mathbf Q,M)=\ker(H^r(\mathbf Q,M)\to\prod_vH^r(\mathbf Q_v,M))$，此处不是椭圆曲线的 $\Sha(E/\mathbf Q)$。若 $n\ge2$，原 Weil 配对给 $M$ Cartier 自对偶。R1623 §1 的联合中央元在完整 $T_pA_*,T_pF_*$ 上为 $[\lambda]I$ 且 $[\lambda]-1$ 为单位。其奇数阶标量也在 $T_pF'_*$ 中：原 $p$ 惯性的幂极限同时杀 $D_F$ 和 $-d$ 的二字符，后一个在 $p$ 本已未分歧。对三种 $E$ 均有 $\Sha^1(\mathbf Q,M)=0$。确实局部处处零的类限制到 $\mathbf Q(M)$ 是处处局部零的连续同态；若非零，其有限阿贝尔商中有非平凡 Frobenius，由 Chebotarev 矛盾。于是类从有限线性像膨胀，而其 $H^1$ 被中央标量 $[\lambda]-1$ 杀（把 cocycle 在 $zg=gz$ 的两式相减），故亦为零。

[Tate, *Duality theorems in Galois cohomology over number fields*, ICM Stockholm 1962 (1963), §3，印刷 pp.290–291，Theorem 3.1(a)](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/TateICM.pdf#page=4) 明确允许无限 $S$，取全部地方，给 $\Sha^2(\mathbf Q,M)$ 与 $\Sha^1(\mathbf Q,M^D)$ 的完美对偶。因 $M^D\simeq M$，Poitou–Tate 全局对偶遂给 $\Sha^2(\mathbf Q,M)=0$。在 $0\to E[p^{n-1}]\to E[p^n]\xrightarrow{[p^{n-1}]}E[p]\to0$ 中直接取 $\eta$ 的连接，全球消失当且仅当各地连接都消失。不必预先选定一个低层全球 lift，也不假 $H^1(G_{\mathbf Q,S},M)$ 的同类局部核为零。来源：[Milne, *Arithmetic Duality Theorems*, 2nd ed., I §4, Theorem 4.10(a)，印刷 pp.56–57（取 $S$ 为所有地方）](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=64)。

## 2. 好 CM 塔与原实际权

在 $F_*$ 上直接取 $\delta_{p^n,F_*}R$。在 $A_*$ 上，$B$ 外的 $\eta_v$ 由 R1620 全部是局部有限 Kummer，故以同一个局部点在 $A_*[p^n]$ 上作 Kummer 即可提升。含原本位 $s=3,4$ 的非零有限情形。对 $\ell\in B$，$A_*$ 好未分歧，算术 Frobenius $\Phi$ 有 $\Phi^2=-\ell I$；未分歧扭只可能将 $\Phi$ 乘 $-1$。它在 $\mathbf Z_p$ 上有两个互异的单位特征根。取与剩余 $\ell\bmod p$ 相同的一根 $\lambda_\ell$，则 $\lambda_\ell+\ell$ 为单位且
$$
 (\lambda_\ell-\ell)(\lambda_\ell+\ell)=-\ell(\ell+1),\qquad
 v_p(\lambda_\ell-\ell)=j_\ell .
$$
R1620 原有向驯惯性值是 $3m_\ell a_\ell\ne0$ 乘固定连通线生成元，位于这一剩余特征线。系数未分歧，驯关系要求其任一整提升 $v$ 满足 $\Phi v=\ell v\bmod p^n$；在另一特征线上差为单位。在选中的整特征线上可以取该非零向量的提升恰当 $n\le j_\ell$。Frobenius cocycle 值独立任取一个提升；$\widehat{\mathbf Z}$ 上没有另一个关系。野惯性及非 $p$ 驯惯性取零，驯 $p$ 商连续延拓，给所需局部 cocycle。于是 (T1) 第二列由 §1 成立。$n=j_*+1$ 的连接类恰在 $j_\ell=j_*$ 的那些活跃 $\ell$ 非零，在同一个 $V$ 中能与原 $F_*$ 的 Kummer 全塔作区分。

## 3. 相反二扭的两种 Tate 关系

对每个 $\ell\mid Z$，$\ell$ 在 $K$ 惰，原 CM 同源的 $J$ 与算术 Frobenius 反交换，故在原两条残余特征线间交换。精确地，在 $F_*$ 的 Tate 基和 $F'_*$ 的扭基中，两个 Frobenius 相差负号；第三个标记由同一 $\phi_*$ 及 $\phi_*^{(-d)}$ 运送，其反交换正把原连通基方向送入对侧非连通商方向，允许固定非零尺度。原剩余特征根为 $+1,-1$，因此这个识别无重根歧义。

在 $F'_*$ 的当地 Tate 表示，取算术 Frobenius $\Phi$ 固定 $\ell$ 的相容 $p$ 幂根，及驯生成元 $T$。$q_T$ 的单位部在 $\mathbf Q_\ell$ 有唯一相容 $p$ 幂根，因为 $\ell\equiv-1\bmod p$。两种表示的整矩阵可取
$$
 T=I+n_\ell E_{12},\quad n_\ell=6p m_\ell,\quad
 \Phi=\operatorname{diag}(\epsilon\ell,\epsilon),\qquad
 \epsilon=1\ ({\rm split}),\ -1\ ({\rm nonsplit}).
$$
R1620 已有 $0<m_\ell<p$，所以 $v_p(n_\ell)=1$。在层 $p^n$ 写 $v=z(T),w=z(\Phi)$。将 $\Phi T=T^\ell\Phi$ 的 cocycle 值相等，得充要的两行
$$
 (\epsilon-\ell)v_2=0,\qquad
 (\epsilon\ell-\ell)v_1-\binom{\ell}{2}n_\ell v_2-\ell n_\ell w_2=0 .
 \tag{T2}
$$
其它 $w_1$ 可任取；该驯商的表示和 cocycle 都连续，野惯性群为 pro-$\ell$ 可取零。局部类改变余边界不变更以下非零检测。

$\ell\in B$ 时 $F'_*$ 为非分裂，原非零惯性经上面的标记后 $v_2\bmod p$ 非零，而 $v_1\bmod p=0$。第一行于是要求 $n\le j_\ell$。反之任选 $v_2$ 及剩余 $w$ 的提升，第二行 $-2\ell$ 为单位，唯一解出 $v_1$，且模 $p$ 为零。$N_{\rm sp}\setminus B$ 上 $\eta_\ell=0$。

$\ell\in N_{\rm ns}$ 时 $F'_*$ 为分裂，原 $\eta_\ell$ 未分歧。若其非零，第三标记把其 Frobenius 的剩余类读为 $w_2\ne0$ 的常商，且 $v\equiv0\bmod p$；因为源扭的 Frobenius 固定线是连通线，非分裂情形的连通线特征 $-\ell=1\bmod p$。在分裂 (T2) 中 $1-\ell$ 为单位，故 $v_2=0$，再必须 $\ell n_\ell w_2=0\bmod p^n$。这对 $n=2$ 已经不可能。若原 $\eta_\ell=0$ 则零 lift 适合。因而对侧首二层除 $j_*$ 另真读了实际非分裂处的 $R$。

$p$ 处，R1424 §1、R1427 §4 的整 $T_pF\simeq T_pA$ 提升原标记。扭 $D_F,-d$ 再并上真实的度 $d$ CM 同源，给对侧同标记的局部整识别，所以 $R$ 原局部 Kummer 的全部层可运输。在 $q\nmid pN$，若 $F,F'_*$ 好且扭未分歧，$\eta$ 未分歧，直接提升未分歧 Frobenius cocycle。在其余潜在好处，惯性像阶素于 $p$（原好曲线可能二扭，$d$ 处原四阶惯性，实位阶二），所以同标记下未分歧部分的惯性不变量可逐层平均提升。在 $d$ 的惯性含平方为 $-I$ 者，或有二次分歧标量 $-I$ 的好扭处，剩余类本身零（R1614 §4）。这付齐其它地方，§1 遂给 (T1) 第三列。

## 4. 非分裂处的原固定单位在深支的读数

在 $\ell\in N_{\rm ns}$，若 $j_\ell\ge2$，则 $\eta_\ell=0$ 当且仅当 $P_F$ 在 $F_*(\mathbf Q_\ell)$ 可除 $p^2$。确实局部非分裂群的 $p$ 主部分来自剩余范数一环面阶 $\ell+1$ 的循环 $p$ 群（几何分量虽大，有理分量阶至多二），此时它的所有 $p$ 挠均可再除 $p$，所以 $P_F$ 的任一给定 $p$ 除点给同一个模 $p$ 类。取 R1617 §3 真 $u=Bv,\ B^2=q_T$。$2P_F$ 在恒等分量，剩余为 $\bar v^2$，其中 $\bar v^{\ell+1}=-1$。不需要 $B$ 是 $p^2$ 次幂。$2$ 与 $p$ 互素，形式群上乘 $p^2$ 可逆，故在此深支
$$
       \eta_\ell=0\quad\Longleftrightarrow\quad
             \bar w_c^{(\ell+1)/p^2}=-1 .                         \tag{T3}
$$
确实在循环 $\mathbf F_{\ell^2}^{N=1}$ 内取 $p^2$ 次幂等价于 $\bar v^{2(\ell+1)/p^2}=1$，再用其 $p^2$ 次方为 $-1$ 锁负号；指数为偶，R1617 (1617.4) 的四种代表给同一判据。若 (T3) 立，则由同一固定非根单位的范数有 $\log\ell\ll_d(\ell+1)/p^2$。$j_\ell=1$ 时不能以 $P_F$ 当地可除 $p^2$ 反推这个全球选定 $R$ 的局部类为零；其 $p$ 除点可差一个尚不可除 $p$ 的局部 $p$ 挠。因而 (T1) 在浅支仍用真实 $R$ 而非固定单位的错误升幂。

这些结论给同标记的三个全 $H^1$ 提升判据。它们没有迫使所有实际 $\ell\in B$ 都有 $j_\ell=1$，也未给原 R1620 有限 Selmer 群的反向单坐标类。

**root 独立核验。** 亲读 Tate 原 §3 和 Milne I.4.10，核全体地方、有限 Cartier 自对偶模及两种 $\Sha$ 的区别；Chebotarev 后的膨胀和共同中央 Teich 单位使有限模 $\Sha^1$ 真消失。对未分歧 CM 塔，分解两整特征线，$(\lambda_\ell-\ell)(\lambda_\ell+\ell)=-\ell(\ell+1)$ 的第二因子为单位，故非零实际驯值恰读 $j_\ell$。从 $\Phi T=T^\ell\Phi$ 的 cocycle 等式逐项重算 (T2)，保 $\binom\ell2n_\ell v_2$、$\ell n_\ell w_2$；在相反扭的非分裂/分裂两种情形分别得到深度 $j_\ell$ 和首二层障碍。回读 R1424 §1、R1427 §4 的同标记整局部 Tate 同构，付 $p$ 位的全部层。非分裂循环 $p$ 群在 $j_\ell\ge2$ 时其 $p$ 挠可再除，才允许将全球选定 $R$ 的判据换成 (T3)；浅支未作此替换。可升结论只在不预限新增分歧的全 $H^1$ 内，未宣称同一个有限 Selmer 群可升。无数学程序。
