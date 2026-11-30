# R1453　原 connected-line Čech 包的纯投影与第一个单位矩

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。**已证明下列实际有限行及矩界；原整 $\Omega$、低 $p$ 位及 $I/pI$ 共同根仍 OPEN。** 全文纸证，未执行数学程序。

本篇只处理原无 $D_0$ 支撑的 supersingular 邻域。原 centre frame 在不同 ordinary 分支使用不同的商核，不能把整个包当成一个固定的 Q-only 函数杀掉。保留该 connected-line 索引后，纯 $U_m$ 投影化成一个明确的 $p$ 项行；它的零次与奇数矩精确为零，前 $m$ 个正矩模 $p$ 为零，而第 $m+1$ 矩是明确单位。

## 1. 原包为何有两个线索引

保持
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad r_\ast=m-1,
\qquad G=\operatorname{PGL}_2(\mathbf F_p).
\tag{1453.1}
$$
$p\equiv3\pmod4$，所以 $m$ 奇、$r_\ast$ 偶。

取同一原 full-six/full-$p$ 模型的一个无支撑 supersingular 点 $s$。这包括 R1018 的 $b_s=0$，但排除三个 $b_s^3=1$ 的支持 CM 支。先在全部 Weil 分支上工作，再作原标量与六层下降。

以 $\mathcal L=\mathbf P^1(\mathbf F_p)$ 标记 full 模型的 ordinary connected lines／所附节点。对 $v\in\mathcal L$，令
$$
F_v=G_0(b_v)^2,\qquad
G_0(b)=\frac{(b-1)^2}{b^2+b+1},
\tag{1453.2}
$$
其中 $b_v$ 是实际商 $E\to E/\langle v\rangle$ 连同原六标记的靶参数。它不依赖 $v$ 的生成元。原 R1018 §§3–4 的同源与标记比较说明：所有 $F_v$ 在这个 raw 闭点有同一个非零剩余值。选其一个共同未分歧单位提升 $F_s\in W^\times$。

在该 raw 完备局部环的 rigid tube 上，$F_v/F_s-1$ 拓扑幂零，所以
$$
f_v=\log(F_v/F_s)
\tag{1453.3}
$$
收敛。这里不宣称每个含分母的 log 项在 whole node 上整；使用的是实际解析函数，其在原合法相对重叠上的限制与有限 Picard log 相同。不同 $F_s$ 改变的是所有 $f_v$ 的同一个常数。

选原 Cartan 的 trace-zero 元素
$$
S=\begin{pmatrix}0&1\\-3&0\end{pmatrix}\in G .
\tag{1453.4}
$$
它在 projective 群中为无 $\mathbf F_p$ 固定点的 involution。原 N-normalizer 是
$$
N=C_G(S)=C_{\rm ns}\rtimes\langle\iota\rangle .
$$
确切地，若 $gSg^{-1}$ 与 $S$ projectively 相同，则线性代表满足 $gSg^{-1}=\pm S$；两种情形分别给 Cartan 与其另一陪集。

原 ordinary 商在 connected line $\ell$ 上取核 $S\ell$，不是一个不随 $\ell$ 变化的固定线。因此原 centre–node／tail–node 包的 logarithmic 输入是
$$
h_\ell=f_{S\ell}.
\tag{1453.5}
$$
其 Čech 方向是 R1018 的 $e_D/e_I$：在所述无支撑 tube，line 的 canonical frame 为 $1$，取 tail frame $F_s^{-1}$、相应 node frame $F_{S\ell}^{-1}$，则 tail–node 过渡正为 $F_{S\ell}/F_s$；另一接口同时运输。原模 $\pi_0^m$ 平凡化仍按 R1018 §6、R1196 §§3–4 使用。

固定一个 $v$ 时，$F_v$ 确为 Q-only，且它的 stabilizer 包含单幺群。但 (1453.5) 的两个索引联动，整个包不是这个单函数的表示。以左作用约定 $g(f_v)=f_{gv}$，有
$$
(g h)_\ell=g(h_{g^{-1}\ell})
=f_{gSg^{-1}\ell}.
\tag{1453.6}
$$
这也直接证明 $h$ 为 $N$-固定。该式保留了原 quotient-isogeny 的实际目标与原 connected line。标量换基保持核线和标记，故这里的作用确经 $G$；不是丢掉一个未核的中心 character。

## 2. 纯整投影的精确 $p$ 项行

令 $V_m$ 为 R1195 的最高有限 cuspidal 型，$\chi_m$ 为其普通 character，$\dim V_m=p-1$。原整算子是
$$
U_m=p\,e_{V_m}e_N.
$$
因为 $h$ 为 $N$-固定，中央 character 公式准确给
$$
U_m h=\frac1{p+1}\sum_{g\in G}\chi_m(g^{-1})\,g h.
\tag{1453.7}
$$
此处系数来自 $p\dim V_m/|G|=1/(p+1)$，不是另选的 scalar。

