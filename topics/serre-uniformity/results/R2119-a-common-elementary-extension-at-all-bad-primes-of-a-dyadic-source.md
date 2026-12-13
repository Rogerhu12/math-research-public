# The same elementary 2-extension at every true pole and every ramified reflection

Let $p>73$ be 7 modulo 8, $K=\mathbf Q(\sqrt{-p})$, $C=\operatorname{Cl}(K)$, $h=|C|$, $H/K$ its Hilbert class field and $k=\overline{\mathbf F}_2$. Fix $\mathfrak p_2$ over 2 and let $o$ be its order in $C$. We use [the half-line theorem](R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md) and its strict group $\mathcal S(\chi)$. For $a\in C$, $a\ne1$, put
$$
 {\cal R}_a=\{\chi:C\to k^\times :
     \chi(a)\ne1,\ \chi(\mathfrak p_2)\ne1,\ {\cal S}(\chi)=0\},\qquad
                       r_a=|{\cal R}_a|.
$$
We count both characters of an inverse pair. The set is stable under inversion and coefficient Frobenius.

**Theorem (proved).** There is a finite Galois extension $F_a/\mathbf Q$, containing $H$ and unramified outside $2,p$, depending only on $p$ and the inverse pair of $a$. Its group $V_a$ over $H$ is elementary abelian of rank $R_a$ between $r_a$ and $2r_a$. On restriction of its dual to $C$ the characters are exactly the members of the set $\mathcal R_a$, each with multiplicity one or two.

Let $E/\mathbf Q$ be a non-CM source of the half-line theorem with $p$-vertex $x'_a$ of the conductor-two block. In particular $E$ has good supersingular reduction at 2 after quadratic twisting. Denote by $M$ its actual Cartan sign field. Then **every** odd prime $q\ne p$ in any of the following sets satisfies complete splitting of all primes of $H$ above $q$ in $F_a/H$.

* $q$ is a true pole, $v_q(j(E))<0$.
* $q$ ramifies in $M$ or in the two-division sign field $\mathbf Q(\sqrt{j(E)-1728})$.
* $q\equiv1\bmod4$, $v_q(j(E)-1728)>0$ and $q$ is not represented by $u^2+p^2v^2$.

In particular the statement includes odd positive valuations of $j(E)-1728$, not only primes ramified in the Cartan sign field.

For rational primes inert in $K$ the complete-splitting condition over $H$ has relative density
$$
                                2^{-R_a/2}.
$$
This remains the exact relative density after prescribing any compatible abelian Frobenius conditions, including the negative pole progression $q\equiv-1\bmod p$. For rational primes split in $K$, fix the class $c$ of one of the two primes of $K$ above $q$, up to inversion, and put
$$
 R_a(c)=\dim_{\mathbf F_2} V_a^c,\qquad
 r_a(c)=\#\{\chi\in{\cal R}_a:\chi(c)=1\}.
$$
The corresponding relative density, again with any compatible finite abelian prescriptions, is
$$
                      2^{-R_a(c)},\qquad
                 r_a(c)\le R_a(c)\le 2r_a(c).                     \tag{1}
$$
In particular for $c=1$ the saving is $2^{-R_a}$. When $c$ generates $C$ there is no restriction from this extension. Complete splitting over $H$ then holds automatically. These are densities of the necessary splitting tests, not of actual exceptional curves or of their bad primes.

At every odd ramified Cartan reflection prime $q\ne p$ one has $(q/p)=+1$. Thus the inert density applies to negative poles, inert binary ramification and inert ordinary Gaussian collisions. A Cartan ramification prime itself is always in the split case. If $q\equiv1\bmod4$ there is also the necessary condition
$$
                      q=u^2+p^2v^2,\qquad uv\ne0 .               \tag{2}
$$
The relative density (1) is unchanged on imposing this Gaussian representation. In particular among all primes satisfying (2), even with any further compatible abelian conditions, the density passing the additional test equals
$$
                    \frac1h\sum_{c\in C}2^{-R_a(c)}
                     \ \le\ 1-\frac{1-2^{-R_a}}h.               \tag{3}
$$
The formulation by splitting over $H$ applies irrespective of $(q/p)$, including $q=3$. It is not claimed that every split class gives a nontrivial saving.

