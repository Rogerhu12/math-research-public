# R2080 — 原有理立方的两个三歧号：近平方整性与多重 Hecke 非零

2026-12-07（台北），Astra-serre-272e3495-20261206。主代理全文核定并合并三个冻结证明源；本条只修改以下两个原始分支，不宣称全部 Serre 一致性完成。

## 1. 原对象、精确量词与结论

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 为原异常素数，\(J=j(E)=t^3\in\mathbf Q^3\)。令 \(K\) 为 **同一 \(E[p]\)** 的非分裂 Cartan 商域，\(D_K=|\operatorname{disc}K|\)；令
\[
 L=\mathbf Q\!\left(\sqrt{-3(t^2+12t+144)}\right),\qquad
 d=|\operatorname{disc}L|,\qquad d^{(p)}=d/p^{\mathbf1_{p\mid d}} .
\]
两行分别独立使用；不要求两域重合，也不要求原二分点符号域等于其中任何一个。

| 原始局部假设 | 真正测试的符号 | 本行 \(S\) |
| --- | --- | --- |
| \(3\mid D_K\) | \(\chi_K\)，原 \(p\)-定向源 | \(D_K\) |
| \(3\mid d\) | \(\chi_L\)，原三定向源 | \(d^{(p)}\) |

存在绝对常数 \(c>0\)，对所有充分大的原 \(p\)，每一适用行均满足
\[
 \boxed{\quad S\le c\,p^2/\log^4(2p)\ \Longrightarrow\ J\in\mathbf Z,\quad}
 \tag{2080.1}
\]
以及对 **所有原有理 \(J\)** 的必要条件
\[
 \boxed{\quad S\,D_K^{3/2}\gg p^2/\log^{20}(2p).\quad} \tag{2080.2}
\]
因此第一行给 \(D_K\gg p^{4/5}/\log^8(2p)\)。第二行即使 \(p\mid d\) 仍使用 \(d^{(p)}\)：整性条件可容实际 \(d\) 到近 \(p^3\) 的范围，但绝不能将同一个未剥 \(p\) 的 \(d\) 偷换进结论再声称同强度。本条不限制原分母或原二号；结论中的整性是证明所得。

## 2. 支持系统、物理线与解析预算

第一行使用 \(X_{\rm ns}^{+}(3)\times_jX_{\rm ns}(p)\) 的原 \(K\)-点，投到 \(p\)-取向反变部分。其三处有限型是经 \(S_4\to S_3\) 的二维标准型，\(p\) 处用所有非退化奇主系列 \(\mu\)。将固定 \(\chi_{-3}\) 扭移到测试字符后，母空间为 \(9p\)，角色 \(\beta=\mu^2\)，真正二次测试导子是 \(D_K/3\)。在 \(z=3\tau\) 坐标，\(V_4\) 投影配合非平凡三次平移频率恰取所需有限标准型；核为
\[
 (K_1+3uK_{W_9})/4
\]
在相合频率上的限制，\(|u|=1\)。只有恒等尖带对角主项。全 Fricke 符号为正，两处 Euler 因子均为一。

第二行使用 \(X_{\rm ns}(3)\times_jX_{\rm ns}^{+}(p)\) 的原 \(L\)-点，投到三取向反变部分。三处实际物理型是
\(\mathrm{St}\otimes(\eta_3\circ\det)\)，\(p\) 处用偶主系列。先移出 \(\chi_{-3}\)，再在 \(p\mid d\) 时将 \(\eta_p\) 吸收到 \(\nu=\mu\eta_p\)；这是测试扭移，**不改变物理 \(\mu\) 的偶性**。母层 \(3p\) 的正确 \(W_3\) 半空间有正函数方程，而来自 \(p\) 层的两个旧退化像在中央点逐个为零。故半核 \((K_1+suK_{W_3})/2\) 的非零主项确实由三处 Steinberg 新系统支持。AFE 保留全部三次幂系数，未丢其 Euler 因子。

对 \(m=1,rs,r^2\)、\((m,6pS)=1\)、\(m\le p^2\)，两个真实谱矩分别有
\[
 M_m=C\,\overline{\nu(m)}\omega_0(m)
           e^{-2\pi m/x}/\sqrt m
       +O\!\left(\sqrt{mS}\log^2(2p)/p\right),
 \quad x\asymp pS,
 \tag{2080.3}
\]
其中第一行 \(C=2\pi\)、第二行 \(C=4\pi\)，均在全母空间面积规范下。交尖模数满足 \(p\mid c,(c,Q)=1\)、\(Q=3,9\)，第二 Kloosterman 指标只乘 \(\bar Q\)。带 nebentype 的余因子由双陪集代表的右下元直接确定，模 \(p\) 为固定单位乘 \(\beta(D)\) 或其共轭。非 \(p\) Gauss 完成、\(p^v\) 的两 Gauss 和、真实零频周期与 \(m=r^2\) 的 gcd 尾均在下附强谱证明中完整给出。交尖无对角项；无额外随 \(p\) 增长的角色导子损失。

在 \(m=1\)，小 \(S\) 使每个允许的 \(\mu\) 都有真正中央值非零系统。在同一原极点 \(q>p+1\)，真实三物理线的两个非平凡加性频率均是单位；固定奇偶的 \(p\)-Mellin 支撑至少 \(\gg p^{1/3}\)。原分母律给 \(3p\mid v_q(\operatorname{den}J)\)，秩零投影与形式积分因此排去全部非整点，得到 (2080.1)。

若反设 (2080.2) 的左端过小，先由 (2080.1) 得整性，再取
\[
 R=\sqrt{D_K}\log^5(2p),\qquad r\in(R/2,R).
\]
第一行固定确阶 \(p-1\)，第二行固定确阶 \((p-1)/2\)。由 (2080.3) 和 Hecke 乘法，真实矩阵与 \(M_1I\) 的平方 Hilbert–Schmidt 距离为
\[
 O\!\left(k^2/R^2+k^2R^2S\log^4(2p)/p^2\right)=o(k),
 \qquad k\asymp R/\log R .
\]
不借中央权重的正性即可推出至少 \(k/2\) 个不同支持系统。下附两个原源的短有理 Hecke 整格、真正非零首槽、两个杀挠算子及全源最短周期给
\[
 1+h(J)\ll p^2\log^2(2p)/R.
\]
这与 [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 在 **同一已整原点** 的
\[
 1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))
\]
矛盾。取所需小绝对常数并加大绝对起点即可得到 (2080.2)。

## 3. 去重与未覆盖量词