取 $\ell=\infty$，则 $S\infty=0$。所有 $gSg^{-1}$ 都无有理固定点，所以 $gSg^{-1}\infty$ 只取有限 $q\in\mathbf F_p$。置
$$
\boxed{
\mathfrak c(q)=\frac1{p+1}
\sum_{\substack{g\in G\\gSg^{-1}\infty=q}}\chi_m(g^{-1})\in W .
}
\tag{1453.8}
$$
原角色值及 $p+1$ 的单位性给其整性。于是
$$
\boxed{(U_mh)_\infty=\sum_{q\in\mathbf F_p}\mathfrak c(q)\,f_q.}
\tag{1453.9}
$$
其它节点由原真实 $G$ 作用运输。该式是在 full 包中、作原 Serre trace 以前的精确行；并未省去后来拉回／推前的节点分歧或六层尺度。

## 3. 纤维准确为 $n_qTC$

记 $C=C_{\rm ns}$ 为 projective nonsplit Cartan，$|C|=p+1$；令
$T$ 为固定 $0,\infty$ 的 split Cartan，$|T|=p-1$，
以及 $n_q=\left(\begin{smallmatrix}1&q\\0&1\end{smallmatrix}\right)$。
则
$$
\{g:gSg^{-1}\infty=q\}=n_qTC.
\tag{1453.10}
$$

证明如下。$C$ 在 $\mathcal L$ 上自由且传递。若 $gSg^{-1}\infty=0$，选唯一 $c\in C$ 使 $c\infty=g^{-1}\infty$。由 $cS=Sc$ 于 $G$，
$gc$ 同时固定 $\infty$ 和 $0$，故 $gc\in T$。逆向显然。
而 $T\cap C=1$，所以该乘积的表示唯一，纤维恰有 $p^2-1$ 个元素。
一般 $q$ 左乘 $n_q$ 即得。

对 $V_m$ 的表示 $\pi$，取两个真实 tame 平均 $e_C,e_T$。由 (1453.10)，
$$
\boxed{
\mathfrak c(q)=(p-1)
\operatorname{Tr}(e_Ce_T\pi(n_{-q})\mid V_m).
}
\tag{1453.11}
$$
两平均的分母均为 $p$ 单位。此式只用实际有限群，没有把 $\mathbf F_p$ 矩阵的 Teichmüller 代表当成一个二维特征零表示。

## 4. 模 $p$ 的完整多项式行

R1195 (1195.5) 对任意实际稳定格给
$$
\overline V_m^{\,\mathrm{ss}}=W_\ast\oplus\eta,\qquad
W_\ast=\operatorname{Sym}^{2r_\ast}k^2\otimes\det^{-r_\ast},
\quad \eta=\det^m.
\tag{1453.12}
$$
$\eta$ 在 $T$ 上非平凡，故 $e_T\eta=0$。
对 (1453.11) 的实际稳定格取模 $p$，再沿组成列取 trace，因而只须算 $W_\ast$。

为避免左右作用含糊，使用其同构模型
$\operatorname{Sym}^{2r_\ast}(k^2)^*\otimes\det^{r_\ast}$：
$$
(\rho(g)F)(X,Y)
=(\det g)^{r_\ast}F(g^{-1}(X,Y)^t).
$$
两条 fixed lines 为
$$
v_C=(Y^2+3X^2)^{r_\ast},\qquad
v_T=X^{r_\ast}Y^{r_\ast}.
$$
Cartan／split torus 的权区间都没有第二个平凡权，所以两线各一维。
$e_T$ 准确提取中间系数。记 $e_Cv_T=\mathfrak b_m v_C$。
在 $(0,1)$ 评价并以 $C$ 的 projective 代表取和，因 $r_\ast$ 为偶，
$$
\mathfrak b_m
=\frac1{p+1}\sum_{t\in\mathbf F_p}
\frac{t^{r_\ast}}{(t^2+3)^{r_\ast}}
\quad\text{于 }k.
\tag{1453.13}
$$
$t^2+3$ 从不为零。将分母逆幂换成 $(t^2+3)^{m+1}$ 后，
总次数 $3m+1<2(p-1)$，只有 $t^{p-1}$ 项可被全 $\mathbf F_p$ 求和读到。
它来自指标 $(m+1)/2$，给
$$
\boxed{
\mathfrak b_m
=-\binom{m+1}{(m+1)/2}3^{(m+1)/2}\in k^\times .
}
\tag{1453.14}
$$
所有阶乘均小于 $p$。

由 $e_Ce_T$ 的秩一 trace，
$$
\boxed{
\overline{\mathfrak c(q)}
=-\mathfrak b_m\,
[X^{r_\ast}Y^{r_\ast}]
\bigl(Y^2+3(X-qY)^2\bigr)^{r_\ast}.
}
\tag{1453.15}
$$
在上述左作用中，$\rho(n_{-q})$ 初给 $+q$；但这里的中间系数是 $q$ 的偶多项式，故与所写 $-q$ 完全相同。

