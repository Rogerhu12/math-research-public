# Arbitrarily deep local powers of the actual real two-division unit, without an exceptional representation

This is a boundary for the unit and ordinary-class-group route. It constructs rational elliptic invariants and their **actual** two-division fields. It does not assert that any selected prime is exceptional for the elliptic curve. The selected primes and depths below are free parameters, not attained Cartan levels.

Let

$$
 N=\prod_{p\in{\cal P}}p^{a_p}>1,\qquad a_p\ge1,\qquad
 p>37,\quad p\equiv2\pmod3.

$$
Choose any integer $m>0$ coprime to $N$, and put

$$
 R=\prod_{p\in{\cal P}}p,\qquad C=mR,\qquad
 n=N^3C,\qquad J=256n.                                      \tag{1}

$$
Let $\theta$ be a root of

$$
             g(X)=X^3-NCX-C,
 \qquad F=\mathbf Q(\theta),\qquad w=1+N\theta,               \tag{2}

$$
and let $L$ be the normal closure of $F$. Then the following statements hold.

* $F$ is a totally real, non-Galois cubic field, with normal closure of group $S_3$. For every elliptic curve over $\mathbf Q$ with invariant $J$, $F$ is its two-division cubic field, and $w$ is one of the three normalized marked units defined in (5) below.
* The norm-one ordinary unit $w$ has content $1$ or $3$ in the rank-two group $\ker(N_{F/\mathbf Q}:\mathcal O_F^\times\to\{\pm1\})$. In particular its class modulo $N$-th powers has exact order $N$.
* For each $p\mid N$, there is one prime of $F$ above $p$, and $w$ is an $N$-th power in its completion. In the normalization $v_p(p)=1$,

$$
                       v_p(w-1)=a_p+\tfrac13.             \tag{3}

$$
Thus the localization map on ordinary norm-one units has a kernel containing an element of exact order $N$.
* Write $w_1,w_2,w_3$ for the conjugates of $w$, and set

$$
 B=L(\mu_N),\qquad X=B(w_1^{1/N},w_2^{1/N},w_3^{1/N}).

$$
Then $X/B$ is everywhere unramified, every prime above $6N$ splits completely, and

$$
 \operatorname{Gal}(X/B)\simeq(\mathbf Z/N\mathbf Z)^2.
 \quad\text{Consequently}\quad
 \operatorname{Cl}(B)/\langle[\mathfrak q]:\mathfrak q\mid6N\rangle
       \twoheadrightarrow(\mathbf Z/N\mathbf Z)^2.         \tag{4}

$$
This uses the ordinary ideal class group. Complex conjugation acts as minus one on the displayed quotient.

For each fixed $N$, the parameter $m$ may be chosen so that the fields $F$ are pairwise nonisomorphic. Removing the finitely many rational CM invariants leaves infinitely many non-CM invariants. No assertion of an exceptional representation is made for them.

## 1. The field and the actual two-division marking

For every $p\mid N$, $v_p(C)=1$ and $v_p(NC)=a_p+1$, so (2) is $p$-Eisenstein. It is irreducible and gives a unique totally ramified cubic completion at $p$. Its discriminant is

$$
                    \operatorname{disc}(g)
                    =C^2(4N^3C-27)>0.

$$
All three roots are real and distinct. The unit $4N^3C-27$ has residue $-27$ at every selected $p$. Since $p\equiv2\bmod3$, $(-3/p)=-1$, so this discriminant is not a rational square. Hence the normal closure has group $S_3$. The quadratic resolvent is the real field $\mathbf Q(\sqrt{4N^3C-27})$; it is unramified and inert at each selected $p$.

The substitution $w=1+N\theta$ gives

$$
                  (w-1)^3=nw,\qquad
       f(W)=W^3-3W^2+(3-n)W-1=0.

$$
The polynomial $f$ is irreducible because its roots are related to those of $g$ by an invertible rational affine change. In particular $w$ is an ordinary unit of norm one and trace three.

To identify this field with the two-division field, take any short equation

$$
          E:y^2=x^3+Ax+B_0,\qquad j(E)=J,

$$
and let $r_1,r_2,r_3$ be its three roots. Here $A B_0\ne0$, since $J\ne0,1728$. Define

$$
 w_i=-\frac{(r_j-r_k)^2}{(r_i-r_j)(r_i-r_k)}
     =\frac{3r_i^2+4A}{3r_i^2+A},
       \qquad \{i,j,k\}=\{1,2,3\}.                         \tag{5}

$$
These are unchanged by a common scaling of the roots. For a direct check of their polynomial put

$$
 T_i=\frac1{w_i-1}=\frac{r_i^2}{A}+\frac13.

$$
The elementary symmetric functions of the $r_i$ give

$$
 \sum T_i=-1,\qquad \sum_{i<j}T_iT_j=0,\qquad
 \prod T_i=\frac{4A^3+27B_0^2}{27A^3}=\frac{256}{J}.