三处局部物理线及原定向点的两个 toric 证明原先只有较小的整性窗；本条把它们作为原源、积分标架和复端短格的完整证明附录保存，**不另立新编号重计较弱数值结论**。新增加的是两个原三歧号的近平方 \(S\) 整性窗，以及随原 \(D_K\) 变化的矩阵必要界。已有固定 \(K\)、重合三商、特殊二号或固定原六级族被旧结果排除的部分仍按旧条目处理。

(2080.2) 是必要下界；它不提供变化 \(D_K,d\) 的上界。两个三号均未歧且没有其它适配输入，或真实 \(S\) 超窗，仍须继续处理。全文与 [open.md](../open.md)、[GAPS.md](../GAPS.md) 的原完成量词一致。

## 4. 冻结证明与根审依据

- 强谱源：de3db4942ec325806048da58e5f5180b3069db17，blob 44bd27833f3c9e3856994d3ed4bfdee3a023307f。
- 原 \(p\)-定向源：c5636802e64716eefaf01cebf6588ebe9521cf7d，blob 241216497c20dc6ae267ea8bda9791898363beea。
- 原三定向源：41a121fba262cf5e4367edd39e174ee70414bffa，blob 0f6365f552fe2d1085826a6ef024a4f00955a61a。

三份正文均全文根审；Le Fourn Proposition 12 的交尖双陪集及 Lemma 6 的全空间 Mellin/旧像恒等式已直接核读原文。带 \(\beta\) 的交尖相位由原代表矩阵另行推导。移动指标的平方自由 nebentype 尾与双 Gauss 零频沿 [R2078](R2078-hecke-moment-multiplicity-and-the-four-fifths-original-sign-discriminant-bound.md)，并已直接核 KMV (3.5)、Carmichael–Kimmel Lemma 2.5。下附保留完整数学证明，链接按本结果目录调整。

---

## 附录 A：近平方强谱证明全文

### Petersson on the two ramified three-signs of an original rational cube

Let $E/\mathbf Q$ be non-CM with exceptional prime $p>37$, $J=j(E)=t^3$ rational, $K$ the original nonsplit-Cartan sign at $p$, and $L=\mathbf Q(\sqrt{-3(t^2+12t+144)})$ its original sign at $3$. Write $D_K=|\mathrm{disc}\,K|$, $d=|\mathrm{disc}\,L|$, $d^{(p)}=d/p^{\mathbf1_{p\mid d}}$. Independently take either of the following rows:
$$
\begin{array}{c|c|c}
  \text{ramification hypothesis}&\text{twisting sign}&S\\ \hline
 3\mid D_K&\chi_K&D_K\\
 3\mid d&\chi_L&d^{(p)} .
\end{array}
$$
For both rows there is an absolute $c>0$ such that all sufficiently large original $p$ satisfy
$$
 S\le c p^2/\log^4(2p)\quad\Longrightarrow\quad J\in\mathbf Z,\qquad
            S D_K^{3/2}\gg p^2/\log^{20}(2p).                       \tag{1}
$$
In the first row this gives $D_K\gg p^{4/5}/\log^8(2p)$. In the second it keeps the stripped factor $d^{(p)}$ throughout. The two previously established definite-period constructions on these sources also treat the place $p$ via honest unramified or ramified tori. The present proof uses the spectral trace of the *same* source, including the level-three oldforms where appropriate, and extends integrality uniformly to the near-square range. [Directed $p$ source](../notes/2026-12-07-the-original-cartan-torus-for-rational-cubes-with-three-ramified.md). [Directed $3$ source](../notes/2026-12-07-the-directed-three-division-torus-for-cubes-with-ramified-three-sign.md).

## The cross-cusp kernel and the moving moment

We use the notation and the proof of the moving-index Petersson estimate for the original two-division sign rows. At level $N=Qp$, $Q=3$ or $9$, the nebentype $\beta$ is supported at $p$. For an exact-divisor involution $W_Q$ we may normalize the classical slash by a constant of absolute value one. For a trivial-center newform $h\otimes\bar\nu$ with $\nu^2=\beta$, prime to the conductor at $3$, the normalized involution on $h$ intertwines with $W_Q$ on $h\otimes\bar\nu$. The constant is fixed by the twisting character and chosen representative: adelically the twist multiplies the local normalizer by the value on its determinant; at the other primes the chosen normalizer units act by the fixed nebentype. This holds on degeneracy images too. We only need the absolute value of the cross-cusp coefficient.

