# A common slope for the ramification orbit and the second quadratic CM lift

Assume $p>67$, $p\equiv2\bmod3$ and $p$ inert in $K=\mathbf Q(\Pi)$, $\Pi^2=-2$. Take a split Steinberg fundamental Eisenstein factor with the integral map and dyadic coefficient notation of [the first coefficient theorem](R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md). Keep $m$ for the slope on its canonical order-three annulus. We will also use the marking $e_\infty$ on the good special fiber defined by the nonsplit involution $\Pi_F$, the two-power Frobenius on $C:y^2+y=x^3$ over $\mathbf F_2$. Let $q$ be a period generator in a primitive torus coordinate. Write $n=\operatorname{ord}_2 q$ and
$$
                 [q]=n[-2]+a[-1]+b[5]\qquad\text{over } R/2.
$$
Choose a primitive nonsplit type $\Theta$ and put $g=\Theta(1+\Pi)+\Theta(1+\Pi)^{-1}$. The choice of a prime or its conjugate in the ray convention has no effect here.

**Theorem.** On the annulus at $e_\infty$ there is a rational coarse parameter $U$ in which $w_2 U=4/U$. Write $h$ for the slope and $A_\infty$ for the first regular coefficient in this parameter as specified below. Then
$$
      \boxed{\displaystyle
          m\equiv\delta h\bmod2,\qquad \delta^2=2-g,\qquad
          t=h/n\in R,\quad tb\equiv0,\quad A_\infty\equiv h+ta\bmod2.}  \tag{1}
$$
Here $\delta$ belongs to $\mathbf Q(\zeta_{p+1})^+$ and either choice of sign works.

More precisely, modulo two all fine slopes at Frobenius-fixed markings in the sense of [the total slope theorem](R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md) are multiples of $h$. If $h$ is a unit then the embedded system at the chosen type has just one split lift and no nonsplit lift. If the residual system is the exceptional induced system of [the sign comparison](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md), one has $A_\infty\equiv h\bmod2$.

## 1. The annulus and three CM values

Use the fine parameter $z$ of [the even slope argument](R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md), §1, with the three-line $H$ at $x=0$ on the good special fiber and its uniquely lifted label. Let $H'$ be the other three-line fixed by $\Pi_F$. The projective special automorphism group is $A_4$ on the four three-lines, and $\Pi_F$ acts there as a transposition. Its centralizer in $A_4$ has order two and exchanges $H,H'$ through its nonidentity member. This centralizer is exactly the stabilizer of $e_\infty$ for the present $p$. Indeed an automorphism commuting projectively with $\Pi_F$ on $p$-torsion conjugates it to $\pm\Pi_F$ there by determinants. The same equality then holds in the endomorphism ring. The difference has degree at most eight and kills the full $p$-torsion. In the reverse direction, degree-two purely inseparable maps differing by a special automorphism and acting identically on the four three-lines differ by a sign.

Use both three-line coordinates $u=-z^3$ and $u'=-(z')^3$ with the same binary line. Then
$$
                              U^3=uu' .
$$
There is a unique rational analytic choice of $U$ of the form $z^2$ times an integral unit reducing to one at every interior radius. In fact $z'/z$ has constant nonzero reduction by the change of good coordinates of the even slope argument. The two $u$-parameters are rational on this disc, since the special three-lines are individually Frobenius-fixed. Thus $uu'/z^6$ reduces to one and taking the cube root of this unit is unambiguous by Hensel. The nonidentity stabilizer exchanges $u,u'$ and preserves $U$. For the latter assertion the ratio is a constant cube root of unity and the stabilizer has order two.

The map of open annuli has degree two onto $0<v_2 U<2$. On each radius the leading term is a unit times $z^2$, so every interior value has exactly two inverse images counted with multiplicities by the Laurent Newton polygon. Equivalently on closed subannuli with endpoints in the value group the map is finite by division by the leading term, correcting for the strictly smaller terms by a convergent series. The two inverse images generically differ by the special stabilizer, which acts nontrivially since a generic deformation has no extra automorphism preserving the labels. Thus $U$ is a parameter on the quotient. Both three-lines are preserved on the special fiber by the binary isogeny and the two $u$-parameters transform by $u\mapsto -8/u$. Rationality now gives $w_2U=4/U$.

