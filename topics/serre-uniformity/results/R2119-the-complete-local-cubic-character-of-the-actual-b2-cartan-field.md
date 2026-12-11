# The complete local cubic character of the actual B2 Cartan field

**Proved.** Assume the actual B2 hypotheses and $v_3(p+1)=1$. Put
$$
 \begin{gathered}
 p+1=3m,\qquad M=\mathbf Q(\omega),\qquad
 d=J/1728=1-Y^2,\qquad Y=u/24,\\
 \kappa_2=\left[\frac{Y-1}{Y+1}\right],\qquad
 p^\star=
 \begin{cases}
 p&\text{if }p\equiv2\pmod9,\\
 p^2&\text{if }p\equiv5\pmod9 .
 \end{cases}
 \end{gathered}                                                   \tag{1}
$$
Let $\kappa_p$ be either oriented rational Kummer generator of the actual cubic quotient of the projective $p$-Cartan over $M$.

For every prime $q\nmid6p$ such that
$$
                      t_q=v_q(d)>0,\qquad 3\nmid t_q,
$$
define
$$
                s_q=v_q(\kappa_p)/t_q,\qquad
                \epsilon_q=v_q(\kappa_2)/t_q
                                      \quad\text{in }\mathbf F_3.
$$
Both numbers belong to $\{1,-1\}$. At every place $\lambda\mid q$ of $M$, the full local cube classes satisfy
$$
                    [\kappa_p]_\lambda=[d p^\star]_\lambda^{s_q},
              \qquad [\kappa_2]_\lambda=[2d]_\lambda^{\epsilon_q}.
                                                               \tag{2}
$$
In particular, the unordered pair of classes of
$$
                               \xi_\pm=d^2\kappa_p^{\pm1}
$$
at this place is
$$
                         \{[p^\star]_\lambda,\ [d/p^\star]_\lambda\}.
                                                               \tag{3}
$$
The first class is unramified and the second has nonzero valuation modulo three.

There is also a consequence for the simultaneous actual rational points. Assume $J$ is integral and $v_3(u)=0$, and use
[their primitive three-descent classes](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md)
$c_+,c_-$, with
$$
                     c_+c_-=\kappa_2^m\kappa_p^B .
$$
At a split $q$ as above, let $R$ index the ramified member of (3) and $U$ its complementary member. Then the same actual pair must satisfy
$$
                   [c_U]_\lambda
                          =\left[2^{-B s_q}
                                (p^\star)^{m\epsilon_q-Bs_q}\right]_\lambda.
                                                               \tag{4}
$$
This fixes a unit residue at every such split prime. The rational classes $c_+,c_-$ are shared across all those conditions.

The theorem determines the unit part of the actual local character, as well as its valuation. It does not prove that the conditions (4) are inconsistent for every original curve.

## 1. The reference CM character

Consider
$$
                           A_0:y^2=x^3+16.
$$
The substitution $x=4X$, $y=8Z+4$ identifies it with
$$
                              Z^2+Z=X^3,
$$
whose discriminant is $-27$. Orient complex multiplication by
$$
                           [\omega](x,y)=(\omega x,y).
$$
Over $M$, the $p$-torsion is a one-dimensional space over
$\mathcal O_M/(p)=\mathbf F_{p^2}$. Let $\lambda_0$ be its character, with this orientation, and let
$$
                         \chi_0=(\lambda_0^{\,1-p})^m.
                                                               \tag{5}
$$
It is the cubic quotient of the projective rotation character.

The Kummer class of (5) is represented by a rational number. Complex conjugation inverts the rotation character and acts on $\mu_3$ by inversion, so it fixes the corresponding class in $M^\times/M^{\times3}$. Taking the quadratic norm, followed by the inverse of multiplication by two in a group of exponent three, shows that an invariant class comes from $\mathbf Q^\times/\mathbf Q^{\times3}$.

At every finite prime away from $3,p$, $A_0$ has good reduction. Its $p$-torsion is unramified there. Consequently its rational Kummer representative has valuation zero modulo three at those primes.

