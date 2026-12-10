# The half product on the original signed labels, a negative-norm coefficient ideal, and unbounded quadratic fields excluded at every 7-mod-8 level

**Proved.** Let $p>37$ be an actual nonsplit-normalizer exceptional prime of a non-CM $E/\mathbf Q$, let $K=\mathbf Q(\sqrt{-d})$ be its true rotation field with $d>0$ squarefree, and put $L=(p^2-1)/4$. Write $J=A/b^p$ in lowest terms with $b>0$, including $b=1$. If $p=3\bmod4$, put $M=\mathbf Q(\sqrt{pd})$ and denote by $\mathfrak p$ its unique ramified prime over $p$.

There must be an integral ideal $\mathfrak b$ of $M$ of norm $b$, supported at one and only one prime above each prime divisor of $b$, with
$$
          \mathfrak p\mathfrak b^L=(\gamma),\qquad N\gamma=-p b^L.
          \tag{1}
$$
In particular $[\mathfrak p]\in L\operatorname{Cl}(M)$; in the narrow class group the specified mixed-sign principal class $s$ satisfies $[\mathfrak p]-s\in L\operatorname{Cl}^+(M)$. For integral $J$ a generator of $\mathfrak p$ of norm exactly $-p$ is required. These statements apply to every denominator, including when all true poles are inert in $K$.

For *each* $p>37,\ p=7\bmod8$, infinitely many different imaginary quadratic fields $K$, with both two and three inert, are excluded from being the actual field of that coefficient for **every** rational invariant. They have three odd discriminant factors varying in the construction below, all 3 modulo 4, satisfying the original individual ramified-prime reciprocity conditions; $p$ itself is inert. In each example a totally real unramified cyclic quartic extension of $M$ maps $[\mathfrak p]$ to an element of exact order two, contradicting (1). In particular both the coefficients and the excluded discriminants are unbounded. This is an exclusion of specified fields, not a classification of all rotation fields.

## The actual signed half product

Use the norm form $Q$ and quadratic character $\chi$ of the [quadratic norm-shell unit](R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole.md). From each unordered pair $\{\pm P\}$ in $E[p]\setminus0$ choose one point. Then
$$
        S=\prod_{\{\pm P\}}\psi_2(P)^{\chi(Q(P))},\qquad W=S^2.
$$
Indeed $\psi_2(-P)=-\psi_2(P)$, and the sum of all the half-set exponents is zero, since it is half the sum over the full set. Changing the representative choices can only negate $S$. The class and the expressions squared below have no dependence on these choices. Let $\omega_2=\chi(\det\rho_{E,p})$ and $\theta=\omega_2\kappa_K^{(p-1)/2}$. The exact Galois transformation law is
$$
                      \sigma S=\omega_2(\sigma) S^{\theta(\sigma)}.
                      \tag{2}
$$
To prove it, write the transformed representative for each pair as its chosen representative times a sign. Each sign contributes once independently of the exponent, since every exponent is odd. Their product is the permutation sign of $\sigma$ on all nonzero vectors: permuting whole pairs is even, and exchanging points in a pair is odd. This permutation sign is the quadratic determinant character. Elementary unipotent matrices have odd order and act evenly, whereas a diagonal $\operatorname{diag}(a,1)$ acts on each of the $p$ rows as multiplication by $a$ on $\mathbf F_p$; its sign on each row is $\chi(a)$ by cyclicity of $\mathbf F_p^\times$. These elements generate $\operatorname{GL}_2$, and adding the fixed zero vector does not change the sign. Finally the transported exponent is $\theta(\sigma)\chi(Q(P))$ by the norm-scaling formula, proving (2).

Put $p^*=(-1)^{(p-1)/2}p$, and let $\delta=1$ for $p=1\bmod4$ and $\delta=-d$ for $p=3\bmod4$. Thus $\omega_2$ defines $p^*$, and $\omega_2\theta$ defines $\delta$ (the trivial character when $\delta=1$). Equation (2) says that $S+S^{-1}$ lies in the rational line $\sqrt{p^*}\mathbf Q$, and $S-S^{-1}$ lies in $\sqrt{\delta}\mathbf Q$, allowing zero in either statement. The previous result gives $W+W^{-1}=C/b^L$ reduced. Since $L$ is even, absorb $b^{L/2}$ into the two rational line coordinates. There are integers $u,v$ such that
$$
               C+2b^L=p^*u^2,\qquad C-2b^L=\delta v^2.             \tag{3}
$$
The integrality follows prime by prime because $p^*,\delta$ are squarefree integers; an integer which is a squarefree integer times a rational square has integral square coordinate. Both coordinates are coprime to $b$ by $(C,b)=1$. In particular $C/b^L\ge2$ if $p=1\bmod4$, and $C/b^L\le-2$ if $p=3\bmod4$.

In the latter case subtracting the two equations yields $d v^2-pu^2=4b^L$. Set
$$
                      \gamma=(pu+v\sqrt{pd})/2 .
$$
Its trace $pu$ and norm $-p b^L$ are integers, so $\gamma\in\mathcal O_M$. The coefficient $p$ is unramified inert in $K$, and $p\nmid b$; it ramifies in $M$ and contributes ideal exponent exactly one. Every $q\mid b$ splits in $M$, is odd, and does not divide $\operatorname{Tr}\gamma$. Hence exactly one prime above it divides $(\gamma)$; its exponent is $L v_q b$ by the norm. These are all the factors. At the real places $\gamma$ has opposite signs since its norm is negative. Any two mixed-sign principal ideals define the same narrow class, by changing the sign of one generator if needed and dividing the generators. This proves (1). The earlier [R1529](R1529-original-oriented-denominator-norm-and-two-real-quadratic-rays.md) uses an evaluation at a translated Mordell point and a marked second curve on four fixed denominator branches; it obtains different powers and a principal oriented denominator ideal there. The [earlier ring-class relations for a real mirror](R2119-the-real-mirror-ring-classes-at-all-original-poles-and-the-actual-coefficient-primes.md) concern the field defined by $-3(J-1728)$ and its split coefficient prime. Here $\mathfrak p$ is ramified in $\mathbf Q(\sqrt{pd})$, and (2) is obtained from the original two-division polynomial at all signed $p$-labels, with no extra division or small-prime marking.

