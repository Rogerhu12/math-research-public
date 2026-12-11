# A fixed quadratic CM logarithm reads the first regular coefficient on the binary annulus

Take $p>67$, $p=2\bmod3$. Use $Y,\pi,\varphi,A_f,B$ and the annulus of [the inert binary test](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md). In particular $B(P)=\varphi([3P-\pi^*\pi(P)])$, $a_2=1$, and we take the $2$-new map with $w_2=-1$. Write $m$ for the slope and $A$ for the first positive Laurent coefficient at a coefficient place over two. Put
$$
                 F_0=\mathbf Q(\sqrt3),\qquad \eta=2+\sqrt3 .
$$

There is an explicit conjugate pair $R_+,R_-$ of CM points on $Y$ over $F_0$, above $j=54000$, with the same $p$-mark. For their difference put
$$
                       Q=B(R_+)-B(R_-).
$$
It is anti-invariant over $F_0$. In the split torus basis, using the unit lift of this difference specified below, we have
$$
          \boxed{\displaystyle
               \frac{\log Q}{2\sqrt3}\equiv m+2A\pmod{4R}.}        \tag{1}
$$
Here $R$ is the local coefficient ring. The left side is integral in this basis and the same congruence holds for $[\tau]\log U(2(1+T))$ at the center, with $T=\tau(1+T)^{1/3}$. In particular if $m+2A$ is nonzero modulo $4R$ then this **fixed quadratic** component is nontorsion on this quotient. When $m\in4R$, its logarithm divided by $4\sqrt3$ reduces to the first regular coefficient modulo $2R$.

Without a slope condition the divisor defining $Q$ has nonzero pairing with the order-$p$ binary cuspidal class. Consequently any actual binary standard divisor detected by the same class over an $S_3$ field shares a fundamental Eisenstein newform with this fixed quadratic point. On a shared quotient the $F_0$-rank over the coefficient field is exactly one. This last rank is over $F_0$, not over the variable cubic field.

## 1. The marked points

On the base with a three-line and a binary line the parameters satisfy
$$
 s=(u-2)^3/u,\qquad j=s(s-24)^3/(s-27),\qquad
 t=-16u^{-4}\frac{1+u}{1-8/u}.
$$
The binary involution is $u\mapsto-8/u$. Indeed $u$ generates the rational function field of $X_0(6)$: the map to the three-line has degree three, as does the displayed formula for $s$, and the binary choice is recovered from $u$ on the Tate form. The involution sends $t$ to $1/(16t)$ by [the binary pairing calculation](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md), §1. The triple and simple poles of $t$ at $0,8$ must go to the zeros of matching orders at $\infty,-1$, giving the stated transformation.

It respects the canonical $p$-marking on the annulus. On the good special fiber the binary isogeny is purely inseparable and transports the specified three-line to its Frobenius image. Its stabilizer of projective order three and the unique nonsplit-normalizer marking fixed by it are therefore transported together. The prime-to-two data lift uniquely in the marked deformation disc.

At $s=0$ the three binary lines are permuted transitively by the order-three automorphism preserving the marking, so the three points coincide on $Y$, at $u=2$. The point is rational: one can take $y^2=x^3+1$, its rational binary kernel and the marking from its geometric CM order, normalized by Galois. In particular $B(2)=0$ in the parameter notation. The binary involution gives the rational reverse edge at $u=-4$, $s=54$, $j=54000$. The other two binary lines at this same marked vertex correspond to
$$
        u_\pm=5\pm3\sqrt3,\quad u_+u_-=-2,\quad
        u_+/u_-=-\eta^3,\qquad
        t(R_\pm)=-104\pm60\sqrt3=-4\eta^{\mp3}.
$$
These follow by factoring $(u-2)^3-54u$ and substituting. Since the vertex on $X$ is rational and the three binary $t$ values are distinct, this also proves the claimed field and conjugacy. Here $v_2(u_\pm)=1/2$, so all the arguments lie inside the same open annulus.

## 2. Norms of the Laurent unit

Work first in an individual integral torus coordinate. Normalize the analytic lift by $U(2)=1$ and write
$$
  U(u)=(u/2)^m F(u)/F(2),\qquad
  F(u)=1+\sum_{i>0}a_i u^i+\sum_{i>0} b_i(8/u)^i,\quad A=a_1 .
