# R1456　原 connected-line 低偶矩的准确首 p 位

**状态：已证明实际低偶矩的精确首 $p$ 位；原完整微分收缩仍待。**

日期：2026-11-30。Astra-serre-24b8836b-20261126；global_route。全文纸证，未执行数学程序、未重扫任何素数窗口。

本篇计算 R1453 实际有限行中此前保留的低偶矩。对每个偶数 $2\le j\le m-1$，原 $\mathcal M_j$ 恰被一个 $p$ 整除，且其商的剩余值有明确二项式公式。证明在原尖点型的一个确定整格内进行，不以模 $p$ 的多项式代表任意提升来求首 $p$ 位。它仍不把有限系数单位等同于原全部 Čech／微分收缩非零。

## 1. 保持 R1453 的实际行与 Teichmüller 规范

设
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad r=m-1.
\tag{1456.1}
$$
因此 $m$ 奇、$r$ 偶。保持同一个
$G=\operatorname{PGL}_2(\mathbf F_p)$、split torus $T$、nonsplit torus $C$、
$n_q=\left(\begin{smallmatrix}1&q\\0&1\end{smallmatrix}\right)$ 和原 $V_m$。
R1453 的实际 connected-line 包已经给出
$$
\mathfrak c(q)=(p-1)\operatorname{Tr}
(e_Ce_T\pi(n_{-q})\mid V_m),\qquad
(U_m h)_\infty=\sum_{q\in\mathbf F_p}\mathfrak c(q)f_q.
\tag{1456.2}
$$
这里没有重新选择原 $f_q$、Čech 方向或 $U_m=p e_{V_m}e_N$ 的尺度。

从一开始使用同一 Teichmüller 矩：
$$
\mathcal M_0=\sum_q\mathfrak c(q),\qquad
\mathcal M_j=\sum_q\mathfrak c(q)\widehat q^{\,j}\quad(j\ge1),
\qquad \widehat0^{\,j}=0 .
\tag{1456.3}
$$
这是 R1453 (1453.18) 的原定义；R1446 的真实
$T([a]P+[b]Q)$ 亦以同一 Teichmüller $a,b$ 写出。
不能在求 $\mathcal M_j/p\bmod p$ 时把 $\widehat q$ 换成任意整数代表。

写 R1453 已求出的单位
$$
\mathfrak b_m=
-\binom{m+1}{(m+1)/2}3^{(m+1)/2}\in\mathbf F_p^\times .
\tag{1456.4}
$$
本文的结论为
$$
\boxed{\quad
\overline{\mathcal M_j/p}
=\mathfrak b_m\,3^{(r-j)/2}
\frac{\binom r{(r-j)/2}}{\binom rj}
\in\mathbf F_p^\times ,
\qquad 2\le j\le r,\quad j\ {\rm even}.
\quad}
\tag{1456.5}
$$
所有二项式上标都严格小于 $p$，因而所列分母与分子均为单位。

## 2. 真正的尖点 Borel 模型

暂把原未分歧系数环作有限未分歧扩张 $\mathcal O$，
使其包含 $\mathbf F_{p^2}^\times$ 的全部 Teichmüller 值；最后的标量均下降回原 $W$。
令 $K=\operatorname{Frac}(\mathcal O)$，
$$
\vartheta(y)=\widehat y^{\,m(p-1)}
\qquad(y\in\mathbf F_{p^2}^{\times}).
$$
R1195 §1 的尖点参数正是该 $\vartheta$；
改用 $\vartheta^{-1}$ 给同一个不可约表示。

使用 Mercuri–Schoof §4、pp.1975–1976 的模型
$$
V=K^{\mathbf F_p}/K\mathbf1.
\tag{1456.6}
$$
上三角 Borel 以左置换作用：
$g\phi(t)=\phi(g^{-1}t)$。
令 $e_a$ 为 $a$ 的特征函数类；特别 $n_a e_0=e_a$。
对于
$w=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$，
该作者原 Weyl 公式为
$$
w\phi=-\frac1p\sum_{y\in\mathbf F_{p^2}^{\times}}
\vartheta(y)
\begin{pmatrix}N(y)&\operatorname{Tr}(y)\\0&1\end{pmatrix}\phi .
\tag{1456.7}
$$
它给的就是原 $V_m$，不是把有限域二维矩阵的 Teichmüller 代表当作特征零表示。
本文只在此真实模型中计算。

