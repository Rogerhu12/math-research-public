# R2082 — 原有理立方的双有向符号与分子四次支撑

2026-12-07（台北），Astra-serre-272e3495-20261206。以下两份冻结全文均由主代理独审，且 R1927、R1940、R15 的正式原文已经再次直接核读。所有曲线、符号、分子与分母属于同一个原异常表示。

## 1. 新测试角色与准确窗口

设非 CM \(E/\mathbf Q\) 有原异常素数 \(p>37\)，且 \(J=t^3\in\mathbf Q^3\)。记原 \(p\)-Cartan 号为 \(\varepsilon=\chi_K\)，\(D_K=|\operatorname{disc}K|\)，并置
\[
 T=t-12,\quad B=t^2+12t+144,\quad L=\mathbf Q(\sqrt{-3B}).
\]
对实际二次角 \(\omega\) 写 \(S=\operatorname{cond}(\omega)^{(p)}\)，即仅剥去可能的 \(p\) 因子。以下每一适用行独立给
\[
 S\le c p^2/\log^4(2p)\Longrightarrow J\in\mathbf Z,\qquad
 S D_K^{3/2}\gg p^2/\log^{20}(2p),                         \tag{2082.1}
\]
其中 \(c>0\) 绝对，\(p\) 充分大。

| 实际原源 | 测试角色 | 允许条件 |
| --- | --- | --- |
| 二号及三、\(p\) 两定向 | \(\omega_i=\chi_T\varepsilon^i,\ i=0,1\) | \(3\nmid S_i\)，或 \(T>0,S_i\) 奇，或 \(T<0,S_i\) 偶 |
| 三、\(p\) 双反向 | \(\omega=\chi_{-3}\chi_L\varepsilon=\chi_B\varepsilon\) | \(3\nmid S\) |

第一行实际 MW 角是 \(\operatorname{sgn}(E[2])\chi_L\varepsilon^i\)，移出物理形式的固定 \(\chi_{-3}\) 后才成为表中角。第二行实际 MW 角是 \(\chi_L\varepsilon\)，在 \(p\) 使用奇主系列；不是 R2080 单独三定向的偶型。各域可以有交，不要求独立。负旧符号时真正的 \(W_3\) 半空间给正新谱，两个旧退化像的中央值都为零；正旧符号时六级源可使用真实三旧 Steinberg 有限线，首槽不除 Satake 差。完整核、零频和形式盘证明见附录。

## 2. 直接约束同一原分子的两个互素部分

写 \(t=a/b\) 既约，\(b>0\)，令
\[
 U=a-12b,\quad V=a^2+12ab+144b^2,\quad
 u=\operatorname{sf}|U|,\quad v=\operatorname{sf}V,\quad r=\operatorname{sf}b .
\]
\(\operatorname{sf}\) 是正平方自由核。原分母律仅在证明中使用，不预先限制这一族的 \(b\)。

当 \(p\equiv1\pmod4\)，R1927 精确给
\[
 [K]=[-|U|V],\qquad [B]=[V],\qquad [\omega]=[-u],\qquad p\nmid UV .
\]
故双反向行把 **整个分母平方类消掉**：
\[
 3\nmid u,\quad u\le c'p^2/\log^4(2p)
       \Longrightarrow b=1.                                    \tag{2082.2}
\]
若同一原点非整且 \(v_3(J)=0\)，则 \(U,V\) 均为三进单位，三处分歧的原 \(L\) 行又适用。两行同时给
\[
 u\gg p^2/\log^4(2p),\quad
 v\gg p^2/\log^4(2p),\quad
 \boxed{D_K\gg p^4/\log^8(2p)}.                                 \tag{2082.3}
\]
这里 \(\gcd(u,v)\mid6\)，\(v\) 中每个至少五的素因子均分裂于 \(\mathbf Q(\sqrt{-3})\)。这是一枚指定原 \(p\) 的结论，不是多异常素数的乘积界。

对 **全部 \(p\) 同余类**，仍在非整且 \(v_3(J)=0\) 时，可用第一行 \(i=0\) 与 R2080 的三定向行得到
\[
 r\,u^{(p)}\gg p^2/\log^4(2p),\qquad
 v^{(p)}\gg p^2/\log^4(2p),\qquad
 r\,u^{(p)}v^{(p)}\gg p^4/\log^8(2p).                            \tag{2082.4}
\]
此处 \(u^{(p)},v^{(p)}\) 各自删去 \(p\)。没有在 \(p\equiv3\pmod4\) 使用 (2082.3) 的域识别。

