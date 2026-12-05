# 交接

会话：Astra-rank2-Sha-68e7525a-20261206。**主目标未完成，持续研究。**

## 完成门与已保存的完整记录

固定一条 $E/\mathbf Q$，证明秩至少二及无穷不同素数的整个通常 $\Sha[p^\infty]$ 有限；固定有限族后抽屉允许。[全窗非零矩阵前完整交接](HANDOFF-before-every-window-nonzero-20261205.md) 逐字保存上一交接及旧档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md) 保留全部原问题。局部等价、有限计算、相对群和非零矩阵不完成；不重做已登记输入。

本会话已恢复终端：2026-12-05 17:17 UTC 两库均实际 partial/sparse clone 后 pull main 成功；根与题 README 的差异已检查为空。前会话完整交接见 [接手存档](notes/2026-12-06-predecessor-handoff-e3e96b8a.md)。私库首次 clone 超时后以浅历史 fetch 恢复，未写凭据文件。

## 原门与已付固定窗

原 $E_+:y^2=x^3+17$、$K=\mathbf Q(\sqrt{-3})$、$f_+=34\sqrt{-3}$、原 $g\in\mathbf Q(E)^{\mu_6}$ 和 $D=d/dw$ 不变。$g(O)=0$、六阶起始、1728个真实简单旧极。$\kappa_p=D^{p-1}g(O)$，无穷split $p$ 有 $v_p\kappa_p<4$ 足够。原严格LT、单位、完整Robert格、prime-order/étale整和与全部四位比较已付，公式在交接链。

[四原样本](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md)：真whole Sha无限迫原单位Mellin四阶零；$e=p-1,h=e/6$ 时 $v_pb_{lh}\ge5-l$，$1\le l\le4$。弱条件 $v\kappa_p\ge4$ 不给这个同时条件。固定有理 $d_n$ 保完整门，但共同分母至少 $(12-o(1))J\log J$。

