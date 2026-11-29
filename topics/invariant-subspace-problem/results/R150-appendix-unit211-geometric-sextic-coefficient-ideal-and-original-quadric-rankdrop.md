# unit211 几何六次式的全部系数：原平方配对与旧四支撑降秩理想的精确等价

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇使用已经发表的原十一阶平方配对非退化性，不重新计算该矩阵或行列式。它关闭前篇保留的一个结构接口：几何六次式整式为零，当且仅当四活动 polar 的十个二次乘积降秩。更强地，在每个首一支撑 chart 中，六次式的七个系数、十乘积矩阵的全部最大子式、旧十二乘十物理 quadric 矩阵的全部最大子式，生成准确相同的理想。

根补充的自含 syzygy 和全局束复形进一步证明：完整旧降秩概形纯二维、局部 Cohen--Macaulay、无嵌入关联素，准确次数为 46；允许非约化，也不把这些性质自动传到双根支撑的非平坦拉回。

这不是完整 unit211 排除。它把六次式整零的例外准确送回已登记的四支撑降秩簇，并保留其非约化厚度。其余图的孤立零点位置至多六个；原所有最高、第二和均值梯度仍须同时成立。

## 1. 已发表的同一个平方配对

令
$$
v(z)=(1,z,\ldots,z^5)^{\mathsf T},\qquad
k(s,z)=v(s)^{\mathsf T}Kv(z),
$$
其中 $K$ 始终为固定原六模核。定义
$$
B_{ij}=[s^iz^j]\,k(s,z)^2,\qquad 0\le i,j\le10.
\tag{1}
$$
这正是[完整六模第三矩 Schur 稿](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md)，blob b3eb63a9d6498fbe388090f9f6e9f2d46fd11afb，§4 最后一段中的 $J_2$，不含任何额外对角归一或二项式系数。该处已登记
$$
\boxed{\det B=-64701092257700249600\ne0.}
\tag{2}
$$
原文 §8 明确记录同一个自含整数 verifier 从固定 $K$ 核卷积检查了 $J_2$ 和 $J_3$ 的行列式。本篇只读取和使用这个已付结果，不运行 verifier，也不读取系数载荷作为新输入。

因此 $B$ 及
$$
B^{-1}=\operatorname{adj}(B)/\det B
$$
都是固定有理矩阵。以下论证在任意 $\mathbb Q$-系数环上成立，包括非约化环。

## 2. 前篇六次式的原定义

沿用[完整第二梯度的几何六次支持式](R150-appendix-unit211-original-second-gradient-geometric-sextic-and-four-special-zero-supports.md)，原 blob 8fdbc10dab989208824b91b2f291e18fce10f197。

写首一活动四次式
$$
g(z)=z^4+g_3z^3+g_2z^2+g_1z+g_0.
$$
令
$$
L_g=
\begin{pmatrix}
g_0&g_1&g_2&g_3&1&0\\
0&g_0&g_1&g_2&g_3&1
\end{pmatrix},
\qquad E_g=\ker L_g.
$$
前篇的普通四基是
$$
V_g=
\begin{pmatrix}
I_4\\
-g_0&-g_1&-g_2&-g_3\\
g_3g_0&g_3g_1-g_0&g_3g_2-g_1&g_3^2-g_2
\end{pmatrix}.
\tag{3}
$$
这里前四行是 $I_4$。其四列 polars 记为 $\pi_i(z)$。令
$$
C_g=\bigl[\operatorname{coef}_z(\pi_i\pi_j)\bigr]_{0\le i\le j\le3}
\quad(11\times10),
$$
并令 $\rho_g$ 为附加末列的余子式行。故 $\rho_gC_g=0$，$\rho_g$ 的十一项正是 $C_g$ 的全部十阶子式，含固定符号。

