# The integral six-level point is uniformly primitive at large primes and gives an original strict relative Selmer class

Let $E_b^0$ denote $y^2=x^3+b^2$. Let the integer $J=ah^3$ differ from $0,1728$, with $J-1728=-3v^2$ for $v\in\mathbf Q$, and choose a nonzero cubefree representative $a$. On the rational cubic twist define
$$
P=\left(-\frac{ah}{12},\frac{av}{24}\right)\in E_a^0(\mathbf Q).
\tag{1}
$$
There is an absolute $n_0$ such that, if $P$ is nontorsion, $P$ does not belong to $[n]E_a^0(\mathbf Q)$ for any $n>n_0$, uniformly in $a,h,J$. When $J$ is noncubic and comes from an original nonsplit-normalizer exception $p>37$, its original projective three-image is $S_4$ and $P$ is indeed nontorsion. If also $v_pJ\ge4$, the class of $P$ in the $p$-Selmer group vanishes at $p$.

On the integral original branch with $K=k(E[2])=M=\mathbf Q(\sqrt{-3})$ and $p=2\bmod3$, let $T:E_*^{(u)}[p]\simeq E_b^0[p]$ be the true global linear comparison, with $b=\gamma^2$ (R2052 for $p=5\bmod12$ and [the linear comparison note](2026-12-07-the-rational-cm-isomorphism-and-the-original-quaternion-extension-at-eleven-modulo-twelve.md) for $p=11\bmod12$). Put $d=b/a$ in $\mathbf Q^\times/\mathbf Q^{\times3}$. For $p$ sufficiently large, the following hold for **this single $E$ and $p$**, if $J$ is noncubic and $v_pJ\ge4$.

* If $d$ is trivial, the original twist $E_*^{(u)}$ has a nonzero $p$-Selmer class over $\mathbf Q$ restricting to zero at $p$.
* Otherwise let $F=\mathbf Q(\sqrt[3]d)$. There is a nonzero class in $\mathrm{Sel}_p(E_*^{(u)}/F)$ vanishing at every place above $p$ and having zero corestriction to $\mathbf Q$. Thus this is a new class compared with the Selmer group over $\mathbf Q$.
* Set $F=\mathbf Q$ in the first case. In both cases $D=F(E_*^{(u)}[p])$ has an everywhere unramified elementary abelian extension of degree $p^2$ in which every prime above $p$ splits. Its conjugation module over $F$ is the original two-dimensional $p$-torsion of $E_*^{(u)}$. The assertion concerns the ordinary $S$-class group, where $S$ consists of the primes above $p$.

In the shallow mixed row $3\parallel p+1$, $U=2x^3$, $p\mid V=16-U$ of R2058, one can take $F=\mathbf Q(\sqrt[3]{2p^e})$, with $e=1$ or $2$ as in the actual base-three rotation. Thus here $F$ is fixed by $p$, with no dependence on the other primes in $V$ or on its size. The class obtained by transfer need not come from a Mordell–Weil point on the non-CM curve.

## 1. Bounded-denominator division on the fixed elliptic curve