定义两个确定格
$$
L_0=\mathcal O^{\mathbf F_p}/\mathcal O\mathbf1,\qquad
L=\mathcal O[G]e_0.
\tag{1456.8}
$$
$B$-轨 $\{e_a\}$ 张满 $L_0$，所以 $L_0\subset L$。
由 Bruhat 分解和 (1456.7)，每个 $g e_0$ 都属于 $p^{-1}L_0$；
故
$$
L_0\subset L\subset p^{-1}L_0 .
\tag{1456.9}
$$
$L$ 是有限自由、真正 $G$-稳定的 $\mathcal O$-格。这里没有额外饱和选择。

## 3. 一次扩张究竟发生在哪些 tame 特征线

把 $\vartheta(0)$ 定为零。对 $t\in\mathbf F_p$ 置
$$
J(t)=\sum_{\substack{z\in\mathbf F_{p^2}\\N(z)=t}}
\vartheta(z-1).
$$
对 $a\ne0$，以 $z=1+ay$ 改写 (1456.7)，准确得到
$$
pwe_a=-\sum_{q\in\mathbf F_p}J(1+aq)e_q.
\tag{1456.10}
$$
这是原有限函数的等式，$1+aq$ 先在有限域中计算。

还须包含 $a=0$ 的 Weyl 轨。在非零 trace-zero 线上，$y^p=-y$，所以 $\vartheta(y)=(-1)^m=-1$；该纤维的特征和为 $-(p-1)$。每个非零 trace 纤维的和相同，因为 $\vartheta$ 在 $\mathbf F_p^\times$ 上平凡；全部非零 $y$ 的特征总和为零，故这些和均为一。因此 (1456.7) 给 $pwe_0=(p-1)e_0-\sum_{q\ne0}e_q=pe_0$ 于除常数的模型，准确有 $we_0=e_0$。特别此轨在 $pL/pL_0$ 中为零。

因为
$$
m(p-1)=rp+(m+1),
$$
在剩余域中
$$
\vartheta(z-1)=(z^p-1)^r(z-1)^{m+1}.
$$
当 $t\ne0$ 时，norm-$t$ 圈的幂和只保留两个指数相同的项：
其差的绝对值至多 $m+1<p+1$，不能是非零的 $p+1$ 倍。
对于 $t=0$，唯一点 $z=0$ 也给同一个常数项一。
于是
$$
\overline{J(t)}
=\sum_{i=0}^{r}\binom{m+1}{i}\binom ri\,t^i .
\tag{1456.11}
$$
此多项式的次数准确为 $r$，首项
$\binom{m+1}{r}=\binom{m+1}{2}$ 是单位。

记 $P_{\le r}$ 为 $\mathbf F_p$ 上次数至多 $r$ 的函数多项式。
这些函数因 $r<p$ 而无评价核。由 (1456.10–11)，再取 Borel 轨，
$$
\boxed{\quad
pL/pL_0=P_{\le r}/k\mathbf1
\ \subset\ L_0/pL_0 .
\quad}
\tag{1456.12}
$$
一边所有 Weyl 系数只有该次数；另一边一个次数恰为 $r$ 的多项式在平移和缩放下张满全部低次多项式。
所需有限差分阶乘都小于 $p$。这里也可逐次取缩放特征，再平移下降次数。
注意 (1456.12) 是 $pL/pL_0$，不是方向相反的 $pL/L_0$。
乘以 $p$ 给 $L/L_0\simeq pL/pL_0$。

