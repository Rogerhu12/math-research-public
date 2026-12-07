# R1264 — One original coefficient at every large prime and fixed series for the complete fourth and fifth digits

会话：Astra-rank2-Sha-405cb21f-20261207。日期：2026-12-07。两条固定曲线、完整原导子和原单位均与 R1260–62 相同。

令 \(E=E_{506}\) 或 \(E_{-506}\)，在该曲线自己的固定不变对数坐标中写
\[
 G(z)=D\log\Phi(t(z))=\sum_{n\ge0}f_nz^n,\qquad
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q).
\]
则对于**每个充分大有理素数 \(p\)**，在系数域的每个 \(p\)-位，
\[
 \boxed{v_p(f_{p-1})\ge s.}
\]
R1262 已证明所有惯素数。本条补全所有分裂素数，而且原有理二挠点排除了全部足够大的异常素数。两种情形读的是同一固定代数序列，没有换成另一个 \(p\)-依赖输入。

在分裂侧还有整个指数进程的两种整界。令 \(r\) 为整个通常 \(p^\infty\)-Selmer 群的 corank；对 \(m>0,\ p-1\mid m\)，
\[
 v_p(m!f_m)\ge\max\{s,r(1+v_p(m))\}.
\]
对每个 \(l\ge1\)，
\[
 v_p(p^{l-1}f_{l(p-1)})
 \ge\max\{s,r(1+v_p(l))\}.
\]
它们分别使用整个 Hurwitz 导数和缩放逆形式对数，不能删去各自的阶乘或 \(p^{l-1}\)。

更具体地，取原固定 \(J=\Phi'/\Phi\)、\(B=I(t)/t\)、\(\theta=t\,d/dt\)，定义与 \(p\) 无关的
\[
 \mathscr F_R(t)=\sum_{j=0}^{R-1}\frac{(-1)^j}{j!}
  (\theta+1)^j\left(J(t)(\log B(t))^j\right).
\]
对每个固定 \(R\) 和全部足够大 \(p\)，
\[
 f_{p-1}\equiv[t^{p-1}]\mathscr F_R(t)\pmod{p^R}.
\]
因此完成本课题的一个充分命题现在是：无穷不同 \(p\) 上，\([t^{p-1}]\mathscr F_{4,+}\not\equiv0\pmod{p^4}\) 或 \([t^{p-1}]\mathscr F_{5,-}\not\equiv0\pmod{p^5}\)。**该素数索引非消失仍待证明。**

本条完整证明来自 17dd1d34eb7d79cfc1562c1565cbb1839cdd6c27 及其扩展 31dd0f82145ac2fd86f2605aa41820a9d97a9b40。根代理全文审阅并独立核对了下面所有新增行。

## Complete proof

Let $E=E_{506}$ or $E_{-506}$ and $\Phi$ be the normalized function of the [complete primitive signed divisor](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). In the fixed normalized invariant logarithm coordinate let $f_m=[z^m]D\log\Phi(t(z))$. For every sufficiently large rational prime $p$ of good reduction and each place of the coefficient field $K=\mathbf Q(\sqrt{-7})$ above it,
$$
 v_p(f_{p-1})\ \ge\ \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q).   \tag{1}
$$
The inert case is the [conjugate tame line](../notes/2026-12-07-the-conjugate-tame-line-and-the-single-original-coefficient-of-weight-p.md). We prove (1) on the split side using the integral characterwise main conjecture, the actual norm removing one division direction, and the local usual Kummer condition.

Write $p=\mathfrak p\bar{\mathfrak p}$, choose the embedding $K\to K_{\mathfrak p}=\mathbf Q_p$, and let $\rho$ be the character on $T_{\mathfrak p}E$ evaluated in this embedding. The two CM Tate characters have product $\chi_{\rm cyc}$. At $\mathfrak p$ the $\rho$-line is the connected line; the complementary $\rho^{-1}(1)$ is étale and unramified. Put $\alpha=\psi(\mathfrak p)$ and $b=\psi(\bar{\mathfrak p})$ for the primitive Hecke character of this same twist. Thus $\alpha b=p$, $b+\alpha=a_p$, $\alpha$ is a uniformizer in $K_{\mathfrak p}$ and $b$ is a unit there. The endomorphism $[\alpha]$ reduces to Frobenius at this good split place by CM reciprocity. One can equivalently identify it as the unique Frobenius root in the chosen prime ideal from the CM characteristic polynomial and its effect on the tangent space in characteristic $p$. The other prime is treated by interchanging the two embeddings.

