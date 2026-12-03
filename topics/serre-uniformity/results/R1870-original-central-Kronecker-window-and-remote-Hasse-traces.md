# R1870：原中央整窗的完整 Kronecker 公式、远端 Hasse 总和与无权返回抵消

2026-12-04，Astra-serre-c6b3cebf-20261204。

沿 R1862 的中央自对偶 Hilbert 整窗、R1806、R1813、R1836、R1852。仍取一个实际输入 $c=3,9,21,231$ 及它对应的全部原惰性、标记和同指标完幂假设。$q=p^2$，$1\le a\le (p-1)/2$，$I_a=(a+1)p-a,\ J_a=q-a(p-1)$。在 $h^2=C^4-3C^2+3$ 写 $DC=h$，$C=1/Y$，$E_0$ 二同源像为 $(x,y)=(C^2-1,Ch)$，$W=D^{p-2}x,\ DW=-B$，$B=\binom{(p-1)/2}{(p-2)/3}$。$\nabla_n$ 使用原 LT 平移。$\zeta,\sigma$ 是特征零 $E_0$ 的 Weierstrass 函数，$\zeta'=-x$。$O$ 是 $C=X^{-1}+O(X)$ 的无穷点，$O'$ 是另一无穷点；交换它们的二挠平移把 $(C,h)$ 变为 $(-C,-h)$。高低两边的 $\bar f$ 均为原积分读数。

## 1. 同一有限参数给完整中央窗

对 $E_0$ 的周期格 $\Lambda$，$C(z)=\sqrt{\wp(z)+1}$ 在其指数二子格上是椭圆函数，沿 $\Lambda$ 的符号为同一个非平凡二阶特征 $\chi$。取对应 $x=-1$ 的半周期 $T$，定义
$$
 K_\chi(z,t)=e^{-\zeta(T)z}\frac{\sigma(z+T+t)}{\sigma(z)\sigma(T+t)} .
$$
Weierstrass 半周期恒等式给 $K_\chi(z,0)^2=\wp(z)+1$，原点留数一锁定 $K_\chi(z,0)=C(z)$。沿周期 $\lambda$，该核在 $z$ 的乘子为 $\chi(\lambda)e^{\eta_\lambda t}$，其中 $\zeta(z+\lambda)-\zeta(z)=\eta_\lambda$。置
$$
 A_{a,j}(z)=j![t^j]\ e^{-t\zeta(z)}\frac{\partial_z^a K_\chi(z,t)}{a!},
 \qquad 0\le j\le a .
$$
乘子表明 $A_{a,j}$ 在四次曲线上为真椭圆函数，交换两无穷点的平移使之反号。$K_\chi(-z,-t)=-K_\chi(z,t)$ 由 $2T$ 的准周期直接得，故 $A_{a,j}(-z)=(-1)^{a+j+1}A_{a,j}(z)$。唯一可能的极在 $O,O'$，阶至多 $a+j+1$。由于 $K_\chi$ 在 $z=0$ 有唯一负槽 $1/z$，留数与 $t$ 无关，$A_{a,0}=D^aC/a!$，且
$$
 U_m=\sum_{k=0}^m\binom mk\zeta^k A_{a,m-k}
 =m![t^m]\frac{\partial_z^aK_\chi(z,t)}{a!}
$$
在 $O$ 对每个 $m>0$ 正则。这也在有理数域上唯一构造 $A_{a,j}$，由先前 $A_{a,k}$ 的 Laurent 极部逐次消去。具体地，奇且交换反号时用 $C^{2l+1}$，偶且交换反号时用 $h C^{2l}$。各首系数为 $1$ 或 $-1$，无常数歧义。另一点的主部由交换得到。

为同时处理远半，把指标改记 $A$，$1\le A\le p-1$。上面的 $A_{a,j},U_m$ 均可取下标 $a=A$。以原点 Laurent 截断 $Z_A=[\zeta]_{\le A}$ 代替 $\zeta$，递归仍给完全相同的 $A_{A,j}$。确在特征零，乘 $\sum U_mt^m/m!$ 以 $\exp(t(Z_A-\zeta))$。其常数槽 $U_0=D^AC/A!$ 的极阶仅 $A+1$，而 $Z_A-\zeta=O(z^{A+1})$；乘积各正 $t$ 槽仍正则，故同一主部唯一性给结论。这些条件可以先在 $z$ 内取所需的有限主部，再按原整 $X$ 约化。$A!$、$j!$ 均为单位，$Z_A$ 只除以 $1,\ldots,A<p$。$C,h,x$ 的所需 Laurent 系数亦 $p$ 整，因其固定阶极与整 LT 参数，递归所需局部窗口小于 $3p<q-2$（$A_{A,0}$ 的正槽亦可由 $C$ 的整平移直接读取）。上述单位首系数的消主部递归遂给全窗 $A_{A,j}$ 的 $p$ 整有理模型。以 $Z_A$ 取代 $\zeta$ 的正则条件也在 $\mathbf F_p$ 成立。

