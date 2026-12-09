# The Gaussian coordinate at an actual ramified prime is a first-exit Artin value

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM, $p>37$ exceptional, with a fixed attained Cartan normalizer at $p^h$, $h\ge1$. Write $K$ for the rotation field, $F$ for the field cut out by the residual projective representation, $G=\operatorname{Gal}(F/\mathbf Q)$, and $W=\mathbf F_{p^2}\sigma$ for the off-diagonal space in the chosen Cartan marking. Its conjugation action factors through $G$. At any rational $r\equiv1\bmod4$, $r\ge5$, ramified in $K$, [R119](R119-ramified-prime-gaussian-frobenius-square-bound.md) gives the *actual* Gaussian Frobenius $\pi=a+b\iota$ with $\iota^2=-1$, $a,b$ nonzero integers, $r=a^2+b^2$. Its labeling comes from the same good base change and Frobenius, not a separate CM comparison.

At a chosen prime $\mathfrak r$ of $F$ above $r$ the decomposition group has order two and equals the inertia group, so the residue degree is one. If $\Phi_h$ denotes the off-diagonal first-exit homomorphism in the original normalization (half the divided twist difference), then
$$
 p^h\mid b,\qquad
 \boxed{\quad\Phi_h([\mathfrak r])=
           \frac{b/p^h}{a}\,\bar\iota\quad\text{in }W .\quad}             \tag{1}
$$
Here and below Artin reciprocity uses arithmetic Frobenius, and the right hand side is reduced modulo $p$. This permits $h$ below the maximum attained depth, when the value vanishes. If a ray-class convention uses geometric Frobenius its readouts all change sign together.

## 1. Why the degree-one Artin symbol gives the full digit

The actual $p$-adic tame inertia has order four. As in R119 choose a generator whose action is $\iota$, and an arithmetic Frobenius lift $g$ in the local kernel of the rotation character. They commute since $r=1\bmod4$. The image of $g$ in the residual Cartan commutes with the exterior $\bar\iota$, hence is scalar. This gives the decomposition and residue-degree assertions and places $g$ itself in $G_{F_{\mathfrak r}}$. The unramified quotient of this group sees $g$ as arithmetic Frobenius of $\mathfrak r$. Changing the lift inside these choices changes neither its projective Artin value nor (1): the remaining inertia has image at most $\{\pm1\}$ in $T_pE$. Changing the sign of $\iota$ changes that of $b$ as well. Moving the prime of $F$ conjugates both sides equivariantly.

Choose an unramified integral quadratic Cartan lift for the attained marking. Every matrix is the sum of its Cartan-linear and antilinear parts. The matrix $\iota$ is antilinear modulo $p^h$, with invertible reduction. The matrix of $g$ on this very Tate module is $a+b\iota$, by the specialization over the totally ramified quartic good extension in R119. Since $g$ must be linear modulo $p^h$, it follows that $p^h\mid b$. Also $p\nmid a$ since $r\ne p$. For a matrix $A+p^h B$ with $A$ of the correct parity and $B$ of opposite parity, the marked readout on $G_F$ is $\bar B\bar A^{-1}$, as proved in [the own-prime type-tangent theorem](R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit.md). Here $\bar A=aI$, $\bar B=(b/p^h)\bar\iota$. This proves (1), with no extension of the attained level assumed. In particular the criterion detects divisibility by $p^{h+1}$ in the *Gaussian coordinate* regardless of the behavior of the representation at other places.

## 2. A pointwise ray-class exclusion and compatibility between primes

Use the exponent-$p$ ray group $C_S^+$ of the cited theorem: include every shallow true pole in $S$, with exponent one at all primes over $S$ and exponent $1+\lfloor p e_w/(p-1)\rfloor$ at $w\mid p$. There is no modulus at $r$. The actual homomorphism factors through $e_W C_S^+$, and also through the smaller type quotient $C_S^{W,\tau}$ when using the original local type; at quadratic-good $p$ its strict version suffices. The wider ray group already gives the conclusions here. One may harmlessly include additional candidate poles except for the ramified primes at which an ordinary ideal symbol is being taken.

Factor the chosen $W$-quotient by the $G$-span of any verified zero classes of the *same* first-exit map. For example, at a good or quadratic-good prime $\ell$ inert in $K$ and unramified in $F$ outside the modulus, $2\sqrt\ell<p^h$ makes the good twist's Frobenius trace zero: the exterior coset at level $p^h$ has trace zero modulo $p^h$. Its square is $-\ell I$, and its projective residue degree is two, so the actual Artin value of every prime above $\ell$ vanishes. Scalar twists do not change the projective readout. The entire-ray generation theorem [for small inert primes](R2119-small-inert-prime-generators-for-the-entire-projective-ray-component.md) gives additional ways to compute these spans and the nonzero marked readouts. The size condition on the stated zero classes by itself is not a generation claim.

