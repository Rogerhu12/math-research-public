# R1403　原 Fourier–Padé 两标记的越过特征阶列消去及全部分母重数的统一界

2026-11-29。**已证明。** 设 $p=6N+5>37,\ m=(p-1)/2$，$d$ 为 R1305 的原 Fourier 和 Dixon 共同零重数。沿用 R1401 的椭圆 $E_0:t^2=1-u^3$、两个标记 $P_\pm=(0,\pm1)$ 及同一既约 Padé 函数 $Y$。令 $q=1+3d$，对每一几何极点 $P$ 令 $j_P=-\operatorname{ord}_P Y$，记 $b_+=\max(b,0)$。则每个整数 $1\le\ell\le m$ 都满足
$$
 \boxed{\quad (\ell+1)\left(2(q-\ell)_+
                 +\sum_{P\ {\rm pole\ of}\ Y}(j_P-\ell)_+\right)
                 \le 2(m-\ell).\quad}                               \tag{1403.1}
$$
两个标记与全部真实极点在此同一不等式中同时计数。特别每一 $j_P$ 都满足 $\lfloor(j_P+3)^2/4\rfloor\le p+1$。若 $T$ 是原既约分母次数，$n=N-d$，则
$$
           6(n-T)+2\le \sqrt{4p+5}-3.                               \tag{1403.2}
$$
这给 $d=0$ 在内的第二端界；$d$ 本身仍受 R1401 的 $9(d+1)^2\le 2p+3$ 约束。

## 1. 实际两端和各极阶范围

写 $x=u^3,\ R=P_0(x)/Q(x)$ 为原既约对，$\deg P_0=n\ge T=\deg Q$，$P_0(0)Q(0)\ne0$。R1399.2 的 $Q^3 M R=x^{2N-d}E$ 中 $\deg E=2T-N$ 且 $E(0)\ne0$，这些次数事实适用于 $d=0$；故 $T\ge N/2$。在 $E_0$ 取
$$
 \tau=utG_N(u^3),\qquad Y=uR(u^3),\qquad D=d/(du/t).
$$
R1401.2–4 给 $D\tau=1$，$\tau$ 只在 $O$ 有一处 $p$ 阶极；在 $P_\pm$ 有
$$
  \operatorname{ord}_{P_\pm}(Y\mp\tau)=s=p-q,\qquad
  D_Y:=\sum_Pj_P=6n+2=2(m-q).                                      \tag{1403.3}
$$
原数据 $0\le d\le N$ 给 $q\le m-1$，故 $s>m$。在 $O$ 的真实极阶为 $2+6(n-T)\le 2+3N=m$。有限极来自 $Q$ 的非零根。每一根 $\xi\ne1$ 有六个提升，各极阶等于 $\operatorname{ord}_\xi Q$；若 $\xi=1$ 则有三个提升，每极阶为 $2\operatorname{ord}_1Q$，因为 $x=1-t^2$ 在这一纤维的分歧指数为二。所有有限极阶均至多 $2T\le2N<m$。于是全部 $j_P\le m$，对 $1\le\ell\le m$ 都有 $j_P+\ell\le 2m=p-1$。

## 2. 一处大极既证非零又给准确节省

按 R1401 取 $L=2\ell+1$ 个函数
$$
           1,\tau,\ldots,\tau^\ell,\qquad
                   Y,\tau Y,\ldots,\tau^{\ell-1}Y ,
$$
令 $W$ 是以 $D^0,\ldots,D^{L-1}$ 为行的普通 Wronskian。每一点可用局部 $D$-常数 $b$ 使 $z=\tau-b$ 成为均匀化参数：在 $O$ 先减唯一可能的负项（阶 $-p$，因 $d\tau$ 正则），再如同在其它点一样减去常项；$dz=du/t$ 无零点。逐块将 $\tau$ 换为 $z$ 是对角全一的 $D$-常数三角列变换。由 Leibniz 公式，同时给所有列乘 $g$ 会给 $W$ 乘 $g^L$。故无 $Y$ 极处 $W$ 无极，极阶 $j$ 处一般有 $\operatorname{ord}W\ge -Lj$，只需将所有列乘 $z^j$ 后取整。

若 $j\ge\ell$，两组函数相对 $z$ 的首阶依次为 $0,\ldots,\ell$ 和 $-j,\ldots,-j+\ell-1$。它们不同，且由 $j+\ell<p$ 在底域仍互异。$D=\partial_z$，首项行列式为各非零首系数之积乘这些整数的 Vandermonde，负整数同样由首一降阶乘多项式给该式。故此处 $W$ 非零，且
$$
 \operatorname{ord} W=\sum_{i=0}^{\ell}i
    +\sum_{i=0}^{\ell-1}(i-j)-L(L-1)/2=-\ell(j+\ell+1).
