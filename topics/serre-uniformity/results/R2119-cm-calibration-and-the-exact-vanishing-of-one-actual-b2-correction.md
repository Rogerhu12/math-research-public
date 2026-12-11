# CM calibration and the exact vanishing of one actual B2 correction

**Proved.** Let $p>37$, $p+1=3m$, $3\nmid m$. Use the two coefficients $G(p),D(p)$ of
[the individual correction formula](R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation.md).
They satisfy
$$
 \boxed{\begin{split}
      m(3,-6)&=G(p)(0,3)\qquad\text{on }y^2=x^3+9
                                            \text{ over }\mathbf F_p,\\
             D(p)&=-m G(p)^2\qquad\text{in }\mathbf F_3 .
 \end{split}}                                                     \tag{1}
$$
These identities apply to all such primes, irrespective of the existence of a non-CM exceptional point.

Consequently for every actual integral B2 original point with $v_3(u)=0$, in the orientations $y_0=\overline{3Y}$ and $[\kappa_p]_3=[\kappa_2]_3^\eta$, the two rational corrections are
$$
                    s_\sigma=\frac{y_0G(p)-\sigma\eta mG(p)^2}{2},
                    \qquad \sigma=\pm1.                          \tag{2}
$$
At least one of the **unshifted** rational thirds has its third-division field completely split at three over the corresponding three-torsion field. Both do exactly when $G(p)=0$. Otherwise precisely the sign $\sigma=y_0\eta mG(p)$ splits, and the other third has inertia of order three. Equivalently, a nonzero third on the splitting side has $v_3(y(Q_\sigma)/\xi_\sigma)\le-5$.

The proof calibrates a characteristic-three calculation by a separate CM point. Only the local weights and the resulting coefficients pass to arbitrary original points. The global descent classes of the two CM twists need not be those of a non-CM point.

## 1. An unconditional marked point for the calculation

Let $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$. The curve $y^2=x^3-2$ is a quadratic twist of $y^2=x^3+16$. Its rational cyclic kernel with nonzero points $(2,\pm\sqrt6)$ gives by the quotient formula
$$
               E^*:y^2=x^3-120x-506,\qquad J=-12288000.
$$
This has CM by the order of discriminant $-27$. Indeed the kernel is not stable under $[\omega]$ and has degree three, so the endomorphism order of the quotient has conductor three in $M$. Choose
$$
       Y=253/3,\qquad d=J/1728=1-Y^2=-40^3/9,\qquad
       \kappa_2=(Y-1)/(Y+1)=125/128 .
$$
Thus $[d]=[3]$, $[\kappa_2]=-[2]$ in additive cube classes. Also $v_3(J)=1$ and $y_0=1$.

We verify the hypotheses needed for the marked block construction, including the features that can change at CM points.

* The projective $p$-module is that of $y^2=x^3+16$, since the twist is scalar and the isogeny has degree prime to $p$. Over $M$ its image belongs to the nonsplit Cartan by complex multiplication. At the inert good supersingular prime $p$, inertia gives all projective rotations by the height-two fundamental character. Complex conjugation acts by inversion. The projective field $L/M$ is therefore cyclic of degree $p+1$, with oriented cubic quotient $\kappa_p=[p]^{-1}$ by Section 1 of
[the full local cubic character calculation](R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md).
In particular $[\kappa_p]_3=[\kappa_2]_3^m$. We take $\eta=m$ in $\mathbf F_3$.
* The extension $T=M(\sqrt[3]d)$ and the binary cubic $M(\sqrt[3]{\kappa_2})$ are independent of the cubic quotient of $L/M$, by the independent valuations of $3,2,p$. As $3\parallel p+1$, the compositum $TL$ has precisely the two independent cubic directions $[3],[p]$. At two $d$ is a cube, and $L$ is unramified with Frobenius of projective order two by good reduction of the reference curve $y^2=x^3+16$ and trace zero. Every dyadic completion of $TL$ is $\mathbf Q_2(\omega)$.
* None of the characteristic-zero $p$-neighbors has $j=0,1728$. The CM field excludes $1728$. An isogeny of degree prime to three identifies the three-adic endomorphism orders by conjugation, excluding the maximal order at $j=0$. The actual signed binary and three-necklace functions can therefore be evaluated. At three the binary cubic is wildly ramified, as $[2]_3$ is a nontrivial unit class. Its projective order-three action determines the same Cartan on the supersingular Legendre fibre as in
[the fixed quaternion theta theorem](R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections.md).