We next determine what happens at three. The nonzero two-torsion abscissas satisfy $x^3=-16$, so their field over $M_3$ is $M_3(\sqrt[3]2)$. This is a nontrivial wild cubic unit class. In a potentially good model, the geometric wild inertia at residue characteristic three acts through a cyclic group of order at most three. Its action is nontrivial on $A_0[2]$, hence has order three.

The same order-three automorphism is faithful projectively on $A_0[p]$. Its CM eigenvalues are distinct because $p\equiv2\pmod3$. The cubic quotient in (5) retains this inertia since $3\nmid m$. Therefore the two cubic characters have the same nontrivial wild kernel. After possibly inverting one, their ratio is unramified, since tame inertia has no quotient of order three.

A nontrivial rational cube class cannot give an unramified cubic extension of $M_3$. Its rational pure-cubic polynomial would have an $S_3$ splitting field over $\mathbf Q_3$, with quadratic subfield $M_3$. The unramified cubic extension of $M_3$ is instead its compositum with the unramified cubic extension of $\mathbf Q_3$, which has group $C_6$. Hence the localized class of (5) is $[2]$ or $[2]^{-1}$. In particular its valuation at three is zero modulo three. This excludes an additional rational factor of three.

At $p$, $A_0$ has good supersingular reduction. Let $T=-x/y$ be its formal parameter, and take $\varpi$ with
$$
                                \varpi^{p^2-1}=p.
$$
Every nonzero $p$-torsion point has valuation $v_p(T)=1/(p^2-1)$. The map
$$
                       P\longmapsto\overline{T(P)/\varpi}
$$
is an injective $\mathbf F_p$-linear map into the residue field. This follows from the height-two formal multiplication law and its Newton polygon over the unramified base. The CM action $[\omega]$ multiplies $T$ by $\omega$. Thus the given orientation identifies the inertia character $\lambda_0$ with the fundamental character $\theta_2$.

It follows that
$$
                    \chi_0|_{I_p}
                       =\theta_2^{\,m(1-p)}
                       =\theta_2^{-(p^2-1)/3},
$$
the inverse of the Kummer character of $p$. A rational cube class with no nonzero valuation outside $p$, and valuation $-1$ modulo three at $p$, is precisely $[p]^{-1}$, since the rational units $\pm1$ are cubes. Therefore the complete global normalization is
$$
                                          [\chi_0]=[p]^{-1}.     \tag{6}
$$

## 2. Sextic twists preserve the full normalization

For
$$
                               A_B:y^2=x^3+B
$$
choose $w$ with $w^6=B/16$ and identify it with $A_0$ by division of the coordinates by $w^2,w^3$. For $\sigma\in G_M$, put $\eta=\sigma(w)/w$. Under this identification, the Galois action differs from that on $A_0$ by
$$
                                  (x,y)\longmapsto(\eta^2x,\eta^3y).
$$
This is the CM unit $[\eta^{-1}]$. Applying the exponent $m(1-p)$ to the linear character therefore changes (5) by
$$
                                   \eta^{m(p-1)}=(\eta^2)^{2m},
$$
because $p\equiv5\pmod6$. The character $\eta^2$ is the Kummer character of $B/16$. Thus the complete cubic projective character of $A_B$ is
$$
                               [p]^{-1}[B/16]^{2m}.             \tag{7}
$$

In $\mathbf F_3$ one has
$$
                                  -1/(2m)=m.
$$
The representative $p^\star$ in (1) is exactly $p^m$ modulo cubes. Hence (7) may be written
$$
                                  [(B/16)p^\star]^{2m}.         \tag{8}
$$

## 3. The actual non-CM curve has the same local torsion representation

Fix $q$ as in the theorem. Put
$$
                  c=\frac J{J-1728},\qquad B=-2c,\qquad
                  E_J:y^2=x^3-3cx-2c.
$$
This has $j$-invariant $J$ and differs from the original $E$ by at most a quadratic twist. That scalar twist has no effect on its projective representation.

Here $v_q(c)=t_q$. Adjoin $w_1$ with $w_1^6=B$ and divide the coordinates by $w_1^2,w_1^3$. The resulting equations of $E_J$ and $A_B$ are
$$
                    y^2=x^3-\frac{3c}{w_1^4}x+1,
                  \qquad y^2=x^3+1 .