定义
$$
D_g(s)=\rho_g\,\operatorname{coef}_z(k(s,z)^2).
$$
前篇已给普通身份
$$
D_g(s)=g(s)\mathcal E_g(s),\qquad\deg\mathcal E_g\le6.
\tag{4}
$$
具体地，
$$
v(s)=V_g(1,s,s^2,s^3)^{\mathsf T}
+g(s)\bigl(e_4+(s-g_3)e_5\bigr),
$$
使 (4) 有显式普通平方展开来源，无须先除任何未知因子。

## 3. 七个系数理想等于十乘积的最大子式理想

记
$$
D_g(s)=\sum_{i=0}^{10}d_is^i,\qquad
\mathcal E_g(s)=\sum_{i=0}^6 e_is^i.
$$
由 (1) 的实际系数方向，
$$
(d_0,\ldots,d_{10})^{\mathsf T}=B\,\rho_g^{\mathsf T}.
\tag{5}
$$
固定 $B$ 在 $\mathbb Q$ 上可逆，故
$$
(d_0,\ldots,d_{10})=(\rho_{g,0},\ldots,\rho_{g,10}).
\tag{6}
$$

另一方面，(4) 表明每个 $d_i$ 是 $e_j$ 的普通组合。反向不需要倒一个几何系数：从最高次向下，以 $e_j=0$ 对所有 $j>6$，递推
$$
\boxed{
e_j=d_{j+4}-g_3e_{j+1}-g_2e_{j+2}-g_1e_{j+3}-g_0e_{j+4},
\quad j=6,5,\ldots,0.
}
\tag{7}
$$
这正是首一除法，故每个 $e_j$ 也在 $(d_0,\ldots,d_{10})$ 中。于是
$$
\boxed{
(e_0,\ldots,e_6)=
(\rho_{g,0},\ldots,\rho_{g,10})
=I_{10}(C_g).
}
\tag{8}
$$
这是系数环内的理想等式，不仅是相同闭点或相同根式。

因此在任意剩余域中，
$$
\boxed{
\mathcal E_g\equiv0
\quad\Longleftrightarrow\quad
\operatorname{rank}C_g<10.
}
\tag{9}
$$
特别，十乘积满秩时六次式不能整式为零。这里没有声称六次式对指定 $Z$ 不为零；只排除整个 $s$ 多项式同时为零的情况。

## 4. 原十二乘十矩阵

[旧四支撑 quadric 稿](R150-appendix-quartic-support-quadric-pencil-and-codimension-two.md)，blob d8522cc9be07ec72a2d9dde008f0bd92a84c4415，使用十个固定对称矩阵 $Q_{ij}$，
$$
x^{\mathsf T}Q_{ij}x=2(x_ix_{j+1}-x_{i+1}x_j),
\qquad0\le i<j\le4.
$$
它们是原二次曲线关系空间的一组 $\mathbb Q$-基。原矩阵为
$$
\mathcal M(g)=
\left[
\operatorname{vec}\left(Q_{ij}\,3200K^{-1}L_g^{\mathsf T}\right)
\right]_{i<j}
\quad(12\times10).
\tag{10}
$$
把 $g_4=1$ 代入旧齐次定义，正是 (10)。$3200$ 是固定有理单位，不改变下文理想。

旧稿已证明其核准确表示 $E_g$ 支撑的物理二次关系。仅有核维数相等还不足以直接推出非约化理想相等；下一节给出普通分裂矩阵证明。

## 5. 两个互补商映射的最大子式相同

令 $F$ 为原自由六空间，$S=\operatorname{Sym}^2F$，秩为二十一。采用对称矩阵记号，定义
$$
\Theta:S\longrightarrow \mathbb Q[z]_{\le10},\qquad
N\longmapsto v(z)^{\mathsf T}KNKv(z).
\tag{11}
$$
$K$ 是固定有理单位矩阵；原乘法映射
$\operatorname{Sym}^2\mathbb Q[z]_{\le5}\to\mathbb Q[z]_{\le10}$
满射，且可逐单项式选一个固定有理右逆。因此 $\Theta$ 有固定分裂，且
$$
R:=\ker\Theta
$$
为自由秩十直和项，基可取 $K^{-1}Q_{ij}K^{-1}$。

