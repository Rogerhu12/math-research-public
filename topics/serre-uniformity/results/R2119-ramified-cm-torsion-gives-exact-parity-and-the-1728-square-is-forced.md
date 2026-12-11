# Ramified CM torsion gives exact parity and the 1728 square is forced

**Proved.** Let $E/\mathbf Q$ have a sufficiently large exceptional prime $p$, actual Cartan field $K$, and invariant $J=A/B$ in lowest terms. Let $\mathcal O$ be an imaginary quadratic order of discriminant $\Delta$ with $p\mid\Delta$. Put $F=\mathbf Q(\sqrt\Delta)$ and $M=B^{h(\Delta)}H_\Delta(J)$. For every good prime $q\nmid6p\Delta$,
$$
           (\chi_F\chi_K)(q)=-1
                    \quad\Longrightarrow\quad v_q(M)\ \text{even}. \tag{1}
$$
No exclusion of primes dividing the discriminant of the class polynomial is required. The same holds with any quadratic twist of $E$ in the good-prime condition.

If $p$ splits in $F$ (so its divisibility in $\Delta$ is in the conductor), then $p\nmid M$. For any order discriminant $D$ prime to $p$, with units $\{\pm1\}$ and $(D/p)=1$, one also has the exact assertion
$$
                              H_{Dp^2}(1728)\in\mathbf Z^2
                                                      \setminus\{0\}. \tag{2}
$$
This last identity removes a potential unit-square obstruction at the ramified primes of $K$ when using (1) with $\Delta=Dp^2$.

## 1. A stable line on ramified CM torsion

A complex CM elliptic curve with endomorphism ring exactly $\mathcal O$ has lattice a proper invertible ideal of $\mathcal O$. Its $p$-torsion is therefore free of rank one over $\mathcal O/p\mathcal O$, after a local identification of that ideal with $\mathcal O$ at $p$. Since $p\mid\Delta$ and $p$ is odd, this algebra is the dual-number algebra. For a generator $\theta$ the endomorphism
$$
                      u=\theta-\tfrac12\operatorname{Tr}(\theta)
                                                    \quad\bmod p
$$
is a nonzero rank-one nilpotent, so $\ker u$ is one line. At a good reduction away from $p$ the torsion and its endomorphism action specialize faithfully. Any Frobenius normalizing the CM order preserves this line, including when its action is conjugation on the order.

Fix $q\nmid6p\Delta$. The ring class field is unramified at $q$. If $q$ is inert in $F$, Frobenius acts on its singular moduli as a reflection in the generalized dihedral group. Its nonfixed roots come in pairs, with equal valuations of $J-j_0$. Hence an odd $v_q(M)$ requires a fixed root of positive valuation. Such a root is in $\mathbf Q_q$ by unramifiedness, even if several roots have the same residue. Its reduction is supersingular. A model with this CM invariant has potentially good reduction, and the Frobenius descent on the special fibre normalizes the CM order. It therefore preserves the nilpotent line.

The resulting special curve over $\mathbf F_q$ has trace zero. This is true for every supersingular elliptic curve over $\mathbf F_q$ when $q\ge5$, since its trace is divisible by $q$ and bounded by $2\sqrt q$. Thus its polynomial on $p$-torsion is $X^2+q$. Existence of the invariant line means $-q$ is a square modulo $p$. The actual good reduction of $E$ has the same invariant and the same trace-zero polynomial, including at invariants zero and $1728$. Its Frobenius also has two distinct eigenvalues in $\mathbf F_p$. A noncentral element of a nonsplit Cartan cannot have a rational eigenline, and a scalar cannot have these two distinct eigenvalues. Since it is in the original normalizer, it must be outside the Cartan. Therefore $\chi_K(q)=-1=\chi_F(q)$.

If $q$ splits in $F$, CM reduction is ordinary and preserves the exact order $\mathcal O$ at $q\nmid\Delta$. The latter follows from prime-to-$q$ torsion saturation, as in [the CM Frobenius dichotomy](R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial.md); the order is already maximal at $q$. Distinct singular moduli have distinct reductions here. One way to see this is canonical lifting of the ordinary curve: the two $q$-adic idempotents of the maximal order force the ordinary connected–étale extension to split, so an ordinary CM lift with this order is the canonical lift. Equivalently the CM ideal-class action specializes without a stabilizer beyond the Frobenius ideal class. This is the classical ordinary part of Deuring reduction and lifting.