$$
Inverting this polynomial shows that each $w_i$ satisfies
$(w_i-1)^3=(J/256)w_i$, which is exactly $f$. Since
$w_i\in\mathbf Q(r_i)$ and $f$ is irreducible of degree three,

$$
                   \mathbf Q(w_i)=\mathbf Q(r_i)\simeq F.

$$
Thus the construction has retained the actual cubic two-division field and the actual normalized marking of every curve with invariant (1). A quadratic twist does not change this conclusion.

## 2. Global primitivity and local roots

The real-trace argument from
[the integral real-unit theorem](../results/R2119-real-trace-rigidity-for-integral-original-two-division-marks.md)
applies. We recall its short proof to keep the construction explicit.

The three conjugates of $w$ have one positive and two negative signs. This follows either from (5), ordering the three real roots $r_i$, or from
$f(-1/2)=n/2-27/8>0$, $f(0)=-1$, and the end behaviour of the cubic.
Suppose $w=\beta^d$ for an odd integer $d>3$. Since $w$ is a unit, so is $\beta$, and its norm is one. Write its conjugates as $a,-b,-c$, with $a,b,c>0$. Then

$$
 abc=1,\qquad a^d-b^d-c^d=3.

$$
We have $a>\max(b,c)$, $a>1$, and $\min(b,c)<1$. Consequently
$a-b-c>-1$. If $a\ge b+c$, the identity

$$
 a^3-b^3-c^3-3abc
 =(a-b-c)(a^2+b^2+c^2+ab+ac-bc)

$$
and the strict inequalities $b,c<a$ give

$$
 3=a^d-b^d-c^d
   >a^{d-3}(a^3-b^3-c^3)\ge3a^{d-3}>3,

$$
a contradiction. Thus $-1<\operatorname{Tr}_{F/\mathbf Q}\beta<0$, impossible for an algebraic integer. Even powers are excluded by the two negative signs. The norm-one unit group is free of rank two, because $-1$ has norm $-1$. The greatest common divisor of the two coordinates of $w$ in any basis is therefore $1$ or $3$. As $(N,6)=1$, its class modulo $N$-th powers has order exactly $N$.

Fix $p\mid N$, and write $a=a_p$. Eisenstein gives $v_p(\theta)=1/3$, hence (3). The logarithm preserves this valuation. Since

$$
              v_p\bigl(\log(w)/N\bigr)=\tfrac13
                                      >\frac1{p-1},

$$
the exponential converges in $F_p$ and

$$
                    z_p=\exp(\log(w)/N)\in F_p,\qquad
                    z_p^N=w.                              \tag{6}

$$
This divides by the **whole** $N$, not only by its $p$-primary part. The same formula holds for each conjugate in the completions of $L$ above $p$. Thus all the marked units, with all their prime factors of $N$, become $N$-th powers at every selected place.

In particular the localization map

$$
 U_F/U_F^N\longrightarrow
       \prod_{p\mid N}F_p^\times/(F_p^\times)^N,\qquad
 U_F=\ker(N_{F/\mathbf Q}:\mathcal O_F^\times\to\{\pm1\}),
                                                               \tag{7}

$$
has in its kernel the class of $w$ of exact order $N$.
No hypothesis on a Mordell--Weil rank, class number, regulator, or residual elliptic representation entered this proof.

## 3. Exact size of the global radical

For $p\mid N$, the class of $w$ is nonzero in $F^\times/F^{\times p}$. It is still nonzero in $L^\times/L^{\times p}$: otherwise the norm for the extension $L/F$, of degree two, would make $w^2$ a $p$-th power in $F$, and $(2,p)=1$ would make $w$ itself a $p$-th power.

The relation $w_1w_2w_3=1$ gives a Galois-equivariant map

$$
 (\mathbf F_p)^3/\langle(1,1,1)\rangle
            \longrightarrow L^\times/L^{\times p}.

$$
The source is the irreducible standard $S_3$-module, since $p>3$. For completeness, identify it with the subspace whose coordinates sum to zero. A nonzero invariant subspace contains a vector with two unequal coordinates; subtracting its image under the corresponding transposition gives a nonzero multiple of $e_i-e_j$. The $S_3$-orbit of that vector spans the whole subspace. The map is nonzero by the preceding paragraph and is therefore injective.

The same two generators are independent at every depth $p^a$. Indeed if
$w_1^u w_2^v=y^{p^a}$ in $L$, and the smaller of the two $p$-adic orders of $u,v$ is $t<a$, divide the exponents by $p^t$. Since $L$ is real, the only $p$-power root of unity in $L$ is one, so

$$
            w_1^{u/p^t}w_2^{v/p^t}=y^{p^{a-t}},

$$
contradicting the independence modulo $p$. Hence the radical subgroup generated by the $w_i$ in $L^\times/L^{\times N}$ is

$$
                  (\mathbf Z/N)^3/\langle(1,1,1)\rangle.
                                                               \tag{8}

$$

Cyclotomic base change does not remove any of these relations, even when $[B:L]$ is divisible by a selected $p$. In fact