Put $\alpha=\sqrt[3]a$ in its real embedding. The isomorphism $E_a^0\to E_1^0$ given by $(x,y)\mapsto (x/\alpha^2,y/a)$ takes (1) to
$$
P'=\left(-\frac{\sqrt[3]J}{12},\frac v{24}\right).
$$
In particular $12x(P')$ is an algebraic integer. Suppose $P=nQ$. Then $Q'$ obtained by the same map is defined over $\mathbf Q(\alpha)$, of degree at most three, and its three conjugate $x$-coordinates all have the same archimedean absolute value (they are $x(Q)/\alpha^2$ times cube roots of unity). The same is true of $P'$. At any finite place where $x(Q')$ is nonintegral, the point lies in the formal group at infinity of the integral equation $y^2=x^3+1$. In its integral parameter $w=-x/y$, $v(x)=-2v(w)$ and $v([n]w)\ge v(w)$. Thus $v(x(P'))\le v(x(Q'))$, even at primes of bad reduction of this equation. Hence $12x(Q')$ is also an algebraic integer. The sum of nonarchimedean contributions to either absolute logarithmic $x$-height is at most $\log12$, and each archimedean contribution is the same. Consequently for $S=P',Q'$,
$$
 2\widehat h(S)=\log^+|x(S)|+O(1).
 \tag{2}
$$
The constant is absolute: we use the height comparison on the **fixed** $E_1^0$. Among nontorsion points of degree at most three on this curve, Northcott gives $\widehat h(S)\ge c_0>0$.

Use a fixed complex period lattice and the logarithm in a fundamental parallelogram centered at zero. When $|x(Q')|>C n^2$ with $C$ sufficiently large, its representative $z$ satisfies $|z|\asymp |x(Q')|^{-1/2}$ by the pole of $\wp$. Then $nz$ belongs to a fixed small disk at zero, so no period is subtracted and $|x(P')|\ll |x(Q')|/n^2$. By (2), $n^2\widehat h(Q')\le\widehat h(Q')+O(1)$, impossible for $n$ sufficiently large. Therefore
$$
 |x(Q')|\le Cn^2,\qquad \widehat h(Q')\ll\log(2n).
 \tag{3}
$$

Write the fundamental logarithm of $P'$ as $L=nz+m_1\omega_1+m_2\omega_2$, with $|m_1|+|m_2|\ll n$ from the bounded parallelogram. Apply Bosser–Surroca, Theorem 4.2 (David's Theorem 2.1 specialized there), over $\mathbf Q(\alpha)$ on $E_1^0$. If a second point is wanted in their indexing, take the fixed rational point $(-1,0)$ with coefficient zero. All parameters except the coefficients and $\widehat h(Q')$ are bounded absolutely: the curve is fixed and the field degree is at most three. With their $r=1$, (3) directly gives
$$
 -\log|L|\ll (\log(2n))^2(1+\log\log(3n))^7.
 \tag{4}
$$
Here the dummy torsion point has zero height and the lower bound applies because $P'$ is nontorsion. In the other direction $|\wp(L)|\ll |L|^{-2}$ on the chosen parallelogram (including its bounded part away from zero), and (2) gives $-\log|L|\ge n^2\widehat h(Q')-O(1)\ge c_0 n^2-O(1)$. This contradicts (4) for all large $n$. The bound is uniform in the cubic twisting class and in the original point. The equality of absolute values at **all** archimedean embeddings and the finite denominator bound after untwisting are both used. [Bosser–Surroca, Theorem 4.2, pp. 5–6](https://arxiv.org/pdf/1208.2693#page=6).

For an actual noncube exception with $k=M$, the field of the four halves of $P$ over $C=M(\sqrt[3]a)$ is the original $N=\mathbf Q(\mathbf P E[3])$, with $[N:C]=4$; this follows from the block-sum identity $[B(t_i)]=[1-t_i/12]$ proved in [the linear comparison note](2026-12-07-the-rational-cm-isomorphism-and-the-original-quaternion-extension-at-eleven-modulo-twelve.md). It uses only the original noncube $S_4$-image and $J-1728=-3v^2$ and so also applies to $5\bmod12$. There is no rational nonzero $2$-torsion on $E_a^0$ since $a$ is noncubic. Any rational torsion point would have odd order and would be halved over $\mathbf Q$, putting all its halves in $C$. This proves that our $P$ is nontorsion.

## 2. The stricter local condition at $p$

Work over $L_p=\mathbf Q_p(\sqrt[3]a)$ of ramification index at most three. The fixed good curve $E_1^0$ has formal logarithm identifying its entire positive-depth disk with $\mathfrak m_{L_p}$: every positive valuation is at least $1/3>1/(p-1)$. As $v_pJ\ge4$, the reduction of $P'$ is one of the rational points $T=(0,\pm1)$ of order three. At $T$, $x$ is an étale parameter, and translation gives a parameter of the formal group with the same valuation. Therefore the logarithm of $P'-T$ has valuation $v_pJ/3>1$. Dividing it by $p$ leaves positive valuation. Since multiplication by $p$ is also invertible on order-three points, $P'\in pE_1^0(L_p)$. Twisting back and composing restriction and corestriction, whose product is the local degree prime to $p$, proves $P\in pE_a^0(\mathbf Q_p)$. No assertion here requires identifying this strict class with a generator of a Mordell–Weil lattice.

## 3. The original relative class, with all local conditions

Over $F$ there is a genuine isomorphism $\iota:E_a^0\to E_b^0$, $(x,y)\mapsto(\lambda^2x,\lambda^3y)$, where $\lambda^3=b/a$ and $\lambda\in F$. Let $R=\iota(P)$. The section $R$ stays nonzero modulo $pE_b^0(F)$: the restriction of the nonzero $\mathbf Q$-Kummer class of $P$ to $F$ is injective, since its degree is $1$ or $3$. At every $p$-adic place it is zero by §2. For $[F:\mathbf Q]=3$, the three conjugates of $R$ have the same ordinate and the abscissae obtained by multiplication by the three cube roots of unity; their sum is zero, equivalently $1+[\zeta_3]+[\zeta_3]^2=0$ on $E_b^0$. Hence the Kummer class of $R$ has zero corestriction to $\mathbf Q$.

The same global $T$ identifies the $p$-Kummer local conditions of $E_*^{(u)}$ and $E_b^0$ over both $F$ and $\mathbf Q$. Indeed, away from $p$ both curves are potentially good, by integrality of $J$ and of the CM $j=0$. Over a common prime-to-$p$ local extension they have good reduction. To see one can take the degree prime to $p$, the finite geometric inertia groups act faithfully on good special fibers, of orders dividing $24$ (or $12$ in characteristic three); kill their simultaneous finite image, and keep the closed degree-one Frobenius subgroup in the resulting local quotient. Its open inverse image gives a common totally ramified extension of prime-to-$p$ degree. At good reduction away from $p$ the $p$-Kummer condition is unramified, hence identical after the given residual isomorphism. The exact inverse image of the condition over the extension is the original one: for a local point cocycle this follows by restriction/corestriction on $H^1(F_w,E)[p]$ and multiplication by a unit modulo $p$. No Galois hypothesis on the extension is required.

At a place above $p$ take a further extension giving good reduction to both curves. They have potentially good tame defect dividing $12$ over $\mathbf Q_p$ ($p>37$); by adjoining a twelfth root of $p$ over an unramified extension if necessary both become good. One may take the extra unramified degree prime to $p$ (or use that inertia already vanishes after this tame extension). The compositum with $F_w$ has absolute ramification index at most $36<p-1$; the further degree is prime to $p$. Raynaud's full faithfulness extends $T$ to the finite flat $p$-kernels, including its inverse. For an abelian scheme over a local integer ring, the flat $H^1$ of that kernel is exactly the local Kummer subgroup (use reduction and Lang's theorem on the connected special fiber). Thus the true local conditions agree, and descend by the preceding restriction/corestriction argument. The real and complex cohomology vanishes at odd $p$. Transfer now puts the nonzero strict class in $\mathrm{Sel}_p(E_*^{(u)}/F)$, with its zero corestriction preserved. In degree three, its intersection with restrictions of classes over $\mathbf Q$ is zero since the composite is $3$.

