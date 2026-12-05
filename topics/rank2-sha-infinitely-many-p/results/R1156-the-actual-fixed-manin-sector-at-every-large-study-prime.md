# R1156 — 每个充分大研究素数上的同一段真实 Manin 路径

**已证明，中间结果。** 取已登记的 $q_*=60539,\ p_*=30269$ 原完整双坐标证书。存在显式固定 $B=q_*-1$ 与 $L$，使每个充分大的研究素数 $p$ 在级数 $q\equiv q_*\bmod L,\ q\equiv1+p\bmod p^2$ 内，按相对密度至少 $1-4/p$，两个原 $C_q$ 坐标的同一段实际 Manin 路径都模 $p$ 非零。前段包含 $ut\le B$ 的所有链，每条边和两个旧字符都取自原共同分母 $Aq$ 的模符号。在单一固定级数 $q_*\bmod L$ 上，该前段两个坐标的平均对数阶分别无界。整个 $C_q$ 还有 $ut>B$ 的真实余项。前段非零没有排除余项相消。

## 1. 原求和与固定整模符号

沿用[原完整类 R1](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md)，$A=137\cdot219$，$\eta_i$ 为 $137,-219$ 的原二次字符，视作 $(\mathbb Z/A)^\times$ 上的函数。取[已发表种子证书，§§1–4](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-85a4227b-20261205/results/R1-exact-large-study-prime-original-cycles.md)的同一个整 Manin 泛函 $f$。该文 §2 写出在 $\mathbb P^1(\mathbb Z/32)$ 上的符号表及二、三项关系，§3 表列 $p_*,q_*$、生成元 2、两原始导子 $137q_*,219q_*$ 的模 $p_*$ 读数 $4249,24329$，§4 给出完整 C++17 整数验证器。§§1、3 还核定到共同导子 $Aq_*$ 的额外 Euler 增广在 $p_*$ 是单位。因此两个共同导子分量在 $f$ 上的读数都非零。本稿直接使用已有证书，未作新的数值计算。

对 $p>3$、$p\mid(q-1)/2$，取满射 $\lambda_q:\mathbb F_q^\times\to\mathbb F_p$，其中 $q$ 是不整除 $2A$ 的素数、$q\equiv3\bmod4$。写 $C_{q,i}$ 表示原 $C_q$ 的第 $i$ 个旧字符分量，在 $f$ 和 $\lambda_q$ 上的模 $p$ 读数。对于所有充分大的 $p$，原行的零次及一次增广为零模 $p$，见原完整类 R1 §§3–5；在种子处见种子证书 §1。因此二倍二项式权等于平方权。

对有理 cusp 间的一条路径 $P$，定义
$$
 \Psi_i(P)=\sum_{b\in(\mathbb Z/A)^\times}\eta_i(b)f(\tau_bP),
 \qquad \tau_b(z)=z+b/A.
$$
取 $J=32A^2$。由于 $\tau_b\Gamma(J)\tau_b^{-1}\subseteq\Gamma_0(32)$，$\Psi_i$ 是固定的、紧化 $X(J)$ 上的整相对同调泛函。确实，共轭后的下左元不变，可能的分母至多 $A^2$，由主同余条件消去。每个 $1\le a<q$ 上，分子 $Aa+bq$ 走遍模 $Aq$ 的相应单位纤维。分数加整数不改 $f$ 所取模符号值，且 $\eta_i(Aa+bq)=\eta_i(b)\eta_i(q)$、$Aa+bq\equiv Aa\bmod q$，因此
$$
 2 C_{q,i}=\eta_i(q)\sum_{a=1}^{q-1}\lambda_q(Aa)^2\,\Psi_i\{\infty,a/q\}
 \qquad\text{in }\mathbb F_p.                                             \tag{1}
$$
可将其中起点改成 0，因为共同项 $\Psi_i\{\infty,0\}$ 的系数为零：$\lambda_q(Aa)$ 在 $\mathbb F_p$ 的每个值上等频，且 $\sum_{x\in\mathbb F_p}x^2=0$。未删除任何旧局部因子。

## 2. 完整路径的整数展开与抛物消去

从 $0/1,1/1$ 的有序区间开始，每一步插入 mediant。对于相邻端点 $r/s<r'/t$、$r's-rt=1$，区间内部的约分分数唯一写成 $(ur+vr')/(us+vt)$，$u,v$ 互素正整数。选择左右子区间正是从较大系数减去较小系数，因而有限步达到 $u=v=1$。反过来，每对互素分母 $s,t\ge1$ 给唯一这样的区间：取 $r'$ 为 $s^{-1}\bmod t$ 的代表 $1\le r'\le t$（$t=1$ 时取一），再令 $r=(r's-1)/t$；反复从较大分母减去较小分母可回到初始区间。

