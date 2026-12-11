# Every genuine ternary Hecke block in B2 has infinite order

**Proved.** For every actual non-CM exceptional pair in the second aligned family B2, every genuine ternary Hecke block constructed in
[the ternary-block theorem](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md)
has infinite order. This holds for all the allowed primes, for integral and nonintegral $j$, and at every height.

More precisely, write
$$
 \begin{gathered}
 M=\mathbf Q(\omega),\quad \omega^2+\omega+1=0,\qquad
 J=1728-3u^2,\qquad Y=u/24,\\
 p+1=3^e m,\qquad 3\nmid m,\qquad T=M(\sqrt[3]J).
 \end{gathered}
$$
Let $L_p/M$ be the actual projective $p$-field, with cyclic group $C_{p+1}$, put $L_e=L_p^{C_m}$, and let
$$
                              S_j=\sum_{H\in B_j}R_H
$$
be the sums over the actual $C_m$-orbits of $p$-lines. At every place above three of $TL_e$, each $S_j$ is a nonzero point of the formal subgroup at the origin of the integral equation
$$
                               A_1:y^2=x^3+1.                   \tag{1}
$$
That formal subgroup has no nonzero torsion over any finite extension of $\mathbf Q_3$.

When $e=1$, at least one of the two rational Mordell eigentraces of the preceding theorem is therefore nonzero and has infinite order, with no height qualification. The earlier integral-small-height exception and the later possible torsion conditions in
[the local restriction theorem](R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md)
are completely removed.

This conclusion concerns the auxiliary points produced by the original curve. It leaves open the global exclusion of those original B2 curves.

## 1. The local comparison under a prime-to-three isogeny

Normalize all valuations by $v(3)=1$. Choose a common finite extension $F/\mathbf Q_3$ containing the relevant points, markings and isogenies, over which the original curve has good reduction. Every $p$-kernel $H$ extends to a finite étale subgroup of its good abelian scheme. The quotient is an abelian scheme with generic fibre $E_H=E/H$. The quotient isogeny is étale, since its degree $p$ is invertible at three.

Choose generating invariant differentials $\eta,\eta_H$ on good models, and write
$$
                          \phi_H^*\eta_H=D_H\eta,\qquad
                                      D_H\in\mathcal O_F^\times.
$$
Over $R=\mathcal O_F/3$, define the Hasse invariant by
$$
                           V^*\eta=h(E,\eta)\eta^{(3)},
$$
where $V:E^{(3)}\to E$ is Verschiebung. Its functoriality under $\phi_H$ gives
$$
                   h(E_H,\eta_H)D_H^3=D_Hh(E,\eta)
                                               \quad\text{in }R. \tag{2}
$$

For a good integral Weierstrass equation with its standard differential,
$$
                             h(E,\eta)=b_2/4\pmod3.               \tag{3}
$$
Indeed completing the square, which is allowed at three, gives a cubic with $x^2$ coefficient $b_2/4$. The Hasse coefficient in characteristic three is the $x^2$ coefficient of that cubic. This is a universal identity in the Weierstrass coefficients. It therefore holds over the possibly nonreduced ring $R$, as does the Verschiebung identity (2).

Thus valuations of the Hasse lift that are strictly less than one are preserved by these isogenies. No hypothesis of an unramified base field is needed.

The established B2 local profile gives exactly
$$
                                v_3u\in\{0,1\}.                  \tag{4}
$$
We treat the two cases separately.

## 2. The case v₃u = 0

Here $v_3J=1$. On a good equation the discriminant is a unit, so
$$
                                  v(c_4)=1/3.
$$
The identity $c_4=b_2^2-24b_4$ implies $v(b_2)=1/6$, since $b_4$ is integral and $v(24)=1$. Equations (2)–(3) give
$$
                  v(b_{2,H})=1/6,\qquad
                  v(c_{4,H})=1/3,\qquad v(j(E_H))=1
                                                       \quad\text{for every }H.
                                                                  \tag{5}
$$
The actual level-six points have
$$
                            x(R_H)=-t_H/12,\qquad t_H^3=j(E_H).
$$
It follows from (5) that
$$
                                   v(x(R_H))=-2/3<0.
$$
Each $R_H$ reduces to the origin on (1). This point is smooth on its integral model, even though the special fibre is additive. The reduction kernel is its formal subgroup, which is closed under addition. Every $S_j$ therefore belongs to this formal subgroup.

## 3. The precise Legendre depth when v₃u = 1

Now $Y$ is a rational three-adic unit and
$$
                                    v_3J\ge4.                    \tag{6}
$$
Use ordered binary markings to write Legendre equations
$$
                            E_\lambda:y^2=x(x-1)(x-\lambda)
