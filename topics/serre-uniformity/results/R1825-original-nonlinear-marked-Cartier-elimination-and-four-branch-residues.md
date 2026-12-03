# R1825　原换标 Cartier 的非线性公式、第二位纯关系与四分歧点留数

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

2026-12-04，Astra-serre-c6b3cebf-20261204。使用 [R1817](R1817-original-square-Frobenius-Dwork-Cartier-remainder-and-arithmetic-digit.md) 与 [R1821](R1821-original-deep-angle-rational-residue-and-exact-Frobenius-precision.md) 已证公式。下述计算针对 $d=19,43,67,163$、对应 $c=3,9,21,231$ 的同指标 $B_p(G_d)=Z^p>1$。沿原 $p>37,\ p\equiv11\bmod12$、在原二次域惰性、原良素数及其余条件。$q=p^2,\ b=\bar c,\ a=c^2-1$。保留原实有向点、原参考 $c=1$、真实整数位 $t_b=(c-[b])/p\bmod p$ 及原角最后 $q(p+1)-1$ 槽。

记 $P_0=1-3Y^2+3Y^4,\ H=P_0^{-1/2}$ 取原点 $H(0)=1$ 的支，$\eta_b=d\log(1-bY)$，$w=1/b$。原 Lubin–Tate 参数 $X$ 是奇参数，$X=Y+O(Y^3)$，模 $p$ 有 $dX=H\,dY$。$S=\overline{(Y^q-\Phi(Y))/p}$，$\Phi=[-p]^*Y$ 为原同源，$P=H^q S$，$P'=H$。原 Dwork 单位对数 $A$ 为零常项偶级数，$X=P+X^q A^p$。记 $v_b=\eta_b/dX$。本篇的辅助形式 $\eta^\circ=dY/Y$ 只用作线上 Cartier 比较；Hilbert 全域关系的原参考仍是 $\eta_1=d\log(1-Y)$。

## 1　第三个位的全标记共同偶余项

置 $V_b=\mathcal C_Y(A\eta_b)/\eta_b,\ V^\circ=\mathcal C_Y(A\,dY/Y)/(dY/Y)$。在原点 $V^\circ=\sum_{n\ge0}([Y^{pn}]A)Y^n$，因而用 $Y$ 或 $X$ 展开均为偶级数且 $V^\circ(0)=0$。对所有 $b\ne0$ 及原参考 $1$ 有
\[
 V_b=V^\circ+E_b(Y)+O(Y^p),\qquad
 E_b(Y)=S(Y)^{-1}\sum_{k=1}^{p-1}w^k F_k(Y).                       \tag{1}
\]
式中每个 $F_k,\ k\ge1$ 是 $\mathbf F_p[Y]$ 上的真多项式，完全由原 $\Phi\bmod p^2$ 给出。具体取
\[
 J=S^{p-1}S'-Y^{p-1}(S')^p
      =\sum_{k=1}^{p-1} kY^{k-1}F_k(Y)^p .                         \tag{2}
\]
右方是按 $Y$ 的指数模 $p$ 的唯一分解；$p-1$ 余类的确为零。原点处 $E_b$ 正则。

证明沿前篇整 $\widetilde S=(Y^q-\Phi)/p$ 给
\[
 A=\Psi/S^p+O(Y^q),\quad
 \Psi=\overline{(\widetilde S(Y)^p-\widetilde S(Y^p))/p}
               \in\mathbf F_p[Y].
\]
直接微分得 $\Psi'=J$，整提升的第三位在这里导数为零。在 $\mathbf F_p[Y]$ 唯一写 $\Psi=\sum_{k=0}^{p-1}Y^kF_k^p$，即得 (2)。$\mathcal C_Y(Y^k\eta_b)=w^k\eta_b$ 对 $0\le k<p$ 成立：$(Y^k-w^k)dY/(Y-w)$ 是次数至多 $k-1<p-1$ 的多项式微分，且 $\mathcal C_Y(\eta_b)=\eta_b$。同样 $\mathcal C_Y(Y^kdY/Y)$ 在此窗只保 $k=0$。所以对 $\Psi/S^p$ 两种标记分别给 $S^{-1}\sum w^kF_k$ 和 $S^{-1}F_0$。原误差 $O(Y^q)$ 对 $\eta_b$ 正则单位，Cartier 后从微分次数 $p$ 开始；对 $dY/Y$ 则在再除 $dY/Y$ 后从 $Y^p$ 开始。两种误差均不影响 (1)，也得到所称 $E_b$ 原点正则。全部第三位在这个角窗仅以一个通用偶级数 $V^\circ$ 的形式出现。

