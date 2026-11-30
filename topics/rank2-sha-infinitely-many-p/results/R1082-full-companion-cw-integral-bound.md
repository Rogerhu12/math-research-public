# R1082：原Gaussian伴随完整CW读数与坏素数时的精确整除下界

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

对[指定且密度一非零的伴随](R1082-canonical-cm-density-one-nonvanishing.md)，完整值沿原Miller/Robert源在第一真LT层求出，未替换为单一Taylor系数。坏通常Sha迫指定素位估值至少3+1/(p+1)；下一步必须对这同一完整量给严格更小的上界。

Let $K=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $D=137$, $E:y^2=x^3-D^2x$, $\omega=dx/(2y)$ and $\Lambda_\omega=\Omega\mathcal O$. Fix the complex uniformization for which $\omega=dz$. Use $\psi((a))=a/\epsilon(a)$, where $\epsilon$ is the primary unit character modulo $2+2i$ times $(Na/D)$. Fix the Gaussian integer $f=(2+2i)D$. Let $p$ be a sufficiently large prime inert in $K$. The progression $p\equiv11\bmod56$ additionally splits in the separate Heegner field $\mathbf Q(\sqrt{-7})$. Put $\Phi=K_p$, $q=p^2$, $\Delta=\mu_{q-1}\subset\mathcal O_\Phi$, $\Gamma=1+p\mathcal O_\Phi$, and let $[u]$ be the Teichmüller lift of a residue unit. Fix compatible algebraic embeddings in the complex and $p$-adic fields, including the place on values of
$$
 \eta=\left[\bar\psi_p/\psi_p\bmod p\right].
$$
The algebraic number below is considered at this specified place. Write $s_{\rm rat}=\dim_{\mathbf Q_p}\operatorname {Sel}(\mathbf Q,V_pE)$ and $h=s_{\rm rat}-1$. Then
$$
 v_p\!\left(\iota_p\!\left(L(\overline{\psi\eta},1)/\Omega\right)\right)
 \ \ge\ h+\frac{1}{p+1}.                                      \tag{A}
$$
A zero has valuation infinity. The known rank two gives $h\ge1$. An infinite full usual $\Sha(E/\mathbf Q)[p^\infty]$ gives $h\ge3$ by the original parity and rank inputs.

## 1. The complete Hecke value

For $t\in(\mathcal O/f)^\times$ take $T_t=\Omega t/f\bmod\Lambda_\omega$. In multiplicative tensor notation let $U_-$ have divisor $\sum_t\bar\epsilon(t)[-T_t]$ and value one at $O$. It exists after inverting $4D$: for each marked point use a Miller function with divisor $4D[-T_t]-4D[O]$, tensor by $\bar\epsilon(t)/(4D)$, and normalize the product at $O$. The total weight is zero. Galois over $K$ acts on the labels through $a/\epsilon(a)$ and preserves the normalized product. Replacing all marks by $+T_t$ negates this tensor.

Write $F_-=d\log U_-/\omega$ and let $E_1^*(z,\Lambda)$ be the periodic completed Weierstrass zeta function of principal part $1/z$. Then
$$
 F_-(z)=\sum_t\bar\epsilon(t)E_1^*(z+T_t,\Lambda_\omega).        \tag{B}
$$
Indeed for an $m$-torsion point with lift $b$, take $(\sigma(z-b)/\sigma(z))^m\exp(m(s_2b+\bar b/A)z)$, where $E_1^*(z)=\zeta(z)-s_2z-\bar z/A$. Legendre's relation makes this function elliptic. Its logarithmic derivative divided by $m$ is $E_1^*(z-b)-E_1^*(z)$. Sum over the actual marks; zero mass removes the second term.

Put $P_1=\Omega/p\bmod\Lambda_\omega$. At $s=1$ the Eisenstein-regularized sum of $1/a$ on the class $a_0\bmod fp$ is $\Omega E_1^*(\Omega a_0/(fp),\Lambda_\omega)/(fp)$ by scaling the continued series $\sum\bar z/|z|^{2s}$. Parametrize $a_0=pt+fu$. Off $fp$, $\bar\psi((a))\bar\eta((a))=\bar a\,\bar\epsilon(a)[a/\bar a]$. Division by the four generators of each ideal gives
$$
 \frac{L(\overline{\psi\eta},1)}{\Omega}
 =\frac{(q-1)\bar\epsilon(p)[f/\bar f]}{4fp}\,C_p,\qquad
 C_p=\frac1{q-1}\sum_{u\in\mathbf F_q^\times}[u]^{1-p}F_-([u]P_1).
                                                               \tag{C}
