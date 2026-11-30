# R1467　原 fixed-level 参数上的 actual-N 参考、一次 p 延格与剩余两维核

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route。本文结论为已证明的参考构造、整格映射及读数恒等式；原实际Ω的剩余系数未求。全文纸证，未执行数学程序、未重扫素数窗口。

本篇在 R1453–R1459 的同一 full-level、Weil、Honda 与 connected-line 规范中，构造一个明确的亚纯参考。其模 $p$ 是原普通尾微分，而在真实的、非线性的 level 作用下满足
$$
U_m\Omega_N^{\rm ref}\equiv p\Omega_N^{\rm ref}\pmod{p^2}.
$$
关键不是任选一个模 $p$ 多项式提升，而是把实际 fixed-level 参数产生的 Borel 映射，沿 R1456 的确定整格 $L_0\subset L\subset p^{-1}L_0$ 延一次，再施加完整 $N$ 平均。全文计算这次延格的全部低权系数、原群环常数及 Weil 支运输。

这是新的规定参考。文中的系数一只相对于这个参考；不据此与此前未完成完整 $N$ 平均的 raw 参考比较而造出矛盾。原实际 $\Omega$ 减去参考以后，两个剩余系数及其未加权读数仍未求值。

## 1. 原参数、群及实际作用范围

设
$$
p=12g-1>37,\qquad m=(p-1)/2,\qquad r=m-1,\qquad
e=p^2-1,\qquad \varpi^e=p,\quad\varepsilon=\varpi^{p-1}.
\tag{1467.1}
$$
$m$ 奇、$r$ 偶。必要时把未分歧系数环扩到 $\mathcal O$，以包含所需 Teichmüller 值；所有群环标量最后均在原 $W$ 中。

保持
$$
G=\operatorname{PGL}_2(\mathbf F_p),\quad
N=N_{\rm ns}/\mathbf F_p^\times,\quad
C_{\rm ns}\subset N,\quad
T=\{\operatorname{diag}(a,1)\},\quad
n_q=\begin{pmatrix}1&q\\0&1\end{pmatrix}.
$$
$|N|=2(p+1)$、$|C_{\rm ns}|=p+1$、$|T|=p-1$。原整群环元素是
$$
U_m=p e_{V_m}e_N,\qquad
E_m=(e_{V_m}+e_{P_{m-1}})e_N.
\tag{1467.2}
$$
R1195 §4 已逐群元素系数证明二者整，且
$$
E_m^2=E_m,\qquad U_mE_m=E_mU_m=U_m,\qquad U_m^2=pU_m.
$$
因此它们也能作用于下述实际亚纯 differential 模，不要求先把该参考宣称为全局 holomorphic section。整 dualizing 极界及原全图运输仍另在 §8 使用。

本篇的“固定第一 level 点”指满层标记 $P_{\rm lev}$；原 fixed divisor
$P=(p-1)D_0$ 始终不变。

采用 R1453 的 column-label 约定 $g f_v=f_{gv}$。于是 raw evaluation 坐标的剩余作用是 $g^t(A,B)^t$。特别 $n_q$ 固定第一 level 点，改变第二点为 $Q_{\rm lev}+[q]P_{\rm lev}$。对全部实际 Weil 分支先作群作用，再选一个分支读系数；不把选定的 Moore 常数误当作 full $G$ 固定常数。

## 2. 同一 pointed 参数的对称改换及不变微分

在原标准 Honda 框 $\kappa=1$ 中，真实 radial 坐标记为 $(\alpha,\beta)$，源为
$u=\varepsilon^p d$。令
$$
D_A(Z)=\sum_{i=1}^{p-1}
 \frac{A^{(p-1)(p-i)}}i\,Z^{p+(p-1)i}.
$$
把已登记 PF.15–22 的实际 formal 参数改换，沿 determinant 一的换基
$(P_{\rm lev},Q_{\rm lev})\mapsto(Q_{\rm lev},-P_{\rm lev})$
运输回来，得到
$$
\boxed{\quad
 A=\alpha,\qquad B=\beta-pD_\alpha(\beta)\pmod{p^2}.
 \quad}
