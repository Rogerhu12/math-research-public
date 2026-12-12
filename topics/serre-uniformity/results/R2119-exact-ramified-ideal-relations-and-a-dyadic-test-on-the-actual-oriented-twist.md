# Exact ramified ideal relations and a dyadic test on the actual oriented twist

**Theorem (proved).** Use [the inactive signed colors](R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist.md) with $p\equiv3\bmod4$ and **integral** $J$. Write
$$
 F=\mathbf Q(\zeta_p)^+,\qquad G=\operatorname{Gal}(F/\mathbf Q),\qquad
 E=F(\sqrt{pd}),\qquad \iota\in\operatorname{Gal}(E/F)\setminus\{1\}.
$$
Here $-d$ is the actual Cartan field discriminant. Use $G$ on $E$ by fixing $\sqrt{pd}$. Take any nontrivial characteristic-two character $\psi$ with $\widehat U(\psi)\ne0$ and $\psi(a_0)=1$ on the actual real marking. Write $S$ for the simple module of the orbit of $\psi$ in the signature convention of [the one-sided calculation](R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md), $f=\dim_{\mathbf F_2}S$ and
$$
                        t=\#\{q:q\mid d,\ \psi(q)=1\}.
$$
For $L=F,E$ put $M_L=\mathcal O_L^\times/\mathcal O_L^{\times2}$. Subscripts $S$ denote the isotypic component.

There is an absolute effective $C$ such that, if $H=h(J)>Cp^4$, then the following hold.

1. The entire norm map $(M_E)_S\to(M_F)_S$ is zero. The classes of the actual inactive products $W_e(P)$ form a complement to $(M_F)_S$ in $(M_E)_S$, and are precisely the kernel of signatures there.
2. On $S$ the ramified primes of $E/F$ give a space of dimension $tf$ over $\mathbf F_2$ before mapping to $\operatorname{Cl}(E)[2]_S$. The kernel has dimension **exactly $f$** and consists of the parity vectors of the descended actual products. In particular $t\ge1$ and the image has dimension $(t-1)f$.
3. Suppose $t=1$, $\psi$ is faithful and $\widehat U(\psi^{-1})\ne0$. Let $q$ be the unique prime counted by $t$. Then $q\equiv1\bmod p$. The following conditions are equivalent.
   * Some nonzero input $e$ gives a square modulo $4$ for $W_e(P)$ at every dyadic place of $E$.
   * Every such input gives these dyadic squares.
   * Every unit class of $(M_F)_{S^\vee}$ is a square modulo every prime of $F$ over $q$.

In the last condition it suffices to test the $S^\vee$ projections of the translates of a single generator sine ratio. For fixed $p,\psi$ the primes passing this residue test have relative natural density $2^{-f}$ among $q\equiv1\bmod p$. The equivalence concerns the actual point. The density is an assertion about the test on rational primes and imposes no distribution assumption on the actual $d$.

## 1. Two copies in the units

The original input space of dimension $f$ maps linearly, with the odd action relabeled by the square multiplier, to $(M_E)_S$ by $e\mapsto[W_e(P)]$. Write $Z$ for its image. By §§2–3 of the inactive-color proof, **before** imposing any restriction on $d$, the products are units, have square norm in $F$, and are positive at all embeddings fixing $\sqrt{pd}$. Since the norm is a square they are positive at the other embeddings as well. Their leading coefficients at the actual cusp are one and their orders are even there.

No nonzero input can give a square in $E$. Indeed §4 of that proof applies to any such input once the square specialization is known. The geometric nonsquareness test is independent of $d$. The entire mass for an integral invariant is at infinity, giving $H\ll p^4$, excluded by taking $C$ sufficiently large. Thus $\dim Z=f$.

By the real logarithm representation for the unit lattices and semisimplicity for the odd group, $(M_F)_S$ has dimension $f$ and $(M_E)_S$ has dimension $2f$. For example the rational unit representation on $E$ restricted to $G$ is two regular copies less one trivial summand. The integral ranks of the odd idempotents persist modulo two, and the torsion has trivial action. The inclusion from $F$ is injective on $S$ since the defining quadratic class of $E/F$ is fixed by $G$. On $(M_F)_S$ signatures are injective by $\widehat U(\psi)\ne0$, by the one-sided calculation. Hence
$$
                           (M_E)_S=(M_F)_S\oplus Z .                    \tag{1}
$$
The norm vanishes on the first summand since it squares each element, and on the second by the actual value calculation. This proves the first assertion.

## 2. The exact relations

Let $\mathcal R$ be the permutation space over $\mathbf F_2$ on the finite primes of $F$ ramified in $E$. The prime above $p$ contributes nothing on $S$. Each prime $q\mid d$ contributes one copy precisely when $\psi(q)=1$, by the decomposition subgroup in $F$ and total ramification in the quadratic step at every such prime. Here $F$ is unramified at $q$, including $q=2$, and ramification in the quadratic field of discriminant $pd$ persists after unramified base change. Thus $\dim\mathcal R_S=tf$.

We specify the class map, so that no assumption that the ramified primes are principal in $F$ is needed. The finite valuation map modulo two from $(F^\times/F^{\times2})_S$ is surjective onto the $S$ part of the finite divisor space modulo two, and has kernel $(M_F)_S$. In fact its cokernel is $\operatorname{Cl}(F)/2$ on that component, and the even-valuation kernel modulo units is $\operatorname{Cl}(F)[2]$ there. Both vanish by §3 of the one-sided calculation. Given $v\in\mathcal R_S$, choose $y\in F^\times$ representing an $S$ class with parity vector $v$ extended by zero. Set
$$
                  \partial v=\left[\tfrac12\operatorname{div}_E(y)\right]
                                  \in\operatorname{Cl}(E)[2]_S .
