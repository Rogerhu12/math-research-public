# R230 附录：全部原正常矩的严格临界增长与逐项逆演算边界

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127，stable_kernel_return 与 root。AI-assisted，GPT-6 Astra Pro。

**状态：完整原算子来源结论。** 对任意原正常泛函，其非零 $C$ 矩整函数在每个充分大的半径都具有严格正的 $\log^{4/3}$ 型下界，并有同尺度上界。因此严格快于任意固定四次指数的矩衰减，已经迫使全部原矩为零。另一方面，把任一非零这样的标量矩串逐项代入 $C^{-1}$，即使事先选定任意非零实际全整数逆来源，级数的项仍沿一条明确子列发散。本文不把后一个逐项边界升级为不存在共同闭演算、实际二次矩来源或不变子空间。

## 1. 原对象与已有准确来源

固定原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$，置 $W=16^{m_0}$。记
$$
\beta_n=\|C^n\|,\qquad
N_j=C^{2^j}/\beta_{2^j}.
$$
这里没有使用负整数边界模型。原 [R13 §§2–4](R13-all-normalized-powers-and-binary-cluster-set.md) 给出
$$
\beta_n=\prod_{r=1}^n a_{v_2(r)},\qquad
\beta_{r+s}=\beta_r\beta_s
\quad\text{当 $r,s$ 的二进位支集不交},
$$
$$
N_j=E_j+\eta_jE_j^*N_{j+1},\qquad
N_j^2=\eta_jN_{j+1},\qquad
\|N_j\|=1,\qquad
0<\eta_j\le e^{-770W16^j},
\tag{1}
$$
其中 $E_j$ 为第 $j$ 位原物理矩阵单位，且
$$
N_j\longrightarrow\tfrac12 I\quad\text{WOT}.
\tag{2}
$$
原 [定量共同分母稿 §1 式 (1.2)–(1.3)](R267-appendix-quantitative-positive-common-denominator-and-strict-superquartic-inverse-cost.md) 另给
$$
\beta_{2^j}\ge e^{-500W16^j}.
\tag{3}
$$
上述预算均包含全部真实 carry。

先记录方便的全幂上界：
$$
\beta_n\le e^{-3Wn^4}\qquad(n\ge2).
\tag{4}
$$
事实上，若 $2^j\le n<2^{j+1}$，则 $j\ge1$，无进位乘法及收缩性给
$\beta_n\le\beta_{2^j}$；又由 (1)
$$
\beta_{2^j}=\beta_{2^{j-1}}^2\eta_{j-1}
\le e^{-770W16^{j-1}}
\le e^{-3Wn^4},
$$
因为 $n^4<16^{j+1}$ 且 $770/256>3$。无需对 $n=1$ 套用该证明。

正常泛函一词始终指 $B(H)$ 上由迹类算子给出的连续正常线性泛函。任意原双线性矩
$$
\mu_n=[C^n x,y],\qquad [x,y]=\langle x,Jy\rangle,\qquad
(Jf)(y)=\overline{f(-1-y)}
\tag{5}
$$
都是特例；内积对第一变量线性。有限个这样的标量矩的任意固定线性组合也是特例。

## 2. 任意正常矩的同一 dyadic 返还

设 $\varphi$ 为任意正常泛函，定义
$$
\mu_n=\varphi(C^n),\qquad n\ge0.
$$
对每个固定整数 $\ell\ge0$，有
$$
\boxed{\displaystyle
\frac{\mu_{2^j+\ell}}{\beta_{2^j}}
=\varphi(N_jC^\ell)\longrightarrow\tfrac12\mu_\ell.}
\tag{6}
$$

证明时先对秩一泛函使用 (2)，再对有限秩泛函线性延拓。对一般迹类来源，以有限秩算子在迹范数中逼近；因 $\|N_jC^\ell\|\le\|C^\ell\|$，误差对 $j$ 一致趋零。这支付了由 WOT 到当前正常泛函的运输，并未假设所有连续泛函均正常。

特别，若某个 $\mu_\ell\ne0$，则存在只依该来源的 $j_0$，使
$$
|\mu_{2^j+\ell}|
\ge\tfrac14|\mu_\ell|\beta_{2^j}
\ge\tfrac14|\mu_\ell|e^{-500W16^j}
\qquad(j\ge j_0).
\tag{7}
$$
因此原正常矩串只要非零，就不能最终有限支持。

## 3. 全部充分大半径的严格临界型

