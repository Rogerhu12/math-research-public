# R1743：原有限 Honda 系统、全部 tame 缺陷的精确 Cartan 深度与字面 j 整除

**后续补全：** [R1750](R1750-original-finite-Honda-Baer-variation-and-depth-one-Cartan-kernel.md)以同一实际有限Honda的三重Baer和补齐深度一的两个主Cartan方向，故完整H=H₀Kν现覆盖所有ν≥1。下文本篇ν≥2证明与ν1边界按原推导保留；ν1不再是当前未付缺口。原b=0以及O6的全局排除仍未解决。

本篇接 R1724、R1737 的完整自证修订及 R1740。全部论证作用于同一椭圆曲线的实际 $T_pE$ 与实际有限平坦群，不借新预印本中的地方像分类。所用外部基础为已发表的 Fontaine–Honda / Serre–Tate 理论、Conrad 的有限 Honda 反等价、Volkov 的实际下降分类及 Gross–Hopkins 的准对数构造；下文把本篇所需的有限层计算、周期估值及群论提升全部写出。

结论包含两个不同精度。首先，对缺陷 $3,4,6$ 的原潜好超奇异曲线，任意 $n$ 的正规化子条件与原 $j$ 的精确整除互为充要。其次，地方深度至少为 $2$ 时，本篇还证明 R1740 的完整结构假设 (H)。深度恰为 $1$ 时只使用已证的实际首个反 Cartan 像满，不补造主 Cartan 的第一层。

## 1. 对象与结论

令 $p>37$，$E/\mathbf Q_p$ 潜好超奇异，最小半稳定缺陷

$$
e\in\{3,4,6\}.
$$

于是 $e\mid p+1$。置

$$
\pi_e^e=-p,\qquad
L_e=\mathbf Q_p(\pi_e),\qquad
R_e=\mathbf Z_p[\pi_e],\qquad
K_e=L_e\mathbf Q_{p^2}.
\tag{1743.1}
$$

原曲线在 $L_e$ 上有好约化，其剩余域为 $\mathbf F_p$。$v$ 总按 $v(p)=1$ 归一。令

$$
\begin{split}
d_p(E)&=\sup\{n\ge1:\rho_{E,p^n}(G_{\mathbf Q_p})
 \text{ 包含于某非裂 Cartan 的正规化子}\},\\
\nu_j(E)&=
\begin{cases}
\lfloor v(j(E))/3\rfloor,&e=3,6,\\
\lfloor v(j(E)-1728)/2\rfloor,&e=4.
\end{cases}
\end{split}
\tag{1743.2}
$$

空集的上确界记 $0$；$v(0)=+\infty$。则

$$
\boxed{d_p(E)=\nu_j(E).}
\tag{1743.3}
$$

特别地，对每个 $n\ge1$：

$$
\rho_{E,p^n}(G_{\mathbf Q_p})\subseteq N_{\mathrm{ns}}(p^n)
\quad\Longleftrightarrow\quad
\begin{cases}
p^{3n}\mid j(E),&e=3,6,\\
p^{2n}\mid j(E)-1728,&e=4,
\end{cases}
\tag{1743.4}
$$

左边允许整共轭，右边为原 $\mathbf Q_p$ 模型的字面 $j$。当左边成立，正规化子商中的二次字符必为未分歧二次字符。

## 2. 原积分格与有限 Honda 截断

记 $\widetilde E/\mathbf F_p$ 为好约化闭纤维。Volkov §4.1–4.4 给出一个适配实际 tame 自同构的 **整** Dieudonné 基

$$
M=\mathbf Z_p e_1\oplus\mathbf Z_p e_2,\qquad
Fe_1=e_2,\quad Fe_2=-pe_1,\quad V=-F.
\tag{1743.5}
$$

在未分歧二次标量扩张后，实际下降的生成元满足

$$
\tau e_1=\zeta_e^\epsilon e_1,\qquad
\tau e_2=\zeta_e^{-\epsilon}e_2,\qquad
\omega(e_i)=e_i,
\quad \epsilon=\pm1.
\tag{1743.6}
$$

这里 $\tau(\pi_e)=\zeta_e\pi_e$，$\omega$ 对 Witt 系数作 Frobenius；基向量本身固定。原 Fontaine 模为

