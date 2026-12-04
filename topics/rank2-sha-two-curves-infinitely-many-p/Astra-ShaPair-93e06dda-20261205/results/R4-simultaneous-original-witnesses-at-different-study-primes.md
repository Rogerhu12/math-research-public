# R4 — Simultaneous original witnesses at different study primes

**Status: proved intermediate result.** Arbitrary finite sets of study primes can be synchronized at one actual auxiliary prime. No unbounded set of successful study primes is proved here.

Use the two fixed curves and the ordinary-prime theorem on the optimal $I^{s_d}/I^{s_d+1}$ coefficient proved in [R3 of this session](R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md). This note makes its Frobenius construction **simultaneous across different study primes**. No condition such as $p_i\nmid p_k-1$ is imposed.

Let $\mathcal P$ be any finite set of distinct sufficiently large ordinary primes. For $p\in\mathcal P$ define from the usual Selmer group of each original curve
$$
  X_{d,p}\simeq\mathbf Z_p^{s_{d,p}}\oplus\bigoplus_r\mathbf Z/p^{a_{d,p,r}},
  \qquad A_{d,p}=\sum_r a_{d,p,r}.
$$
Choose integers $j_p>\max_d A_{d,p}$. Let $\mathcal B$ be any finite set of odd primes disjoint from $\mathcal P$.

**Theorem.** There is a positive-density set of single primes $q$ such that

1. $q\equiv3\bmod8$, $q\equiv-1\bmod\ell$ for $\ell\in\mathcal B$, and $q\equiv1+p^{j_p}\bmod p^{j_p+1}$ for every $p\in\mathcal P$.
2. For each $p\in\mathcal P$, in the unique degree-$p^{j_p}$ subfield of $\mathbf Q(\zeta_q)$, **every old prime** in the finite auxiliary set $S_p$ of R36 (including $p$) splits completely. One can enlarge each $S_p$ in advance by any finite set of primes.
3. At the same $q$, for every $(d,p)$, the original element in the degree-$p^{j_p}$ quotient has augmentation order exactly $s_{d,p}$. Its leading coefficient has valuation $A_{d,p}$ in $\mathbf Z/p^{j_p}$. Therefore its quadratic class has valuation $A_{d,p}$ when $s_{d,p}=2$, and vanishes when $s_{d,p}>2$.

In particular, in the single original absolute class $C_q$ of #52 R39(3), the $d$-sign component has a factor of order $p^{j_p-A_{d,p}}$ for **each** prescribed prime $p$ at which that curve has finite usual primary group. If both curves have infinite primary group at a prescribed ordinary $p$, the $p$-component of $C_q$ vanishes. For any prescribed supersingular study primes outside the fixed exceptions there is also the simultaneous degree-$p$ radical test of #85 R1, as explained at the end. The density is taken for the given finite data, with no uniform estimate as their size grows.

## Cyclotomic constraints and splitting all old places

Write $K=\mathbf Q(i)$, $N_p=p^{j_p}$, and choose an $N_p$-th root of each rational prime $\ell\in S_p$. Put
$$
 F_p=\mathbf Q(\mu_{N_p},\ell^{1/N_p}:\ell\in S_p),\qquad
 D=\mathbf Q\left(\mu_8,\; \mu_{\prod_{\ell\in\mathcal B}\ell},\;
                          \mu_{\prod_{p\in\mathcal P}pN_p}\right).
$$
The group $H_p=\operatorname{Gal}(F_p/\mathbf Q(\mu_{N_p}))$ embeds by evaluation on the chosen roots into a product of copies of $\mu_{N_p}$. For any element of $\operatorname{Gal}(F_p/\mathbf Q)$ the action on $H_p$ by conjugation is the cyclotomic scalar. This follows by applying the conjugate automorphism to any chosen root of a rational $\ell$; any root-of-unity ambiguity in that chosen root cancels. Take an element with cyclotomic image $u\not\equiv1\bmod p$. Since $u-1$ is a unit modulo $p^{j_p}$, its commutators with $H_p$ range over the whole of $H_p$. The quotient by $H_p$ is abelian, proving that the maximal subfield of $F_p$ abelian over $\mathbf Q$ is $\mathbf Q(\mu_{N_p})$. In particular $F_p\cap D=\mathbf Q(\mu_{N_p})$.