由 (4)，函数
$$
\mathcal H_\varphi(z)=\sum_{n=0}^\infty\mu_n z^n
=\varphi((I-zC)^{-1})
\tag{8}
$$
是整个复平面上的整函数。记
$$
M_\varphi(R)=\max_{|z|=R}|\mathcal H_\varphi(z)|.
$$

**定理 3.1。** 若 $\mathcal H_\varphi\not\equiv0$，则
$$
\boxed{\displaystyle
\frac1{4(1000W)^{1/3}}
\le
\liminf_{R\to\infty}\frac{\log M_\varphi(R)}{(\log R)^{4/3}}
\le
\limsup_{R\to\infty}\frac{\log M_\varphi(R)}{(\log R)^{4/3}}
\le
\frac3{4(6W)^{1/3}}.}
\tag{9}
$$
这不是精确型常数计算。它给完整大半径的严格正、有限型范围，常数与正常泛函无关；进入该范围所需的半径可依赖泛函。

**上界。** 写 $u=\log R\ge0$。由
$$
nu-3Wn^4
\le \frac3{4(6W)^{1/3}}u^{4/3}-\frac32Wn^4
$$
及 (4)，有
$$
M_\varphi(R)\le\|\varphi\|
\left[
1+\|C\|R+
\left(\sum_{n\ge2}e^{-3Wn^4/2}\right)
\exp\left(\frac3{4(6W)^{1/3}}u^{4/3}\right)
\right].
\tag{10}
$$
其中级数有限，前两项的对数仅为 $O(u)$。得到 (9) 的上界。

**下界。** 固定 $\mu_\ell\ne0$。对每个充分大的 $u$，选整数 $j$ 满足
$$
2^j\le\left(\frac{u}{1000W}\right)^{1/3}<2^{j+1}.
\tag{11}
$$
则 $j\ge j_0$，而 $500W(2^j)^4\le 2^j u/2$。Cauchy 系数不等式与 (7) 给
$$
\begin{aligned}
\log M_\varphi(e^u)
&\ge (2^j+\ell)u+\log|\mu_{2^j+\ell}|\\
&\ge 2^ju/2+\ell u+\log(|\mu_\ell|/4)\\
&\ge \frac{u^{4/3}}{4(1000W)^{1/3}}
+\log(|\mu_\ell|/4).
\end{aligned}
\tag{12}
$$
这里 $j$ 随每个 $u$ 选择，故结论是完整 $\liminf$，不是仅在预选半径子列上的 $\limsup$。证毕。

对实际预解配对
$$
\mathscr G_\varphi(\lambda)=\varphi((\lambda I-C)^{-1}),
\qquad \lambda\ne0,
$$
有准确关系
$$
\mathscr G_\varphi(\lambda)
=\lambda^{-1}\mathcal H_\varphi(\lambda^{-1}).
\tag{13}
$$
因而 (9) 同样描述它在 $\lambda\to0$ 的圆周最大值：多出的 $\log(1/|\lambda|)$ 不改变 $\log^{4/3}$ 主尺度。非零 $\mathscr G_\varphi$ 在零点具有本性奇点。

## 4. 超四次矩预算会迫使实际湮灭

(6) 给一个不涉及函数演算的准确充分判据：
$$
\left[
\text{对每个 $A>0$， }
e^{An^4}|\mu_n|\longrightarrow0
\right]
\quad\Longrightarrow\quad
\mu_n=0\ \text{对全部 }n.
\tag{14}
$$
否则取 $\mu_\ell\ne0$，(7) 立即矛盾。更弱的、依已选来源而写出的 dyadic 比值趋零条件，也可直接用 (6)。

由 (9) 还得到准确的增长判据：
$
\log^+M_\varphi(R)=o((\log R)^{4/3})
\quad\Longrightarrow\quad \mathcal H_\varphi\equiv0.
$
这里 $\log^+t=\max(0,\log t)$。结论是恒零；任何非零常数矩也通过 (6) 返还到无限多个正次数。

对 (5)，若付出了 (14) 左边的实际同向量预算，便已经得到
$$
[C^n x,y]=0\qquad(n\ge0).
\tag{15}
$$
当 $x,y$ 都非零时，$\overline{\operatorname{span}}\{C^n x:n\ge0\}$ 是非零真闭 $C$ 不变空间。本文没有构造满足这一严格预算的非零向量对。(14) 中“每个 $A$”只是一个充分条件，并非必要条件。事实上，一个固定的、经过核实的常数 $A>500W$ 已经足够：
$
|\mu_n|=O(e^{-An^4}),\quad A>500W
\quad\Longrightarrow\quad \mu_n=0\quad(n\ge0).
\tag{15a}
$
若 $\mu_\ell\ne0$，则对 $n_j=2^j+\ell$，(7) 给
$
\log\!\left(e^{An_j^4}|\mu_{n_j}|\right)
\ge \log(|\mu_\ell|/4)+(A-500W)16^j\longrightarrow+\infty,
$
与该 $O$ 预算矛盾。不能从一个任意小、未经比较的固定衰减常数推断同样结论。

