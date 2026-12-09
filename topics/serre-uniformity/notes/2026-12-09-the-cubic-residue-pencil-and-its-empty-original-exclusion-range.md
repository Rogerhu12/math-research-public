# Scope of a cubic-residue pencil for the width-six Mordell targets at $p\equiv1\bmod3$

This note records an exact three-curve Selmer calculation and why its proposed small-dimension test leaves the existing exceptional-prime problem unchanged. It also records the earlier all-inert test. No new exclusion of an original prime is counted.

Write $A_u:Y^2=X^3+u^2$. For $p>37$ an attained nonsplit-normalizer prime with $p\equiv1\bmod3$, [R15](../results/R15-ramification-splitting-and-cube-numerator.md) gives $J=Mv^3$ with $M>0$ cube-free and prime to $6p$; every prime dividing $M$ is a true pole. Let $d$ be the signed squarefree representative of $[J-1728]$. Throughout the tests below $d,-3d$ are both nonsquares and neither $\mathbf Q(\sqrt d)$ nor $\mathbf Q(\sqrt{-3d})$ is $\mathbf Q(\zeta_3)$.

## The discriminant point and the all-inert test

Write $J-1728=dz^2$ and put $x=Mdv/4,\ y=Md^2z/8$. Then

$$
            y^2=x^3-27d^3M^2,\qquad J=64x^3/(d^3M^2).

$$
This gives a non-torsion rational point on the curve three-isogenous to $A_M^{(d)}$. Indeed $xy\ne0$; there is no rational three-torsion, since the abscissa-zero possibility and the other roots of the three-division polynomial require respectively that the coefficient or its $-3$ multiple be a square. Rational Mordell-curve torsion has exponent dividing six: at good primes $\ell=2\bmod3$, counting abscissas gives $\#A(\mathbf F_\ell)=\ell+1$; take $\ell=5\bmod36$, additionally avoiding $-1\bmod r$ for any proposed torsion prime $r\ge5$.

The [width-six table](../results/R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) gives $A_{sM}^{(d)}$, where $s=2^k p^j,\ k=0,1,\ s=\pm1\bmod9$. Suppose $3\nmid d$, two ramifies in $T=\mathbf Q(\sqrt d)$, and all odd primes of $pM$ are $1\bmod3$ and inert in $T$. They are then inert in $T'=\mathbf Q(\sqrt{-3d})$ too. Suppose the imaginary field among $T,T'$ has ordinary class number prime to three. Scholz gives the same for the real field. For both $u=sM,M$, the two isogeny descents into the coefficients $a=d^3u^2$ and $-27a$ use norm-cube classes in $T,T'$, via $y-\sqrt a$ and its counterpart. A single prime over a rational prime forces valuation zero modulo three by the norm. This covers two, all odd primes of $d$, all odd primes of $u$, and three in $T'$. At a split place at three in $T$ the factors differing by $2\sqrt a$ differ by a unit, hence both have valuation divisible by three when their product is a cube; the negative-valuation case follows from $2v(y)=3v(x)$. Remaining good places impose the unit condition. The only possible dimension is the real unit. Thus each ordinary finite three-Selmer has dimension at most one.