Denote the quotient after removing the verified zeros by $T$, with $v_r$ the image of $e_W[\mathfrak r]$. If $v_r=0$ then $p^{h+1}\mid b$. For the integral original $J$ with $p\equiv1\bmod4$, [R1927, (6)–(7)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) gives $2\mid b$ for this same Gaussian coordinate. Hence the deterministic inequality at this particular prime is
$$
                       r\ge4p^{2h+2}+1.                                \tag{2}
$$
For nonintegral $J$ the same inequality holds whenever R1927, (6), gives $b$ even. Without the parity information one has $r\ge p^{2h+2}+4$: if $b$ is odd then $a$ is nonzero even, and if $b$ is even the stronger bound already applies. For $h=1$, (2) gives $4p^4+1$ even when no second Cartan layer has been assumed.

The test does not require a zero individual class. For two actual ramified primes $r,s$ of the same type suppose $v_r=c\,u v_s$ in $T$ for $u\in G$, $c\in\mathbf F_p$. Then
$$
       \left(\frac{b_r/p^h}{a_r}\right)^2
                    =c^2\left(\frac{b_s/p^h}{a_s}\right)^2
                             \pmod p .                                  \tag{3}
$$
Indeed apply $\Phi_h$ and square the two resulting matrices, using $\bar\iota^2=-I$ and conjugation-equivariance. The squared quantities are determined by the rational primes: the Gaussian representation is unique up to signs and exchange of coordinates, and only $b$ can be divisible by $p$. This supplies an obstruction even if both individual classes and digits are nonzero. More generally if $T$ is a single $W$, fix any $G$-isomorphism $f:T\to W$. Since $\operatorname{End}_G(W)=\mathbf F_p$, there must be one common $z\in\mathbf F_p$ with
$$
          (b_r/(a_rp^h))^2=-z^2\operatorname{tr}(f(v_r)^2)/2
$$
for every indicated $r$. A known nonzero first-exit generator value determines the scalar $z$ from that generator. These are necessary equalities in one common marked ray quotient.

## 3. A finite test from the pair $(p,K)$ before an original curve is given

Suppose $p\equiv5\bmod12$, $p\equiv2,5\bmod9$ and $[J]_3=[2p^j]_3$ with $j=2,1$ respectively. The actual width-three determinant target has rank zero. Its [two-width height and finite divisibility theorem](R2119-two-physical-widths-and-the-height-at-a-specified-cubic-mordell-target.md) gives $\operatorname{den}(J)^{1/p}\mid M_B(p)$, where $M_B(p)$ is the nonzero explicit $p$-stripped real norm of the fixed Birch row defined by [the external-prime product theorem](R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md). Its norm does not change with the nonsquare marking or the nonzero frequency. All actual poles are different from $2,3,p$ and have orders divisible by $3p$, hence belong to
$$
        S_*(p)=\{q:\ q\ge2p-1,\ q\equiv\pm1\bmod p,\
                                     q^3\mid M_B(p)\}.
$$
In using a proposed $K$, remove from $S_*(p)$ the primes ramified in $K$: the actual rotation field is unramified at true poles. In the integral branch take $S=\varnothing$. These choices work for every covered curve, without guessing its poles.

Enumerate number fields $F/\mathbf Q$ with the following residual markings: $F/\mathbf Q$ is Galois dihedral of degree dividing $2(p+1)$, with its marked Cartan quotient $K$, and its group embeds in the projective nonsplit normalizer over $\mathbf F_p$ with nontrivial rotation subgroup of order greater than two as for the original residual image. Retain markings with ramification confined to $2,3,p$ and the prime divisors of $\operatorname{disc}K$. This enumeration contains the actual $F$. Indeed at a potentially good $\ell\ge5$ distinct from $p$ and unramified in $K$, the cube class gives $3\mid v_\ell J$. Thus $3\mid v_\ell\Delta_{\min}$, and the tame semistability defect $12/\gcd(12,v_\ell\Delta_{\min})$ has no factor three. The residual inertia is in the norm-one Cartan, where $4\nmid p+1$, so it has order at most two and is scalar. At a true pole the residual projective inertia is trivial by the original Tate condition. The excluded primes cause no difficulty for finite enumeration. For fixed degree $n$ the local different bound gives $v_\ell |\operatorname{disc}(F)|\le n(1+v_\ell n)$ for a Galois $F$: over its unramified part apply the Eisenstein derivative bound $e-1+e v_\ell(e)$ and $e\mid n$. Thus there is an effective discriminant ceiling and the possible fields and embeddings can be enumerated by the usual bounded-discriminant number-field enumeration. No run of this enumeration is required for the criterion.

For any selected ramified $r$ as above discard a candidate marking unless its decomposition group at $r$ is the order-two exterior inertia group with residue degree one. On each remaining marking form $T$ from the wide ray quotient with the indicated $S$, removing the spans of the primes above
$$
  \ell\ge5,\quad \ell\nmid 6p\,\operatorname{disc}K,\quad
  \ell\notin S,\quad \chi_K(\ell)=-1,\quad 2\sqrt\ell<p .
