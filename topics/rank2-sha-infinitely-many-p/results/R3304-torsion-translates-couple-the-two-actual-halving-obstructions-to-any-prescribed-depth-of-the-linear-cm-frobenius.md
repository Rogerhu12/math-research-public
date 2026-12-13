# R3304 — Torsion translates couple the two actual halving obstructions to any prescribed depth of the linear CM Frobenius

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-torsion-translates-couple-the-two-actual-halving-obstructions-to-any-prescribed-depth-of-the-linear-cm-frobenius.md)。以下保留全部证明正文。

# Torsion translates couple the two actual halving obstructions to any prescribed depth of the linear CM Frobenius

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, with $\omega$ a primitive cube root of unity. Fix independent rational points $P,Q$; for the original localization index $e_p$ use the two prescribed rational basis points. Fix an integer $k\ge1$, a generator $T$ of the rank-one $\mathcal O/2^k$-module $A[2^k]$, and a finite abelian extension $H/K$ of odd conductor. There are $\gg_{k,H,P,Q}\log X$ good ordinary rational primes $p\le X$ splitting completely in $K(A[2^k])$ and the normal closure of $H/\mathbf Q$, at which the original rational logarithm is primitive and the following identity holds at a marked place:
$$
       a+[\omega]b=[U_k]T_1,\qquad
       U_k=(\psi(\mathfrak p)-1)/2^k\bmod2,\qquad T_1=[2^{k-1}]T.      \tag{1}
$$
Here $\mathfrak p\mid p$ in $K$; the Frobenius endomorphism is $\psi(\mathfrak p)$, the two actual halving translations of $P,Q$ at the marked place are $a,b\in A[2]$, and both sides are compared in the same reduction of $A[2]$. The mark is a prime over $\mathfrak p$ in an algebraic closure. Moreover the two-primary part of the reduction of one integral combination
$$
            [u(m+n)+2n]P+[\omega(m+n)]Q
$$
is exactly $-T$, of order $2^k$. Here $u$ is a fixed odd integer, $m$ is odd and $n$ is even. In particular on this set $a+[\omega]b=0$ holds precisely when the marked Frobenius splits the next linear division layer $K(A[2^{k+1}])$.

At $k=1$, after imposing a sufficiently deep fixed odd ray as part of $H$, the nonidentity Gaussian central class of the [joint quadratic and weight-four test](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md) is exactly $U_1=1$. Thus (1) makes its local condition and the actual halving conditions comparable over the same $\mathbf F_4$. The counting bound permits $U_k=0$ throughout. It gives no positive count for the nonidentity class alone.

## The shifted CM lattice

Choose an odd ideal $\mathfrak d$ whose ray class field contains $H$, its conjugate, and $K(A[2])$, increasing its odd part at any of the old primes as needed. Such an odd modulus exists for the latter field since $K(A[2])=K(\sqrt[3]{225})$. Write $D=N\mathfrak d$ and $L=K(A[2^k])$. As all CM endomorphisms are defined over $K$, $L/K$ is abelian, and $L/\mathbf Q$ is normal. Work outside the primes of bad reduction, those over $2D$, and the ramified primes of these fixed fields.

Use the two independent points $R_1=[u]P+[\omega]Q$, $R_2=[u+2]P+[\omega]Q$ of the [unshifted CM sieve](../notes/2026-12-13-one-cm-linear-relation-on-the-two-actual-halving-translations-at-logarithmically-many-primitive-ordinary-study-primes.md). Set $R^0=[m]R_1+[n]R_2$, $R=R^0+T$, with $B/2\le m,n\le B$, $m$ odd and $n$ even. For fixed sufficiently large odd $u$,
$$
 \widehat h(R)=\widehat h(R^0)\gg u^2(m+n)^2\widehat h(P).
$$
The implied constant is independent of $u$ once $u$ exceeds a fixed bound depending on the two points. All translated base points $[\alpha](R_1+T)$, $(\alpha)\mid\mathfrak d$, are nontorsion. A compact return neighborhood therefore keeps the local denominator functions of these multiples bounded at every archimedean and excluded place of $L$. Translates of a fixed neighborhood of zero in the closure of the even sublattice give $\gg B^2$ returns in the square.