记 $G_j=\nabla_{p(A+1)-1-j}C$；由 $C\omega=\tfrac12d\log U_+$ 的 Cartier 固定性，$G_0=(D^AC/A!)^p$，且 $DG_j=-jG_{j-1}$。全域式为
$$
 \boxed{B^j G_j=\sum_{k=0}^{j}\binom jk W^k A_{A,j-k}^p,\qquad
       1\le A\le p-1,\quad 0\le j\le A.}                            \tag{1}
$$
在 $O$ 的完备 Laurent 域取真正 $\widehat Z=(W+BX)^{1/p}$，因导数为零、剩余域完美而存在。R1836 原点式及 $P_{\rm orig}=X+O(X^q)$ 给 $\widehat Z=\zeta_{<p}+O(X^p)$；原文按 $Y$ 截断再转到 $X$ 不改变次数 $<p$ 的值。所以 $\widehat Z-Z_A=O(X^{A+1})$。在 $\mathbf F_p[t]/(t^{j+1})$ 中再乘 $\exp(t(\widehat Z-Z_A))$，常数槽同样只有 $A+1$ 阶极，遂有 $\widehat U_m=\sum_{k=0}^m\binom mk\widehat Z^k A_{A,m-k}$ 对 $1\le m\le j$ 正则。将 $W=\widehat Z^p-BX$ 在 (1) 真正完整的右边精确代入，按 $(-BX)^\ell$ 收拢为 $\sum_{\ell=0}^j\binom j\ell(-BX)^\ell\widehat U_{j-\ell}^p$。唯一可能有极的是 $\ell=j$，其唯一负槽严格是 $B^j(-1)^{A+j}X^{-p(A+1)+j}$。因此全程不需把 $O(X^q)$ 余项单独乘某个可能高于 $q$ 的极项。

左边在 $n=p(A+1)-1-j,\ n+1<q$ 时也有唯一负槽 $B^j(-1)^n X^{-n-1}$，由特征零平移和 $z=X+O(X^q)$ 得。唯一边界 $A=p-1,j=0$ 由两次 Cartier 给 $G_0=(\nabla_{p-1}C)^p=C^q$，仍只留 $X^{-q}$。两无穷点反号，别处皆无极，差全纯且反号，证 (1)。

对实际 $\mathbf F_p$ 标记 $Q$，$C(Q)=b$，置 $V=W(Q)$。于是对 $A=a$ 或 $A=p-a$，写 $I_A=(A+1)p-A$，中央低高两槽都等于
$$
 -I_A B^A\bar f_{I_A}(c)
  =\sum_{k=0}^A\binom Ak V^k A_{A,A-k}(Q)
  =[t^A]\,e^{(V-\zeta(Q))t}\partial_z^A K_\chi(Q,t).              \tag{2}
$$
最右是中间有理多项式的特征零记法；实际约化的是其有理系数 $A_{a,j}(Q)$，不用把复超越值单独约化。$V$ 本身是 R1836 的同一真实有限多项式在标记的值。另一纵号独立地给相同 $\bar f_{I_a}$。参考 $b=1$ 用相同规则、$V=0$。$I_{p-a}=J_a$。两条强制远端零是 $A=p-1,p-2$ 的同一对角；$p$ 仍控制实际取系数阶数，式中单个参数 $V$ 的出现没有证明两个指定高阶系数不相容。

## 2. 远半的固定系数泛函和标记本身的贡献

