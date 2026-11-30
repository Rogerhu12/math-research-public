# R1518　三原像的平方 Frobenius、混合单位调节子与同一三次代数的两个迹

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1361、R1363、R1435、R1437、R1474、R1508、R1514 的原四个同指标分支。$d=19,43,67,163$ 对应 $t=3,9,21,231$，$A=t^2-1$，$B_p(G_d)=Z^p>1$；$p\equiv11\bmod12$ 惰于 $\mathbf Q(\sqrt{-d})$ 且充分大，保留原各固定有限例外。写 $q=p^2,\ m=(p-1)/2,\ h=(p+1)/6,\ n=h-1,\ J=A^3$；$E_0:Y^2=X^3+1,\ \omega=dX/(2Y),\ \partial=\omega^{-1}d,\ \pi=\sqrt{-3}=1+2\zeta_3$。固定 R1437 实际 $p$ 位及 $P=(A,Y)$，约化后 $Y\in\mathbf F_p^\times$。原 $\pi Q_i=P,\ Q_i=Q+iT=(a_i,v_i),\ T=(0,1)$ 对应 $i\in\mathbf Z/3$；$\tau_P=\overline{\log_E([p+1]P)/p}\in\mathbf F_p$。记 $\ell(u)=\overline{\log(u)/p}$，用于相同未分歧二次完成化的单位，杀去 Teichmüller 部分。

令 $\mathcal A=\mathbf F_p[x]/(x^3+3Ax^2+4)$，$x^*=x^p,\ w=1-2/x$，$\mathrm{Tr}$ 是该三次有限 étale 代数至 $\mathbf F_p$ 的迹。它有一个线性及一个不可约二次因子（R1474 §1）；其元素由三个几何分量 $x=a_i$ 的值确定。$x,\ x-2,\ x+2A$ 都是单位：常数项为四，$x=2$ 给 $12(A+1)=12t^2$，$x=-2A$ 给 $4(J+1)=4Y^2$。只删固定例外。在 $\mathbf F_p$ 写
$$
 \Phi(s)=\sum_{j=1}^m s^j/j,\quad C=\partial^{p-1}X=-2\binom mn,\quad
 W=\partial^{p-2}X,\quad
 T_h(J')=\sum_{j=0}^n\binom mj (J')^{h-j}/(1-6j),\quad
 B_n(J')=\sum_{j=0}^n\binom m{n-j}(J')^j.
$$
$\Lambda$ 是 R1508 (HS.3) 的准确定常多项式，$2\Lambda(X^3)=D_p(X)$。以下只对 $\mathcal A$ 中的同一个 $x$ 和 $x^*$ 运算。定义
$$
\begin{split}
 \mathcal D={}&C\Phi(1+x)^p+3T_h(x^3)^p-T_h(J)
             -\Lambda(8)/6+2\Lambda(-1)/3\\
 &+2A(J+1)B_n(J)\left(\frac1{x+2A}+\frac1{x^*+2A}\right)
              -\frac{4(J+1)}{(x+2A)(x^*+2A)} .
\end{split}                                                          \tag{TR.1}
$$
**已证明。** 原完幂点在所有混合标量及椭圆第二位分支均满足
$$
       \mathrm{Tr}(w\mathcal D)=0,\qquad
       \mathrm{Tr}\!\left(w\Lambda(x^3)\mathcal D\right)=0 .          \tag{TR.2}
$$
第一式来自三个实际单位的乘积；第二式消费 R1437 已证的 (MT.1)。这里的新增是以指定余域三元组计算原调节子的实际标量倍，并在 $a=1,\tau_P=0$ 仍消去全部固定单位的 $p$ 对数。$a$ 一律指 R1435 (MJ.5) 的原混合标量，$a\ne0$ 已由该篇 §3 的单根高度证明。若 $a\ne1$，则 $(x+2A)\mathcal D$ 必属 $\mathbf F_p$ 常数子代数；若 $a\ne1$ 且 $\tau_P=0$ 则 $\mathcal D=0$。反之，不论 $a$ 为何，$\mathcal D=0$ 等价于该固定混合单位组在各 $p$ 位的所有首对数都为零，此时必有 $\tau_P=0$。这些为原点必要条件；未证明四个固定 $A$ 的统一排空。