$$
Since
$$
                                    v_q(3c/w_1^4)=t_q/3>0,
$$
both have good reduction and exactly the same special fibre. Their Galois descent actions on that fibre also agree. They acquire the same coordinate scaling from $\sigma(w_1)/w_1$, followed by the same residue-field Galois action.

Specialization is an isomorphism on every prime-to-$q$ torsion group for these good models. It follows that $E_J$ and $A_B$ have isomorphic prime-to-$q$ torsion representations on the full local decomposition group. In particular their projective mod-$p$ representations agree.

Because $3\nmid t_q$, the projective tame inertia contains a nontrivial element of order three. For $p\equiv2\pmod3$, the centralizer of a lift of this element is its unique nonsplit Cartan. Consequently the comparison identifies the actual and CM Cartans on $G_{M_\lambda}$ up to their normalizer. The latter acts on the rotation character by identity or inversion.

Finally
$$
                            B/16=-c/8=d/(8Y^2).
$$
Since $Y\equiv1$ or $-1\pmod q$, the factor $8Y^2$ is a cube in $\mathbf Q_q$, by Hensel's lemma and $q\ne3$. Formula (7) therefore gives
$$
                    [\kappa_p]_\lambda
                        =[p^{-1}d^{2m}]_\lambda^{h_q}
                        =[d p^\star]_\lambda^{2mh_q},
                           \qquad h_q\in\{1,-1\}.               \tag{9}
$$
The tame Kummer character is ramified, so $s_q\ne0$. Comparing valuations in (9) gives $s_q=2mh_q$, proving the first identity in (2).

If $Y\equiv1\pmod q$, then
$$
                             \kappa_2/d=-1/(Y+1)^2
$$
has local class $[2]$. If $Y\equiv-1\pmod q$, apply the same computation to the reciprocal. This proves the second identity in (2). Substitution into $\xi_\pm=d^2\kappa_p^{\pm1}$ proves (3).

## 4. The complementary unit residue for the same actual points

Use the extra hypotheses in the statement. Write $s=s_q$ and $\epsilon=\epsilon_q$. At the place in question, (2) and the actual product formula give
$$
                  c_Rc_U=(2d)^{m\epsilon}(d p^\star)^{Bs},
       \qquad \xi_R=d/p^\star,\quad\xi_U=p^\star
                                  \quad\text{in local cube classes}.
                                                               \tag{10}
$$
The actual diagonal cubic for $R$ supplies the necessary norm condition
$$
                                  (c_R,2\xi_R)_{3,\lambda}=1.
                                                               \tag{11}
$$
Its derivation from the same rational point was given in the primitive descent theorem.

Put $a=m\epsilon+Bs\in\mathbf F_3$. The class
$c_R/(2\xi_R)^a$ has valuation zero modulo three. At a split $q$, the tame cubic Hilbert pairing with an element of valuation $t_q\not\equiv0\pmod3$ detects precisely whether such a unit class is a cube. Its self-pairing is one, since the cubic Hilbert pairing is alternating. Thus (11) is equivalent to
$$
                                c_R/(2\xi_R)^a=1
                                              \quad\text{in local cube classes}.
$$
Using (10), its left side is
$$
                         2^{-Bs}(p^\star)^{m\epsilon-Bs}c_U^{-1}.
$$
This proves (4).

The coarse symbol $(\kappa_p,d p^\star)_{3,\lambda}$ is already trivial by (2). It does not imply (4), which concerns the complementary member of the same pair of actual rational descent classes. At an inert $q$, rational units are cubes locally and this residue condition has no content, consistent with the locally soluble branch of the primitive descent theorem.

All primes in (2)–(4) belong to the original curve's actual cubic defect. The theorem introduces no fixed-discriminant list. A global restriction that makes these simultaneous conditions impossible, or quantitatively incompatible with the original height, remains to be proved.

## Earlier inputs

* [Actual ternary Hecke blocks](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), for the actual cubic $p$-character and oriented binary class.
* [Exact rational thirds](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md), for the two rational points from the same orbit.
* [Primitive three-descent and the three-pair test](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md), for the exact product and its rational cubic norm conditions.