$$
Indeed all the valuations upstairs are even. Changing $y$ by a unit times a square does not change the class. This linear map amounts to taking the primes upstairs with exponents $v$, corrected by extended ideals from the base to account for the even part downstairs.

By (1) and quadratic Hilbert 90, every class in $(M_E)_S$ comes from $F^\times/F^{\times2}$ on $S$: if $N z=b^2$, write $z/b=\alpha/\iota(\alpha)$ and take $bN\alpha$ downstairs. The preimage on $S$ is unique. Its odd valuations can occur only at ramified primes since $z$ is a unit. Taking the parity vector gives an exact sequence
$$
 0\longrightarrow (M_F)_S\longrightarrow(M_E)_S
       \longrightarrow \mathcal R_S
       \xrightarrow{\ \partial\ }\operatorname{Cl}(E)[2]_S .            \tag{2}
$$
For exactness at $\mathcal R_S$, if the half-divisor of $y$ is principal upstairs, dividing $y$ by a square generator gives a unit. Its class is on $S$ by equivariance and injectivity of unit classes in the full square classes. Conversely an upstairs unit representative makes the half-divisor principal. The kernel at $(M_E)_S$ is the even-valuation assertion over $F$ already proved. Equations (1)–(2) give the dimension and identify every relation with a unique input in $Z$.

## 3. A dyadic test when there is one completely split prime

Suppose now the hypotheses of assertion 3 hold. For $q$ the unique counted prime, faithfulness gives $q\equiv\pm1\bmod p$. As in §2 of [the density-one theorem](R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception.md), the norm minus $p$ equation forces $q\equiv1\bmod p$. In particular $q$ is odd. By (2) the classes $z=W_e(P)$ in $Z$ descend to classes $y$ whose parity vectors run over the whole $S$ part of the primes over $q$. They are positive at every real place of $F$. Their valuations above two are even.

For a dyadic local field $L$ use the units modulo squares and modulo the unramified quadratic class, denoted $D_L$. A unit is zero there exactly when it is a square modulo $4$. Indeed dividing by a square reduces the latter condition to $1+4b$, and $X^2+X-b$ is étale. Conversely the unramified quadratic class is obtained by choosing such a polynomial irreducible in the residue field. For a class of even valuation remove a square uniformizer power first.

Put $D_F=\bigoplus_{v\mid2}D_{F_v}$ and define $D_E$ likewise. Restriction $D_F\to D_E$ is injective on $S$. To check this locally, if the quadratic class becomes unramified upstairs, it is unramified downstairs when the local extension is unramified or split. In the ramified case the unramified quadratic extension upstairs is the base change of the unramified one downstairs. Thus after removing an unramified class the kernel is at most the line of the defining quadratic extension. The local kernels together are a submodule of the permutation space on primes over two, which has no $S$ since $\psi(2)\ne1$ by faithfulness. This proves the claim.

The space $D_F$ has exactly one copy of each simple odd component. In fact $F_v/\mathbf Q_2$ is unramified, and removing a Teichmüller square identifies $D_{F_v}$ with the additive residue field by $1+2a\mapsto\bar a$: squares of principal units are one modulo four, and every residue is obtained. Use a normal basis and induction from the decomposition group. Products of local Hilbert symbols at two give a pairing on $D_F$ since unramified classes pair trivially with units. This pairing tests the entire $S$ component against global units on $S^\vee$. Indeed the global units on $S$ and $S^\vee$ have full signatures on their respective components by both transform hypotheses. The sign dot product is perfect there by the regular representation. By Hilbert reciprocity the product of dyadic symbols on these units is exactly the sign pairing, since pairs of units contribute trivially at odd primes. This proves the required detection by dimension.

For each descended $y$ and a unit $u$ on $S^\vee$, reciprocity now gives
$$
            \prod_{v\mid2}(y,u)_v
                  =\prod_{\mathfrak q\mid q}
                       \left(\frac{u}{\mathfrak q}\right)^{v_{\mathfrak q}(y)} .
                                                                            \tag{3}
$$
There is no sign contribution by positivity of $y$. The right side pairs the full $S$ space of parity vectors with the residue signs of $u$, which lie on $S^\vee$ by equivariance. Consequently the whole image of $Z$ is zero in $D_E$ precisely when these residue vectors all vanish. A single nonzero input with zero image already forces this, by simplicity of $Z$. This proves the equivalences.

Finally the translates of the generator sine ratio span the inverse unit component after projection since the inverse transform is nonzero. Adjoining the square roots of this component gives a Galois extension of $\mathbf Q$ of degree $2^f$ over $F$ by independence and stability. It is disjoint over $F$ from $\mathbf Q(\zeta_p)$, since the defining quadratic class of this last extension is $G$-fixed whereas the chosen component has no trivial submodule. Among primes splitting in $\mathbf Q(\zeta_p)$ the test asks exactly for complete splitting in the compositum, apart from the finitely many ramified primes. Chebotarev gives the asserted relative density.

The result leaves both possible dyadic outcomes. It also permits large class groups on the varying real fields when there is more than one completely split ramified prime.