## 2　真正的非线性函数域公式

(1) 还有一个逐形式的加强，不需截断等式。设 $L=\mathbf F_p(Y,H)$，$D=\partial_Y$。对每个 $b$ 有 $G_b\in L[V]$、$\deg_V G_b\le p-1$，系数在原点正则，满足
\[
                 X(V_b-V^\circ)=G_b(X^p A).                         \tag{3}
\]
在原指定标记上使用相同 $X,A,V^\circ$，只改变已知多项式 $G_b$。这个多项式完全由 $P$ 及 $b$ 决定。下面给各系数的实际计算。

对形式 Laurent 域 $\mathbf F_p((Y))$，记 $D_0^{[j]}=D^j/j!$，$0\le j<p$。在 $p$-基 $T=Y-w$ 上将 $a=\sum_{k=0}^{p-1}T^k a_k^p$。有
\[
 \left(\frac{\mathcal C(a\,dT/T)}{dT/T}\right)^p
   =a_0^p=\sum_{j=0}^{p-1}(-T)^j D_0^{[j]}a.
\]
取 $w=0$ 则为 $\eta^\circ$ 的投影。前式因每个 $T^k,\ k<p$ 乘上 $\sum_j(-1)^j\binom kj$ 而成立，无须在 $Y=w$ 延拓整个形式函数。原 $F=X/Y$ 的对数导数及 Dwork 定义给
\[
 D A=H/X-Y^{p-1}H^p/X^p .
\]
具体地 $DA=F'/F-Y^{p-1}(F'/F)^p$，且 $F'/F=H/X-1/Y$，两份 $1/Y$ 相消。

以 $U$ 作常数不定元，置
\[
 J_U=(P+U)^{p-1}H-Y^{p-1}H^p,\qquad
 Q_b(U)=\sum_{j=1}^{p-1}
 \frac{(-1)^j((Y-w)^j-Y^j)}{j!}\,D^{j-1}J_U.                       \tag{4}
\]
$D^{p-1}J_U=0$。确在 $L(U^{1/p})$ 中只对 $Y$ 微分，
$\mathcal C((P+U)^{p-1}d(P+U))=dP=H\,dY$，$\mathcal C(Y^{p-1}H^p\,dY)=H\,dY$。对 $p$-基 $Y$，$D^{p-1}$ 正取微分 Cartier 系数的负 $p$ 次幂；也可先扩完美常数域 $\mathbf F_p(U)^{\rm perf}$，等式按有理函数下降。微分 (4) 逐项望远镜相消；首边界含 $(Y-w)^0-Y^0=0$，末边界由刚证的 $D^{p-1}J_U=0$ 消失。于是 $DQ_b=0$，每个系数属于 $L^p$，因为 $L/\mathbf F_p(Y)$ 可分且 $Y$ 是 $p$-基。在原点 $P,H,w$ 正则，且 $Y$ 是参数，故所有系数及其唯一 $p$ 次根均在原点正则。将 $Q_b(U)=\sum c_k^p U^k$ 写定，取 $G_b(V)=\sum c_k V^k$。由 $X^pDA=J_{X-P}$，$\ (X-P)'=0$，两次投影相减正给
\[
        X^p(V_b-V^\circ)^p=Q_b(X-P)=G_b(X^pA)^p .
\]
这证 (3)。因 $X^p A=O(X^{p+2})$，$X(V_b-V^\circ)=G_b(0)+O(X^{p+2})$。这与 (1) 相容，并给真实形式函数所在的一个非线性扩张。$V^\circ$ 是一份整形式函数，(3) 不给它的所有角系数以有界多个数域常数表示。

