# Split Steinberg local conditions and localized class-group rank bounds

**Proved.** Let $p>67$. Let $f$ be a weight-two newform of exact level $2p^2$ and trivial character with
$$
 a_2(f)=1,\qquad
 \overline\rho_{f,\mathfrak p}^{\,\mathrm{ss}}=1\oplus\overline\chi_p,
$$
whose finite cuspidal type at $p$ is the fundamental type of
[the actual Legendre detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md).
Write $K=K_f$, $d=[K:\mathbf Q]$ and $\kappa=\mathcal O_K/\mathfrak p$.

For every number field $F$ of degree at most six, unramified at $p$, let $S$ be its places over $2$ and put
$$
 c_S(F)=\dim_{\mathbf F_p}\operatorname{Cl}(\mathcal O_F[1/2])[p].
$$
Then
$$
 \boxed{\displaystyle
 \dim_K\bigl(A_f(F)\otimes\mathbf Q\bigr)
 \le r_1(F)+r_2(F)-2+|S|+2c_S(F).}                       \tag{1}
$$

In particular all these $A_f$ have rank zero over $\mathbf Q$. They have rank zero over an imaginary quadratic $F$ with a unique dyadic place and $c_S(F)=0$. If $F$ is a non-Galois cubic field of signature $(1,1)$, with a unique dyadic place and $c_S(F)=0$, the multiplicity of the standard representation over its $S_3$ closure is at most one.

This strengthens [the ordinary class-group bound](R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md). The two class-group terms can both be localized at $2$. The proof works for every individual form with the stated type, independently of the number of forms congruent to it.

## 1. An integral isogeny orientation

Replace $A_f$ by a $\mathbf Q$-isogenous variety $B$ on which $\mathcal O_K$ acts integrally. One obtains this by enlarging its adelic Tate lattices by $\mathcal O_K$, changing only finitely many finite indices. Such Galois-stable changes are realized by rational isogenies.

Choose the lattice at $\mathfrak p$ so that its residual representation contains the trivial character as a submodule. If the original lattice already has that submodule, leave it unchanged. Otherwise use a basis $(e_1,e_2)$ with the cyclotomic subline spanned modulo $\mathfrak p$ by $e_1$. Replacing the lattice by
$$
                 \mathcal O_{K,\mathfrak p}e_1
                       +\mathcal O_{K,\mathfrak p}\varpi e_2
$$
interchanges the residual triangular orientation. The old lower-left entry was divisible by $\varpi$, and the new upper-right entry is divisible by $\varpi$, so the new second basis vector spans the trivial subline. Realize this change by another rational isogeny. We obtain
$$
 0\longrightarrow C=\kappa\longrightarrow
 G=B[\mathfrak p]\xrightarrow{\ \pi\ }\kappa(1)\longrightarrow0.
                                                                  \tag{2}
$$
The notation $\kappa$ here means the constant additive group scheme over the characteristic-zero field.

Choose $u\in\mathcal O_K$ with $v_{\mathfrak p}(u)=1$ and with $u$ a unit at every other prime above $p$. The Chinese remainder theorem gives such a $u$. The $p$-primary part of $B[u]$ is exactly $G$. This avoids assuming that the ideal $\mathfrak p$ is principal.

The $\mathfrak p$-part of $B(F)/uB(F)$ has $\kappa$-dimension
$$
          \dim_K(B(F)\otimes\mathbf Q)
                           +\dim_\kappa B(F)[\mathfrak p].          \tag{3}
$$
This is the structure theorem for a finitely generated module over the discrete valuation ring $\mathcal O_{K,\mathfrak p}$. Since $[F:\mathbf Q]\le6<p-1$, there are no nontrivial $p$-th roots of unity in $F$. Equation (2) gives
$$
                         B(F)[\mathfrak p]=C.
$$
Thus the second term in (3) is exactly one.

Let $\mathcal M\subset H^1(F,G)$ be this Kummer image. We bound the kernel and image of $\pi_*$ on $\mathcal M$.

## 2. A split torus forces splitting of the additive kernel at 2

The $2$-new variety $A_f$ has purely toric reduction at $2$. Frobenius on the rational character group is the operator $U_2=a_2(f)=1$. Hence this torus is split. These properties are preserved by rational isogeny and apply to $B$.

The modular character-group description is in K. Ribet, *On modular representations of Gal(\overline{\mathbf Q}/\mathbf Q) arising from modular forms* (1990), Inventiones Mathematicae 100, 431–476, §3, in particular the discussion of the new torus on pp. 446–447.