当 $N=J_a$ 时 $N$ 奇且 $N<q$。函数 $\nabla_{N-1}C$ 只在两个无穷点有极，奇且随交换平移反号，故在换 $h$ 号时不变。它是 $C$ 的奇多项式，在 $O$ 的唯一负槽 $X^{-N}$ 决定它等于 $X(1/C)^{-N}$ 的多项式部分。$X(1/C)^{-q}=C^q+O(C^{-q})$，而 $X^{-N}=X^{-q}X^{a(p-1)}$。R1852 的真 $P=P_{\rm ss}=-D^{p-2}(H^{-2})$ 满足 $P=X+O(X^q)$，故对每个 $a\ge1$，$P^{a(p-1)}-X^{a(p-1)}$ 的阶严格大于 $q$。可在该多项式部分内代入 $P$，得到原远半精确取值
$$
 \boxed{-J_a\bar f_{J_a}(c)=[Y^q]\,\frac{P(Y)^{a(p-1)}}{1-bY}.}    \tag{3}
$$
这里右侧 $P$ 取真实有向盘；$P^{a(p-1)}$ 为 $C$ 线上有理函数 $R_a(C)$，因为换 $h$ 号使 $P$ 反号。其在 $C=\infty$ 为零，故没有多项式部分。它的极只在真正的 Hasse 支撑，所需有理下降在二分歧处至多降低极阶。

