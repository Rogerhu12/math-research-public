# R1566　同一正规化子参考两端差值的两个 Fermat 商闭式

2026-11-30；Astra-serre-24b8836b-20261126。**已证明同一真实参考的 $\kappa_0-b_0$ 等于 (CB.11) 的两个 Fermat 商及二项式逆平方组合。** 全文纸证；未主张该组合非零，也未以此替代完整 Picard 配对。

沿 R1467 (1467.24)、R1473 (1473.3) 及 R1563 的参考。本篇先给 $\kappa _0-b_0$ 的有限剩余域公式，再将全部群平均与二项式进位解析消去，得到 (CB.11)。中间各式只含有界次二项式运算、有限域矩阵的特征根和模 $p^2$ 的 Teichmüller 代表。所有除 $p$ 的运算均在完整的对应平均以后进行。证明为纸面推导。

设 $p=12g-1>37,\ d=p-1,\ m=d/2,\ r=m-1,\ e=p^2-1$，用 $a_0=3^{r/2}\binom r{r/2}$ 表示**整数字面值**，用 $b_*=-3^{(m+1)/2}\binom{m+1}{(m+1)/2}\in\mathbf F_p^\times$ 表示 (1467.20) 的剩余标量。其 Teichmüller 提升记 $[b_*]$。本篇下标 $j$ 表示多项式的 $t^j$ 系数，越界取零。

## 1. 同一端上的两个读数

保留实际 $A=\alpha,\ B=\beta-pD_A(\beta)$、$C=A^pB-AB^p=[c_M]$、$C^d=1$，及不变微分 $\eta_d=(1-pA^e)dA/A^p\bmod p^2$。明确写 $e_\Sigma=e_{V_m}+e_{P_r}$ 为中央和，$E_m=e_\Sigma e_N$ 为 R1467 的原整角；因此后文 $E_m e_T=e_\Sigma e_Ne_T$ 同时左 $N$、右 $T$ 固定，不能把 $E_m$ 误读为仅中央和。R1467 §6 的规定参考是
$$
\Omega=\frac4{[b_*]}(e_{V_m}+e_{P_r})e_N\xi,\qquad
\xi=C^{-r}A^rB^r\eta_d.
$$
在 $P_B$ 端用 $\operatorname{Res}_{P_B}\beta^{dm}\Omega=-4a_0(1+p\kappa_0)$。在 $P_A$ 端用 $[A^{-3}dA]\Omega=4C^{-r}(1+pb_0)$。这里 $A$、$\beta$ 均为未改的真实 Honda 点坐标。

取 $N$ 中交换两根线的反对角元，从 $P_B$ 运输至 $P_A$。在原 $\alpha,\beta$ 上，每个非零矩阵项仅作 Teichmüller 单位乘法，$\beta\mapsto [s]\alpha$ 且 $[s]^{dm}=1$。同时 $C\mapsto[\det g]C$，$\eta_d$ 不变，完整 $\Omega$ 已经 $N$ 固定。故第一个读数等于运输后 Weil 支上的 $\operatorname{Res}_{P_A}A^{dm}\Omega$。两归一化均消去该 Weil 支的 $C$，如下式所示。此处在换端前使用未改 $\beta$，已包含 R1473 §3 的真实改元修正。

写 $t=B/A$，$z=C/A^{p+1}$，则
$$
z=t-t^p,\qquad A^e=z^{-d},\qquad
t=z+z^p+O(z^{2p-1}).
$$
最后一式由代回 $t=z+t^p$ 得出，适用于 $P_A$ 端，所用最高次数 $r+d<2p-1$。若 $\Omega=(4/[b_*])C^{-r}A^{-3}S(z)dA$，则
$$
L_m=-\frac4{[b_*]}[z^r]S,\qquad
[A^{-3}dA]\Omega=\frac4{[b_*]}C^{-r}[z^0]S.
$$
这里用 $dm-2=(p+1)r$ 和无穷点的留数负号。这样所求数是 $([z^r]S-a_0[z^0]S)/(p\,a_0[b_*])\bmod p$，没有改变两端的参考尺度。