For $k=F_v$ with $v\mid2$, split toric uniformization gives an $\mathcal O_K$-equivariant exact sequence
$$
       0\longrightarrow Y\longrightarrow T(\overline k)
                         \longrightarrow B(\overline k)
                         \longrightarrow0,                        \tag{4}
$$
where $T$ is a split $d$-dimensional torus and $Y\simeq\mathbf Z^d$ is a constant lattice. For the constancy, the valuation map identifies $Y$ with a full lattice in $\mathbf R^d$. Galois fixes the valuations and the split torus's characters, so it fixes $Y$. This is also S. Bosch and Q. Liu, *Rational points of the group of components of a Néron model* (1999), Proposition 4.1.

Every continuous homomorphism from the compact group $G_k$ to the discrete torsion-free group $Y$ is zero. Therefore
$$
                 H^1(k,Y)=0,\qquad T(k)\twoheadrightarrow B(k).
                                                                  \tag{5}
$$
The cocharacter lattice of $T$ is a torsion-free rank-one $\mathcal O_K$-module. It has $\mathbf Z$-rank $d$, and the $K$-action on its rationalization is faithful. Its $\mathfrak p$-torsion consequently gives
$$
                            T[u]_{p}\simeq\kappa(1).
$$
This injects into $G$, since the lattice $Y$ has no torsion.

The residue degree of $k/\mathbf Q_2$ is at most six. Since $p>67$,
$p\nmid2^{f_v}-1$, so the local characters $\kappa$ and $\kappa(1)$ are distinct. The map from the toric line to the quotient in (2) is an isomorphism,
$$
                         T[u]_p\xrightarrow{\ \sim\ }\kappa(1).
                                                                  \tag{6}
$$
Lift a point of $B(k)$ through (5) and use the functorial Kummer diagrams for multiplication by $u$. Its local Kummer class in $H^1(k,G)$ is in the image of $H^1(k,T[u]_p)$. The map $\pi_*$ is injective on that image by (6).

It follows that a class in $\mathcal M$ killed by $\pi_*$ restricts to zero at $v$. Moreover $H^0(k,\kappa(1))=0$, so its unique lift to $H^1(F,C)$ also restricts to zero in $H^1(k,C)$. Thus its additive characters split at every place above $2$.

## 3. The remaining finite places

At $v\nmid2p$, $B$ has good reduction and the $p$-primary isogeny kernel is finite étale over the valuation ring. A local Kummer class is unramified. Its multiplicative image has valuation zero modulo $p$, and the additive lift of a kernel class is unramified as well. Any ambiguity from the quotient's local rational points is already unramified in the finite étale exact sequence.

We recall the stronger argument at $v\mid p$, since it is what permits an ordinary class group in (1). Put $k=F_v$, which is unramified over $\mathbf Q_p$. The fundamental type gives a tame extension $V/k$ of ramification index $p+1$ where $B$ has good reduction. Its ramification index is prime to $p$, and $\mu_p(V)=1$.

Take the finite flat closure $\overline C$ of $C$ inside the flat closure of $G$. Its quotient is finite flat, with generic fibre $\kappa(1)$. The dual of this quotient has constant generic fibre. Its rational points extend over the valuation ring by properness. Cartier duality therefore maps the quotient to the standard multiplicative group scheme $\mu_p\otimes\kappa$, inducing the identity on the generic fibre. Hence the multiplicative Kummer image over $V$ consists of unit classes. As $p\nmid e(V/k)$, their valuations already vanish modulo $p$ over $k$.

Now suppose the generic multiplicative image is zero. Its flat quotient torsor over $\mathcal O_V$ has a generic section, which extends by properness. A flat $\overline C$-lift exists. Since $\mu_p(V)=1$, its generic class is the restriction of the original additive character.

Push out along each $\mathbf F_p$-linear coordinate $C\to\mathbf F_p$. The resulting flat rank-$p$ group scheme has constant generic fibre. By the Tate–Oort classification, its algebra has the form
$$
                   \mathcal O_V[X]/(X^p-aX),
       \qquad 0\le v_V(a)\le p+1.
$$
Splitting of the generic fibre forces $(p-1)\mid v_V(a)$, so
$v_V(a)\le p-1$. Its algebra discriminant has valuation $p\,v_V(a)$ and is at most $p(p-1)$. A torsor under it has the same discriminant ideal. This can be checked after its faithfully flat splitting cover, where the two algebras are isomorphic and discriminants commute with base change.