$$
M_{R_e}=R_e e_1\oplus R_e\pi_e^{\,1-e}e_2,\qquad
\mathcal L_\beta
=R_e(e_1+\beta\pi_e^{\,1-e}e_2).
\tag{1743.7}
$$

同一实际 $\mathbf Q_p$ 下降准确要求

$$
\beta=
\begin{cases}
\alpha\pi_e,&\epsilon=1,\\
\alpha\pi_e^{\,e-3},&\epsilon=-1,
\end{cases}
\qquad \alpha\in\mathbf Z_p.
\tag{1743.8}
$$

$e=4$ 时两式的指数相同，下降符号仍不同。$\beta=0$ 当且仅当原好 lift 的 $j$ 为 $0$ 或 $1728$。改变适配生成元只作整单位变基，不改变 $v_p(\alpha)$。

不能仅从有理过滤模推有限层。这里使用 Conrad, *Finite Group Schemes over Bases with Low Ramification*, Theorem 3.6 及 Lemma 4.12：因为 $e<p-1$，实际 $\mathcal E[p^n]/R_e$ 对应的有限 Honda 系统正是

$$
(\mathcal L_\beta/p^n\mathcal L_\beta,\ M/p^nM),
\qquad
(M/p^nM)_{R_e}=M_{R_e}/p^nM_{R_e}.
\tag{1743.9}
$$

$\mathcal L_\beta/p^n$ 在右侧为真正直和因子；所有 $F,V$、未分歧标量扩张及原下降同时保留。Raynaud 的低分歧全忠实性（同文 Lemma 4.1）把实际泛纤维的有限群同构唯一延到这些有限平坦群。因而下文检查 $\mathcal L_\beta$ 的等式都在 $R_e/p^nR_e$ 内进行，而非只在有理晶体中进行。

## 3. 正规化子商只能是未分歧二次字符

若 $\rho_{p^n}$ 包含于非裂正规化子，取该 Cartan 的一个迹零整生成元 $J$。其平方为剩余非平方的单位，且

$$
J\rho(g)=\varepsilon(g)\rho(g)J,
\tag{1743.10}
$$

其中 $\varepsilon:G_{\mathbf Q_p}\to\{\pm1\}$ 为实际正规化子商字符。故 $J$ 是 $E[p^n]$ 与二次扭曲 $E^\varepsilon[p^n]$ 之间的实际同构。

先排除 $\varepsilon=1$。在 $L_e$ 上延拓并用 (1743.9)，再到 $K_e$ 检查 $\tau$。因 $\zeta_e-\zeta_e^{-1}$ 为单位，(1743.6) 迫 Honda 矩阵为对角矩阵。该映射原已定义在剩余域 $\mathbf F_p$ 的 $L_e$ 上，故两个对角系数属于 $\mathbf Z/p^n$，并非任意 $\mathbf Z_{p^2}/p^n$ 元。与 $F$ 兼容后两系数相等，故 $J$ 为标量，与其非平方特征多项式矛盾。

再设 $\varepsilon$ 分歧。到共同好约化扩域后，目标 tame 下降为原下降乘 $-1$。对于 $e=3$，可先把 tame 扩域增至缺陷 $6$；原曲线的 tame 作用仍为阶 $3$。对于 $e=3,6$，两集合

$$
\{\zeta_e,\zeta_e^{-1}\},\qquad
\{-\zeta_e,-\zeta_e^{-1}\}
$$

不交，故兼容映射为零。对于 $e=4$，只可能有反对角矩阵

$$
J=\begin{pmatrix}0&a\\ b&0\end{pmatrix}.
$$

在未分歧二次系数上保留 Frobenius 的半线性；源靶 Frobenius 可能因额外未分歧二次因子相差一负号。由 $JF=\pm FJ$ 的第一行即得

$$
a=\mp p\,\sigma(b).
$$

所以 $\det J\in p(\mathbf Z_{p^2}/p^n)$，不可能是有限群同构。这个论证也同时保留 $V$，没有在除 $p$ 时丢最后一位。

因此 $\varepsilon$ 只能是未分歧二次字符 $\varepsilon_{\mathrm{ur}}$。

## 4. 每一有限层的精确自扭曲判据