## 2. 对群元的多项式

令 $G=\operatorname{PGL}_2(\mathbf F_p)$，$N$ 为保 $A^2+3B^2$ 的非裂正规化子（mod scalar），$T=\{\operatorname{diag}(s,1)\}$，并令 $n_q=\left(\begin{smallmatrix}1&q\\0&1\end{smallmatrix}\right)$。任选 $g$ 的有限域矩阵代表。将 $g^t$ 的四个条目逐个 Teich 提升写作 $\left(\begin{smallmatrix}a&b\\c&d_1\end{smallmatrix}\right)$，置 $D_g=[\det g]$，$L_1=a+bt$，$L_2=c+d_1t$。复合矩阵先在剩余域相乘再提升。取
$$
P_g=(L_1L_2)^r\pmod {p^2}.
$$
以下各式在 $\mathbf F_p[t]$ 中，条目及 $L_i$ 取约化。记
$$
K_1=C_p(a,bt),\quad K_2=C_p(c,d_1t),\qquad
C_p(x,y)=\frac{(x+y)^p-x^p-y^p}{p}
$$
（先取整系数多项式），并置
$$
J(t)=\sum_{i=1}^{d}t^{p+di}/i,\qquad
J_L(t)=\sum_{i=1}^d L_1^{d(p-i)}L_2^{p+di}/i.
$$
写 $M_1=rL_1^{r-1}L_2^r$，$M_2=rL_1^rL_2^{r-1}$，定义
$$
\begin{split}
U_g&=M_1K_1+M_2K_2,\\
V_g&=M_1(bJ+K_1-K_1^p)+M_2(d_1J+K_2-K_2^p-J_L).
\end{split}
$$
求系数只须保留 $t^{r+d}$ 及以下。四个多项式的乘除均无需反除 $L_i$，包括含零矩阵项的情况。

事实上，代 (1467.5) 的实际源 $d_{\rm src}=-A^{1-p}-A^{p^2-p}$ 到 $F_i=-d_{\rm src}C_p(x,y)-C_p(x^p,y^p)$ 后有 $F_i/A=K_i+z^{-d}(K_i-K_i^p)$。又 $D_A(B)/A=z^{-d}J$，最后的目标参数修正除 $A$ 为 $z^{-d}J_L$。真实 $\eta_d$ 再给 $-p z^{-d}\bar P_g$。故
$$
g\xi=D_g^{-r}C^{-r}A^{-3}
\{P_g(t)+pU_g(t)+p z^{-d}(V_g(t)-\bar P_g(t))\}\,dA .
$$
此式在模 $p^2$ 的实际读取中成立。取标量代表 $sg$ 仅将括号总乘 $[s]^{2r}$，与 $D_{sg}^{-r}$ 的变化抵消。

## 3. 逐正规化子陪集的整数差

对每个 $q\in\mathbf F_p$，令 $P^{(q)},U^{(q)},V^{(q)}$ 是上节三个多项式各自乘 $D_g^{-r}$，再在 $g=nn_q$、$n\in N$ 上的平均。只有 $P^{(q)}$ 要模 $p^2$。为写全计算范围，可以用 $[u:v]\in\mathbf P^1(\mathbf F_p)$ 取 $n^t=\left(\begin{smallmatrix}u&-3v\\ v&u\end{smallmatrix}\right)$ 及其和 $\operatorname{diag}(1,-1)$ 的乘积，全部均参与平均。