## 3. 完整排去的原有理族

在 \(p\equiv1\pmod4\)、\(3\nmid u\) 与 (2082.2) 的小 \(u\) 范围内，已得整性后，R1940 的原二进证明与 R15(2) 给：

| 原分子符号 | 平方自由 \(u\) 的必要剩余类 |
| --- | --- |
| \(U>0\) | \(u\equiv2\) 或 \(3\pmod8\) |
| \(U<0\) | \(u\equiv3\pmod8\) |

此时全局立方是给定的，所以二进论证只需 \(p\equiv1\pmod4\)，不额外要求 \(p\equiv1\pmod3\)。因此所有既约有理 \(a/b\) 满足
\[
 |a-12b|=23z^2,\qquad z\in\mathbf Z\setminus\{0\}
\]
的非 CM 原输入，对充分大 \(p\equiv1\pmod4\) 完整排除；\(b\)、原 \(K\) 与 \([t-12]\) 都可变化。更一般，两符号的每个固定平方自由
\(u\equiv1,5,6,7\pmod8,\ 3\nmid u\)，以及窗口内增长的这些 \(u\)，均被排去。负侧还排表外的 \(u\equiv2\pmod8\)。

这不是固定有理平方类 \(t-12\) 的重复：在既约分数中 \([t-12]=[\operatorname{sgn}(U)u b]\)，\(r=\operatorname{sf}b\) 无上界。已有 R2004 的变化域二次界、R1837 的全支撑乘积界，及需要非立方的 R2042，均没有给上述分子两因子同步界。一般大 \(u,v,D_K\)、其它三进输入、以及全部原非 CM 曲线的绝对一致界仍留。

## 4. 冻结来源与完整证明

六级源：1d5a12e5c1c539e4d0e3a468abaea0fc4718f4c2，blob 3b467a686f9129f319d33744de31b6c0ee973043。
双定向及消费者：20fa6e2b08c564b0bb13fc5d2f6307de55729f7d，blob 12b3fe7cc8b2884444120dca8115edd511dbe320。
主代理核对了同一物理型、三旧首槽、联合二号/W3核、两域交、去p、真实形式参数深度及原整数二进表。解析公共引理的完整证明见 [R2080](R2080-near-square-integrality-and-hecke-multiplicity-for-the-two-ramified-three-signs.md)；下附不删减两个新增源的证明。

### 附录 A：六级原角色

### The two-division sign on the directed three-division curve of an original rational cube

Let $J=t^3$ be the rational $j$-invariant of a non-CM elliptic curve over $\mathbf Q$ and let $p>37$ be an exceptional prime. Write $\varepsilon=\chi_K$ for the original Cartan sign, $D_K=|\mathrm{disc}(K)|$, $T=t-12$ and $B=t^2+12t+144$. The non-CM assumption excludes $T=0$. For $i=0,1$ form the actual quadratic character
$$
             \omega_i=\chi_T\varepsilon^i,\qquad
 S_i=\mathrm{cond}(\omega_i)/p^{\mathbf1_{p\mid\mathrm{cond}(\omega_i)}}.
$$
The trivial character has conductor one. For each $i$ any one of these conditions suffices:
$$
 \begin{split}
 &3\nmid S_i,\\
 &T>0\ \text{and }2\nmid S_i,\\
 &T<0\ \text{and }2\mid S_i .
 \end{split}                                                        \tag{1}
$$
For sufficiently large $p$, an absolute constant $c>0$ then gives
$$
 S_i\le c p^2/\log^4(2p)\Longrightarrow J\in\mathbf Z,\qquad
             S_iD_K^{3/2}\gg p^2/\log^{20}(2p).                     \tag{2}
$$
In particular, on any fixed square class $t-12\in d\mathbf Q^{\times2}$ with $3$ unramified in $\mathbf Q(\sqrt d)$, integrality holds for large $p$ and $D_K\gg_d p^{4/3}/\log^{40/3}(2p)$. The same holds for fixed $d$ satisfying one of the last two conditions of (1) with $i=0$. The first case includes $d=1$, where the tested Mordell–Weil character is $\chi_{-3}$ on one fixed original source. The constants asserting a bound for $p$ require additional control of $D_K$. R2009 already bounds $p$ for any fixed $K$ of class number greater than one. The quadratic character $\chi_T$ can differ from both original rows $\operatorname{sgn}(E[2])$ and $\operatorname{sgn}(E[2])\varepsilon$ of R1947. [Original two-division sign rows](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). [Moving Hecke matrix on those rows](../notes/2026-12-07-a-hecke-moment-matrix-for-every-positive-original-sign-row.md). [The two ramified level-three rows](../notes/2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md).