未分歧二次扭曲的 Honda 系统可在原 $L_e$ 上写成

$$
(M,-F,-V,\mathcal L_\beta).
\tag{1743.11}
$$

这是张量未分歧秩一模的整构造；tame 下降不变。若以 $D=\operatorname{diag}(1,-1)$ 把 $-F$ 改回 $F$，其过滤参数成为 $-\beta$，亦与 Volkov Remark 4.12 的实际扭曲说明相符。

由上一节，正规化子同构在 Honda 模中为 $\operatorname{diag}(a,b)$。先在 $L_e$ 上定义映射，故 $a,b\in\mathbf Z/p^n$；随后才到 $K_e$ 作 tame 检测。$JF=-FJ$ 在 $e_1$ 上给

$$
b=-a.
$$

$a$ 为单位。把 (1743.7) 的生成元送入同一目标直线，精确得到

$$
2a\beta=0\quad\text{于 }R_e/p^nR_e.
$$

故

$$
\beta\in p^nR_e
\quad\Longleftrightarrow\quad v_p(\alpha)\ge n.
\tag{1743.12}
$$

反向若 $\beta\in p^nR_e$，矩阵 $D=\operatorname{diag}(1,-1)$ 同时满足 $F,V$ 兼容、两条实际 tame/未分歧下降及过滤直线条件，因而给出原 $\mathbf Q_p$ 上的有限自扭曲。

更强地，有限 Honda 中的恒等矩阵直接给

$$
E[p^n]\simeq E_0[p^n]
\quad\text{作为 }\mathbf Z/p^n[G_{\mathbf Q_p}]\text{ 模},
\tag{1743.13}
$$

其中 $E_0$ 是 $\beta=0$、同一 $\epsilon$ 下降的实际 CM 曲线。两端特殊纤维、下降与整标架均按本节同步，不是只匹配某条剩余惯性字符。

该 CM 模有非裂 Cartan 作用。其剩余惯性含指标至多 $3$ 的 Cartan，故剩余表示绝对不可约。也可以从有限自扭曲自身恢复 Cartan：对实际 Tate 模上的 $J$，Schur 逐层归纳给 $J^2$ 为标量，且模 $p$ 的平方为非平方单位；因此 $(\mathbf Z/p^n)[J]$ 是二次未分歧整代数。这里 **不把 Honda 矩阵 $D^2=1$ 认作 Tate 模上的 $J^2=1$**；扭曲的两次系数识别不同，非平方由同 (1743.13) 的真实 CM 剩余模确定。

至此已在每个有限层证明

$$
\rho_{p^n}(G_{\mathbf Q_p})\subseteq N_{\mathrm{ns}}(p^n)
\quad\Longleftrightarrow\quad v_p(\alpha)\ge n.
\tag{1743.14}
$$

## 5. 从 Honda 参数到真实变形坐标：整基中的那个 p

以下比较负责把 (1743.14) 变成字面 $j$ 条件。不能把 $\beta$ 本身当作椭圆曲线的局部参数。

取 $\pi_0=-p$，同一标准 height-two Honda lift 的对数为

$$
f_0(X)=\sum_{r\ge0}\frac{X^{p^{2r}}}{\pi_0^r},
\qquad
f_1(X)=\pi_0^{-1}f_0(X^p).
\tag{1743.15}
$$

Gross–Hopkins §13.8 的整准对数基是 $(f_0,f_1)$。在特殊纤维的标准 Honda–Cartier 模中，$F$ 为 $X\mapsto X^p$ 的代入；模整幂级数有

$$
Ff_0=\pi_0 f_1,\qquad Ff_1=f_0.
$$

这里必须比较同一个晶体的完整算子，不能仅把两条有理直线任意对角缩放。Volkov §4.1.3 的 Fontaine 比较与 Gross–Hopkins §22 的准对数横截面都自然于原特殊纤维的同源，故保持实际 Frobenius 及 tame 自同构。先按 $\beta=0$ 的实际 CM section 配准两边：该线在 Honda 模中为 $\mathbf Q_pe_1$，在准对数中为 $\mathbf Q_pf_0$。tame 的两个本征字符互异，因此在未分歧二次系数域上，自然比较必有