## 3　原整数位与第三 Frobenius 位同时消去的一行

对原已付普通角 $2\le i<p$，在 $b$ 及参考值 $1$ 以同一 $X,S$ 置
\[
 K_i=\Delta_i\{L_{q+i-1}(b)+[X^{i-1}]E_b v_b\},\qquad
 \Delta_i M=M(b)-r_i(c)M(1),\quad r_i(c)=f_i(c)/f_i(1).             \tag{5}
\]
这里 $r_i$ 作原有理整取值后在 (5) 中约化。$L_{q+i-1}(b)=\operatorname{Res}_0(Y^{-q}S^{1-i}\eta_b)/(i-1)$。在 (5) 的低阶读取可用 $X=S+O(Y^{p+1})$，因 $H^q=1+O(Y^{2q})$，$X-P=X^q A^p$。故 $K_i$ 完全由 $\Phi\bmod p^2$、原 $b,r_i$ 给出。$T_i=[X^{i-1}]V_bv_b$，R1817 的真实普通角遂成为
\[
 O_i=t_b f'_i(b)+K_i+[X^{i-1}]V^\circ(v_b-r_i v_1)=0.             \tag{6}
\]
这一步保留了真实的 $t_b$。对已校准的原首角须用 $i=p$ 的 $L_{q+p-1}+T_p$ 扣 $T_1$，再以 $\Delta_1$，原附加系数为 $(1-\rho)t_b$。公式 (1) 的误差 $O(Y^p)$ 同时支付 $i=p$ 时所需的 $X^{p-1}$ 及 $T_1$ 的常数。由于 $r_1=b$，最高偶系数 $[X^{p-1}]V^\circ$ 乘 $\left.v_b-bv_1\right|_{0}=0$，但其它偶系数仍应保留。

在 $i=2,3,4$ 三个原角内，$V^\circ$ 仅可出现 $e_2=[X^2]V^\circ$。$z=Y+Y^3/2+O(Y^5)$ 及原 $X=z+O(z^q)$ 给
\[
 f_2(b)=-b^2/2,\quad f_3(b)=b/2-b^3/3,\quad
 f_4(b)=b^2/2-b^4/4 .
\]
所以 $r_3=3b-2b^3,\ r_4=2b^2-b^4$。$v_b=-b-b^2 X+O(X^2)$，$e_2$ 的两份系数分别是 $r_3-b=2b(1-b^2)$、$r_4-b^2=b^2(1-b^2)$。$O_2=0$ 给真实 $t_b=K_2/b$；$O_4-bO_3/2$ 消去 $e_2$，其中 $f'_4-b f'_3/2=b(3-2b^2)/4$。因此四个指定 $b$ 中，凡原同指标完幂出现必有
\[
 \boxed{\ K_4-\tfrac b2 K_3+\tfrac{3-2b^2}{4}K_2=0\ }.             \tag{7}
\]
(7) 只读真实平方 Frobenius 的模 $p^2$ 函数。另有 $O_2$ 的整数位条件以及其它原行，不能用任意提升或仅以 (7) 取代它们。

一般地设 $I\subset[2,J]$ 是 R1808 或 R1813 已付的普通原角集，并取 $J<p$。$V^\circ$ 在 (6) 只通过 $\lfloor(J-1)/2\rfloor$ 个偶系数 $e_{2m}$ 出现。已知矩阵可直接写为 $([X^{i-1-2m}](v_b-r_i v_1))_{i,m}$，负指数项读零。将真实 $t_b$ 另作一列 $f'_i(b)$，该矩阵在 $\mathbf F_p$ 的左核维数至少 $|I|-\lfloor(J-1)/2\rfloor-1$。其中每个左核向量都给 (5) 第二位上的纯必要关系。这是行向量的线性无关下界，不断言相应被检验的第二位函数在指定 $b$ 上非零或作为函数线性独立。尤其 $I=\{8,\ldots,J\}$ 取 R1813 的增长窗时，这个下界亦增长。本文未证 (7) 或同行列在任何一个指定 $b$ 上对全体充分大素数不相容。