Use heights and logarithmic prime weights normalized by $[L:\mathbf Q]$. For each such return, ideal Möbius inversion gives the total denominator weight
$$
 \sum_{\operatorname{Ann}_{\mathcal O}(\bar R)=\mathfrak d}
   \frac{\operatorname{depth}_{v}([D]R)\log Nv}{[L:\mathbf Q]}
       =\varphi_K(\mathfrak d)\widehat h(R)+O(1).                        \tag{2}
$$
Indeed for each ideal divisor $(\alpha)$ of $\mathfrak d$ the denominator sum of $[\alpha]R$ is $N(\alpha)\widehat h(R)+O(1)$ under the local bounds. At every prime in its support the formal depth equals that of $[D]R$, because the intervening endomorphism has unit differential there. Inversion gives (2). The negligible repeated-depth estimate of the unshifted sieve works over the fixed field $L$ by the [verified fixed-field specialization of the three-coordinate height inequality](../notes/2026-12-13-almost-all-height-in-each-primitive-miller-shift-is-squarefree-and-its-rational-primes-read-the-original-cyclotomic-frobenius-digit.md). More explicitly, its application to $(x^3,-y^2,225)$ for $[D]R$ bounds the normalized denominator contribution of depth at least two by $12\epsilon D^2\widehat h(R)/(1+\epsilon)+O_{\epsilon,L,A}(1)$. Choose $\epsilon$ in terms of $\mathfrak d$ so that this costs at most one quarter of the main term, up to a fixed additive error.

Suppose that $v$ lies over a rational prime inert in $K$. For any arithmetic Frobenius $\sigma$ at $v$, the two points $[D]R$ and $\sigma([D]R)$ have the same positive formal depth at $v$. Their difference has at least this depth. Multiplication by $2^k$ kills the term $[D](T-\sigma T)$, and multiplication by the conjugate of $\omega-\bar\omega$ gives, up to sign, the rational point $[3\cdot2^kD(m+n)]Q$. Its whole denominator over $\mathbf Q$ is bounded by
$$
                 (3\cdot2^k D)^2(m+n)^2\widehat h(Q)+O(1).
$$
This also bounds the normalized sum over all inert places of $L$, since they are unramified and the weights of a rational prime over $L$ sum to its rational weight. Choose $u$ so large that this costs at most another quarter of the main term. Consequently simple primes over split rational primes contribute $\gg B^2$ at each return.

At such a place, arithmetic Frobenius fixes $K$ and hence $R^0$. The reductions of $R$ and $\sigma R$ both have odd order, by their annihilator and Frobenius conjugation. Their difference is the reduction of the two-primary element $T-\sigma T$, so it is zero. Prime-to-$p$ torsion reduces injectively and the $\mathcal O$-action commutes with $\sigma$. Since $T$ is an $\mathcal O$-generator, $\sigma$ fixes all of $A[2^k]$. In particular $v$ has residue field $\mathbf F_p$. Now $\psi(\mathfrak p)$ fixes $\bar R$ and is congruent to one modulo $\mathfrak d$, giving the ray splitting. The reduction of $R^0=\!R-T$ has the asserted exact two-primary component.

The point $[D]R$ has formal depth one, and $\#A(\mathbf F_p)$ is a $p$-unit for all sufficiently large primes here by the rational three-torsion and the Hasse bound. As the order of $\bar R$ divides $D$, its normalized logarithm is a unit. The torsion translate has zero logarithm. Thus at least one of the original rational logarithms is primitive. For each marked split $p$, the admissible pairs $(m,n)$ lie in a translate of the lattice defined by $[D]([s]R_1+[t]R_2)=0$ on reduction. Each nonzero vector in that lattice satisfies $\log p\ll s^2+t^2$ by the global height upper bound and independence of $R_1,R_2$. Also $\log p\ll B^2$ whenever $p$ occurs. The disk packing estimate yields $O(B^2)$ total weighted contribution per rational prime, including the bounded number of marks. The total weight is $\gg B^4$. Taking $B$ a sufficiently small fixed multiple of $\sqrt{\log X}$ proves the count.