$$
e_1\longmapsto a f_0,\qquad
e_2=Fe_1\longmapsto \sigma(a)\pi_0 f_1.
\tag{1743.16}
$$

这里 $a\ne0$，而 $\sigma$ 是未分歧 Frobenius。在共同 $\mathbf F_p$ 下降的标架中可取 $a\in\mathbf Q_p^\times$；即使先在二次系数域比较，$\sigma(a)/a$ 的估值也严格为零。因此相对的一个 $\pi_0$ 已由 **实际 $F$ 相容** 唯一强迫，不能再挪动一整层。

这也吻合 Gross–Hopkins §22.7：准对数的双基格对应 Honda 最大整格的逆不同，height two 中相对基为 $1,\varphi/\pi_0$。本篇不据此把某个任取有理比较宣为整同构；实际整格始终是 (1743.5)、(1743.7)，而 (1743.16) 只用于计算其已固定直线的周期坐标比。

令该直线的准对数坐标为 $(\phi_0(u),\phi_1(u))$。由 (1743.7)、(1743.16) 得

$$
w(u):=\frac{\phi_1(u)}{\phi_0(u)}
=\frac{\sigma(a)}a\,\pi_0\beta\pi_e^{\,1-e}
=\frac{\sigma(a)}a\,\pi_e\beta,
\qquad
v(w(u))=v(\pi_e\beta).
\tag{1743.17}
$$

不同实际适配基的共同整单位及未分歧标号均不影响最后的估值等式。此论证同时固定 $F$、tame 本征线及原 CM section，因而不是仅从有理过滤线猜一个 $p$ 因子。

现在直接证明所需的周期估值，毋须援引任何新的深度定理。标准 Lubin–Tate 变形参数记 $u$，其 $p$-典型对数系数为 $b_j(u)$。Gross–Hopkins §5.5 的递推在 height two 为

$$
b_0=1,\quad b_{-1}=0,\qquad
\pi_0 b_j=b_{j-2}+b_{j-1}u^{p^{j-1}}.
$$

置

$$
A_r=\pi_0^r b_{2r},\qquad
B_r=\pi_0^{r+1}b_{2r+1}.
$$

于是

$$
\begin{split}
A_0&=1,\quad B_0=u,\\
A_r&=A_{r-1}+\pi_0^{-1}B_{r-1}u^{p^{2r-1}},\\
B_r&=B_{r-1}+A_r u^{p^{2r}}.
\end{split}
\tag{1743.18}
$$

若 $a=v(u)>1/(p+1)$，则第一校正的估值为 $(p+1)a-1>0$。归纳得所有 $A_r$ 为单位、$B_r/u$ 为单位；两串新增项的估值趋向无穷。由 §21.6 的原定义，

$$
\phi_0(u)=\lim A_r,\qquad\phi_1(u)=\lim B_r,
$$

故

$$
v(w(u))=v(u).
\tag{1743.19}
$$

原点在 $R_e$ 的真实变形盘中，所以 $v(u)\ge1/e>1/(p+1)$，正处于上述窗。联合 (1743.17)：

$$
v(u)=v(\beta)+1/e.
\tag{1743.20}
$$

这一步保留了 Honda 的 $p$ 因子；误用 $v(u)=v(\beta)$ 会把所需整数层整体挪错。

## 6. 原 j 的次数及精确整数层

Serre–Tate 给出的椭圆曲线变形与形式群变形是同一整光滑形式盘。把 CM section 定为 $u=0$ 后，其坐标变换具有整单位线性项。这里的单位可由实际短模型直接检验，不能仅从 tame 角色猜测：

- 若闭点 $j=0$，在未分歧延拓上固定单位 $b_0$，用
  $Y^2=X^3+tX+b_0$ 作为形式变形，则
  $j=1728\cdot4t^3/(4t^3+27b_0^2)$。
- 若闭点 $j=1728$，固定单位 $a_0$，用
  $Y^2=X^3+a_0X+t$，则
  $j-1728=-1728\cdot27t^2/(4a_0^3+27t^2)$。

$p>3$ 时分母及所列首系数都是单位；$t/u$ 亦为整单位。故

$$
v(j)=3v(u)\quad(e=3,6),\qquad
v(j-1728)=2v(u)\quad(e=4).
\tag{1743.21}
$$

