# R2743 — The original tame self-pairing as a good-prime Hecke coefficient of a weight-two form at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md)。以下保留全部证明正文。

# The original tame self-pairing as a good-prime Hecke coefficient of a weight-two form at every depth

Let $K=\mathbf Q(\sqrt{-3})$. Use the directed product $Q_s$ and the strong prime generator $\pi_s\equiv1\bmod720\mathcal O_K$ of [the original norm-one construction](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). There is a fixed old level $N$, divisible only by $2,3,5$, with the following property. Let $q$ be strong with $q\equiv1\bmod N$. Let $m=t^h\mid q-1$ with $t>5$ prime and put $R=\mathbf Z/m$. Choose an additive index $\ell_q:\mathbf F_q^\times\to R$ at $(\pi_q)$. There is a cuspidal weight-two form $F_q$ over $R$ at level $\Gamma_1(N)\cap\Gamma_0(q)$ such that
$$
                a_q(F_q)=\ell_q(Q_q\bmod\pi_q),\qquad
                a_1(F_q|W_q)=0.                                 \tag{1}
$$
For a positive-density set of strong good primes $s$ one has
$$
          a_s(F_q)=a_q(F_q)=\ell_q(Q_q\bmod\pi_q)\pmod m .       \tag{2}
$$
The class in (2) is specified by one actual arithmetic Frobenius lift at $q$. No loss of $t$-adic precision occurs in (1) or (2). In the original normalization $Q_q^2\equiv Z_q^{12}$ modulo $(\pi_q)$; a unit star exponent therefore gives the starred test as well. Formula (2) reads the value at the prime dividing the level using a good-prime coefficient of the same form. The latter is a specified singly depleted angular sum, whose difference from the complete reverse symbol is computed below.

## The singly depleted theta series

Use the fixed old integer table $w(a,b)$ on the strong shells, extended by zero outside $Na+Nb\equiv1\bmod720$. Replace it by
$$
                    w^-(a,b)=\tfrac12(w(a,b)-w(\bar a,\bar b)).
$$
This preserves every weight on an actual strong prime shell by conjugation in the directed product. Work over $\mathbf Z[1/2]$. By [the two angular characters](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md), each nonzero weight has both slots units at five and belongs in the first slot to a sum of nontrivial fifth norm-one frequencies. The same applies after exchanging slots and conjugating, as in that calculation.

With $x=e^{2\pi iz}$ take
$$
       F_q=\sum_{\substack{a,b\in\mathcal O_K\\\pi_q\nmid b}}
                  w^-(a,b)\ell_q(b\bmod\pi_q)x^{Na+Nb}.           \tag{3}
$$
Initially lift the index by integer representatives. These are products of coset theta series in the two slots. At the old primes fix a common level $N$ for the two unary coset systems, increasing it once to obtain a fine moduli problem and to contain the old strong ray in its ray field if necessary. One may simply use a sufficiently large multiple of the old discriminant-group level supported on $2,3,5$. The coset series are invariant under translation by one and a fixed principal subgroup, hence lie at old level $\Gamma_1(N)$.

At $q$ use split coordinates $b_1,b_2$ with norm $b_1b_2$ and $b_1$ the $(\pi_q)$ coordinate. The test is a function of $b_1\bmod q$ times the integral lattice indicator. Its Fourier transform for the norm pairing is supported on $b_1\in\mathbf Z_q$, $b_2\in q^{-1}\mathbf Z_q$. Thus upper integral unipotents and lower unipotents with parameter in $q\mathbf Z_q$ fix it in the Weil action. This gives level $\Gamma_1(q)$ locally, with the diagonal units acting through multiplication of the first residue label by a unit or its inverse. The split determinant character on units is trivial. In the first slot the test is spherical.

The series is cuspidal. Indeed the independent fifth norm-one rotations in the first slot commute with the finite Weil action and fix the zero vector. Their invariant projection of $w^-$ vanishes by the nontrivial frequencies just recalled. This kills the constant at every cusp by the coset theta transformation law, including after imposing the new local test. Its coefficients are integral away from two and its reductions give integral forms at $t$ by the good-level $q$-expansion principle.