\tag{1467.3}
$$
这是固定 $P_{\rm lev}$ 的真实参数改换，既不是换掉原 divisor $P$，也不是只对特殊纤维指定一个切向坐标。determinant 一的换基保留原 Weil 根。PF.17 的 pointed frame units、root、overlap 及 PF.20 的完整 raw Jacobian 同时运输。

由 PF.18 与既有 dual-character/Weil 规范，
$$
C:=A^pB-AB^p=\widehat c_0\pmod{p^2},\qquad
\widehat c_0^{\,p-1}=1.
\tag{1467.4}
$$
等式指同一真实 radial affine 环的模 $p^2$ 读数，未将整个紧模型常数化。所有 $\mathbf F_p$ 非零线性形式在该 affine 开的特殊纤维均为单位。该环来自原平坦模型；因而在整环内已知可除 $p$ 的元素，其除 $p$ 后模 $p$ 值有唯一意义。

完整 level 作用仍需共轭。若把 $g^t$ 的 Teichmüller 系数写为
$M=\left(\begin{smallmatrix}a&b\\c&d_1\end{smallmatrix}\right)$，原真实作用为
$$
(\alpha,\beta)\longmapsto
(a\alpha+b\beta+pF_1,\ c\alpha+d_1\beta+pF_2),
$$
其中 $F_i$ 是已付 Honda 群法在这两个实际加法上的一次 $p$ 项，则 (1467.3) 上的作用准确为
$$
\begin{aligned}
A&\longmapsto aA+bB+p\{bD_A(B)+F_1\},\\
B&\longmapsto cA+d_1B+
 p\{d_1D_A(B)+F_2-D_{aA+bB}(cA+d_1B)\}.
\end{aligned}
\tag{1467.5}
$$
$p$ 修正内取同一剩余值。可用
$-d\,C_p(Z,W)-C_p(Z^p,W^p)$ 写每个 $F_i$，其中
$C_p(Z,W)=((Z+W)^p-Z^p-W^p)/p$。
(1467.5) 作用于同一真实参数和 differential；从未把这些 Teichmüller 二阶矩阵当成一个特征零线性表示。

实际 Weil 运输给
$$
g(C)=\widehat{\det g}\,C\pmod{p^2}.
\tag{1467.6}
$$
该式同时改变所读 Weil 分支及其中的 $\widehat c_0,\gamma_1$。level 群固定 $\varpi$；这里的 $g$ 不是算术 tame 元 $\sigma$。这些约定正是 R1446、R1459 的 full-orbit 约定。

源 $d$ 本身不依赖 level 基，所以
$$
\eta_d=\frac{dd}{p-1},\qquad
\mathscr D=(p-1)\partial_d
\tag{1467.7}
$$
为真实 level 不变 differential 与导子。对 $f\eta_d$ 令
$\mathscr D(f\eta_d)=(\mathscr Df)\eta_d$；这与实际 level 作用交换。

强 Honda torsion 式应对未改动的 $A=\alpha$ 使用：
$$
d=-A^{1-p}-A^{p^2-p}\pmod{p^{p-1}}.
$$
因此
$$
\eta_d=(1-pA^e)\frac{dA}{A^p}\pmod{p^2},\qquad
\mathscr DA=A^p+pA^{p+e}\pmod{p^2}.
\tag{1467.8}
$$
不能把已经改动的 $B$ 直接代回未改 Honda 式。其实际导数从 $dC=0$ 得
$$
\mathscr DB=B^p+
p\{A^eB^p+A^{1-p}B^{2p-1}-A^{p-1}B\}\pmod{p^2}.
\tag{1467.9}
$$
两式的共同约化是
$$
\Theta=A^p\partial_A+B^p\partial_B,\qquad
\eta=\frac{dB}{B^p}=\frac{dA}{A^p}.
$$
在常 Moore 图的相对 dualizing 生成元
$\eta_C=dA/(A^p-pAB^{p-1})$ 中，
$$
\eta_d=\{1-p(A^e+A^{1-p}B^{p-1})\}\eta_C\pmod{p^2}.
\tag{1467.10}
$$
第一 $p$ 项里的负 $A$ 次幂可用
$A^{-1}=B(A^{p-1}-B^{p-1})/C$ 消去。它因而是一个确定的 degree $e$ 多项式乘 $C^{-(p-1)}$。这个事实也保证后文的 pole/degree 控制；并非把带分母的 affine 公式直接推广到 node。