同时
$$
U:=\operatorname{Sym}^2E_g
$$
是 $S$ 的自由秩十直和项。事实上
$$
T_g=[\,V_g,\ e_4-g_3e_5,\ e_5\,]
$$
是行列式为一的普通六阶矩阵，并且
$$
L_gT_g=[\,0_{2\times4}\mid I_2\,].
\tag{12}
$$
故无需任何新逆便得到 $S=U\oplus U'$，其中 $U'$ 自由秩十一。

把 $U$、$R$ 的十基并列，得到 $21\times20$ 矩阵
$$
A=[\,J_U\mid J_R\,].
$$
先按固定分裂 $S=R\oplus R'$ 选行基，矩阵成为
$$
\begin{pmatrix}
A_0&I_{10}\\
C_g&0
\end{pmatrix}
\tag{13}
$$
至多相差固定基规范的有理单位变换。若一个二十阶子式遗漏上面十行中的一行，右侧十列的秩不足十，该子式为零；其余子式准确是 $C_g$ 的十阶子式，含符号。因此
$$
I_{20}(A)=I_{10}(C_g).
\tag{14}
$$

反过来按 $S=U\oplus U'$ 选行基，则
$$
A\sim
\begin{pmatrix}
I_{10}&A_1\\
0&M_{\rm eff}
\end{pmatrix},
\qquad M_{\rm eff}\text{ 为 }11\times10.
\tag{15}
$$
同样得到
$$
I_{20}(A)=I_{10}(M_{\rm eff}).
\tag{16}
$$
此处 $M_{\rm eff}$ 是 $R\to S/U$ 的实际矩阵，而不是只指定一个同维抽象映射。

最后比较 (15) 与 (10)。对称矩阵映射
$$
N\longmapsto L_gN
$$
的核准确是 $U$。利用 (12)，它在适当普通可逆坐标中就是“取对称六阶矩阵的最后两行”。其十二个输出中只有一条重复对称坐标；一次固定幺模行操作可把这条重复改成零行，其余十一坐标自由。

对 $N=K^{-1}QK^{-1}\in R$，将输出右乘固定 $K$ 再转置，恰得到
$$
QK^{-1}L_g^{\mathsf T}.
$$
所以 (10) 的十二行与 $M_{\rm eff}$ 加一条零行相差普通可逆行变换；$3200$ 只给固定单位倍。因而
$$
I_{10}(\mathcal M(g))=I_{10}(M_{\rm eff}).
\tag{17}
$$
合并 (8)、(14)、(16)、(17)，得到本篇的完整等式
$$
\boxed{
(e_0,\ldots,e_6)
=I_{10}(C_g)
=I_{10}(\mathcal M(g)).
}
\tag{18}
$$

所有分裂、基变换及首一除法均在原系数环中完成，故可与任何基变换、取商、非约化加厚相容。这里没有由“核同构”跳到未证明的 Fitting 理想等式，也没有把任何 Fitting 理想冒充当前物理原理想的消元或 annihilator。

## 6. 射影 chart 与例外范围

在其它首一支撑 chart 中，使用同一个物理曲线的固定可逆线性换图。$k^2$ 的系数矩阵只作对应十次对称幂的可逆合同变换，因此 (2) 的非退化性保留。上文所有分裂论证可逐 chart 原样进行。

故 (18) 给相同的射影理想层；本篇不把这个逐 chart 结论误写成未经饱和的全齐次多项式理想等式。

旧稿的降秩簇
$$
\mathcal Z=\{[g]\in\mathbb P^4:\operatorname{rank}\mathcal M(g)<10\}
$$
已付 $\dim\mathcal Z\le2$，但尚未分类其全部分量。现在它准确就是几何六次式整零的例外：

