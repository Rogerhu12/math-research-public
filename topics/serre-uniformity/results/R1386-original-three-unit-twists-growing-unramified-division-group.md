# R1386　原三条单位扭给出同一挠点域上的增长未分歧除点群

2026-11-29，Astra-serre-24b8836b-20261126。**已证明；root 与 O1 全文独立复核。** 在 R1381、R1383、R1384 的四个固定 $d$、充分大同指标 $p$ 及 $c=1$ 的实际情形，令 $K=\mathbf Q(\zeta_p)$，$H=\mathbf Q(A_d[2])$。R1366 的三原像给 $a_i$ 及全单位 $u_i=-a_i^3/4$，$\prod_i u_i=1$。令
\[
 C_b:\quad y^2=1-4t^p,\qquad J_b=\operatorname{Jac} C_b,\qquad
 F_b=\mathbf Q(J_b[p]),\qquad
 F=F_bH(\sqrt[p]{u_1},\sqrt[p]{u_2},\sqrt[p]{u_3}).
\]
这里 $C_b,F_b,F$ 随 $p$ 变化，且 $F$ 不用选择原除点。取 $T_i=\mathbf Q(a_i)$ 上 R1381 的三个共轭 Jacobian $J_i$ 及原点差 $Z_i$（每个 $Z_i$ 表该标记的 $Z_1^*-Z_0^*$）。若 $Z_i$ 不是 $pJ_i(T_i)$ 中的点，三个标记同时如此。对 $[p]$ 核链由右向左的首个失败层 $m$ 有 $2\le m\le p-2$，记 $n=p-1-m$。当 R1384 的原椭圆第三位 $G_2\ne0$，这一失败一定发生。此时同一普通类群 $\mathrm{Cl}(F)/p$ 的实际商
\[
       \operatorname{Gal}\big(F([p]^{-1}Z_i:\ i=1,2,3)/F\big)
\]
在每个坐标的投影都是长 $n+1$ 的完整圆分理想，联合维数至少 $3n$。并有
\[
              n\gg_H(\log\log p)^{1/5}.
\]
这里的扩张与三条点均是原对象；增长的普通类群允许随 $p$ 变化。

## 1　三条扭与共同分裂域

$H/\mathbf Q$ 为 $S_3$，$F_b/\mathbf Q$ Galois 且含 $K$，后者由主极化的 Weil 配对。$d\nmid2p$ 时 $C_b$ 在 $d$ 好约化（右边平方自由、奇次无穷远光滑），故 $F_b$ 在 $d$ 未分歧。$H$ 的每个非平凡且在 $\mathbf Q$ 上正规的子域都含其唯一二次子域 $\mathbf Q(\sqrt{-d})$，而后者在 $d$ 分歧，所以 $F_b\cap H=\mathbf Q$。于是 $B=\operatorname{Gal}(F_bH/HK)$ 受 $S_3$ 的共轭作用为平凡；可直接在直积 $\operatorname{Gal}(F_b/\mathbf Q)\times S_3$ 取提升。$B$ 为阿贝尔群：$\delta:t\mapsto\zeta_pt$ 已在 $K$ 定义，$T_p J_b$ 是 $\mathbf Z_p[\zeta_p]$ 上无挠秩一模。这里和 R1381 §3 的同调论证相同，该环是离散赋值环，故该模自由。因而 $B$ 忠实作用于一维的
\[
          R=\mathbf Z_p[\zeta_p]/p\simeq \mathbf F_p[\ell]/(\ell^{p-1}),
                   \qquad \ell=\delta-1 .
\]