$$
Here $[f/\bar f]=i$ and $\epsilon(p)=-1$. The true Lubin–Tate uniformizer is $\pi=-p$, as $\psi((p))=-p$. Choose primitive compatible points starting at the specified $P_1$ by division under $[-p]$. Neither (B) nor (C) uses a period from the Heegner field.

## 2. The original Iwasawa source

Let $W=\mathcal O_\Phi(1)\bar\psi_p^{-1}$, the $\psi_p$ CM line, and let $J$ be the augmentation ideal of $\mathcal R=\mathcal O_\Phi[[\Gamma]]$. Johnson-Leung–Kings Theorem 5.2 and Lemma 6.1 apply to the individual primitive finite character and its continuous twist, including inert $p$. Choose a fixed integer $c>1$ congruent to one modulo $12(4D)$, and exclude the finitely many primes dividing $cf(c-1)\#(\mathcal O/f)^\times$. Weight the inverses of the Robert functions at $P+T_t$ by $\bar\epsilon(t)$. Their divisor is $(c^2-[c]^*)\operatorname {div}U_-$ up to the overall Robert inverse convention. Explicitly Kato's theta of divisor $c^2[O]-E[c]$ has this sign before inversion, and its inverse has the opposite sign. The constant in the normalized multiplicative tensor vanishes in the nontrivial $\mu_4$ character, since $U_-([i]P)=\bar i\,U_-(P)$. On the projected local module the resulting factor $\pm([c]^*-c^2)$ is a unit: its residue is $\pm(c-c^2)$. The level-$j$ CRT reindexing has $(\pi^j,f)$ as its coefficients at the two labels, with $\epsilon(\pi)^j=1$ and $f$ acting by a fixed local Galois translate. The quotient by diagonal $\mu_4$ has unit order. This is the original finite-character Robert source with its $J$-filtration. Also $[-p]_*U_-=U_-$: compare divisors, then use the nontrivial $\mu_4$ action to kill the constant. Over $\Phi$ this $K$-rational normalized tensor is an integral unit on the formal disc.

Over $K$ the usual Selmer space has $\Phi$-dimension $s_{\rm rat}$, since restriction from $\mathbf Q$ splits into the two twists after multiplication by two is inverted, and the $-1$ twist is the same model. The local finite line at $p$ has dimension one. Poitou–Tate gives at least $h$ dimensions in augmented $H^2$ from the strict dual Selmer group. The global degree-one-to-two perfect complex has Euler rank one. Smith normal form of the augmented matrix retains every nonzero Smith factor and supplies at least $h$ zero rows. All its maximal minors lie in $J^h$. By the determinant theorem the actual class has zero image in the rational cohomology of the coefficient truncation modulo $J^h$. The integral $H^1$ truncation has no $p$-torsion because the mod-$p$ truncation has no invariant (use the $J$ filtration and the nontrivial residual CM character). Hence the original class lifts to $H^1(G_{K,S},WJ^h)$ by the coefficient sequence. This does not require a global inclusion in $J^hH^1$.

Locally the residual $H^0,H^2$ both vanish, since the residual line and its cyclotomic dual have the nontrivial tame characters $\tau,\tau^p$. Minimality and local duality give a degree-one free $\mathcal R$ module of rank two and coefficient base change. Now the local class does lie in $J^h$ times this module. Shapiro with the CM twist identifies it with norm-compatible units on $\Phi(E[p^\infty])$, projected by $e_{\tau^p}$ and twisted by $\bar a^{-1}$. The tame projection kills the valuation quotient. Coleman uniqueness identifies the physical series with $U_-$ and its finite projection on this tower, without any further unramified base extension.

## 3. The exact tame digit and the extra power of $p$

Use the derivative-one integral strict isomorphism of the physical formal group, in a parameter normalized by $\omega$, with the Honda group $[\pi]s=\pi s+s^q$. Indeed on the physical curve $[-p]$ reduces to $q$-power Frobenius by $a_p=0$, and has linear term $-p$. Put $s_1=s(P_1)$, so $s_1^{q-1}=p$. For a norm-unit tensor $V$ of tame type $\tau^p$ set
$$
 R(V)=s_1^{1-p}\,(d\log\operatorname {Col}_V/\omega)(P_1).
