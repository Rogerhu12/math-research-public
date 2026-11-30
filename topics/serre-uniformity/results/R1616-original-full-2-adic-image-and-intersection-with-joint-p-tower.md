# R1616：原 Frey 曲线的完整二进像及与两条原曲线联合 \(p\) 塔的交域

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取原四个 $d$、充分大 $p$ 及 R1336 的同指标曲线 $A=A_d,F=F_p$、$K=\mathbf Q(\sqrt{-d})$、$H=\mathbf Q(A[2])=\mathbf Q(F[2])$。假设 $B_p(G_d)=Z^p>1$，且存在一个 $\ell\mid Z$ 使 $v_\ell Z$ 为奇；R1578 (S1)、R1613 §1 的原充分大指数全负分支确实如此。以下不限制其它分母位的个数、分裂类型或各项局部读数。记
$$
 T=\mathbf Q(F[2^\infty]),\qquad
 P=\mathbf Q(A[p^\infty],F[p^\infty]).
$$
则在原 $T_2F$ 的任一整基中
$$
 \operatorname{Gal}(T/\mathbf Q)=\mathrm{GL}_2(\mathbf Z_2),
 \qquad T\cap P=K,\qquad
 \operatorname{Gal}(TP/\mathbf Q)=
   \mathrm{GL}_2(\mathbf Z_2)\times_{\operatorname{Gal}(K/\mathbf Q)}
                                      \operatorname{Gal}(P/\mathbf Q).
                                                                    \tag{1616.1}
$$
左边往 $\operatorname{Gal}(K/\mathbf Q)$ 的映射为模二的 $S_3$ 符号。右边用真实域的限制；并未将 $A[p^\infty]$ 和 $F[p^\infty]$ 相互视为独立。

## 1. 一个原奇赋值在全部层给饱和的特殊线性同余群

选上述 $\ell$。它避 $2,d,p$，原 $F$ 在 $\ell$ 为乘法约化，Tate 参数的赋值 $n_\ell=6p v_\ell Z$ 满足 $v_2(n_\ell)=1$，$A$ 在 $\ell$ 好（R1336 §2）。若为非分裂乘法，先在未分歧二次域取 Tate 模型，完全保持惯性。对任一 $r\ne\ell$，在 $T_r F$ 的 Tate 基上，惯性作用于商 $\mathbf Z_r$ 和子群 $\mathbf Z_r(1)$ 均平凡，非对角项正是 $n_\ell t_r$，其中 $t_r$ 为驯惯性在 $\mathbf Z_r(1)$ 的投影。因 $q_T=\ell^{n_\ell}u$ 且单位 $u$ 在最大未分歧扩域有相容的全部 $r$ 幂根（剩余域代数闭、$r\ne\ell$ 时 Hensel 可逐层提升），只有均匀元负责该非对角项。选择相容的单位根基以后驯惯性商为 $\prod_{r\ne\ell}\mathbf Z_r(1)$；故任给 $t_2\in\mathbf Z_2(1)$ 可取 $t_p=0$ 的同一惯性提升。野惯性在两个 Tate 模上都作用平凡。原好 $A$ 的 $T_pA$ 上全部惯性平凡。因而
$$
 I+2\mathbf Z_2 E_{12}
       \ \subset\ \rho_{F,2^\infty}(G_P)\cap\mathrm{SL}_2(\mathbf Z_2)
$$
在当地 Tate 基中成立。此处用的是同一个真 $\ell$ 在无限塔上的完整参数；$2^{-1}n_\ell$ 为 $2$ 进单位。记右边闭群为 $J$，它在原有理像下正规。

对 $k\ge1$，定义
$$
 \Gamma_k=\{g\in\mathrm{SL}_2(\mathbf Z_2):g\equiv I\bmod 2^k\}.
$$
通过 $(g-I)/2^k\bmod2$，$\Gamma_k/\Gamma_{k+1}$ 嵌入 $\mathfrak{sl}_2(\mathbf F_2)$。$J\cap\Gamma_k$ 含 $I+2^kE_{12}$。原 $F[2]$ 像全 $\mathrm{GL}_2(\mathbf F_2)=S_3$（R1336 §4），所以在同一商内 $J$ 含以下三个共轭方向：
$$
 \begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
 \begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
 \begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
它们的像线和核线分别是三个不同的 $\mathbf F_2$ 直线，三矩阵线性无关，恰张满三维迹零空间。这同时证明上述嵌入是满射并且 $J\cap\Gamma_k$ 映满，包含迹零的标量方向。对任一 $g\in\Gamma_1$ 先在模四选同值 $j_1\in J\cap\Gamma_1$，对偏差在各相继层选 $j_k\in J\cap\Gamma_k$ 校正；部分积收敛于 $g$。$J$ 是紧群的闭像与闭群之交，故
$$
                         \Gamma_1\subset J.                            \tag{1616.2}
