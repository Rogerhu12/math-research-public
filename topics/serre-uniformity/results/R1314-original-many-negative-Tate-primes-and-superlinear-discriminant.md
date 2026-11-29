# R1314：Gaussian 理想基的射影斜率给出多个实际负一分母及 D≫p log p

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数，$p\equiv1\bmod3$。沿用 [R1312](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 的有符号二挠判别式域 $k$、$D=|\operatorname{disc}(k)|$、正规化子商域 $K$ 和 $M=k(i)$。假设 $K\not\subset M$。则对包括非整 $j(E)$ 在内的全部原曲线，有绝对有效的下界
$$
                              D\gg p\log p.                         \tag{MP.1}
$$
更确切地，若 $D<2^{-22}p^2$，定义
$$
\mathcal P=\{\ell<p^2/4:\ \ell\mid\operatorname{den}(j(E)),\
                       \ell\equiv1\bmod4,\ \ell\equiv-1\bmod p\}.
$$
则对互异的**有理**素数及既约分母有
$$
    |\mathcal P|\gg p^2/D,\qquad
    \log\operatorname{den}(j(E))\gg p^3\log p/D.                  \tag{MP.2}
$$
因此原曲线的负一分母个数若有固定上界，就有 $D\gg p^2$（常数可依此上界）。此处各素数同时为同一条曲线的分母。下文各绝对常数均不依赖两个二次域、曲线及 $p$。

## 1. 统一的理想与二进条件

写 $\psi$ 为 $K/\mathbf Q$ 在 $G_M$ 的非平凡二次限制。R1312 §§1–3 已证 $\psi$ 在每个奇素位未分歧。若 $\psi$ 在所有二进完整分解群上平凡，取一个 $\psi(I)=-1$ 的整理想 $I$，其中 $\psi$ 是普通类群上的实际特征。对每个非零 $\gamma\in I$，整理想
$$
                             J_\gamma=(\gamma)I^{-1}
$$
的符号为负，且至少有一个奇素因子 $\mathfrak l$ 满足 $\psi(\mathrm{Fr}_{\mathfrak l})=-1$。这里 $I$ 无须与所选 $\mathfrak l$ 互素；定义使用完整理想商。

若有非平凡的二进局部特征，则取 $I=\mathcal O_M$。R1312 §2 已构造一个整数 $\gamma_0$，使每个 $\gamma\in\gamma_0+16\mathcal O_M$ 的二进局部乘法符号之积为负。这包括某个二进局部特征仅在一致化元上取负的情形。全局互反律给每个此类非零 $\gamma$ 的 $J_\gamma=(\gamma)$ 至少一个同样的负号奇素因子。本篇并不要求 $\psi$ 有普通类群解释于后一种情形。

R1312 §§3–4 的局部证明适用于**每个**负号奇素位：其剩余域为 $\mathbf F_\ell$，$\ell\equiv1\bmod4$，$\ell\ne p$；若 $\ell<p^2/4$，它必是同一 $j(E)$ 的负一分母，故 $\ell\ge2p-1$。下文让许多不同的 $J_\gamma$ 都有范数严格小于 $p^2/4$。

## 2. 二个相容复嵌入下的整理想基

令 $A=\mathbf Z[i]$。选 $M$ 的两个延拓同一个 $i\mapsto i$ 的复嵌入，写 $\sigma_j(x)=x_j$。这两者各代表一对共轭嵌入，$\sigma(I)\subset\mathbf C^2$ 是实四维格，余体积为
$$
                   V=2^{-2}\sqrt{|\Delta_M|}\,NI\le D\,NI.
$$
$A$ 是主理想整环，$I$ 作为无挠 $A$ 模自由秩二。任一 $A$ 基的二阶复行列式绝对值均为 $\delta=\sqrt V$，因为复矩阵的实化行列式是复行列式的绝对值平方，而 $A^2$ 的余体积为一。

两张半径 $2V^{1/4}$ 的圆盘之积的实四维体积为 $16\pi^2 V>16V$。Minkowski 凸体定理给非零 $\beta\in I$，有 $|\beta_1\beta_2|\le4\delta$。在任一 $A$ 基上除去 $\beta$ 两坐标的 Gaussian 公因子，仍有同一上界，且新 $\beta$ 可补为 $I$ 的 $A$ 基 $\alpha,\beta$。向 $\alpha$ 减去 $\beta$ 的某个 Gaussian 整数倍，使 $|\alpha_1|\le|\beta_1|$。行列式保持不变，因此
$$
               |\beta_1\alpha_2|\le\delta+|\alpha_1\beta_2|\le5\delta .
$$
对 $u,v\in A$，$|u|,|v|\le R$，置 $\gamma=u\alpha+v\beta$，则
$$
 |\gamma_1|\le2R|\beta_1|,\qquad
 |\beta_1\gamma_2|\le9R\delta,\qquad
 NJ_\gamma=\frac{|\gamma_1\gamma_2|^2}{NI}\le324 R^4D .           \tag{MP.3}
$$
在二进非平凡的情形，把 $\gamma_0=u_0\alpha+v_0\beta$ 展开，则只须 $u\equiv u_0,\ v\equiv v_0\bmod16A$。二进全平凡时可任选一对固定同余类。这里是同一 $A$ 基上的固定模数，与 $I$ 的范数和基变换无关。

## 3. 固定同余类中不同的射影斜率

有绝对常数 $c_0>0,\ R_0\ge 1$：对任意一对模 $16A$ 的同余类，半径 $R\ge R_0$ 的 $|u|,|v|\le R$ 中至少有 $c_0R^4$ 个不同的 $[u:v]\in\mathbf P^1(\mathbf Q(i))$。证明如下。用内接方格，每个同余类有至少 $cR^2$ 个非零 Gaussian 整数，$c>0$ 绝对，增大 $R_0$ 即统一全部余类。因此满足条件且 $u,v\ne0$ 的对有至少 $c^2R^4$ 个。对 $H<|h|\le R$ 的非零 Gaussian 整数 $h$，两坐标同时被 $h$ 整除的非零对至多 $C_1(R/|h|)^4$ 个，这里仅用半径 $R/|h|\ge1$ 的格点上界。按 $H 2^m<|h|\le H 2^{m+1}$ 求和，其总数至多 $C_2 R^4/H^2$。选一个绝对 $H$ 使这个数小于 $c^2R^4/2$。

留下的每对坐标，其 Gaussian 最大公因子的绝对值至多 $H$。同一射影点的这些表示都为一组固定原始坐标的 Gaussian 整数倍，倍数绝对值至多 $H$，故至多 $O((H+1)^2)$ 个。相除即得引理。特别它允许同余类本身强制两个坐标被 $1+i$ 整除。所有格点估计只涉及固定方格与二进等比级数，常数有效。

## 4. 不同斜率的负符号素位不能重合

取
$$
                  R^4=2^{-12}\min(p,p^2/D).                       \tag{MP.4}
$$
则 (MP.3) 给 $NJ_\gamma<p^2/4$，并有 $4R^4<2p-1$。先设 $R\ge R_0$。对 §3 每个不同斜率选一个满足原同余类的代表，再选一个 $\psi$ 取负的奇素位 $\mathfrak l\mid J_\gamma$。设两个不同斜率给出同一 $\mathfrak l$。则 $u\alpha+v\beta$ 和 $u'\alpha+v'\beta$ 均属 $\mathfrak l I$。取两条的线性组合，$e\alpha,e\beta$ 都属 $\mathfrak l I$，其中 $e=uv'-u'v\in A$ 非零。$\alpha,\beta$ 生成 $I$，故 $eI\subset\mathfrak l I$；$I$ 可逆给 $e\in\mathfrak l$。于是 $\ell\mid N_{\mathbf Q(i)/\mathbf Q}e=|e|^2$，但
$$
                     0<|e|^2\le4 R^4<2p-1\le\ell .
$$
矛盾。每个有理素数在四次域 $M$ 上方至多有四个素位，故
$$
                  |\mathcal P|\ge(c_0/4)R^4\gg\min(p,p^2/D).
$$
R1312 给 $D\ge(2p-1)/2^{20}\ge p/2^{20}$，所以 $p\ge2^{-20}(p^2/D)$，从而上式的最小值至少为 $2^{-20}p^2/D$。

现处理 (MP.4) 的 $R<R_0$。令 $B_0=2^{12}R_0^4$，则 $p<B_0$ 或 $p^2/D<B_0$。前一种情形由 $D\ge p/2^{20}$ 也有 $p^2/D<2^{20}B_0$。在本文 (MP.2) 的范围 $D<2^{-22}p^2$ 内，R1312 的原有一个负号奇素位满足 $\ell\le2^{20}D<p^2/4$，必给 $\mathcal P$ 中一个素数。调小绝对下界常数，就同时覆盖 $R<R_0$。这证明 (MP.2) 的计数式，包括临界过渡范围。

[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md) 的实际 Tate 参数条件给 $p\mid v_\ell(\operatorname{den}(j))$；也可由 $p$ 不整除正规化子阶，故 Tate 幺幂惯性平凡直接得到。$\mathcal P$ 的每一项至少贡献 $p\log(2p-1)$，即得 (MP.2) 的第二式。

## 5. 所有 j 的有效判别式界

令 $X=p^2/4$。Montgomery–Vaughan 的 Brun–Titchmarsh 定理取区间起点 $1$、长度 $X$、模 $p$、正的既约剩余类 $p-1$。因 $X>p$，它给
$$
          |\mathcal P|\le\pi(X+1;p,p-1)
                 <\frac{2X}{(p-1)\log(X/p)}\ll\frac p{\log p}.
$$
见 [Montgomery–Vaughan, The large sieve, Mathematika 20 (1973), Theorem 2, (1.10)，印刷第121页](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)。在 $D<2^{-22}p^2$ 时比较 (MP.2) 即得 $D\gg p\log p$；其余 $D\ge2^{-22}p^2$ 时直接得到同一界。由 R1312 §4，$K=\mathbf Q(i)$ 时 R40 已经对全部 $j$ 给独立的更强二次界。因此 (MP.1) 也可在同样的实虚域划分中补入这一商域。

对于 $D$ 与 $p$ 同时增长，这些有效下界仍允许异常曲线存在。若 $K\subset M$ 且不是上述 Gaussian 商域，$\psi$ 为平凡，在 §1 无负符号理想。本文未运行数学程序。