沿树走向 $a/q$，当 $v\ge u$ 时，左端点更新为中点；命中中点时也记最后一条边。所有更新边相加恰是 $\{0,a/q\}$。令 $h=s+t,w=v-u$，则
$$
 q=uh+wt,\qquad h>t\ge1,\quad u\ge1,\quad w\ge0,\qquad at\equiv-u\bmod q .
$$
$q$ 为素数，$t,h-t,u<q$；于是 $(t,h)=(u,v)=(u,t)=1$，因为各公因子都整除 $q$。反过来每个这样的四元组唯一恢复区间、分子 $a$ 和一条更新边。

对固定 $u,t$，记 $b_0$ 为 $h^{-1}\bmod t$ 的代表 $1\le b_0\le t$，$t=1$ 取一。由于 $h\equiv q/u\bmod t$，$b_0$ 只依 $u,t,q\bmod t$。设
$$
 z_j=\frac{b_0j-1}{tj}\qquad(j\equiv h\bmod t,\ j>0).
$$
左端点是 $z_{h-t}$，中点是 $z_h$。$\lambda_q(-1)=0$，所以 (1) 给
$$
 \begin{split}
 2 C_{q,i}&=\eta_i(q)\sum_{\substack{ut<q\\(u,t)=1}}
                         D_i(q;u,t)\lambda_q(Au/t)^2,\\
 D_i(q;u,t)&=\sum_{\substack{t<h\le q/u\\ uh\equiv q\ (t)}}\Psi_i\{z_{h-t},z_h\}.
 \end{split}                                                              \tag{2}
$$
这里的 (2) 包含完整原类。

内和各边首尾相接，且每连续 $J$ 条的总和严格为零。取 $h_0$ 为 $q/u\bmod t$ 在 $[1,t]$ 的代表，$m_0=(b_0h_0-1)/t$。矩阵
$$
 U=\begin{pmatrix}b_0&m_0\\t&h_0\end{pmatrix}\in{\rm SL}_2(\mathbb Z)
