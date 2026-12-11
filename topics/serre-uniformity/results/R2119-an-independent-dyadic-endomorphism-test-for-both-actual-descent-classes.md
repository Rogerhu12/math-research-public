# An independent dyadic endomorphism test for both actual descent classes

Use the hypotheses, orientation, $L_j,T_H,P,\eta$ and notation of
[the ordered binary cover](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md).
In particular $J$ is integral, $3\parallel p+1$ and $p+1=3m$. Write $\epsilon_2=v_2U\in\{\pm1\}$ modulo three, and fix the reduction of $\omega$ in $\mathbf F_4$.

On the good reduction at two identify the source and each target geometrically with
$$
                            C:\ Z^2+Z=X^3 .
$$
Write $f_H:C\to C$ for each reduced degree $p$ isogeny and use the standard differential $\nu=dX$ on $C$. Let $D_H=f_H^*\nu/\nu$. On the target with its transported three-necklace let $\delta_H$ be the corresponding cube root of the discriminant relative to the standard differential. The precise normalization is given below. Define
$$
    w_H=\log_\omega(D_H\delta_H)\in\mathbf F_3,\qquad
    l_j=\sum_{H\in B_j} w_H .
$$
Here $\log_\omega(\omega^a)=a$ in the three-element multiplicative group of $\mathbf F_4$.

**Theorem.** The individual dyadic exponents are
$$
                   v_2c_i=-m\epsilon_2+
                      i\big(m\eta+\epsilon_2(l_2-l_0)\big).        \tag{1}
$$
In particular let $n_{i,q}$ be the explicit odd exponents of the ordered binary theorem, using the original data and no dyadic weight. Then
$$
  \left[-m\epsilon_2+i\big(m\eta+\epsilon_2(l_2-l_0)\big)\right][2]_3
               +\sum_{q\ne2,3} n_{i,q}[q]_3=0                   \tag{2}
$$
in the local unit line of $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$. This can be checked using rational unit residues modulo nine. The two equations have their sum fixed by the product relation. The difference tests the actual position of the oriented blocks among the dyadic kernels against the odd-prime data.

## 1. Interpretation on the special fiber

We may take good Weierstrass models over the maximal unramified local base, after twisting. Indeed in B2 the dyadic inertia on the original $p$-torsion is scalar and thus a sign by determinant. Twist away the sign over this base: potentially good inertia acts faithfully through its action on prime-to-two torsion, and reduction modulo $p$ is faithful on its finite image of order dividing $24$. Thus the twist is good by the good reduction criterion. It is supersingular as in [the actual sextic construction](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md), §4. Prime-to-two kernels lift uniquely, giving good models for all targets as well. Common twisting does not change the projective marks.

On an ordered frame lifting the target with its three-necklace put
$$
                 r_H=-x(R_H),\qquad \delta=c_4/(12r_H).
$$
Then $\delta^3=\Delta$ since $r_H^3=j_H/1728$. This frame function extends to an invertible function on the good locus with full level-three marks, including the special fiber: the fraction and its inverse are integral over the frame ring by the cube equation, and the ring is normal by smoothness and the étale level. In particular the reduction depends only on the special marked target and differential. The discriminant in the displayed model of $C$ reduces to one, so $\delta_H^3=1$. Changing the initial necklace cyclically multiplies all these values by a common cube root of unity since the transported rotation has the same sign for every $H$. Thus $l_2-l_0$ is unchanged.