$$
for the original curve and for its $p$-neighbors, after extending $F$ to absorb the required twists. Their discriminants are units. Their prime-to-three isogenies remain finite étale on these good models.

The parameters $\lambda$ and $1-\lambda$ are units. This also follows immediately from integrality of $j$ and the formula
$$
                 j=256(1-\lambda+\lambda^2)^3/
                                      \bigl(\lambda^2(1-\lambda)^2\bigr).
$$
The source reduction is supersingular, and every neighbor remains supersingular under a prime-to-three isogeny. In characteristic three,
$1-\lambda+\lambda^2=(\lambda+1)^2$. Thus every source and target parameter reduces to $-1$.

Put $s^2=-3$ and $z=\lambda+1$. The exact binary formula is
$$
  24sY=
    \pm\frac{8(\lambda+1)(\lambda-2)(2\lambda-1)}
                    {\lambda(1-\lambda)}
   =\pm\frac{8z(z-3)(2z-3)}{\lambda(1-\lambda)}.                   \tag{7}
$$
The sign allows either ordering convention. The same formula holds for
$Y_H=y(R_H)$ and $\lambda_H$.

The left side of (7) has valuation $3/2$. We already know $v(z)>0$. If $v(z)\ge1$, the numerator would have valuation at least three, which is impossible. For $0<v(z)<1$, all three numerator factors have valuation $v(z)$. Hence
$$
                                      v(z)=1/2.                  \tag{8}
$$
The Legendre Hasse lift is $b_2/4=-(1+\lambda)=-z$. Applying (2) gives
$$
                        z_H\equiv D_H^{-2}z\pmod3.
$$
In particular
$$
 v(z_H)=1/2,\qquad
        \overline{z_H/z}=\xi_H^{-2},\qquad \xi_H=\overline{D_H}.
                                                                  \tag{9}
$$
All denominators in (7) have the same nonzero reduction. Also $3/z$ and $3/z_H$ reduce to zero. Dividing the two instances of (7) and using (9) therefore yields
$$
                               \overline{Y_H/Y}=\pm\xi_H^{-6}.
                                                                  \tag{10}
$$

## 4. The differential of the reduced isogeny

The Legendre special fibres are literally the same curve, with the same standard differential,
$$
                              C:y^2=x^3-x
                                         \quad\text{over }\mathbf F_3.
$$
The reduced isogeny consequently gives an endomorphism
$f_H\in\operatorname{End}(C_{\overline{\mathbf F}_3})$ of degree $p$, whose differential multiplier is $\xi_H$.

We spell out the needed local endomorphism algebra. The curve has four points over $\mathbf F_3$, so its Frobenius $\pi$ satisfies $\pi^2=[-3]$. With $i^2=-1$ in $\mathbf F_9$, the automorphism
$$
                                \iota(x,y)=(-x,iy)
$$
satisfies $\iota^2=[-1]$ and $\pi\iota=-\iota\pi$. These endomorphisms embed the rational quaternion algebra $(-1,-3)$ into $\operatorname{End}^0(C)$. The latter has dimension at most four by the usual prime-to-three Tate-module injection for elliptic-curve endomorphisms. Thus they are equal.

At three the subfield $\mathbf Q_3(i)$ is the unramified quadratic extension. The reduced norm of $a+b\pi$ is
$$
                        N_{\mathbf Q_3(i)/\mathbf Q_3}(a)
                         +3N_{\mathbf Q_3(i)/\mathbf Q_3}(b).
$$
The valuations of the two nonzero summands have opposite parity. They cannot cancel. Every nonzero element has nonzero norm and is invertible. This proves directly that $\operatorname{End}^0(C)\otimes\mathbf Q_3$ is a division algebra.

The endomorphism $f_H$ satisfies
$$
                       f_H^2-\operatorname{Tr}(f_H)f_H+[p]=0.
$$
It is nonscalar, since the degree of an integral scalar endomorphism is a square. Its characteristic polynomial has degree two and generates a quadratic field in the endomorphism algebra. Applying differentials gives
$$
                     \xi_H^2-\overline{\operatorname{Tr}(f_H)}\xi_H
                                                    +\bar p=0.   \tag{11}
$$
Here $\bar p=-1$, because every B2 prime is inert in $M$.

If $\xi_H$ belonged to $\mathbf F_3$, it would be nonzero, and the other root in (11) would be $-\xi_H$, distinct from it. Hensel's lemma would split
$\mathbf Q[f_H]\otimes\mathbf Q_3$ as $\mathbf Q_3\times\mathbf Q_3$. Such an algebra cannot embed in the division algebra just proved. Thus (11) is irreducible over $\mathbf F_3$. Its roots are $\xi_H,\xi_H^3$ in $\mathbf F_9$, and
$$
                                   \xi_H^4=\bar p=-1.            \tag{12}
$$