$$
满足 $U(\infty)=b_0/t$、$U(k)=z_{h_0+kt}$。两端相隔 $J$ 条边的路，其端点由 $UT^JU^{-1}\in\Gamma(J)$ 关联，其中 $T(z)=z+1$。把路在同调中分成经固定 cusp $b_0/t$ 的两段，后者分别是互相抵消的路径。因此
$$
 q,q'\ge ut,\quad q'\equiv q\bmod Jut
 \quad\Longrightarrow\quad D_i(q';u,t)=D_i(q;u,t).                      \tag{3}
$$
事实上 $h_0,b_0$ 相同，内和条数 $\lfloor(q/u-h_0)/t\rfloor\ge0$，两条数之差是 $J$ 的倍数。这一步使用实际抛物圈在紧化同调中的消失。

## 3. 固定整二次型

令 $B=q_*-1$，$L=J\,{\rm lcm}(1,\ldots,B)$。$q_*$ 是素数且不整除 $J$，故 $(L,q_*)=1$。对 $q\equiv q_*\bmod L$、$q\ge q_*$，(3) 同时固定每个 $ut\le B$ 的整数系数；$\eta_i(q)=\eta_i(q_*)$。令 $\mathscr P$ 为所有不超过 $B$ 的素数及 $A$ 的素因子，引入独立变量 $X_l$。取固定齐次整二次型
$$
 F_i(X)=\eta_i(q_*)\sum_{\substack{ut\le B\\(u,t)=1}}D_i(q_*;u,t)
 \left(\sum_{l\in\mathscr P}v_l(Au/t)X_l\right)^2.                      \tag{4}
$$
在 $q_*$，$ut\le B$ 恰好穷尽 (2)。取 $x_l=\lambda_{q_*}(l)\in\mathbb F_{p_*}$，所有 $l$ 均不等于 $q_*$。由双坐标完整证书，$F_i(x)=2C_{q_*,i}\ne0\bmod p_*$。故 $F_1,F_2$ 都是非零整多项式，在每个充分大 $p$ 上仍非零。对以上级数的 $q$ 及 $p\mid(q-1)/2$，$F_i((\lambda_q(l))_l)$ 恰为 (2) 中 $ut\le B$ 的部分，包含其中全部抛物链。

## 4. 任意大研究素数上的实际前段与实际尾项

对各固定充分大 $p>B$，设
$$
 K_p=\mathbb Q(\zeta_p,l^{1/p}:l\in\mathscr P).
$$
各 $l$ 在 $\mathbb Q(\zeta_p)$ 中不分歧，上方赋值说明它们模 $p$ 次幂线性无关。Kummer 配对给 $\operatorname{Gal}(K_p/\mathbb Q(\zeta_p))\simeq\mathbb F_p^{\mathscr P}$，坐标由各正实根的 Kummer 指数给出。$\operatorname{Gal}(\mathbb Q(\zeta_p)/\mathbb Q)$ 通过所有非零标量共轭，因此 $K_p$ 的最大阿贝尔子域恰为 $\mathbb Q(\zeta_p)$，从而 $K_p\cap\mathbb Q(\zeta_{Lp^2})=\mathbb Q(\zeta_p)$。[J. S. Milne, Fields and Galois Theory (2022), Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf)。

固定 $1\le k<p$。在 $q\equiv q_*\bmod L,\ q\equiv1+kp\bmod p^2$ 的级数中，任一标量不变 Kummer 向量集合 $V$ 的相对自然密度为 $|V|/p^{|\mathscr P|}$。确实在上述合成域中给定的 cyclotomic 自同构与每一个 Kummer 向量相容，且 Chebotarev 按元数给共轭稳定集合密度。选择 $q$ 的一个素位后，第 $l$ 坐标由 $l^{(q-1)/p}\bmod q$ 给出，正是同一 $\lambda_q$ 在 $l$ 上的值；变更素位只作公共标量伸缩。$p\Vert(q-1)/2$，这是真正原完整类的 $p$ 分量。[P. Stevenhagen, H. W. Lenstra, Chebotarëv and his density theorem (1996), 附录](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1996d/cheb.pdf)。

$m$ 个变量上非零总次数至多二的多项式至多有 $2p^{m-1}$ 个零点，按末变量展开并对首项系数为零的赋值归纳即得。因此两齐次型同时非零的标量不变集合比例至少 $1-4/p$。这一估计对每个 $k$ 同时适用。若两原曲线在 $p$ 处通常主部均无限，R1 强制 $C_{q,i}=0$；两个真实尾项（(2) 中 $ut>B$ 的部分，带 $\eta_i(q)$）必须分别严格等于 $-F_i((\lambda_q(l))_l)$。在相对密度至少 $1-4/p$ 的上述 $q$ 上，两尾均必须非零。

## 5. 单一固定级数内前段的平均对数阶

在 $q\equiv q_*\bmod L$ 内，令 $n=(q-1)/2$，用任意生成元将指标 $\lambda_q$ 换作全模 $n$ 的 $\operatorname{ind}_q$。直接按 (2) 的平方权分别定义 $U_{q,i},V_{q,i}\in\mathbb Z/n$ 为 $ut\le B$ 和 $ut>B$ 两段。这是完整求和的划分。变更生成元使两段同乘单位平方，故各自的加法阶有定义。在任一充分大 $p\Vert n$ 投影后，$U_{q,i}+V_{q,i}=2C_{q,i}\bmod p$。用 $h_{B,i}(q)=\operatorname{ord}(U_{q,i})$ 表示实际前段的阶，零的阶为一。则沿此单一固定级数
$$
 \lim_{X\to\infty}\ \frac{\sum_{q\le X,\ q\equiv q_*\ (L)}\log h_{B,i}(q)}
                             {\#\{q\le X:q\ \mathrm{prime},\ q\equiv q_*\ (L)\}}
 =+\infty,\qquad i=1,2,                                                   \tag{5}
$$
分子也只计素数。证明如下。对每个充分大 $p$，$k=1,\ldots,p-1$ 对应的类合计相对密度 $1/p$。在其中相对密度至少 $1-4/p$，两个 $h_{B,i}(q)$ 都被 $p$ 整除。对有限素数集 $P$，按 $p\in P$ 把相应指示函数乘 $\log p$ 相加即为 $\log h_{B,i}(q)$ 的下界。因此其极限下界至少 $\sum_{p\in P}(1-4/p)\log(p)/p$；令 $P$ 增大，此和发散，证毕。各固定正指数的前段阶矩也由 $x^\alpha\ge\alpha\log x$ 发散。无需在不同研究素数之间假设独立。

若完整问题失败，两曲线的成功研究素数并集有限。对其外的一切充分大 $p$，上述双非零事件强制 $V_{q,i}\ne0\bmod p$，故同样的证明给两个真实尾项各自平均对数阶无界。两段的高阶可以因相反而在完整类中消失。要完成主目标，仍需在同一辅助素数上突破全尾与前段的精确抵消；(5) 是前段的结论，未给原 $h_q=\operatorname{ord}(C_q)$ 的无界矩。本稿直接指定变化的研究素数，也没有将 $q_*\bmod L$ 当作任意预给的 $-1\bmod M_S$。