## 2. The rational thirds for this point

We give the descent details that permit use of the preceding formulas even though $E^*$ has a rational three-isogeny. With $R=(-\sqrt[3]d,Y)$ on $A:y^2=x^3+1$, let $R_H$ be its transported points and $S_j$ their sums over the three orbits of the order-$m$ group. Take the orbit of a real $p$-line for $S_0$.

The sum of all the $R_H$ is zero by the commutator curve correspondence of
[the sextic trace construction](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md), Section 2. That identity is on the modular curve: the induced map on its Jacobian is zero at an inert prime and the constant is fixed by the cusp. The action cycling $\sqrt[3]d$ acts by the inverse necklace rotation on each target because $p=-1\bmod3$. Binary transport gives the $(1-\omega)$-Kummer class $\kappa_2^{2m}$ for every $S_j$ over $TL$, exactly as in
[the ternary block construction](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), Section 2. It is nonzero by the independence above. Also $v_3(J)=1$ puts every $R_H$ in the formal group at three by the Legendre Hasse comparison. That formal group has no nonzero torsion by the division polynomial $3x(x^3+4)$.

The square-root identities on the full three-marking cover in Section 2 of
[the exact thirds theorem](R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces.md)
identify the three two-descent entries of all the neighbors, with the same permutation of labels for every $H$. This uses identities of functions on the cover and equivariance of the marked isogeny. In particular they remain true upon restricting the Galois action to a subgroup fixing a three-line. Full $S_4$ image was used for a different nonvanishing argument in the sextic trace construction and is unnecessary here. Since $m$ is even, every $S_j$ is twice a point over $TL$.

For clarity, the Fourier combinations $W_\pm=S_0+[\omega^{\pm1}]S_1+[\omega^{\mp1}]S_2$ descend by the rotation and conjugation rules to $E_{\xi_\pm}:y^2=x^3+\xi_\pm^2$ with $\xi_\pm=d^2\kappa_p^{\pm1}$. Their divisibility by two descends because the cyclic cubic group of $T/M$ acts without invariants on the twist's two-torsion. Their divisibility by three over $TL$ follows by factoring out $1-\omega$ or its conjugate and using the equal block Kummer classes, as in (13)–(14) of the exact thirds theorem. The dyadic completion excludes any further three-torsion beyond the rational cyclic subgroup. The abelianization of $\operatorname{Gal}(TL/\mathbf Q)$ has exponent two, so division by three descends rationally. The normalization by the unique rational three-torsion shift with formal reduction and the equality
$$
                  S_0=Q_++Q_-,\qquad 3Q_\sigma=W_\sigma          \tag{3}
$$
now follow from Section 4 of that theorem, using torsion-freeness in the formal group. All equalities on $A$ use the simultaneous embeddings of the two twists.

As $[d]=[3]$ we can scale the twists to $\xi_\sigma=9p^{-\sigma}$. By
[the reciprocity law for the two twists](R2119-a-reciprocity-law-for-the-formal-thirds-on-the-two-variable-cubic-twists-of-nine.md)
we have, with $\alpha(0,3)=m(-2,1)$ on $E_3(\mathbf F_p)$,
$$
                   c_\sigma=x_\sigma([2]-m[p]),\qquad
             s_\sigma=x_\sigma(-1+\sigma m+m\alpha).              \tag{4}
$$
The class of (3) over $TL$ gives $c_++c_-=m[\kappa_2]$ in that field in additive notation. The only rational directions killed there are $[3],[p]$. Comparing the exponent at two therefore gives
$$
                              x_++x_-=-m.                        \tag{5}
$$

## 3. Specializing the actual block at the inert prime

Choose the place over $p$ so that the real cube root of $3$ reduces to the cube root in $\mathbf F_p$, which is possible since the cube map there is bijective. Use the corresponding cube root of $d$. The reduction of $E^*$ is good supersingular, by the given prime-to-$p$ isogeny. Over a common extension all cyclic kernels extend by closure. Their special fibres are all the same subgroup of rank $p$, namely the kernel of relative Frobenius: the supersingular elliptic curve has a unique subgroup of this rank over the algebraic closure. Hence every special quotient is its Frobenius twist, with the prime-to-$p$ markings transported in exactly the same way for every $H$.