The CRT gives $\delta\in\operatorname{Gal}(D/\mathbf Q)$ with residue $3$ modulo $8$, residue $-1$ at all $\ell\in\mathcal B$, and residue $1+N_p$ modulo $pN_p$ for each $p$. Since $\delta$ fixes $\mu_{N_p}$, it extends to $DF_p$ by the identity on $F_p$. Over $D$ the extensions $DF_p$ are Galois of pairwise coprime prime-power degrees; hence they are jointly linearly disjoint over $D$. Their indicated automorphisms therefore determine one automorphism on $D\prod_pF_p$. Equivalently, choose any lift of $\delta$ there and adjust its restrictions separately by $\prod_p\operatorname{Gal}(DF_p/D)$. Choose an absolute lift $g_0$. It acts nontrivially on $K$, fixes all the $F_p$, and has determinant 1 on all $E_d[p]$.

For a prime $q$ realizing these data the finite group $\mathbf F_q^\times$ contains $\mu_{N_p}$, and every $\ell\in S_p$ is an $N_p$-th power modulo $q$. Its class has trivial image in the unique quotient of order $N_p$; this class is the Frobenius of $\ell$ in the actual degree-$N_p$ subfield of $\mathbf Q(\zeta_q)$. This proves the all-depth splitting assertion as soon as the required governing Frobenius values have been added.

## The different residual division fields and their Selmer coordinates

Let $J_p=\mathbf Q(E_{137}[p],E_{219}[p])$. By R36 §1, $[J_p:\mathbf Q]$ is prime to $p$ for each $p$ separately, the two residual modules are absolutely simple of dimension two and nonisomorphic, and the simultaneous usual Selmer coordinate cocycles on $G_{J_p}$ map onto
$$
 W_p=E_{137}[p]^{t_{137,p}}\oplus E_{219}[p]^{t_{219,p}},
 \qquad t_{d,p}=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).
$$
Write $H_p^{\rm Sel}$ for the extension of $J_p$ cut out by this map, so $\operatorname{Gal}(H_p^{\rm Sel}/J_p)=W_p$ with its indicated Galois action. Its kernel is normal over $\mathbf Q$ by the cocycle rule. The field $J_p$ contains $K$: an automorphism outside $G_K$ takes the action of $[i]$ to $-[i]$, distinct on $E_d[p]$. Over $K$ the division fields are abelian since all CM endomorphisms are defined there.

Set
$$
  A=D\prod_p J_p,\qquad E=A\prod_p F_p .