令右侧中间系数为 $C_\ast(q)$。其次数准确为
$r_\ast=(p-3)/2$，不是 $2r_\ast=p-3$：
$$
[q^{r_\ast}]C_\ast(q)
=3^{r_\ast}\binom{2r_\ast}{r_\ast}\in k^\times .
\tag{1453.16}
$$
因为 $r_\ast$ 偶，最高项的符号为正。特别
$$
\overline{\mathfrak c(0)}
=-\mathfrak b_m
\binom{r_\ast}{r_\ast/2}3^{r_\ast/2}\in k^\times.
\tag{1453.17}
$$

## 5. 真实 Teichmüller 矩的准确截止

定义
$$
\mathcal M_0=\sum_{q\in\mathbf F_p}\mathfrak c(q),\qquad
\mathcal M_j=\sum_{q\in\mathbf F_p}
\mathfrak c(q)\widehat q^{\,j}\quad(j\ge1),
\tag{1453.18}
$$
其中正次时 $\widehat0^{\,j}=0$。

首先，(1453.8) 对全部纤维求和给非平凡不可约 character 的全群和：
$$
\mathcal M_0=0.
$$
再以 $\operatorname{diag}(-1,1)\in N$ 对 $g$ 共轭，它固定 $\infty$、把 $q$ 送到 $-q$，且保持 character。因此
$\mathfrak c(-q)=\mathfrak c(q)$ 严格成立，遂有
$$
\boxed{\mathcal M_0=0,\qquad
\mathcal M_j=0\ \ (j\text{ 为奇数}).}
\tag{1453.19}
$$
这里是 $W$ 中的精确等式，不只是剩余式。

对 $1\le j\le m$，(1453.15) 的总次数至多
$r_\ast+j\le2m-1=p-2$，所以有限域幂和给
$$
\mathcal M_j\in pW.
\tag{1453.20}
$$
第一个非零剩余矩在 $j=m+1$。这时只有 (1453.16) 的最高项给总次数 $p-1$，因此
$$
\boxed{
\overline{\mathcal M_{m+1}}
=\mathfrak b_m\,3^{m-1}
\binom{p-3}{m-1}\in k^\times .
}
\tag{1453.21}
$$
不能把这个单位槽误写成二次矩：对当前 $p>37$，$\mathcal M_2\equiv0\pmod p$。

另外，对 $j\ge1$，
$\mathcal M_{j+p-1}=\mathcal M_j$ 精确成立，而
$\mathcal M_{p-1}=-\mathfrak c(0)$ 是单位。
这些只是同一真实有限行的 Teichmüller 周期，不是新算子 $Q^2$ 的谱断言。

## 6. 首 $p$ 位与仍须保留的实际输入

(1453.20) 使
$$
\mathcal D_j:=\mathcal M_j/p\in W
\qquad(2\le j\le m-1,\ j\text{ 为偶数})
\tag{1453.22}
$$
成为原纯投影强制的确定有限群常数。它们由 (1453.8)、(1453.18) 定义，未被设为零，也尚未在本文求出其模 $p$ 闭式。

若在同一实际 Q-only 函数的一个合法解析代表中写
$f_q=f(u,\mathcal F_u(y,\widehat q x))$，
则对连接变量作 Taylor，(1453.9) 的相应系数乘子正是 $\mathcal M_j$。
整个有限和不依赖函数代表；但单个 Taylor 项仍须保留真实 torsion 关系、Honda／物理 frame 以及原节点 Jacobian，不能据一个任意延拓分别宣布其为规范 raw 系数。
特别，低矩虽模 $p$ 为零，其 $\mathcal D_j$ 会进入下一 $p$ 层，不能在 fixed-$P$ reader 中删掉。

本篇把此前不能删除的 piecewise connected-line 补偿落实为精确有限输入，并付其第一个单位矩。它没有计算所有 $\mathcal D_j$，没有把三个支持 CM 包并入这张无支撑表，也没有把原 $\Psi_T-\mathrm{reference}$ 的全局补偿或实际整 $\Omega$ 赋为零。
真正 $I/pI$、inactive 部分及原 CM 盘共同根仍须继续。

### 来源与独立纸核

- R1018 §§3–6：原 connected line、$Q=S P$ 的实际商和六标记、无支撑 canonical frame、原 Čech 方向及同一 $G_0(b_{\rm lift})^2$。
- R1195 §§1–4、7：实际 $G,N$、完整整角、$U_m$ 的 character 系数和 (1453.12) 的原组成因子。
- R1196 §§3–4、原 fixed-$P$ 下一 $p$ 札记：合法相对 log、全部共链先作总类操作的范围。
- R1438：固定 Q-only 亚纯参考确被纯 $U_m$ 杀；该结论不能扩大为本篇带 connected-line 索引的原包。
- R1442、R1446：实际 CM/node line 和全 level 运输；本篇不删除它们或把它们当成无支撑常数框架。
- O2 独核了 (1453.10–17) 的纤维、trace、唯一幂和及中间系数，并纠正工作推导中将 $r_\ast$ 与 $2r_\ast$ 混写的内部错误；本文采用准确次数 $r_\ast$，未登记错误的二次单位矩。全部结论均为纸证，无数学程序或素数窗口重跑。