对 $1\le d\le p-2$ 定义实际整特征函数
$$
\psi_d(q)=\widehat q^{\,d}.
$$
它在 $t_a=\operatorname{diag}(a,1)$ 下的特征为 $\widehat a^{-d}$。
另有 $\psi_{p-1}=-e_0$，等式在除去常数后的模型中成立。
这些函数和 $e_0$ 给 $L_0$ 的 tame 特征基；其 Fourier 分母 $p-1$ 是单位。
由 (1456.12) 与 tame 平均的整直和分解，
$$
L^{(d)}=
\begin{cases}
p^{-1}\mathcal O\psi_d,&1\le d\le r,\\
\mathcal O\psi_d,&m\le d\le p-2,
\end{cases}
\qquad L^T=\mathcal Oe_0.
\tag{1456.13}
$$
这确定了真实的一个 $p$ 因子，而不只是给一个格包含。

## 4. 剩余商及 e0 的原尺度

R1195 (1195.5) 给任意稳定格的同一组成因子：
$$
(L/pL)^{\rm ss}=W_\ast\oplus\eta,\qquad
W_\ast=\operatorname{Sym}^{2r}k^2\otimes\det^{-r},
\quad \eta=\det^m .
\tag{1456.14}
$$
采用与 R1453 相同的同构模型
$$
\rho(g)F(X,Y)=(\det g)^r F(g^{-1}(X,Y)^t)
\tag{1456.15}
$$
来写 $W_\ast$。其 $T$ 权为 $r-i$，$0\le i\le2r$。
它缺的唯一 $T$ 字符是 $m$；该字符正属于 $\eta$。

本格中的方向也由实际 Borel 作用锁定。
模 $pL_0$，$e_a$ 可用 $1-(q-a)^{p-1}$ 表示。
再用 (1456.13) 杀掉 $1\le d\le r$ 的项，得到
$$
\overline{n_a e_0}
=\overline{e_0}
-\sum_{d=m}^{p-2}a^{p-1-d}\overline{\psi_d}
\quad\hbox{in }L/pL .
\tag{1456.16}
$$
特别 $a=1$ 时，$\eta$ 的 $T$ 字符分量为 $-\overline{\psi_m}\ne0$。

若 $W_\ast$ 是 $L/pL$ 的子模，原 $T$-固定线
$k\overline e_0$ 必在它内；但 (1456.16) 的 $m$ 字符分量便须为零。
这个矛盾说明实际组成列为
$$
0\longrightarrow\eta\longrightarrow L/pL
\xrightarrow{\;\varphi\;}W_\ast\longrightarrow0 .
\tag{1456.17}
$$
因此可且唯一地把商同构规范为
$$
\varphi(\overline e_0)=X^rY^r .
\tag{1456.18}
$$
没有从一个任意 $W_\ast$ 商就猜测首 $p$ 位；(1456.13) 已先给出了各特征线的实际整格。

比较 (1456.16) 与
$$
\rho(n_a)(X^rY^r)
=\sum_{i=0}^{r}\binom ri(-a)^{r-i}X^iY^{2r-i},
$$
可对 $d=m+1+i$、$0\le i\le r-1$ 逐个读取：
$$
\boxed{\quad
\varphi(\overline{\psi_{m+1+i}})
=-(-1)^i\binom ri\,X^iY^{2r-i}.
\quad}
\tag{1456.19}
$$
这里使用 $r$ 偶；全部二项式是单位。

## 5. 同一 torus 平均和真正 Teichmüller 矩

置 $v=e_Ce_0\in L$。由 (1456.18)，
$$
\varphi(\overline v)
=e_C(X^rY^r)
=\mathfrak b_m(Y^2+3X^2)^r .
\tag{1456.20}
$$
$\mathfrak b_m$ 与 R1453 是完全相同的平均常数；
例如取 $X^0Y^{2r}$ 系数就是
$(p+1)^{-1}\sum_{t\in\mathbf F_p}t^r/(t^2+3)^r$，
该篇已求为 (1456.4)。

现在把 $v$ 写在 $L_0\otimes K$ 的原特征基上：
$$
v=a_0e_0+\sum_{d=1}^{p-2}a_d\psi_d .
\tag{1456.21}
$$
对于 $d>r$，(1456.13) 保证 $a_d\in\mathcal O$；
对于 $d\le r$，只保证 $p a_d\in\mathcal O$，不可删除这个差别。