## 5. 任意非零固定逆来源也不能逐项代入非零标量矩

取
$$
0\ne p\in\bigcap_{n\ge1}\operatorname{Ran}C^n.
$$
由 [严格超四次逆来源定理 §4](R267-appendix-quantitative-positive-common-denominator-and-strict-superquartic-inverse-cost.md)，同一个 $p$ 的唯一实际逆满足
$$
\frac{\log\|C^{-n}p\|}{n^4}\longrightarrow+\infty.
\tag{16}
$$
这里的逆是原 Haar 加权平移的实际闭逆。

**定理 5.1。** 若 $\mathcal H_\varphi\not\equiv0$，则对任意固定复数 $z\ne0$，级数
$$
\sum_{n=0}^\infty \mu_n z^n C^{-n}p
\tag{17}
$$
的项不趋于零。更准确地，对任取 $\mu_\ell\ne0$，
$$
\boxed{\displaystyle
|\mu_{2^j+\ell}z^{\,2^j+\ell}|
\,\|C^{-(2^j+\ell)}p\|\longrightarrow+\infty.}
\tag{18}
$$

证明：置 $n_j=2^j+\ell$，由 (7)
$$
\log\!\left(
|\mu_{n_j}z^{n_j}|\|C^{-n_j}p\|
\right)
\ge
\log(|\mu_\ell|/4)-500W16^j+n_j\log|z|
+\log\|C^{-n_j}p\|.
$$
因 $16^j\le n_j^4$，(16) 的最后一项压过其余所有项，得到 (18)。因此不仅绝对收敛失败，通常的按次数范数级数也不能收敛。证明没有把模很大的项的相互抵消排除于其他非逐项演算之外。

特别，若 $P\ne0$ 是任意有界实际共同分母，且每个 $C^{-n}P$ 均在全 $H$ 上有界，取 $x$ 使 $Px\ne0$，(18) 表明
$$
\sum_{n\ge0}\mu_n z^n C^{-n}P
\tag{19}
$$
不能在算子范数或强算子意义下按通常部分和收敛。这里先固定同一 $x$ 和同一 $P$；没有在每个次数重选有利来源。

## 6. 原 resolvent Gram 的准确应用范围

给定有限个原向量 $x_1,\ldots,x_d$，定义
$$
G_{ij}(\lambda)=[(\lambda I-C)^{-1}x_i,x_j].
\tag{20}
$$
每个条目及它们的任意固定复线性组合都是 (13) 的正常来源。因此每个这样的组合恰有两个可能：

- 恒等于零，已给一个准确原矩关系；
- 非零，满足 (9)、(13) 的严格临界型，且其原矩系数不能按 (17) 对任何非零固定全整数逆来源逐项代入。

这里的“固定线性组合”不能替换成随 $\lambda$ 变化的亚纯矩阵系数。抽象亚纯函数域上解出
$\sum a_i(\lambda)a_j(\lambda)G_{ij}(\lambda)=0$，并没有自动支付 $a_i(C)$ 的实际定义域、同一分母、非零向量或原闭图核心。定理 5.1 明确关闭的是最直接的逐项逆幂实现，未排除真正联合抵消或另有来源的非逐项闭演算。

该结论与 [R208](R208-square-branch-isotropy-by-high-walsh-deletion-commutators.md) 相容：R208 证明指定实际平方分支的核一旦存在就全等向，不构造非零核。它也不使用 [R244 的 Lagrangian 完成](R244-appendix-invariant-lagrangian-completion-and-full-spectrum-c-selfadjoint-extensions.md) 来创造第一条等向向量；后者必须先有实际秩二共同图缺口。普通 ISP 和原非局部平方来源仍未完成。


## 7. 有限正常列及紧算子运输的实际移动来源

上一节的固定来源结论还可以保留有限列之间的真实抵消，以及一个固定紧算子造成的无限维运输。考虑以下任一实际向量列：

$$
v_n=\sum_{q=1}^d\varphi_q(C^n)x_q,
\tag{21}
$$