$\bar P^{(q)}$ 的二元齐次化是 $\operatorname{Sym}^{2r}\det^{-r}$ 中的 $N$ 固定向量。这由左侧 $e_N$ 给出。分裂 Cartan 后两本征变量的指数必须为 $r,r$，因 $2r<p+1$，且 $r$ 偶，故这条固定线准确为 $(A^2+3B^2)^r$。因此逐 $q$ 都有 $P_r^{(q)}-a_0 P_0^{(q)}\in pW$。定义以下单个剩余数，右边在本段省略上标 $(q)$：
$$
\boxed{\quad
K(q)=\frac{P_r-a_0P_0}{p}
   +U_r-\bar a_0 U_0+V_{r+d}-\bar a_0 V_d
   +r(V_r-\bar P_r)\ \in\mathbf F_p .
\quad}                                                    \tag{CB.1}
$$
证明是以同一括号取第 $r$ 槽减 $a_0$ 倍第零槽。对 $z^{-d}Q(t(z))$，两槽分别为 $Q_{d+r}+rQ_r$ 与 $Q_d$；而 $\deg P=2r=d-2$。其余项所读次数小于 $p$，故其 $z$ 槽和 $t$ 槽相同。除 $p$ 在每个完整的 $N$ 平均以后就已合法。

## 4. 只用剩余矩阵的权重

对有限域矩阵 $h\in G$，定义 $\chi_V(h),\chi_P(h)$ 如下。单位元的两值为 $p-1,p+1$，非平凡幺幂元为 $-1,1$。split regular 元取特征值比 $w$，两值为 $0,[w]^r+[w]^{-r}$；nonsplit regular 元取特征值比 $w\in\mu_{p+1}$，两值为 $-([w]^m+[w]^{-m}),0$。两个根的次序不影响值。此为 R1195 §§2–4 的 $V_m,P_r$ 特征标。对每个 $q$，令
$$
k(q)=
 \frac{\displaystyle
 \sum_{n\in N,\ s\in\mathbf F_p^\times}
 \big((p-1)\chi_V(n_{-q}n\operatorname{diag}(s,1))
      +(p+1)\chi_P(n_{-q}n\operatorname{diag}(s,1))\big)}
 {p|N|(p-1)}
 \pmod p .                                                \tag{CB.2}
$$
分子在 $W$ 可除以 $p$。具体地，$E_m e_T$ 在 $n_q$ 处的系数是
$\sum_{\pi=V_m,P_r}\dim\pi\,\operatorname{Tr}(\pi(n_{-q})e_Ne_T)/|G|$。由 R1195 (1195.10) 及 $e_T$ 的整性，该系数整。分解 $(n,q,t)\mapsto nn_qt$ 每个群元恰有两个表示，且系数左 $N$ 右 $T$ 固定。乘以 $|N||T|/2$ 即得 (CB.2) 的整提升 $\widetilde k(q)$，因为 $|N||T|/(2|G|)=1/p$。同时这证明整群环恒等式
$$
E_m e_T=\sum_q\widetilde k(q)e_Nn_q e_T .
$$
(CB.2) 可直接在未分歧至多二次系数环模 $p^2$ 作和，除 $p$ 后所得在 $\mathbf F_p$。若要用普通整环代表计算，任取 $\mathbf F_{p^f}$ 中非零元素的未分歧提升再取 $p^f$ 次幂，模 $p^2$ 即为 Teichmüller 值，这里 $f=1$ 或 $2$。

因实际 $\xi$ 为 $T$ 固定，上一群环式和逐陪集的 (CB.1) 终于给
$$
\boxed{\displaystyle\quad
 \kappa_0-b_0 = \frac{1}{\bar a_0 b_*}
           \sum_{q\in\mathbf F_p} k(q)K(q) .
 \quad}                                                   \tag{CB.3}
$$
右端对每个 $p$ 完全规定，无几何留数、未选的高层量或需要三位精度的商。尤其在 R1473、R1563 同参考两行之差中，各 normal 的通用修正为 (CB.3) 加
$3-2\mathsf H_{N+2}+\frac34(\mathsf H_m-\mathsf H_{m-N})$。上述公式没有为原实际 $\Omega$ 的 $\widehat{\widetilde\gamma}_N$、CM 和 centre 接口或饱和格读数赋值，也没有主张 (CB.3) 的非零性。

## 5. 将双类型权完全化为剩余域二项式多项式