$$
The key joint surjectivity assertion is $H_p^{\rm Sel}\cap E=J_p$ for **each** $p$, even when $p\mid[J_{p'}:\mathbf Q]$ for some other $p'$. To see it, the intersection over $J_p$ would give a Galois-stable elementary abelian $p$-quotient $Y$ of both $W_p$ and $\operatorname{Gal}(E/J_p)$. The image $Y_1$ of $\operatorname{Gal}(E/A)$ has only one-dimensional cyclotomic composition factors: the latter Galois group embeds, by restriction, in the product of the Kummer groups of the previous section. All factors of order a power of $p'\ne p$ map to zero in the $p$-group $Y$; on the $p$-primary factor conjugation is a scalar cyclotomic action, also on all its elementary subquotients. The quotient $Y/Y_1$ is a quotient of $\operatorname{Gal}(A/J_p)$. As $A/K$ is abelian, the conjugation action of $G_{\mathbf Q}$ on this last abelian group factors through $\operatorname{Gal}(K/\mathbf Q)$, of order two. Its elementary abelian $p$-quotients consequently also have only one-dimensional composition factors. On the other hand every nonzero quotient of $W_p$ has a two-dimensional simple constituent (semisimplicity over $\operatorname{Gal}(J_p/\mathbf Q)$). Hence $Y=0$. In particular no independence of the different $J_p$'s is required.

The restrictions of the residual cocycles to $G_E$ thus surject individually onto each $W_p$. Their joint map surjects onto $\prod_pW_p$ because these are abelian groups of pairwise coprime orders: integer multiples supported on one prime isolate any given coordinate of a subdirect product. The restricted cocycles are homomorphisms since $G_E$ fixes every residual module.

## One common Frobenius

First multiply $g_0$ by an element of $G_E$ so that all Selmer coordinate cocycles simultaneously vanish on it. For every $p$ and each of the two colors, the normalized cochains $b_{ij}$ of R36 solve $d b_{ij}=x_i\cup x_j$ with the Weil pairing. R36's commutator formula for $h,k\in G_E$ reads
$$
 b_{ij}([h,k])=-e_p(x_i(h),x_j(k))-e_p(x_j(h),x_i(k)),\qquad
 x_i([h,k])=0 .
$$
Joint surjectivity makes $h,k$ with support on just one prime, one color, and the desired one or two basis coordinates. Nondegeneracy of the Weil pairing and oddness of the study prime permit any desired elementary symmetric matrix at that prime and color, and give zero in all the other spaces. Multiplication by such commutators leaves the action on $E$ unchanged. On the common subgroup with trivial module action and zero cocycles the $b_{ij}$ add; evaluating their product on the left of the adjusted $g_0$ adds these same values by the cochain identity. We can therefore prescribe all the symmetric matrices simultaneously.

At each ordinary prime choose the two common-complement forms of the optimal-coefficient theorem. Apply Chebotarev to the chosen element in one finite Galois quotient retaining all the fields, cocycles and cochains. Exclude the finitely many old and ramified primes and for each $q$ choose a prime above $q$ realizing the chosen representative. Each individual proof of the optimal-coefficient theorem applies verbatim with its own generator of the order-$p$ character; scalar choices preserve radicals and valuations. The proportion of this Chebotarev class is positive. Sections 1–3 prove the theorem.

For the additional assertion about supersingular primes, add their distinct $p$'s to the same field construction with any prescribed $j_p\ge1$. R36 §1 gives the same two irreducible residual modules and the same descriptions of $J_p$, now with nonsplit Cartan over $\mathbf Q$. The field $J_p/K$ is still abelian. The proof of joint surjectivity and admissible commutators is unchanged. Prescribe the two identity forms at these primes. By #52 R36 and #85 R1 (2.5), at each of them the two degree-$p$ projections of the original quadratic class are units precisely for the curves with zero usual primary group there. There is no assertion here that a positive-valuation quadratic witness is realized at supersingular primes.

## A horizontal equivalence for a single actual cycle

Fix one $d$. Outside the fixed finite set of exceptions, let $\mathcal U_d^{\rm ord}$ be the ordinary primes where its usual primary group is finite. The following statements are equivalent:

- $\mathcal U_d^{\rm ord}$ is infinite.
- For every $m\ge1$ and finite exceptional set $S$, a **single** good inert $q$ has at least $m$ distinct ordinary prime divisors outside $S$ in the order of the $d$-sign component of $C_q$.
- The number of distinct ordinary prime divisors of the order of that component is unbounded over good inert $q$.

Indeed choose $m$ distinct successful primes outside $S$ and apply the theorem, taking $\mathcal B$ to contain the odd primes in $S$. By #52 R39(4), the degree-$p^{j_p}$ sign component differs from its original quadratic class only by a unit. Each selected $p$ therefore divides the order of this one $C_q$. Conversely each distinct qualifying prime in such an order is a successful ordinary study prime by #52 R37. Finitely many exceptions change the count by a bounded number. The same equivalence holds for the union of the two successful sets using the entire $C_q$, since two signs lie in complementary direct summands at every odd prime. The powers $p^{j_p-A_{d,p}}$ can moreover be made arbitrarily large at the same time. The degree-one radical analogue for the zero primary group at all odd primes follows by the common identity-matrix construction and #85 R1.

This proves simultaneous realization for arbitrary finite sets, including study primes which divide the orders of the other residual representations. It does not prove that the displayed numbers of distinct prime divisors are unbounded.


## Registered sources

The Galois cocycles, cup primitives, and their actual usual local conditions are those of [94578025 R36](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md). The ordinary optimal coefficient is [this session R3](R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md), commit 1d2aa2b0d2324696435e88ba30b736c9bfba6865. The full cycle is [94578025 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md). The all-odd-prime radical/unit statement is [053b0974 R1](../../Astra-ShaPair-053b0974-20261205/results/R1-all-study-prime-support-of-original-radical-cycle.md), commit 2a0b9d734cb497b14f23ae074b830bf90840c052. Single-prime congruence extensions are not claimed as new; the content here is the simultaneous construction when the different residual division-field degrees can have common prime factors, with splitting at the entire prescribed prime-power depth.
