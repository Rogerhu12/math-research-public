# Every positive dyadic valuation up to twelve forces contact with a specified rational CM section

Let $p>73$ and let $P$ be an actual non-CM rational point on $X=X_{\rm ns}^+(p)$. Write $J=j(P)$ and $v=v_2(J)>0$. Denote by $Q_{-D}$ the canonical rational CM section of discriminant $-D$ when its field is inert at $p$. Congruence of sections below is in the good model of $X$ at two.

**Theorem (proved).** If $0<v\le12$ or if $v>12$ with $3\nmid v$, the only possibilities are as follows. On each row $P$ agrees **modulo four on the marked curve** with the displayed section.

| $v$ | necessary condition | section | its invariant |
|---|---|---|---|
| $4$ | $p\equiv2\bmod3$ | $Q_{-12}$ | $54000$ |
| $8$, or $v>12$ with $3\nmid v$ | $p\equiv2\bmod3$ | $Q_{-3}$ | $0$ |
| $3$ | $p\equiv3\bmod4$ | $Q_{-16}$ | $287496$ |
| $6$ | $p\equiv3\bmod4$ | $Q_{-4}$ | $1728$ |
| $6$ | $(-2/p)=-1$ | $Q_{-8}$ | $8000$ |
| $9,12$ | $p\equiv3\bmod4$ | $Q_{-4}$ | $1728$ |

The alternatives at six need not be mutually exclusive as congruence conditions on $p$. The remaining positive valuations, multiples of three at least fifteen, all have a representative of the invariant with good reduction at two and projective Frobenius of order two. No automatic contact at these remaining valuations is claimed.

Combining this table with the dyadic contact theorems for [three](R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) and [one](R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field.md) modulo four gives restrictions directly on $J$. In particular for $p\equiv7\bmod8$, unless (1) of the strict dihedral class theorem holds, $J$ must equal the displayed invariant modulo $p$ on one of its applicable rows. For $p\equiv1\bmod4$ the same conclusion follows unless (1) of the ramified-two theorem holds. For $p\equiv3\bmod8$ use the primitive class bound of the strict theorem when a nonidentity conductor-two vertex is present. In this case the $-3$ and $-16$ rows themselves have such a vertex for sufficiently large $p$ when applicable. For $-3$ the inert Frobenius acts as conjugation on the CM two-torsion, since two is inert in the CM field. For $-16$ use the two-isogeny from a Gaussian model with full rational two-torsion: all three rational lines of its maximal-order vertex descend at $p\equiv3\bmod8$, and the two nonhorizontal lines in characteristic zero lead to the $-16$ invariant. These applications make no nonvanishing assumption on a Mordell--Weil regulator.

## 1. The three special markings

Over $\overline{\mathbf F}_2$ the special invariant is zero. Use the curve $E_*:y^2+y=x^3$ over $\mathbf F_2$ and write $\Pi$ for its Frobenius. Its trace is zero and $\Pi^2=[-2]$. The geometric automorphism group has order $24$; modulo signs it is $A_4$. More explicitly its action on $E_*[3]$ has determinant one and is faithful modulo signs in the projective group. Indeed an automorphism acting as a scalar acts as a sign, and its difference from the sign would be an endomorphism of degree at most four divisible by $[3]$. Thus the image is $\mathrm{PSL}_2(\mathbf F_3)=A_4$. Adjoining $\Pi$ gives $\mathrm{PGL}_2(\mathbf F_3)=S_4$, since $\Pi$ has nonsquare determinant. The same abstract group acts faithfully projectively at $p$. The same degree argument works for automorphisms, and no element of the coset $\Pi A_4$ can act as a scalar since its lift has degree two and integral trace $s$ with $s^2<8$, so $s^2-8$ is nonzero modulo $p$. The relation $\Pi u=u^{(2)}\Pi$ and the scalar square of $\Pi$ justify these simultaneous identifications.

A marking is a nonsplit torus up to its normalizer. Fix a representative with normalizer $N$ in $\mathrm{PGL}_2(\mathbf F_p)$, and let $G=A_4\cap N$ be its effective stabilizer. Rationality of the marked reduction means $S_4\cap N$ contains an odd permutation, since $\Pi$ induces the action of arithmetic Frobenius up to the special automorphisms. The following lists all possibilities with $G\ne1$.