## 1　两个交换同源在整个函数域的模平方比较

取原 $\Psi_\pi=\pi X,\ c_p=\Psi_p(2)=\pm2^{(q-1)/3}3^{(q-1)/4}$、$K_p=(\Psi_p/c_p-1)/p\bmod p$，以及 R1514 的整多项式 $\Xi=([-p]^*X-X^q)/p\bmod p$。由 R1474 §3 的同一特征零复合恒等
$$
        \Psi_p([\pi]U)(\pi X(U))^{q}
           =\pi X([p]U)\Psi_p(U)^3
$$
（由除子和原点首项同时定常数），固定两图相同的 $X([p]U)=X([-p]U)$。$\pi^{1-q}c_p^2=2^{2(q-1)/3}$，因 $q\equiv1\bmod24$。于是取 $\mathbf Z_p$ 整有理函数字段的 $p$ 赋值环先计算模 $p^2$，得
$$
    \boxed{\quad\frac{\Xi(X)}{X^q}
      =K_p([\pi]U)-3K_p(U)-\frac{\Lambda(8)}{2C}.\quad}              \tag{TR.3}
$$
常数来自 $2^{-2(q-1)/3}\equiv1-(2/3)p q_p(2)\bmod p^2$ 和 R1508 §3 的 $3\Lambda(8)=4Cq_p(2)$，$q_p(b)=(b^{p-1}-1)/p$。正规化的 $\Psi_p/c_p$ 在整函数域模 $p$ 为一，故只在单位上取逆。所得为特殊纤维上的全函数恒等，在下述固定 $X\ne0$ 的原点与三原像皆可评价。

例如置 $V=W(\bar P)$。特征零 $X(\pi U)=-(X^3+4)/(3X^2)$，由 $a_i^3+3Aa_i^2+4=0$ 的同源公式；因此 $J_\pi=-(J+4)^3/(27J^2)$。R1474 (MR.2) 给 $W(\pi\bar P)=\pi(V+2Y/(3A))$，因 $\pi^p=-\pi,\ A,Y\in\mathbf F_p$。由 R1363 (PL.1) 的 $C K_p=T_h(X^3)^p-W^{p+1}-Cq_p(3)/4$ 与 $Cq_p(3)=4(\Lambda(8)-\Lambda(-1))/3$，(TR.3) 在原点成为
$$
  C\,\Xi(A)/A=T_h(J_\pi)-3T_h(J)-4YV/A-4Y^2/(3A^2)
                      +\Lambda(8)/6-2\Lambda(-1)/3 .                  \tag{TR.4}
$$
该同源始终在 $E_0$ 上；没有将参数 $-1728J_\pi$ 判为另一固定模曲线的 CM 模量。

## 2　三原像上的反号、固定单位和椭圆第二位

为使 $\pi$、$i$ 和全部二次符号可同时核对，记 $H_3=\mathbf Q(A_d[2]),\ L=H_3K_0,\ K_0=\mathbf Q(\zeta_3)$，并沿 R1435 的 $E',S,B,f$。按 R1437 的精确编号
$$
 G_i=f(-S+(2+i)B)=\frac{r_i+1}{r_i-1},\qquad
 r_i=\frac{\pi t a_i}{a_i-2},\quad r_i^2=1+a_i,\qquad
 h_i=\frac{2v_i}{\pi a_i}.