Thus if $q\mid M$ a fixed CM root is present and its ordinary reduction is defined over $\mathbf F_q$. Its Frobenius commutes with the CM order, and in particular with the nonzero nilpotent $u$. The centralizer of $u$ in $\mathrm{GL}_2(\mathbf F_p)$ consists of $aI+bu$. A non-scalar such element has projective order $p$, impossible in the original normalizer, whose order is prime to $p$. There is no issue of quartic or sextic twists: an ordinary curve of invariant $1728$ or zero has maximal order of discriminant $-4$ or $-3$, which cannot be $\mathcal O$ with $p\mid\Delta$. The actual reduction differs from the chosen one at most by quadratic twisting, which changes Frobenius by a scalar. It is therefore scalar, giving $\chi_K(q)=1=\chi_F(q)$. This proves (1).

At the own prime $p$, the actual $J$ has supersingular reduction after good extension, by [the level-prime argument](R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md) (or §1 of [the outside-inertia proof](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md)). If $p$ splits in $F$, every CM curve in $H_\Delta$ has ordinary reduction at $p$, including for conductor divisible by $p$. This follows from the two slope-zero and slope-one factors of its rational CM $p$-divisible group. Thus none has the same invariant modulo $p$, while $B$ is a unit there. Hence $p\nmid M$.

## 2. The exact Hecke square

Let $\Phi_p(X,Y)\in\mathbf Z[X,Y]$ be the classical symmetric monic modular polynomial. For the CM curve of invariant $1728$, its order-four automorphism acts on the $p+1$ cyclic $p$-subgroups as an involution. Nonfixed subgroups occur in pairs giving isomorphic quotients. If $p$ splits in $\mathbf Q(i)$ there are two fixed subgroups, and both quotients again have invariant $1728$ since the Gaussian ring is principal. If $p$ is inert there are no fixed subgroups. Consequently
$$
                            \Phi_p(X,1728)=Q_p(X)^2
$$
for a monic $Q_p\in\mathbf Z[X]$. Indeed every geometric root has even multiplicity, the unique monic square root is rational, and its coefficients are integral since all roots are algebraic integers.

For $(D/p)=1$ and $\mathcal O_D^\times=\{\pm1\}$ the usual cyclic-ideal description of CM isogenies gives the polynomial identity
$$
       \prod_{H_D(j_0)=0}\Phi_p(j_0,X)
                              =H_D(X)^2\,H_{Dp^2}(X).               \tag{3}
$$
There are two horizontal isogenies from each CM class, permuting those classes by the two ideals above $p$. The other $p-1$ subgroups give the classes of conductor multiplied by $p$, each once in the total product. This also follows directly from the index-$p$ lattice classification; the absence of extra units gives precisely this multiplicity. Evaluating (3) at $1728$, the left side is
$$
                 \left(\prod_{H_D(j_0)=0}Q_p(j_0)\right)^2 ,
$$
a rational integer square. The value $H_D(1728)$ is nonzero by the units hypothesis. Hence $H_{Dp^2}(1728)$ is a rational square and an integer, proving (2).

## 3. Scope of the parity obstruction

For the real quadratic character $\chi_F\chi_K$, equation (1) says that all unramified primes at which it is negative occur to even exponent, away from the finite stated bad set. Both $F,K$ are imaginary, so this character is even. Its archimedean quadratic norm condition therefore cannot be violated by changing the sign of $M$. This is the point at which the classical negative class-polynomial value in N. Elkies, *The existence of infinitely many supersingular primes for every elliptic curve over $\mathbf Q$*, Invent. Math. 89 (1987), does not by itself provide a contradiction here.

Furthermore at an odd $q\mid\operatorname{disc}K$ with $q\nmid Dp$ one has $J\equiv1728\bmod q$ and $B$ a unit by the outside-inertia description. If additionally $q\nmid H_{Dp^2}(1728)$, then $M$ is a square unit modulo $q$: its degree is $h(D)(p-1)$, which is even, and (2) applies. Thus these ramified primes give the trivial local norm symbol as well. Possible remaining obstructions need to use the excluded finite places or additional arithmetic information. Neither a negative value of $M$ nor an omission of these ramified unit symbols proves one.