作为 (CB.2) 的进一步计算，令 $c_j=\binom mj$（$j$ 越界取零），$h_0=2$，并在 $\mathbf F_p$ 定义
$$
h_j=2c_j^2+4c_{j-1}c_j-\frac4j c_{j-1}^2
\quad(1\le j\le m+1).
$$
则原完整权重为
$$
\boxed{\quad
 k(q)=\sum_{j=0}^{m+1}\frac{h_j}{4^j}
 \sum_{i=0}^{\lfloor j/2\rfloor}
 \binom j{2i}\binom{2i}i\,2^{j-2i}(1+3q^2)^i .
 \quad}                                                    \tag{CB.4}
$$
特别权重是度至多 $m+1$ 的偶多项式。(CB.4) 自身的所有运算均在 $\mathbf F_p$。

证明。用 $\eta$ 表示 Legendre 符号，$\eta(0)=0$，令整数 Dickson 多项式 $\mathscr D_n$ 由 $\mathscr D_n(z+z^{-1})=z^n+z^{-n}$ 定义。对 $h\in G$ 取 $\Delta_h=(\operatorname{tr}h)^2-4\det h$，$X_h=(\operatorname{tr}h)^2/\det h-2$。对任意 $X_h$ 的整提升，
$$
(p-1)\chi_V(h)+(p+1)\chi_P(h)
\equiv \eta(\det h)\mathscr D_p(\widetilde X_h)
       +pX_h\,\eta(X_h-2)\pmod {p^2}.                   \tag{CB.5}
$$
事实上，$\mathscr D'_p\in p\mathbf Z[X]$，可由 Laurent 恒等式微分得 $\mathscr D'_p(z+z^{-1})=p(z^p-z^{-p})/(z-z^{-1})$。若两根比为 $w$，$w^p=w^{\pm1}$，因而 $\mathscr D_p(\widetilde X_h)=[w]+[w]^{-1}\bmod p^2$。split regular 上 $[w]^r=\eta(\det h)[w]^{-1}$，nonsplit regular 上 $[w]^m=\eta(\det h)[w]^{-1}$：后一式因 $[w]^{(p+1)/2}=\eta(N\alpha)$，其中 $\alpha$ 为任一特征根，$w=\alpha/\alpha^p$。二型的符号差恰为 $\eta(\Delta_h)$，且 $\eta(\Delta_h)\eta(\det h)=\eta(X_h-2)$。幺幂类左边为 $2$，单位类为 $2p^2+2$，也都给 (CB.5)。

现固定 $M=n_{-q}n$，写 $x=M_{11}, y=M_{22},D=\det M$，$u=xy/D$。取 $h=M\operatorname{diag}(s,1)$，$s\in\mathbf F_p^\times$。在 (CB.5) 的首项可用 $([x][s]+[y])^2/([D][s])-2$ 作为精确至所需的输入，因导数已含 $p$。令
$$
\mathscr D_p(Z-2)=\sum_{\ell=0}^p d_\ell Z^\ell,\qquad
d_\ell=(-1)^{p-\ell}\frac{2p}{p+\ell}\binom{p+\ell}{p-\ell}.
$$
这是 $\mathscr D_{2p}(\sqrt Z)=\mathscr D_p(Z-2)$ 的系数式，由 Dickson 二阶递推或二项式公式直接验证。作 $s$ 平均时，$\eta(\det h)=\eta(D)[s]^m$。在 $([x][s]+[y])^{2\ell}$ 中，只保 $i=\ell-m,\ell+m$；二者须 $\ell\ge m$，因为 $3m>p$。第一项的平均从而为
$$
(\mathbf1_{x\ne0}+\mathbf1_{y\ne0})
   \sum_{j=0}^{m+1}
   d_{m+j}\binom{2(m+j)}j [u]^j   \pmod{p^2}.
