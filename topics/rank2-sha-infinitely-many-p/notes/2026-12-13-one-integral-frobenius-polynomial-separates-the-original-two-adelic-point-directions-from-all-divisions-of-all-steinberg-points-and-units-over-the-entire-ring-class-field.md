# One integral Frobenius polynomial separates the original two adelic point directions from all divisions of all Steinberg points and units over the entire ring class field

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the two independent rational marks $P_1,P_2$ used in the [prime-conductor second symbol](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). Fix any finite collection of true weight-two newforms $g_i$ over $\mathbf Q$ with trivial nebentype, each of which has a Steinberg place. Write $A_i$ for their modular abelian varieties and $F_i$ for their coefficient fields. This includes any fixed finite collection of the [strong lifts with a genuine point at every deep anticyclotomic character](2026-12-13-every-deep-anticyclotomic-character-of-the-strong-double-steinberg-lift-has-one-actual-mordell-weil-line-and-zero-usual-primary-sha.md).

Let $R$ be the union over **all** conductors of the ring class fields of $K$. There is a single good prime $t$, inert in $K$, such that the following field $L$ still admits all the original Kummer translations away from a fixed integer. Adjoin to $R$ the full torsion of $E$ and all $A_i$, and all roots of unity. Adjoin also
$$
             n^{-1}A_i(R)\quad\hbox{for every }i,\qquad
             (R^\times)^{1/n}\qquad \big((n,t)=1\big).
$$
Here all divisions of every indicated point are taken. There exists an integer $d>0$ such that
$$
  \operatorname{im}\left(G_L\longrightarrow
    \prod_{\ell\ne t}(T_\ell E)^2,\quad
               u\longmapsto(\kappa_{P_1}(u),\kappa_{P_2}(u))\right)
                 \ \supseteq\ d\prod_{\ell\ne t}(T_\ell E)^2.         \tag{1}
$$
The same $d$ works for all ring class conductors and all the marks in these infinite groups. In particular the product of translation groups outside one fixed finite set is attained in full. The integer and $t$ can depend on the finite collection of newforms. This dependence matters when a lift is chosen to be very deeply congruent to $E$ at a preassigned study prime.

## An integral separation on the full ring class field