以 (1743.8)、(1743.20) 代入，得到完整表：

| 缺陷 | 原 Honda 参数 | 原字面估值 |
|---|---|---|
| $e=3$ | $\beta=\alpha$ 或 $\alpha\pi_3$ | $v(j)=3v_p(\alpha)+1$ 或 $3v_p(\alpha)+2$ |
| $e=4$ | $\beta=\alpha\pi_4$，两下降符号 | $v(j-1728)=2v_p(\alpha)+1$ |
| $e=6$ | $\beta=\alpha\pi_6$ 或 $\alpha\pi_6^3$ | $v(j)=3v_p(\alpha)+1$ 或 $3v_p(\alpha)+2$ |

当 $\alpha=0$，相应估值均为无穷。由表和 (1743.14) 得到 (1743.3–4)。

## 7. 实际 CM 参照的整像及深度至少二时的全主核

仍取 (1743.13) 的同一实际 $E_0$。其好 CM 曲线的局部 Tate 模在 $\mathbf Q_{p^2}$ 上为一维 Lubin–Tate 角色乘未分歧角色；原缺陷的 tame 扭曲只再乘一个 $\mu_e$ 值角色。因此惯性的主单位像是整个 $1+p\mathbf Z_{p^2}$。

剩余 tame 角色为某一个

$$
\omega_2^{\,\pm1+a(p^2-1)/e},\qquad (a,e)=1,
$$

至多交换两个嵌入。该指数与 $p^2-1$ 的最大公因子整除 $e$；当 $e=4$ 时指数为奇数，公因子为 $1$；$e=3,6$ 时只可能为 $1$ 或 $3$。额外 Frobenius 平方可能增大 Cartan 像，不会增加指标。于是存在真实整非裂 Cartan $C'$ 和一个完整逆像 $H_0\subset N(C')$，使