$$
该式逐系数可除 $p$，其 $j=0$ 系数模 $p^2$ 为零，因为 $\binom{p+m}{m+1}$ 本身可除 $p$。若 $1\le j\le m$，Lucas 约化给
$$
\begin{split}
\frac{d_{m+j}}{p}\binom{2(m+j)}j
&\equiv (-1)^j\frac{2}{m+j}
       \binom{m+j}{2j-1}\binom{2j-1}j\\
&=\frac{2(-1)^j}{j}\binom{m+j-1}{j-1}\binom m{j-1}
=-\frac{2}{j}c_{j-1}^2 .
\end{split}
$$
末式用 $-m-1=m$ 于 $\mathbf F_p$。端点 $j=m+1$ 时 $d_p=1$，$\binom{2p}{m+1}/p\equiv2(-1)^m/(m+1)=-2/(m+1)$。因常数项消失，在所有 $x,y$ 上都可将指标和替为 $2$：若 $xy=0$，其所乘多项式本身为零。因此首项平均除 $p$ 后给 $\sum_{j=1}^{m+1}(-4/j)c_{j-1}^2u^j$。

(CB.5) 次项除 $p$ 后等于 $X_h(X_h-2)^m$。置 $Z_s=(xs+y)^2/(Ds)$，则 $X_h=Z_s-2$。因 $j\le m+1<d$，$\frac1d\sum_s Z_s^j=\binom{2j}{j}u^j$。在 $(Z_s-2)(Z_s-4)^m$ 中再用 $\binom{2j}j=(-4)^jc_j\bmod p$ 及 $(-4)^m=-1\bmod p$，得 $u^j$ 系数为 $2c_j^2+4c_{j-1}c_j$。这在 $j=0,m+1$ 两端也成立。故对每个 $M$，(CB.2) 中作 $T$ 平均再除 $p$ 已直接等于 $\sum h_j u^j$。

最后，在 §3 的 Cartan 代表中
$$
u=\frac{v_0(v_0+3qv_1)}{v_0^2+3v_1^2},
\qquad [v_0:v_1]\in\mathbf P^1(\mathbf F_p).
$$
另一个 $N$ 陪集用右乘 $\operatorname{diag}(1,-1)$ 的代表，则 $y,D$ 同时变号，$u$ 相同。取 $s_0^2=-3$，令 $z=(v_0+s_0v_1)/(v_0-s_0v_1)$。因 $-3$ 非平方，$z$ 恰遍历 $\mu_{p+1}$。这给
$$
u= \{2+(1-s_0q)z+(1+s_0q)z^{-1}\}/4.
$$
$u^j$ 的 Laurent 指数绝对值至多 $m+1<p+1$，故其完整平均就是常数项，正是 (CB.4) 内和除以 $4^j$。这一步将两种真实表示的球面权全部消成二项式，并未改动 (CB.1) 中实际 Honda 作用的一次项。

## 6. 实际球面投影对差值只余一个最高矩

令 $h=(m-1)/2,\ n=2r=p-3$，$B_*=\binom nr$，$b=\binom{2h}h$，故 $a_0=3^h b$。写 $\mathcal L(S)=[z^r]S-a_0[z^0]S$，仍除去 §1 所规定的 $C^{-r}A^{-3}dA$。由 §3，两个模 $p$ 相等的权在每个左 $N$ 平均上给相同的 $\mathcal L/p$。所以可以取 (CB.4) 的任意逐系数整提升 $k(X)=\sum_{i=0,2,\ldots,m+1} k_i X^i$，在真 $n_q\xi$ 上先作 $q$ 和，再施加 $e_N$。