A ramified cyclic degree-$p$ extension of the unramified field $k$ has different exponent at least $2(p-1)$. After the tame base change of index $p+1$, the different exponent is at least
$$
 (p+1)\,2(p-1)-p(p-1)=(p-1)(p+2).
$$
The integral closure has discriminant dividing that of any integral order defining the same generic extension. The last bound exceeds $p(p-1)$, a contradiction. Thus each additive coordinate is unramified at $v\mid p$.

This rank-$p$ argument, including the discriminant comparison, is the local lemma proved in [the preceding class-group result](R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md). The classification used here is J. Tate and F. Oort, *Group schemes of prime order* (1970), Annales scientifiques de l'École Normale Supérieure 3, 1–21, Theorem 2.

## 4. The global dimension count

The additive lift is unique globally, because $H^0(F,\kappa(1))=0$. By §§2–3 it is unramified at every finite place and split at every $v\in S$. Global class field theory therefore gives
$$
 \ker(\pi_*|_{\mathcal M})
       \ \subseteq\
       \operatorname{Hom}(\operatorname{Cl}(\mathcal O_F[1/2]),\kappa).
$$
The right side has $\kappa$-dimension $c_S(F)$.

The multiplicative image consists of classes in $F^\times/F^{\times p}$ whose valuations outside $S$ vanish modulo $p$, tensored with $\kappa$. The $S$-ideal exact sequence and the $S$-unit theorem give its dimension bound
$$
                         r_1(F)+r_2(F)-1+|S|+c_S(F).
$$
Adding the bounds and subtracting the known torsion dimension one in (3) proves (1).

For $F=\mathbf Q$ the right side is zero. For an imaginary quadratic field with one dyadic place and vanishing localized $p$-class rank it is also zero.

Let $L$ be the $S_3$ closure of a non-Galois cubic $F$. Since
$$
             \operatorname{Ind}_{\operatorname{Gal}(L/F)}^{S_3}
                                   \mathbf1=\mathbf1\oplus\mathrm{std},
$$
Frobenius reciprocity identifies the standard $K$-multiplicity in
$A_f(L)\otimes\mathbf Q$ with
$$
              \dim_K A_f(F)\otimes\mathbf Q
                       -\dim_K A_f(\mathbf Q)\otimes\mathbf Q.
$$
The second term vanishes. Under the stated cubic hypotheses the first is at most one. A nonzero actual standard divisor therefore makes the multiplicity exactly one. If the quadratic resolvent also has a unique dyadic place and vanishing localized $p$-class rank, its rank-zero assertion removes the sign component as well.

## 5. A Selmer consequence on the oriented representative

The argument bounded the full $\mathfrak p$-primary $u$-Selmer group. It used only the local Kummer conditions at every place. Its dimension is at most
$$
                   r_1(F)+r_2(F)-1+|S|+2c_S(F).
$$
When (1) is attained, the Mordell–Weil Kummer image already has this dimension, so
$$
                  \Sha(B/F)[\mathfrak p]=0,\qquad
                  \Sha(B/F)[\mathfrak p^\infty]=0.                 \tag{7}
$$
The second assertion follows from the first since any nonzero primary torsion group has nonzero elements killed by its prime.

This includes $\mathbf Q$, the qualifying imaginary quadratic fields, and a qualifying complex cubic field when the actual rank is one. It applies to the oriented $\mathcal O_K$-stable isogenous variety $B$ used in §1. For an arbitrary isogenous representative the assertion transferred from (7) is finiteness of this primary part. Vanishing need not transfer through an isogeny of degree divisible by $p$.

The varying localized class groups in (1) remain a genuine obstacle to a uniform conclusion. Even when the standard rank is exactly one, comparing its actual points at arbitrarily large denominator primes needs additional quantitative information.

## Sources

* K. Ribet, *On modular representations of Gal(\overline{\mathbf Q}/\mathbf Q) arising from modular forms* (1990), §3. [Author copy](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf).
* S. Bosch and Q. Liu, *Rational points of the group of components of a Néron model* (1999), Proposition 4.1. [Author copy](https://www.math.u-bordeaux.fr/~qliu/articles/rational-neron.pdf).
* J. Tate and F. Oort, *Group schemes of prime order* (1970), Theorem 2. [Published paper](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf).
