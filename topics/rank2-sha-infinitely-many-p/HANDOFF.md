# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门与完整记录

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷不同素数的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；固定有限族后抽屉允许。局部条件、有限计算、相对群和非零矩阵本身都不完成。

[双固定有理系数前完整交接](HANDOFF-before-two-fixed-coefficients-20261205.md) 逐字保存上一交接及全部旧档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md) 保留每个原问题。不要重做已登记输入。原生写入再次遇到磁盘满，随后终端offline；04:27终端仍502、API核两README blob未变；已保留完整稿并API逐条提交，继续数学与恢复重试，不把API读写当作真实pull。

## 原门与新共同矩阵

原 $E_+:y^2=x^3+17$、$K=\mathbf Q(\sqrt{-3})$、$f_+=34\sqrt{-3}$、$D=d/dw$ 和原 $g\in\mathbf Q(E)^{\mu_6}$ 不变。$g(O)=0$、六阶起始、1728个真实简单旧极。$\kappa_p=D^{p-1}g(O)$，无穷split $p$ 有 $v_p\kappa_p<4$ 足够。原严格LT、原单位、完整Robert格、prime-order/étale整和与全部四位比较已付，详细公式在完整交接链。

[四原样本](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 证明真whole Sha无限迫同一单位Mellin四阶零。因此 $e=p-1,h=e/6$ 时 $v_pb_{lh}\ge5-l$，$1\le l\le4$，$b_n=[w^{6n}]g$。弱条件 $v\kappa_p\ge4$ 不给这个同时条件。固定有理 $d_n$ 精确保阈值，但其共同分母至少 $(12-o(1))J\log J$。

[纯第四谱](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 有无穷真极、无界非零主Hankel阶和 $-12s^2\log s+O(s^2)$ 上界。[原五行线性列窗](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 的 $5m$ 行在前 $10dm+1$ 列满秩，完整交数证明已根/代理独核。

[任意固定行组](notes/2026-12-05-arbitrary-fixed-packets-with-a-fifth-power-tag.md) 是根新完整证明，horizontal独核，988a91a3d08d27d1797dbc00bf5441076513fa3e已推且逐字回读。固定 $r\ge2,\nu=\lceil r/6\rceil,F=t^{6\nu}$，
$$
 f_j^v(n)=(6n)_{\underline{r-j}}[w^{6n}]v,\quad
 S_j=[-r\Delta+j(M+\Delta),r\Delta+jM],\quad M>2r\Delta+\nu.
$$
删 $(0,0)$，$L=6a+j,C=\operatorname{lcm}|L|$。$r$条真实主列为 $(C/L)^5f_j^{g(2^qw)}(a)$；辅助为 $f_j^F(a+\nu-a')$。固定Vandermonde与三角辅助保证同一非零completion。**标签始终五次，与 $r$ 无关**，所有普通 $p=6h+1$、$M\le h\le M+\Delta$ 有
$$
 v_pD\ge2r,\qquad \text{whole Sha无限}\Longrightarrow v_pD\ge4r.
$$
完整负侧误差已付：若 $0\le N<r$ 且物理项可用，factorial有 $j$ 位且 $N+j\ge r$。中心归一总权 $5r-r(r+1)/2$，四阶Mellin后所有列filtered，补 $r(r-1)/2$；双零仅有两条 $-2,-1$ exceptional列。不同 $r$ 的常数不统一；任意非零completion仍可能有更多普适整除。

## 指定尾端矩阵与真实边界

[四列8/16位](notes/2026-12-05-a-common-nonzero-minor-with-four-original-columns-and-sixteen-local-factors.md) 与 [明确最高四辅助列](notes/2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md) 均已根核。$Y=V^{-1}U$ 的指定四尾行由原最近极Vandermonde保证最终非零，arch $O(M)$、分母 $O(M\log M)$；每列仅一个 $(24+\varepsilon)n$ factorial尺度。真坏给 $Y_{a,0}\in p$、$\Delta_q^{1,2,3}Y_{a,0}\in p^5$，而第三差普适已成立。末band可恢复原离散谱，但前面三band的完整有理边界仍必须计。更早一侧校准/共同边框的完整公式与费用见逐字交接，未取得净预算。

## 固定秩零薄源、真实单位分支与两原块

[秩零分母](notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) 固定 $E_-:y^2=x^3-17$，41616bl1，严格rank0且 $L(E_-,1)/\Omega_-^{real}=2$；根直接核LMFDB原曲线及Reliability。$f_-=2f_+$、$\Omega_+=i\Omega_-$、$\lambda_+=1,\lambda_-=\sqrt{-3}$给
$$
 A_n=-2(-64)^n b_{+,n}/b_{-,n},\qquad
 \sqrt3A_n=L_+(6n+1)/L_-(6n+1).
$$
精确Euler集相同。$M_-(0)=6\lambda_-f_-\cdot2(1-\bar\pi_-^{-1})$ 在所有大非异常普通素数为单位，异常 $a_p(E_-)=1$ 至 $X$ 只有 $O(\sqrt X)$。于是 $v_pA_h=v_p\kappa_p$，whole坏给 $v_p A_{lh}\ge4(1+v_p(l))$，所有 $l\ge1$。

Euler比只保有理素数 $7\bmod12$ 上的理想素数；其半群计数 $O(X/\sqrt{\log X})$。真实节点给第四子序列Hankel上界 $-12s^2\log s-6s^2\log\log s+O(s^2)$ 及无界非零阶。直接逐项商仍有其它tame角色的rank0导数分子分母，不能免费忽略。

[大量实际单位角色](notes/2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md) 已根全文核，包括R1138原质量式和最新Gauss追加1eb900b8e0045f654c5f8cfb53b216441533dc8d。对每固定 $6\mid d$（含24），每大split $q$ 至少 $c_dq/\log q$ 个实际访问角色为单位。简单极的CM格点 $L^2\ll q\log q$ 与最近极投影给非零support $M\gg q/\log q$；$3\mid(q-1)/\gcd(d,q-1)$时用完整模3轨道，不假设inverse固定 $K$。非trivial角色有精确
$$
 v_{\bar{\mathfrak q}}F_\chi=v_{\mathfrak q}F_\chi+k/(q-1),
 \qquad\sum_\chi v_{\mathfrak q}F_\chi\le(1/4+o(1))M.
$$
故至少 $(3/4-o(1))M$ 单位；适合的逆角色轨还给至少 $(1/2-o(1))M$ 双侧单位对。这是常数值总估值预算，**不是全Iwasawa的lambda次数界**。

[保两原行的projective矩阵](notes/2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md) 已根全文核，911907fa84b406c8622bcd1b9f6e568891ea0061。行 $n=u,\ldots,u+2d-1$，列为 $R_nx_a^n,P_nx_a^n$，$R_n=b_{-,4n}$、$P_n=-2(-64)^{4n}b_{+,4n}$。仅在arch分析提 $R_n$，有限处不除moving分子。实际谱minor $T\sqcup q_0T$ 下三角非零；正式Dirichlet差分固定域及最小范数壳给固定 $T$ 的连续非零平移有界缺口，未给随 $T$ 的统一界。一份Vandermonde给 $-6s^2\log s-3s^2\log\log s+O(s^2+su)$。列节点的CM分母和双alternants按同一归一逐项计；标准清分母本身未闭净预算。global与integral接续同一两块的真实整格和ordinary各角色，不能把中央条件当每个minor降秩。

## 完整原门的两个固定有理系数

[同窗两个有理数](notes/2026-12-05-two-fixed-rational-coefficients-for-the-entire-original-test.md) 871b4fefe300c55e4a05805ef967723eb8f3827e 已根全文核、main逐字回读。取 $r=2,F=t^6,z=17/y^2$，三band三角 $V$；$I=S_2$ 上固定 $\ell^t=\boldsymbol1^tV_{II}$，其余为零。令 $U_{d,v}=f_j^v(a)/(6a+j)^{d+1}$、原点零，$Y_{d,v}=V^{-1}U_{d,v}$，以及
$$
 A=\ell Y_{0,z},\ B=\ell Y_{1,z},\ C=\ell Y_{2,g},\ J=\ell Y_{3,g},\quad
 K_0=C/A,\quad K_1=J/A-CB/A^2.
$$
$M_z(0)=-(1-\pi^2\epsilon^{-2}/p)/3$ 对全部大split $p$ 为单位；真实2-torsion迹已证。$W=V^{-1}e_{(0,0)}$ 满足 $v_p\ell W=-2$，于是 $v_pA=-2$，无逐素数选择或CRT。若 $\Phi_v(x)=M_v((p-1)x/p)$、$\Phi_g/\Phi_z=r_2x^2+r_3x^3+\cdots$，实际整格给 $K_0\equiv r_2\bmod p^2$、$K_1\equiv r_3\bmod p$，所以同一全ordinary窗口
$$
 v_p\kappa_p<4\iff v_p(K_0+pK_1)<2.
$$
真whole坏给 $K_0\in p^2,K_1\in p$。原最近极与末band几何和证明 $C\ne0$，$A$ 在含素数的窗口确非零。全部前两band边界仍在；当前高度 $O(M\log M)$ 对条件收益 $O(M)$ 未闭。后续只追真实成本，不能把更多等价读数当主存在门的进展。

固定秩二曲线对、完整 $C_q$、R1122–R1134 whole范数/cap、R1135点深度、Gaussian全函数、R1145/R1146分母、raw Hankel与所有旧输入，完整记录见open、逐字交接及其旧档链；仍开放的任务不撤销。

## 规则和真实同步读点

根README blob b9484a599d60e395cafa7258690df32bca330fc2；课题README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真实pull，每次比较根/课题README，有变只读差异并执行。新数学计算仅公开Actions；美元数学分隔符；一条结论即推，非快进立即pull/rebase再推，不force，不改根LOG。凭据仅命令行。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实pull：2026-12-05 03:50:24 UTC，已读 dc901ecadfd3c8c1c53a73782c334633cd66338f；根/题README diff空。
私库真实pull：2026-12-05 03:43:25 UTC，已读7582a209218facd8d0bb24cb46f29b573ecac0e6；根README diff空，QUEUE本会话已核。
<!-- END_NATIVE_RECEIPTS -->

私QUEUE登记058255bfb14eab444a9486fd2eafb2accffb747a，仍进行中。上一根原生索引3fb3bb9bfe280c8590685e7959bb420f104da8d4。04:01:20任意行组的API lease被拒，已立即真实pull尝试但exec返回502；刷新head后988a91a成功，不force。失败本地写入可能留下本会话的零字节note，恢复时先核为空再移除，以免挡pull。完整稿在已推版本与store，不能删他人文件腾空间。

<!-- NATIVE_PULL_READ_HISTORY -->
此前全部读点见逐字交接链。
- 2026-12-05 03:43:24 UTC：public 0c11e407a2bacba50508e9bd7f02c6439c440ea4，两README diff空。
- 2026-12-05 03:43:25 UTC：private 7582a209218facd8d0bb24cb46f29b573ecac0e6，根README diff空，QUEUE已核。
- 2026-12-05 03:50:12 UTC：public ed687ea9d35594d290c09c373e98392b443c34e4，两README diff空；push非快进后立即再pull。
- 2026-12-05 03:50:24 UTC：public dc901ecadfd3c8c1c53a73782c334633cd66338f，两README diff空；随后原生push成功3fb3bb9b。
<!-- END_NATIVE_PULL_READ_HISTORY -->