- 若活动支撑 $g\notin\mathcal Z$，则 $\mathcal E_g$ 为非零二元六次式。原孤立零点仍须满足 $\mathcal E_g(Z)=0$，因此最多六个位置，保全重数及所有无穷远根。
- 若 $g\in\mathcal Z$，七个系数同为零；本篇不对 $Z$ 施加虚假的六点限制，保留全部原同点方程和完整降秩厚度。

对 unit211 的 $g=(z-A)^2(z-B)(z-C)$，旧簇与这个双点支撑层的交集仍须原样处理。不能把旧稿已经展示的 $P_+\ell$、$P_-\ell$ 两条直线当成旧簇的全部分量。

## 6.1. 完整旧降秩簇的自含正合复形与纯二维性

本节在全部四次式参数空间上工作，尚未加入原临界梯度，也尚未限制到 unit211 的双根支撑层。取首一 chart 的环
\[
\mathscr R=\mathbb C[g_0,g_1,g_2,g_3],\qquad I=I_{10}(C_g).
\]
旧两个齐次最大子式互素，故在此 chart 中 \(I\) 不包含于任何高度一素理想；首一化没有产生新的共同因子。旧稿已经给出的 \(g=P_+z\) 是此 chart 内的降秩点，所以 \(I\) 是真理想。

由旧子式不恒零，\(C_g\) 在 \(\operatorname{Frac}(\mathscr R)\) 上秩十。设 \(v\in\ker\rho_g\)。在分式域上唯一存在 \(u\) 使 \(C_gu=v\)。对任一不可约多项式 \(f\)，至少一个十阶子式在 \(\mathscr R_{(f)}\) 中为单位；用对应十行求解，得到
\[
u\in\mathscr R_{(f)}^{10}.
\]
多项式环是 UFD，分式若在所有这些高度一局部环中都无极点，就没有不可约分母。因此
\[
\bigcap_f\mathscr R_{(f)}=\mathscr R,\qquad u\in\mathscr R^{10}.
\]
这证明 \(\ker\rho_g=\operatorname{im}C_g\)。连同分式域上的单射性，得到完整正合复形
\[
\boxed{
0\longrightarrow\mathscr R^{10}
\xrightarrow{C_g}\mathscr R^{11}
\xrightarrow{\rho_g}\mathscr R
\longrightarrow\mathscr R/I\longrightarrow0.
}
\tag{20}
\]

在 \(\mathscr R/I\) 的任一关联素 \(\mathfrak p\) 处，局部商的深度为零。对 (20) 连用深度引理，得到
\[
0\ge\operatorname{depth}\mathscr R_{\mathfrak p}-2
=\operatorname{ht}\mathfrak p-2.
\]
另一方面，原理想没有高度零或一的素理想。因此所有关联素高度准确为二。没有嵌入关联素，每个不可约分量均为二维；这里仍然允许非约化厚度。相同深度下界在其余局部点等于局部商维数，故这个降秩概形局部 Cohen--Macaulay。

这些论证在覆盖原四次式参数空间的各首一支撑 chart 上成立。因此，按全部最大子式理想层定义的完整 \(\mathcal Z\subset\mathbb P^4\) 是纯二维、局部 Cohen--Macaulay、无嵌入关联素的概形。旧展示的两条 \(P_\pm\ell\) 直线不可能是整个 \(\mathcal Z\)。这里没有断言 \(\mathcal Z\) 约化、光滑、不可约，或只有两个分量。

## 6.2. 同一个原降秩概形的准确次数与 Hilbert 多项式