There is the following dichotomy, uniform in the source. Put $L=H(\sqrt[4]{-p})$ and let $d$ be the 2-rank of its class group modulo the primes over two. Then
$$
                  d+R_a\ \ge\
            h(1-1/\operatorname{ord}(a))-h/o\ \ge\ 2h/3-h/o.
                                                                  \tag{4}
$$
Thus, for example, along any sequence with $d=o(h)$ the relative densities in the inert and principal split cases are at most $2^{-h/3+o(h)}$ and $2^{-2h/3+o(h)}$ respectively. Here $o\ge\log_2(p/4)$. The other non-Gaussian block already forces the original large strict-class lower bound by the half-line theorem.

## 1. A canonical space of global classes

Write $J=J_0(p)$. For $\chi\in\mathcal R_a$ and each simple ordinary branch $\gamma$ from §1 of the half-line theorem, the projected residual module $M_\gamma=e_\gamma(J[2]\otimes k)$ is isomorphic to $V_\chi=\operatorname{Ind}_K^{\mathbf Q}\chi$. Here simple means that the residue Hecke ring after scalar extension is $k$. There is at least one such branch. The dimension is two by characteristic-zero multiplicity one and flatness of the Tate lattice. All choices of isomorphism differ only by a scalar.

Consider the subspace in $H^1(G_{\mathbf Q,\{2,p,\infty\}},M_\gamma)$ with localization at 2 in the common line of the unramified-twist formal-coordinate images. It is at most one-dimensional by $\mathcal S(\chi)=0$. It is exactly one-dimensional. Take the CM half-sum of the half-line theorem with $p$-fixed vertex $x'_a$. Its $p$-component has nonzero $\gamma$ projection since $\chi(a)\ne1$. This construction of a line uses only $p,\chi$ and $\gamma$. Any CM calibration detecting $\chi$ gives the same line. The actual half-sum of $E$ also spans this line, by the same $p$-component calculation and §2 of that theorem. In particular the line itself has no dependence on the actual sign field, on an unknown rational point, or on a Mordell–Weil index.

Restrict a nonzero class on this line to $G_H$. This is a homomorphism into $V_\chi$ since $G_H$ acts trivially there. It is nonzero since $H^1(\operatorname{Gal}(H/\mathbf Q),V_\chi)=0$ by odd order of $C$ and $V_\chi^C=0$. Its two coordinates in the induced basis are nonzero additive $k$-valued characters exchanged by complex conjugation, with respective $C$-types $\chi$ and $\chi^{-1}$. Indeed restriction is equivariant and the nonzero image spans the irreducible module. Take the $k$-span of both coordinates for all $\chi\in\mathcal R_a$ and all simple branches. It is stable under $\operatorname{Gal}(H/\mathbf Q)$ and under squaring coefficients, because we included all branches and the construction of the local line commutes with coefficient Frobenius. The $\chi$-component has dimension one or two since there are at most two branches per inverse pair and each contributes one line of this type.

This space of additive characters comes by scalar extension from an $\mathbf F_2$-space of the same dimension. For instance the finitely many homomorphisms factor through a finite elementary abelian quotient, and ordinary row reduction on its dual commutes with coefficient Frobenius. Let $F_a$ be the fixed field of their common kernel in $\overline H$. It has the properties in the theorem, and $V_a$ is dual to this character space. Since every $C$-type is nontrivial, $[C,V_a]=V_a$, where the notation uses the natural action of $C$ on $V_a$. In particular the abelianization of $\operatorname{Gal}(F_a/\mathbf Q)$ is just that of $\operatorname{Gal}(H/\mathbf Q)$, of order two.

For the count (4), every $\chi$ nontrivial on both $a$ and $\mathfrak p_2$ which is missing from $\mathcal R_a$ has a strict class. As in [the strict dihedral class theorem](R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md), restriction to $H$ and then $L$ gives a nonzero $\chi$-character of the stated class quotient, since the ramification at $p$ is killed by $L/H$ and the kernel of the restriction has trivial $C$-action. These distinct character directions contribute independently. Deleting the two annihilators gives (4).

## 2. Why all the indicated primes split

Let $D_E$ be the original half-sum on the quadratic twist of $J$ as in the half-line theorem, including the multiplier $\operatorname{num}((p-1)/12)$. At a true pole $q\ne2,p$ every marked $p$-line on the geometric curve specializes to a cusp on $X_0(p)$, by finiteness of the invariant map and the description of its poles. The two rational cusps have difference killed by the multiplier. Thus $D_E$ reduces to zero over a suitable local extension.