For the diamond action at $q$ the error in (3) modulo $m$ is a scalar $\pm\ell_q(u)$ times the same series with the factor $\ell_q(b)$ replaced by one. This last series is identically zero. Indeed write $b=\bar\pi_q^j c$ with $q\nmid Nc$. On each fixed $j$ the old weight is $w^-(a,c)$ since $\bar\pi_q\equiv1\bmod720$. The involution $(a,c)\mapsto(\bar a,\bar c)$ preserves the norm equation and negates the weight. Thus the form modulo $m$ is invariant under the full $q$-diamond action.

For the descent one can keep a fine level at the old primes. Adding a generator of a subgroup of order $q$ gives the finite étale diamond torsor on the open curve even over $R$. At the cusps the extension of widths for $\Gamma_1(q)$ over $\Gamma_0(q)$ is one at prime level: modulo $q$ a unipotent in the Borel has both diagonal entries one. With the old fine marking there is no residual elliptic or sign stabilizer. The torsor thus extends étale over the compactified curve, or one may check regularity of the descended invariant differential in the same local parameter. Descent of invariant differentials gives the asserted level over $R$ without averaging by $q-1$.

## The Fricke cusp and the local trace

At the self index $q$, neither nonzero slot in $Na+Nb=q$ is divisible by $\pi_q$ because its positive norm is smaller than $q$. The weights on the axes vanish by the restriction at five. This proves the first identity in (1).

For the second, choose a Fricke matrix at $q$ of the form $W=\gamma\,{\rm diag}(q,1)$ with $\gamma\in\Gamma(N)$. For instance choose $k,v$ with $qk-N^2v=1$ and take $\gamma$ with rows $(1,N),(Nv,qk)$. Then $W$ has determinant $q$, lower left entry divisible by $Nq$ and both diagonal entries divisible by $q$. Since $q\equiv1\bmod N$ its old action is the identity modulo $N$. Under the unitary weight-one slash on the first coset theta, $W$ gives $\sqrt q\,\theta_c(qz)$. Whenever its coefficient occurs, $c$ is a unit at five, so every exponent here is at least $q$. The transformed second theta factor is holomorphic at infinity. This proves the claimed vanishing at exponent one already on the lifted product, hence over $R$.

We spell out the good-prime replacement because just omitting the ramified Euler factor would give a different answer. Lift the descended cusp form to a characteristic-zero cusp form $G$ at the descended level over the $t$-adic integers, with a finite coefficient extension if necessary. Weight-two cusp forms are regular differentials on the smooth proper fine modular curve of level prime to $t$; base change for regular differentials gives the lift. Both coefficient functionals in (1) commute with reduction, since $q$ is a unit at $t$.

Expand $G$ in normalized eigenforms and their degeneracies. On each eigenpacket let $\mathcal T(g)$ act by the trace of its two-dimensional $t$-adic representation on $g$, with good arithmetic Frobenius trace $a_s$. Take any one lift $g$ of arithmetic Frobenius at $q$. In characteristic zero one has the identity of functionals
$$
                 a_1(\mathcal T(g)G)=a_q(G)-q a_1(G|W_q).         \tag{4}