Choose a good inert rational prime $t$ with $a_t(g_i)\ne0$ for all $i$. Every $g_i$ is non-CM: a CM newform is induced from a character and has zero local monodromy operator everywhere, whereas a Steinberg component has nonzero monodromy. For a non-CM newform the trace-zero good primes have density zero by the large-image theorem and Chebotarev. In detail, choose a sufficiently large split coefficient prime at which the image on the kernel of the inner twists contains an open subgroup of $\mathrm{SL}_2(\mathbf Z_\ell)$. On every coset of this subgroup the trace-zero equation is a proper algebraic equation and has Haar measure zero. Apply finite Chebotarev at increasing precision, then avoid the finite union of these null sets among the inert primes. See [D. Loeffler, Theorem 2.2.2, recalling Ribet and Momose](https://arxiv.org/abs/1411.1789).

Fix a decomposition group at $(t)$ over $K$. Choose $\phi$ lifting the local reciprocity image of the uniformizer $t$ itself with arithmetic Frobenius convention. It acts as arithmetic Frobenius on every unramified representation there and **fixes $R$**, even at ring class conductors divisible by $t$. Indeed the local idele given by $t$ in $K_{(t)}^\times$ lies in the rational subgroup $\mathbf A_{\mathbf Q,f}^\times$ in the ring class reciprocity quotient. Thus all the marked points over $R$ above are fixed by this same lift. This also explains the usefulness of an inert rational prime in this construction.

Use the integral Laurent polynomial
$$
  Z(T)=T+t^2T^{-1}+2t,\qquad
  f(T)=\big(Z(T)-(t+1)^2\big)
          \prod_i\prod_{\tau:F_i\hookrightarrow\mathbf C}
                       \big(Z(T)-\tau(a_t(g_i)^2)\big).
$$
On the original $T_\ell E$ for $\ell\ne t$ one has $\phi=-t$, since $a_t(E)=0$ and the residue degree over $\mathbf Q$ is two. Thus $Z(\phi)=0$ there. On $T_\ell A_i$, the good-prime polynomial over $F_i$ shows
$$
                         Z(\phi)=a_t(g_i)^2.
$$
Indeed on squaring a rational Frobenius matrix $C$ the identity $C+tC^{-1}=a_t(g_i)$ gives exactly $C^2+t^2C^{-2}+2t=a_t(g_i)^2$. This also proves the identity without a semisimplicity assumption at $t$. On $\mathbf Z_\ell(1)$ one has $\phi=t^2$ and $Z(\phi)=(t+1)^2$. In particular $f(\phi)$ kills all the auxiliary Tate realizations and is the same nonzero integer
$$
                D=(-(t+1)^2)\prod_i N_{F_i/\mathbf Q}(-a_t(g_i)^2)
$$
on both original coordinates. Integrality of $f$ uses algebraic integrality of the Hecke eigenvalues. No characteristic-dependent traces of products of unrelated Frobenius lifts are used.

## Simultaneous translations before applying the polynomial

Write $A=E\times\prod_i A_i$. For some integer $m>0$ the adelic torsion image of $G_K$ on $A$ contains the $m$-th powers of adelic scalar homotheties. This is the uniform-power theorem of Serre, in the adelic formulation recalled in [F. Perissinotto, §5, citing Wintenberger, Théorème 3](https://orbilu.uni.lu/bitstream/10993/61819/1/Abelian_varieties%20%283%29.pdf). Choose a single such scalar $\lambda=(\lambda_\ell)$ with $\lambda_\ell-1$ a unit for all sufficiently large $\ell$, and nonzero at every remaining prime. For example choose powers of generators of the residue units at large primes, and nontrivial principal-unit powers at the finitely many others. Take a lift $\sigma$ to $G_K$.

The old Kummer map over $K(E_{\rm tors})$ has open image in $\prod_\ell(T_\ell E)^2$. Here are details of passage to the full torsion base. The two rational points are independent over $\operatorname{End}_K E$ modulo torsion by complex conjugation and their rational independence. The uniform Kummer-index theorem for CM abelian varieties gives bounded index at every finite level $n$ over $K(E[n])$ for this pair (Perissinotto, Theorem 1.3, in the same reference). Given a translation at level $n$ from an element $\tau$ fixing $E[n]$, form $[\sigma,\tau]$. All torsion fields of $E$ are abelian over $K$, so this commutator fixes $E_{\rm tors}$. Its translation at level $n$ is $(\lambda-1)$ times the former translation, by the affine composition law. The indices contributed by $\lambda-1$ are uniformly bounded because its nonunit components are confined to finitely many primes and have finite valuations. Hence the projected indices over the full torsion base are uniformly bounded for every $n$. Compactness gives the open image assertion.

For any $u\in G_{K(E_{\rm tors})}$, the commutator $w=[\sigma,u]$ now fixes $R$ and **all** torsion of $A$: it is a commutator over $K$ and the action of $\sigma$ on the joint torsion representation is central. The roots of unity are already accounted for by the Weil pairing. Its two old translations are $(\lambda-1)$ times those of $u$ in the entire product. They still contain an open subgroup. These $w$ can therefore be used before the point divisions are imposed, without any finite-generation hypothesis on the auxiliary groups of points.

## Killing all auxiliary points in one Galois word

Over the base consisting of $R$ and the joint torsion, every Kummer evaluation under consideration is a homomorphism. For $w$ as above, in every $\ell\ne t$ component and for every marked point $x$ in any of the displayed groups,
$$
       \kappa_x(\phi^j w\phi^{-j})=\phi^j\kappa_x(w)
                    \qquad(j\in\mathbf Z).
$$
The identity uses that $\phi$ fixes $x$. The subgroup fixing the base is normal in $G_K$. Write $f(T)=\sum_j f_j T^j$ and form the actual finite product of Galois elements
$$
                        w'=\prod_j(\phi^j w\phi^{-j})^{f_j}.
$$
Any fixed order of multiplication works because all the evaluations are additive on this subgroup. On the auxiliary elliptic or higher-dimensional abelian points and the multiplicative points all $\ell\ne t$ evaluations vanish. Since $w'$ already fixes their torsion it fixes **every** prime-to-$t$ division point, not only the chosen compatible systems. Thus $w'\in G_L$. Its two old translations are $D$ times those of $w$, proving (1).

In particular, on any fixed finite subextension of this entire auxiliary data one can impose complete splitting and still realize the genuine second symbol $c_p\bmod p^a$ in the identity-Frobenius normalization at every $p\nmid dt$ at once for any prescribed finite list of prime powers. Choose the translation columns to be a symplectic basis at those primes using (1), then apply finite-quotient Chebotarev to their division fields and the finite data, taking the normal closure of the finite data inside $L$. The field $L$ is normal over $\mathbf Q$ since the abelian varieties descend to $\mathbf Q$ and all ring class fields and their full sets of points are stable. Choose the Weil markings to agree with the fixed roots of unity. One can instead realize any desired translation matrices. This simultaneous assertion concerns finite Frobenius tests; (1) itself is an assertion about a single Galois group at infinite level.

The distinction between adding multiples of points **over $R$** and adjoining radicals of everything over the final torsion base is essential. A field containing $\mu_n$ and $E[n]$ has abelian exponent-$n$ extensions obtained by adjoining $n$-divisions of its $E$-points. Adjoining the $n$-th roots of *all elements of that field* already contains those extensions by elementary Kummer theory. The integral polynomial works because the ring class reciprocity kernel supplies a single $\phi$ fixing the source of the entire auxiliary collection. It isolates the original scalar at all sufficiently large study primes, but gives no nonzero value for that scalar by itself.