Take the canonical CM marking for discriminant $-8$, with the endomorphism reducing to $\Pi_F$, using the two eigenlines of that endomorphism on three-torsion. At its binary kernel the two parameters are $2\Pi,-2\Pi$ by §1 of the first coefficient theorem. Thus $U=2$ there. For the other two binary lines of this marked curve the two $U$ values are
$$
                              U_\pm=2\pm\sqrt2 .
$$
Indeed the two other roots for $u$ at the first three-line parameter are $3-\Pi\pm(2\sqrt2-i)$ with $\Pi=i\sqrt2$. Those for $u'$ are their conjugates negating $i$ and fixing $\sqrt2$, with matching signs because the binary lines of the model $y^2=x^3+4x^2+2x$ are defined over $\mathbf Q(\sqrt2)$. The products are $(2\pm\sqrt2)^3$. The coarse parameters at all three points are fixed by the corresponding local Galois group by the rational construction, and those local fields have no nontrivial cube root of unity.

In integral torus coordinates the lift of $B$ can be normalized at $U=2$ after passing to the completed coefficient component. Equivalently lift the difference from this point before projection. Its form is
$$
     W(U)=(U/2)^h F_\infty(U)/F_\infty(2),\qquad
     F_\infty(U)=1+\sum_{j\ge1}A_j U^j+\sum_{j\ge1}B_j(4/U)^j .
$$
This follows as in [the canonical lift](R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md). Write $A_\infty=A_1$. The series has integral coefficients and $F_\infty(U)F_\infty(4/U)$ is constant by the sign of $w_2$. Thus $F_\infty(-2)=F_\infty(2)$, since these odd units have equal squares and agree modulo four. In particular
$$
                              W(-2)=(-1)^h .                         \tag{2}
$$

## 2. The common ramification vector

We identify the other fixed point $U=-2$. Write $D_0=1+2\gamma$ where $\gamma$ scales $x$ by a primitive cube root, and $\tau=(1-\Pi_F)D_0/3$, the special automorphism of §3 of the even slope argument. The order-three marking $e$ is the involution $D_0$ on projective $p$-torsion. In the special identification where the CM endomorphism reduces to $\Pi_F$, use the reflection marking
$$
                             e_*=\Pi_F\tau=(2+\Pi_F)D_0/3 .
$$
It is conjugate to $\Pi_F$ by a special involution. On the four three-lines $\tau$ is the double transposition centralizing $\Pi_F$, so $\Pi_F\tau$ is the disjoint transposition. Another double transposition exchanges the two and the equality lifts projectively as in §1. Thus this marking on the CM curve, after that special identification change, gives a second binary fixed point on the $e_\infty$ annulus. It differs from the canonical rotation marking on the same CM curve since the latter curve has no extra projective automorphisms. Therefore its parameter is $-2$.

Every ramification difference from the rational rotation point maps on the completed quotient to two-torsion by the sign comparison, and the rational reference image vanishes by the split Steinberg rank bound. By (2) the point of marking $e_*$ gives the toric vector $h z$, where $z$ now denotes the primitive toric vector in the Tate module. The standard factor three in $B$ is immaterial on this torsion. All reflection markings are conjugate over $K$ by CM reciprocity. In particular if $h$ is zero modulo two then all these differences vanish, and all the indicated fine slopes are zero modulo two by §1 of the total slope theorem.

