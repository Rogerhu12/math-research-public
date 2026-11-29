# R1317：同一 Gaussian 理想直线的四次范数、负一分母及全 j 的 D≫p²/(log p)⁴

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数且 $p\equiv1\bmod3$。令 $k$ 为有符号二挠判别式域，$D=|\operatorname{disc}(k)|$，$K$ 为非分裂 Cartan 正规化子的二次商域。若 $K\not\subset M=k(i)$，则
$$
                            D\gg\frac{p^2}{(\log p)^4}.               \tag{NP.1}
$$
常数绝对有效，允许 $k,K$ 与 $p$ 同时变化，适用于任意 $j(E)$。结合 [R1312 §4](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 的 Gaussian 商域补支，(NP.1) 覆盖所有虚 $k\ne K$ ，并覆盖所有实 $k=\mathbf Q(\sqrt s)$、$s>0$ 且 $K\ne\mathbf Q(\sqrt{-s})$ 的情形。整 $j$ 的二次界及实际多个低分母的独立计数仍见 R1312、[R1314](R1314-original-many-negative-Tate-primes-and-superlinear-discriminant.md)。

## 1. 保留给定二进模式的本原四次范数直线

用 R1314 §§1–2 中同一个非零整理想 $I$。若局部二进限制全平凡，$I$ 在实际普通类群二次特征下取负；否则 $I=\mathcal O_M$ 并在固定余类 $\gamma_0+16I$ 中取 $\gamma$，其二进符号积为负。前一情形也可指定任一整个模 $16I$ 余类。对该余类中每个非零 $\gamma$，$J_\gamma=(\gamma)I^{-1}$ 为整理想，且有一个取负符号的奇素因子；其下面的 $\ell$ 满足 R1312 的全部原局部结论。

令 $A=\mathbf Z[i]$，固定 $I$ 的 R1314 整 $A$ 基 $\alpha,\beta$，使用同一对相容复嵌入。R1314 (MP.3) 给
$$
                N((a\alpha+b\beta)I^{-1})\le324D\max(|a|,|b|)^4.     \tag{NP.2}
$$
从 $h=0,1,2,3,4$ 中取一个，使 $\beta'=\beta+h\alpha$ 对 $p$ 上每个素位 $\mathfrak p$ 均不落入 $\mathfrak p I$。确切地，$I/\mathfrak p I$ 在当地为一维，$\alpha,\beta$ 不同时为零（它们生成 $I$）；对每个 $\mathfrak p$ 至多禁一个候选，因为 $p>37$。四次域至多四处。于是 $\alpha,\beta'$ 仍为 $A$ 基，而 $p\nmid N((16\beta')I^{-1})$。

在新基中按指定模 $16I$ 同余取 $\xi=u\alpha+v\beta'$，其中 $u,v$ 为绝对有界的 Gaussian 整数，且 $u\ne0$；零余类也可用 $16$。设 $\eta=16\beta'$。因 $\alpha/\beta'\notin\mathbf Q(i)$，$\xi/\eta\notin\mathbf Q(i)$。还可用 $v+16ni$ 替代 $v$，$n=0,1,2$。$M$ 的另两个二次子域都不含 $i$，每个最多含这三个 $\xi/\eta+ni$ 中的一个。择其余者，保持所有同余及系数的绝对上界，并得到 $\mathbf Q(\xi/\eta)=M$。这是实际双二次域的三个真二次子域的完整检查。

置
$$
                  F(t)=N_{M/\mathbf Q}(\xi+t\eta)/NI .
$$
它属于 $\mathbf Z[t]$：在 $\mathcal O_M$ 与 $I$ 的同向整基中，乘 $\xi+t\eta$ 的映射 $\mathcal O_M\to I$ 的矩阵条目为整系数一次多项式；行列式等于该绝对域范数除以 $NI$，因 $[\mathcal O_M:I]=NI$。$F$ 是 $\xi/\eta$ 的四个不同共轭的平移乘积乘以非零常数；因此在 $\mathbf Q[t]$ 不可约，首项系数 $F_4=N(\eta)/NI$ 为 $p$ 单位。对每个整数 $t$ 有 $F(t)>0$。(NP.2) 及固定的基变换给绝对有效常数 $C_1$，
$$
                       F(t)\le C_1D(1+|t|)^4 .
$$
在 $0,\ldots,4$ 插值亦给 $F$ 的每个系数 $\ll D$。

## 2. 真实余因子的精确插值

取充分小的绝对常数 $\delta>0$，令 $T=\lfloor\delta(p^2/D)^{1/4}\rfloor$。若 $T<5$，已有 $D>(\delta/5)^4p^2$。以下设 $T\ge5$；此时 $D(1+T)^4\le (6\delta/5)^4 p^2$。选小 $\delta$，使所有 $t=0,\ldots,T$ 的 $F(t)<p^2/4$。每个 $\xi+t\eta$ 都在原模 $16I$ 余类内。其负号奇素因子由 R1312 给出真正的分母素数 $\ell_t\equiv-1\bmod p$、$\ell_t\ge2p-1$、$\ell_t\equiv1\bmod4$。因 $F(t)<p^2/4<(2p-1)^2$，这个负号素因子唯一，范数恰为 $\ell_t$，其在理想中的赋值为一；其他素因子也不能位于同一 $\ell_t$ 上。故
$$
 h_t=F(t)/\ell_t\in\mathbf Z_{>0},\qquad h_t\equiv-F(t)\pmod p,\qquad
              h_t\ll D(1+t)^4/p.                                    \tag{NP.3}
$$

用 $h_0,\ldots,h_4$ 插值唯一的次数至多四的 $H(t)\in\mathbf Q[t]$。连续五个整数的 Lagrange 分母均整除 $24$，故 $P=24H\in\mathbf Z[t]$，其各系数 $\ll D/p$。令 $Q=24F\in\mathbf Z[t]$。由这五个值，$P\equiv-Q\bmod p$ 作为多项式；特别 $P$ 的四次首系数模 $p$ 非零。对全部 $0\le t\le T$，$P(t)-24h_t\equiv0\bmod p$，而其绝对值由固定插值界和 (NP.3) 至多 $C_2D(1+T)^4/p$。再把固定的 $\delta$ 取小，使此界严格小于 $p$。于是
$$
                  P(t)=24h_t>0,\qquad Q(t)=\ell_t P(t)
                          \quad(0\le t\le T).                       \tag{NP.4}
$$

$P$ 不能为 $Q$ 的有理常数倍。否则 (NP.4) 的所有 $\ell_t$ 为同一有理素数。仅取 $0\le t\le4$；五个实际方向为 $[u:v+16t]$，两方向的 Gaussian 行列式为 $16u(t'-t)\ne0$。若选得同一个负号素位，则如 R1314 §4，把两线性组合放入 $\mathfrak l I$，利用 $I$ 可逆得 $\mathfrak l\mid 16u(t'-t)$。相应有理素数必整除 $|16u(t'-t)|^2$。此数有固定绝对上界，而 $\ell_t\ge2p-1$；对超过固定常数的 $p$ 不可。五个方向遂需同一有理素数上方五个不同素位，与 $[M:\mathbf Q]=4$ 矛盾。有限的小 $p$ 在 §4 一并计入。因 $F$ 不可约，$P,Q$ 在 $\mathbf Q[t]$ 互素。

## 3. 统一的区间最小公倍数界

设 $G\in\mathbf Z[t]$ 为本原的非常数多项式，次数 $b\ge1$。若 $G(0),\ldots,G(T)$ 都非零且均整除同一非零整数 $S$，则
$$
                          T\ll_b\log(2|S|).                          \tag{NP.5}
$$
给出对变化的 $G$ 一致的证明。向 $[0,T]$ 中插入至多 $b$ 个点：各个复根的实部向区间端点截断。最大相邻空段长度至少 $T/(b+1)$。取其中央一半；距任一实际根的实部至少空段长的四分之一，区间之外的根同样满足。$T$ 超过仅依 $b$ 的常数时，可在这个中央区间取连续 $n=\lfloor T/(16(b+1))\rfloor$ 个整数的子集 $J$。$n\gg_b T$ 且对所有 $t\in J$ 和每个复根 $\rho$ 有 $|t-\rho|\ge2n$。原首项系数绝对值至少一，因此
$$
                            \prod_{t\in J}|G(t)|\ge(2n)^{bn}.
$$

任取有理素数 $q$，在 $\overline{\mathbf Q}_q$ 中将 $G=a\prod_{\rho}(t-\rho)$ 分解，赋值规范 $v(q)=1$，根按重数计。本原性与 Gauss 范数乘性给
$$
                     v(a)+\sum_{v(\rho)<0}v(\rho)=0.
$$
Gauss 范数乘性也直接来自将各因子缩放至最大系数为单位后模极大理想，两非零多项式的积非零。对整数 $t$，每个负赋值根均贡献恰 $v(\rho)$，所以 $v(G(t))$ 为所有整根项 $v(t-\rho)\ge0$ 的和。对每一个整根单独选 $t_*\in J$ 最大化该项。对其余 $t$，超距离给 $v(t-\rho)\le v(t-t_*)$，也包括最大值并列时。因 $J$ 是连续 $n$ 个整数，后者的总和至多 $v((n-1)!)$：本来的乘积是 $a_*! (n-1-a_*)!$，其中 $a_*$ 是 $t_*$ 的索引。最大项则至多 $v(G(t_*))\le v(S)$。故
$$
        \sum_{t\in J}v(G(t))\le b\big(v((n-1)!)+v(S)\big).
$$
此论证允许重根和分歧根域的分数赋值。对全部 $q$ 合并，$\prod_{t\in J}|G(t)|\le((n-1)!)^b |S|^b$。比较无穷位界及 $(n-1)!\le n^n$ 即得 $2^n\le|S|$；有界的小 $T$ 由 $\log(2|S|)\ge\log2$ 吸收。这证明 (NP.5)。

## 4. 结果式与判别式

令 $S=\operatorname{Res}(P,Q)$。§2 给 $S\in\mathbf Z\setminus\{0\}$。Sylvester 矩阵的伴随矩阵给整系数 Bézout 恒等式 $AP+BQ=S$，其号的选择无关。对每个 $0\le t\le T$，(NP.4) 因而给 $P(t)\mid S$。将 $P$ 除以其整数内容得到本原的四次多项式 $G$，其这些非零值也整除 $S$。$P,Q$ 各为四次，系数分别 $\ll D/p,\ll D$，在 $T\ge5$ 分支 $D\ll p^2$。故例如从八阶 Sylvester 行列式即得 $|S|\ll p^{16}$，常数绝对有效。(NP.5) 现在给 $T\ll\log(2p)$，再由 $T+1>\delta(p^2/D)^{1/4}$ 得 (NP.1)。曾单列的有限小 $p$，由 $D\ge1$ 调小一个有效绝对常数即可。证明只用同一原曲线上的负一分母及其整数余因子，无需给变化的商域或变化的素数作独立性假设。

当 $K\subset M$，原限制特征平凡，除 R1312 已处理的 $K=\mathbf Q(i)$ 外，此直线不能提供负符号。即使满足 (NP.1)，随 $p$ 增长的二挠域也仍需新的全局输入。本文未运行数学程序。