## 4　去掉实际同源坐标，约成四个指定整数上的一个多项式值

式 (7) 所需的整系数可直接由固定代数级数 $H$ 给出。设 $h_m=[Y^m]H$，并在 $\mathbf F_p[Y]$ 中定义
\[
 U(Y)=\sum_{\substack{1\le n\le q+p-2\\n\ne q}}
                   \overline{h_{n-1}/n}\,Y^n.                       \tag{8}
\]
这里 $h_{n-1}/n$ 在所列 $n$ 一律 $p$ 整。确在 $n<q$，原 LT 对数的线性项为 $X$，更高项从 $X^q$ 开始，故 $[Y^n]X=[Y^n]z=h_{n-1}/n$ 为原整坐标的系数。LT 对数的缺项亦可在特征零逐次比较其对 $X^q-pX$ 的函数等式得出。模 $p$ 有 $X=S+O(Y^{q+p-1})$。在 $q<n\le q+p-2$，$n$ 单位且 $S'=H/H^q=H+O(Y^{2q})$，仍给 (8) 的系数。因此存在原确定的 $\lambda\in\mathbf F_p$ 使
\[
                          S=U+\lambda Y^q+O(Y^{q+p-1}).
\]
$n=q$ 的未除系数即使需要更高精度，也无需在 (7) 中计算。确对 $2\le i<p$ 的 $L_{q+i-1}$，以 $U$ 换为 $S$ 的差为 $-\lambda\operatorname{Res}_0 U^{-i}\eta_b$，因为二次变化从相对阶 $2(q-1)$ 开始。普通 $i<p$ 时后者为 $-\lambda i f_i(b)$，其原 $\Delta_i$ 严格消失。首角 $i=p$ 还可能读到 $\kappa=[Y^{q+p-1}](S-U)$。此时 $\operatorname{Res}_0 U^{-p}\eta_b=-b$，$\lambda Y^q$ 与 $\kappa Y^{q+p-1}$ 的总变差为 $b(\lambda+\kappa)$；更高项没有留数。原 $\Delta_1$ 以 $r_1=b$ 校准，故两项均严格消失。这里没有把未校准的首角末槽略去。