$$
The substitution $P\mapsto[a]P$ supplies the extra factor $a$ under the invariant derivative. Thus $d\log\operatorname {Col}_V/\omega$ has exactly the permitted exponents $p-1+k(q-1)$, $k\ge0$, in the Honda parameter. Consequently $R(V)\in\mathcal O_\Phi$ and $R(e_{\tau^p}U_-)=C_p/s_1^{p-1}$. A wild element with LT character $a$ fixes $P_1$ and acts on this reader by $a/\bar a$ on the twisted module. Subtracting one contributes $p\mathcal O_\Phi$. This already gives $p^h$ for the whole normalized sum.

The leading global graded coefficients of the $WJ^h$ lift belong to $H^1(G_{K,S},W)\otimes J^h/J^{h+1}$. Each is finite at $p$: local Tate duality and global reciprocity make its localization orthogonal to the localization of the global usual dual Selmer group. That image spans the local finite line because a rational nontorsion point has nonzero local Kummer class. The orthogonal is the primal finite line. At the places outside $p$ the rational usual dual localization is zero.

For every projected norm unit,
$$
  \overline{R(V)}=
        \big(\overline{\operatorname {CW}_1(V^\sigma)}\big)^p.   \tag{D}
$$
Here $\sigma$ conjugates only the exterior $\mathcal O_\Phi$ coefficients in the tensor. The left side is the degree-$p-1$ coefficient of the reduced invariant derivative: all higher possible terms contain $s_1^{q-1}=p$. The invariant differential is $ds$ through degree $p-1$, by the Honda logarithm whose second possible monomial has degree $q$. Absolute Cartier fixes the logarithmic differential of each individual scalar unit. This gives (D), including the conjugation of the outer coefficients. Conjugation takes $e_{\tau^p}$ to $e_\tau$, the twist $\bar a^{-1}$ to $a^{-1}$, and finite local classes to finite classes of the conjugate representation.

Lift the leading local coefficients using local freeness. Their specializations are the finite classes just proved. Schneider–Venjakob Corollary 8.8 for $r=1$ identifies the first Coleman–Wiles derivative with the Bloch–Kato dual exponential up to its explicit nonzero field factor. Therefore $\operatorname {CW}_1(V^\sigma)=0$ on these lifts. Formula (D) supplies an extra $p$ on each leading term; the whole $J^{h+1}$ remainder already supplies $p^{h+1}$. We get $C_p/s_1^{p-1}\in p^{h+1}\mathcal O_\Phi$. Finally $v_p(s_1^{p-1})=1/(p+1)$ and the scalar in (C) has valuation $-1$. This proves (A).

Complex nonvanishing permits a finite valuation. To deduce the desired infinite set one still needs an upper bound below $3+1/(p+1)$ at infinitely many of the specified coefficient places. The first isolated Taylor coefficient alone does not bound the valuation of the complete sum (C).

Primary sources: Johnson-Leung–Kings, sections 3.2–3.5, Theorem 5.2 and Lemma 6.1, https://arxiv.org/pdf/0804.2828 . Schneider–Venjakob, Theorem 2.2 and Corollary 8.8, https://arxiv.org/pdf/1511.04922 .

## 外系数共轭与原全局有限条件的核对

这里的 \(\sigma\) 是外部未分歧系数环 \(\mathcal O_\Phi\) 的非平凡自同构。映射
\[
 C^\bullet(G_{K,S},\mathcal O_\Phi(1)\bar\psi_p^{-1})
 \longrightarrow C^\bullet(G_{K,S},\mathcal O_\Phi(1)\psi_p^{-1}),
 \qquad c\longmapsto \sigma(c)
\]
是同一个 \(G_{K,S}\) 上的半线性复形同构，因为
\(\sigma(\bar\psi_p(g)^{-1})=\psi_p(g)^{-1}\)。
\(\mathbf Z_p(1)\) 因子保持原样。此映射与限制、系数增广及通过
\(B_{\rm cris}\) 定义的有限条件相容。Shapiro 之后它仅共轭 norm-unit 张量的外系数，
把 \(e_{\tau^p}\) 换成 \(e_\tau\)；不对全局 cocycle 施加局部绝对 Frobenius。

物理参数 \(t=-x/y\) 满足 \((\omega/dt)(O)=1\)。
导数一的 Honda 严格同构拉回 \(d\ell_H\) 正是 \(\omega\)，所以正文 (D) 和
Schneider–Venjakob 原 Corollary 8.8 的比较没有另添周期。
后者 \(r=1\) 的因子为 \(1-\pi^{-1}\ne0\)，用于推出有限类的 CW 值严格为零；
没有把这个因子宣称为整单位。全局原有限对偶线的非零局部像，
则由固定非扭有理点及形式对数的无扭核给出。