There are no large anomalous split primes on either curve: the rational point $(0,0)$ of order two forces $\#\widetilde E(\mathbf F_p)$ to be even, so $a_p$ is even. For $p\ge7$, $p-1>2\sqrt p$ and Hasse's bound shows that $a_p\equiv1\bmod p$ would give $a_p=1$. Thus $b\not\equiv1\bmod p$.

### The specialized global presentation and its local row

Apply the characterwise [Johnson-Leung–Kings Theorem 5.1 and Lemma 6.1](https://epub.uni-regensburg.de/13800/1/MP52.pdf) to the finite character $\omega(\rho)^{-1}$, with the wild twist $\langle\rho\rangle^{-1}$ and smoothing $(5)$, as in [the two-variable determinant](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). This is the theorem over the full two-variable Iwasawa ring on a single prime-to-$p$ character. The coefficient lattice is $T=\rho^{-1}(1)$ and the actual zeta vector is the vector of signed maximal minors of the global two-term matrix, up to an integral unit. Specifically the residual global $H^0$ vanishes (at $\bar{\mathfrak p}$ the complementary line is ramified) and the cohomological dimension is two. The generic ranks are $1,0$, giving a presentation $\Lambda^{n+1}\to\Lambda^n$. All the old bad inertia signs are the original nontrivial quadratic signs, so the unramified sheaf convention is compatible with the usual local condition away from $p$ by the same finite-inertia calculation. At the other good primes away from $p$ the unramified condition contains the usual one.

The full $p$-division image is $\mathbf Z_p^\times\times\mathbf Z_p^\times$: inertia at each of the two good ordinary primes is trivial on the étale axis and surjective on the connected axis by the determinant and the full cyclotomic inertia. The resulting two independent pro-$p$ directions are the full $\mathbf Z_p^2$ extension of the class number one field, by abelian class field theory (global units are finite). Specialize first along the quotient to the wild part of the $\mathfrak p$-division tower; $\rho$ factors through the corresponding full one-axis division tower. The cochain specialization for the Iwasawa complex and compatible local restriction are the derived Shapiro quotient identities. On the unit class this map is the corestriction to the quotient tower. These operations can also be performed at each finite level, using the full semilocal norm at $\mathfrak p$ before passing to the inverse limit. This avoids a choice of a prime in the two-variable tower. Minors commute with base change.

There is a unique prime above $\mathfrak p$ in the one-axis tower, where the completion is the totally ramified Lubin–Tate tower of the formal group $\widehat E$ for $\alpha$. In the local $T$ cohomology complex, $H^0(\mathbf Q_p,T/p)=0$ by the unramified eigenvalue $b\bmod p\ne1$, and $H^2(\mathbf Q_p,T/p)=0$ by duality since the opposite Tate line has full residual inertia. Its minimal Iwasawa local presentation is therefore free in degree one (of rank one by the local Euler characteristic). Via local Kummer theory, twisting by the dual Tate basis and taking the finite tame component identifies this degree with norm-compatible local units. A possible valuation summand has trivial untwisted tame action and disappears in the specified nontrivial component. For a physical unit $u$, use $g_u=D\log\operatorname{Col}(u)$ on the same formal group; see [Schneider–Venjakob, §2](https://arxiv.org/abs/1511.04922). The scalar row
$$
 u\longmapsto [z^{p-1}] g_u(t(z))
$$
is integral: the formal logarithm and its inverse at a good prime are integral through degree $p-1$, since the integrated coefficients there have denominators prime to $p$. The derivative of an integral Coleman unit is integral in the formal parameter. The twist cancels the derivative scalar, so the row specializes the remaining group-ring action by $\rho^{p-1}$. This character is trivial on the finite tame group and reduces to augmentation on the wild group.

The entire residual *usual* Kummer subspace in $H^1(K_{\mathfrak p},T/p)$ is zero. In fact $\widetilde E(\mathbf F_p)[p]=0$ by nonanomalousness, and the $\mathbf F_p$ point quotient of $E(K_{\mathfrak p})$ comes solely from the formal group's connected Tate axis, the opposite of $T$. More explicitly $\bar{\mathfrak p}$ acts invertibly on that formal group, so there is no Kummer contribution in the étale CM summand. The residual global usual Selmer space for $T/p$ has dimension $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Indeed restriction to $K$ gives the direct sum of the original and quadratic-twist Selmer spaces since $p$ is odd; $E^{(-7)}$ is $\mathbf Q$-isogenous to $E$ by the degree-seven map furnished by $[\sqrt{-7}]$ and twist descent. Thus the total dimension over $K$ is $2s$. The two CM components there are exchanged by complex conjugation and therefore have equal dimension. The same conclusion applies to the finite local conditions. In particular the integral row appended after localization annihilates the full $s$-dimensional residual usual global Selmer subspace. The specialized square determinant is in $p^s\mathbf Z_p$ by unit-pivot elimination.

### The actual split-axis Euler factor

It remains to give the physical function measured by that determinant. At the full $p^n$-level take a compatible primitive $P_n=Q_n+R_n$, with $Q_n$ generating $E[\mathfrak p^n]$, $R_n$ generating $E[\bar{\mathfrak p}^n]$ and $pP_n=P_{n-1}$. CM reciprocity and the CRT in the prime-to-$p$ conductor give the same positive-sign norm over old labels as in the fixed divisor proof at every level. Here the primitive quadratic character $\varepsilon$ satisfies $\varepsilon(p)=1$ because $p$ splits in $K$ (on rational integers the finite sign is the quadratic symbol modulo $7$). Also $\varepsilon(\alpha)=\varepsilon(b)=1$: a Hecke generator has been multiplied by its own quadratic finite sign, and $\varepsilon(-1)=-1$. The old mark sequence may thus be changed by the inverse powers of $p$ without changing the signed family. The odd projection of Kato's norm is represented by $\Phi^{-25}([5]^*\Phi)^{-1}$ divided by the scalar $2$ in additive unit notation, up to simultaneous inversion. This is the original identity of normalized functions from the signed divisor, not a separate primitive $L$-value.

Now take the norm over the dropped axis. The independent inertia axes above show that for fixed $Q_n$ all primitive $R\in E[\bar{\mathfrak p}^n]$ occur once. For every $P$ one has
$$
 \prod_{S\in E[b]}\Phi(P+S)=\Phi([b]P).
$$
Indeed their divisors agree by $\varepsilon(b)=1$, and both values at $O$ are one: the nonzero $S$ pair under negation, $\Phi(-S)=\Phi(S)^{-1}$, and this kernel has odd size. Iterating and then dividing out the entire previous kernel gives, at every level,
$$
 \prod_{R\ {\rm primitive\ in}\ E[\bar{\mathfrak p}^n]}\Phi(Q_n+R)
 =\frac{\Phi([b^n]Q_n)}{\Phi([b^{n-1}]Q_n)} .
$$
Write $Q_n'=[b^n]Q_n$. Then $[\alpha]Q_n'=Q_{n-1}'$, so these are precisely a compatible choice in the $\mathfrak p$-axis Lubin–Tate tower. The projected Coleman series is therefore the raw function $\Phi(Y)/\Phi([b^{-1}]Y)$ with the same $5$-smoothing. Here $[b^{-1}]$ is a local unit formal automorphism; all evaluations can also be read from the displayed finite-level identity. The $\omega(\rho)$ idempotent retains degree $p-1$ in its invariant derivative. Multiplication by a unit $\xi$ on the formal group acts on that physical coefficient by $\xi^p$ before cancelling the Galois twist in the scalar row. Hence the determinant is $f_{p-1}$ times
$$
 \pm\frac{25+5^p}{2}\,(1-b^{-p})
$$
up to an integral unit (including the compatible-generator change). Both displayed factors are units outside the fixed small exceptions, since $b\equiv a_p\not\equiv1\bmod p$. The raw axis norm computes the Euler factor even though the units denoted $\zeta_m$ in Johnson-Leung–Kings Definition 3.2 already include a norm at every prime above $p$. This proves (1).

Combined with the inert result, both fixed curves have the same all-prime coefficient test. It suffices to find infinitely many distinct $p$ at which $v_p(f_{p-1,+})<4$ or $v_p(f_{p-1,-})<5$. The coefficients in each of the two sequences are nonzero by the corresponding absolutely convergent positive-weight CM Euler products; their valuations at the index-dependent rational prime remain the horizontal question.

### All whole Hurwitz derivatives on the split axis

Keep $p$ split as above. Put $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$, and let $X=\gamma-1$ be a parameter of the wild one-axis Iwasawa ring $\Lambda_1=\mathbf Z_p[[X]]$. For every positive integer $m$ divisible by $p-1$,
$$
 v_p(m! f_m)\ \ge\ \max\{s,\;r(1+v_p(m))\}.                    \tag{2}
$$
This is an assertion about the complete physical Hurwitz derivative of the original unsmoothed function. Indeed the local cohomology in the preceding specialization is a free module of rank one. Choose any integral basis, compose localization with its coordinate, and append this $\Lambda_1$-linear row to the global matrix before evaluating any character. The determinant is the coordinate of the localized elliptic-unit class up to an integral unit. At the maximal ideal $(p,X)$ the residual kernel contains the entire usual $s$-dimensional Selmer subspace, as proved above, so this coordinate belongs to $(p,X)^s$. At the characteristic-zero augmentation $X=0$ the rational usual Kummer space on the same étale axis is zero: the reduction group has rank zero and the formal group is entirely in the opposite CM axis. Restricting to $K$, splitting the two components and using the same degree-seven twist isogeny gives a rational Selmer subspace of dimension $r$ in the augmented matrix kernel. Eliminate unit pivots over the discrete valuation ring $(\Lambda_1)_{(X)}$ to obtain valuation at least $r$. Contraction back gives $(X)^r$ in $\Lambda_1$ since divisibility by a power of $X$ is equivalent to the vanishing of the corresponding initial coefficients. The localized global class therefore lies in the intersection of these two ideals times the free local module.

The map $u\mapsto D^mg_u(0)$ is integral on that module for every $m$: in an integral formal parameter the invariant operator $D$ is an integral unit power series times ordinary differentiation. In the one-axis Tate normalization it specializes the group-ring action by $\rho^m$. Evaluation sends $(p,X)$ into $(p)$ and sends $X$ into $p^{1+v_p(m)}\mathbf Z_p$, since the image of the wild character $\rho$ lies in $1+p\mathbf Z_p$. On the normed physical Kato vector the row gives
$$
 \pm (25+5^{m+1})(1-b^{-(m+1)})\,m! f_m/2
$$
up to an integral unit. For $m$ divisible by $p-1$ the two factors remain units by the same nonanomalousness used in (1). This proves (2).

There is also a direct integral row for ordinary-power-series coefficients. Write $M_1=p-1$, $l\ge1$, $m=lM_1$, and take a strict Lubin–Tate coordinate for $[\alpha]Y=\alpha Y+Y^p$. Changing a unit normalization of the parameter only introduces an $m$th power of a local unit. Let $\ell$ be the logarithm, and choose $\pi^{M_1}=p$. In $L(Z)=\ell(\pi Z)/\pi$ only degrees $1+jM_1$ occur, by the Teichmüller action. Each coefficient $p^j\ell_{1+jM_1}$ lies in the base field. For $j=1$ it is $p/(\alpha-\alpha^p)$, a unit reducing to $p/\alpha$. For $j\ge2$ its valuation is at least one: the invariant differential $\ell'$ has integral coefficients, and $1+jM_1<p^j$. Hence $L$ and its compositional inverse $U$ lie in $\mathbf Z_p[[Z]]$ and $\bar L=Z+\overline{p/\alpha}\,Z^p$. For any local class in the tame component the integral physical $g_u$ has only terms $c_{jM_1}Y^{jM_1}$. The constant makes no contribution at $lM_1>0$. Thus
$$
 p^{\,l-1}[z^{lM_1}]g_u(\ell^{-1}(z))
     =[Z^{lM_1}]\sum_{j=1}^l p^{j-1}c_{jM_1}U(Z)^{jM_1}
$$
is integral on the full local module over the base ring. Applying the same two ideal inclusions proves
$$
 v_p(p^{\,l-1} f_{l(p-1)})\ge\max\{s,\;r(1+v_p(l))\}.            \tag{3}
$$
Legendre's formula shows that (2) gives the stronger lower bound on $f_m$ whenever the base-$p$ digit sum of $m$ exceeds $p-1$.

### One fixed series for any prescribed finite precision

Use the fixed global quartic coordinate of the two twists. Let $I(0)=0$, $I'(0)=1$, $B(t)=I(t)/t$, $J(t)=\phi'(t)/\phi(t)$, and $\theta=t\,d/dt$. For each fixed integer $R\ge1$ define in the coefficient field, independently of $p$,
$$
 F_R(t)=\sum_{j=0}^{R-1}\frac{(-1)^j}{j!}
  (\theta+1)^j\bigl(J(t)(\log B(t))^j\bigr).
$$
For either fixed signed source and each coefficient-field place above every sufficiently large prime $p$,
$$
 f_{p-1}\equiv[t^{p-1}]F_R(t)\pmod{p^R}.                         \tag{4}
$$
Indeed $G(z)\,dz=J(t)\,dt$, $z=I(t)$, and taking residues gives $f_{p-1}=[t^{p-1}]J B^{-p}$. Both $B$ and $J$ are even, and the native central mass is exactly $J(0)=0$ in characteristic zero for both signed sources. In particular their required product coefficients use $B$ and $\log B$ only through degree $p-3$. The integral quartic differential gives $[t^n]B=[t^n]I'/(n+1)$, so all those coefficients are $p$-integral. As $B-1$ has order at least two, the logarithm to this precision uses denominators less than $p$, as do all factorials in the exponential of $-p\log B$ contributing to degree $p-1$. Old prime-to-$p$ marks give $J$ integral at all but finitely many primes by its fixed rational expression at zero. The terms with $j\ge R$ thus contribute zero modulo $p^R$. Finally $(\theta+1)^j$ acts on each individual monomial $t^n$ by $(n+1)^j$, preserving its degree. It neither lowers a term involving $[t^{p-1}]B$ into the retained product nor brings a constant to that degree. This proves (4), including after every differentiation in the displayed fixed series.

In particular it would suffice to find infinitely many rational primes with $[t^{p-1}]F_{4,+}\not\equiv0\bmod p^4$ or $[t^{p-1}]F_{5,-}\not\equiv0\bmod p^5$. Formula (4) identifies complete values at a prescribed precision; it does not establish either horizontal nonvanishing.

## Exact original input at the two required precisions

Write \(L=\theta+1\) and \(Q=\log B\). On each native curve,
\[
 \mathscr F_4=J-L(JQ)+\frac12L^2(JQ^2)-\frac16L^3(JQ^3),
 \qquad
 \mathscr F_5=\mathscr F_4+\frac1{24}L^4(JQ^4).
\]
The positive source uses its \(\mathscr F_4\); the negative source uses its \(\mathscr F_5\). Their \(J\)'s and \(B\)'s are those of the respective complete original functions and differentials. In particular \(J(0)=0\) exactly, so the coefficient of degree \(p-1\) never uses the problematic coefficient \(B_{p-1}\). The highest needed degree of \(B\) is \(p-3\). Applying \(L^j\) preserves degrees, so it does not reintroduce that denominator.

If the positive primary group is infinite, R1252 and parity force \(s_+\ge4\), hence \(p^4\mid[t^{p-1}]\mathscr F_{4,+}\). The negative case similarly gives \(s_-\ge5\) and \(p^5\mid[t^{p-1}]\mathscr F_{5,-}\). A failure of either congruence therefore bounds the corresponding entire Selmer dimension by three or four. It gives rank exactly two or three respectively and the vanishing of the entire usual primary group. An infinite set of successful primes for the fixed pair yields one fixed curve on an infinite subset.

The fixed transverse units of R1261 and the nonzero complex positive-weight values do not establish the prime-index assertion for these two series. The proof retains this distinction.

### Root audit

The old-conductor CRT norm and the norm dropping the whole opposite split axis were checked as identities of normalized functions, including the actual factor \(1-b^{-p}\). The root verified that the unramified CM line has zero ordinary finite Kummer contribution, that the derived specialization retains the full residual global group, and that the smoothing and Euler multipliers are units by rational two-torsion and Hasse's bound. For the full progressions, both integral local rows and the contractions of \((X)^r\) were checked before evaluating any character. For the fixed series, the root independently expanded \(B^{-p}\), checked the denominator range through \(p-3\), and used the exact degree-preserving eigenvalue \(L^j(t^n)=(n+1)^j t^n\). No residual estimate was differentiated with respect to the curve parameter.