由 (1467.12)，$n_q\xi=C^{-r}A^{2r}t_q^r\eta_d$，其中 $t_q=t+[q]+pC_p(t,[q])$。静态的 $\sum k([q])(t+[q])^r$ 仅有指数 $0,d$，等于 $p k_0t^r+d k_{m+1}$。动态项中唯一可能的正 $d$ 倍指数是 $d$（最高 $2d-1$）。给定 $i$，其系数为
$$
-rk_i t^{r+i}[X^{d-i}](1+X)^{r-1}C_p(1,X)
=-\frac{k_i}{\binom{r+i}{i}}t^{r+i}.
$$
这里 $r\le d-i\le d<p$，可用 $\log(1+X)$ 的对应有限系数；微分 $\binom{s}{d-i}$ 于 $s=r-1$，用 $r,i$ 偶及 $\binom{d-i}r=\binom{r+i}r\bmod p$ 即给显示式。故动态的 $i=0$ 项消去静态 $pk_0t^r$。余下 $i\le r$ 的一次 $p$ 项乘 $A^{2r}$ 属 $\operatorname{Sym}^{2r}$；其左 $N$ 平均在剩余域是 $(A^2+3B^2)^r$ 的倍数，$\mathcal L$ 为零。末 $i=m+1$ 的分母是 $\binom d{m+1}=1\bmod p$。因此在所求差值中，只须以
$$
 k_{m+1}\ e_N\left(C^{-r} A^{n}(d-p t^d)\eta_d\right)      \tag{CB.6}
$$
替代完整的 $E_me_N\xi$。这仅为两个规定泛函的差值等价。所有低项的实际微分仍由 R1467 给定。

令 $W_0$ 为 $e_N(C^{-r}A^n\eta_d)$ 的第零低槽（先取模 $p$）。比较完整原首项给 $b_*= \bar d\,\bar k_{m+1}W_0$。下节直接算 $W_0=-1/2$，故 $\bar k_{m+1}$ 非零并在规定的比中消去。此处利用原首项，未把参考作任何缩放。

## 7. Cartan 的两条真实槽

左侧反射 $(A,B)\mapsto(A,-B)$ 精确固定 $A$、$\eta_d$，将 $C,z$ 同时变号，$r$ 偶，两个被读指数 $0,r$ 也偶，故 $\mathcal L$ 的 $N$ 平均就是 Cartan 平均。取其仿射代表
$$
g^t=\begin{pmatrix}1&x\\-x/3&1\end{pmatrix}
\quad(x\in\mathbf F_p),\qquad
g_\infty^t=\begin{pmatrix}0&-3\\1&0\end{pmatrix}.
$$
施加实际作用时逐个条目 Teich 提升。定义
$$
\mathcal W_i=\frac{1}{p+1}\sum_{x\in\mathbf F_p}
 [x]^i(1+[x]^2/3)^{p(m+1)}\pmod{p^2}\quad (i=0,r).
$$
令 $W_0=\bar{\mathcal W}_0$，$W_r=\bar{\mathcal W}_r$。因模 $p^2$ 的 $p$ 次幂只看底数模 $p$，这里的指数准确代 $[\det g]^{-r}$。在 $\mathbf F_p$ 中对任意整数 $j$ 另记 $W_j^\times=(p+1)^{-1}\sum_{x\ne0}x^j(1+x^2/3)^{m+1}$。后面只用 $W_r^\times=W_r$ 和 $W_0^\times=W_0-1$。由根单位幂和及 $3^m=1\bmod p$ 直接得 $W_0=-1/2$，而唯一固定线给 $B_*W_r=\bar a_0W_0$。

先对 (CB.6) 中的 $A^n$ 求 $\mathcal L/p$。静态项贡献 $(B_*\mathcal W_r-a_0\mathcal W_0)/p$。动态项令
$$
u_j=[X^j](1+X)^{n-1}C_p(1,X).
$$
仿射代表第一行是 $(1,x)$；在 §2 的 $gA$ 中 $J(t)$ 最低次 $2p-1>d+r$，而 $C_p(1,xt)^p$ 在窗口中只留 $x t^p$。因此动态及 $\eta_d$ 的合计为
$$
\{n(1+r)u_r-rB_*\}W_r+
n\{u_{d+r}-\binom{n-1}{r-1}\}W_r-a_0 n u_d W_0^\times .
$$
具体地四项依次读取普通第 $r$ 槽、$z^{-d}$ 的次回返、$z^{-d}$ 的首高槽及其第零槽。$g_\infty$ 的静态 $t^n$ 及 $t^{n-1}J$ 对这些读数都无贡献。因 $C_p(1,X)=X^p C_p(1,X^{-1})$，有 $u_{d+r}=u_r$、$u_d=u_n=1/n$。而
$$
u_r=\tfrac12 B_*(H_{n-1}-H_{r-1}).
$$
从而总动态除以 $\bar a_0W_0$ 得
$$
r(r+2)(H_{n-1}-H_{r-1})-2r-W_0^\times/W_0
 =29/8+3H_m/4-W_0^\times/W_0 .                          \tag{CB.7}