Over $D$ the class is a homomorphism to the original $E_*^{(u)}[p]$. It stays nonzero because the degree of $D/F$ divides $2(p^2-1)$, prime to $p$; its image is $\mathrm{Gal}(D/F)$-stable. The marked group contains a nonscalar Cartan element over $FM$: its rotation group over $M$ has order at least $(p+1)/3$ (R66), which drops by at most $3$ in $FM$. Such an element is irreducible over $\mathbf F_p$. Hence the image is the full two-dimensional space. The class is already zero at $p$. At every other finite prime the original curve has acquired good reduction over $D$, since its finite true inertia acts faithfully on its $p$-torsion (no nontrivial prime-to-$p$ finite inertia element can become trivial modulo $p$). Its Kummer classes are unramified there. This constructs the stated quotient of the ordinary $S$-class group using precisely the original point and comparison.

Finally, on the shallow $U=2x^3$ row one has $[a]=[J]=[2V]$, and the same original cubic rotation satisfies $[\Gamma]=[V]^{-1}=[4p^e\gamma]$. The inverse orientation is fixed by $p\mid V$ and $v_p\gamma\equiv v_pJ\bmod3$: the alternative $[\Gamma]=[V]$ would give $e=0\bmod3$. Therefore $[b]=[\gamma^2]=[4p^e V]$, so $[b/a]=[2p^e]$. R294 (294.8) gives $v_pJ\ge3$ for every original positive valuation, while the shallow row has $p\mid V$ and $3\nmid v_pJ$. Thus $v_pJ=v_pV\ge4$; the complement $F$ is genuinely cubic as $e=1,2$. This proves the fixed-$F$ assertion with no bound on the remaining twisting factors.