$$
                  L^\times/L^{\times N}
                     \longrightarrow B^\times/B^{\times N}
                                                               \tag{9}

$$
is injective for this odd $N$. To prove it, suppose $u\in L^\times$ has an $N$-th root in $B$. Because $\mu_N\subset B$, its unique real $N$-th root $b$ also belongs to $B$. The extension $B/L$ is abelian; hence the intermediate extension $L(b)/L$ is Galois. But $L(b)\subset\mathbf R$, and $X^N-u$ has only one real root. Every $L$-conjugate of $b$ is real, so $b\in L$. This proves (9), without a degree-coprimality assumption.

Kummer theory now identifies

$$
 \operatorname{Gal}(X/B)
   \simeq\operatorname{Hom}\left(
          (\mathbf Z/N)^3/\langle(1,1,1)\rangle,\mu_N\right),

$$
which proves the exact size in (4). It also specifies the permutation marking: the radical module is the standard $S_3$-module, and the Galois group is its dual with the cyclotomic factor. Choosing real roots of all the $w_i$, complex conjugation fixes those roots and inverts $\mu_N$; it acts by minus one on the Galois group.

## 4. Ordinary unramifiedness and the split primes

At a finite prime of $B$ not dividing $N$, each $w_i$ is an ordinary unit. Adjoining an $N$-th root is unramified: over the local integer ring the polynomial $Z^N-w_i$ defines a finite étale algebra, because the root and $N$ are units. At primes dividing $N$, (6) shows that all three polynomials already split over the completion of $B$. Thus $X/B$ is unramified at every finite prime and totally split above $N$.

It is also totally split above $2$ and $3$. For a prime of $L$ above $q=2$ or $3$, its residue degree $f$ divides six, and

$$
 2^6-1=63,\qquad 3^6-1=728.

$$
These numbers have no prime divisor greater than $37$. Raising to the $N$-th power is consequently an automorphism of the residue-field units and of the principal units. Every $w_i$ has an $N$-th root already in this completion of $L$, and hence in the completion of $B$.

There are no real places of $B$, since it contains $\mu_N$ with $N>37$. The extension is therefore unramified at every place in the ordinary Hilbert-class-field sense. Artin reciprocity gives (4), including the quotient by the classes of the primes that split above $6N$. More generally every rational prime $q\nmid N$ for which $(N,q^6-1)=1$ splits at all its primes in $X/B$. This follows from the same unit argument. Thus a fixed finite set of small primes can also be required to split by taking the selected primes large enough.

The standard Kummer correspondence used in §3 and the ordinary Hilbert class field statement used here may be found in J. S. Milne, [Class Field Theory, version 4.03](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Chapter VII, Appendix A, Theorem A.3, and Chapter V, §3, Example 3.9. The actual radical degree and all local splitting claims needed in the application have been proved above.

## 5. Variation and the exact boundary

For fixed $N$, infinitely many different fields occur. Given any finite list of earlier fields, choose a new prime $q\nmid6N$ unramified in all of them. Impose

$$
             4N^3mR-27\equiv0\pmod q,\qquad
             4N^3mR-27\not\equiv0\pmod {q^2},

$$
together with $m$ coprime to $N$. The linear coefficient is a unit modulo $q$, so these are compatible nonempty congruence conditions. Here $q\nmid C$ and the discriminant of (2) has valuation exactly one at $q$. Its field discriminant also has valuation one, since the index of an integral order enters by a square. Thus $q$ ramifies in the new field and distinguishes it from all fields in the finite list. Positive solutions for $m$ exist by the Chinese remainder theorem.

This construction sharpens the scope of the
[actual ordinary Kummer quotient](../results/R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md)
and the integral real-unit test. It does not contradict those necessary conditions. It shows that their ordinary unit kernel, arbitrary selected depths, full standard rank-two radical, and splitting at the small and selected primes can coexist for the genuine two-division field of rational elliptic invariants without assuming any exceptional Galois representation. The curve has integral $J$, so there are no pole primes to add to (4).

Any independently proved special-value or group-ring annihilator of the marked quotient in (4) must also annihilate this explicitly constructed quotient of exponent $N$. Thus the corresponding necessary divisibilities may hold here without an exceptional elliptic representation; the construction supplies no reason for such an annihilator to be a unit.

In particular, one cannot conclude that these marked ordinary class quotients or localization kernels must vanish uniformly over moving two-division fields. To exclude an actual exceptional prime by this route one must use further global information from the original torsion representation, or independently verify vanishing for the actual field in question. The construction proves no normalizer containment, no isomorphism with a CM torsion module, and no counterexample to Serre uniformity.

The previous real-trace theorem supplies the content calculation. The actual-quotient theorem supplies the context for comparison, while the last section of [R2118](../results/R2118-full-depth-inertia-and-principal-ideals.md) concerns different, imaginary quadratic ideal-class tests. None of those assertions is replaced. The addition here is the explicit moving, actual two-division family (1)--(2) and its ordinary split class quotient without an exceptional-representation hypothesis.
