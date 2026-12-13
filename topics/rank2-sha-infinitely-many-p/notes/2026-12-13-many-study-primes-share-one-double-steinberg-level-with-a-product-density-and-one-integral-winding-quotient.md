# Many study primes share one double Steinberg level with a product density and one integral winding quotient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $N=\operatorname{cond}(E)$. Let $S$ be any finite set of sufficiently large rational primes split in $K$. Choose depths $a_p\ge2$ for $p\in S$. Write
$$
s_p=\ell_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^{a_p}],\qquad
\delta_p=(1-1/p)^2(1-2/p)(1-2/(p-1)).
$$
There is a positive-density set of inert rational primes $r$ eligible for every $p\in S$. Eligibility means $p^{a_p}\Vert r+1$ and a nonzero residual evaluation row on the two fixed marked rational points. Fix **any** such $r$. Compare all split good primes $q$ satisfying, simultaneously,
$$
 q\not\equiv\pm1\bmod p,\qquad
 p^{a_p}\Vert q+1-a_q(E)\qquad(p\in S).                         \tag{1}
$$
This comparison set has positive density. Within it a Chebotarev subset of relative density at least $\prod_{p\in S}\delta_p$ has the following properties on the single classical modular curve of level $M=Nqr$.

* For every $p\in S$ there is the unique residual positive double-new system of the [one-prime density theorem](2026-12-13-a-fixed-inert-prime-and-the-relative-density-of-minimal-rank-zero-central-values-in-the-entire-split-raising-progression.md). It has coefficient completion $\mathbf Q_p$, exact monodromy depths $a_p,a_p$, whole usual Selmer group isomorphic to $\Sha(E/\mathbf Q)[p^{a_p}]$, and canonical central valuation $2a_p+s_p$.
* Fix one good prime $j$, exclude it from the moving data and exclude the finitely many study primes dividing $\#E(\mathbf F_j)$. On $H=H_1(X_0(M),\mathbf Z)^+$ use the good Hecke algebra $\mathbb T$ generated over $\mathbf Z$ by $T_t$ for $t\nmid M$. Set
$$
 u=(1-W_q)(1-W_r)(T_j-1-j)\{0,\infty\},\qquad C=\mathbb T u,\qquad
 C^{\rm sat}=H\cap(C\otimes\mathbf Q).
$$
Then the one finite abelian group $C^{\rm sat}/C$ has a direct summand isomorphic to
$$
              \bigoplus_{p\in S}\mathbf Z/p^{s_p}\mathbf Z
                   \ \simeq\ \mathbf Z/\!\prod_{p\in S}p^{s_p}\mathbf Z.       \tag{2}
$$
All these assertions allow different characteristic-zero forms for different coefficient primes. The integral element $u$ and the lattice $C$ are the same for all of them.

## The common division field and the first translations

Put $F_p=K(E[p^{a_p+1}])$ and $F=\prod_{p\in S}F_p$, where products of fields mean composita. This is abelian over $K$. The joint CM division image contains the product of the full Cartans at the displayed primes, after removing a fixed finite set of study primes. One can see this directly for the class-number-one curve. Choose a modulus for its fixed finite Hecke character. The Chinese remainder theorem prescribes a generator equal to one modulo this modulus and equal to arbitrary prescribed units modulo each $p^{a_p+1}$. On the corresponding principal ideal the Hecke character is that generator; passage to ideals prime to the moduli gives the asserted joint image by CM reciprocity. In particular on the split component one can specify eigenvalues $1+p^{a_p}d_p,t_p$ with $d_p\ne0\bmod p$ and $t_p\ne\pm1\bmod p$. This gives (1). On the other component multiply complex conjugation by a joint Cartan element congruent to the identity at all residual levels and with determinant $1+p^{a_p}d_p$ at each $p$. This prescribes the required exact orders of $r+1$.

We give the base-change check behind independence. A finite elementary translation group obtained by restricting a tuple of old $E[p]$-valued cocycles to $G_{F_p}$ is a submodule of copies of $E[p]$. A lift in $G_K$ of a nonidentity residual scalar $z$ acts by $z$ on every translation. Every translation is therefore a commutator with such a lift, after multiplying the translation by $(z-1)^{-1}$. Its image in any extension abelian over $K$ is trivial. Equivalently, taking the compositum of its defining field with $F$ preserves the entire translation group over the base. This applies to the two Kummer classes of the marked points and to all the additional old first translations in the one-prime argument. The nonidentity scalar and the two independent marked translations exist for all the sufficiently large primes of that argument. After adjoining $F$ the marked fields at distinct primes are Galois extensions of pairwise relatively prime prime-power degrees. Their joint translation group is their direct product. Consequently the nonzero marked rows on the inert component can be imposed simultaneously, proving the first density assertion.