## The point and the quadratic character

Let $k=\mathbf Q(\sqrt{J-1728})$ and $L=\mathbf Q(\sqrt{-3B})$. The character of $k$ is the sign $\delta$ of the original action on $E[2]$. The original projective image at three when $J$ is a rational cube is dihedral and $L$ is its Cartan sign. On the normalization of
$$
 \big(X(2)/A_3\big)\times_j X_{\mathrm{ns}}(3)\times_j X_{\mathrm{ns}}(p)
$$
take the original point with its indicated orientations. It is rational over $H=kLK$, elementary abelian of degree at most eight. The three deck involutions $w_2,w_3,w_p$ are defined over $\mathbf Q$. The action on the chosen point is by $\delta,\chi_L,\varepsilon$, respectively. Take the character component of $(1-w_2)(1-w_3)(1+(-1)^i w_p)$ on the original point's degree-zero cuspidal difference, or multiply the point by the degree of a rational cusp divisor before subtracting it. For the Mordell–Weil group tensored with $\mathbf Q$ it is the quadratic character $\vartheta_i=\delta\chi_L\varepsilon^i$. The same calculation applies if two orientation fields coincide, since it computes the product for each element of the actual Galois group. We use
$$
   \delta\chi_L\chi_{-3}
   =\chi_{(J-1728)(-3B)(-3)}
   =\chi_{(t-12)B^2}=\chi_T .                                      \tag{3}
$$
This equality uses the same original $t$ at all three levels.

At two take the finite sign representation of $\mathrm{GL}_2(\mathbf F_2)$, the depth-zero supercuspidal type of conductor exponent two. At $p$ take $V_\mu=\operatorname{Ind}(\mu,\mu^{-1})$ with $\mu(-1)=(-1)^i$, $\mu^2\ne1$, and its genuine nonsplit-Cartan vector. At three the desired line belongs to the finite representation $\mathrm{St}_3\otimes(\eta_3\circ\det)$, $\eta_3=(\,\cdot\,/3)$. The function $\eta_3(Nz)$ on the four lines of $\mathbf F_9$ has two values $1$ and two $-1$. The determinant twist makes it invariant under the nonsplit Cartan. The normalizer involution switches its sign. Terms at two and $p$ have the indicated deck signs too. The physical form can be written
$$
 g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
 L(g\vartheta_i,1)=L((h\otimes\bar\mu)\omega_i,1).
$$
The extra fixed twist does not alter the finite sign at two or the principal type at $p$. Underlying systems $h$ come from level $4p$ or from the true Steinberg part at three of level $12p$, always with nebentype $\beta=\mu^2$. Both possibilities contain the displayed physical line at three, as checked below. [Arithmetic three-sign and cusp](../notes/2026-12-07-the-directed-three-division-torus-for-cubes-with-ramified-three-sign.md).

## When the level-$4p$ mother has positive sign

Put $a=\mathbf1_{p\mid\mathrm{cond}(\omega_i)}$, $\nu=\mu\eta_p^a$ and $\omega_0=\omega_i\eta_p^a$, where $\eta_p=(\,\cdot\,/p)$. The conductor of $\omega_0$ is $S_i$. The self-dual system to be tested is $(h\otimes\bar\nu)\omega_0$. For a level-$4p$ mother with the prescribed type at two, the local calculation of R1923 gives sign $+$ precisely when the second or third condition of (1) holds. In detail the odd-conductor table requires $\omega_i(-1)=\mu(-1)$, the even-conductor table requires $\omega_i(-1)=-\mu(-1)$, and $\omega_i(-1)=\operatorname{sgn}(T)(-1)^i$. This computation allows $p$ in the original conductor, and $3$ can divide $S_i$ in this paragraph. In the positive case the moving-index moment on $4p$ applies to this actual character $\omega_i$ without changing its proof. Its only uses of the character are the sign, its conductor, and primitivity after removal of $p$. Its leading constant is $8\pi/3$ in the full-level Petersson area normalization.