$$
On a $q$-old pair $f(z),f(qz)$ the right side gives $a_q(f)$ and zero, respectively, when $f$ is normalized at one: $f|W_q=qf(qz)$ and $f(qz)|W_q=f/q$. The trace of $g$ is the good old $a_q(f)$. Old degeneracies of index greater than one at the other primes give zero to both sides. For a $q$-new eigenform the local type is an unramified twist of Steinberg since $q$ divides the level exactly once and the nebentypus at $q$ is trivial. The old nebentypus takes value one at $q$. In weight two the Fricke eigenvalue is $-a_q$, and the semisimplified local Frobenius eigenvalues are $a_q,q a_q$. Inertia is unipotent, so its choice in the Frobenius lift does not affect the trace. Both sides of (4) give $(1+q)a_q$ on a normalized newform. These are the [Atkin–Li newform formulas](https://pure.psu.edu/en/publications/twists-of-newforms-and-pseudo-eigenvalues-of-w-operators/) and [Carayol's local compatibility](https://doi.org/10.24033/asens.1512), in the arithmetic trace normalization.

Use stable integral lattices for the finitely many representations in (4). Take a finite quotient at a precision large enough to absorb the denominators of the eigenbasis expansion of $G$ as well as $m$. Adjoin the old ray field and $\mu_m$. At every prime $s$ with Frobenius conjugate to the image of $g$ the good coefficient $a_s(G)$ equals the left side of (4) modulo $m$. Here the old ray field is split at $q$ and the norm $q$ is one modulo $m$, so these primes can be taken strong and are themselves one modulo $m$. Chebotarev and (1) prove (2).

## The complete reverse unit and its deeper shells

Every $Q_s$ for strong $s$ is a unit at both places of every strong $q$. Indeed the weighted counts with $\pi_q^j\mid b$ and $\bar\pi_q^j\mid b$ are identical by replacing the relevant factor with its conjugate, which has the same old residue. Thus the two valuations are equal. They are opposite since $Q_s\bar Q_s=1$.

For a strong prime $s$ put
$$
 B_j(s)=
  \sum_{\substack{Na+q^jNc=s\\q\nmid Nc}}
             w^-(a,c)\ell_q(c\bmod\pi_q)\qquad(j\ge0).
$$
Use the original $w^-$ of (3) even when $j>0$. The following are exact in $R$:
$$
          a_s(F_q)=\sum_{j\ge0}B_j(s),\qquad
          \ell_q(Q_s\bmod\pi_q)=\sum_{j\ge0}(j+1)B_j(s).          \tag{5}
$$
To verify the first equality put $b=\bar\pi_q^j c$ in (3). The extra $j\ell_q(\bar\pi_q)$ has zero total weight in its shell by the conjugation just used. For the second, the full degree-$j$ shell contains all $b=\pi_q^i\bar\pi_q^{j-i}c$, $0\le i\le j$, with the same old weight for fixed $a,c$. Their product is $q^{j(j+1)/2}c^{j+1}$. The exponent of the rational factor sums to zero in this shell, so the complete product reduces to the asserted terms on the units $c$. The sums stop at $q^j<s$. In particular at every strong prime $s<2q$, all positive $j$ give zero since the only possible $Nc$ is one and all global units have zero index. The good coefficient is then the complete reverse symbol. The Chebotarev argument for (2) does not bound the size of its primes by $2q$.

The specialization can also carry independent directed readings in the other direction. For instance take rows $q_i$ with a unit exterior valuation minor as in [the high-rank theorem](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md), at depth one, and use (2) for one strong $q\equiv1\bmod N$. The column primes must avoid $Nqt$; one may take $q$ to be a strong row on the finer ray. Such rows obey the same rank bound after imposing the finer fixed ray: use its fixed abelian ray extension in the prime count and delete the subset of the same absolute short-window exceptional set. All the column norms still differ modulo $720$ from the row norms. The finite field cutting out (2) is unramified at every column by the ramification bound for the modular representations. Over this field the exterior minor is unchanged, giving a full Kummer fiber for the starred $U_{q_i}$. The chosen restriction of $g$ fixes $K$ and $\mu_t$, and multiplication by this fiber prescribes all $\ell_s(U_{q_i})$ while retaining (2), exactly as in [the simultaneous specialization](../notes/2026-12-12-independent-specialization-of-the-original-diagonal-and-all-high-rank-starred-exterior-directions-at-every-tame-depth.md).

Thus good coefficients realizing the original diagonal exist even with arbitrary prescribed forward readings. To force the original value to be nonzero using (2), one needs control of this specific local Frobenius class. Nonvanishing of other good coefficients does not give that control.