$$
The coefficient bounds and the constant period lattice are those of the inert test. The product of the three $U$ over the roots for any $v_2 s>0$ is one. Indeed all the roots lie in the open annulus, and the product is an analytic symmetric function of $s$ with values in the period lattice by the zero sum of the three $B$'s. It is constant on the connected disc and equals one at $s=0$. Analyticity also follows by taking the norm on the finite degree-three cover, including at the triple root.

Moreover $B(u)+B(-8/u)$ is constant: on differences the old terms in $B$ are killed and $w_2$ acts by minus one on the quotient. Hence $U(u)U(-8/u)$ is constant as well, since the target of this product in the quotient is fixed. This implies
$$
                         F(u)F(-8/u)=C,\qquad C=1\bmod8 .
$$
The congruence follows by comparing Laurent constant terms: all nonconstant pairings giving degree zero have a factor eight. At $s=54$ the product of the three $u$ is eight. The two product identities give
$$
               N_{F_{0,2}/\mathbf Q_2} F(u_+)
                        =F(2)^3/F(-4)=F(2)^4/C=1\bmod8 .         \tag{2}
$$
Here $F(2)$ is an odd dyadic unit.

## 3. Two logarithmic digits

Use the coordinatewise unit $U(u_+)/U(u_-)$ representing $Q$; it has norm one and zero valuation. Its logarithm is anti-invariant and is the abelian logarithm of $Q$ in the torus basis. The contribution of the monomial divided by $2\sqrt3$ is $m\bmod4$, since
$$
           \log\eta/(2\sqrt3)=-1\bmod4,\qquad u_+/u_-=-\eta^3 .
$$
For the first identity use $-\eta^2=1-4\eta$ and the coefficient of $\sqrt3$ in the logarithm: the first term of $\log(1-4\eta)/4$ contributes $-1$, the second contributes $-8$ and the rest vanish modulo four.

Write $F(u_+)=x+y\sqrt3$ with $x,y\in\mathbf Z_2$. Then $y=A\bmod2$, since $u_+^2$ and $8/u_+$ are divisible by two in $\mathbf Z_2[\sqrt3]$. If $y$ is even then $x$ is odd and (2) implies $4\mid y$. If $y$ is odd then $x$ is even and (2) gives $x=2\bmod4$. In the first case
$$
           \frac{\log((x+y\sqrt3)/(x-y\sqrt3))}{2\sqrt3}
                           =0\bmod4 .
$$
In the second case remove the minus sign and use the ratio $(1+h)/(1-h)$ with $h=x/(y\sqrt3)$. The odd-power logarithm series gives the normalized value $x/(3y)=2\bmod4$, since all terms from $h^3$ on vanish after normalization modulo four. The same series with $h=y\sqrt3/x$ justifies the first case. This proves (1) before the linear projection of the integral vectors, and hence after projection. The assertion at the center follows by logarithmic differentiation at $u=2$, since $dT/d\tau=1$ there, the first positive term contributes $2A\bmod4$, and every negative term contains $8/u=4$ there.

## 4. The shared factor

The class giving $Q$ is $3[R_+-R_-]$. Its evaluation by the function $t$ is $\eta^{-18}$. The unit $\eta$ is fundamental in $\mathbf Q(\sqrt3)$: norm minus one is impossible modulo three, and for norm one the smallest real unit greater than one is $2+\sqrt3$ by the Pell equation. Thus the evaluation is not a $p$-th power for $p>67$.

The quadratic anti-character has no Eisenstein primary torsion on any Hecke quotient. In fact the whole Jacobian has good reduction at three and so does every quotient; $p$-primary torsion is unramified there while $\mathbf Q(\sqrt3)$ ramifies there. The other, standard, torsion exclusion and the common-factor assertion now follow from [the two-detection theorem](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md), §§4–5. Finally $F_0$ is real quadratic with one dyadic place and class number one (its Minkowski bound is $\sqrt{12}/2<2$). The [split Steinberg rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md) gives at most one over the coefficient field on each of these factors, and the shared nonzero point attains this bound.

The shared-factor argument concerns a pair of detections. It does not establish a common factor for three independently specified divisors.