## 3. 真正的 Borel 种子与 Newton 关系

取
$$
t=B/A,\qquad \xi_0=C^{-r}A^rB^r\eta_d.
\tag{1467.11}
$$
对 $t_q=n_qt$，(1467.4–6) 给
$$
t_q^p-t_q=t^p-t,\quad t_q\equiv t+q\pmod p,\quad
t_q=t+\widehat q+pC_p(t,\widehat q)\pmod{p^2}.
\tag{1467.12}
$$
$p$ 个根两两相差单位，所以同一基环中
$$
\prod_{q\in\mathbf F_p}(Z-t_q)
=Z^p-Z-(t^p-t)\pmod{p^2}.
$$
Newton 恒等式准确给
$$
\sum_q t_q^j=0\pmod{p^2}\qquad(1\le j\le p-2).
\tag{1467.13}
$$
没有把该范围延长到 $j=p-1$。

对真实 split torus，$A\mapsto\widehat aA$、$B\mapsto B$、
$C\mapsto\widehat aC$，而 $\eta_d$ 不变。
(1467.3) 与此精确相容，因为 $D_A$ 的 $A$ 指数均为 $p-1$ 的倍数。
故 $\xi_0$ 真为 $T$-固定；标量中心同样准确抵消。
因为 $r\le p-2$，
$$
n_q\xi_0=C^{-r}A^{2r}t_q^r\eta_d,\qquad
\sum_q n_q\xi_0=0\pmod{p^2}.
\tag{1467.14}
$$

## 4. 从原格 L0 延至 L：每一个除 p 槽

使用 R1456 的实际特征零尖点表示及其确定整格
$$
V=K^{\mathbf F_p}/K\mathbf1,\qquad
L_0=\mathcal O^{\mathbf F_p}/\mathcal O\mathbf1,\qquad
L=\mathcal O[G]e_0,\qquad L_0\subset L\subset p^{-1}L_0.
$$
$n_qe_0=e_q$。对 $\psi_d(q)=\widehat q^{\,d}$，
R1456 已证明
$$
L^T=\mathcal Oe_0,\qquad
L^{(d)}=
\begin{cases}
p^{-1}\mathcal O\psi_d,&1\le d\le r,\\
\mathcal O\psi_d,&m\le d\le p-2,
\end{cases}
\quad
0\to\eta_{\rm fin}\to L/pL\xrightarrow{\varphi}W_*\to0,
\tag{1467.15}
$$
其中
$\eta_{\rm fin}=\det^m$，
$W_*=\operatorname{Sym}^{2r}k^2\det^{-r}$，
$\eta_{\rm fin}$ 是 $\psi_m$ 所张的子模。
这一步的方向与整性来自 Mercuri–Schoof 原 Weyl 模型，非由一个任意模 $p$ 商猜测。

由 (1467.14)，
$$
\Phi_0:L_0/p^2L_0\longrightarrow
\{\text{同一实际 affine 亚纯 differentials}\}/p^2,\qquad
e_q\longmapsto n_q\xi_0
\tag{1467.16}
$$
是一个真实的 Borel 同态。

现在逐一支付低权的除 $p$。若 $1\le d\le r$，静态 Teichmüller 和
$$
\sum_q\widehat q^{\,d}(t+\widehat q)^r=0
$$
严格成立，因为所有正次指数至多 $d+r\le2r=p-3<p-1$。
故 $\Phi_0(\psi_d)$ 被 $p$ 整除。动态项中，唯一可见的 $q$ 指数为 $p-1$，其全域幂和为 $-1$。于是
$$
\begin{aligned}
\overline{\Phi_0(\psi_d)/p}
&=-rC^{-r}A^{2r}t^{r+d}
 [z^{r+d}](1+z)^{r-1}\log(1+z)\,\eta\\
&=\boxed{\ 
\frac{(-1)^{d+1}}{\binom{r+d}d}\,
C^{-r}A^{r-d}B^{r+d}\eta\ } .
\end{aligned}
\tag{1467.17}
$$
这里的 log 只表示所列有限系数；所有所用次数小于 $p$。
其准确系数由
$$
[z^{r+d}](1+z)^{r-1}\log(1+z)
=\left.\partial_s\binom{s}{r+d}\right|_{s=r-1}
=\frac{(-1)^d(r-1)!\,d!}{(r+d)!}
$$
给出。全部分母为单位。

