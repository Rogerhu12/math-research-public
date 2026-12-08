# A second Frey curve with binary tetrahedral inertia at two for the genuine eighth-level poles

Let \(J=j(E)\) belong to the true eighth-level Eisenstein branch of [the marked-curve theorem](R2118-a-fixed-rank-one-curve-for-all-eisenstein-eighth-order-comparisons.md), with original exceptional product \(P>1\). Use the [four geometric poles and the saturated Mordell–Weil parameter](R2118-two-fixed-translated-divisibility-sequences-for-the-original-eighth-level-poles.md). There is **one** auxiliary elliptic curve \(F/K\) for the whole marked point, for \(K=\mathbf Q(\sqrt2,\sqrt3)\). It has a \(K\)-rational point of order two. It has good reduction at three, and is semistable at every odd place. Every odd place of multiplicative reduction lies above a true pole of \(J\), and its minimal discriminant valuation is a multiple of \(2P\). Its inertia image at the unique dyadic place is \(\mathrm{SL}_2(\mathbf F_3)\) on each \(F[p]\), \(p>37\). For every original \(p\mid P\), \(F[p]\) has full image \(\mathrm{GL}_2(\mathbf F_p)\) over \(K\).

For each original \(p\) a parallel-weight-two Hilbert newform over \(K\) at level a power of the single dyadic prime of exponent at most 26 gives \(F[p]\). The newform is non-CM. For \(p\) above an absolute effective constant there is an actual elliptic curve \(B/K\) on a fixed finite list, with good reduction away from two, non-CM and a \(K\)-rational two-torsion point, such that \(F[p]\simeq B[p]\). At a true pole \(q\) the four primes of \(K\) over \(q\) supply the four simultaneous trace conditions in §5. The construction includes the complete odd prime-power divisibilities of the geometric input. The comparison with fixed low-level curves proved here is modulo each such prime \(p\).

## 1. The actual pair of cusps and its two unit identities

Recall
\[
 D:\ Y^2=x(x^2+36x+36),\quad Z=(0,0),\quad G=(-2,8),\quad
 C=(-6+6\sqrt2+6\sqrt6,-36-36\sqrt3-12\sqrt6).
\]
The marked point is \(R=k(2G)+T\), \(T=O\) or \(Z\), with \(4C=2G\). Set
\[
 X=R-C=[4k-1](C+T).
\]
It has infinite order. Write \(\sigma\) for the automorphism changing the sign of \(\sqrt3\) only. Put \(e=-18-12\sqrt2,\ T_e=(e,0)\). The group law gives \(\sigma C-C=T_e\). For exact verification, the differences from \(C\) to its conjugates, in the order of changing the signs of \(\sqrt2\), \(\sqrt3\), and both, are
\[
 (-6,-12\sqrt6),\qquad (-18-12\sqrt2,0),\qquad(6,-24\sqrt3).
\]
They follow by the chord formula with slope \((Y_i+Y_C)/(x_i-x_C)\), abscissa \(m^2-36-x_i-x_C\), and ordinate \(m(x_C-x_{\rm new})+Y_C\) from the point \(-C\). The first and last differences have order four. In particular only the indicated nonzero two-torsion difference is used to pair the actual poles \(C,\sigma C\).