In the signed binary formula the parameter specializes to $\lambda^p$ and $\theta^p=-\theta$, whereas $Y$ reduces to $\mathbf F_p$. Thus $Y_H$ reduces to $-Y$ for all $H$. The cube-root coordinate reduces to the same cube root of $d$ for all $H$ up to one common power of $\omega$, since the transported level-three marking is the same. These facts also follow by evaluating the regular marked coordinates on the good prime-to-six reduction of the commutator curve. Consequently
$$
                 \overline{S_0}=-[\omega^j]m\overline R
                                        =-m\overline R .
$$
Indeed $m\overline R$ belongs to the rational three-torsion generated by $P=(0,1)$ on $A$, which $[\omega]$ fixes. Under the scaling $E_3\to A$, the source $R$ corresponds to $(40,253)=-2(-2,1)$ on $E_3$. This gives
$$
                             \overline{S_0}=-\alpha P .          \tag{6}
$$

For each rational $Q_\sigma$ the residue on $A$ is $\varepsilon_\sigma P$ with $\varepsilon_\sigma\in\mathbf F_3$. A pole of its normalized ordinate gives the origin and $v_p(c_\sigma)=0\bmod3$. Otherwise $Z_\sigma^2-1=\xi_\sigma(x(Q_\sigma)/\xi_\sigma)^3$ has strictly positive valuation since $3\nmid v_p(\xi_\sigma)$, and $Z_\sigma$ reduces to $1$ or $-1$. The ordinate determines the sign of the surviving factor in the ratio defining $c_\sigma$. Hence
$$
          v_p(c_\sigma)=\varepsilon_\sigma v_p(\xi_\sigma)
                          \pmod3,\qquad
          \varepsilon_\sigma=\sigma m x_\sigma .
$$
The origin obeys the same formula. Equations (3), (5) and (6) give
$$
                    m(x_+-x_-)=-\alpha,\qquad
                         x_\sigma=m(1+\sigma\alpha).             \tag{7}
$$

## 4. Transport back to every original point

Substituting (7) into (4) and using $m^2=1$ in $\mathbf F_3$ gives
$$
           s_++s_-=m+\alpha,\qquad s_+-s_-=-(m+\alpha)^2.
$$
The local proofs of both coefficient formulas use exactly the verified block structure, the signed marking, the formal thirds and the order-three wild action at three. They apply to $E^*$ with $y_0=1$ and $\eta=m$. Thus $G=m+\alpha$ and $mD=-G^2$. Finally $(-2,1)+(0,3)=(3,-6)$ on $E_3$, proving (1).

The coefficients in (1) are independent of the original point. Applying the individual correction theorem to an arbitrary actual integral B2 point with the stated hypotheses proves (2). The complete splitting and exact inertia assertions follow from
[the unramified correction theorem](R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer.md).
In particular no assumption of vanishing of a Fourier component or of a class group has entered the proof.

## 5. Distribution and a limitation of congruence restrictions

In each fixed reduced arithmetic progression compatible with $p\equiv2$ or $5\bmod9$ (fix the joint residue modulo the least common multiple), the values $G=0,1,-1$ each have relative density $1/3$. To see this, let $R_0=(3,-6)$ on $E_3$ and
$$
        K_0=\mathbf Q(E_3[3])=M(\sqrt[3]6),\qquad
        K=K_0([3]^{-1}R_0).
$$
The quotient of the Kummer class by the line of $P_3$ is detected by $y(R_0)-3=-9$, nontrivial over $K_0$ by the independent valuations of $2,3$. The translation subgroup over $K_0$ therefore contains a vector off that line. Stability under the nontrivial unipotent element in $\operatorname{Gal}(K_0/M)$ forces the whole two-dimensional space. Thus the affine image is the full $E_3[3]\rtimes S_3$, of order $54$. Its abelianization is $C_2$: the unipotent coinvariants kill the line of $P_3$, and the involution kills the remaining sign quotient. The intersection with the maximal abelian extension of $\mathbf Q$ is therefore $M$.

For any inert prime away from ramification the linear Frobenius $g$ is a transposition and the affine coordinate $e$ satisfies $(1+g)e=-m\overline{R_0}$ by squared Frobenius. For fixed $g$ this is a surjection in $e$ onto the line of $P_3$, with equal fibre sizes. A compatible cyclotomic condition leaves all translations available by the intersection assertion. The three values are conjugacy invariant since the line is fixed pointwise. Chebotarev gives the claimed densities. Thus no fixed residue progression forces just one of the two splitting patterns in this family of coefficients.

The theorem still permits global points on both varying twists of an actual non-CM original curve. The uniform exclusion is open.