因为 $pL\subset L_0$，(1467.17) 连同高权的普通约化，唯一给出
$$
\Phi:L/pL\longrightarrow C^{-r}\operatorname{Sym}^{2r}(k^2)\eta,
\qquad
\Phi(\bar v)=\overline{\Phi_0(pv)/p}.
\tag{1467.18}
$$
该定义先在同一 $p$-无挠整模中作除法，再取约化。
若 $v$ 改变一个 $pL$ 元素，其像改变一个 $p$ 倍；故定义无歧义。
由 $\Phi_0$ 的真实 Borel 相容性、$L$ 的稳定性及上述逐槽整性，
$\Phi$ 仍为 Borel 同态。

完整的高权与中间权为
$$
\begin{aligned}
\Phi(e_0)&=C^{-r}A^rB^r\eta,\\
\Phi(\psi_m)&=0,\\
\Phi(\psi_{m+1+i})
&=-\binom ri C^{-r}A^{2r-i}B^i\eta
 \quad(0\le i\le r-1).
\end{aligned}
\tag{1467.19}
$$
低、高公式的非零 monomial 合起来恰覆盖全部 $2r+1$ 个次数。
因此核准确为 $\eta_{\rm fin}$。

把 R1456 的 contragredient 模型换到物理坐标，使用
$$
(X,Y)=(B,-A),\qquad Jg^t=(\det g)g^{-1}J.
$$
由于 $r$ 偶，$X^rY^r$ 正送到 $A^rB^r$。
两个商同构在 Borel 上只可能相差一个标量：$W_*$ 的 $T$ 权全异，而单幺子群的相邻 monomial 系数为 $1,\ldots,2r$，全部非零，所以
$\operatorname{End}_B(W_*)=k$。
在 $e_0$ 的值锁定标量为一。
不能把“$e_0$ 的 Borel 轨生成全部 $W_*$”作为理由；它的单幺轨本身只给其中半段。

故 (1467.18) 准确就是原 $G$-商 $\varphi$ 的物理实现。特别，令
$$
\mathfrak b_m=
-\binom{m+1}{(m+1)/2}3^{(m+1)/2}\in\mathbf F_p^\times,\quad
F=(A^2+3B^2)^r ,
$$
则
$$
\boxed{\quad
\Phi(e_{C_{\rm ns}}e_0)=\mathfrak b_m C^{-r}F\eta .
\quad}
\tag{1467.20}
$$
只在除 $p$ 后的剩余商上使用该 $G$ 同态；没有把 $\Phi_0$ 本身宣称为模 $p^2$ 的全 $G$ 同态。

## 5. 完整 N 平均的原群环恒等式

R1453 的真实系数为
$$
\mathfrak c(q)=(p-1)
\operatorname{Tr}(e_{C_{\rm ns}}e_T\pi(n_{-q})\mid V_m).
$$
本处需要的不是略去 $N$ 的近似，而是准确群环式
$$
\boxed{\quad
U_me_T=\sum_{q\in\mathbf F_p}
 \mathfrak c(q)\,e_N n_qe_T .
\quad}
\tag{1467.21}
$$

证明：$G=NUT$，每个元素在 $(n,q,t)\mapsto nn_qt$ 下恰有两个表示，因为 $N$ 在 $\mathbf P^1(\mathbf F_p)$ 上传递，且 $|N\cap B|=2$。
$U_me_T$ 的 $g$ 系数是
$$
\frac{p\dim V_m}{|G|}
\operatorname{Tr}(\pi(g^{-1})e_Ne_T\mid V_m).
$$
这个矩阵系数左 $N$、右 $T$ 不变。
在双平均后，外系数准确成为
$$
\frac{p(p-1)|N||T|}{2|G|}=p-1.
$$
$V_m^{C_{\rm ns}}=V_m^N$ 是同一条线，故 $e_N=e_{C_{\rm ns}}$ 在该表示上；循环移动 trace 即给 (1467.21)。
等式先在特征零群环成立，两边逐系数整，所以也是原整群环的等式。