$$
特别保留 $-I$ 本身。

## 2. 二进像与联合塔的准确交

原 $H/\mathbf Q$ 是 $S_3$ 扩张且唯一二次子域为 $K$。$H\cap\mathbf Q(\mu_{2^\infty})$ 为 $H$ 的有理阿贝尔子域，只可能是 $\mathbf Q$ 或 $K$；$K$ 在奇素 $d$ 分歧，故此交为 $\mathbf Q$。Weil 配对给原二进行列式恰为二进圆分特征。因而在 $T/\mathbf Q$ 中，「模二矩阵、行列式」的像为全部
$\mathrm{GL}_2(\mathbf F_2)\times\mathbf Z_2^\times$。这个联合映射在 $\mathrm{GL}_2(\mathbf Z_2)$ 上的核就是 $\Gamma_1$，由 (1616.2) 已全含于原像。得到 (1616.1) 第一式及
$$
                     T^{\Gamma_1}=H\,\mathbf Q(\mu_{2^\infty}).
$$
又 (1616.2) 中全部是 $G_P$ 的像，遂有 $T\cap P\subset H\mathbf Q(\mu_{2^\infty})$。

在 $2$，$H/K$ 的惯性像恰 $C_3$。$K$ 在 $2$ 未分歧；$H$ 的三次子域由 R1366 §1 的 $a_i^3+3A_0a_i^2+4=0$ 生成，在 $2$ 有 $v_2(a_i)=2/3$（该处 $A_0=8,80,440,53360$）。故惯性阶被三整除；而 $H/K$ 阶三，所以正好是三阶。$2$ 幂圆分扩张在 $2$ 全分歧。在上述直积中取任一 $2$ 位，其惯性投影到 $H$ 的 $C_3$ 和到 $\mathbf Q(\mu_{2^\infty})$ 的全 pro-$2$ 群均满。二者没有非平凡的共同有限商，闭惯性像即整个 $C_3\times\mathbf Z_2^\times$。这个子群在有理直积中正规，故所有 $2$ 位惯性生成的闭正规群仍是它，$H\mathbf Q(\mu_{2^\infty})$ 中在 $2$ 未分歧的最大子域是 $K$。

$A,F$ 都在 $2$ 好，奇 $p$ 的两座完整塔及合成 $P$ 都在那里未分歧，故 $T\cap P\subset K$。反向包含：$K\subset H$；$A$ 的 CM 端环在 $K$ 定义，在 $T_p A$ 上忠实，$G_{\mathbf Q}$ 以 $K/\mathbf Q$ 的字符共轭端环。固定全 $p$ 挠者在 $T_pA$ 恒等，遂固定端环，即固定 $K$。所以 $K\subset\mathbf Q(A[p^\infty])\subset P$。这给 (1616.1) 的交域；对两座 Galois 塔应用有限层合成域自同构的纤维积以及逆极限，即得末式。

对仅用 $\mathbf Q(A[p])=\mathbf Q(F[p])$ 的版本，$p$ 在 $K$ 惰且大，非平凡复共轭在 $\mathcal O_K/p$ 上仍非平凡，此环在 $A[p]$ 上忠实。故 $K$ 已在这一层，同样得到准确交 $K$。此处是两个既定有理表示可同时取值的群论陈述；它不规定 $Z$ 必含某个另行指定 Frobenius 类的素因子。

## root 独立核验与结论范围

root 逐层核对同一 $\ell$ 的驯惯性可同时指定 $t_2$ 与 $t_p=0$，并核 $v_2(6p\,v_\ell Z)=1$ 所给整个 $2\mathbf Z_2$ 而非单个模四元。三个共轭迹零方向确线性无关；对每层逐次校正再用闭性，才推出包含整个 $\Gamma_1$ 和 $-I$。未套用只适合奇进表示的提升断言。

另一方面，模二域与二进圆分域仅可能有原 $K$ 的阿贝尔交，而奇素 $d$ 的分歧排去这一交；核与联合像由此给全 $\mathrm{GL}_2$。在 $2$ 的惯性因三阶与 pro-$2$ 无共同商而为直积，原两曲线的全部 $p$ 塔均好约化未分歧，恰将交域压到 $K$。有限 $p$ 层的反向包含另用 CM 环模惰素的忠实作用，不将无限层结论自动降层。

本篇只使用原同一曲线、同一分母支撑中的奇赋值和原模二/模 $p$ 标记。准确纤维积允许分析后续实际四除类，但它本身不迫使 $Z$ 含另指定的素数，也不提供 R1613 所缺的原 Selmer 四提升。全文纸证，无数学程序；全部无 CM 曲线的主问题仍 OPEN。