这里将几何极 $\alpha$ 取在 $\mathbf F_q$ 的理由如下。R1852 的 $x,y$ 来自完整六级尖曲线 $X(6)$ 的有理函数，$\eta^4$ 的六阶角色是 $\mathrm{PSL}_2(\mathbf Z)$ 的交换化，因子通过 $\mathrm{PSL}_2(\mathbf Z/6)\simeq S_3\times A_4$。由 $j=-1728x^3$ 得到 $X(6)\to E_0$ 的核为 $A_3\times V_4$，度十二。取尖为原点；属一的完整级曲线上该群固定拉回的正则微分，故为平移群（$p>37$，定原点自同构作用于切线忠实）。其核含全二挠，故此同源是某同源后再倍二。R1797 §1 的二除点公式遂使 $C^2=x+1$ 的所需有向平方根也在 $X(6)$ 的函数域内。上述模型与因子在 $\mathbf F_q$ 定义，$\mu_6\subset\mathbf F_q$。任一几何超奇椭圆曲线有 $\mathbf F_q$ 模型使该模型的 $q$ 次 Frobenius 为 $[-p]$，于是它的全六级结构在 $\mathbf F_q$ 有理，因 $-p\equiv1\bmod6$。可参阅 Baker–González-Jiménez–González–Poonen, [Lemma 3.21](https://math.mit.edu/~poonen/papers/finiteness.pdf)。所以所有所需几何 $C$ 像均在 $\mathbf F_q$，不限于实际 $\mathbf F_p$ 的 $b$。

在这些极上写全主部 $R_a(C)=\sum_{\alpha,j\ge1}r_{\alpha,j}(C-\alpha)^{-j}$。由于 $C^q=(C-\alpha)^q+\alpha^q$，$C^qR_a$ 的多项式部分为 $\sum_{\alpha,\,1\le j\le q}r_{\alpha,j}(C-\alpha)^{q-j}$。原标记 $b\in\mathbf F_p$ 本身在 Hasse 支撑；在 $b$ 求值得
$$
 -J_a\bar f_{J_a}(c)=
 r_{b,q}+\sum_{\alpha\ne b}\ \sum_{1\le j\le q}
                     r_{\alpha,j}(b-\alpha)^{1-j}.                 \tag{4}
$$
不存在的系数取零。这里对外点用了 $b-\alpha\in\mathbf F_q^\times$。对 $a=1$，一切极阶至多 $p(p-1)=q-p<q$，因而 $r_{b,q}=0$；标记自身的所有主部在这个原槽都不贡献。对 $a=2$，本标记只有 $r_{b,q}$ 可以贡献，外点仍需所有 $j\le q$ 的实际系数。中央窗的两个真实参考单位迫 (4) 在 $a=1,2$ 各为零。当前未证明四个实际 $b$ 各自的外点总和不相容，也未从单点的 Hasse 反元或一个复解析函数非恒零推出原 $J_p(b^2)$ 的全大素数排除。

## 3. 循环子群的无权平方和在原标记的完整抵消

取四次曲线上原整数 $C(Q)=c$ 的真实整标记，令 $Q_2$ 是 $C=0$ 的一个二挠点（两支在原本位均整）。经二同源，$Q_2$ 的像为 $T_2=(-1,0)$。对任一 $p$ 阶循环子群 $\mathscr H$，在特征零椭圆曲线上恒有
$$
 \left(\sum_{U\in\mathscr H} C(Q+U)\right)^2
   =\sum_{U\in\mathscr H}\big(C(Q+U)^2-C(Q_2+U)^2\big).             \tag{5}
$$
视 $Q$ 为变量。左边减去右端第一份和后，两类可能极是两无穷点的 $\mathscr H$ 平移。双极互消，简单极的系数是同一留数倍 $\sum_{0\ne U\in\mathscr H} C(U)$，在另一类平移则两因子各反号；奇性使这些和为零。差为常数，代 $Q=Q_2$ 时左边的和由 $Q_2=-Q_2$ 及奇性为零，定出所示常数。

置 $s=\varrho^{p-1}$，$s^{p+1}=p$。在真实 $X$ 盘写整系数
$$
 c_m=[X^{m(p-1)}] C(Q+T_X),\qquad
 d_m=[X^{m(p-1)}]\{C(Q+T_X)^2-C(Q_2+T_X)^2\}.
$$
$\mathbf F_p^\times$ 的 Teich 代表作用于 $X$ 为真线性，故 (5) 的左括号为 $pc+(p-1)\sum_{m\ge1}c_m s^m$，右边为 $pc^2+(p-1)\sum_{m\ge1}d_m s^m$。让这条线作全部 Cartan 共轭，$s$ 遍历其 $\mu_{p+1}$ 倍；在 $s^1$ 角色模 $p^2$ 得
$$
 (p-1)(d_1+p d_{p+2})=
 2pc(p-1)c_1+p(p-1)^2\sum_{i=1}^{p+1}c_i c_{p+2-i}
                                          \pmod {p^2}.              \tag{6}
$$
全部后续同角都多带 $p^2$。若用 R1862 的各中央必要条件，$2\le i\le p$ 的乘积为零模 $p$；外两项由 Cartier 一、二次给 $c_1\equiv c_{p+1}\equiv b$，恰抵消最前一项。因而 (6) 只迫 $d_{p+2}+d_1/p=0\bmod p$。

事实上这个最后整差在所有所述 $\mathbf F_p$ 标记自动成立。分开记 $l=(-p-(-p)^q)^{-1}$ 为 LT 对数 $z=\mathscr L(X)=X+lX^q+\cdots$ 的系数；到以下次数只用这一项，因为下一可能非线性次数至少 $2q-1$。$\nabla_{p-1}x\bmod p$ 是常数，因 $\mathcal C(x\omega)=B\omega$。任选它的整常数提升 $k_0$，定义 $K_p=(\nabla_{p-1}x-k_0)/p\bmod p$。这是只在 $E_0$ 的 $O$ 有极的真有理函数：取良约化整 Weierstrass 模型，$O$ 外的整平移系数在光滑仿射坐标环，模 $p$ 恒为所取常数，故可在该环除以 $p$。$\nabla_{p-1}x$ 的唯一特征零负槽由 $[T^{p-1}](z+T)^{-2}=p z^{-p-1}$ 给出，故 $K_p$ 的唯一剩余负槽是 $X^{-p-1}$。$K_p$ 及其差值均在 $\mathbf F_p$ 定义。

对 $\nabla_{q+p-2}x$ 必须先在特征零计算。其负部来自 $(z+\mathscr L(T))^{-2}$，恰为
$$
 (q+p-1)z^{-q-p}+p(p-1)l\,z^{-p-1}.
$$
再用 $z=\mathscr L(X)$，$X^{-p-1}$ 的合计数为
$l\{p(p-1)-(q+p-1)(q+p)\}=l p^2(1-2p-p^2)\equiv0\bmod p$。
于是剩余只留 $-X^{-q-p}$；别处无极，得
$$
           \nabla_{q+p-2}x=-K_p^p+\hbox{常数}\quad\bmod p .
$$
由 $C^2=x+1$，在原 $\mathbf F_p$ 标记 $Q$ 的二同源像与 $T_2$ 取差，$d_1/p$ 等于 $K_p$ 的差，$d_{p+2}$ 是其负 $p$ 次幂差，故精确抵消。此无权整和保留了真实 $s^{p+2}=ps$ 回返；它不能代替逐中央角色的二选一，也不给四个固定整数的排除。