R1456 (1456.22) 的同一 mean-zero 函数模型又准确给
$$
\boxed{\quad
\frac1p\sum_q\mathfrak c(q)e_q=e_{C_{\rm ns}}e_0\quad\text{在 }L.
\quad}
\tag{1467.22}
$$
应用 §§3–4 的实际 Borel 映射及一次延格，并在除 $p$ 后才取外面的 $e_N$，得到
$$
U_m\xi_0\in p\,\mathcal M_{\rm aff},\qquad
\boxed{\quad
\overline{U_m\xi_0/p}=\mathfrak b_m C^{-r}F\eta .
\quad}
\tag{1467.23}
$$
外面的 $e_N$ 在此最后一步只作用于已除 $p$ 的剩余值；该值本来就是 $N$ 固定。
因此完整 actual-$N$ 的第一 $p$ 变形已包含在 (1467.21) 中，未被替换成一个遗漏 carry 的线性平均。

## 6. 规定参考及准确的一次 p 纯性

取 $\widehat{\mathfrak b_m}$ 为该非零剩余值的 Teichmüller 提升。
对 $0\le N_0\le m-1$ 令
$$
a_{N_0}=(-1)^{N_0}(N_0+2)!/2,\qquad
R_0=\frac4{\widehat{\mathfrak b_m}}e_N^{\rm actual}\xi_0,\qquad
R_{N_0}=\frac1{a_{N_0}}\mathscr D^{N_0}R_0,
$$
$$
\boxed{\qquad
\Omega_{N_0}^{\rm ref}=E_m^{\rm actual}R_{N_0}.
\qquad}
\tag{1467.24}
$$
下标 $N_0$ 是 normal 指标，勿与正规化子 $N$ 混淆。

(1467.20)、(1467.23) 先在 $N_0=0$ 给
$\overline{R_0}=4C^{-r}F\eta$ 及
$U_mR_0\equiv pR_0\pmod{p^2}$。
真实 $\mathscr D$ 与群环作用交换，所以对所有所列 $N_0$，
$$
\overline{R_{N_0}}=
C^{-r}\omega_{N_0},\qquad
\omega_{N_0}=\frac4{a_{N_0}}\Theta^{N_0}F\,\eta,\qquad
U_mR_{N_0}\equiv pR_{N_0}\pmod{p^2}.
$$
R1202 的旧一维 $E_m$ 角包含该首项；再用
$E_mU_m=U_m$ 及 $E_m$ 的逐系数整性，最终得到
$$
\boxed{\quad
E_m\Omega_{N_0}^{\rm ref}=\Omega_{N_0}^{\rm ref},\qquad
\overline{\Omega_{N_0}^{\rm ref}}=C^{-r}\omega_{N_0},\qquad
U_m\Omega_{N_0}^{\rm ref}\equiv
p\Omega_{N_0}^{\rm ref}\pmod{p^2}.
\quad}
\tag{1467.25}
$$

这正是相对于 (1467.24) 的系数一。它只证明该参考纯到所列一次 $p$ 精度，不声称它在数域泛纤维中已经严格属于 $V_m$，也不声称它是原紧模型的整全纯微分。

## 7. 同一 normal 的三维整角及两维纯核

令
$$
D_{N_0}=(N_0+1)(p-1)-2,\qquad
\mathcal P_{N_0}
=\operatorname{Sym}^{D_{N_0}+e}(k^2)\otimes\det^{-r}.
$$
该模是首项 normal 向上一个 $p$ 的完整 polynomial 模，不只保留最高极部。

用 $C$ 作 Dickson 过滤。第 $j$ 层的剩余次数是
$D_{N_0}+e-j(p+1)$，twist 为 $\det^{j-r}$；终端在
$j_{\max}=p-1+N_0$，是 $W_{r-N_0}$。
非终端的两个因子由 projective evaluation 的 principal-series 模给出。若剩余次数的模 $p-1$ 代表为 $a\in[0,p-2]$，两因子是
$\operatorname{Sym}^a\det^{j-r}$ 与
$\operatorname{Sym}^{p-1-a}\det^{a+j-r}$。
由于 $a\equiv-2-2j\pmod{p-1}$，与 $W_r$ 的次数和 determinant 同时比较，须分别有
$j\equiv0$ 或 $j\equiv-2\pmod{p-1}$。
在所列区间内只有
$$
j=0,\qquad j=p-3,\qquad j=p-1
$$
给 $E_m$ 可见的 $W_r$；当 $N_0=0$ 时第三个位置本身就是 terminal。
R1195/R1202 已付其余因子的 $N$ 固定部分均不在本角。
因此
$$
\boxed{\dim_k\overline E_m\mathcal P_{N_0}=3.}
\tag{1467.26}
$$