* If $G$ contains an element of order three, it belongs to the torus. This requires $p\equiv2\bmod3$. Its two eigenlines determine the torus and $G$ is the normalizer of the resulting subgroup of order three in $A_4$, hence cyclic of order three. All such markings are conjugate under $A_4$.
* If the torus contains an involution from $A_4$, the normalizer is its projective centralizer. This gives $G=V_4$, and again a unique geometric marked point by conjugacy. It requires $p\equiv3\bmod4$, since the involution has square determinant class and has nonsplit eigenlines.
* Otherwise a nonidentity element of $G$ is an outer involution. An odd permutation in $N$ cannot be a four-cycle since its square would give the preceding case. Thus it is a transposition, and multiplying it by the outer involution gives another transposition. These commute and generate a Klein four group with the original involution. One of the transpositions is the unique involution of the torus, since the original involution is outside it. Its lift has determinant two, so nonsplitness requires $(-2/p)=-1$. The centralizer of this transposition in $A_4$ is cyclic of order two, and the transpositions form one orbit under $A_4$.

Here we used the elementary fact that the projective centralizer of a nonsplit involution is precisely the normalizer of its eigenline pair. The lift of such an involution has trace zero, so the nonsplit test is that minus its determinant is a nonsquare.

The points in the first case are represented by the reductions of $Q_{-3},Q_{-12}$, in the second case by $Q_{-4},Q_{-16}$, and in the third by $Q_{-8}$. To check this, take good reduction over an extension of the field at two. The CM scalars $\zeta_3,i,\sqrt{-2}$ respectively have projective orders three, two, two on the marked $p$-torsion and belong to the torus. For the orders of conductor two use $2\zeta_3$ and $2i$ instead. Every geometric endomorphism of the special curve of degree two or four is purely inseparable, hence an automorphism times $\Pi$ or $\Pi^2$ respectively, since the curve is supersingular. Thus the first two kinds of scalars are in $A_4$ projectively, the third in its odd coset. The claimed projective orders also follow from their characteristic polynomials modulo $p$. This proves the identifications. The CM invariants in the table are the usual class-number-one invariants.

## 2. A parameter at a special marked point

Put $W=W(\overline{\mathbf F}_2)$. The marked special curve before division by the automorphisms has deformation ring $W[[a]]$ with universal equation and invariant
$$
           y^2+a xy+y=x^3,\qquad
              J=\frac{a^3(a^3-24)^3}{a^3-27}.                     \tag{1}
$$
Indeed the discriminant is $a^3-27$ and $c_4=a(a^3-24)$. The Hasse invariant modulo two in this frame is $a$, so the family has nonzero Kodaira--Spencer parameter, and the elliptic deformation space is smooth of relative dimension one. The prime-to-two marking adds no deformation variable. This argument uses a fixed identification with the special curve; changing that identification gives the action of the special automorphisms. Signs act trivially.

The complete local ring of the coarse marked point over $W$ is $W[[a]]^G$. One may obtain this directly by imposing an auxiliary odd full basis level to rigidify, taking the finite quotient by changes of basis, and completing at the orbit. On the completed product over the orbit the invariants are precisely the invariants at a single branch by its stabilizer. Completion here commutes with the finite equalizer by flatness. In particular this description does not require a tame stabilizer. With $h=|G|$ a parameter is
$$
                           u=\prod_{g\in G}g(a).                    \tag{2}
$$
In fact each $g(a)$ has constant term in $2W$ and unit linear coefficient. Thus $u\bmod2$ has order $h$, and $W[[a]]$ is finite free of rank $h$ over $W[[u]]$ by Weierstrass preparation. The $G$ action on $W[[a]]$ is faithful: an element acting trivially would preserve the special identification over every deformation, giving an automorphism beyond signs on the generic curve. The invariant fraction field has degree $h$ below the full field. Normality of $W[[u]]$ now proves the assertion.