令 $F_u=HK(\sqrt[p]{u_i}:1\le i\le3)$。R1366 §§2–3 已付三个全单位在 $H^\times/H^{\times p}$ 中张成整个标准表示、只有一条积一关系；素于 $p$ 的 $HK/H$ 仍保持此事实。取三根积为一，得
\[
        V=\operatorname{Gal}(F_u/HK)
          =\{(r_1,r_2,r_3)\in\mathbf F_p^3:\ \sum r_i=0\}
\]
其中第 $i$ 根乘 $\zeta_p^{r_i}$。$S_3$ 置换坐标，$\Delta=\operatorname{Gal}(K/\mathbf Q)$ 乘 $\omega$。这是 Kummer 对偶作用，由根单位的作用直接读出。$F_bH$、$F_u$ 均对 $\mathbf Q$ 正规，故公共交域给 $B$ 与 $V$ 的共同 $S_3$ 等变商。后者是非平凡不可约标准表示，前者的 $S_3$ 作用平凡，于是交域只为 $HK$，确有 $\operatorname{Gal}(F/HK)=B\times V$。

过 $F$，原 $J_i$ 去 $\sqrt{-d}$ 二次扭后，再用 $t_b=\sqrt[p]{u_i}\,t$ 即得 $J_b$。因此全 $J_i[p]$ 定义在 $F$，均为自由秩一的 $R$ 模。$r\in V$ 在第 $i$ 坐标作用为 $\delta^{-r_i}$：比较原到 $J_b$ 的同构及其共轭，后者多乘 $\delta^{r_i}$ 而目标挠点已被 $r$ 固定。这一步保留了三条不同的真实 $u_i$。

## 2　首个真实连接过公共域仍非零

$Z_i$ 及它的整个 $T_i$ 箭头链对三个坐标互为共轭。如它不被 $p$ 除，R1381 给第一级已过，R1384 的末次全局闭合排除仅在第 $p-1$ 层失败，于是确有上述同一个 $m$。已过的 $m-1$ 个提升惟一。令 $\epsilon_i$ 为 $H/T_i$ 的特征，$\kappa_{i,m}$ 是下一箭头作用在这真实提升上的连接。R1383 给其限制到 $HK$ 是非零同态，型为 $\epsilon_i\omega^m$，在各 $p$ 位为零，处处未分歧。

这一同态限制到 $F$ 仍非零。否则它须经 $B\times V$，且为 $\operatorname{Gal}(HK/T_i)=\langle s_i\rangle\times\Delta$ 等变。$s_i$ 在 $B$ 上平凡，在目标上为负，故在 $B$ 上必零；$V$ 在 $\Delta$ 下只含 $\omega$ 而 $2\le m\le p-2$，故在 $V$ 上亦零。此处不能仅由 $F_b$ 在 $d$ 未分歧就忽略带 $p$ 次根的扩域，两个因子分别用不同角色排除。

令 $M$ 是把 $\operatorname{Gal}(\overline F/F)$ 通过三点的全 $[p]$ 连接送入 $\bigoplus_i J_i[p]$ 的像。在 $F$ 挠点全有理，故这确为阿贝尔初等 $p$ 群。它就是摘要中三组除点合成的 Galois 群。此扩张在有限位处处未分歧：在 $p$，R1384 §2 的每个实际除点已经可取在 $H_w$ 的未分歧扩域，增底 $F$ 后仍然未分歧，其他除点仅差已在 $F$ 的挠点。在其余有限位，$F\supset H$；R1383 §4 的三支点单位 Kummer 模型给这些 Jacobian 好约化，包括 $2,d$，$[p]$ 在好模型为有限 étale，点的纤维未分歧。故 $M$ 是普通 $\mathrm{Cl}(F)/p$ 的商，$F$ 无实位。

记 $M_i$ 为其第 $i$ 投影。由已过的 $m-1$ 个全局箭头，$M_i\subset\ell^{m-1}J_i[p]$。具体地，可选择全 $p$ 除点在商 $J_i/J_i[\ell^{p-m}]$ 中的像正是该唯一先前提升，任一初始除点都只需平移一个 $p$ 挠；所以其连接落在 $J_i[\ell^{p-m}]=\ell^{m-1}J_i[p]$。再模 $\ell^mJ_i[p]$ 的像恰为上述 $\kappa_{i,m}|_F$，故在这一层非零。$M$ 在 $V$ 下稳定，因为三基点已在 $HK$ 有理，选不同除点仅造成挠平移，$F$ 上的加性同态不变。由 §1，可取 $r_i=1$，因此 $M_i$ 在乘 $\delta^{-1}$ 及其逆、差下稳定，是 $R$ 子模。$J_i[p]$ 自由秩一且 $R$ 是截断离散赋值环，遂精确有
\[
                       M_i=\ell^{m-1}J_i[p].
\]