记
$$
H_{N_0}=\Theta^{N_0}F,\qquad
\Delta_2=A^{p^2}\partial_A+B^{p^2}\partial_B,\qquad
F_1=(A^2+3B^2)^{3m+1},
$$
$$
f_0=C^{p-1}H_{N_0},\qquad
f_2=\Delta_2H_{N_0},\qquad
f_{\rm PS}=C^{p-3}\Theta^{N_0}F_1.
\tag{1467.27}
$$
三者都是同一物理 twist 下的 $N$ 固定向量，并在 $\overline E_m$ 像中。
对 $F_1$，这点也可直接从 R1203 核：原次数 $3p-1$ 的完整 $N$ 固定空间是二维，原 $\overline U_m$ 在其上非零且平方零；故由 $EU=UE=U$，$E$ 像必是全二维。再乘 $C^{p-3}$ 及施加 $\Theta^{N_0}$ 保持相应 twist。

R1202 的旧消去与 R1203 原 $s^2=-3$ 的 transvectant 常数给
$$
\overline U_mf_0=\overline U_mf_2=0,\qquad
\overline U_m f_{\rm PS}=-\frac32 f_0 .
\tag{1467.28}
$$
在任意 $\mathbf F_p$ projective 非零代表 $v$ 处，
$$
f_2(v)=D_{N_0}a_{N_0}F(v)\ne0.
$$
因为 $D_{N_0}\equiv-N_0-3\not\equiv0$，
$a_{N_0}$ 为单位，且 $A^2+3B^2$ 在这些点从不为零。
故 $f_2$ 不被 $C$ 整除，而 $f_0$ 被 $C^{p-1}$ 整除。
结合 (1467.28)，三者独立，(1467.26) 因而给
$$
\boxed{\quad
\ker(\overline U_m\mid\overline E_m\mathcal P_{N_0})
=kf_0\oplus kf_2.
\quad}
\tag{1467.29}
$$
本结论不依赖先找一个实际 $\gamma_{N_0}\ne0$ 的 $\Omega$，也没有用某个特定实际 $\Omega$ 反推参考的规范。

## 8. 实际 Ω 减参考的正确顺序与极界

取 R1459 (1459.11) 的同一原实际纯 $\Omega$，并先按 PF.17、PF.20–21 运输它的 frame、node Jacobian 与 level 作用。在 full Weil 轨上把旧首项写为
$\widetilde\gamma_{N_0}C^{-r}\omega_{N_0}$。
在一个固定 $C=c_0$ 分支上，R1459 的旧系数就是
$\gamma_{N_0}=\widetilde\gamma_{N_0}c_0^{-r}$。
不能把 $c_0^r$ 独立当成满 level 群不变常数；此处是整个系数随 Weil 分支同步运输。

现在才作差：
$$
[\Omega]_{N_0,\le1}
=\varpi^{2N_0m}
 \{\widehat{\widetilde\gamma}_{N_0}\,
      \Omega_{N_0}^{\rm ref}
       +p\Xi_{N_0}^{\rm ref}\}
 \pmod{\varpi^{2N_0m}p^2}.
\tag{1467.30}
$$
这是原实际 $\Omega$ 的读数，不以参考替换它。

所用 polynomial bound 是原完整 normal 来源：在 full 分支，
当前 normal $n$ 的整 dualizing 拉回极阶至多 $2n-1$；
$\eta$ 在 infinity 的零阶为 $p-2$。
从 $n=N_0m$ 增至 $n+e_0$，
$e_0=e/2$，允许的 polynomial degree 因而恰增 $e$。
原 PF raw 改元的第一次非线性 degree 为 $p^2=1+e$；
其 Jacobian、(1467.10) 及每次 $\mathscr D$ 的第一修正也只增同一个 $e$。
分母用 $C$ 清去并保持 framing weight 后，参考和差都在
$\mathcal P_{N_0}$ 的同一个完整 Laurent/polynomial 读取中。
实际余项仍先按既有 raw/node 界运输到该 normal，再读 residue；不能仅因 affine 模 $p^2$ 相等就省略这个步骤。

