# All principal polarisations on the Cartan graph quotient and its rational forms

**Proved.** Let $E/\mathbf Q$ have no complex multiplication, and suppose $p>37$ is a nonsplit-normaliser prime. Write $K$ for the quadratic field cut out by the normaliser quotient, $\chi=\chi_K$, $V=E[p]$, and $F=\mathbf F_{p^2}\subset\operatorname{End}(V)$ for the Cartan algebra. The action on $F$ factors through $\operatorname{Gal}(K/\mathbf Q)$, acting by the two field automorphisms of $F$. All constructions below work at a single original prime and allow an arbitrary denominator for $j(E)$.

George Ţurcaş, [*On Serre's uniformity question and the Bombieri–Lang conjecture*, §§2 and 4 (8 December 2026)](https://arxiv.org/html/2612.13015v1), uses the graphs of the elements of norm $-1$ to produce at least $(p-1)/4$ principally polarised surfaces over one bounded-degree field. We determine the entire set of principal polarisations on one underlying surface, its obstruction to real descent, and a second family of unpolarised forms all defined over $\mathbf Q$. These give support-independent consequences of an original point.

## The geometric surface and its polarisations

For $\tau\in F\setminus\mathbf F_p$, write $q_\tau:E^2\to A_\tau=E^2/\Gamma_\tau$, where $\Gamma_\tau=\{(P,\tau P):P\in V\}$. The quotient and its two embedded elliptic factors are defined over $K$. All these surfaces are isomorphic over $K$. The action of $\mathrm{GL}_2(\mathbf F_p)$ on nonrational slopes is transitive, with stabiliser $F^\times$ of determinant image $\mathbf F_p^\times$. Hence $\mathrm{SL}_2(\mathbf F_p)$ is transitive too, and lifting a matrix to $\mathrm{SL}_2(\mathbf Z)$ gives the isomorphism.

We use an integrality observation throughout. For any homomorphism $f:A_\tau\to A_\sigma$, set $M=q_\sigma^{-1}f q_\tau$ in the isogeny category. Then $pM\in M_2(\mathbf Z)$, since $p q_\sigma^{-1}$ is a morphism. On $E[p]^2$ the image of $pM$ lies in $\Gamma_\sigma$. Every nonzero matrix in $M_2(\mathbf F_p)$ acting by integer multiplications on the two factors has in its image a factor of the form $\{(aP,bP):P\in V\}$ for some $(a,b)\ne(0,0)$. Such a factor cannot lie in a nonrational graph. Thus $pM=0\bmod p$ and $M$ is integral. Conversely an integral matrix gives a morphism exactly when it takes $\Gamma_\tau$ into $\Gamma_\sigma$. In particular
$$
 \operatorname{End}_{\bar{\mathbf Q}}A_\tau
 =\{M\in M_2(\mathbf Z):M\Gamma_\tau\subseteq\Gamma_\tau\}.
 \tag{1}
$$
Modulo $p$ this is the inverse image of the two-dimensional Cartan algebra, so it has index $p^2$ in the maximal order $M_2(\mathbf Z)$. Every endomorphism in (1) is defined over $K$.

Pull a principal polarisation $\lambda$ back by $q_\tau$. In the product polarisation it is a positive symmetric integral matrix $S$ of determinant $p^2$. As $S\Gamma_\tau=0$, independence of $1,\tau$ forces $S=pQ$ with $Q$ positive integral symmetric unimodular. Every such binary form is integrally equivalent to $I_2$. For instance its minimum is at most $2/\sqrt3<2$, and completing a vector of norm one gives the orthogonal splitting. Write $Q=M^\mathrm{t}M$ and let $\alpha=M\cdot\tau$. Descent of the polarisation $pI_2$ through $\Gamma_\alpha$ is equivalent to maximal isotropy for the product Weil pairing. This says $1+\mathrm N\alpha=0$ in $\mathbf F_p$. Conversely that condition gives a principal polarisation over $K$, as a homomorphism to the dual, by the quotient construction.

Two of the resulting polarisations are isomorphic precisely if an element of the signed permutation group $\mathrm O_2(\mathbf Z)$ takes one slope to the other. This follows either by pulling back the polarised isomorphism and using (1), or from the two elliptic factors of minimum degree in Ţurcaş's Lemma 4.2. On slopes the action is
$$
 \alpha\longmapsto \alpha,\ -\alpha,\ \alpha^{-1},\ -\alpha^{-1}.
$$
Every nonrational slope of norm $-1$ has orbit size four: $\alpha^2=1$ forces rationality and a nonrational root of $\alpha^2=-1$ has norm $+1$. There are $p+1$ solutions of the norm equation and $1+(\frac{-1}{p})$ rational solutions. **The total number of geometric principal polarisation classes on $A_\tau$ is exactly**
$$
                         \frac{p-(\frac{-1}{p})}{4}.
 \tag{2}
$$
All have representatives over $K$. For a norm-$-1$ graph the image of any elliptic direction $(a,b)$ with coprime integer coordinates has degree $p(a^2+b^2)$ for the descended polarisation. Indeed the graph meets this copy of $E$ trivially, by nonscalarity. Non-CM ensures these are all elliptic directions. Hence every polarisation in (2) is geometrically indecomposable and is the Jacobian polarisation of a genus-two curve.

For the product polarisation upstairs, the Rosati involution on $M_2(\mathbf Q)$ is transpose. There is just one imaginary quadratic subalgebra on which transpose acts by complex conjugation. Its trace-zero part must be the line spanned by
$$
 I_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
Consequently this algebra is $\mathbf Q(i)$. The matrix $I_0$ preserves $\Gamma_\alpha$ exactly when $\alpha^2=-1$, which the norm condition excludes. Since $\mathbf Q[I_0]\cap M_2(\mathbf Z)=\mathbf Z[I_0]$, its intersection with (1) is exactly $\mathbf Z+p\mathbf Zi$. Thus this compatible action has conductor $p$ for every member of (2).

## The binary quadratic form and its ring class

There is an explicit label for every member of (2). On a norm-$-1$ graph let $t=\operatorname{Tr}\alpha$. For any geometric Néron–Severi class, its pullback matrix is $pS$, where $S=\left(\begin{smallmatrix}a&b\\ b&d\end{smallmatrix}\right)$ is integral symmetric. The condition for descent is
$$
                     a-d+t b=0\bmod p.
$$
Indeed on $P,Q$ the product pairing on the graph is the Weil pairing raised to $a+b(\alpha+\alpha^\dagger)+d\alpha^\dagger\alpha=a+bt-d$, where $\dagger$ denotes the adjoint for the elliptic Weil pairing. The condition is also sufficient by descent along a totally isotropic subgroup. For arbitrary symmetric $S$ one can first add a large multiple of $I_2$, which itself satisfies the condition, to work with ample classes. Intersection numbers on $A_\alpha$ give $D^2=2\det S$ and $(D,\lambda)=\operatorname{tr}S$. In particular its Néron–Severi lattice has index $p$ in the lattice of symmetric integral matrices with the determinant pairing, and absolute discriminant $2p^2$.

The refined Humbert form $(D,\lambda)^2-2D^2$ on $\operatorname{NS}(A_\alpha)/\mathbf Z\lambda$ is
$$
                Q_t(x,y)=(px-ty)^2+4y^2,\qquad
                \operatorname{disc}Q_t=-16p^2.
$$
This is the norm on the lattice $I_t=\mathbf Zp+\mathbf Z(-t+2i)$ in $\mathcal O_2=\mathbf Z+2\mathbf Zi$. See [Ernst Kani, *Curves of Genus 2 on Abelian Surfaces*, §2 (July 2026)](https://www.queensu.ca/academia/kani/sites/acadkaniwww/files/uploaded_files/Preprints/CurvesAS3.pdf) for the general refined invariant. The explicit product-surface formula in his Theorem 6 assumes an isomorphism to a product of elliptic curves. The order (1) has no nontrivial idempotent, since such a matrix would have trace one and determinant zero in a field modulo $p$.

To identify the associated class, let $\mathcal O_{2p}=\mathbf Z+2p\mathbf Zi$. The ring $\mathcal O_2$ has class number one, by the ring class number formula, and units $\{\pm1\}$. The extension of proper invertible ideals from $\mathcal O_{2p}$ to $\mathcal O_2$ therefore gives
$$
          \operatorname{Pic}(\mathcal O_{2p})
          \simeq (\mathcal O_2/p\mathcal O_2)^\times/\mathbf F_p^\times,
$$
cyclic of order $p-(\frac{-1}{p})$. Explicitly the inverse sends a residue line generated by a unit $z$ to the preimage of that line in $\mathcal O_2$, whose localisation at $p$ is a unit times $\mathcal O_{2p}\otimes\mathbf Z_p$; elsewhere the two orders agree locally. Our $z=-t+2i$ has nonsquare norm $t^2+4$, since it is the discriminant of the equation of $\alpha$. Conversely every projective residue line of nonsquare norm has a unique representative of this shape after scaling, and each such $t$ lifts to two conjugate norm-$-1$ slopes. Their classes of polarisations coincide. Conjugation, or inversion of the ideal class, sends $t$ to $-t$. The norm square class on the cyclic group is its nontrivial quadratic character. Hence (2) runs through the entire nonsquare coset in this ring class group, modulo inversion. Distinct labels give inequivalent unoriented norm forms: an isometry is multiplication by a norm-one element of $\mathbf Q(i)$, optionally followed by conjugation; extension to $\mathcal O_2 I_t=\mathcal O_2$ forces the multiplier to be $\pm1$. This is a class of a lattice of algebraic cycles. Its identification does not give a CM elliptic curve of that ring class over $K$.

## Descent and a common fourfold

Write $B_\alpha$ for the polarised quotient of a norm-$-1$ graph. Its geometric automorphisms preserving the origin and polarisation are $\{\pm1\}$ by the free four-element action above. Its field of moduli is rational. Indeed an element outside $G_K$ sends the slope to $\alpha^p=-\alpha^{-1}$; the signed permutation $I_0$ identifies this conjugate with $B_\alpha$. The two isomorphisms from the complex conjugate both have square $-1$. Thus $B_\alpha$ has no model over $\mathbf R$. More precisely, with the $K$-model just constructed, the two-cocycle of the relative descent datum takes value $-1$ on the pair of nonidentity elements of $\operatorname{Gal}(K/\mathbf Q)$. Its image in the Brauer group is the cyclic algebra $(K/\mathbf Q,-1)$.

Fix the common unpolarised surface $A/K$, and put $W=\operatorname{Res}_{K/\mathbf Q} A$, an abelian fourfold over $\mathbf Q$. The Weil restrictions of all the polarisations in (2) are principal over $\mathbf Q$. Over the algebraic closure each is the square $B_\alpha^2$ as a polarised variety. Unique decomposition of a principally polarised abelian variety into indecomposable polarised factors, or the components of its theta divisor, makes the resulting polarisations pairwise geometrically inequivalent. This yields (2) distinct rational principal polarisations on the same $W/\mathbf Q$.

## Rational forms with isomorphic integral Tate modules

Choose trace-zero $\tau\in F^\times$, so that $\tau^p=-\tau$. After the usual geometric identification of a quadratic twist, this gives a $G_\mathbf Q$-equivariant isomorphism $\tau:E[p]\longrightarrow E^\chi[p]$. For $s\in\mathbf F_p^\times$ form the rational surface
$$
                     A_s=(E\times E^\chi)/\Gamma_{s\tau}.
$$
Over $K$ these are the common unpolarised surface already considered. Conjugating by the quotient maps identifies
$$
 \operatorname{Hom}_{\mathbf Q}(A_s,A_t)
       =\{(a,b)\in\mathbf Z^2:bs\equiv ta\pmod p\}.
 \tag{3}
$$
Indeed the integrality observation applies over the algebraic closure. Over $\mathbf Q$ the off-diagonal entries vanish because $E$ and its nontrivial twist are not rationally isogenous: a nonzero geometric homomorphism is an integer times the twist isomorphism, and is negated by the nonidentity element of $\operatorname{Gal}(K/\mathbf Q)$. The graph condition then gives (3).

An isomorphism requires both diagonal entries to be units, so $A_s\simeq_{\mathbf Q} A_t$ exactly for $t=\pm s$. There are **$(p-1)/2$** distinct rational isomorphism classes, and every one has endomorphism ring over $\mathbf Q$
$$
                        \{(a,b)\in\mathbf Z^2:a\equiv b\bmod p\}.
 \tag{4}
$$
For any prime $\ell$, choose $a=1$ and $b\equiv t/s\bmod p$ prime to $\ell$. When $\ell=p$ the congruence already ensures this. The resulting isogeny has degree $b^2$ and induces a $G_\mathbf Q$-equivariant integral Tate-module isomorphism at $\ell$. More generally this is exactly the coprime-degree hypothesis of [Jamie Bell, *Non-isomorphic abelian varieties with the same arithmetic*, Proposition 2, 2025](https://doi.org/10.1098/rsos.250310). Thus these surfaces have isomorphic Mordell–Weil groups and isomorphic finite-level Selmer groups as abstract groups over every number field. Those invariants cannot distinguish the rational forms in (3).

## Specialisation at ramified contact primes

Suppose $q\ge5$, $q\ne p$, ramifies in the Cartan field. In the original tame quartic contact situation, pass to good reduction and write $i$ for the order-four automorphism on the special fibre giving the non-Cartan inertia action on $V$. Thus $i^2=-1$ and $i\alpha=\alpha^pi$ on $V$. The automorphism $iI_0$ of the product is polarised, squares to $1$, and preserves $\Gamma_\alpha$, by $\alpha\alpha^p=-1$. It induces a polarised involution on the special fibre of $B_\alpha$. The graphs of $i$ and $-i$ each meet $\Gamma_\alpha$ in a line of order $p$: the non-Cartan operator $\alpha^{-1}i$ squares to $1$, and therefore has the two distinct eigenvalues $+1,-1$. The polarisation $pI_2$ has degree $2p$ on either elliptic graph. After quotienting, its degree on each image is $2$. In particular the specialisations all lie in the Humbert locus admitting a degree-two elliptic subvariety. This is a fibrewise statement and supplies no global upper bound for the ramified contact support.

## Global gap

The original prime forces either a linear number of distinct principal polarisations on the same rational fourfold of this specified type, or a linear number of distinct rational forms of one abelian surface over $K$ in the same integral Tate-module isomorphism class. Both statements are independent of the conductor of $K$. A uniform upper bound for either narrowly specified family would bound the exceptional prime. The geometric polarisation count (2) holds even if $E$ and the Cartan are chosen over an algebraically closed field with no arithmetic condition. Consequently an upper bound must use the field of definition. The rational endomorphism algebras are constant here, whereas the geometric integral order in (1) has index $p^2$ and the rational order in (4) has index $p$. Finiteness theorems for the rational algebras alone do not bound either order.