把 $S$ 换成 $U$ 后，以 $J_U^0=U^{p-1}U'-Y^{p-1}(U')^p$ 代 (2) 的 $J$ 计算 $F_k^U,\ k\ge1$。每个指数 $pk'+k-1$ 的系数除以 $k$ 即是 $[Y^{k'}]F_k^U$。该分解没有 $p-1$ 余类，因为 $\mathcal C(U^{p-1}dU)=dU=\mathcal C(Y^{p-1}(U')^p dY)$。两边的 $F_k(0)=F_k^U(0)=0$，因 $U=Y+O(Y^3),\ S=Y+O(Y^3)$ 使两个 $J$ 均无次数小于 $p-1$ 的项。求 $E_b$ 至次数 $i-1$ 只需 $F_k$ 到次数 $i$，即读 $J$ 的次数至 $pi+p-2$。在 $i\le p-1$ 时该界 $\le q-2$，故不受 $\lambda Y^q$ 或更高误差影响。令
\[
 E_B^U=\frac1U\sum_{k=1}^{p-1} B^{p-1-k}F_k^U
   \quad\in\mathbf F_p[B][[Y]],\qquad \eta_B=\frac{-B\,dY}{1-BY};
\]
在 $B=b\in\mathbf F_p^\times$ 此权重恰为 $w^k$。这里的 $1/U$ 在分子各项的 $Y$ 因子相消后取正则展开。

首角须读 $i=p$。此时 $J(S)-J(U)=(p-1)\lambda Y^{q+p-2}+O(Y^{q+p-1})$。确加项 $\lambda Y^q$ 微分为零，后继误差微分在 $Y^{q+p-2}$ 后乘 $U^{p-1}$ 不影响所读窗。故 $\sum_{k=1}^{p-1}w^k(F_k-F_k^U)=\lambda w^{p-1}Y^p+O(Y^{p+1})=\lambda Y^p+O(Y^{p+1})$。$E_b-E_b^U$ 到 $Y^{p-1}$ 只有 $\lambda Y^{p-1}$，其对 $T_p$ 的影响为 $-b\lambda$，亦在原 $\Delta_1$ 内消去。没有影响 $T_1$。此处 $V^\circ$ 仍用同一原函数。

现在给 (7) 的一个完全指定的多项式。固定形式变量 $B$，置
\[
 s=(3-2B^2)/4,\quad r_2=B^2,\quad r_3=3B-2B^3,\quad r_4=2B^2-B^4.
\]
在下式第二行用 $x=z$，$Y=Y(x)$ 取固定积分 $z=\int_0^Y H\,dY$ 的逆级数至所需的低阶，并写 $v_B=\eta_B/dx$。定义 $D_p(B)$ 为下式在 $\mathbf F_p[B]/(B^p-B)$ 的次数 $\le p-1$ 代表：
\[
\begin{split}
 &\operatorname{Res}_0 \frac{Y^{-q}}{U^3}
  \left\{(1/3-BU/4+sU^2)\eta_B
               -(r_4/3-Br_3U/4+s r_2 U^2)\eta_1\right\}\\
 &+[x^3]\left\{(1-Bx/2+s x^2) E_B^U v_B
                 -(r_4-Br_3x/2+s r_2 x^2)E_1^U v_1\right\}.       \tag{9}
\end{split}
\]
每一项都在原点计算；(9) 的前后两行分别按 (5) 配出 (7) 的 $L$ 与 $E$。特别只需 $H$ 的固定二项式系数。$h_{2m+1}=0$，且
\[
 h_{2m}=\sum_{j=0}^{\lfloor m/2\rfloor}
     \binom{-1/2}{m-j}\binom{m-j}{j}(-3)^{m-2j}3^j.
\]
因此 (9) 在所有 $p$ 均免算乘 $[-p]$ 的有理函数；$(8)$ 唯一用到的非常规除法是 $n<q$ 且 $p\mid n$ 时的单次整除 $p$，所需 $h_{n-1}$ 模 $p^2$ 足够。

$D_p$ 为偶多项式且 $D_p(0)=D_p(1)=D_p(-1)=0$。在非零标记处，$U$ 为奇，$J_U^0$ 为偶，故单项抽取得 $F_k^U(-Y)=(-1)^{k+1}F_k^U(Y)$，$E_{-b}^U(-Y)=E_b^U(Y)$。以 $\eta_{-b}(-Y)=\eta_b(Y)$ 及原校准的奇偶性逐行代入 (9)，即得偶性。原点值因 $\eta_0=0$ 及全部 $r_i(0)=0$ 消失；在 $1$ 直接由原参考，$-1$ 随偶性。唯一低次代表继承偶性。故有唯一 $J_p(T)\in\mathbf F_p[T]$ 满足
\[
 D_p(B)=B^2(B^2-1)J_p(B^2),\qquad \deg J_p\le (p-5)/2 .           \tag{10}
\]
原 $b^2(b^2-1)$ 是单位。四个原输入的 (7) 准确化为
\[
          J_p(9)=0,\quad J_p(81)=0,\quad
          J_p(441)=0,\quad J_p(53361)=0
\]
中与**该原输入**相应的一式，不要求同一个 $p$ 同时满足这四式。(9)–(10) 给可判定的原指定单值，未证其余因子或这些指定值在全体充分大 $p$ 非零。上述纯关系来自原三行消元，其内容是显式固定 $H$ 的取值以及省去第三位和原整数位的必要检验，并未把一条原先独立的全域约束另算一行。

## 附　一个保原点留数且消去其余活动根的固定分歧点公式

这一节使用前篇的真实第三位 $\Psi$，适用于完整 $L_{q+i-1}+T_i$，各 $i$ 不必先作三行消元。置
\[
 \Omega_{b,i}=\frac{Y^{-q}S^{1-i}}{i-1}\eta_b+
 S^{-i-1}\Pi_b\eta_b,\qquad \Pi_b=\sum_{k=0}^{p-1}w^k F_k
 \qquad (2\le i\le p).
\]
单独 $T_1$ 的微分是 $S^{-2}\Pi_b\eta_b$。$\deg S=2q-1,\ \deg\Psi\le3pq,\ \deg\Pi_b\le3q$。设
\[
                      \mathcal E=(S/Y)^2/P_0^q .
\]
在原点 $\mathcal E^q=1+O(Y^{2q})$，$\Omega_{b,i}$ 的极阶至多 $q+i-1<2q$，所以乘 $\mathcal E^q$ 保指定留数，对 $T_1$ 亦然。在任一非零非分歧 $S$ 根，重数 $m$ 时 $\mathcal E^q$ 零阶 $2qm$，足以消尽原两项极，连 $1-bY=0$ 的碰撞也同样消尽。在 $\infty$，$\mathcal E$ 零阶 $4$，两项原来即正则。故真原点留数等于 $P_0=0$ 四点及 $w$ 的留数的负和，所有活动根同时消失。$w$ 不是分歧点，由原实 $\bar h\ne0$（参考 $P_0(1)=1$）。若 $S(w)=0$ 则加权 $w$ 项为零；若 $S(w)\ne0$ 则它是
\[
 \mathcal E(w)^q\left(
        \frac{w^{-q}S(w)^{1-i}}{i-1}+S(w)^{-i-1}\Psi(w)^{1/p}
                  \right).
\]
$T_1$ 取相应第二项。该消去使用上述有固定极的明确权重，不是任意替换原同源或把未加权活动根的留数宣告相消。

还可把剩余四点系数写定。$2\le i\le p$ 时令
\[
 N=-b\left(S^{2q+1-i}/(i-1)+Y^q S^{2q-i-1}\Pi_b\right).
\]
对 $T_1$ 改取 $N=-bY^q S^{2q-2}\Pi_b$。加权微分为 $N\,dY/(P_0^{q^2}Y^{3q}(1-bY))$。令
\[
 A_N=Y^{q^2-3q}(1-bY)^{q^2-1}N,\qquad
 M_N(Y)=\sum_{v=0}^4 [Y^{(v+1)q^2-1}]A_N\,Y^v .
\]
次数界 $\deg N\le4q^2-2qi+i+1$ 对普通窗成立，对 $T_1$ 有 $\deg N\le4q^2-2q+2$；故 $\deg A_N<6q^2-1$。将公共分母提出 $q^2$ 次幂，施四次 Cartier 得
\[
            \mathcal C_Y^4(\mathcal E^q\Omega_{b,i})
                 =\frac{M_N(Y)\,dY}{YP_0(Y)(1-bY)} .
\]
这只是五个明确的抽系数，无全纯余项。原点留数为 $M_N(0)$。在每个分歧点 $r$，原加权留数则为 $M_N(r)/(rP_0'(r)(1-br))$：确 $r^2$ 在 $\mathbf F_{p^2}$，故 $r\in\mathbf F_{p^4}$，四次 Cartier 的逆 Frobenius 保其值。$w$ 也是有理点。该式中的分子次数 $\le4$ 约束的是 $Y$，五个抽取的系数位置仍至 $5q^2-1$；它没有把跨素数的数值归于固定次数证书。