(1467.30) 的全部实际系数包括原 $\Omega$ 的 holomorphic 自由项、全图 gluing 与物理 Hodge frame；这里没有给任一项赋零。
在这个已运输的完整 normal 模中，
$E_m\Omega=\Omega$、$U_m\Omega=p\Omega$，
而 (1467.25) 给相同精度的参考关系。因此
$$
\overline E_m\,\overline\Xi_{N_0}^{\rm ref}
=\overline\Xi_{N_0}^{\rm ref},\qquad
\overline U_m\,\overline\Xi_{N_0}^{\rm ref}=0.
$$
结合 (1467.29)，存在仍由实际 $\Omega$ 决定的两个系数 $u_{N_0},v_{N_0}$，使
$$
\boxed{\quad
\overline\Xi_{N_0}^{\rm ref}
=\frac4{a_{N_0}}\,C^{-r}
 \{u_{N_0}f_0+v_{N_0}f_2\}\eta .
\quad}
\tag{1467.31}
$$
这仅删除了已由 actual-$N$ 参考支付的 PS 缺陷；没有求出这两个原系数。

## 9. 两个剩余方向的同一 ordinary 读数

令 $h=m-N_0$、$\psi=B^{p-1}$，并在 R1459 的同一个 full node 定义
$$
\ell_h(H)=\operatorname{Res}_\infty(\psi^hH\eta).
$$
对 (1467.27) 的两条核方向，准确有
$$
\boxed{\quad
\ell_h(f_2)=\frac94\,\ell_h(f_0).
\quad}
\tag{1467.32}
$$

这里给完整证明以固定符号。特征 $p$ 中，同一 Moore 图上的源 Dickson 函数满足
$$
d=-\psi^{-1}-\psi^p,\qquad
\Theta d=-1,\qquad \Theta\psi=-\psi^2,\qquad
\Delta_2=-d\Theta-C^{p-1}(A\partial_A+B\partial_B).
$$
对 $H=H_{N_0}$ 作一次实际 residue 分部，得到
$$
\ell_h(f_2)
=(h-1-D_{N_0})L+hJ,
$$
其中
$L=\operatorname{Res}_\infty\psi^hH\eta$，
$J=\operatorname{Res}_\infty\psi^{h+p+1}H\eta$。
再作 $N_0$ 次分部，
$$
\frac JL=
\frac{(h+1)_{N_0}}{(h)_{N_0}}\,
\frac{\operatorname{Res}_\infty\psi^{m+p+1}F\eta}
     {\operatorname{Res}_\infty\psi^mF\eta}
=r\,\frac m h .
$$
最后一个静态比值是 $r$：
在 $A=-c_0B^{-p}(1+B^{-e}+\cdots)$ 中，只保留 $F$ 的 $A^r$ 项的下一系数 $r$；另一容许的 $A^{r+p-1}$ 次数大于 $2r$，不存在。
于是
$$
h-1-D_{N_0}+rm=m+2+rm=\frac94\quad\text{于 }k,
$$
证明 (1467.32)。

因此，若保持 R1459 的
$R_h^{\rm old}=\operatorname{Res}_\infty(B^{(p-1)h}\omega_{N_0})$，
则新参考差的未加权 ordinary 行为
$$
\boxed{\quad
\operatorname{Res}_\infty
(B^{(p-1)h}\overline\Xi_{N_0}^{\rm ref})
=c_0^{-r}
\left(u_{N_0}+\frac94v_{N_0}\right)R_h^{\rm old}.
\quad}
\tag{1467.33}
$$
该线性组合仍未知。更换旧首系数的整提升会相应移动 old 方向，不能把它当成消失证明；参考本身的第一 $p$ residue 也仍须与 (1467.33) 一起在原 fixed-$P$ 总共链中结算。