$$
比 $-Lj$ 提高 $(\ell+1)(j-\ell)$。对非零的同一个 $W$ 在各点分别应用，可将所有提高量相加：
$$
 \deg\operatorname{div}_\infty W\le
       L D_Y-(\ell+1)\sum_P(j_P-\ell)_+.                             \tag{1403.4}
$$
$\ell\le m$ 保证 $L\le p$，没有越过普通导数的第 $p$ 行。

## 3. 两标记越过 $p$ 的全部连续列

在每个标记 $\tau$ 即均匀化参数。按该点的符号从第二组减去或加上第一组的 $\tau^{i+1}$，得 $E_i=\tau^i(Y\mp\tau)$，首阶恰为 $s+i$，$0\le i<\ell$。若 $\ell\le q$，这些阶与 $0,\ldots,\ell$ 组成 $[0,p-1]$ 内两段互不相交整数，故 $W$ 在两点各自非零且零阶为 $\ell(s-\ell-1)$。

现取 $\ell>q$，先假定 $W$ 作为函数非零。对于 $q\le i<\ell$，首阶 $s+i=p+i-q\ge p$。令 $c_{ia}$ 为该点 $E_i$ 的 $\tau^{p+a}$ 次系数，用第一组列作
$$
           E_i\ \longmapsto\ E_i-\tau^p\sum_{a=0}^{\ell}c_{ia}\tau^a.
$$
$\tau^p$ 是局部导子常数，故这些操作在每一导数行上皆为同一列变换；系数在各自标记分别取，所得 Wronskian 仍等于原 $W$。每个新列的零阶至少 $p+\ell+1$。这 $\ell-q$ 列在剩余常数域上线性无关，否则 $W$ 恒零。在几何常数域上作一次首项高斯消元后，它们的零阶按升序至少
$$
        p+\ell+1,\ p+\ell+2,\ \ldots,\ p+\ell+(\ell-q).
$$
确实映到每一个幂次的首系数空间至多一维，可以逐个取余核；各列独立保证取得有限的下一首阶。该次消元仅乘行列式以非零常数。与消去前的 $p,p+1,\ldots,p+\ell-q-1$ 相比，总增加至少 $(\ell-q)(\ell+1)$。其它列的首阶没有降低。普通导数每次最多使局部阶降一，故即使余下的首阶在模 $p$ 时相碰，也得到对非零 $W$ 的下界公式（允许取等）：
$$
             \operatorname{ord}_{P_\pm} W\ge
             \ell(s-\ell-1)+(\ell-q)_+(\ell+1).                       \tag{1403.5}
$$
这里没有把未估价的高阶项当作首系数单位。

## 4. 合并及原分母的直接后果

若 $\ell\le q$，§3 的两端 Vandermonde 已保证 $W\ne0$。若 $\ell>q$ 且有 $j_P>\ell$，§2 的单处大极保证 $W\ne0$，所以仍可在两个标记同时使用 (1403.5)。余下情形 $\ell>q$ 且所有 $j_P\le\ell$，(1403.1) 的左边等于零，右边因 $\ell\le m$ 非负，这个分支不需要任何关于 $W$ 秩的假设。

在使用非零 $W$ 的分支，将 (1403.5) 的两份与 (1403.4) 比较。用 $s=2m+1-q,\ D_Y=2(m-q)$，由
$$
  (2\ell+1)D_Y-2\ell(s-\ell-1)-2(\ell-q)_+(\ell+1)
       =2(m-\ell)-2(\ell+1)(q-\ell)_+
$$
得 (1403.1)。按 §1 的实际分歧，和式也可全写成
$$
 (2+6(n-T)-\ell)_+
 +6\!\!\sum_{\substack{Q(\xi)=0\\\xi\ne1}}\!(\operatorname{ord}_\xi Q-\ell)_+
 +3(2\operatorname{ord}_1 Q-\ell)_+ ,
$$
中间按几何上的不同根取和。任取一极阶 $j$，对 $1\le\ell\le j$ 保留其一项，移项得 $(\ell+1)(j+2-\ell)\le2m+2=p+1$。取 $\ell=\lfloor(j+1)/2\rfloor$，左端为 $\lfloor(j+3)^2/4\rfloor$。奇偶平方模四给 $(j+3)^2\le4p+5$，用于 $O$ 得 (1403.2)。特别尚余 $d\ge2$ 的可能，单个或全部极阶的上界并未给出原指定第四读数的非零性。全文为纸面证明。

原来源为 R1399 §§1–2 与 R1401 §§1–3。