Normalize via \(x'=x/6,\ y'=Y/(6\sqrt6)\), obtaining
\[
 D':\ y'^2=x'(x'^2+6x'+1),\qquad
 a=e/6=-(1+\sqrt2)^2,\quad b=-3+2\sqrt2,\quad ab=1.
\]
On the translated point define the following functions and unit:
\[
 u=x'(X)-a,\qquad t=64u/a,\qquad t+64=64x'(X)/a,\qquad
 \alpha=1-\sqrt2-\sqrt6 .
 \tag{1}
\]
The symbols \(X,C,T_e\) also denote their images on \(D'\) when this is specified by primed coordinates. The divisor of \(u\) in the \(R\)-coordinate is \(2(\sigma C)-2(C)\). This is the standard double zero at the two-torsion root \(a\) of \(x'-a\) and the double pole at infinity. At every prime away from six there is good reduction of \(D'\), the same double orders, and distinct cusp specializations by the geometric-poles theorem. The other two cusps are not zeros or poles of \(t\).

The two-descent character \(x'\) on \(D'\) is multiplicative in \(K^\times/K^{\times2}\), with value \(1\) at \(O\) and \(ab=1\) at \((0,0)\). This standard character follows also by intersecting a line \(y'=mx'+n\) with the cubic: the product of its three abscissas is \(n^2\), with the usual tangent, vertical-line and two-torsion conventions. Thus the class of \(x'(X)\) is exactly \(x'(C)=-1+\sqrt2+\sqrt6\), for either \(T\) and every odd signed multiplier \(4k-1\). Equation (1) gives
\[
 t+64=\alpha z^2,\qquad z\in K^\times.
 \tag{2}
\]
Here \(a=-(1+\sqrt2)^2\); the factor of 64 is a square. The element \(x'(C)\) satisfies \(v^4+4v^3-10v^2-28v+1=0\), and \(\alpha\) is a global algebraic unit. None of \(u,t,z\) vanishes. Translation by \((a,0)\) sends \(x'-a\) to \(a(a-b)/(x'-a)\), by the same chord formula. Since \(\sigma X=X+T_e\) on \(D\), and sign change of the normalized ordinate does not change the abscissa, this proves the exact relation
\[
                         u\,\sigma(u)=a(a-b).                  \tag{3}
\]

## 2. Good reduction at three and a global integral model away from two

The quadratic discriminants of \(K\) are \(8,12,24\). The biquadratic discriminant formula gives \(\mathrm{disc}(K)=2304\). Minkowski's ideal-class bound is \(4!\sqrt{2304}/4^4=9/2\). Every prime over three has residue degree at least two since \(s^2=2\) has no solution modulo three. Thus every generator of an ideal class needed in that bound is supported over two, and \(\mathcal O_K[1/2]\) is a principal ideal domain. The place over two is unique with ramification degree four and residue field \(\mathbf F_2\): for example \(K\) is the real subfield of \(\mathbf Q(\zeta_{24})\), and in the tower \(\mathbf Q_2(\zeta_8,\zeta_3)\) complex conjugation acts nontrivially on the unramified quadratic subfield \(\mathbf Q_2(\zeta_3)\), while the inertia from \(\mathbf Q_2(\zeta_8)\) has order four. Its image injects into the order-four real-subfield Galois group.

At the primes over three the normalized model \(D'\) has discriminant \(16(36-4)=512\), a unit. The extension in the \(\sqrt3\) direction is ramified over the unramified quadratic \(\mathbf Q_3(\sqrt2)\); \(\sigma\) acts trivially on the residue field. On normalized coordinates \(\sigma(C')=-(C'+T'_e)\) because \(\sqrt6\) changes sign. Consequently \(2\bar C'=\bar T'_e\ne O\) on the good fiber. Both \(\bar C'\) and \(\bar C'+\bar Z\) have exact order four, as do all their odd multiples. Their abscissas are finite, nonzero, and different from \(a\). Thus \(t,t+64,z\) are units at every prime over three.

Choose in \(\mathcal O_K[1/2]\) a generator \(d\) of the denominator ideal of \(z\), meaning \(v(d)=\max(0,-v(z))\) at each odd place, and put \(w=dz\). Define
\[
 F:\quad Y^2=X_1^3+A X_1^2+B_1 X_1,\qquad
 A=\alpha w,\quad B_1=16\alpha d^2.                           \tag{4}
\]
The point \((0,0)\) has order two. Changing the chosen sign of \(z\) gives a quadratic twist by \(-1\). Replacing \(d\) by a unit multiple \(\epsilon d\) gives the twist by \(\epsilon\), a finite ambiguity modulo squares of \(S\)-units for \(S=\{v\mid2\}\). One choice of (4) applies to all \(p^h\parallel P\). Its identities are
\[
 A^2-4B_1=\alpha d^2t,\quad
 c_4=16\alpha d^2(t+16),\quad
 \Delta=4096\alpha^3d^6t,\quad j_F=(t+16)^3/t.                \tag{5}
\]
This computes the modular parameter directly from the equation.

At any odd place with \(v(t)>0\), the quantities \(z,d\) are units, \(c_4\) is a unit and \(v(\Delta)=v(t)\). For \(v(t)<0\) one has \(v(z)=v(t)/2\), \(v(d)=-v(t)/2\); hence \(c_4\) is again a unit and \(v(\Delta)=-2v(t)\). These are minimal multiplicative models since a unit \(c_4\) prevents further integral minimization. For \(v(t)=0\), \(z\) is integral, \(d\) is a unit, and \(\Delta\) is a unit. In particular \(F\) has good reduction at three.

For an actual pole \(q\ge5\), the geometric-poles theorem gives \(q\) split completely in \(K\), one prime \(\mathfrak q\) at which \(X\) reduces to \(O\), and local parameter order \(h_q=-v_q(J)/8\) divisible by \(P\). At that prime \(v(t)=-2h_q\). At its \(\sigma\)-conjugate \(X\) reduces to \(T_e\) with the same order, \(v(t)=2h_q\). The other two primes have \(v(t)=0\). Conversely every odd multiplicative place arises in this way, since its reduction of \(R\) is either \(C\) or \(\sigma C\). The two bad discriminant valuations are \(4h_q,2h_q\). An original \(p\mid P\) cannot itself be such a \(q\), because \(q\equiv\chi_{-3}(q)\pmod P\). Hence \(F\) has good reduction at every place above each original \(p\).

## 3. Binary tetrahedral inertia and full residual image

Normalize \(v\) at the dyadic prime by \(v(2)=4\). Since \(\sigma\) fixes this place, (3) and \(a-b=-4\sqrt2\) give \(2v(u)=10\). Thus \(v(t)=29,\ v(t+16)=16,\ v(j_F)=19\). The curve has potentially good reduction with supersingular reduction \(j=0\). From (5),
\[
                    v(\Delta)=77+6v(d)\equiv5\ \text{or}\ 11\pmod{12}.
 \tag{6}
\]
Any isomorphism between Weierstrass equations over this local field multiplies discriminants by a twelfth power. Equation (6) therefore remains valid modulo 12 on a minimal integral model, irrespective of the choice of \(d\), including choices with negative dyadic valuation.

Over the maximal unramified local field take the finite extension cut out by the action of inertia on the prime-to-two Tate module \(T_p F\), for any fixed \(p>37\). Its degree \(e\) is the inertia image order and it is totally ramified. The Néron–Ogg–Shafarevich criterion gives good reduction there. The good discriminant now has valuation zero, so \(12\mid e v(\Delta)\), and (6) implies \(12\mid e\). The action of this inertia quotient on the good special fiber, fixing its origin, is faithful: specialization identifies all prime-to-two Tate torsion with that of the good fiber, and an automorphism acting trivially there is trivial. In characteristic two the automorphism group at \(j=0\) is \(Q_8\rtimes C_3\simeq\mathrm{SL}_2(\mathbf F_3)\), the element of order three permuting the three nontrivial classes in \(Q_8/\{\pm1\}\). See Silverman, *The Arithmetic of Elliptic Curves*, Appendix A, §1 and III.10. Its abelianization is \(C_3\); it has no index-two subgroup. The subgroup with order divisible by 12 must therefore have order 24, and equals the full binary tetrahedral group.

Reduction from \(\mathrm{GL}_2(\mathbf Z_p)\) modulo \(p\) has pro-\(p\) kernel. Inertia retains order 24 on \(F[p]\); its projective image is \(A_4\). Indeed its center acts by \(-1\) and a scalar in its faithful representation is central. Even over \(\overline{\mathbf F}_p\) this representation is irreducible on inertia: a reducible two-dimensional representation of the order-24 group splits in characteristic \(p>3\) and would factor through the abelianization. In particular \(F[p]\) is absolutely irreducible.

For original \(p\), \(K\) is unramified at \(p\) and (4) has good reduction there. Ordinary reduction has inertia characters \(\chi_p,1\) with \(\chi_p\) surjective on inertia over the unramified local field. Its projective image has an element of order \(p-1\) (choose a primitive character value so its two eigenvalues are different). In the supersingular case the two fundamental characters have level two, with ratio of order \(p+1\); see Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, §§1.11–1.12, or Anni–Siksek, [arXiv:1408.1279](https://arxiv.org/abs/1408.1279), proof of Proposition 3.1. Dickson's classification now gives \(\mathrm{SL}_2(\mathbf F_p)\) in the image. The Borel is excluded by absolute irreducibility, both Cartan normalizers by their projectively dihedral structure and the subgroup \(A_4\), and the groups \(A_4,S_4,A_5\) by the element of order \(p-1\) or \(p+1\). Finally \(K\cap\mathbf Q(\zeta_p)=\mathbf Q\), since the sole quadratic subfield of \(\mathbf Q(\zeta_p)\) is ramified at \(p\) whereas all three quadratic subfields of \(K\) are unramified there. The determinant is the full cyclotomic character. This proves the stated surjectivity of the auxiliary representation. The original curve \(E\) is used through its exceptional product and geometric marking.

## 4. A fixed lowered level, and actual elliptic companions for large primes

The only quadratic subfields of \(K\) are generated by \(\sqrt2,\sqrt3,\sqrt6\). Box, [*Elliptic curves over totally real quartic fields not containing \(\sqrt5\) are modular*, Theorem 1.1](https://arxiv.org/abs/2103.13975), implies modularity of (4) for all indices. Apply Freitas–Siksek, [*The asymptotic Fermat's Last Theorem for five-sixths of real quadratic fields*, Theorem 7](https://arxiv.org/abs/1307.3162). Its hypotheses hold individually: \(p>37\) is unramified, the local ramification indices \(1<p-1\), and \([\mathbf Q(\zeta_p)^+:\mathbf Q]=(p-1)/2>4\). Absolute irreducibility was proved in §3; good reduction at every prime over \(p\) gives semistability and discriminant valuation zero there. The removed product is taken over the places of exact conductor exponent one with \(p\)-divisible minimal discriminant valuation, so §2 removes every odd multiplicative place. Only the dyadic prime \(\mathfrak P\) can remain. The general local conductor bound
\[
            v_{\mathfrak P}(\mathfrak N_F)\le
            2+3v_{\mathfrak P}(3)+6v_{\mathfrak P}(2)=26
\]
is Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, IV.10.4, as applied in Nowroozi–Siksek, [*Perfect powers in elliptic divisibility sequences*, §4](https://arxiv.org/abs/2312.08997). The resulting fixed set of newforms consists of weight-two newforms over \(K\) with trivial central character and levels \(\mathfrak P^b,\ 0\le b\le26\). The uniform conclusion is obtained with the same \(F\) for every \(p\mid P\); the form \(f\) and prime \(\lambda\mid p\) may depend on \(p\). Its residual projective image has \(A_4\) at \(\mathfrak P\); a CM form, whose residual representation is induced from a character of an index-two subgroup, cannot occur.

There is an effective threshold above which its coefficient field can be assumed rational. For each nonrational form choose an odd good place \(\mathfrak r\) with irrational Hecke eigenvalue; unramified Hecke eigenvalues outside any finite set generate the Hecke field by strong multiplicity one. Exclude the residue characteristic of \(\mathfrak r\), and the finitely many prime divisors of the absolute norms of
\(a_{\mathfrak r}(f)-m\) for the finite set of rational integers
\[
 |m|\le 2\sqrt{\mathrm N\mathfrak r}\quad\text{or}\quad
 m=\pm(1+\mathrm N\mathfrak r).
\]
These nonzero algebraic integers cover both the good and the unramified residual multiplicative trace possibilities for (4). They eliminate the form. The finite spaces and their Hecke eigenvalues are computable; the search for a witness for each irrational coefficient field terminates.

For a rational \(f\) that occurs, its characteristic-zero local representation has irreducible action on inertia at \(\mathfrak P\): an invariant line over a finite extension of \(\mathbf Q_p\) would reduce, after saturating a stable lattice, to an invariant line for the residual representation over \(\overline{\mathbf F}_p\). Local-global compatibility and the classification of representations of \(\mathrm{GL}_2\) over local fields imply its local automorphic component is supercuspidal. Both principal series and twists of Steinberg have reducible Weil–Deligne data on inertia; in the latter case the monodromy filtration also gives an invariant line for the associated \(p\)-adic inertia. Apply Freitas–Siksek, loc. cit., Theorem 8(b) (Blasius–Hida) with this finite discrete-series place. This theorem applies even though \([K:\mathbf Q]=4\). It produces an elliptic curve \(B_f/K\) with the same \(L\)-function and conductor as \(f\). Its residual representation is isomorphic to \(F[p]\) by equality of good traces, Chebotarev and absolute irreducibility. An elliptic curve with CM has potentially abelian global representation of index at most two, contradicting the full residual image here.

The large-\(p\) list may be restricted further to actual curves with a \(K\)-rational point of order two. If \(B_f[2]\) has no nonzero fixed point, its action on the three nonzero points contains a three-cycle. Choose an odd good place \(\mathfrak r\) giving such Frobenius by Chebotarev. The trace of \(B_f\) there is odd. If \(F\) is good there its trace is even by its \(K\)-rational point of order two; if multiplicative its unramified residual trace is \(\pm(\mathrm N\mathfrak r+1)\), also even. Apply the same finite nonzero differences argument. This exclusion is effective, for instance by effective calculation of the fixed eigenvalues and the finite search for an odd eigenvalue. No assertion of equality of characteristic-zero representations of \(F\) and the fixed curves is made.

## 5. Four local congruences over the same rational pole

For any genuine original pole \(q\), choose \(\mathfrak q\mid q\) at which \(R\) reduces to \(C\). The residue field at each of its four conjugates is \(\mathbf F_q\); their labels can be fixed by recording which cusp the rational \(R\) meets in the corresponding reduction. At the first two places the reduction of \(X\) is \(O,T_e\), respectively. The multiplicative residual trace formula, together with \(q\ne p\), gives at both places
\[
                a_\mathfrak v(f)^2\equiv(q+1)^2\pmod\lambda .    \tag{7}
\]
In particular \(q+1\equiv0\pmod P\) at the poles inert in \(\mathbf Q(\sqrt{-3})\), and \(q+1\equiv2\pmod P\) at the split poles.

At the other two places the unprimed abscissa of \(X\) is respectively \(-6,6\), by §1. With the square root of two interpreted at that same place the corresponding \(t\)-values are
\[
 t_- =128-128\sqrt2,\qquad t_+=-256+128\sqrt2.
\]
These and \(t_\pm+64\) are units at every odd place (use \(t=64(x-e)/e\) with \(x=\pm6\) and \(e=-6(1+\sqrt2)^2\)). Over \(\mathbf Q(\sqrt2)\) fix the two elliptic curves
\[
 L_\pm:\quad v^2=w_1^3+(t_\pm+64)w_1^2+16(t_\pm+64)w_1 .
\]
They have good reduction at the indicated odd places. Reduction of (4) there is a quadratic twist of the indicated \(L_\pm\): for the model with \(t+64\) replacing \(A\) and \(16(t+64)\) replacing \(B_1\), the twist factor is \(d/z\), a unit, using (2). This argument also covers residues where the specialized \(j\)-invariant is \(0\) or \(1728\). Thus at the corresponding good places
\[
                     a_\mathfrak v(f)^2
                     \equiv a_\mathfrak v(L_\pm)^2\pmod\lambda . \tag{8}
\]
All four congruences (7)–(8) concern the *same* eigenform for the same original \(p\) and *each* genuine pole. With rational \(f\), group all sufficiently large original primes assigned to \(f\). Its squarefree product divides the four corresponding rational integer differences at each such pole. The entire \(P\), with its original exponents, still divides the geometric multiplicities in §2. A full level-lowering comparison modulo prime powers, or elimination of all the fixed non-CM companions, would require additional input.

## 6. Explicit automorphisms of the good characteristic-two fiber

Here is an elementary verification of the finite group used in §3. Over an algebraic closure of characteristic two the supersingular elliptic curve is isomorphic to
\[
                         y^2+y=x^3.
\]
An origin-preserving Weierstrass isomorphism of this equation to itself has the form
\[
 (x,y)\longmapsto
     \bigl(u^2x+s^2,\ y+u^2s x+t\bigr),\qquad
 u^3=1,\quad s^4=s,\quad t^2+t=s^6 .
 \tag{9}
\]
Indeed a general such isomorphism starts as
$x'=u^2x+r,\ y'=u^3y+u^2s x+t$. Comparing the coefficients of
$y,x^2,x,1$ in the equation gives respectively
$u^3=1$, $r=s^2$, $s=r^2$, and $t^2+t=r^3$. These are precisely (9).
There are $3\cdot4\cdot2=24$ choices. All are defined over $\mathbf F_4$.
The subgroup $u=1$ has order eight. Its element with $s=0,t=1$
is the central negation; each of its other six nonidentity elements
squares to this negation. Thus this subgroup is $Q_8$. Conjugation
by a nontrivial $u$ cycles its three noncentral pairs, proving
$Q_8\rtimes C_3\simeq\mathrm{SL}_2(\mathbf F_3)$.

The commutators with $C_3$ generate $Q_8$, so the abelianization is
$C_3$. An index-two subgroup would be normal and give a quotient
of order two, which is impossible. This justifies the order-24
conclusion from the divisibility by twelve without assuming
that every divisor of 24 occurs as a subgroup order.

## 7. Root verification, sources, and remaining comparison

The immutable source is commit `25aa57471fed76284e0df5e20500cf410c551dac`,
blob `3f706f370d19a190690ddacc5e61c48a6ad843df`.
Root and global independently read all 18,661 characters.
Root executed the three differences between $C$ and its conjugates
in exact reduced-rational arithmetic in
$\mathbf Q(\sqrt2,\sqrt3)$ and obtained precisely the three
displayed points in §1. The unit polynomial and
$\operatorname{Norm}_{K/\mathbf Q}(\alpha)=1$ were also checked.
The norms of $t_-,t_+,t_-+64,t_++64$ are respectively
$2^{28},2^{30},2^{24},2^{24}$, confirming that the four
specialization constants are units at every odd place.

For (9), root independently enumerated all 24 automorphisms as
permutations of the nine points of this curve over $\mathbf F_4$.
The permutations were distinct, preserved the equation, and their
commutator subgroup had order eight. This is a finite certificate
for the elementary calculation above, not a scan of original
exceptional primes.

Root directly checked [Box, Theorem 1.1](https://arxiv.org/pdf/2103.13975),
[Freitas–Siksek, Theorem 7 and Theorem 8(b)](https://arxiv.org/pdf/1307.3162),
and [Nowroozi–Siksek, Theorem 8 and §4](https://arxiv.org/pdf/2312.08997).
In particular, the finite discrete-series hypothesis of
Blasius–Hida includes a supercuspidal component; it is not restricted
to the special case that Freitas–Siksek use in their own subsequent
application. The inertia alternatives at an unramified original
prime and the finite nonrational-eigenvalue exclusion are also
stated and proved in
[Anni–Siksek, proof of Proposition 3.1 and §5](https://arxiv.org/pdf/1408.1279).
The full auxiliary image argument uses these local alternatives
and the independently computed dyadic group. It does not infer
surjectivity of the original curve from that of the auxiliary curve.

The bound 26 is the proven general conductor bound used in this
statement; no smaller exact conductor is assumed here. The
original multiplicities keep every factor $p^{h_p}$, but the
lowered modular comparison and the four congruences in §5 are
proved only modulo $p$. Each surviving non-CM companion remains a
real possibility requiring further elimination. No uniform
bound for all original exceptional primes has been proved by
the fixed-list reduction alone.