$$
这里的 $r_i$ 是混合单位的三根，与原半点的三条二次根区分。第一个等式中 $r_i$ 的号已由原射影三挠与六标记札记 §3 非旋转情形定死。$G_i$ 为真全局单位，$\prod_iG_i=-1$。R1437 §3 的六个 $p$ 位由 $S_3=\operatorname{Gal}(L/K_0)$ 运输，$a_i,G_i$ 同时置换；单独的剩余 Frobenius 将 $a_i$ 送至 $a_{-i}$、$G_i$ 送至 $G_{-i}^{-1}$。原 $\Gamma^p=-\Gamma$ 一同运输后，(MT.1) 准确为 $\sum_i\Lambda(a_i^3)\ell(G_i)=0$。该证明已支付原全 $Z$、$2,3,d$ 各处和临界 Hilbert 相位；本篇直接使用这一已证互反式。

因为 $r_i,1\pm r_i,a_i$ 在所选充分大的 $p$ 位均为单位，用 R1515 §3 的有限二项式，也可逐项展开 $(1+r_i)^p+(1-r_i)^p$，得到
$$
   r_i\ell(G_i)=\Phi(1+a_i)^p-\ell(a_i).
$$
具体地，$u^p\equiv(\sigma u)(1-p\ell(u)^p)\bmod p^2$。两展开相加、$2\binom p{2j}/p\equiv-1/j$、以及 $\ell(1+r_i)+\ell(1-r_i)=\ell(-a_i)$ 即给上式。剩余根所在域是 $\mathbf F_{p^2}$，故逆 Frobenius 正是 $p$ 次幂；$G_i=-(1+r_i)/(1-r_i)$ 的负号是根单位。

三个 $[p+1]Q_i$ 真相等，$\log([p+1]Q_i)/p=\tau_P/\pi\bmod p$。在同一盘计算
$[-p]Q_i=Q_i-[p+1]Q_i$，$X([-p]Q_i)\equiv a_i-2p v_i\tau_P/\pi\bmod p^2$；另一方面由 $\Xi$ 正是 $a_i^q+p\Xi(a_i)$。未分歧二次的 $q$ 次幂到模 $p^2$ 是原单位的 Teichmüller 部分。因此
$$
       \ell(a_i)=\Xi(a_i)/a_i+h_i\tau_P,\qquad
       r_i\ell(G_i)=\Phi(1+a_i)^p-\Xi(a_i)/a_i-h_i\tau_P.              \tag{TR.5}
$$
现在用真混合等式 (MJ.6)。在 $C'=-S+(2+i)B$ 有 $\phi C'=T-Q_i$，$\phi^*\omega=2\omega'$；故沿该点 $D' a_i=-4v_i$，而 $d\log((r_i+1)/(r_i-1))=-d a_i/(a_i r_i)$。从而 $D'\log f(C')=4v_i/(a_i r_i)$。又 $\pi\phi S=P$，其微分 $2\pi$ 为单位，$\tau'=\tau_P/(2\pi)$。代入 (MJ.6) 得准确尺度
$$
       (a-1)r_i\ell(G_i)=h_i\tau_P,\qquad
       \Phi(1+a_i)^p-\Xi(a_i)/a_i=a\,r_i\ell(G_i).                    \tag{TR.6}
$$
等式没有约去 $a-1$ 或 $\tau_P$。这一步将 R1437 的真首单位带到了原 $\Xi$，涵盖其 (MT.2) 不能反除椭圆第二位的分支。

## 3　所有固定源在三次代数中求值

R1361 (DP.1) 给 $K_p(\bar P)=0$，故由 (TR.3)，在每一个 $i$ 有
$$
    -\Xi(a_i)/a_i=3K_p(\bar Q_i)+\Lambda(8)/(2C).
$$
R1474 (MR.1–2) 还给 $h_i=-2Y/(a_i+2A)$、$\pi W(\bar Q_i)=V-h_i^p$。于是
$$
 3C K_p(\bar Q_i)=3T_h(a_i^3)^p-(V-h_i)(V-h_i^p)-3Cq_p(3)/4 .
