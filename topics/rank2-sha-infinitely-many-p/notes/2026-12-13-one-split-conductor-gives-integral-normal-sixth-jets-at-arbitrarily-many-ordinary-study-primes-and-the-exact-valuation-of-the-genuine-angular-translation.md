# One split conductor gives integral normal sixth jets at arbitrarily many ordinary study primes and the exact valuation of the genuine angular translation

Keep $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $G$ and the invariant derivation $\partial$ of the [untranslated normal-basis theorem](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). Let $p_1,\ldots,p_s$ be any distinct sufficiently large split primes and $n_i\ge1$. Put $M=\prod_i p_i^{n_i}$. There is a positive-density set of rational split primes $q\equiv1\pmod M$ with all the following properties at the same conductor.

Write a doubly primitive $q$-torsion label as $S_{a,b}$ using the two split coordinates. Choose a surjection $l:\mathbf F_q^\times\to\mathbf Z/M$ and let $l_i=l\bmod p_i^{n_i}$. For every $i$ and every $j\bmod p_i^{n_i}$, set
$$
 H_{i,j}=\sum_{l_i(a/b)=j}\partial^6G(S_{a,b}).
$$
At **either** place above $p_i$, the $H_{i,j}$ form an integral normal basis of the unique unramified extension of $K_{\mathfrak p_i}$ of degree $p_i^{n_i}$. In particular, if $c$ is any integral row on $\mathbf Z/p_i^{n_i}$ with coefficients in $\mathbf Z_{p_i}$ and some unit coefficient, then $\sum_j c(j)H_{i,j}$ is a unit at that place. This simultaneous assertion concerns all rows, not just a choice of a Fourier weight.

For the original elliptic translate put
$$
 F_i(Z)=\sum_{a,b\ne0} c\big(l_i(a/b)\big)G(S_{a,b}+Z).
$$
For every formal point $W$ in the chosen algebraic local field, with $d=v_{p_i}(-x(W)/y(W))>0$, one has
$$
                     v_{p_i}(F_i(W)-F_i(O))=6d.                      \tag{1}
$$
The same conductor even supplies **one global integer row** for all the primes: use $[l(a/b)]_M\in\{0,\ldots,M-1\}$, or these representatives minus any fixed integer. Its Taylor coefficient of degree six reduces at $p_i$ to a nonzero row on the $i$th angular quotient, and (1) holds at all the specified primes. For a common nontorsion rational point on the formal groups the respective values of $d$ are simply its actual local depths.

## The trace of the physical old jet

Let $q=\lambda\bar\lambda$, regarding $\lambda$ as a generator, and use $t(d)=\overline{\epsilon(d)}$ and $\psi((d))=\epsilon(d)d$. For any $\alpha$ prime to the old conductor the completed zeta distribution gives
$$
 \sum_{S\in A[\alpha]}G(Z+S)=\alpha\,t(\alpha)^{-1}G([\alpha]Z).
$$
Indeed on the lattice the sum over $\alpha^{-1}\Lambda/\Lambda$ is the completed zeta function for $\alpha^{-1}\Lambda$, equal to $\alpha E_1^*([\alpha]Z)$ with the original lattice. Equivalently the difference has no poles, its antiholomorphic linear terms coincide since $|\alpha|^2=\deg[\alpha]$, and oddness fixes the constant. Reindexing the old translates by $d\mapsto\alpha d$ supplies $t(\alpha)^{-1}$. Differentiation six times, followed by inclusion-exclusion on the two axes, gives the exact trace
$$
 \sum_{a,b\ne0}\partial^6G(S_{a,b})
 =\big(\psi((\lambda))^7-1\big)\big(\psi((\bar\lambda))^7-1\big)\partial^6 G(O).       \tag{2}
$$
Here $\alpha^7/t(\alpha)=\psi((\alpha))^7$ since the old finite multiplier takes values in $\mu_6$. The last factor in (2) is a fixed nonzero element of $K$ by the absolutely convergent $r=6$ Euler product at conductor one. Outside a fixed finite set it is a unit. We exclude that set throughout.

## Compatible Frobenius prescriptions

