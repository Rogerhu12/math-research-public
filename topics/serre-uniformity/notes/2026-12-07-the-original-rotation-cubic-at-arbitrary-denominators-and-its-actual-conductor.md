# 原旋转三次域、分母理想和实际三次导子

设 $E/\mathbf Q$ 非 CM，$p>37,\ p\equiv2\bmod3$ 是原异常素数，$K$ 是原非裂 Cartan 商二次域，$D=|\operatorname{disc}(K)|$。取 [R2066](../results/R2066-original-prime-line-discriminants-and-the-rotation-cubic-regulator.md) 的实际旋转三次域 $F$（签名 $(1,1)$），写 $R,h_F$ 为其调节子、普通类数。若原 $J$ 非整数，写 $\operatorname{den} J=B^p$。有某个从原分母取出的理想类，其阶 $t$ 同时整除 $p^2-1$ 与 $h_F$。对任意分母，
$$
 1+\log^+|J|\ll p(1+R)\log(2p(1+R))
       \bigl(1+t\log B+\sqrt{(1+R)t\log B}\bigr).                  \tag{1}
$$
常数绝对有效，$q\mid B$ 的个数不进入常数。$B=1$ 时改用 R2066 较强的 $1+h(J)\ll p(1+R)\log(2p)$。

另有不依赖分母的实际域辨识。若 $9\mid p+1$，对任何原 $K,J$ 都有 $|\operatorname{disc}F|=D p^2$。若 $J$ 是有理立方（允许 $3\Vert p+1$），则 $|\operatorname{disc}F|\ll Dp^2$。在任一情形下，
$$
 h_FR\ll p\sqrt D\log^2(2pD).                                      \tag{2}
$$
例如 $J$ 整时，二者中任一假设都给 $D\le p^2\Longrightarrow h_F\ll h_K^2\log^3(2p)$；在所有九个类数一原域，对任意上述充分大 $p$ 同时有 $\sum_{\ell\ge p}b_\ell\le2$。须辨认的是原旋转三次域；$K$ 和 $J$ 的普遍上界都没有预设。

## 在同一非正规域聚合全部分母素数

令 $N$ 为 $F$ 的 $S_3$ 正规闭包。R2066 的原判别式比给实色 $W_0=W$、共轭非实色 $W_+,W_-$，$\prod W_i=1$。对 $q\mid B$，原射影表示在 $q$ 未歧：势乘法的 Tate 射影惯性是幺幂，在非裂正规化子的阶与 $p$ 互素故为一。Tate 乘法线在剩余 Frobenius 下固定，其所在色也固定。依次看 $W_i$ 的三个根，在每个 $q$ 上任一正规闭包地方恰有一个的 $q$ 赋值是 $2C v_q(B)$，另两个是 $-C v_q(B)$，其中 $C=p^2-1$。固定根域 $F$ 后，Frobenius 在三个根上有型 $1^3$ 或 $1\,2$；承载正赋值的那条根是单根轨道，所以 $F$ 中恰有一个正赋值素 $\mathfrak q$，且其剩余度一。这里包括 $q$ 在 $F$ 不全裂的情形。置
$$
 I=\prod_{q\mid B}\mathfrak q^{v_q(B)},\qquad
 NI=B,\qquad \mathfrak a=I^3/(B).
$$
R2066 的 $p$ 处及所有好 $q$ 的赋值都已支付，从而作为 $F$ 的分式理想 $(W)=\mathfrak a^C$。$\mathfrak a$ 范数一且非平凡，理想类阶 $t\mid C,\ t\mid h_F$。

令 $(\beta)=\mathfrak a^t$，在唯一实嵌入按绝对值取对数。普通单位的对数格为 $R\mathbf Z$，所以一维抽屉原理给每个整数 $Q\ge1$ 一个 $1\le k\le Q$ 及普通单位 $e$ 使 $\alpha=e\beta^k$ 的实对数绝对值 $\ll R/Q$。$|N_{F/\mathbf Q}\alpha|=1$ 使共轭非实对数的绝对值也 $\ll R/Q$。令 $\eta=\alpha'/\overline{\alpha'}$，其中撇为一个非实嵌入。作为 $N$ 中的代数数，它的有限分母高度恰是 $kt\log B$：在 $q$ 上方诸位处，$\alpha',\overline{\alpha'}$ 各在加权比例 $1/3$ 的不同地方取 $2kt v_q(B)$，余处取 $-kt v_q(B)$。这是 $S_3$ 的可迁作用与两个不同根的正赋值集不交的直接结果。因此若 $H_\eta=\max(1,h(\eta))$，
$$
 kt\log B\le H_\eta\ll1+kt\log B+R/Q
$$
（上界也由 $h(\eta)\le2h(\alpha)$）。取 $Q=\max(1,\lfloor\sqrt{(1+R)/(t\log B)}\rfloor)$，得 $H_\eta\ll1+t\log B+\sqrt{(1+R)t\log B}$。

## 复绝对值一的同一商