$$
在原 $\mathbf F_p$ 余点 $V=-AYB_n(J)$、$V^2=T_h(J)-Cq_p(3)/4$，不假 $V\ne0$。展开上式，$\ -h_i h_i^p=-4(J+1)/((a_i+2A)(a_i^p+2A))$；交项 $V(h_i+h_i^p)$ 是 (TR.1) 的 $B_n$ 项。其余常数为 $-T_h(J)-Cq_p(3)/2+\Lambda(8)/2=-T_h(J)-\Lambda(8)/6+2\Lambda(-1)/3$。这就逐分量证明
$$
        \mathcal D(a_i)=C\{\Phi(1+a_i)^p-\Xi(a_i)/a_i\}
                        =a C\,r_i\ell(G_i).                            \tag{TR.7}
$$
$wr_i=\pi t$，所以对 $G_i$ 的乘积式及 (MT.1) 分别用 (TR.7)，恰得 (TR.2)。后一式基于原六位互反；前一式仅对固定乘积求对数，未声称两迹在任一指定 $p$ 都独立。特别当 $\Lambda(x^3)$ 已为常数，两式成比例。

R1435 §2、R1436 §3 给 $G_i$ 在固定混合单位型的饱和格内生成有限指数子格。删其固定指数的素因子后，(TR.7) 证明 $\mathcal D=0$ 恰在整个这一单位型于每一个 $p$ 位的首对数全零时发生；一个选定位上三项同零已足，因各位同搬三个下标。任何一个 $h_i$ 非零，故 (TR.6) 又迫 $\tau_P=0$。设 $a\ne1$，则 (TR.6–7) 给准确的常数
$$
       (x+2A)\mathcal D=-\frac{2a C Y}{a-1}\tau_P\quad\text{于 }\mathcal A.
$$
在 $\tau_P\ne0$ 时 $a\ne1$，若以上常数写作 $d_0$，则 $d_0\ne0$ 且 $d_0+2CY\tau_P=-2CY\tau_P/(a-1)\ne0$；故原全局混合标量本身可在同一个剩余点读为 $a=d_0/(d_0+2CY\tau_P)$。$\tau_P$ 由 R1514 (XF.3) 的 $2Y\tau_P=D_1+2L_1-\Xi(A)$ 确定。若此元素非常数，必须 $a=1,\tau_P=0$ 且混合调节子非零；仍须满足两迹。若 $\tau_P=0$ 且 $a\ne1$，则 $\mathcal D$ 的三个分量都零。$\tau_P=0,a=1,\mathcal D=0$ 以及 R1515 三个半点逆范数系数全零的支均未被预先排除。这里不再将半点微分算子或未计算的局部 Frobenius 作为独立消失输入。全文未运行计算探针。

**root 核验。** 从两个特征零交换同源式直接解 $X([p]U)$，系数 $\pi^{1-q}c_p^2$ 及其逆的费马进位给 (TR.3) 的负号，(TR.4) 中 $\pi^p=-\pi$ 的三倍范数和两原 $\Lambda$ 常数逐项对齐。混合标记下 $D'a_i=-4v_i$、$d\log G_i=-da_i/(a_ir_i)$ 与 $\tau'=\tau_P/(2\pi)$ 给 (TR.6) 的准确因子，未以非零第二位为前提。回读 R1435 的 (MJ.5–6) 及其 $a\ne0$ 单根高度证明、R1436 的固定饱和指数；有限半对数展开只用原未分歧二次完成化。原 $K_p(P)=0$、$\pi W(Q_i)=V-h_i^p$ 与 $V^2$ 的代入逐分量给全部 (TR.1)，没有换根或用不同点的 $\Xi$。$wr_i=\pi t$ 精确把旧乘积和旧 (MT.1) 运成两个迹：不将同一六位互反重新记作新障碍。常数子代数及恢复 $a$ 的分式只在已明示分支使用，全部退化和调节子零仍保。全文纸证，未执行数学程序。