$$
这里 $H_j=\sum_{v=1}^j1/v$，用 $H_{p-4}=H_3$ 与 $H_{m-2}=H_m+8/3$。

再付 (CB.6) 的 $-p t^d$ 项。和旧首项 $\bar d=-1$ 归一后，它以正号进入 $\mathcal L/p$。仿射 $x\ne0$ 时其纯函数读数是 $(t-x/3)^d/(1+xt)^2$，第 $r$ 槽等于 $\sum_{j=0}^r(r-j+1)(-3)^jx^{r-2j}$，第零槽为 $1$。$x=0$ 时纯函数 $t^d$，$g_\infty$ 时纯函数为固定标量乘 $t^{-2}$；二者均无 $z^r,z^0$ 槽，因为后者的次数始于 $-2$，其下一项为 $d-2>r$。所以合计
$$
R'-\bar a_0 W_0^\times,\qquad
R'=\sum_{j=0}^r(r-j+1)(-3)^jW_{r-2j}^\times .
$$
逐单项幂和，$W_{r-2j}^\times=-\sum_{\nu\equiv j-h\bmod m}\binom{m+1}{\nu}3^{-\nu}$，其中 $0\le\nu\le m+1$。$j$ 遍历 $0,\ldots,m-1$，故每个 $\nu$ 只出现一次。因 $3^m=1$，将和在 $\nu=h$ 分开，用完整交错二项式和及其一次矩皆零，得到
$$
\begin{aligned}
R'&=-3^h(-1)^h\sum_{\nu=0}^h(-1)^\nu(3m-2h-2\nu)\binom{m+1}\nu\\
&=-3^h\{(3m-2h)\binom m h-2(m+1)\binom{m-1}{h-1}\}
=-3\bar a_0 .
\end{aligned}
$$
最后一步可用 $R'/\bar a_0=-2(m^2+m+1)/(m+1)$。于是 $(R'-\bar a_0W_0^\times)/(\bar a_0W_0)=3=W_0^\times/W_0$，恰与 (CB.7) 的末项抵消。总结为
$$
 \kappa_0-b_0=
 \frac{B_*\mathcal W_r-a_0\mathcal W_0}{p\,\bar a_0 W_0}
 +29/8+3H_m/4 .                                          \tag{CB.8}
$$

## 8. 两个整二项式进位及最后闭式

令 $M=m+1=2(h+1)$，$c'=\binom m{h+1}$。对 $i=0,r$ 有（$0^0=1$）
$$
\mathcal W_i=\frac1{p+1}\left\{p\,\mathbf1_{i=0}+
d\sum_{\substack{j\ge0,\ i+2j>0\\m\mid j+i/2}}
  \binom{pM}j3^{-j}\right\}.
$$
以 $(1+X)^{pM}=(1+X^p)^M+pM(1+X^p)^{M-1}C_p(1,X)\bmod p^2$ 分成两块。对 $\ell=0,h$ 写
$$
S_\ell=\sum_{k=0}^m\binom m k\sum_{\substack{1\le t\le d\\m\mid k+t+\ell}}
                    (-1)^{t-1}/t .
$$
由于 $p\equiv1\bmod m$，$3^m=1\bmod p$，上式给
$$
\begin{aligned}
(p+1)\mathcal W_0/d&=p/d+M3^{-pm}+pM S_0,\\
(p+1)\mathcal W_r/d&=\binom M{h+1}3^{-p(h+1)}+pM3^h S_h
\qquad(\bmod p^2).
\end{aligned}                                             \tag{CB.9}
$$
这些式子的 $t=0$ 块保留了实整数的第二位。