For each $i$ fix $\mathfrak p_i\mid p_i$ and take $c_i\in\mathbf F_{p_i}^\times$ with $c_i^7\ne1$. In the abelian CM torsion field prescribe the two Frobenius coordinates at $p_i$ of a prime ideal $\mathfrak q$ to be $(c_i,c_i^{-1})$. Its norm is one modulo $p_i$. Also prescribe that norm to be one modulo $p_i^{n_i}$, by lifting the pair to inverse units at precision $p_i^{n_i}$. These compatible prescriptions for all $i$ exist by ray Chinese remaindering, using generators equal to one on the fixed old modulus. The resulting rational degree-one primes satisfy (2) prime to every $p_i$, since the two factors reduce to $c_i^7-1,c_i^{-7}-1$ in either order.

It remains to impose full Frobenius order at $\mathfrak p_i$ on the $q$-angular quotient. Put
$$
             u_i=\psi(\mathfrak p_i)/\overline{\psi(\mathfrak p_i)}.
$$
This has valuations $1,-1$ at the two primes over $p_i$. The extension $L_i=K(\mu_{p_i},u_i^{1/p_i})$ has relative degree $p_i$ over $K(\mu_{p_i})$: at a prime above $\mathfrak p_i$ the valuation of $u_i$ after extension is $p_i-1$. Its Galois group over $K$ acts on this Kummer subgroup by the full cyclotomic action. Hence its abelianization kills that subgroup and its maximal abelian subfield is $K(\mu_{p_i})$. Take a common finite abelian extension $B/K$ containing all the preceding ray data and roots of unity of order $M$. Each $L_iB/B$ still has degree $p_i$ and these extensions are linearly disjoint over $B$, since their degrees are pairwise distinct primes and they are Galois. The already prescribed automorphism of $B$ fixes every $\mu_{p_i}$, and one can choose a lift acting nontrivially over $K(\mu_{p_i})$ for each $L_i$. Chebotarev gives positive density for degree-one prime ideals with this conjugacy class; discarding degree-two primes and passing to rational primes retains positive density. Conjugating the chosen orientation preserves the required nontriviality and unit conditions.

At such a split $q$, the residue of $u_i$ is not a $p_i$th power modulo the chosen factor of $q$. The CM Frobenius ratio of $\mathfrak p_i$ on $A[q]$ is exactly this residue in the indicated coordinates. It consequently generates the quotient $\mathbf Z/p_i^{n_i}$. The field $F_i$ cut out by that angular quotient is unramified at $p_i$ and has just one place over $\mathfrak p_i$, with full residue degree $p_i^{n_i}$. Its conjugate place over $\bar{\mathfrak p}_i$ has inverse ratio and the same degree.

## Integral normality and the valuation

The $H_{i,j}$ belong to $F_i$ and are permuted regularly by its Galois group. They are integral at $p_i$ since each torsion point specializes away from the fixed old poles of $G$. In the cyclic residue extension of degree $e=p_i^{n_i}$ let $\sigma$ generate the Galois group. The trace element in $\mathbf F_{p_i}[\sigma]$ is $(\sigma-1)^{e-1}$. Its value on $\overline H_{i,0}$ is nonzero by (2), so $\overline H_{i,0}$ has minimal annihilator $(\sigma-1)^e$. Its conjugates form a basis of the residue field. Lifting proves integral normality, and any row with nonzero coefficient vector modulo $p_i$ has unit reading.

All the weights in (1) are unchanged by $\mu_6$, as its image has trivial projection in these odd prime-power quotients. The Taylor expansion in $t_0=-x/y$ is integral with only degrees divisible by six. Its sixth coefficient is the asserted row on the $H_{i,j}$ divided by $6!$, hence a unit. All later terms have valuation at least $12d$. This proves (1), also for the single row modulo $M$ since its reduction at $p_i$ only depends on $l_i\bmod p_i$. If $F_i(O)=0$, its value at any such $W$ has precisely the valuation $6d$. Thus this calculation supplies an exact comparison with the unshifted value while leaving open its nonvanishing and the original infinitude of study primes with finite usual primary.
