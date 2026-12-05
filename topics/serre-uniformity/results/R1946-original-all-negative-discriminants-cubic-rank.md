# R1946　全部原有理 j<1728 的三次中央非零与相对秩：无判别式界

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。**可信度：已证明；仅下述原三次表示在变化辅助水平上的相对秩结论，主完成标准未达。**

设 $E/\mathbf Q$ 无 CM，$p>37,\ p\equiv1\bmod12$，其真实模 $p$ 像包含在非裂 Cartan 正规化子，$j(E)<1728$ 为任意有理数。取唯一正平方自由整数 $n$ 代表 $1728-j$ 在 $\mathbf Q^\times/\mathbf Q^{\times2}$ 的类，$k=\mathbf Q(\sqrt{-n})$，基本判别式绝对值 $D=n$ 或 $4n$。记 $H=\mathbf Q(E[2])$，$\tau$ 为原三条二阶线的标准表示，$F$ 为任一条的三次定义域。不要求 $j$ 整、$k=K_p$、第二异常素数或 $D$ 有界。

由 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)，$\operatorname{Gal}(H/\mathbf Q)=S_3$，$\tau=\operatorname{Ind}_{G_k}^{G_{\mathbf Q}}\theta$，其中 $\theta$ 是反圆分三阶环类角色，所有奇素位未分歧，包括原分母处。其实际环类导子 $f=1$ 或 $2$；若 $f=2$，则 $k_2$ 为未分歧二次域（分裂或分歧的单位群在二处没有三阶商）。[R15](R15-ramification-splitting-and-cube-numerator.md)、[R20](R20-exact-quotient-field-and-small-unit-tests.md) 给 $p$ 处 $j(j-1728)$ 为单位及潜在超奇异。同 $j$ 好模型在 $\mathbf Q_p$ 存在，与原曲线至多二次扭；好超奇异真迹 $a_p=0$，$\#E_0(\mathbf F_p)=p+1\equiv2\bmod4$，故 Frobenius 在三条二阶线上为换位，二挠不见扭，$p$ 在 $k$ 未分歧惰性。除了 $n$ 的素因子（其全部在 $k$ 分歧）以外，$k$ 还可在 $2$ 分歧，这不改变下列选法。

若 $\omega(n)$ 为奇，置 $t=1$；若为偶，任选奇惰素数 $t\nmid 2pn$（Chebotarev）。置 $M=nt$。则存在平凡中心、权二的归一新形式 $g$，准确水平为 $M$ 或 $Mp^2$，在前者 $p$ 球形，在后者 $p$ 有正的非裂正规化子不变元，且
$$
 L(g\otimes\tau,1)\ne0,\qquad
 \operatorname{Hom}_{S_3}(\tau,A_g(H)\otimes\mathbf Q)=0,\qquad
 \operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q).
$$
每个 $r\mid n$ 处 $g_r$ 为未扭 Steinberg；$t>1$ 时 $g_t$ 为未分歧二次扭的 Steinberg。$g$ 非 CM。原整负支由 R1940 有 $n=D$ 奇，取原环类导子确定的二格即可。本定理给同一原 $\tau$ 的真实算术秩；$r\mid M$ 上同一 $E$ 的标记一般不能实现 $g_r$ 的所需有理分量，因此不由此推出原 $j$ 的高度界。

## 1. 类集与纤维的绝对上界

取恰于 $\infty$ 和 $M$ 的全部素因子分歧的定四元数代数 $B$。分歧总数偶；每一有限分歧处 $k$ 均为域，故有嵌入 $\iota:k\hookrightarrow B$。取有限最大阶 $\widehat{\mathcal O}$，使 $\widehat{\mathcal O}\cap\widehat k=\widehat{\mathcal O}_f$。需说明的是二惰且 $f=2$ 时：在 $B_2=M_2(\mathbf Q_2)$ 将标准空间辨认于 $k_2$，取格 $\mathbf Z_2+2\mathcal O_{k,2}$，其最大自同态阶与 $k_2$ 的交正是该格的乘子序 $\mathbf Z_2+2\mathcal O_{k,2}$。其余各处可取含当地最大整环之最大阶，整闭性给最优。