## 3　同一类群商内三条尾部及两条首层

不能由三个满投影直接相加维数。取 $r=(1,-1,0),\ r'=(1,0,-1)$ 在平面 $V$。算子 $(r-1)(r'-1)$ 在第二、三坐标之一因子为零，在第一坐标为 $(\delta^{-1}-1)^2$，即 $\ell^2$ 乘单位。于是 $M$ 含只在第一坐标上的 $\ell^{m+1}J_1[p]$ 全部，轮换得到三者的直和，维数 $3(n-1)$（$n=1$ 时此处为零）。

令 $M$ 的首层为其在三坐标的 $\ell^{m-1}/\ell^m$ 联合像，至少一维。每个坐标投影非零，故可在该层取三个坐标均非零的一个向量 $(b_1,b_2,b_3)$：每个坐标零集是严格超平面，三者的并在 $p>3$ 时不覆盖。取其任一 $M$ 中的提升。分别作用 $r-1,\ r\in V$，所得元素已在下一层，且模 $\ell^{m+1}$ 为 $(-b_1r_1,-b_2r_2,-b_3r_3)$，故此层至少二维。因此真实联合维数至少 $3(n-1)+2+1=3n$。特别即便首个连接在三个坐标恰共线，共同域仍检测到真正的第二层和三条独立尾部。

## 4　固定域的偶 K 群与增长率

$\kappa_{i,m}|_{HK}$ 已迫普通类群 $\mathrm{Cl}(HK)/p$ 有角色 $\omega^m=\omega^{-n}$ 的非零商。所有 $p$ 上素位由 $\Delta$ 逐个固定（$H$ 未分歧，$K$ 全分歧），故 $S$ 类群与普通类群的这一非平凡分量相同。由 R1291 §1 的一般数域定理，必有 $p\mid\#K_{2n}(\mathcal O_H)$，这里 $1\le n\le p-3$，没有在 $n$ 变化时删去其群阶的素因子。因此即使只用每个固定偶 $K$ 群的有限性，在任何无界 $p$ 子列中首失败的 $n$ 都趋向无穷。

还可给出统一速率。Bayer-Fluckiger、Emery、Houriet，*Hermitian lattices and bounds in K-theory of algebraic integers*，Documenta Mathematica, Extra Volume Merkurjev (2015), **Theorem 1.1，印刷 p.72**，对 $D=[H:\mathbf Q]=6$、$N=2n\ge2$ 给
\[
 \log \operatorname{card}_{l}K_N(\mathcal O_H)_{\mathrm{tors}}
 \le(2N+1)^{71N^4D^3}D^{293N^5D^5}|\mathrm{disc}(H)|^{528N^5D^4},
 \qquad l=\max(D+1,2N+2).
\]
$\operatorname{card}_l$ 是商去阶数不超过 $l$ 的元素所生子群后的阶。[原文第 2 页](https://ems.press/content/book-chapter-files/27436#page=2)。若 $p>l$，左边至少 $\log p$。再取一次对数，$N^4\log(2N+1)\ll N^5$，且 $D,\mathrm{disc}(H)$ 固定，得 $\log\log p\le C_H n^5$。若 $p\le l$，对 $p>7$ 则 $n\ge(p-2)/4$，同样给所述下界。四个 $H$ 有限，可取共同常数。

因此若这些明确的公共域的普通 $p$ 类群秩在一子列有界，则对该子列充分大的原 $c=1$ 候选，必有 $Z_i\in pJ_i(T_i)$ 且 $G_2=0$，即原椭圆第三位也消失。本篇给增长类群及固定椭圆深度的两种真实必要去向；尚无这些变化域的相反一致上界，也没有据增长本身排除原候选。全文纸面，无数学程序。