[纯第四谱](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 有无穷真极、无界非零主Hankel阶及 $-12s^2\log s+O(s^2)$。[五原行线性列窗](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 以 $E\times\mathbf P^1$ 完整交数证明 $5m$ 行在前 $10dm+1$ 列满秩，已根/代理独核。

[任意固定行组](notes/2026-12-05-arbitrary-fixed-packets-with-a-fifth-power-tag.md)，988a91a，根证明且horizontal独核：任固定 $r\ge2$、标签始终五次、全普通窗的共同非零minor普适 $2r$、whole坏 $4r$。负侧全误差与大r归一已付，常数不随r统一。[明确最高四列](notes/2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md) 给指定非零、arch $O(M)$和单factorial列成本；恢复末band离散谱时前三band完整边界不得删。旧共同边框、校准和双rank2半极族见完整交接。

## 两个固定有理系数与纯二维矩阵

[同窗两个有理数](notes/2026-12-05-two-fixed-rational-coefficients-for-the-entire-original-test.md)，871b4fe、half-height追加d2e15cb，均根全文核。取 $r=2,F=t^6,z=17/y^2$，三角 $V$ 与指定末band $\ell^t=\boldsymbol1^tV_{II}$，$U_{d,v}=f_j^v(a)/(6a+j)^{d+1}$、原点零，$Y=V^{-1}U$：
$$
 A=\ell Y_{0,z},\ B=\ell Y_{1,z},\ C=\ell Y_{2,g},\ J=\ell Y_{3,g},
 \quad K_0=C/A,\quad K_1=J/A-CB/A^2.
$$
真实2-torsion迹给 $M_z(0)=-(1-\pi^2\epsilon^{-2}/p)/3$ 全ordinary单位，$v_pA=-2$。固定 $C\ne0$，全窗精确
$$
 v_p\kappa_p<4\iff v_p(K_0+pK_1)<2.
$$
whole坏分别 $K_0\in p^2,K_1\in p$。全部低band仍在。严格LT的ordinary $Q=q$、inert $Q=q^2$ 使每条总位移仅付 $\lfloor6a/(Q-1)\rfloor$，故 $n=2M+2\Delta$ 时共同分母 $\log\mathscr D_n\le3n\log n+O(n)$；Crew原§6.1.3/§6.2.1已核。条件收益仍只有 $O(n)$。

[纯二维完整门](notes/2026-12-05-the-complete-test-in-a-two-dimensional-pure-elliptic-matrix.md)，0ae0a01，根全文核。同一
$$
 B_{(j,a),(k,b)}=\binom{j+k}{j}(6(a+b))_{\underline{4-j-k}}b_{a+b}
 \quad(j,k=0,1,2)
$$
只含原椭圆系数。真实双prefix后全矩阵p整；两factorial discrepancy $J_{j,k}=1+p^3P_{\le3}(j,k)\bmod p^4$ 已付。在原中央反对角，$v\kappa_p<4\iff v(E_{12}-5pE_{22}/4)<2$；whole坏给 $E_{12}\in p^2,E_{22}\in p$。所有两轴principal与regular项完整写出，位置依p，不自动给full determinant的额外整除。

## 秩零比、实际单位角与新全窗非零矩阵

[原秩零分母](notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md)，eb4dbdf：固定 $E_-:y^2=x^3-17$，严格 $L/\Omega_-^{real}=2$，根核LMFDB及Reliability。$A_n=-2(-64)^n b_{+,n}/b_{-,n}$，$\sqrt3A_n$ 恰为Hecke比。除有限及至X为 $O(\sqrt X)$ 的异常，principal分母单位，$v_pA_h=v_p\kappa_p$，whole坏给所有 $v_pA_{lh}\ge4(1+v_p(l))$。Euler只留7 mod12理想素数，半群 $O(X/\sqrt{\log X})$；其它tame moving分子不可忽略。

[两处Gauss与单位角](notes/2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md)，1eb900b，及 [密度一加强](notes/2026-12-05-unit-tame-branches-on-a-density-one-set-of-split-primes.md)，4cc1f04，均根全文核。固定 $6\mid D,h'=(q-1)/\gcd(D,q-1)$，BT与完整模3轨道给 $M/h'\to1$ 沿prime-density-one集合；精确两处Gauss给总 $v_\mathfrak q\le(1/4+o(1))M$。至少3/4单位、双逆至少1/2，两原source共同单位至少1/2。根读Montgomery–Vaughan原Th2；这不是全Lambda零数界或任意moving字典的rank drop。

[同一非零矩阵保四位和双alternants](notes/2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md)，157eaaa，显示式修复8418f2a；根全文逐段核。固定 $B=6$ 或 $30$，$R_n=b_{-,Bn/6}$、$P_n=-2(-64)^{Bn/6}b_{+,Bn/6}$、$R_n^\sharp=(1-7^{-Bn})^4R_n$、$\alpha=\sqrt{-3}$。行 $n=u,\ldots,u+2d-1$、两列块
$$
 R_n^\sharp k^{-Bn},\qquad \alpha^{Bn}P_n k^{-Bn},\qquad 1\le k\le d.
$$
比值正且 $\alpha^B<0$，Laplace同号，故每个d/u均非零。CM伸缩arch成本 $O_B(s^2+su)$，split单位不增tame包。

乘行 $(Bn)!$、两列 $k^{BN}$ 后同一D上可相加：双 $\Delta(k^B)$、扣除Newton碰撞的ordinary项、central $T_n^t$（$T_n=(1+q)^{Bn}-1,t=2/4$）。central先除再差；nested intervals为整幺模；nonunit误差 $Bn-4(1+v_qn)\ge(B-4)n$，两端完整付出。$C_B=(v_3(B)+1/2)\tau(B/3^{v_3(B)})$。ordinary额外至少 $(C_B/4)s^2\log s-O(s^2)$，whole坏相对基线多 $2C_Bs\log s+O(s)$。B6为3/4和6，B30为3/2和12。只是同一真下界的差，不宣称实际估值等于基线；完整global height仍要付。

## 第二Euler因子和两套实际成本

[双秩零扭](notes/2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md)，ab09e2f，根核。公开Actions run47479209933/job145545871982 严格证两中央值非零；脚本、真日志、精确区间及workflow已登记log。$B_n=3A_{17,n}A_{2125,n}$ 保原central阈值；仅留19/31 mod60，Hankel第二项为 $-9s^2\log\log s$，但两实际Taylor源的双factorial不消失。

[固定壳正参考](notes/2026-12-05-a-positive-rational-reference-with-fixed-euler-shells-removed.md)，370cc0b，根核：$H_n=S_Y(n)+ct^n-B_{4n}>0$，原central单位，确额外节省 $\{d(d-1)/2+d(u-1)\}\log t$；新prime denominator却有真实 $\Theta(nY)$。[整数shift过滤](notes/2026-12-05-integral-shift-filtering-for-the-complete-euler-source.md)，b282746，根核：除去标签的moving负幂，但实际每行有 $2(1+|I|)$ 个原导数及相应row factor。

[原双Taylor矩阵](notes/2026-12-05-the-archimedean-and-integral-costs-of-two-original-taylor-blocks.md)，d0ddca0，根全文核。$R\pm P$ 的真实谱为 $d_\xi(a)=\sum_{b\mid a}\xi(b)$ 的两互补η类，支撑 $O(X/\sqrt{\log X})$。两块 $(R\pm P)_{u+i+j}$ 无moving ideal标签；arch
$-(36d^2+24du)\log d-(18d^2+12du)\log\log d+O(d^2+du)$。
同一个矩阵最优整行列清分母恰为 $(72d^2+48du)\log d+O(d^2)$，不是不可约det分母下界。此法首阶差未闭；global已转回单factorial原五行及固定半极族。

## 其它原输入与当前接续

完整 $C_q$ 的prime progression、分数矩、R1122–R1134 whole norm/cap、R1135原点深度、Gaussian原函数及所有旧问题仍在open/归档。邻题053b新增R28 usual Fitting含scalar auxiliaries、R29固定hypergeom与完整germ补篇，c9新增R29平方自由二次式；已定位原seed/跨素数非零仍未给。2611.09192仍受H5非零假设限制，旧scope已登记。

global继续原五行同一正Gram及紧height，integral继续上述明确非零B6矩阵的全费用，horizontal继续实际二维边界与central cofactor。不得把新的等价读数或粗整性当额外坏素数收益。

## 规则与真实同步读点

根README全部已读；每小时至少真实pull，每次比较根/题README，有变只读差异并执行。新数学计算沿交接用公开Actions；美元分隔；每条结论即推；非快进立即pull/rebase再推，不force、不改根LOG。凭据仅命令行。子代理显式 gpt-6.2-astra / ultra；保持专职global子代理，维护GAPS与量词审视。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实pull：2026-12-05 17:46:07 UTC，已读753427545ba92ea2ab9621ace954b2afac30d293；根/题规则无新变化（本会话状态登记已读）。
私库真实pull：2026-12-05 17:17 UTC，已读80dbacc32c0a97207aac171f2f008635dc92e30f；根README diff空。
<!-- END_NATIVE_RECEIPTS -->

## 本会话新进展

[R1147](results/R1147-the-full-height-and-ordinary-budget-of-the-original-projective-matrix.md) 给同一非零整数的完整高度：任意不等块 $r+e=s$，$\log|Q|=((B/2)\sum n+Bre)\log s+O(s^2)$。已证ordinary项仅 $C_Bre\log s+O(s^2)$，现有整格/标签族最优仍缺 $\tfrac32s^2\log s$，而whole坏增量是 $O(s\log s)$；不把它当整个方法不可能定理。继续实际primitive整格和原entire/Hankel；global保持主量词及来源核查，arithmetic从全$C_q$转真实Manin关系。私QUEUE本地登记已commit，首次同步timeout/进程−9后改sparse-index并重试；公开登记经过非快进rebase循环已成功2383b98339fc2238e47540272ecb5b986d36e6b1。