## Construction of a quartic obstruction

Fix any $p>37,\ p=7\bmod8$. Choose any two distinct primes $r_1,r_2\ne p$ congruent to $11\bmod24$ and square modulo $p$. They may be chosen above any bound by Dirichlet and the Chinese remainder theorem. Put $d_0=r_1r_2$ and $H=\mathbf Q(\sqrt{d_0})$. Then $d_0=1\bmod24$, the fundamental discriminant is $d_0$, and $2,3,p$ all split in $H$; denote the two places over $p$ by $P,\bar P$.

Choose a totally positive $\alpha_0\in\mathcal O_H$ with the following simultaneous local data.
At $P$ its valuation is one and $\alpha_0/p$ has a nonsquare residue modulo $P$. At $\bar P$ it is a unit with nonsquare residue. At the two dyadic slots its values are $1,5\bmod8$, respectively. At the two 3-adic slots choose units with product $p\bmod3$, for example $1,p$. At the primes dividing $d_0$ choose units congruent to 1 modulo those primes. These data exist by the Chinese remainder theorem on ideals; the first slot is a congruence modulo $P^2$. Adding a sufficiently large positive rational multiple of the modulus achieves total positivity without changing the local data.

The integral ideal $A_0=(\alpha_0)/P$ is coprime to $24p d_0$. In its narrow ray class modulo $24p d_0$ there are infinitely many prime ideals $R$ of degree one, avoiding these places: the prime ideal theorem in a ray class gives positive density among all prime ideals, whereas residue degree at least two contributes $O(\sqrt x)$ up to norm $x$ in a quadratic field. Choose such an $R$ of prime norm $r$. There is a totally positive $y\in H^\times$ with $R/A_0=(y)$ and $y\equiv1$ at the full ray modulus. Thus $\alpha=y\alpha_0$ is totally positive integral with $(\alpha)=PR$, $N\alpha=pr$. Its $P$-unit after division by $p$, its $\bar P$-unit, and all its small-prime residues are as prescribed. Distinct unbounded norms $r$ occur since a rational split prime has only two primes above it.

The two nonsquares at $p$ multiply to a square, so $(r/p)=1$. The two dyadic units have product 5 modulo 8, whence $r=5p^{-1}=3\bmod8$. The 3-adic prescription gives $r=1\bmod3$. Let $K=\mathbf Q(\sqrt{-d_0r})$. Its fundamental discriminant is $-d_0r$; two and three are inert because this is 5 modulo 8 and 2 modulo 3. The coefficient $p$ is inert since $d_0r$ is a nonzero square modulo $p$ and $p=3\bmod4$. Every odd discriminant prime $l=r_1,r_2,r$ is 3 modulo 4 and $(l/p)=1$, so quadratic reciprocity gives $(-p/l)=1$, the necessary original reciprocity condition at these primes. No $1\bmod4$ ramified prime or split small ideal is being used to exclude this family.

Write $M=\mathbf Q(\sqrt{d_0 p r})$. Construct
$$
               T=H(\sqrt{\alpha},\sqrt{\bar\alpha}) .
$$
The two radicals are independent over $H$, since the odd valuations at $P,\bar P$ occur separately. The field is normal over $\mathbf Q$, of degree eight, and contains $\sqrt{pr}=\sqrt{\alpha}\sqrt{\bar\alpha}$. Over $M$ the Galois group is cyclic of order four: extend the nonidentity automorphism of $H$ by $\sqrt{\alpha}\mapsto\sqrt{\bar\alpha}$, $\sqrt{\bar\alpha}\mapsto-\sqrt{\alpha}$. This has order four, reverses both $\sqrt{d_0},\sqrt{pr}$, and fixes their product. All embeddings are real by total positivity.

At $p,r$, the field $H$ splits and only one of the radicands has odd valuation at each of the two places. The other radicand is a unit at an odd prime, so adjoining its root is unramified or trivial. Thus $T/\mathbf Q$ has ramification index two there, already accounted for by $M$. At each $r_i$, $H/\mathbf Q$ ramifies with index two, both radicands are odd-prime units, and $M/\mathbf Q$ also has index two there. All other odd primes are unramified. At two, both radicands are $1\bmod4$ in both split slots of $H$, so adjoining each square root is unramified or trivial: the shifted polynomial for $(1+\sqrt{\alpha})/2$ is integral with odd discriminant, and likewise for its conjugate. Therefore $T/M$ is unramified at every finite and real place and yields an ordinary ideal-class quotient $C_4$.

At $p$, the unit slot of $\alpha$ in $H$ is a nonsquare. Its root gives the unramified quadratic extension of $\mathbf Q_p$, which remains nontrivial over the ramified quadratic $M_{\mathfrak p}$. Locally $T/\mathbf Q_p$ has ramification index two and degree four (one ramified radical and one unramified quadratic radical). Accordingly $\operatorname{Frob}_{\mathfrak p}(T/M)$ has order exactly two. But $4\mid L$ since $p=7\bmod8$. Every $L$-th power of an ordinary ideal class maps trivially to this cyclic quartic quotient. This contradicts (1), and rules out the entire specified family independently of $J$ and all its poles.