The unramified component at three of $h\otimes\bar\mu$ has finite-level-three module $1\oplus\mathrm{St}$. The determinant twist by $\chi_{-3}$ produces exactly the required $\mathrm{St}\otimes(\eta_3\circ\det)$ subspace. To compare its integral cusp coefficient, start with the scaled unramified form $f(\tau/3)$ on principal level three and project to a nontrivial frequency of the translation by one. Its appropriate first Fourier coefficient is the normalized $a_1(f)=1$, up to the fixed differential scale at three. This projection removes the trivial summand. On the four lines $\infty,0,1,2$ the target vector can be written $(1,1,-1,-1)$; both nontrivial frequencies on the three-cycle give $2$ times a third root of unity, up to sign. The two coordinate functionals on a fixed nontrivial frequency are proportional by this finite calculation, since that frequency in the finite Steinberg representation has dimension one. Transporting the ordered cusp permutes the four lines and leaves both nontrivial coefficients of this form. All frequency projectors and changes of fixed level-three marks have integral denominators supported at $2,3$. The construction does not divide by a difference of Satake parameters. In particular $a_3(f)=0$ causes no loss. The term on the remaining multiplicative neighbor at a Tate cusp starts at exponent $9$ on the principal-three parameter; it does not affect the first coefficient. The argument uses the directed-three curve: its involution acts by $-1$ on the displayed vector.

## When the level-$4p$ mother has negative sign

The first condition of (1) is now assumed, so $\omega_0$ is unramified at three. Work on level $12p$ with the same $\beta$ and the same finite sign at two. Include the full old subspace from $4p$ initially. The trivial-center system $h\otimes\bar\nu$ has a normalized involution $W_3$. On the $3$-new part it is a Steinberg representation twisted by an unramified $\lambda$, and $s=W_3=-\lambda(3)$. Inserting level three changes the global sign, relative to the level-$4p$ computation, by $s\omega_0(3)$. Its other local constants are fixed by the prescribed two and $p$ types and by $\omega_0$. Choose $s=-\omega_0(3)$. This sign gives a positive functional equation on the chosen half of the full space after twisting, with AFE scale $\sqrt3$ times the scale at $4p$. The AFE keeps all powers of three. The two degeneracy images of any $4p$ mother have identically zero central Mellin value after this twist, because the old form has negative sign and twisting is unramified at three. Every supporting eigensystem of this projected functional thus has true Steinberg type at three. The twist by $\chi_{-3}$ gives the physical type and its nonzero cusp coefficients as above.

For completeness let $K_N^{(1)}$ and $K_N^{(W)}$ denote the ordinary and exact-divisor-three Petersson kernels with nebentype $\beta$, in the full-area normalization. On the odd endpoints $m,n$ the joint projector is obtained by applying the normalized Fricke half to the two-sign kernel
$$
                 K_{12p}^{(1)}-\tfrac23 K_{6p}^{(1)} .