在 $p$ 取 $\mathcal O_p^\times$ 中约化后正规化 $\iota(\mathcal O_{k,p})/p$ 所定非裂 Cartan 的逆像 $U_p$，余处取 $U_v=\mathcal O_v^\times$。有有限映射
$$
 x:\mathrm{Pic}(\mathcal O_f)\longrightarrow
                 B^\times\backslash\widehat B^\times/U,\quad
 a\mapsto[\iota(a)] .
$$
中心有限 idèle 可用有理标量及全部当地单位消去。$\widehat k^\times\cap U=\widehat{\mathcal O}_f^\times$。若两个类有同一底像，取该底点代表 $y$，写 $\iota(a_i)=\gamma_i y u_i$（$\gamma_i\in B^\times,u_i\in U$）。在同一有理最大阶 $\mathcal O_y=B\cap y\widehat{\mathcal O}y^{-1}$ 中有
$$
              M_i=\gamma_i^{-1}\iota(\sqrt{-n})\gamma_i.
$$
因为 $\sqrt{-n}\in\mathcal O_f$ 对 $f=1,2$ 全有效。若 $M_i=M_j$，则 $\gamma_j\gamma_i^{-1}\in\iota(k^\times)$，于是 $\iota(a_j)= (\gamma_j\gamma_i^{-1})\iota(a_i)u_i^{-1}u_j$，而 $u_i^{-1}u_j\in U\cap\widehat k^\times=\widehat{\mathcal O}_f^\times$，故两环类相同。每个指定方向至多一个类。以下证明所有 $M_i$ 同一无向。

$e=\operatorname{trd}(M_iM_j)\in\mathbf Z$。每个 $r\mid n$ 为除代数处，$M_i$ 和 $M_j$ 的约化范数 $n$ 的 $r$ 进赋值恰一，故均属于该当地唯一极大双边理想 $\mathfrak P_r$，积属于 $\mathfrak P_r^2=r\mathcal O_{y,r}$。因为 $n$ 平方自由，得 $n\mid e$。在 $p$，$y_p^{-1} M_i y_p=u_{i,p}\iota(\sqrt{-n})u_{i,p}^{-1}$ 的约化同处指定非裂 Cartan 的迹零线，非零且平方 $-n$，故 $M_i\equiv\pm M_j\bmod p\mathcal O_{y,p}$。对差或和取约化范数，得 $p^2\mid (2n\pm e)$。若 $M_i\ne\pm M_j$，定代数迹零欧氏三维空间中两向量不同直线，Cauchy–Schwarz 严格给 $|e|<2n$。于是 $e/n$ 只能 $-1,0,1$，与 $e/n\equiv\pm2\bmod p^2$ 矛盾。每个非空纤维因而只有一或两个类。这个证明直接在各原底点的左阶中进行，不假设任一最大阶的理想类数为一。

## 2. 真周期、局部类型与公共坏处