还能从同一原束复形得到一个不需新计算源的准确全局数值。记 \(\mathcal O(a)=\mathcal O_{\mathbb P^4}(a)\)。旧 \(L_g\) 在每个非零二元四次式处秩二，因此有真正的束正合列
\[
0\longrightarrow E\longrightarrow\mathcal O^6
\longrightarrow\mathcal O(1)^2\longrightarrow0.
\tag{21}
\]
从其局部分裂，直接得到
\[
0\longrightarrow\operatorname{Sym}^2E
\longrightarrow\mathcal O^{21}
\longrightarrow\mathcal O(1)^{12}
\longrightarrow\mathcal O(2)\longrightarrow0.
\tag{22}
\]
中间映射可写作 \(uv\mapsto u\otimes L_gv+v\otimes L_gu\)，下一映射为
\(u\otimes q\mapsto L_gu\wedge q\)。在 \(E\oplus\mathcal O(1)^2\) 的局部分裂基中逐块即见正合，所以这里不需任何新的 rank 假设。

完整物理乘法给
\(\operatorname{Sym}^2E\to\mathcal O^{11}\)。
因为
\[
\det E=\mathcal O(-2),\qquad
\det(\operatorname{Sym}^2E)=(\det E)^5=\mathcal O(-10),
\]
其余子式行全局取值于 \(\mathcal O(10)\)。第 6.1 节的局部正合复形于是准确拼成
\[
\boxed{
0\longrightarrow\operatorname{Sym}^2E
\longrightarrow\mathcal O^{11}
\longrightarrow\mathcal I_{\mathcal Z}(10)
\longrightarrow0.
}
\tag{23}
\]
这里使用的是旧物理降秩概形的理想层，已由 (18) 与全部原最大子式核同；没有另选一个仅有相同闭点的概形。

由 (22)--(23) 在束的 Grothendieck 群中，
\[
[\operatorname{Sym}^2E]
=21[\mathcal O]-12[\mathcal O(1)]+[\mathcal O(2)],
\]
\[
[\mathcal O_{\mathcal Z}]
=[\mathcal O]+10[\mathcal O(-10)]
-12[\mathcal O(-9)]+[\mathcal O(-8)].
\tag{24}
\]
用 \(\mathbb P^4\) 线丛的 Euler 多项式
\(\chi(\mathcal O(n))=\binom{n+4}{4}\)，准确得到
\[
\begin{split}
\chi(\mathcal O_{\mathcal Z}(n))
={}&\binom{n+4}{4}
+10\binom{n-6}{4}
-12\binom{n-5}{4}
+\binom{n-4}{4}\\
={}&23n^2-179n+456.
\end{split}
\tag{25}
\]
所以
\[
\boxed{\deg\mathcal Z=46.}
\tag{26}
\]
这是包括全部分量和概形重数的次数，不是只数已经展示的两条直线。

局部 Cohen--Macaulay 性不等于齐次坐标环在锥顶也 Cohen--Macaulay；本篇没有作后一断言。更不能把 (20)、纯二维性或次数直接拉回非平坦的 \(g=(z-A)^2(z-B)(z-C)\) 限制后仍当作相同结论。对 unit211，该交集及所有完整原临界条件继续保留。只有前述理想等式 (18) 在任意基变换下准确保持。


## 7. 与完整原梯度的逻辑关系

前篇的原身份仍是
$$
6m_Z\gamma_Z^2g(Z)\mathcal E_g(Z)
=-\sum_{j=0}^{10}(\rho_g)_j\partial_{H_j}\mathcal Q_3.
\tag{19}
$$
它保同一个真实六列、全部二十一 Gram 配对和实际零点 $Z$。当前已付 $m_Z,\gamma_Z,g(Z)$ 单位后，原临界点必须满足的是这个同点值
$$
\mathcal E_g(Z)=0.
$$
它不要求七个系数全部为零。因此不能把 (18) 错用于宣称所有活动支撑均落在 $\mathcal Z$；(18) 只分类前篇六次式整零的那个例外。

八 jets、九系数模型、全部 $P/N/mean$ 的普通标签仍沿用已刊正文。本篇没有运行旧十乘积、十二乘十、同 $\lambda$ 二十列、CNP/C7 或任何冻结尾，没有新增数值矩阵门，也没有由本篇关闭整个 unit211 或普通不变子空间问题。