The odd-order point $\bar R$ is divisible by two over $\mathbf F_p$. Let $2T'=T$, $T'\in A[2^{k+1}]$. The halving translation of $T$ equals $(\psi(\mathfrak p)-1)T'=[U_k]T_1$. Additivity of the halving map on $R=R^0+T$, the parities of $m,n,u$ and the fact that $A[2]$ has exponent two prove (1). The action on $A[2^{k+1}]$ is trivial exactly when $U_k=0$.

## The Gaussian condition in the same coordinates

Put $w=\sqrt{-3}=1+2\omega$. The Gaussian ring class field of conductor six in the joint test equals
$$
                         D_G=K(i,\sqrt w).
$$
To verify the identification, consider $p\equiv1\bmod12$ and a primary Gaussian prime $g$ above it. The [Gaussian biquadratic reciprocity law, Theorem 3.14](https://websites.math.leidenuniv.nl/algebra/cft.pdf#page=25) gives
$$
            (-3/g)_4=(g/(-3))_4=g^2\bmod3.
$$
Indeed $-3$ is primary of norm $9$, so the sign is $+1$, and the quartic exponent in $\mathbf F_9$ is two. The residue of $g$ has norm one and is in $\{1,-1,i,-i\}$. Its square equals $-1$ exactly when the odd real coordinate $a_G$ of $g$ is divisible by three. The splitting field of $X^4+3$ is $K(i,\sqrt w)$; it is quadratic over $K(i)$ since the valuation of $w$ at a prime over three there is one. At a prime split in $K(i)$ its remaining Frobenius is nonidentity exactly when this quartic symbol is $-1$. In the conductor-six ring class field the same condition $3\mid a_G$ picks out the central involution, and that field too is quadratic over $K(i)$. The two fields have the same completely split rational primes, hence agree by Chebotarev and normality over $\mathbf Q$.

At the dyadic place of $K$, the three quadratic characters of $D_G/K$ correspond to $d=-1,w,-w$. Their respective residues modulo four are $1+2a$ with $a=1,\omega,\omega^2$ modulo two. None is a square modulo four, since the only residual square root of $1$ is $1$ and every lift of $1$ squares to $1$ modulo four. The quadratic orders generated by $\sqrt d$ are maximal locally: a larger quadratic order would have a generator $(c+\sqrt d)/2$, requiring $c^2\equiv d\bmod4$. Their discriminants are therefore $4d$, and all three quadratic conductors have exponent two. Consequently the local Artin map induces an isomorphism
$$
          (1+2\mathcal O_2)/(1+4\mathcal O_2)
                 \ \simeq\ \operatorname{Gal}(D_G/K).
$$
Indeed each of its three quadratic quotients is ramified and trivial on $1+4\mathcal O_2$, and the residue-unit group has odd order.

Enlarge the odd part of the original ray to include the odd conductor of $D_G/K$, so local units congruent to one there act trivially. For a retained prime with $k=1$, $\psi(\mathfrak p)$ generates $\mathfrak p$ and is one on this odd conductor. Global reciprocity identifies its dyadic class with Frobenius in $D_G/K$ up to inversion, which is immaterial here. Write $\pi=\psi(\mathfrak p)\equiv1+2U_1\bmod4$. Then
$$
 p=N\pi\equiv1+2\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}(U_1)\pmod4 .
$$
Thus $p$ splits in $\mathbf Q(i)$ precisely for $U_1=0,1$. The zero digit splits $D_G$ itself and the digit $1$ gives the desired central involution. For a nonzero right side $c$ of (1), its four solutions $(a,b)$ contain exactly one independent pair over $\mathbf F_2$: the other three are precisely the solutions with $a=0$, $b=0$ or $a=b$. For zero right side there are three independent pairs and the zero pair. The shifted sieve prescribes the equation, with no control yet on which of its solutions occur at the primitive rational logarithm primes.