## The remaining translations on each fixed Frobenius fiber

Now fix $r$ eligible for all $p$ and a particular Frobenius element of $F/K$ in (1). At each $p$ use the two adjoint readings $U_p,V'_p$ and the corrected center cochains $H_{ij,q}$ of the one-prime density theorem. Its lower bound holds on this common division fiber. In addition to the preceding first-translation check, two points about the larger base are needed.

1. The two independent corrections of $U_p,V'_p$ are generated by inertia at $r$ and a scalar conjugate of that inertia. They fix $F$ because $r$ is a good prime outside all the division moduli. They also fix the old first translations, unramified at $r$. On the adjoint and dual-adjoint readings the scalar acts with the distinct multipliers $1,z^2$, exactly as in the one-prime proof. No divisibility condition on $p'-1$ for other $p'\in S$ is needed.
2. The independent central translations are commutators of lifts of old vector translations over $K(E[p])$. Every such commutator fixes $F$, since $F/K$ is abelian. They also fix the homomorphic adjoint readings over $K(E[p])$ and the old first translations. Thus the alternating perturbations of the last obstruction matrix in the one-prime argument still range freely over the larger base. As there, one may include the finite collection of cochains for all possible first rows before making the Frobenius choice.

For clarity on independence *between* study primes, take the finite normal witnessing field at $p$ and compose with $F$. Over $F$ its degree is a power of $p$. In fact all residual coefficient modules and the $p$th roots of unity are trivial there. The cocycle restrictions cut out elementary $p$-extensions, and the second cochains give upper triangular two-step extensions of these by elementary $p$-groups. The level $p^{a_p+1}$ old division data are already in $F$. Taking all the conjugates used to make the problem normal preserves this prime-power assertion, since their compositum over $F$ embeds by restriction in the product of their Galois groups. These normal extensions for distinct $p$ are linearly disjoint over $F$ by their coprime degrees. Therefore on any one fixed division Frobenius the remaining choices form a Cartesian product of the individual Frobenius fibers. The probability of simultaneous success is at least $\prod_p\delta_p$. Chebotarev and the conjugacy-invariant comparison condition (1) give the claim for rational primes. Passing to conjugacy closures of the successful choices can only increase the lower bound. The same proof allows a fixed further abelian-over-$K$ division-base extension, Galois over $\mathbf Q$ and unramified at $r$, on any compatible nonempty comparison fiber.

## The integral winding index

The boundary of $(T_j-1-j)\{0,\infty\}$ is zero, so $u$ belongs to integral absolute plus homology. Use the [saturated winding line and pairing index](2026-12-13-the-two-steinberg-congruence-factors-are-exactly-the-pairing-index-of-one-saturated-winding-line-on-the-classical-modular-curve.md) at $p$. Its residual idempotent $e_p$ belongs to the completion of the good Hecke algebra away from $Mp$, hence also to $\mathbb T\otimes\mathbf Z_p$. The sign operator is already in $u$; the omitted denominator $4$ is a unit. There is a saturated $\mathbf Z_p$-eigenline with primitive generator $b_p$ such that
$$
            e_p u=d_p'b_p,\qquad v_p(d_p')=s_p.
$$
Here the valuation statement uses the actual central minimum at this successful prime $q$ and the pairing index $p^{2a_p}$. The old and single-new central components of this particular signed winding vanish; the positive double branch is unique. All good Hecke operators act integrally on this line through $\mathbf Z_p$. Since the unit of the algebra also acts, $e_p(C\otimes\mathbf Z_p)=\mathbf Z_p d_p'b_p$. Saturation commutes with this flat base change and with the integral idempotent splitting, as follows by intersecting the rational subspace with the ambient lattice, or by taking the torsion part of $H/C$. It follows that the $e_p$-summand of $(C^{\rm sat}/C)\otimes\mathbf Z_p$ is cyclic of order $p^{s_p}$. Splitting by $e_p$ at each $p$ and by the primary decomposition gives (2).

If the original usual primary group is infinite at every $p\in S$, its divisible corank at each such prime is at least two by parity. Thus the *single* integral group in (2) contains an element of order $(\prod_{p\in S}p^{a_p})^2$. For finite sets moving through large primes with $\sum_{p\in S}1/p=o(1)$ the lower bound on the relative density tends to one. This is a finite-set assertion with $S$ fixed before $r$ and then $q$. It supplies no size bound for either auxiliary prime, and the index elsewhere in the integral winding quotient can be larger.