All the endomorphisms of $C$ are defined over $\mathbf F_4$, since the square of its two-power Frobenius is $[-2]$ ($\#C(\mathbf F_2)=3$), which commutes with every endomorphism. Consequently $D_H\in\mathbf F_4^\times$. A change of target differential by a factor $a$ from a target automorphism multiplies $D_H$ by $a$ and $\delta_H$ by $a^{-4}$, preserving the product. A change of source frame, matching the same lines and marks, only introduces a common factor. Thus the test uses the degree $p$ endomorphisms on one fixed curve and their action on three-torsion, together with the indicated partition.

## 2. The ordered binary coordinates at two

First suppose $\epsilon_2=1$. The source $R=(-\sqrt[3]d,Y)$ then has $v_2(Y-1)>1$. In detail $d$ is a dyadic cube, and a negative valuation of $Y$ or a nonunit integral $Y$ would give $v_2 U=0$. For odd $Y$, one of $v_2(Y\pm1)$ equals one and the other is $-1$ modulo three because their sum is $v_2d=0\bmod3$. The assertion follows.

Put $b^3=2$. Take integral models reducing to the indicated $C$ and parameter $s=-x/y$ of the Weierstrass model at the origin. The three nonzero binary points all have $s/b$ reducing to the three distinct cube roots of unity. Indeed $[2](bS)/(2b)$ is integral with reduction $S+S^4$ by supersingularity, the standard special coordinate and unramified coefficients. The linear coefficient is two before scaling, the terms in degrees two and three have even coefficients, and the coefficient of degree four reduces to one. Hensel gives the assertion. The isogeny transforms these three residues by $D_H$, using its linear term on formal parameters. Since $x=s^{-2}(1+O(s))$, we have, using the ordered binary abscissae,
$$
 A_H=\overline{b^2(x_2^H-x_1^H)}=D_H^{-2}A_{\rm src}\ne0 .
$$
The ordered Legendre parameter $\lambda_H$ therefore has the same primitive $\mathbf F_4$ residue as $\lambda$ on the source. Thus $h_H=h_0(\lambda_H)$ reduces to zero, as it does for the source by the cube formula and the sign choice. With $B(\lambda)=1-\lambda+\lambda^2$ we have $\overline{B(\lambda_H)/h_H}=1$ by the Möbius formula (the two roots differ by a unit reducing to one).

## 3. The deck translation

On $A:y^2=x^3+1$ use $x=b^2X$, $y=2Z+1$, giving the good model above. The following identities hold before reduction:
$$
    h(T)=\frac{Z(T)-\omega^2}{Z(T)-\omega},\qquad
    X(\pi T)=-\frac{\omega^2(X(T)^3+1)}{3X(T)^2}.
$$
Consequently $\bar Z(T_H)=\omega^2$, $\bar X(T_H)^3=1$ and $\bar R_H=P=(0,0)$ in good coordinates. Furthermore
$$
    \frac{X(R_H)}{h_H}=-\frac{\omega^2(Z(T_H)-\omega)^2}{3X(T_H)^2},
                  \qquad
    \bar X(T_H)=\omega\,\overline{X(R_H)/h_H}.
$$
On the other hand $c_4=16(x_2^H-x_1^H)^2 B(\lambda_H)$ by the binary-root formula with the model differential (complete the square first). Hence
$$
        X(R_H)=-b^4(x_2^H-x_1^H)^2 B(\lambda_H)/(3\delta),
    \qquad
        \bar X(T_H)=\frac{\omega A_{\rm src}^2}{D_H\delta_H}.
$$
Translation by $P$ sends $X$ to $-X/(Z+1)$ on these three lifts, so multiplies their reduced abscissae by $\omega^{-1}$. There is therefore one fixed lift $T_*$ of $P$ such that
$$
                      \bar T_H=T_*+w_H P,\qquad
                      \bar L_j=mT_*+l_jP .
$$
From (6) of the ordered binary theorem,
$\bar Q'_i=(-m+i(l_2-l_0))P$. For $\epsilon_2=-1$ negate the binary orientation first, inverting $h_0$ and negating all $R_H,T_H$. This leaves $\delta_H$ and the weights unchanged. Restoring the original sign multiplies the expression for $\bar Q'_i$ by $\epsilon_2$. Add $i m\eta P$ as in (8) there.

Finally the reduction coefficient on $P$ is $v_2c_i$ modulo three. For $Q_i\ne O$ one has
$$
          Z'=(Z_i-1)/2,\qquad
          Z'(Z'+1)=x(Q_i)^3/(4\xi_i^2)
$$
using the abscissa on the rational twist. The right side has valuation one modulo three since $v_2\xi_i=0\bmod3$. Reduction to $P,-P,O$ gives valuation of $Z'/(Z'+1)$ equal to $1,-1,0$ modulo three respectively. The origin itself gives zero by definition. This proves (1). Since the actual classes are cubes at three, (2) follows.