$$
Indeed the two projections at two are the mod-two transposition projectors of R1921, in a tower with fixed level away from two. The action at three commutes with them. The embedding, trace and degeneracy maps at two intertwine the same adelic normalizer at three. On replacing adelic representatives by classical matrices the corresponding cross terms acquire at most fixed phases: their choice can depend on which of the two raw levels is used. Thus the joint kernel has identity part one half of the displayed difference and cross part a bounded combination of $K_{12p}^{(W)}$ and $K_{6p}^{(W)}$. Neither cross term has a Petersson diagonal. For either value of $N$, its moduli satisfy $(c,3)=1$, $N/3\mid c$; the second Kloosterman argument is multiplied by $\bar3\bmod c$. The proof by the lower-right entry of the double-coset representative, and the $p$-adic two-Gauss completion, are exactly those in the two-row Petersson lemma. If even coefficients are removed, the fixed factors $2$ and $\bar3$ do not change the estimates or the bound on the exceptional zero frequency. The characteristic length is comparable to $pS_i$. [Two-sign projectors of R1921](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md). [The cross-cusp and old Mellin calculation](../notes/2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md). [Le Fourn, Proposition 12](https://arxiv.org/pdf/1506.08723).

In both sign cases, for $m=1,rs,r^2$ prime to $6pS_i$ and $m\le p^2$, the resulting moment on the supporting mothers has diagonal term
$$
 C\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m
$$
and error $O(\sqrt{m S_i}\log^2(2p)/p)$. Here $x\asymp pS_i$, with $C=8\pi/3$ in the positive-old case and $4\pi/3$ in the negative-old case. Exact-order prime-to-six degeneracies are unnecessary; for the finite-cusp existence argument any bounded set of the small characters $\mu$ can be omitted. On the positive-old case only the original old mothers are counted. On the negative-old case the true new mothers supply the whole functional.

## Denominators, heights and scope

At an original pole $q$ one has $q>p+1$ and $3p\mid v_q(\mathrm{den}\,J)$. The field $H$ is multiquadratic; at this odd $q$ it has ramification index at most two. The parameter on the full oriented source can be taken with valuation $v_q(\mathrm{den}\,J)/(6p)\ge1/2$, after an unramified extension and at most a quadratic ramifier. The three fixed physical factors contribute the nontrivial two-frequency, a three-coefficient $\pm2\zeta_3^j$, and the usual bare $p$-Mellin sum. The middle factor has just been checked for the old and new cases. The full two-level sign is the genuine nontrivial character of the two-element unipotent group. Both low factors are units at $q$. Each supporting system on the indicated quadratic component has zero rational rank by Kato and algebraicity of the conjugate central values. Its physical differential annihilates the projected torsion in cuspidal differences. The formal integration on this depth-$1/2$ disk reads exactly the first coefficient: for $n\ge2$, $n/2-v_q(n)>1/2$ at $q>p+1$. Alternatively the formal kernel over the indicated field is torsion-free. For $S_i\le c p^2/\log^4(2p)$, the moment at $m=1$ produces a support at every allowed $\mu$. On the same $q$-cusp $\gg p^{1/3}$ bare Mellin coefficients of the specified parity are nonzero modulo $q$. This contradicts their simultaneous vanishing. [Support bound on one parity](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

Suppose now that $S_iD_K^{3/2}\le c' p^2/\log^{20}(2p)$ with $c'$ sufficiently small. Integrality was just proved. Take $R=\sqrt{D_K}\log^5(2p)$ and the type of exact order $p-1$ when $i=1$, or $(p-1)/2$ when $i=0$. The Hecke matrix on the primes in $(R/2,R)$ avoids $6pS_i$. Its squared Hilbert–Schmidt error from $M_1 I$ is $O(k^2/R^2+k^2 R^2 S_i\log^4(2p)/p^2)=o(k)$, where $k\asymp R/\log R$. At least $k/2$ actual systems of this same type support the quadratic rank-zero projection. At the archimedean cusp the two and three factors are fixed nonzero units up to bounded absolute constants. The bare $p$ factor has the same nonzero conic mean square on the full exact-order orbit as for the two individual sources. The number of systems per type is $O(p)$ at either of the fixed-away-from-$p$ mother levels. Projection by the short rational Hecke correspondence and the cusp-period estimate of R2062, on this same level-$6p$ graph, therefore give
$$
                   1+h(J)\ll p^2\log^2(2p)/R .
$$
Here the two additional Linnik primes may be taken $1\bmod 6p$ in different classes modulo an auxiliary prime; their sizes are polynomial in $p$. A Frobenius sixth power fixes the cusp field and $H$ on torsion when the chosen primes are away from the ramification of $H$. More directly their squares fix the root-of-unity cusp fields for these primes and all three signs; in case a prime ramifies in $H$ its unramified Frobenius lift still squares to the identity on the abelian exponent-two field. The two Eichler–Shimura polynomials kill the whole torsion contribution, one prime treating the other's primary part; their logarithmic norm is $O(\log p)$. Applying R2065(2) on the same integral original point gives $1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))$, a contradiction. The discriminant range of this lower bound holds because the assumed product bound gives $D_K\le p^{4/3}$. [Original source, smallest period and Hecke estimate](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). [Two good Hecke operators](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). [Original lower bound](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

For example $v_3(T)=2$ gives $v_3(B)=3$, since $B=(T+18)^2+108=27(4+3(2+T/9)^2)$. Here $\delta$ ramifies at three, $L$ does not, and $\chi_T$ is unramified at three, so the first condition of (1) applies with $i=0$ even when $K$ is unramified at three. If $v_3(T)\ge3$ is odd and $K$ is unramified then the same formula makes both $B$ and $T$ have odd valuation at three. Such a point requires the appropriate dyadic sign condition in (1) for this argument. Arbitrarily large squarefree conductors in $T$ or $K$ remain outside the uniform exclusion obtained from (2).


---

### 附录 B：双定向与原分子消费者

### Two directed Cartans and both factors of the original cube numerator

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an exceptional prime, and suppose that $J=j(E)=t^3$ is a rational cube. Let $K$ denote the actual Cartan sign field at $p$, with $\varepsilon=\chi_K$, and put
$$
 T=t-12,\qquad B=t^2+12t+144,\qquad L=\mathbf Q(\sqrt{-3B}).
$$
The actual projective three-division image is dihedral and its Cartan sign is $\chi_L$. In particular $L$ is imaginary. As usual $K$ is imaginary. For an integer $m\ne0$, $\operatorname{sf}(|m|)$ denotes the positive squarefree kernel. For a quadratic conductor $D$, write $D^{(p)}=D/p^{\mathbf1_{p\mid D}}$. All thresholds below are absolute. [Original level-three action](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md).

**Two simultaneous orientation switches.** Set
$$
 \omega=\chi_{-3}\chi_L\varepsilon=\chi_B\varepsilon,\qquad
 S=\operatorname{cond}(\omega)^{(p)},\qquad D_K=|\operatorname{disc}K|.
$$
If $3\nmid S$, for all sufficiently large $p$ one has
$$
 S\le c\,p^2/\log^4(2p)\quad\Longrightarrow\quad J\in\mathbf Z,
 \qquad S D_K^{3/2}\gg p^2/\log^{20}(2p).                         \tag{1}
$$
Here $c>0$ is absolute. There is no assumption on the denominator, the intersection of $K,L$, or $p\bmod4$ in (1).

**The reduced numerator when $p\equiv1\bmod4$.** Write $t=a/b$ in lowest terms, $b>0$, and set
$$
 U=a-12b,\qquad V=a^2+12ab+144b^2,\qquad
 u=\operatorname{sf}|U|,\quad v=\operatorname{sf}V.
$$
Whenever $3\nmid u$, (1) gives
$$
 u\le c' p^2/\log^4(2p)\quad\Longrightarrow\quad b=1,             \tag{2}
$$
with no bound on the original denominator or any of its prime factors. If $b>1$ and $v_3(J)=0$, then
$$
 u\gg p^2/\log^4(2p),\qquad v\gg p^2/\log^4(2p),\qquad
 \boxed{\ D_K\gg p^4/\log^8(2p)\ }.                               \tag{3}
$$
The odd primes at least five in $v$ are all $1\bmod3$. Thus (3) constrains two disjoint sets of primes of the reduced numerator of $J-1728$.

**An excluded family with arbitrary denominators.** Still with $p\equiv1\bmod4$, let $3\nmid u$ and $u\le c'p^2/\log^4(2p)$. If $U>0$, an actual point requires $u\equiv2$ or $3\bmod8$. If $U<0$, it requires $u\equiv3\bmod8$. In particular the family of all reduced $a/b$ satisfying $|a-12b|=23n^2$ admits no such exceptional prime once $p$ is sufficiently large. Both the rational denominator $b$ and the Cartan field can vary, as can the square class of the rational number $t-12$. The same exclusion holds for either sign with every fixed squarefree $u\equiv1,5,6,7\bmod8$ coprime to three, and for growing $u$ in this range below (2). No condition about $p\bmod3$ is needed once $J=t^3$ has been specified.

## Simultaneous descent and the Mellin moment

On the normalization of $X_{\rm ns}(3)\times_j X_{\rm ns}(p)$ take the original point with both orientations. It is defined over $LK$. The two involutions $w_3,w_p$ are rational; their exponents at each Galois element are given by its actual two signs. Apply $(1-w_3)(1-w_p)$ to a rational-cuspidal multiple of the point in the Jacobian. The resulting element belongs to the $\chi_L\varepsilon$-part, including if the two fields coincide. The physical three-vector in the finite type $\mathrm{St}_3\otimes(\eta_3\circ\det)$ is $\eta_3(Nz)$, with $\eta_3=(\cdot/3)$. It is Cartan-invariant, normalizer-anti-invariant, and its two nontrivial unipotent frequencies are twice units. At $p$ use the genuine Cartan vector in $V_\mu=\mathrm{Ind}(\mu,\mu^{-1})$ for **odd** $\mu$, $\mu^2\ne1$. Hence the signs of both physical vectors agree with the two projectors. This is different from taking the $p$-normalizer-invariant vector on the singly directed three-division source.

Write $\eta_p=(\cdot/p)$, $e=\mathbf1_{p\mid\mathrm{cond}(\omega)}$, $\nu=\mu\eta_p^e$, $\omega_0=\omega\eta_p^e$. The real-valued character $\omega$ is odd, and $\omega_0$ has conductor $S$ coprime to $3p$. For $\beta=\mu^2=\nu^2$, the mothers $h$ have level $3p$ and nebentype $\beta$. The physical weight-two form and the actual rank test are
$$
 g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
 L(g\chi_L\varepsilon,1)=L((h\otimes\bar\nu)\omega_0,1).
$$
In the full mother space project to the normalized $W_3=s$ on the trivial-central-character side, where $s=-\nu(-1)\omega_0(-3)$. The level-$p$ old system, after the two twists, has sign $-\nu(-1)\omega_0(-1)=-\mu(-1)\omega(-1)=-1$. Both its degeneracy images have vanishing central Mellin value because the twist is unramified at three. The surviving contributions have true Steinberg type at three. For $\mathrm{St}\otimes\lambda$ with $\lambda$ unramified there, the local sign is $-\lambda(3)=s$ after twisting by $\bar\nu$. The coprime twist makes the global sign $-s\nu(-1)\omega_0(-3)=+1$. The Euler factor at three is retained. Twisting by $\chi_{-3}$ gives the stated physical finite type.

For $m=1,rs,r^2$, $(m,6pS)=1$, $m\le p^2$, the normalized spectral moment thus has main term $4\pi\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m$, $x=\sqrt3\,pS$, and error $O(\sqrt{mS}\log^2(2p)/p)$. Indeed the identical kernel $(K_1+s\lambda_0 K_{W_3})/2$, $|\lambda_0|=1$, and the identical twists with arbitrary coprime primitive $\omega_0$ occur in the previously proved single-directed row. Its completion, zero-frequency bound, and diagonal use only $\nu^2$, coprimality, the two just-verified signs, and $x$. None use that $\mu$ is even individually. Kato and conjugacy transfer the nonzero central values to rank zero on the actual $\chi_L\varepsilon$-part. At a pole $q>p+1$ the oriented three- and $p$-level point is on the original Tate disk. The full level-$3p$ parameter has positive integral valuation since $3p\mid-v_q(J)$; the full marking is defined after adjoining the appropriate roots of unity and Tate parameter, and the two directed fields have ramification index at most two at this odd prime (even depth $1/2$ suffices). The three-factor is a $q$-unit and the $p$-factor is the genuine bare Mellin coefficient on the same cusp. The single-parity support lemma supplies $\gg p^{1/3}$ nonzero odd coefficients there. For $S$ below the first threshold the moment at $m=1$ supplies a supporting packet for every admissible odd $\mu$, contradicting a pole. For the second bound use exact order $p-1$, $R=\sqrt{D_K}\log^5(2p)$ and the same prime Hecke matrix as in the single-directed row. Under the reverse of (1) it gives $\gg R/\log R$ supporting systems in that type, the same short correspondence bound $1+h(J)\ll p^2\log^2(2p)/R$, and the contradiction with R2065. The two commuting deck operators have bounded denominator. A torsion-killing choice of two Linnik primes $1\bmod3p$ works over $KL$ since its exponent divides two. [Full cross-cusp moment and height argument](../notes/2026-12-07-petersson-on-the-two-ramified-three-signs-of-an-original-rational-cube.md). [Single-parity support](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

## Cancellation of the denominator and the two uniform prime supports

For $p\equiv1\bmod4$, R1927 gives the square class of $K$ as $-|a^3-1728b^3|=-|U|V$, even if $b$ is very large or has many distinct prime divisors. Indeed $J=a^3/b^3$ is in lowest terms, $b=C^p$ by the denominator law and $(3,p)=1$. Since $[B]=[V]$, multiplication gives
$$
 [\omega]=[-|U|]=[-u].                                             \tag{4}
$$
Also $v_p(J-1728)=0$, since the original curve has potentially supersingular reduction and $1728$ is ordinary at $p\equiv1\bmod4$; $p$ is not a pole. Thus $p\nmid UV$. The conductor of $\omega$ is between $u$ and $4u$, with $3\nmid\mathrm{cond}(\omega)$ precisely if $3\nmid u$. This proves (2). [Original denominator and sign](R1927-original-denominator-squareclass-law-and-integral-entanglement.md).

If $v_3(J)=0$, then $a,b$ are $3$-units; $U,V$ are also $3$-units. Consequently $3$ ramifies in $L=\mathbf Q(\sqrt{-3V})$. Its singly directed conductor bound, evaluated on this same nonintegral $J$, gives $v\gg p^2/\log^4(2p)$, since $|\mathrm{disc}L|\le12v$, with $p\nmid V$. Equation (2) gives the independent bound on $u$. A common prime divisor of $U$ and $V$ divides $432b^2$, and $(U,b)=1$, so $\gcd(u,v)\mid6$. Passing from $uv$ to the fundamental discriminant of $K=\mathbf Q(\sqrt{-uv})$ costs at most this fixed square factor; this proves (3). Further, $V=N_{\mathbf Q(\sqrt{-3})/\mathbf Q}(a-12b\zeta_3)$, so an inert prime has even valuation. The bounds concern the specified single $p$, not the product of all exceptional primes. R1837 bounds that product through all pole primes and the odd contact primes; for rational cubes its $q\ge5$ support is exactly $\operatorname{rad}(b)_{(6)}u_{(6)}v_{(6)}$ (subscript $(6)$ deletes 2,3). R2004 gives a quadratic bound in $D_K$ if the two Cartan fields differ. Equations (2)–(3) remove the pole radical and separate the two coprime factors. R2042 requires a noncube. [R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md). [R2004](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [R2042](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

There is also an all-congruence consequence which does not use (4). Let $v_3(J)=0$, $J\notin\mathbf Z$ and $r=\operatorname{sf}(b)$. The sign on the original two-division and directed-three source is $[T]=[Ur]$ and is unramified at three. Its stripped conductor is at most $4r u^{(p)}$, with $p\nmid b$. The directed-three sign still has stripped conductor $\le12v^{(p)}$. Hence
$$
       r u^{(p)}\gg p^2/\log^4(2p),\quad
       v^{(p)}\gg p^2/\log^4(2p),\quad
       r(uv)^{(p)}\gg p^4/\log^8(2p).                              \tag{5}
$$
Here for positive squarefree $u,v$ a superscript $(p)$ deletes their respective $p$-part; the last expression means $r u^{(p)}v^{(p)}$. This remains valid if $p\equiv3\bmod4$ and the quadratic field identification (4) is unavailable. [Two-division sign on the directed-three source](../notes/2026-12-07-the-two-division-sign-on-the-directed-three-division-curve-of-an-original-rational-cube.md).

## Exclusion after integrality

In the range (2) one has $b=1$, hence $T=U=\pm u n^2$ with $n\in\mathbf Z_{\ne0}$. We record the dyadic computation explicitly for all $p\equiv1\bmod4$ with a specified global cube. For odd integer $t$, the true local good quadratic twist at $2$ has trace $-1$, so $K$ splits there. By R1927 its defining square class $-|t^3-1728|$ reduces to $-\operatorname{sgn}(T)t\bmod8$, giving $t\equiv-\operatorname{sgn}(T)\bmod8$. For even integer $t$, R1940 §§2–3, which require $p\equiv1\bmod4$ and $3\mid v_2J$, give $t\equiv0$ or $20\bmod32$. In the latter case its Theorem A(2) and (6) give $\operatorname{sgn}(T)=+$ since $b=1$ and $v_2J=6$. In the former case the odd squarefree representative of $|J-1728|$ is $5\operatorname{sgn}(T)\bmod8$; R15(2) forces it to be $3\bmod4$, so $\operatorname{sgn}(T)=-$. These arguments use the stipulated cube; inferring a cube from integrality would require the additional congruence at $3$. [R1940 §§2–5](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). [R15(2)](R15-ramification-splitting-and-cube-numerator.md).

For odd $t$, write $t=12+\eta u n^2$, with $\eta=\operatorname{sgn}T$. Then $u,n$ are odd and the congruence just proved gives $u\equiv3\bmod8$ for either sign. For positive $T$ and even $t$, $t\equiv20\bmod32$ forces $v_2(un^2)=3$ and $u/2\equiv1\bmod4$, hence $u\equiv2\bmod8$. For negative $T$ and even $t$, $t\equiv0\bmod32$ forces $un^2\equiv12\bmod32$, hence $u$ odd, $v_2(n)=1$, and $u\equiv3\bmod8$. This proves the family exclusion, with the original rational denominator free throughout. For the example $u=23$, the rational-squareclass family $t-12=\pm23s^2$ is only a subfamily: in lowest terms $[t-12]=[\pm23b]$, and no upper bound on $\operatorname{sf}(b)$ occurs in (2). For a local distinction, a negative numerator $U=-92m^2$ with $m$ odd and $b\equiv5\bmod8$ gives $t\equiv0\bmod32$ before any integrality argument. Thus the rational $2$-adic residue constraint by itself does not perform that last exclusion. The bounds leave open the other $3$-adic cases, unrestricted large $u,v$, and the uniform bound for all original non-CM curves.