取任一非空纤维底点的指示函数。其 $\theta$-周期是一个或两个三次单位根之和乘相同正 Haar 因子，因而非零。此有限和给完整环面周期，因为单位交恰为 $\widehat{\mathcal O}_f^\times$，无穷处 $\theta$ 平凡。行列式即约化范数的单位像各地全满，权零的一维自守角色只给常数；或直接把 $\theta$ 的三阶反圆分性与任何由范数拉回的角色比较，后者皆共轭不变。因此有个真正无限维 JL 尖点像 $g$ 对同一 $\theta$ 周期非零，Waldspurger 给 $L(g\otimes\tau,1)\ne0$。这里不需预先认定同时坏处的新向量满足某一显式互素导子公式。[Martin–Whitehouse, *Central L-values and toric periods for GL(2)*, §1](https://doi.org/10.1093/imrn/rnn127)

在 $r\mid M$，除代数最大单位为正规子群；有该单位不变元的不可约光滑表示为未分歧 $\mu_r\circ\operatorname{nrd}$，平凡中心给 $\mu_r^2=1$。JL 是 $\mathrm{St}\otimes\mu_r$，准确导子一。每个 $r\mid n$，$\theta_r=1$：单位处未分歧而分歧素理想平方主，角色三阶。$k_r$ 均匀元范数赋值一，局部周期非零强 $\mu_r(r)=1$。若 $t>1$，惰素理想 $(t)$ 主，$\theta_t=1$，范数赋值偶，允许两种 $\mu_t$。若 $2\nmid n$，二处球形，包括选择了相邻格的情形；若 $2\mid n$，二处为上一段所证未扭 Steinberg。在 $p$，满正规化子不变量给球形或准确导子二，后者为 $W_{p^2}=+$。这里使用以下与辅助水平无关的精确有限群论证。令 $G=\mathrm{GL}_2(\mathbf F_p)$、$K(p)=\ker(\mathrm{GL}_2(\mathbf Z_p)\to G)$，$V=\pi_p^{K(p)}$。若 $\pi_p$ 非球形，则 $V^G=0$。[B. Edixhoven, *On a result of Imin Chen* (1996), Theorem 1.3 第二式](https://arxiv.org/pdf/alg-geom/9604008)给
$$
 V^{N_{\rm ns}}\oplus V^{B^+}\simeq V^{N_{\rm sp}},
$$
其中 $B^+$ 是上三角 Borel。设 $A=\operatorname{diag}(p,1)$；直接相乘给
$$
 A K_0(p^2)A^{-1}=\{h\in\mathrm{GL}_2(\mathbf Z_p):h\bmod p\in C_{\rm sp}\},\qquad
 A\begin{pmatrix}0&-1\\p^2&0\end{pmatrix}A^{-1}
 =p\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
中心特征平凡，所以 $V^{N_{\rm sp}}$ 正是 $\pi_p^{K_0(p^2),W_{p^2}=+}$。有非裂正不变元迫它非零，故导子指数至多二。导子一仅为未分歧扭 Steinberg，其满模 $p$ 型是 $\mathbf C[\mathbf P^1(\mathbf F_p)]/\mathbf1$；非裂 Cartan 传递，故无不变元。于是非球形情形导子准确为二；此时 $V^{B^+}=0$，新向量唯一性给一维正线。这一论证直接处理所有辅助水平，包括二，不借用 Darmon–Merel Theorem 6.1 的辅助素数范围。按分歧奇偶的选法至少一素数整除 $M$，有 St 的幺幂单值化，故 $g$ 非 CM。

$u$ 为奇权一原 $\tau$ 的 theta 新形式。于 $r\mid n$，$\tau_r=1\oplus\chi_{k,r}$，$\chi_{k,r}$ 分歧；$g_r$ 为真 St，完整 Rankin 当地因子 $(1-r^{-s})^{-1}$。$\sum_{m\ge0}a_{r^m}(g)a_{r^m}(u)r^{-ms}$ 同此，因两个系数恒一。于额外惰 $t$，$u$ 的 Satake 参数 $1,-1$，$a_{t^{2m+1}}(u)=0$，$a_{t^{2m}}(u)=1$；$a_t(g)=\pm1$，生成级数为 $(1-a_t(g)^2t^{-2s})^{-1}$，等于两枚未分歧角色对 St 扭的真因子乘积。若 $2\mid n$，前述分歧 St 计算同样适用。若 $2\nmid n$，则 $g_2$ 球形；$u$ 未分歧时用通常未分歧恒等式；若 $k_2$ 分歧则 $u_2=1\oplus\chi_{k,2}$，其唯一未分歧根产生与真因子相同的生成级数；若二惰且 $f=2$，其惯性不变量为零、两侧均一。$p$ 的 $u$ 未分歧，$g$ 若准确指数二则真惯性不变量零且 $a_{p^m}(g)=0$（$m>0$）；若球形用通常恒等式。因此真实中央值对应 KLZ 所用非零值。

## 3. 一个系数位给出原三次域同秩

任何内扭 $g^\gamma=g\otimes\chi$ 的 $\chi$ 是二次，球形处必未分歧，每个 $r\mid M$ 的分歧扭会把 Steinberg 导子指数一改变成 $\ge2$，故也未分歧。内扭域至多 $\mathbf Q(\sqrt p)$，为实；和 $H$ 的交平凡，因为 $S_3$ 唯一二次商域是虚 $k$。R1935 §4 已展开 Studnia Proposition 2.1、KLZ Hypotheses 11.1.1–11.1.2、Theorem 11.6.6(ii) 和 Proposition 11.7.2 的这个接口：可取 $k$ 惰的大辅助 $\ell$ 且 $a_\ell(g)\ne0$，并避开水平、$H$ 及系数域分歧和有限像定理的有限例外，选 $g$ 的一个普通系数位（否则 $a_\ell(g)/\ell$ 为所有复嵌入绝对值小于一的代数整数），$\tau$ 的两根 $1,-1$ 不同。真联合像给圆分核上绝对不可约、一个秩一余核元素和负单位；临界指标零、非异常插值、non-Eisenstein及已有勘误均如该节。于是 $H^1_f(\mathbf Q,V_{g,\lambda}\otimes\tau)=0$。$H$ 上等变 Kummer 注入并下降给 $\operatorname{Hom}_{S_3}(\tau,A_g(H)\otimes\mathbf Q)=0$；该空间若非零在 Hecke 域任一完备化均非零。三点置换表示为 $1\oplus\tau$，遂得原 $F$ 的秩等式。这里从未要求 $L(g,1)$ 或其导数非零。


## 4. 原始来源与准确范围

原 $S_3$、真实 $f=1,2$ 及各奇处未分歧已在 R1271 对全部原有理点证明；这里保留的是原 $\theta$，并未另选一个具有同样导子的角色。新无窗口步骤为将 $n$ 的全部素因子同时选为四元数分歧处，从而使每个碰撞迹满足 $n\mid e$；它与原 $p^2$ 同余立即排掉所有非同轴碰撞。既没有类数阈值，也没有 Siegel 下界。

非零周期到真正中央值使用 Martin–Whitehouse, *Central L-values and toric periods for GL(2)* (2009), §1，[DOI](https://doi.org/10.1093/imrn/rnn127)。中央非零到一般系数域的实际 Mordell–Weil 分量消失，使用 A. Studnia, *On obstructions to the Euler system method for Rankin–Selberg convolutions* (2026), Proposition 2.1，[刊本](https://doi.org/10.1007/s40993-026-00718-1)，及 G. Kings、D. Loeffler、S. Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws* (2017，含作者2023勘误)，Hypotheses 11.1.1–11.1.2、Theorem 11.6.6(ii)、Proposition 11.7.2、§13，[作者全文](https://arxiv.org/pdf/1503.02888)。R1935 §4逐项展开的联合像、普通系数位及 Kummer 接口在本篇仍适用，公共坏素的差别已于 §2逐类计算，未略去任何新增 Steinberg 位。

本篇的 $g$ 水平为 $nt$ 或 $ntp^2$，其中 $n$ 随原 $j$ 变化，$t$ 也未限制大小。原 $E$ 在新增素数上的挠标记未必具有此 $g$ 的 Steinberg 局部型，所以不能把本篇相对秩零直接放进 R1928 的原点高度接口。全部 $D$ 的中央非零存在已经付清；还须原点和辅助水平的真实算术联系、换原表示或独立的全局排除。本文不改 R1940 对 R1935 原整数二分歧应用全空的结论。