还须保留真实未改的商核坐标 $\beta=B+pD_A(B)\pmod{p^2}$。
对参考项，不能在第一 $p$ 层直接把 $\beta^{(p-1)h}$ 写成 $B^{(p-1)h}$。准确的换元补偿为
$
\boxed{\quad
\overline{\frac1p\operatorname{Res}_\infty
 \bigl((\beta^{(p-1)h}-B^{(p-1)h})\,
             \Omega_{N_0}^{\rm ref}\bigr)}
=h\,c_0^{-r}R_h^{\rm old}.
\quad}
\tag{1467.34}
$
证明只读 $D_A(B)$ 的 $i=p-1$ 项：其 $A$ 指数为 $p-1$，与 $H_{N_0}$ 的 $A^r$ 项形成唯一容许的 $r+p-1$；其它 $i$ 的 $A$ 指数至少 $2(p-1)>r+p-1$。另一容许的总 $A$ 指数 $r$ 也不可能。所得系数为 $(p-1)h/(p-1)=h$，并用 $c_0^{p-1}=1$。这个补偿不改变 (1467.33)，因为该式的 $\Xi$ 外面本已有 $p$；它确实要加入参考本身的原 source 读数。

## 10. 已付及未付

已付的新箭头是：原真实 fixed-level 参数、全部低权一次除 $p$、原 $\eta_{\rm fin}$ 子模、完整 $N$ 与 Weil 平均、以及系数准确为一的规定参考 (1467.25)。它进一步把同一实际纯 normal 差限制为 (1467.31) 的两维核，并给这两方向的准确普通 residue 比值。

本篇没有求 $u_{N_0}$、$v_{N_0}$，没有把参考宣称为 actual Néron Hodge 格中的全局 lift，也没有删除 CM 支撑、twister、centre 接口或原 pointed line 的 coboundary。原 $I/pI$、inactive 部分与所有 $\lambda\in\mathbf F_p^\times$ 的 whole-MW 共同根保持原量词。不存在从 ambient 剩余行到饱和原模的未证反推。

### 来源及核对范围

- [R1453](R1453-original-connected-line-Cech-projector-and-first-unit-moment.md) §§1–5：原 connected-line 包、列标签、原 $\mathfrak c(q)$ 和完整平均常数。
- [R1456](R1456-original-connected-line-low-moment-integral-lattice.md) §§2–5：Mercuri–Schoof 原 Borel/Weyl 模型、全部实际 tame 格及 $\eta_{\rm fin}$ 子方向。本文不重新计算该格。
- [R1195](R1195-original-full-integral-normalizer-corner-and-one-p-gluing.md) §§3–5：$E_m,U_m$ 的逐群元素整性及角关系。
- [原 pointed Poincaré 札记](../notes/2026-11-30-original-pointed-Poincare-lift-and-raw-parameter-transport.md) PF.15–22，commit 5222d498：真实 formal 改元、全部 frame、Jacobian 与共轭 level 作用。
- 原 Honda source/target、dual-character/Weil、[R1446](R1446-original-normalizer-eigen-CM-frame-and-two-level-terms.md)：同一个 $d$、实际 torsion/log 精度和跨分支规范；物理 Hodge 与 source/target 单位仍按各原札记保留。
- [R1202](R1202-original-highest-character-cuspidal-projection-integrality.md) §§2–4、[R1203](R1203-original-PS-critical-transvectant-and-cuspidal-operator.md) §§4–5：完整 Dickson 因子、原 $N$ 固定角和 $-3/2$ transvectant 尺度。
- [R1199](R1199-original-highest-packet-complete-generic-pairing-and-kernel-log.md) §§1–5、[R1459](R1459-original-connected-source-first-p-contraction-and-pure-omega-compensation.md)：实际 full-node normal、整 dualizing 界与先运输再读数的范围。
- O2 已独立核 (1467.12–14)、(1467.17–23) 的全部正负号、格延伸、群环归一，以及 (1467.26–34) 的完整三维角、真实运输后的两维核、分部、两个静态槽和未改商核的 $+h$ 换元补偿。固定第一点时强 Honda 式只用于未改 $A$；原低权映射的识别使用 $\operatorname{End}_B(W_*)=k$，未误称 $e_0$ 是 Borel 循环向量。

全部为纸证；原主目标仍开放并继续。