其中 $d<\infty$、$\varphi_q$ 为固定正常泛函、$x_q\in H$ 固定；或者

$$
v_n=KC^nx,
\tag{22}
$$

其中 $K:H\to H$ 为固定紧算子，$x\in H$ 固定。这里不要求 $K$ 与 $C$ 交换。

**定理 7.1。** 假设这条实际列不恒零，并且对每个 $n$ 已有真实范围条件
$$
v_n\in\operatorname{Ran}C^n.
\tag{23}
$$
对任取 $v_\ell\ne0$，令 $n_j=2^j+\ell$，则
$$
\boxed{\displaystyle
\frac{\log\|C^{-n_j}v_{n_j}\|}{n_j^4}\longrightarrow+\infty.}
\tag{24}
$$
因此对每个固定复数 $z\ne0$，级数
$\sum_{n\ge0}z^nC^{-n}v_n$ 的项沿此子列范数趋于无穷，通常按次数的范数部分和不收敛。

**真实强返还。** 在 (21) 的情形，(6) 逐个作用于有限个固定泛函，给
$$
p_j:=\frac{v_{2^j+\ell}}{\beta_{2^j}}
\longrightarrow\frac12v_\ell=:p\ne0
\quad\text{在范数中}.
\tag{25}
$$
在 (22) 的情形，原弱返还给
$N_jC^\ell x\rightharpoonup C^\ell x/2$，该列一致有界；固定紧算子将此弱收敛变为范数收敛。因此同一个 (25) 成立。此处的紧性作用在真实向量列上，不是把一个形式亚纯系数当成有界算子。

**移动来源引理。** 更一般地，若 $p_j\to p\ne0$ 强，且每个
$p_j\in\operatorname{Ran}C^{2^j+\ell}$，则
$$
\frac{\log\|C^{-(2^j+\ell)}p_j\|}{(2^j+\ell)^4}\longrightarrow+\infty.
\tag{26}
$$
证明仍用原 R267 §4 的实际柱窗
$$
U_{j,L}=\{b_j=\cdots=b_{j+L-1}=0\},\qquad L\ge1
\quad\text{先固定}.
$$
该文已经给 $\|\mathbf1_{U_{j,L}}p\|\to2^{-L/2}\|p\|$。再由
$\|\mathbf1_{U_{j,L}}(p_j-p)\|\le\|p_j-p\|\to0$，得到
$$
\|\mathbf1_{U_{j,L}}p_j\|\longrightarrow2^{-L/2}\|p\|>0.
\tag{27}
$$
对同一个 $p_j$，收缩性和实际逆的唯一性给
$$
\begin{aligned}
\|C^{-(2^j+\ell)}p_j\|
&\ge\|C^{-2^j}p_j\|\\
&\ge a_{j+L}^{-1}\|\mathbf1_{U_{j,L}}p_j\|.
\end{aligned}
\tag{28}
$$
第二行是 R267 的同一个真实权乘积下界；没有对移动向量使用未经支付的一致低位逼近。准确原权
$$
-\log a_{j+L}
=\frac{280}{3}16^{m_0+j+L}
-90\,8^{m_0+j+L}+300\,2^{m_0+j+L}-\frac{850}{3}
$$
以及 $(2^j+\ell)^4/16^j\to1$ 于是给每个固定 $L$
$$
\liminf_{j\to\infty}
\frac{\log\|C^{-(2^j+\ell)}p_j\|}{(2^j+\ell)^4}
\ge\frac{280}{3}W16^L.
$$
最后利用 $L$ 任意，证明 (26)。

将该引理用于 (25)，再用 (3)，有
$$
\log\|C^{-n_j}v_{n_j}\|
=\log\beta_{2^j}+\log\|C^{-n_j}p_j\|
\ge-500W16^j+\log\|C^{-n_j}p_j\|.
$$
除以 $n_j^4$ 得 (24)。固定因子 $z^{n_j}$ 仅加入
$n_j\log|z|=o(n_j^4)$，所以最后的级数结论也成立。证毕。

条件 (23) 必须由当前实际来源支付；若它失败，逐项逆本来便未定义，本文不替它添加定义域。以上证明已经允许有限列的全部真实抵消，也涵盖固定紧运输，但不涵盖一般无限非紧运输、随次数重选的系数或非逐项的共同闭演算。它不把环境空间的返还传给未知不变旗的特殊定义域。下一接口仍须提供真实联合来源或不同的闭演算构造。