$$
For every possible original input these are zero classes: such a place cannot be a true pole by the chosen $S$, and the scalar-inertia argument just given makes a local quadratic twist good. The projective conjugation of $G$ defines the module $W$ and $e_W$ without requiring a linear lift of the marking. Hence this conservative version of $T$ uses only the proposed pair $(p,K)$ and the integral or unrestricted branch. If on **every** remaining marking $v_r=0$, the integral input is excluded whenever $r<4p^4+1$, and the unrestricted input is excluded whenever $r<p^4+4$. The relation test (3) can also be applied marking by marking if the given $K$ has several such ramified primes. This is a pointwise test at the isolated first layer; it can be automatic for some pairs, and neither universal vanishing of $v_r$ nor occurrence of an actual exceptional curve among the surviving pairs has been proved.

## 4. An ordinary class and an inhomogeneous evaluation at the coefficient prime

For integral $J$ in §3, one can separate the ramified-prime test into an ordinary ideal class and a single explicit local type functional. Let $Z$ be the set of known-zero primes of $F$ chosen in §3, including their $G$-conjugates. Let $B_r$ be the fractional ideal obtained by applying an integral group-ring lift of $e_W$ to $\mathfrak r$ (group-ring addition corresponds to ideal multiplication). Its class modulo $p$ and all exponent-$p$ readouts are independent of the lift.

First test whether the class of $B_r$ in $\mathrm{Cl}(F)/p$ belongs to the span of the ordinary classes of $Z$. If it does, choose integers $c_{\mathfrak l}$, a fractional ideal $\mathfrak a$ coprime to $p$, and $\alpha\in F^\times$ with
$$
       (\alpha)=B_r\prod_{\mathfrak l\in Z}\mathfrak l^{c_{\mathfrak l}}
                               \mathfrak a^p .                            \tag{4}
$$
The ordinary class relation gives this principalization; an ordinary ideal class can be represented away from the finitely many primes above $p$. In particular $\alpha$ is a unit there. Denote by $\mathcal V_Z$ the classes modulo $p$th powers of elements whose principal ideals have the same shape with $B_r$ omitted, allowing all integral exponents at the zero primes. They have valuations divisible by $p$ above $p$, so localization there gives well-defined unit classes in the quotient by local $p$th powers. This includes the ordinary virtual units and allows the additional genuine zero-prime classes. If the class test fails no element (4) is asserted.

The [local reference and virtual-unit theorem](R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md) constructs the nonzero $G$-equivariant functional
$$
      \ell_p:\bigoplus_{w\mid p}
         \mathcal O_{F_w}^{\times}/(\mathcal O_{F_w}^{\times})^p
                        \longrightarrow W
$$
up to one common nonzero scalar for a fixed compatible residual and type marking. The finitely many reference curves in that theorem suffice to read it. Its proof gives one scalar $z\in\mathbf F_p$ such that the actual local map on this whole unit space is $z\ell_p$. Since $J$ is integral, the global first exit is unramified away from $p$. Applying reciprocity to the principal idèle of $\alpha$ in (4) therefore gives
$$
          \frac{b/p}{a}\,\bar\iota=-z\,\ell_p(\operatorname{loc}_p\alpha)
                            \quad (h=1).                                \tag{5}
$$
The prime-to-$p$ terms from $\mathfrak a^p$ vanish modulo $p$, and those from $Z$ vanish by their actual zero readouts. The same identity with zero on the left holds for every $\beta\in\mathcal V_Z$. For a representative with valuations divisible by $p$ above $p$, first remove a local $p$th power to leave a unit; this operation has no effect on the equation. As a result, if $z\ne0$, the right side of (5) is independent of the choice in (4). This expands the homogeneous virtual-unit test by the known zero ideals and evaluates it on a specified inhomogeneous principal ideal.

In particular, if $r<4p^4+1$ on the original integral branch, the following alternative is necessary:
* the specified ordinary class of $B_r$ does not lie in the span of the $Z$ classes modulo $p$; or
* (4) exists, $\ell_p$ kills every $\operatorname{loc}_p\beta$ for $\beta\in\mathcal V_Z$, $\ell_p(\operatorname{loc}_p\alpha)\ne0$, and the original valuation is **exactly** $v_pJ=3+j$.

Indeed (1) and the evenness of $b$ make (5) nonzero. It follows that $z\ne0$, so the first exit does not split locally at $p$. The coefficient prime has defect $3$ or $6$, since its discriminant valuation is nonzero modulo three. The [finite Honda depth theorem](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md) and the marked splitting criterion in the virtual-unit theorem give $\lfloor v_pJ/3\rfloor=1$; the cube class fixes its residue $j$ modulo three. Conversely any $\beta$ with nonzero evaluation forces $z=0$, so that (4), when available, forces $r\ge4p^4+1$. The alternative tests the specified prime even if unrelated $p$-parts of the ordinary class group are present. When doing the §3 pre-curve enumeration, any use of the functional must allow every compatible local reference marking and type; the wide-ray test itself does not require them.