There is a useful descent detail for (2). When $h\ge2$, among the rational sections reducing to this point there is at most one residue class modulo four with $v_2(u)=1$. All those with $v_2(u)\ge2$ likewise agree modulo four. Indeed under descent Frobenius on the deformation parameter is coefficient Frobenius followed by a change of special identification in $A_4$, since the family (1) is defined over $\mathbf Z_2$. Thus the constant term of the new $u$ in the old parameter is in $2^h W$: evaluate the product (2) at $a=0$, after the change of identification. The linear coefficient is a unit since this is an isomorphism of parameter rings. For a rational section, $z=(u/2)\bmod2$ therefore satisfies $z^2=\lambda z$ for a fixed $\lambda\ne0$ in the residue field, taking either direction of descent. This leaves at most one nonzero value. Equality modulo four over $W$ is equality modulo four over $\mathbf Z_2$ by faithful flatness.

For $0<v<12$ equation (1) gives $v_2(a)=v/12<1$. Every $g(a)$ has that same valuation. On a rational section $v_2(u)$ is a positive integer, so
$$
                               hv/12\in\mathbf Z_{>0}.            \tag{3}
$$
As $h\in\{1,2,3,4\}$, the possibilities are precisely $h=3$ with $v=4,8$, $h=4$ with $v=3,6,9$, or $h=2$ with $v=6$. The reduced CM sections of §1 have valuations $4$ for $-12$, $3$ for $-16$, $6$ for $-4,-8$, and infinite for $-3$. For $-3$ one has $v_2(a)\ge1$ in every frame by (1), hence $v_2(u)\ge h$. Formula (3) and the preceding descent assertion prove the table below valuation twelve.

## 3. Valuation twelve and larger valuations

For $v=12$ all solutions of (1) have $v_2(a)=1$. Put $t=a^3=8b$. Modulo two the equation becomes
$$
                         b(b-1)^3=1 .
$$
Its four roots are the primitive fifth roots of unity in characteristic two, since the polynomial is $b^4+b^3+b^2+b+1$. They form a single Frobenius orbit. The four values of $t$ correspond to the four three-torsion lines: the point $(0,0)$ in (1) is a flex of order three, and the usual Tate normal form with such a point has $a_3\ne0$ and parameter $a_1^3/a_3=t$, unchanged by negating the point. Equivalently (1) is the degree-four map from the curve marking a three-line, by putting the chosen point at the origin with horizontal tangent and scaling $a_3$ to one. The four simple roots lift by Hensel, and their cube roots after division by eight lift over an unramified extension too. Thus the curve with this invariant has a representative with good reduction over an unramified extension. Arithmetic Frobenius up to special identification on its projective three-torsion is a four-cycle. In the simultaneous $S_4$ of §1 this same element preserves the actual marked torus over $\mathbf F_p$, by rationality of the source. To see this directly, identify the Frobenius conjugate of the good lift with the lift over an algebraic closure. The isomorphism on good models specializes to a special automorphism, and specialization of both prime-to-two levels commutes with that identification. The ambiguity of a sign acts trivially on both projective levels. A four-cycle in $N$ forces $G=V_4$. All factors of (2) have valuation at least one, so comparison with the $-4$ section proves this row.

Finally suppose $v>12$ and $3\nmid v$. The projective inertia at two contains an element of order three. Indeed the ramification index of a minimal field of good reduction over the maximal unramified base is divisible by three because the valuation of the invariant in a good model is three times that of $c_4$. The good reduction criterion on a prime-to-two Tate module identifies that inertia group with the finite automorphism action on the special curve, and passing to the projective $p$-action loses at most the signs by §1. It follows that $h=3$. Equation (1) implies $v_2(a)\ge1$ and hence $v_2(u)\ge3$, proving the $-3$ contact.

If $v>12$ and $3\mid v$, put $t=2^{v-9}b$, $b$ a unit. The equation $J=t(t-24)^3/(t-27)$ after division by $2^v$ has a simple unit solution modulo two since $v-9>3$; it lifts to $\mathbf Z_2$. Now $v-9$ is a multiple of three and every dyadic unit has a cube root in $\mathbf Z_2$. Thus $a^3=t$ has a solution in $2\mathbf Z_2$, giving a good model of the stated invariant, with reduction $E_*$. This proves the final assertion.