$$
\rho_{E_0,p^\infty}(G_{\mathbf Q_p})=H_0,\qquad
[N(C'):H_0]=\iota\in\{1,3\};
\quad \iota=3\Rightarrow p\equiv2\pmod3.
\tag{1743.22}
$$

这里“完整逆像”是指 $H_0$ 含 $1+pC'$。本段只使用已发表的一维晶体角色分类 / Lubin–Tate 局部互反：两个标号 Hodge–Tate 权为 $0,1$，相同标号的商为未分歧角色。没有使用 BFL 的地方满像定理。

设

$$
\nu=v_p(\alpha)\ge2.
$$

由 (1743.13)，实际 $E$ 的像模 $p^\nu$ 与 $H_0$ 相同；选同一整基。记 $W$ 为剩余反 Cartan 二维模。首退出反 Cartan cocycle 非零，否则以 $1+p^\nu A$ 整共轭可延长正规化子层，与 (1743.14) 矛盾。

有

$$
H^1(H_0\bmod p^\nu,W)=0.
\tag{1743.23}
$$

证明与原 R1737 一致但保留指标三：主 Cartan 同余核被剩余 Cartan 共轭平凡，$W$ 无 Cartan 不变量；剩余群阶素于 $p$，Hochschild–Serre 和平均给零。$\iota=3$ 时 Cartan 在 $W$ 上的射影阶至少 $(p+1)/3>2$，故 $W$ 仍不可约。由限制–膨胀，首退出在实际 $p^\nu$ 层核上的像投满 $W$。

另外，模 $p^\nu$ 的像含所有 $1+p^{\nu-1}C'$。取其真实提升再取 $p$ 次幂：

$$
(1+p^{\nu-1}c+p^\nu A)^p
\equiv1+p^\nu c\pmod{p^{\nu+1}}.
\tag{1743.24}
$$

因此第 $\nu$ 层的实际像含全部 $C'/pC'$。该层对剩余 $H_0$ 稳定；半单分解中 $W$ 重数一，故全 $W$ 投影及已含的 Cartan 给出整个 $M_2(\mathbf F_p)$。再逐次用 $p$ 次幂和闭性提升，得到 $K_\nu=1+p^\nu M_2(\mathbf Z_p)$ 全部包含在实际地方像中。于是

$$
\boxed{\rho_{E,p^\infty}(G_{\mathbf Q_p})=H_0K_\nu
\qquad(\nu\ge2).}
\tag{1743.25}
$$

当 $\nu=+\infty$ 时原曲线即此 CM 参照，像为 $H_0$。这完整支付 R1740 的 (H) 于这些原曲线，且 $\nu$ 已由 (1743.2) 的实际 $j$ 给出。

## 8. 深度一边界与原首退出的实际非零

$\nu=1$ 时，不能把 (1743.24) 中的 $\nu-1$ 替为 $0$ 后照抄：Teich 根的 $p$ 次幂不产生全部第一主 Cartan 层。本篇不作这个推断。

然而 (1743.23) 在 $\nu=1$ 仍成立，且首退出非零。因此不依赖地方全主核，已经有准确的有源结论：

$$
\operatorname{pr}_W
\left\{\frac{\rho(g)-1}{p}:
 g\in\ker(\rho\bmod p)\right\}=W.
\tag{1743.26}
$$

更一般，在每个有限 $\nu\ge1$，第 $\nu$ 层有相同的满反 Cartan 结论。若原全局最大正规化子层为 $n$，则

$$
n\le\nu_j(E).
\tag{1743.27}
$$

在相同全局轴模 $p^n$ 对齐后：

- $n<\nu_j(E)$ 时，原第一退出类在 $p$ 处为 coboundary；限制到实际剩余分点域的 $p$ 分解群后为零。
- $n=\nu_j(E)<\infty$ 时，其 $p$ 处分点核限制投满实际 $W$，因而不是零。

这里的非零是指定第一退出的实际局部读数，不是从存在某个一般类或某个同构类的单位推出。它也说明在 $\nu=n$ 的原分支，不能沿用 R1733 的“两个单位都是本位 $p$ 次幂”入口。

若 $\nu\ge2$ 且原全局剩余像为全 $N_{\mathrm{ns}}(p)$，(1743.25) 与原 R1737 的群论证明同时给出原全局全主核；故 R1740 的各处 Tate 深度、所有 $p$ 位及最大分点塔商公式在此无需再列 (H) 为外部假设。其指数仍是

$$
b=\min\left(n,\nu_j(E)-n,
 \min_{q\ne p,\ v_qj<0}\bigl(v_p(-v_qj)-n\bigr)\right).
\tag{1743.28}
$$

空集取无穷。$b=0$ 仍允许；类群或单位的此项约束本身不构成 O6 的矛盾。$\nu=1$ 的完整地方主核现已由R1750另付；其全球剩余指数1/3与所有$p$位的准确消费见R1750.(20–23)。塔内最大性不推广到整个Hilbert类域。

## 9. 来源与本篇支付范围

1. M. Volkov, *Les représentations ℓ-adiques associées aux courbes elliptiques sur Qp*, J. reine angew. Math. 535 (2001), 65–101；§4.1.2–4.1.3、Proposition 4.8、Remark 4.12。公开原文：<https://arxiv.org/pdf/math/0007208>。这些来源给出实际整适配基、Honda 格及 tame 下降，而非任意过滤模。
2. B. Conrad, *Finite Group Schemes over Bases with Low Ramification*, Compositio Math. 119 (1999), 239–320；Theorem 3.6、Lemma 4.1、Lemma 4.12 及 §5 的半线性下降。作者稿：<https://math.stanford.edu/~conrad/papers/gpscheme.pdf>。
3. M. J. Hopkins–B. H. Gross, *Equivariant vector bundles on the Lubin–Tate moduli space*, Contemp. Math. 158 (1994), 23–88；§5.5、§13.8、§21.6、§22.7、§23。原文：<https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf>。本篇的较宽小圆估值由 (1743.18) 直接证明。
4. Serre–Tate 变形等价及一维晶体角色分类的原入口沿 R1737 完整修订；后者可参 B. Conrad, *Lifting global representations with local properties*, Appendix B, Proposition B.4，<https://virtualmath1.stanford.edu/~conrad/papers/locchar.pdf>。
5. 本篇不把 arXiv:2611.37466 的新定理或 BFL/Furio 的未独证整满像结论作为假设。所有新有限层整除、(1743.25) 的深度至少二提升以及指定首退出的 (1743.26) 均已在正文给出证明。