At a ramified sign prime $q\ne2,p$, the determinant is unramified, and the inertia element acting outside the Cartan interchanges the two halves. As in the half-line theorem this forces potentially good reduction and an order-four automorphism on the special curve. It pairs all the $p$-lines, and the half-sum reduces to the Gaussian sum containing one representative from each pair. This class is also zero since it lifts to a rational Gaussian class on $J$ killed by two after the cuspidal multiplier, and $J(\mathbf Q)$ has odd torsion order by the rational torsion theorem of Mazur. This includes characteristic three, where all cyclic subgroups of order four in the special automorphism group are conjugate.

There is a second reason for the half-sum to have zero local Kummer class. Suppose the special reduction is Gaussian and an order-four automorphism $i$ acts on $p$-lines as the central involution in the marked torus. Its shift is $(p+1)/2$, which is even. Each chosen half is now a union of two-element orbits of $i$. Its reduced class is **twice** the corresponding sum over one representative from each of those orbits, with the same cuspidal multiplier and centering at $\infty$. The two complementary representative sums add to the complete Gaussian representative sum, which is zero as above. The representative class thus obeys the twisting sign of the original half-sum, provided the special subgroup generated by $i$ is stable under descent. Indeed it does not depend on the representatives within the orbits and complementing the half negates it. This stability is automatic at $q\ge5$, and at 3 it suffices that the projective inertia be generated by this rotation. A reduced half of the class with this equivariance lifts uniquely to a half of $D_E$ with the specified reduction over a suitable extension since the kernel of reduction is uniquely 2-divisible. By uniqueness the twisting sign persists over $\mathbf Q_q$. This again gives zero local Kummer class.

We verify the coverage by these two cases.

* The two-division sign field has the stated square class by $j-1728=c_6^2/\Delta$. Outside the pole case a ramified odd prime gives odd positive valuation and potentially good reduction. Under good geometric reduction inertia on the prime-to-$q$ torsion comes from geometric automorphisms, and its action on the three nonzero two-torsion points contains a transposition. Thus the special invariant is 1728 and the inertia contains an order-four automorphism $i$. This follows at $q\ge5$ from the cyclic automorphism groups. At 3 the special projective automorphism group at $j=0=1728$ is $S_3$ and the projective order-two elements lift to order four. These small automorphism groups act faithfully projectively on $p$-torsion. If $i$ is a reflection use the first argument. If it is a rotation it is the central involution just treated. At 3, in the absence of a reflection the projective inertia is cyclic inside the torus, so its order-two subgroup is stable as required.
* Suppose $q\equiv1\bmod4$ and the reduction is Gaussian. For a good model over a geometric extension the action of a Frobenius lift on the reduced $p$-lines is that of Frobenius of a Gaussian $\mathbf F_q$-model composed with an automorphism. All such automorphisms lie in the Gaussian torus $T_i$. The Frobenius endomorphism is multiplication by a Gaussian integer $u+iv$ of norm $q$, since the reduction is ordinary and contains the maximal Gaussian order. The torus is nonsplit at $p$. A projective element of order at most two in this torus is scalar or $i$ and for this Frobenius lift that would mean $p$ divides $u$ or $v$, exactly the representation in (2). In its absence the element has order $>2$, so it determines the marked torus uniquely since the marked torus equals $T_i$. Again use the central involution argument. In particular (2) cannot occur if $(q/p)=-1$.

This proves the claimed local Kummer vanishing. By §1 the whole line for each simple branch has zero localization at each indicated $q$. After restriction to $H$ its characters vanish on all decomposition groups over $q$. Thus every prime above $q$ splits completely in $F_a/H$.

Here is the promised extra information at Cartan ramification. The projective inertia contains a reflection $s$ of determinant square, since the cyclotomic determinant is unramified. Its conjugate by a Frobenius lift is conjugate to $s$ by an inertia element. Indeed at $q\ge5$ the projective inertia in this case has order two. At $q=3$ it is a subgroup of $S_3$ and all its order-two elements are conjugate within it. Thus after multiplying the Frobenius lift by inertia we obtain a projective element centralizing $s$. This centralizer in the nonsplit normalizer is the Klein group generated by $s$ and the central rotation of order two. Both have square determinant, for the latter because $(p+1)/2$ is even. Hence $(q/p)=+1$. If $q\equiv1\bmod4$, the Gaussian Frobenius element also lies in $T_i$ with $i$ the inertia reflection. In this torus, a projective element of order $>2$ would force the marked torus to be $T_i$, contradicting that $i$ is a reflection. Thus (2) is necessary. This also gives $q>p^2$ in this case.