Since the rational unit $Y$ has $\bar Y^2=1$, (10) and (12) give
$$
                         \overline{Y_H^2}=\xi_H^{-12}=-1.
$$
On (1) this forces
$$
                        \overline{x(R_H)}=1,\qquad
                        \overline{y(R_H)}\in\{i,-i\}.             \tag{13}
$$
In particular $v_3j(E_H)=3$ for every neighbor in this case.

## 5. The field of a fine block has residue field F₃

The previously established disjointness $T\cap L_p=M$ and the action of complex conjugation give
$$
          \operatorname{Gal}(TL_e/\mathbf Q)
                   =(C_3\times C_{3^e})\rtimes\langle c\rangle,
                                                                  \tag{14}
$$
where $c$ inverts the odd-order abelian group. Every $S_j$ is defined over $TL_e$.

At a place above three let $\mathcal D,\mathcal I$ be the decomposition and inertia groups of (14). Its quadratic subfield $M$ is ramified at three. Hence $\mathcal I$ contains a reflection $s$, an element outside the odd-order subgroup. Such an element has order two and acts on the odd subgroup by inversion.

The quotient $\mathcal D/\mathcal I$ is cyclic, in particular abelian. For every element $a$ of the odd subgroup lying in $\mathcal D$, the relation
$sas^{-1}=a^{-1}$ shows that its image in this quotient equals its inverse. Its odd order then makes that image trivial. Together with $s\in\mathcal I$, this proves
$$
                                \mathcal D=\mathcal I.
$$
Thus every completion of $TL_e$ above three has residue field exactly $\mathbf F_3$.

The smooth locus of the special fibre of (1) is the additive group of the cuspidal cubic
$$
                                  y^2=(x+1)^3.
$$
For example its additive parameter is $(x+1)/y$, with value zero at the origin. The two points $(1,i),(1,-i)$ and the origin form a subgroup of order three. By (13), the reduction of any $S_j$ lies in this subgroup.

It is also rational over the residue field $\mathbf F_3$. Neither $(1,i)$ nor $(1,-i)$ is $\mathbf F_3$-rational. Therefore $S_j$ reduces to the origin. This proves the formal-subgroup assertion also when $v_3u=1$.

## 6. This formal subgroup is torsion-free

For any finite extension of $\mathbf Q_3$, the formal subgroup at the origin of (1) has no torsion of order prime to three. Multiplication by such an order has invertible linear term and an integral formal inverse.

The three-division polynomial of (1) is
$$
                                  \psi_3(x)=3x(x^3+4).
$$
Every nonzero geometric three-torsion point has integral $x$-coordinate. Thus none lies in the formal subgroup, whose nonzero points have negative $x$-valuation. Any nonzero three-primary torsion point in that subgroup would give a nonzero three-torsion point there after multiplication by a power of three. This is impossible. Hence the formal subgroup is torsion-free, even after taking the union over all finite extensions.

The earlier exact Kummer calculation gives
$$
                      \delta_{1-\omega}(S_j)=\kappa^{2m}\ne0,
                   \qquad \kappa=[(Y-1)/(Y+1)]
\quad\text{over }TL_p.
$$
Therefore every $S_j$ is nonzero. Sections 2 and 5 place it in the torsion-free formal subgroup, proving the theorem. This proof also supplies an independent way to avoid every possible torsion order, beyond the earlier dyadic classification.

## 7. The rational eigentraces and the remaining task

When $e=1$, the two actual Fourier combinations are
$$
 \begin{split}
    W_+&=S_0+[\omega]S_1+[\omega^2]S_2,\\
    W_-&=S_0+[\omega^2]S_1+[\omega]S_2.
 \end{split}
$$
They satisfy $W_++W_-=3S_0$. At least one is nonzero, and every nonzero one is in the same three-adic formal subgroup and has infinite order. Their rational descent gives, as in the preceding theorem, a rational infinite-order point on at least one of
$$
                      y^2=x^3+\xi^2,\qquad
                      \xi=J^2\kappa_p\quad\text{or}\quad J^2/\kappa_p .
$$
Representatives of $\kappa_p$ differing by a rational cube give isomorphic displayed equations.

The old height thresholds are no longer needed for these assertions. The curve coefficients and the simultaneous descent constraints still depend on the same original exceptional pair. Their actual simultaneous realization remains the next global issue.

## Earlier results used

* [Genuine ternary Hecke blocks and rational Mordell points for the second aligned family](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), for the exact field of the blocks, nonzero Kummer class and rational eigentraces.
* [Dyadic depth and an explicit wild test for the common Eisenstein field](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md), for the exhaustive local alternatives (4) and the compositum in (14).
* [A nontorsion actual sextic trace and its simultaneous binary and ternary covers](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md), for the actual level-six coordinates and markings.