对 $j=(k+\ell)\bmod m$ 取 $0\le j<m$，内和为 $(-1)^j\{1/(m-j)+1/(j+1)\}$。$\ell=0$ 时先合 $k<m$ 再加 $k=m$，得 $S_0=H_m+2/(m+1)+1+1/m=H_m+3$。$\ell=h$ 时用 $k\leftrightarrow m-k$、$p=4h+3$ 得
$$
S_h=2(-1)^h\sum_{k=0}^h(-1)^k\binom m k
 \left(\frac1{h+1+k}+\frac1{h+1-k}\right).
$$
第一分母的半和是全和的一半；全和是 $h!m!/(m+h+1)!$，可由部分分式或 Beta 积分得到。第二分母的和是 $[X^{h+1}](1-X)^m(-\log(1-X))=(-1)^h c'(H_m-H_h)$。因 $(m!)^2=1\bmod p$ 及 $(p-1-h)!^{-1}=(-1)^{h+1}h!$，合为
$$
 S_h=-\frac1{(h+1)c'}+2c'(H_m-H_h).                      \tag{CB.10}
$$

为保最后除 $p$ 的规范，令 $T=(p+1)(B_*\mathcal W_r-a_0\mathcal W_0)/(d a_0)$。记 $q_3=(3^{p-1}-1)/p\bmod p$。由 $a_0=3^h b,\ \binom M{h+1}/b=4m/M$ 及
$$
 B_*=\binom{p-3}{m-1}
 =\frac{mM}{2}\{1-p(H_M-3/2)\}\pmod{p^2},
$$
(CB.9) 零块的差，计入 $-p/d$ 后，除 $p$ 恰为
$$
 -3/4-H_m/2+Mh q_3.
$$
具体是先提出 $3^{-m}$，括号为 $(4mB_*/M)(3^d)^{-(h+1)}-M(3^d)^{-m}$，其常数差 $2m^2-M=p(p-3)/2$。括号已被 $p$ 整除，故外面 $3^{-m}\equiv1\bmod p$ 足够。一次块的差为 $M\{B_*S_h/b-S_0\}$。因 $B_*c'/b=m^2$ 于 $\mathbf F_p$、$c'=-2b$、$B_*=-1/8$，(CB.10) 给
$$
 T/p=-9/4-3H_m/4-H_h/4-3q_3/8-\frac1{8b^2}.
$$
而 $d/((p+1)W_0)=2\bmod p$。代 (CB.8)，用 $q_2=(2^{p-1}-1)/p\bmod p$ 及
$H_m=-2q_2,\ H_h=-3q_2$，终于得到
$$
\boxed{\displaystyle
 \kappa_0-b_0=3q_p(2)-\frac34 q_p(3)-\frac78
              -\frac{1}{4\binom{(p-3)/2}{(p-3)/4}^{\,2}}
              \quad\text{于 }\mathbf F_p .}               \tag{CB.11}
$$
两条调和同余亦可直接由 $\sum_{j=1}^{p-1}(-1)^{j-1}/j=2q_2$ 得到。这一和等于 $-H_m$，配对 $j,p-j$ 又等于 $2(H_m-H_h)$。全式只含两个固定有理底数的 Fermat 商及一个非零二项式的逆平方。其相消与否仍随 $p$ 而定。

**来源及范围。** R1195 的同一整块、R1467 的实际 Honda 源/靶、R1473 的未改 $\beta$ 读数与 R1563 的 old 槽；每步使用原整数/Teich 提升并在完整平均后除 $p$。root 已逐式核对最高矩、双类型权、两端及反向有理项、全部二项式进位与两个调和同余。实际 $F$、全部高 $\Gamma$、CM/source/twister 及原 $I/pI$ 仍须共同收缩。