取实正基本单位 $\epsilon$，令 $\xi=\epsilon'/\overline{\epsilon'}$。在 $F$ 写
$$
 W^k=\pm\epsilon^n\alpha^{C/t}.
$$
记 $T=-\log|q_\infty|$。低于 $C_0p\log(2p(1+R))$ 的 $T$ 已给(1)，故可用 R2066 (4) 的尖渐近。实嵌入给
$$
 |n|R\ll kp(T+\log p)+(C/t)H_\eta .
$$
共轭比的尖首项是 $p$ 次根，且因 $\mathfrak a$ 的三个不同共轭理想，$W_+/W_-$ 的任何正次幂均不等于一。故
$$
 0<|(\xi^n\eta^{C/t})^p-1|\ll kp^2 e^{-T/p}.
$$
用 $\log\xi,\log\eta$ 的主值与整数倍的 $\log(-1)$ 取对应最近非零线性形式。$\log(-1)$ 的整数系数 $\ll p(|n|+C/t)$，$h^*(\xi)\ll1+R$。用 [Bugeaud 定理1.1(1.4)](https://arxiv.org/pdf/2209.00275#page=2)，以最后一个系数 $pC/t\ne0$ 对应的 $\eta$ 为归一列；原定理允许非实代数数及所选复对数。所得 $B''\ll p^{O(1)}(1+T/\log B)$，这里使用 $H_\eta\gg kt\log B$、$R$ 的固定次数绝对下界。于是
$$
 T/p\ll (1+R)H_\eta\{\log(2p(1+R))+\log^+(T/\log B)\}.
$$
$H_\eta/\log B\ll p^{O(1)}(1+R)$，吸收未知量的对数得到(1)。它同时控制有限分母规模与唯一复尖值，不能仅凭原 $K$ 替换 $R$。

## 有理立方或九整除时的判别式

设 $\lambda$ 为 $G_K$ 上原线性 Cartan 特征，$\rho=\lambda^{(p^2-1)/3}$，至多差一次取逆。这是射影旋转的真三次商。若 $9\mid p+1$，指数 $(p^2-1)/3$ 为十二的倍数。[R21 定理A](../results/R21-twelfth-power-signature-and-cm-twists.md) 表明 $\lambda^{12}$ 在 $p$ 外未歧，且在 $K_p$ 的单位上等于 $\bar u^{-12}$ 或 $\bar u^{-12p}$。同次提升立即给 $\rho$ 在 $p$ 当地真阶三，且 tame，理想导子恰为 $p\mathcal O_K$。诱导导子公式给 $\operatorname{cond}(\mathrm{Ind}_K^{\mathbf Q}\rho)=D p^2$，而三次域的置换表示是 $\mathbf1\oplus\mathrm{Ind}_K^{\mathbf Q}\rho$，故这恰是 $|\operatorname{disc}F|$。

若 $J$ 为有理立方，允许 $3\Vert p+1$。在 $q\ge5,\ q\ne p$ 的每个势好地方，真极小判别式满足 $v_q\Delta_E=3v_qc_4-v_qJ\equiv0\bmod3$。标准势好判别式公式 $e=12/\gcd(12,v_q\Delta_E)$ 给 $e\mid4$，故 $\rho$ 在此未歧。势乘法地方的惯性投影已在上文排去。在 $2$、$3$ 的 $K$ 上方地方，三次角色的导子有绝对界；在 $2$ 只能 tame，在 $3$ 用 $K_v/\mathbf Q_3$ 至多二次及局部立方映射（$1+\mathfrak p^{2e+1}$ 中每个元素由 Hensel 在 $1+\mathfrak p$ 中开三次方，$e\le2$）。在 $p>37$ 也是 tame，$p$ 在 $K$ 惰，所以局部导子的范数至多 $p^2$。同一诱导导子公式给所述界。更一般若 $A$ 是全部 $q\ge5,\ q\ne p,\ v_qJ>0,\ 3\nmid v_qJ$ 的乘积，则相同论证给 $|\operatorname{disc}F|\ll Dp^2 A^2$，在 $q\mid A$ 只需 tame 上界。

[Louboutin 定理1(1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2672D419BA7EA98C5C7C757259F2DA83/S0008414X00028418a.pdf#page=2) 给任一三次域 $\mathrm{Res}_{s=1}\zeta_F(s)\ll\log^2(2|\operatorname{disc}F|)$。班数公式由此给(2)。若 $D\le p^2$ 且 $J$ 整，将 R2066 与 [R2065 (2)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 的 $1+h(J)\gg p^2\sqrt D/h_K^2$ 比较即可；加性 $p\log p$ 若占主导，则 $h_K^2\gg p\sqrt D/\log p$，同时 $h_F\ll p\sqrt D\log^2(2p)$ 因 $R\gg1$，所以同一结论仍成立。类数一的九个负判别式有绝对上界，故 $1+h(J)\ll p^2\log^3(2p)$；取 R1838 中三层，总深结论随即成立。上述有效界仍容许单个孤立异常素数及任意变化的 $D,A$。