Suppose now that $h\not\equiv0\bmod2$. We must be in the exceptional residual system by the sign comparison. Use its normalized $p$-inertia basis with $z=e_1+e_2$. The two projections of the ramification module onto these lines are stable under $G_K$ and have the ray actions $\Theta,\Theta^{-1}$ modulo two, including the nilpotents, by §3 of that calculation. This statement persists on its image in the quotient by equivariance of the inertia projectors. In particular on $h e_1,h e_2$ the action is exactly by these characters. If $v(2)=1$, this forces the representation to be monomial modulo depth $1-v(h)$ since the other coset exchanges the lines by Frobenius at $p$. Its induction depth $s$ is therefore at least $1-v(h)$. In this basis the corresponding period generator has valuation $1$ modulo depth $s$ by [the period calculation](R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period.md).

For any projective torus element $l$ the marked point at $l e_*$ consequently has two coordinates $h\Theta(l),h\Theta(l)^{-1}$ in some order. The quotient by the toric line is their sum, up to a sign trivial modulo two. Applying the period valuation therefore gives the fine slope
$$
                    M(l e_*)\equiv h(\Theta(l)+\Theta(l)^{-1})
                                      \pmod2 .                       \tag{3}
$$
Indeed the multiplier from the period valuation can be dropped since $s+v(h)\ge1$. For the rotation marking the fine slope is $2h$ and the right side would be zero. Formula (3) also shows that a unit $h$ yields a unit fine slope, since the odd part of the primitive character has order divisible by three. The isolation assertion follows from the total slope theorem.

For the original marking take $l/\bar l=(2+\Pi)/\sqrt6$ in $\mathbf F_{p^2}^\times$. The required square root lies in $\mathbf F_p$ since $p\equiv5,23\bmod24$, and the right side has norm one. Then $l e=e_*$ by $D_0\Pi_F=-\Pi_F D_0$. Thus (3), inverted on the torus, gives $3m\equiv h(\Theta(l)+\Theta(l)^{-1})$. The class of $l^2$ is that of $2+\Pi=\Pi(1-\Pi)$, hence $\Theta(l)^2=-\Theta(1-\Pi)$. This proves the first relation of (1) with $\delta=\Theta(l)+\Theta(l)^{-1}$.

## 3. The second quadratic lift

The points at $U_\pm$ give conjugate images over $\mathbf Q(\sqrt2)$ with sum zero on the completed component since the remaining binary line is rational. Therefore
$$
                       N W(U_+)=q^{-t},\qquad t=h/n\in R,
$$
where the exponent follows by comparing valuations. The class of $q^t$ is a norm from $\mathbf Q_2(\sqrt2)$, so $tb=0$ modulo two. On comparing the $[-1]$ bits we get $ta=h+A_\infty$ modulo two. In fact the norm of $U_+/2$ is $1/2$ with $[-1]$ bit one. For the unit $F_\infty(U_+)=x+y\sqrt2$ we have $x$ odd and $y\equiv A_\infty\bmod2$, so the norm $x^2-2y^2$ has $[-1]$ bit $A_\infty$. This calculation is in individual integral coordinates before projection. At the exceptional residual system we may normalize $q$ by the inertia basis, giving $n\equiv_s1$, $a\equiv_s0$. If $h$ vanishes modulo two then $t$ does as well. Otherwise $v(t)+s\ge1$ by §2. Thus $ta$ vanishes in both cases.

Finally the rational Kummer class of the new $\sqrt2$ point, with torsion coefficients modulo two, has local period projection $t[2]$. This follows by taking a square root of the lift and observing that on the nontrivial quadratic coset inversion requires correction by exactly $t$ half-periods. In particular any rational Kummer class of the same twist with zero period projection is killed by $t$ on the two-torsion coefficients. Indeed the completed Mordell–Weil group of this twist is torsion-free at $\lambda$ by inertia at $p$ and has rank at most one over $R$ by [the split Steinberg bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md) over $\mathbf Q(\sqrt2)$, which has one dyadic place, unit rank one and class number one. The claim follows by applying the period functional to two multiples of a single generator and cross-multiplying. This gives an extra integral constraint on any other such quadratic lift, without presuming its primitivity.