## 3. Exact Frobenius proportions

Write $G=\operatorname{Gal}(F_a/\mathbf Q)$ and $V=V_a$. First fix a Frobenius element in $\operatorname{Gal}(H/\mathbf Q)=C\rtimes\langle s\rangle$, with $s$ acting by inversion. In the inert case this is a reflection $t$. For a fixed lift $g$, the squares of all lifts have the form
$$
                      (vg)^2=(1+t)v+g^2\quad(v\in V)
$$
in additive notation on $V$. Every nontrivial odd character of $C$ is exchanged with its distinct inverse by $t$. Thus on each such pair $t$ is an interchange, even with multiplicities. Its fixed space equals its image under $1+t$ and has half the dimension. Since $g^2$ is fixed by $t$, the proportion of lifts with square one is exactly $2^{-R_a/2}$. This is precisely the condition that the primes above $q$ split over $H$, since their residue degree is two.

In the split case the fixed Frobenius element is $c\in C$ of odd order $m$. The $m$-th powers of lifts agree with
$$
                      (1+c+\cdots+c^{m-1})v+g^m .
$$
The norm is the projector onto $V^c$, which contains $g^m$. Vanishing therefore has proportion $2^{-R_a(c)}$. The dimension bounds follow by counting the $\chi$ with $\chi(c)=1$. These calculations are conjugacy invariant, so Chebotarev gives the density statements. Since $G$ has abelianization of order two cutting out $K$, every relative proportion stays the same after prescribing any compatible Frobenius value in a finite abelian extension of $\mathbf Q$.

Finally let $B$ be the ring class field of conductor $p$ of $\mathbf Q(i)$. Outside $2,p$ condition (2) is exactly complete splitting in $B$, by the principal form of the order $\mathbf Z+p\mathbf Z i$. Here $B/\mathbf Q$ is generalized dihedral with rotations of order $(p+1)/2$. This is the ring class number formula with $p$ inert and unit index two. It contains $K$. Indeed $B$ contains $\mathbf Q(i,\sqrt p)$ since the quadratic extension of $\mathbf Q(i)$ given by $\sqrt p$ is unramified outside $p$ and is trivial on the ring-class principal relations, since for an ideal prime to $2p$ of norm $n$ its character is $(p/n)$ and a generator congruent to a rational unit modulo $p$ gives $n$ a square modulo $p$. Equivalently use the genus field of discriminant $-4p^2$. In the reciprocity check, for odd rational $n$ one has $(p/n)=(-1/n)(n/p)$ and norms of odd ideals in $\mathbf Q(i)$ are 1 modulo four. This verifies the claim including the conductor-two ambiguity over $\mathbf Q$. The extension $\mathbf Q(i,\sqrt p)$ equals $\mathbf Q(i,\sqrt{-p})$.

For any finite abelian $A/\mathbf Q$ one has
$$
                            F_a\cap BA=K.                       \tag{3a}
$$
Indeed $BA/\mathbf Q$ has cyclic commutator acted on through the sign of $\mathbf Q(i)$ since the commutator projects injectively into the rotations of $B/\mathbf Q$, and complex conjugation inverts them. On the odd quotient $C$ of the commutator of $G$, conjugation acts through the sign of $K$. More explicitly $[G,G]$ is the inverse image of $C$ since $[C,V]=V$, and the commutator of $[G,G]$ equals $V$. Thus every metabelian quotient of $G$ factors through $\operatorname{Gal}(H/\mathbf Q)$. The intersection in (3a) is metabelian and can have only an odd-order commutator on which the two distinct sign characters of $K$ and $\mathbf Q(i)$ would both describe conjugation. This forces the commutator to be trivial, so the intersection is abelian, hence equals $K$. In particular any compatible abelian prescription together with splitting in $B$ leaves $C$ and all the $V$-lifts uniformly distributed. Averaging (1) over $C$ gives (3).