In Le Fourn's expansion of this kernel the moduli are $p\mid c$, $(c,Q)=1$. The Bessel denominator is $c\sqrt Q$, and the Kloosterman sum is $S_{\beta_0}(m,n\bar Q;c)$ times one fixed unit. Indeed write a representative of $\Gamma_0(N)W_Q$ as $Q^{-1/2}\left(\begin{smallmatrix}QA&B\\NC&QD\end{smallmatrix}\right)$ and the fixed representative with entries $A_0,B_0,C_0,D_0$. Here $c=(N/Q)C$ and $QAD\equiv1\bmod c$. On multiplying by the inverse of the fixed representative the lower-right entry of the resulting element of $\Gamma_0(N)$ reduces modulo $p$ to $QDA_0$. Therefore the extra nebentype is a fixed unit times $\beta(D)$ or its conjugate, giving exactly the single unit-character in Le Fourn's untwisted enumeration. The same factors can be read from the general two-cusp Petersson formula. There is no delta term for $W_Q$, since $\infty$ and its $Q$-Atkin–Lehner cusp are inequivalent when $Q>1$. [Le Fourn, Proposition 12 and its double-coset proof](https://arxiv.org/pdf/1506.08723). [Kowalski–Michel–VanderKam (3.5)](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf).

For a raw mother-level moment with $m=1,rs,r^2$ coprime to $6pS$, the identity kernel or this cross-cusp kernel has error
$$
               O(\sqrt{mS}\log^2(2p)/p),\qquad S\le p^2 .             \tag{2}
$$
Here and below $r,s$ are primes, not ramification indices. To see this, the primitive quadratic conductor after stripping $p$ and possibly absorbing $\chi_{-3}$ divides $3S$, coprime to $p$; an exclusion $3\nmid n$ is effected by subtracting the multiples of three. A restriction $n\equiv m\bmod3$, for units $m,n$, is in addition the half-sum of the trivial and quadratic residue characters. There are only a bounded number of completed sums, with $k=1$ or $3$, and at the cross cusp the second Kloosterman index is multiplied by the unit $\bar Q\bmod c$. Write $c=p^v b$. The prime-to-$p$ complete sum is bounded by $b\sqrt{3S}$ by the elementary Gauss congruence; at $p$ two Gauss sums for $v\ge2$ or the fixed-conductor Kummer–additive estimate for $v=1$ give $O(p^v)$, since $p\nmid m$. A zero frequency requires $v=1$ and $b/(b,k)$ equal to the actual primitive quadratic conductor of this term. As the other Kloosterman parameter is a unit times $k$, the normalized exceptional mean is $O(1)$ by the two primitive Gauss sums, with at most three lifts attached to the possible fixed factor $3$. The Bessel variation is $O(\sqrt m/c)$ and $\tau(m)\le4$ pays the moving-gcd Weil tail. This is the proof of (2) from the cited lemma, unchanged by the bounded $Q$. The true AFE scales are comparable to $pS$ in each row, so its exceptional mean contributes $O(\sqrt m/(pS))$ up to absolute constants. [Moving-index estimate and exceptional zero frequency](../notes/2026-12-07-a-hecke-moment-matrix-for-every-positive-original-sign-row.md).

## First row: the finite cuspidal standard representation

Use the source with normalizer at three and directed Cartan at $p$. Its original point is defined over $K$, conjugate to its $p$-orientation switch. Use every odd $\mu:\mathbf F_p^\times\longrightarrow\mathbf C^\times$ with $\mu^2\ne1$ and $\beta=\mu^2$. At three take the finite two-dimensional standard type through $S_4\to S_3$, hence depth-zero supercuspidal. Its twist by $\chi_{-3}$ is the same local type, as the sign twist of the standard representation of $S_3$ is isomorphic to itself. Globally write the physical system $g=\tilde g\otimes\chi_{-3}$ with $\tilde g=h\otimes\bar\mu$. Then
$$
               L(g\otimes\chi_K,1)=L((h\otimes\bar\mu)\omega,1),
                \qquad \omega=\chi_{-3}\chi_K .
$$
The character $\omega$ is real and unramified at $3p$: at three both ramified quadratic characters have the same restriction to the units, and $p$ is unramified in $K$. Its conductor is $D_K/3$. The mother forms $h$ have level $9p$, nebentype $\beta$. For $\tilde g$, $W_9=+$ as below and $W_{p^2}=\mu(-1)=-$. Its base root number is $+$, preserved by the real coprime twist of the square level. All local $3,p$ Euler factors of the twisted system are one. The positive AFE therefore sums $2\omega(n)\bar\mu(n)a_n(h)e^{-2\pi n/x}/n$ with $x=3p\,\mathrm{cond}(\omega)$. If a coefficient is not prime to $3p$, it contributes zero.

Here the precise kernel on the mother space matters. Change variables $z=3\tau$; modulo scalars at $3$ the group for $\Gamma_0(9p)$ is the principal level-three subgroup in $\Gamma_0(p)$. The nebentype extends by $\beta(d)$ to the latter group; normalize the slash by this character to obtain the unitary geometric $A_4$ action. Let $T$ be translation by $1/3$ in the $\tau$ variable. The Klein group $V_4$ fixes the two nontrivial $A_4/V_4$ characters coming from the stated finite standard type. Conversely those are precisely the nontrivial one-dimensional types of $A_4$; the ordinary and its determinant-twisted Steinberg types restrict to the irreducible three-dimensional $A_4$ type, and spherical oldvectors restrict as $1\oplus\mathrm{St}$. Thus on Fourier functionals of indices prime to $3$, which annihilate the trivial $A_4$ part by their $T$-eigenvalue, $P_{V_4}$ is precisely the desired cuspidal-type projection. Equivalently the newforms of that type span these coefficient kernels: levels $p$ and $3p$ or their quadratic twists at three give only the trivial and three-dimensional geometric types. Other conductor-two supercuspidals with unramified central character would have to be depth zero as well; modulo scalar and unramified twist there is just the faithful quartic orbit of $\mathbf F_9^\times/\mathbf F_3^\times$.

In this coordinate $W_9$ modulo $3$ is a double transposition: its representative is $\left(\begin{smallmatrix}3A&B\\pC&3D\end{smallmatrix}\right)$ of determinant one. Its three $T$-conjugates are all the nonidentity elements of $V_4$. For trivial central character they act as $+1$ on the indicated type, proving the Fricke sign above. Since the projection commutes with $T$, its $(m,n)$ coefficient is zero for $n\not\equiv m\bmod 3$. When $n\equiv m\bmod3$ the two Fourier phases from $T$ cancel, so this coefficient is precisely
$$
                  (K_1+3u K_{W_9})/4,\qquad |u|=1
$$
for the raw slash normalization. In particular the delta term is one quarter of the ordinary delta. The argument uses the actual projectors and includes the normalization of the two nontrivial frequencies; it does not assert that an individual newform has zero coefficients on the other unit class. The completed moment is consequently
$$
 \sum_h\frac{\overline{\lambda_h(m)}L(g\chi_K,1)}{\|h\|^2}
   =2\pi\,\bar\mu(m)\omega(m)e^{-2\pi m/x}/\sqrt m
     +O(\sqrt{mS}\log^2(2p)/p).                                    \tag{3}
$$
Twisting by the fixed $\chi_{-3}$ permutes true Hecke systems in the finite standard type and leaves the principal type at $p$. It is an identity of global systems followed by a coefficient test on the original directed point.

## Second row: cancellation to the true Steinberg type at three

Now use the directed Cartan at three and the normalizer at $p$, with original point $x\in Y(L)$ and conjugate $w_3x$. For the physical $g$ take the finite type $\mathrm{St}\otimes(\eta_3\circ\det)$ at three and even principal type $\mu$ with $\mu^2\ne1$ at $p$. The physical $3$-vector $\eta_3(Nz)$ is anti-invariant and the $p$-vector is normalizer-invariant. The local calculation in the directed-source proof gives $L_3=\mathbf Q_3(\sqrt{-3})$. Put $\omega'=\chi_L\chi_{-3}$, a real quadratic character unramified at three. Write $b=\mathbf1_{p\mid d}$, $\omega_0=\omega'\eta_p^b$, $\nu=\mu\eta_p^b$, so $\nu^2=\beta=\mu^2$, $\nu$ is nontrivial and $\mathrm{cond}(\omega_0)=d^{(p)}/3$. The newforms to be supplied have
$$
       g=(h\otimes\bar\mu)\otimes\chi_{-3},\qquad
       L(g\chi_L,1)=L((h\otimes\bar\nu)\omega_0,1).
$$
Here $h$ has level $3p$ and true Steinberg type at three. The twist by $\chi_{-3}$ returns **exactly** the physical finite type at three. The unramified global value of that twisting character at $p$ does not change the physical principal type.

Start with the full space of level $3p$ and character $\beta$ and transfer the normalized $W_3$ to the trivial-center space after twisting by $\bar\nu$. At $p$ every form has true level $p$ since $\beta$ is primitive there; after twisting, the distinct ramified pair has $W_{p^2}=\nu(-1)$. Choose the $W_3=s$ eigenspace on the trivial-center side with $s=-\nu(-1)\omega_0(-3)$ and pull it back. On that full space after the coprime quadratic twist the global Fricke equation has sign $+$, giving the positive AFE with scale $x=\sqrt3 p\,\mathrm{cond}(\omega_0)$. It includes every $3$-power coefficient: this is the true Steinberg local Euler factor. This AFE is the Mellin identity on the chosen eigenspace, including its two degeneracy images from level $p$.

Those old images have central value exactly zero. Indeed the underlying trivial-center form of level $p^2$ has global sign $-\nu(-1)$. After twisting by $\omega_0$ the sign is $-\nu(-1)\omega_0(-1)=-\mu(-1)\omega'(-1)=-1$. Each old degeneracy $f(z)$ or $f(3z)$ therefore has vanishing central value, also after multiplication by its fixed twisting factor at three. Their full linear span contributes zero to the spectral moment, even though some vectors there belong to the chosen $W_3$ eigenspace on level $3p^2$. Exact Steinberg newforms that survive can be normalized in the usual way. Using the half-projector $(K_1+s u K_{W_3})/2$, $|u|=1$, yields
$$
 \sum_{h\ {\rm new,\ chosen}}\frac{\overline{\lambda_h(m)}L(g\chi_L,1)}{\|h\|^2}
 =4\pi\,\bar\nu(m)\omega_0(m)e^{-2\pi m/x}/\sqrt m
       +O(\sqrt{mS}\log^2(2p)/p).                                  \tag{4}
$$
The sum on the left retains the true new systems of the chosen sign, as the old spectra vanished before interpreting the moment. The constant is nonzero and the estimate is uniform even when $p$ divides $d$.

## Consumption on the two original sources

For every allowed $\mu^2\ne1$, equations (3) and (4) at $m=1$ supply a true supporting $g$ when $S\le c p^2/\log^4(2p)$, with small absolute $c$. The original anti-invariant Mordell–Weil image is torsion by Kato, using $g\chi_K$ or $g\chi_L$ as indicated. At a pole $q$ of $J$ one has $q>p+1$ and $3p\mid v_q(\mathrm{den}\,J)$. The physical three-mark has a unit coefficient in both primitive additive frequencies and the normalized $p$-coefficient is the bare Mellin sum at this same cusp. The single-parity support lemma supplies $\gg p^{1/3}$ coefficients nonzero modulo $q$, in particular at least one even or odd $\mu$ beyond the two omitted small orders. The unramified formal comparison in the corresponding directed-source proof gives a contradiction. This proves integrality. [Single-parity lemma](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

For the second assertion assume its reverse with a small constant. Thus $S\le c p^2/\log^4(2p)$, already giving integral $J$. Use the exact order $p-1$ for the first row and $(p-1)/2$ for the second. Set $R=\sqrt{D_K}\log^5(2p)$. On the primes $r\in(R/2,R)$ away from $6pS$, $k\asymp R/\log R$. The Hermitian matrix with entries $\sum L_h\lambda_h(r)\overline{\lambda_h(s)}/\|h\|^2$ has $M_1$ on its diagonal in addition to the $rs$ and $r^2$ terms of (3) or (4). Its squared Hilbert–Schmidt error from $M_1 I$ is $O(k^2/R^2+k^2R^2S\log^4(2p)/p^2)=o(k)$. At least $k/2$ distinct systems therefore have genuinely nonzero central value. The two original directed-source proofs apply the same rational, saturated Hecke projection and cusp estimate to these systems at a conjugate of the true first archimedean coefficient. The resulting $1+h(J)\ll p^2\log^2(2p)/R$ contradicts R2065's original $1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))$. This proves (1). No choice of the sign field at one level has been substituted for the other.


---

## 附录 B：原 p 定向点、物理线及复端证明全文

### A period on the original Cartan field for rational cubes with three ramified

Let $E/\mathbf Q$ be non-CM, let $p>37$ be exceptional, and write $K$ for the original nonsplit-Cartan sign field and $D=|\operatorname{disc}K|$. Suppose $3\mid D$ and $J=j(E)=t^3$ with $t\in\mathbf Q$. For each $\epsilon>0$ and all sufficiently large $p$ one has
$$
                    D>p^{4/5-\epsilon}.
$$
Separately, $D\le p^{4/3-\epsilon}$ implies that $J$ is integral. Both statements allow an arbitrary original denominator. There is no hypothesis on the original two-division or four-division field, or on equality to the mod-three normalizer sign. By R15(1.1) the ramification of $3$ forces $p\equiv2\bmod3$. R2055 already excluded $K=\mathbf Q(\sqrt{-3})$ on all rational cubes, and R2004 gives $p^2<44d$ on the $p\equiv1\bmod4$, unequal-sign subcase, where $K=\mathbf Q(\sqrt{-d})$. The assertion here also treats $p\equiv11\bmod12$ and a varying $K$. Constants involving the quadratic class-number lower bound may be ineffective. [R15](R15-ramification-splitting-and-cube-numerator.md). [R2004](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [R2055](R2055-an-absolute-prime-bound-for-all-original-eisenstein-rational-cubes.md).

## The rational three-marking and the original directed point

On the full arithmetic level $3p$ take $N_{\rm ns}(3)$ and the **directed** nonsplit Cartan $C$ at $p$. The determinant is full. The normalization $X$ of $X_{\rm ns}^+(3)\times_j X_{\rm ns}(p)$ is connected, has width $3p$ at its cusps, and has genus and $j$-degree $O(p^2)$. The first factor has coordinate $t$ with $t^3=j$. There is therefore an actual $x\in X(K)$, with conjugate $wx$ for the $p$-orientation involution $w$ over $\mathbf Q$.

Use weight-two newforms $g$ with trivial central character, finite cuspidal standard type at $3$ (the two-dimensional standard representation through the partition quotient $S_4\longrightarrow S_3$) and principal type $V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})$ at $p$, for $\alpha^2\ne1$. Their level is $9p^2$. At $3$ the local normalizer maps to a transposition subgroup of the partition quotient. The line it fixes has nonzero projections to both nontrivial $U_3$ frequencies. These coefficients in the standard model are units away from $2,3$: the transposition exchanges the two $C_3$ eigenlines, and an invariant vector is their sum after a cube-root scaling. At $p$ the physical vector is $C$-fixed and $w$ acts on it by $\alpha(-1)$, as one sees by field conjugation in the norm-form model of the fixed vector. Thus for odd $\alpha$ the image of $x-wx$ is in the actual $\chi_K$-part over $K$. The full arithmetic level realizes the usual rational Hecke systems with multiplicity given by their local invariant spaces. In particular each chosen $g$ requires the central value of $g\chi_K$. Twisting $g$ by the mod-three quadratic character, if it gives a different global system, is a different Hecke summand. We retain the normalizer-invariant line at $3$ on the $\mathbf Q$-model throughout.

## The original torus and the exact sign of the reverse embedding at three

Embed $K$ in the rational quaternion algebra $B$ ramified at $3,\infty$, and choose an optimal embedding of $\mathcal O_K$ into a fixed maximal order $\mathcal O$ there. Local embeddings exist since $3$ ramifies in $K$, and the maximal orders are conjugate: in the model $B=M+Mj_0$, $M=\mathbf Q(\sqrt{-3})$, $j_0^2=-1$, the order $\mathcal O_M+\mathcal O_Mj_0$ is Euclidean of class number one. Its projective unit group has order six. The model $M$ proves the class number assertion; the torus integrated in this proof is $K$.

At $3$ select a faithful character $\xi$ of $\mathbf F_9^\times/\mathbf F_3^\times$ on $\mathcal O_3^\times$ inflated from the residue division order. The integral units of the ramified $K_3$ reduce to $\mathbf F_3^\times$, so this vector can be used in the **trivial-character** torus period. We integrate over the complete idele class quotient; it includes the ideals above $3$. In particular a ramified uniformizer of $K_3$ is not arbitrarily removed from the period. The corresponding JL type is the stated finite cuspidal standard representation. At the inert $p$, choose the vector fixed by the torus of this embedding of $K_p$ in $V_\alpha$. At all other places use the spherical test vector. In the class-number-one definite model the Riesz vector is a sum over $\operatorname{Pic}\mathcal O_K$ and left units, with the corresponding frames transporting $\xi$ and the $p$-fixed vector. There is no class-character weight. Torus units stabilize the local vectors; this includes global units in the exceptional small quadratic fields.

Take integral axes given by the images of $m=\sqrt{-D}$; for conductor $r$, use $rm$. Their norms are $Dr^2$. Coincident oriented embeddings identify their ideal class, up to a bounded unit stabilizer, by the centralizer $K^\times$ and optimality of the local orders. Suppose two terms in a column give *opposite* axes. Write their idele representatives in frames $a_i y=\beta_i k_i$ as in the class-number-one expansion, with $y_3=y_p=1$ and the $3,p$ components of each $k_i$ units. Frame comparison at $3$ then gives a unit $h\in\mathcal O_3^\times$ with $hmh^{-1}=-m$ (with the inverse convention one takes $h^{-1}$). As $v_3(D)=1$, $m$ is a uniformizer of the local quaternion division algebra, and conjugation by $m$ induces $z\mapsto z^3$ on its residue field. The exact characteristic-zero comparison implies
$$
             \bar h/\bar h^3=-1,\qquad \bar h^2=-1.
$$
Thus $\bar h$ represents the unique order-two class in $\mathbf F_9^\times/\mathbf F_3^\times$ and $\xi(h)=-1$. This argument applies to every actual opposite pair in every column, since the auxiliary conductors are prime to $3$. At $p$ the comparison is in the nontrivial coset of the nonsplit torus normalizer, hence acts on the torus-fixed line by $\alpha(-1)$. At the spherical places the scalar is one. Consequently all opposite terms agree for **odd** $\alpha$. There is no need to suppose that an opposite representative exists for every embedding. Each oriented axis has bounded multiplicity and positive mass in the resulting diagonal; opposite pairs can only add to it. This local computation at the ramified place is essential for a real torus character. [Definite order and finite types](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md).

## Uniform count over odd principal types

Put $S=\sqrt D$. For every prime $r\nmid 3pD$ the vertical column of conductor $r$ is in the Hecke span of the original vector $W_1$. For an inert prime it is $T_r W_1$ up to the normalization of Haar measure; for a split prime subtract the two horizontal translates of the torus class, which are both $W_1$ because the class character is trivial. At the fixed split vertex the order units act transitively on the $r-1$ remaining lines, with the order-$r$ unit stabilizer. This gives the full class column and allows **all** primes in $[R/2,R]$ not dividing $3pD$. No uniform prime-distribution theorem for splitting in a varying quadratic field is required. The unamplified argument uses $r=s=1$.

For the applications all parameters are polynomial in $p$. The class-number formula for orders and Siegel's quadratic bound give $h_r=Sr\,p^{o(1)}$, with two-sided $p^{o(1)}$ factors and bounded discriminants handled directly. Write $T_0=Drs$. Equal or opposite normalized axes in columns $r,s$ modulo $p$ give $p^2\mid\operatorname{Nrd}(sX_i\mp rX_j)$, hence $p^2\mid 2T_0\mp\operatorname{Trd}(X_i\bar X_j)$. When $4DR^2<p^2$ the trace bound forces *true* parallel axes. Distinct conductors have different optimal multiplier orders, hence no such pairs across their columns. On a single column the contribution of all parallel terms is $\asymp h_r$, positive for odd $\alpha$ by the sign just proved, and independent of that odd $\alpha$.

For the remaining pairs let $m_v$ count a fixed trace residue. The binary-representation bound in the fixed ternary lattice $\mathcal O^0$ gives
$$
                  \sum_v m_v^2\ll p^{o(1)}(T_0+T_0^2/p).
$$
Indeed the norms are $Dr^2,Ds^2$, the integral pairing $t$ lies in $[-2T_0,2T_0]$, and each independent fixed pairing has $\ll p^{o(1)}\max\{u:u^2\mid\gcd(Dr^2,Ds^2,t)\}$ representatives up to bounded unit factors. Sum over the square divisors, and use $O(1+T_0/(pu^2))$ candidates in one residue, $O(1+T_0/u^2)$ in all residues and $u^2\le T_0$. Divisor Cauchy gives the claimed bound. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

On $\mathrm{PGL}_2(\mathbf F_p)$ the torus projection of the off-diagonal group-algebra element is supported on double cosets of size $\gg p^2$, each determining the pairing residue up to sign. The coefficients are the actual unit phases from $\xi$ and are independent of $\alpha$. The squared normalized group-algebra norm is $\ll p^{-2}\sum m_v^2$. Finite Plancherel and $\dim V_\alpha=p+1$ bound the squared Gram error normalized by the two positive masses, averaged over any odd order family of size $p^{1-o(1)}$, by
$$
                     p^{o(1)}(p^{-1}+DR^2/p^2).
$$
For $r=s=1$, summing over all odd characters gives at most $p^{o(1)}(1+D/p)$ zero columns, including the possible low character. For amplification take all characters of exact order $p-1$, which are odd. When $R/p+DR^3/p^2\le p^{-c}$ for fixed $c>0$, polynomially growing $R$ has $\gg R/\log p$ eligible primes. Summing over pairs shows that the mean squared Hilbert–Schmidt distance to the identity is $o(R/\log p)$, so some type in the orbit has Gram rank $\gg R/\log p$. The Hecke-span description gives at least that many different supporting eigensystems of this exact type. [R2070 §§VII–VIII](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md). [Varying discriminant, split-prime Hecke columns](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md).

A nonzero torus component now gives, by Waldspurger and JL,
$$
                        L(g_K,1)=L(g,1)L(g\chi_K,1)\ne0.
$$
Kato's rank-zero implication applies to $g\chi_K$ and its rational conjugates. Hence the entire corresponding anti-invariant Mordell–Weil summand over $K$ is finite. Analytic nonvanishing is proved on each supporting eigensystem, rather than inferred from the sign. [Kato, Theorems 14.2(2), 14.3 and §15](https://www.numdam.org/item/AST_2004__295__117_0/).

## Integrality and the archimedean obstruction

At a pole $q$ of $J$ one has $q>p+1$, $3p\mid v_q(\operatorname{den}J)$ by the rational cube and R2, and $K$ is unramified there by the original Cartan sign criterion at a potentially multiplicative place. The $3p$-cusp parameter has valuation at least one in an unramified field. For every good odd system the image of $(1-w)(x-c)$ for the specializing cusp $c$ is torsion in the unramified formal kernel, hence zero. The primitive coefficient at three is a unit and $1-w$ acts by two. At $p$ the same physical torus-fixed vector yields, for all these systems at this fixed cusp, the odd Mellin transform of
$$
    F(v)=\sum_{x^2=d+v}\zeta_p^{a x},\qquad
    d\in\mathbf F_p^\times\text{ nonsquare},\quad a\ne0 .
$$
The single-parity finite-place lemma for this bare sum gives at least $c p^{1/3}$ nonzero coefficients of **each** parity. In Gauss coordinates they give $\psi(Ct+B/t)\pm\psi(-Ct-B/t)$; the same dilation identity and the finite Möbius commutator rank lower bound hold for either sign. Thus the upper bound $p^{o(1)}(1+D/p)$ for the missing odd types forbids a pole if $D\le p^{4/3-\epsilon}$. [Two Cartan orientations at a pole](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

Finally assume $D\le p^{4/5-\epsilon}$ with $0<\epsilon<4/5$, and choose $R=p^{\epsilon/4}\sqrt D$. Then
$$
              DR^3/p^2=D^{5/2}p^{-2+3\epsilon/4}
                        \le p^{-7\epsilon/4},\qquad R/p\le p^{-c_\epsilon}.
$$
Separation $4DR^2<p^2$ follows as well. The large exact order gives $k_0\gg R/\log p$ good systems; at the actual archimedean cusp R2070's conic mean square gives a conjugate $\alpha$ with $|S_\alpha|\gg\sqrt p$, to which the good systems transport by conjugation. Its fixed three-marking coefficient and $1-w$ are nonzero. The short integral source correspondence $T$ of R2062 §§V–VII isolates a good rational image and a visible system at that type, with $\log(2+\|T\|)\ll(p/k_0)\log(2p)$. The number of systems of a fixed type is $O(p)$ by the nebentypus twist down to level $9p$.

The point $T(x-wx)$ is torsion over $K$ and $T(c-wc)$ is torsion over the cyclotomic cusp field. Apply the two good Hecke annihilators of exponent $e=2$ from the bare two-division proof: two distinct Linnik primes $r_i\equiv1\bmod3p$ are obtained by imposing the two different odd classes modulo $4$. The Eichler–Shimura recurrence kills the entire combined torsion at logarithmic cost $O(\log p)$ and does not kill a complex eigensystem. The resulting source Abel–Jacobi integral is a genuine period. The shortest-period bound $\gg (3p)^{-6}$, the visible first term and the polynomial tail bound yield
$$
                   1+\log^+|J|\ll p^2\log^2(2p)/R .
$$
Integrality has already been proved. The original-field comparison R2065(2) gives instead $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$, contradicting the choice of $R$. This proves the claimed exclusion. [Two Hecke annihilators](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). [R2062](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). [R2065(2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).


---

## 附录 C：原三定向点、物理线及复端证明全文

### The directed three-division marking of a rational cube when its sign ramifies at three

Let $E/\mathbf Q$ be non-CM with exceptional prime $p>37$, let $K$ be its original nonsplit-Cartan sign field at $p$, and put $D_K=|\mathrm{disc}(K)|$. Suppose $J=j(E)=t^3$ with $t\in\mathbf Q$ and define
$$
 B=t^2+12t+144,\qquad L=\mathbf Q(\sqrt{-3B}),\qquad d=|\mathrm{disc}(L)|.
$$
Here $L$ is the original nonsplit-Cartan sign at **three**. Assume $3\mid d$. For every fixed $\epsilon>0$ and all sufficiently large $p$ the following assertions hold.

* If $p\nmid d$ and $d\le p^{4/3-\epsilon}$, or if $p\mid d$ and $d\le p^{2-\epsilon}$, then $J$ is integral.
* If $J$ is integral, then $dD_K^{3/2}>p^{2-\epsilon}$. In particular this last inequality also holds for arbitrary rational $J$ in either of the preceding integrality windows.

The sign at $p$ can be different from the sign at three. There is no initial restriction on the original sign $K$ at $3$ or on $p\bmod 3$. The class-number estimates can make the threshold ineffective. On $p\equiv1\bmod4$ with unequal signs R2004 already gives $p^2<44D_K$ and implies the displayed product bound. Here the integral and archimedean tests also apply at $p\equiv3\bmod4$. The rational value $t$ is essential for the point on the source below. [R2004 §1, including the all-$p$ sign computation](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md).

## The directed point at three

The actual mod-three projective image on a rational cube is dihedral of order eight. Its Cartan sign is the field $L$ above. In particular $L$ is imaginary quadratic. Let $Y$ be the normalization of $X_{\rm ns}(3)\times_j X_{\rm ns}^+(p)$ with the indicated full-determinant arithmetic structures. There is a genuine point $x\in Y(L)$ on the original $E$ and the nontrivial element of $\mathrm{Gal}(L/\mathbf Q)$ sends $x$ to $w_3x$, where $w_3$ switches the three-orientation. One has cusp width $3p$, genus $O(p^2)$ and $j$-degree $O(p^2)$ by the finite-group indices and unipotent orders. At any pole $q$ of $J$ the inequalities and divisibilities in R2 give $q>p+1$ and $3p\mid v_q(\mathrm{den}\,J)$. Also $B/t^2\equiv1\bmod q$ there, so $L/\mathbf Q$ is unramified at $q$. [Three-division sign](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md). [Cartan period on the other directed source](../notes/2026-12-07-the-original-cartan-torus-for-rational-cubes-with-three-ramified.md).

Write $\eta_3$ for the quadratic character of $\mathbf F_3^\times$. At three use the finite type $\mathrm{St}_3\otimes(\eta_3\circ\det)$ and at $p$ use the principal $V_\alpha=\mathrm{Ind}(\alpha,\alpha^{-1})$, $\alpha^2\ne1$, $\alpha(-1)=1$. In the permutation model on the four lines in $\mathbf F_9$, the vector with value $\eta_3(Nz)$ on the line of $z$ has two coordinates $+1$ and two $-1$ and lies in the augmentation. The determinant twist exactly cancels the torus action. Field conjugation has determinant $-1$ and preserves $Nz$, hence the three-orientation switch acts by $-1$. Every nontrivial additive group at three fixes one point and cycles the other three. Both primitive Fourier coefficients on the three-cycle are of the form $\pm2\zeta_3^j$, at every cusp. The fixed vector at $p$ for the source is the usual nonsplit-Cartan vector. Its sign under the $p$ normalizer is $\alpha(-1)=1$. Thus the original anti-invariant point tests precisely the Mordell–Weil space for $g\chi_L$ on any supporting system $g$. The corresponding newforms have level $9p^2$ and trivial nebentype.

## The packet and its diagonal

Use the class-number-one rational quaternion algebra $B_0$ ramified at $3,\infty$ with a fixed maximal order $\mathcal O$. Embed $L$ optimally. At $3$ the character on the units of the division algebra is
$$
             \xi_3(u)=\eta_3\big(N_{\mathbf F_9/\mathbf F_3}\bar u\big).
$$
This is the JL type of a Steinberg representation twisted by the ramified quadratic character. Both unramified uniformizer extensions of a fixed unit type are initially available in the definite space. In fact $3\mid d$ implies $L_3=\mathbf Q_3(\sqrt{-3})$. If $v_3(t)\le0$, $B/t^2\equiv1\bmod3$. If $t=3u$, one has $B/9=u^2+4u+16$. This is $1\bmod3$ unless $u=1+3z$, in which case $B/9=3(7+6z+3z^2)$ and $L_3$ is unramified. Thus the character $\chi_{-3,3}\circ\mathrm{Nrd}$ is already trivial on $L_3^\times$ in the ramified case, including its uniformizer. We integrate the trivial character over the full torus idele class quotient, with spherical data away from $3,p$.

For each order of auxiliary prime conductor $r\nmid3pd$ (and $r=1$), its actual ideal classes with unit frames give the torus vector $W_r$. Write $X_i$ for their integral axes, obtained from $r\sqrt{-d}$, of norm $dr^2$. A matched, equally oriented axis yields positive diagonal. For opposite axes the comparing unit $h$ at three anticommutes with $m=\sqrt{-d}$. As $m$ is a quaternion uniformizer, its residue conjugation is the cube map, giving $\bar h^2=-1$. Therefore $\xi_3(h)=\eta_3(\bar h^4)=1$. For $p\nmid d$, use the line in $V_\alpha$ fixed by the actual unramified torus $L_p$. In the inert case it is the nonsplit line. In the split case take the open-orbit vector proportional to $\alpha(Nz)$ on the lines with two nonzero coordinates and zero on its two eigenlines, with the usual determinant normalization. In either case the interchange of the two embeddings acts by $\alpha(-1)=1$. The split open orbit is free for the projective torus; since $\alpha\ne1$ its two fixed-line fibers furnish no other invariant vector. For $p\mid d$ the unique eigenline is treated below. All actual reverse terms add in this parity.

Up to the common Haar normalization, $W_r$ belongs to the Hecke span of $W_1$. At an inert $r$ use its $r+1$ neighbors. At split $r$ subtract the two horizontal translates (both equal $W_1$ for the trivial torus character); $\mathcal O_{L,r}^\times$ is transitive on the $r-1$ vertical neighbors of the fixed vertex, with order-$r$ unit stabilizer. The class number $h_r$ is $\sqrt d\,r\,p^{o(1)}$ two-sided for polynomially bounded data. Coincident oriented axes count with bounded stabilizer by optimality and the centralizer. True parallel axes are confined to the same conductor and have total contribution $\asymp h_r$, independently of $\alpha$. Different conductor columns have different multiplier orders. These are the actual columns of one period. Each supporting eigensystem satisfies by Waldspurger and JL
$$
                   L(g,1)L(g\chi_L,1)\ne0 .
$$
Kato gives rank zero for the rational conjugate packet of $g\chi_L$ which receives $x-w_3x$. [Quaternion order and period](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md). [Kato, Theorems 14.2(2), 14.3, §15](https://www.numdam.org/item/AST_2004__295__117_0/).

## The unramified and ramified primes at the testing place

First let $p\nmid d$. For primes $r,s\asymp R$ write $T_0=drs$. The fixed-ternary binary representation count and group Plancherel give a mean square of the normalized Gram error over an even family of size $p^{1-o(1)}$ bounded by
$$
                p^{o(1)}(p^{-1}+dR^2/p^2)
$$
whenever $4dR^2<p^2$. Indeed a residual parallel pair implies $p^2\mid\mathrm{Nrd}(sX_i\mp rX_j)$ and hence $p^2\mid 2T_0\mp\operatorname{Trd}(X_i\bar X_j)$, so is truly parallel. The multiplicities $m_v$ of independent trace residues satisfy $\sum_v m_v^2\ll p^{o(1)}(T_0+T_0^2/p)$ by ELMV in the fixed ternary lattice. The group-algebra phases of the frames at three are independent of $\alpha$. The average over the local torus has off-diagonal double cosets of size $\gg p^2$ in $\mathrm{PGL}_2(\mathbf F_p)$, indexed with bounded ambiguity for the trace argument. Two split tori sharing just one eigenline still have trivial intersection; only the normalizer gives a small double coset. Finite Plancherel, dimension $p+1$ and the diagonal normalization then give the bound as in R2070 §VIII. The argument includes $r=s=1$ with $R=1$. There are at most $p^{o(1)}(1+d/p)$ bad even characters on this single column. In the amplified count take all characters of exact order $(p-1)/2$, all even, and $k$ primes in $[R/2,R]$, $k\gg R/\log p$. The mean Hilbert–Schmidt squared error is $o(k)$ if $R/p+dR^3/p^2<p^{-c}$; hence some character has $\gg k$ different supporting systems. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22). [R2070 §§VII–VIII](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md).

Now suppose $p\mid d$. For polynomials in $p$ the same notation will be used, with $v_p(d)=1$. The reduction of each $X_i$ is a nonzero rank-one nilpotent. Its kernel line $\ell_i$ supports a unit delta vector in the induced model of $V_\alpha$. The local order units act on $\ell_i$ with equal diagonal entries in the line and quotient, so stabilize the delta vector. One integrates over all ideal classes, using representatives prime to $p$ and choosing this unit vector. A true opposite frame anticommutes with the local uniformizer. In an integral basis with its reduction upper nilpotent, the ratio on the kernel and quotient is $-1$. The induced fiber scalar is $\alpha(-1)=1$. Other coincident lines are estimated as errors; there is no assumption that a common kernel yields the reverse embedding.

Indeed coincident lines force $\operatorname{Trd}(X_i\bar X_j)\equiv0\bmod p$. The number of *nonparallel* such pairs is
$$
           \ll p^{o(1)}\big(T_0/p+\gcd(r,s)\big).
$$
For each possible nondegenerate binary Gram form ELMV bounds its representation multiplicity by $p^{o(1)}$ times the greatest $u$ with $u^2\mid \gcd(dr^2,ds^2,\operatorname{Trd}(X_i\bar X_j))$. Since $d$ is a fundamental discriminant, each such $u$ divides a fixed bounded power of two times $\gcd(r,s)$, and $p\nmid u$. For fixed $u$ there are $O(1+T_0/(pu^2))$ trace values, proving the assertion by the divisor bound. Distinct delta supports are orthogonal; all fiber factors at coincident lines have absolute value one. At $r=s=1$ and $d\le p^{2-\epsilon}$ the errors are $o(h_1)$, so every even $\alpha^2\ne1$ has a genuine period. For amplification divide the error for a pair by $\sqrt{h_r h_s}$. The entrywise bound is
$$
   p^{o(1)}\left(\frac{\sqrt d\,R}{p}
         +\frac{1}{\sqrt d}\mathbf 1_{r=s}
         +\frac{1}{\sqrt d\,R}\mathbf 1_{r\ne s}\right).
$$
Since $d\ge p$, its squared Hilbert–Schmidt sum over the $k$ rows is $o(k)$ as soon as $dR^3/p^2<p^{-c}$. This assertion holds on each even $\alpha$. Torus vectors used for periods at the ramified $p$ are these delta vectors, whereas the differential on the original source always uses the nonsplit-Cartan vector.

## The original denominator and the two discriminants

At a pole above $q$ the local cusp comparison on the good arithmetic model uses an unramified extension with the $3p$-level marking: $3p\mid v_q(\mathrm{den}\,J)$ and roots of unity of order $3p$ are unramified. With the specializing cusp $c$, $(1-w_3)(x-c)$ has torsion image in each good factor (Manin–Drinfeld for the cusp, Kato for the anti-invariant point). Its specialization is zero, and the unramified formal kernel at $q>p+1$ has no torsion. Equivalently one may integrate its differential, since the Hecke subspace of a rank-zero factor annihilates the torsion class. The coefficient at three computed above is a unit at $q$. At $p$ the physical vector yields the Mellin coefficients of the same bare sum $\sum_{z^2=a+v}\zeta_p^{b z}$ at this fixed cusp, with $a$ a nonsquare and $b\ne0$. The even support bound $\gg p^{1/3}$ modulo the original $q$ from the single-parity Möbius argument conflicts with the bad count when $p\nmid d$ and $d\le p^{4/3-\epsilon}$. For $p\mid d$ the good even characters are all except the bounded low set. This proves integrality in both assertions. [Single-parity support](../notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md).

Finally suppose that $J$ is integral and $dD_K^{3/2}\le p^{2-\epsilon}$. Take $R=p^{\epsilon/6}\sqrt{D_K}$. Then $dR^3/p^2\le p^{-\epsilon/2}$, $R/p\ll p^{-c_\epsilon}$ and $4dR^2<p^2$. Remove the prime divisors of $6pd$ from $[R/2,R]$; only $O(\log p)$ primes are removed. In the unramified case choose an even character of exact order $(p-1)/2$ with $k_0\gg R/\log p$ supporting systems and transport to the conjugate with archimedean first Mellin coefficient $\gg\sqrt p$ by R2070's conic mean square. The entire exact-order family is one Galois orbit, so this causes no loss of supporting systems. In the ramified case all even characters have the amplified rank and the same conic mean square applies to the physical vector. Deligne bounds and the down-twist to level $9p$ give $O(p)$ systems at each such type. R2062's short integral Hecke correspondence isolates a good rational subspace with $\log(2+\|T\|)\ll (p/k_0)\log(2p)$. For the two good Hecke annihilators choose distinct Linnik primes congruent to $1\bmod 3p$ via opposite odd classes modulo $4$. Frobenius squares fix both $L$ and the cusp field on the corresponding torsion points. The Eichler–Shimura polynomials therefore kill the entire torsion contribution at cost $O(\log p)$. These operators have no cuspidal eigenvalue zero. The shortest nonzero period and the visible first cusp coefficient on the true source yield
$$
                     1+h(J)\ll p^2\log^2(2p)/R.
$$
The comparison on the original $K$ gives $1+h(J)\gg p^2/(\sqrt{D_K}\log^2(2D_K))$ by R2065(2); its discriminant range is satisfied since $D_K\le p^{4/3}$. The two bounds conflict for the chosen $R$. [Period and integral Hecke estimate](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). [Two Linnik primes on the source](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). [Original CM comparison](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).