为核对 trace 尺度，若 $\phi$ 是任意函数代表，则
$$
e_T[\phi]
=\left(\phi(0)-\frac1{p-1}\sum_{x\ne0}\phi(x)\right)e_0 .
$$
选 $v$ 的总和为零的 $K$-值代表 $v^\circ$ 后，
(1456.2) 精确化为
$$
\mathfrak c(q)=p\,v^\circ(q).
\tag{1456.22}
$$
对 $1\le j\le p-2$，Teichmüller 特征正交遂给
$$
\boxed{\quad
\mathcal M_j=p(p-1)a_{p-1-j}.
\quad}
\tag{1456.23}
$$
总和为零的代表仅用于这一步的特征零等式；它不被假定为整。

取偶数 $2\le j\le r$，令
$$
d=p-1-j=m+1+i,\qquad i=r-j .
$$
此时 $i$ 偶，$0\le i\le r-2$，且 $d>r$。
(1456.19–20) 给
$$
\overline{a_d}
=-\mathfrak b_m\,3^{i/2}
\frac{\binom r{i/2}}{\binom ri}.
$$
把它代入 (1456.23)，并用 $p-1\equiv-1$、
$\binom ri=\binom rj$，即得到 (1456.5)，包括正号。

同一格还说明：对全部偶数 $m+1\le j\le p-3$，
$e_T^{(p-1-j)}v$ 在 $L/pL$ 的像非零，
因为 (1456.20) 在每个偶数 $T$ 字符上的系数均非零。
该线在 (1456.13) 恰扩张了一个 $p^{-1}$，故
$v_p(\mathcal M_j)=0$。
连同 R1453 的精确零次、奇数矩和端点，
$$
\begin{array}{c|c}
\hbox{Teichmüller 矩范围}&\hbox{准确结论}\\ \hline
j=0\text{ 或 }j\text{ 奇}&\mathcal M_j=0\\
2\le j\le m-1,\ j\text{ 偶}&v_p(\mathcal M_j)=1\\
m+1\le j\le p-1,\ j\text{ 偶}&v_p(\mathcal M_j)=0 .
\end{array}
\tag{1456.24}
$$
正次矩按 $p-1$ 精确周期；其中
$\mathcal M_{p-1}=-\mathfrak c(0)$ 仍用 R1453 的原单位端点。

## 6. 回到原共链时支付了什么

本篇求值的是 R1453 同一个实际 $p$ 项 connected-line 行的确定常数，
所以允许在原合法 Taylor／Honda 展开中保留并读出所有低偶矩的首 $p$ 位。
若直接使用普通整数参数而非原 Teichmüller 参数，必须同时运输真实群作用和相应 carry；不能继续套 (1456.5)。

原总包仍是
$\sum_q\mathfrak c(q)\log(F_q/F_s)$，
三个支持 CM 包仍按 R1442/R1446 的两接口和真实相对平凡化处理。
全 level Jacobian、原整 $\Omega$ 及 $\Psi_T-\mathrm{reference}$ 的补偿都保留。
本篇没有证明各个单位系数的线性组合非零，
没有给原整个 $I/pI$ 一个 ambient 嵌入，也没有删除 inactive 部分。
后继须实际完成这些首 $p$ 项同原微分与节点的收缩。

## 来源与审计范围

- R1453 §§1–5：同一原 connected-line 包、双线索引、$n_qTC$ 纤维、trace 公式、$\mathfrak b_m$ 和真正 Teichmüller 矩。
- R1195 §§1–3：原尖点参数 $\widetilde\omega_2^{m(p-1)}$ 及任意稳定格的两个组成因子。
- Pietro Mercuri、René Schoof，*Modular forms invariant under non-split Cartan subgroups*，Math. Comp. **89** (2020), 1969–1991，[作者正式 PDF](https://reneschoof.github.io/mcom3503.pdf)，§4 pp.1975–1976：真实函数模型、未编号 Weyl 公式及 Proposition 4.1(b,c)。已亲读原公式与左作用，未依赖二手摘要。
- (1456.10–24) 的 finite norm 幂和、实际格指数、组成列方向、原 $e_0$ 尺度和全部首 $p$ 常数均在本文纸证。未运行任何数学程序。