The two root numbers agree. At $3$ both coefficients are units and are identical modulo 9, with negative sign just for residues $5,7$. At primes of $pM$ the signs are $+1$; at odd $q\mid d$ they are $(-1/q)$. If $d$ is odd, it is $3\bmod4$ and the dyadic sign is negative for both possible valuations $0,2$ of $a$ modulo 6. If $d$ is even, the dyadic valuation is $3,5\bmod6$ and the sign is negative exactly for $d/2=3\bmod4$. Including infinity gives $W=-\operatorname{sgn}(d)W_3$. These are the explicit local signs in [Várilly-Alvarado, §4A](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-p.pdf#page=11). By [Dokchitser–Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf), finite three-Selmer dimension has this parity: there is no rational three-torsion, and the finite quotient of the primary Tate–Shafarevich group by its divisible part has an alternating perfect pairing. The non-torsion point on the source thus forces $W=-1$. The would-be $W=+1$ exclusion already fails the rational discriminant-point test.

## The exact pencil

Now take $p=1\bmod9$, inert in $T$ and hence in $T'$; no ramification condition at 2 or class-number condition is needed here. Set $C_j=A_{Mp^j}^{(d)}$ for $j=0,1,2$. The last two are the distinct specified targets of the same width. Define $S$ as the set of $q\mid M$ split in $T$, $q=1\bmod3$, where $p$ is not a cube modulo $q$. These primes split in both fields. For $F=T,T'$ put $a_F=d^3M^2,-27d^3M^2$ respectively. Let $V_F$ be the global norm-cube space satisfying the Kummer conditions for the isogeny into $Y^2=X^3+a_F$ outside $S$. Its dimension $n_F$ is finite by the usual sequence of valuations, units modulo cubes, and class-group three-torsion. Write $b_F$ for the rank of its valuation map modulo three at one chosen prime above each $q\in S$.

The conditions outside $S$ coincide on all three curves. At two and three $p$ is a local cube. At a good prime away from three the local subgroup is the unramified subgroup. At an odd ramified place away from three the norm-cube subgroup is zero (the residue norm is squaring and principal units are cubes). At an inert prime $q=1\bmod3$, including $p$, valuation is fixed modulo three and the residue norm induces an isomorphism on units modulo cubes. At $q=2\bmod3,\ q\mid M$, all rational units are cubes. These checks also cover possible overlap of $d,M$; at infinity cubing imposes no condition.

For $q\in S$, choose the split embedding of $F$, put $e=v_qM\in\{1,2\}$, $g=2\sqrt{a_F}$, and let $\operatorname{ind}_q(t)$ be the discrete logarithm of $\bar t^{(q-1)/3}$ in a fixed basis of $\mu_3(\mathbf F_q)$ for a local unit $t$. The two maps $A_F,B_F:V_F\to\mathbf F_3^S$ have rows

$$
         A_F(w)_q=\operatorname{ind}_q\!\left(w^e/g^{v_{\mathfrak q}w}\right),
         \qquad B_F(w)_q=-\operatorname{ind}_q(p)\,v_{\mathfrak q}w .

$$
The isogeny Selmer dimension into the side $a_Fp^{2j}$ is exactly $\dim\ker(A_F+jB_F)$. In fact a local point with $3v(X)<2e$ gives cube class one, since $(Y-\sqrt{a_Fp^{2j}})/(Y/X)^3$ is a principal unit. Equality of the valuations is impossible. In the other branch the two factors with product $X^3$ give the line generated by $p^jg$, attained at abscissa zero. The given row is nonzero on a noncube unit and annihilates precisely that line. This is the single-curve row in [the earlier cubic-residue matrices, §§1–2](../results/R2119-the-exact-dual-three-isogeny-selmer-ratio-on-the-five-field-neighbors.md); here the three matrices on the same fixed $V_F$ are compared.

For maps $A,B:V\to H$ over $\mathbf F_3$, let $n=\dim V,b=\operatorname{rank}B$, and choose $C:H\to V$ with $CB=I-P$, where $P$ is a projection of rank $n-b$. Then
$\dim\ker(A+jB)\le \dim\ker(CA+jI)+n-b$ for $j=1,2$; at $j=0$ the correction is zero. The three eigenspaces of $CA$ are independent. The exact sequence of the two isogenies now gives

$$
         \sum_{j=0}^2\dim\operatorname{Sel}_3(C_j/\mathbf Q)
              \ \le\ \sum_{F=T,T'}(3n_F-2b_F).                    \tag{1}

$$
At $p=1\bmod9$ the three root signs agree in this generality: away from $2,3,p$ the local signs depend only on the prime and the coefficient valuation modulo six. At $p$ the valuations $0,2,4$ all give positive sign. The models are isomorphic at two and three.

## Why the small positive-sign bound cannot test a remaining original input

The particular class $w=y-\sqrt{-27d^3M^2}$ from the rational source point has norm $x^3$. If $w=\gamma^3$, then $N\gamma=x$, and $\gamma+\bar\gamma$ is a rational root of $Z^3-3xZ-2y$. The elliptic curve with this cubic on the right has invariant $1728x^3/(x^3-y^2)=J$. It is a quadratic twist of the original curve. Thus the original absence of a rational 2-isogeny already implies $w\ne0$; for an exceptional $p>37$ that absence follows from [Lemos, Theorem 1.1](https://arxiv.org/abs/1702.01985).

At every $q\in S$, $3v_qx=2v_qM+v_qJ<2v_qM$, since $q$ is a true pole. The first local branch just proved gives the trivial local class for $w$. Both rows on $w$ vanish. Outside $S$ the Kummer conditions are common. Thus the same nonzero class simultaneously belongs to the three Selmer groups for $\phi_j:C_j\to C'_j$ into the $-27$ coefficients. They inject into the ordinary finite three-Selmer groups since $C'_j[\widehat\phi_j](\mathbf Q)=0$. At positive root sign each ordinary dimension is therefore at least two. In particular the right side of (1) must be at least six solely from the rational two-division cubic, the pole property and the specified splitting assumptions. This argument uses neither the depth of any pole nor a marked point on either new target. The condition that the right side be smaller than six cannot exclude any prime surviving these earlier inputs.

For clarity, in the proposed one-split-pole example suppose $3\nmid d$, two ramifies in $T$, the imaginary three-class group is zero, all $q\mid M$ are prime to $d$ and $1\bmod3$, exactly one splits in $T$, and $p$ is noncubic there. Enlarging each $V_F$ to classes with valuation zero modulo three outside that one split pair gives dimensions $1,2$ in the imaginary and real fields; both valuation maps are onto since a power of the ratio of the two prime ideals, with exponent prime to three, is principal. The expression $\dim V+2\dim\ker B$ is increasing under inclusion, so the right side of (1) is at most five. There is additionally an earlier obstruction to this entire proposed original family, for either root sign. The irreducible original two-division field is $S_3$ with quadratic subfield $T$. Its cyclic cubic part over $T$ is unramified at all finite primes. Away from $2,p$, potentially multiplicative inertia on $E[2]$ has order at most two. In the potentially good case a nontrivial inertia action of order three on $E[2]$ requires three in geometric inertia and hence in projective $E[p]$ by faithfulness of prime-to-residue-characteristic good reduction. The projective nonsplit normalizer has order $2(p+1)$ prime to three. This argument includes residue characteristic three, where the finite geometric inertia acts faithfully on the auxiliary $p$-torsion. At $p>37$ the potentially good supersingular fiber has automorphism order prime to three for $p=1\bmod3$, since $j=0$ is ordinary. At 2 the sign field is ramified: an inertia subgroup of $S_3$ containing a transposition cannot also contain a 3-cycle, as its normal wild 2-subgroup would then be trivial and tame inertia would have to be cyclic. There is no extra ramification at a real place in a cyclic extension of odd degree. Hence ordinary class field theory implies $3\mid h(T)$, contrary to the class-number hypothesis either directly or by Scholz reflection. No one-split-pole exclusion should therefore be credited separately.

The earlier proposed rational positive-sign compatibility example has a rational 2-isogeny. It therefore cannot witness a remaining exceptional-prime input. The present scope correction supersedes that interpretation; the exact pencil identity above is retained with its actual arithmetic scope.


## References and scope of their use

Anthony Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Algebra & Number Theory **5** (2011), §4A, Lemma 4.1 and Proposition 4.3, pp. 668–670: the unconditional local root-number formulas used here. This note does not use the conditional density conclusions elsewhere in that article.

Tim Dokchitser and Vladimir Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics **172** (2010), Theorem 1.4: the $p$-parity theorem over $\mathbf Q$, used with the alternating finite Cassels–Tate pairing.

Pedro Lemos, *Serre's Uniformity Conjecture for Elliptic Curves with Rational Cyclic Isogenies*, arXiv:1702.01985v2 (2017), Theorem 1.1: a non-CM rational elliptic curve with a nontrivial rational cyclic isogeny has surjective residual representation for every $p>37$.
