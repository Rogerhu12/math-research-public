# The conductor-four CM pair measures the next dyadic coefficient

Continue §2 of [the exact calibration](R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md) on [the cubic disk](R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit.md), with $p>73$, $p\equiv17\bmod24$, $V=\Psi/\Psi(Q_0)$, $V(Q_0)=1$. Write $Q_2$ for the CM point of conductor two, of invariant 54000. Keep $k,v,b_P$ as there and let
$$
            n=|\operatorname{Cl}(-4p)[2^\infty]|,\qquad
            a_0=(p-1)/8 .
$$
Assume $n\ge8$, so $v\ge4$ and $V(Q_2)=1$. Put
$$
                 \rho=a_0+\mathbf 1_{n=8}\pmod2 .
$$

**Theorem.** In the order-three dyadic inertia disk,
$$
       \begin{array}{ll}
       \rho=1 &: v_2(b_P)=k+1-v,\\
       \rho=0 &: v_2(b_P)\ge k+2-v .
       \end{array}                                                        \tag{1}
$$
In particular $k+1<v$ is impossible in the first case. When $\rho=1$ and $k+1=v$ every oriented Gaussian reflection divisor has the sign opposite that of three. When $\rho=1$ and $k+1>v$, or $\rho=0$ and $k+2>v$, each such sign agrees with that of three.

## 1. The two CM values

Let $A$ be the principal point of the order of discriminant $-48$, in the field $K=\mathbf Q(\sqrt{-3})$, and $B$ its conjugate. The order has class number two. Its principal lattice can be taken as $\langle1,2\sqrt{-3}\rangle$. The second class has a representative of norm seven, since seven splits and there is no element of norm seven in this order. The two descending two-isogenies from $Q_2$ give $A,B$ and the ascending one gives $Q_0$. The Green-function distribution of [the ramified calibration theorem](R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) gives $|V(A)V(B)|=1$.

Write $h_-=h(-4p)$, $h_+=h(12p)$, and take the positive fundamental unit $\xi>1$ of $\mathbf Q(\sqrt{3p})$. We claim
$$
                       V(A)=(-1)^{a_0}\,\xi^{\pm h_- h_+/8}.              \tag{2}
$$
The exponent sign is immaterial here.

For the size, subtract the individual lattice expressions for $A$ and $B$ in [the primitive CM calculation](R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace.md), at conductor four. The difference of the two sums $L_{[\mathfrak a],4}(s)$ of the ramified calibration theorem is
$$
                  2 L(s,\chi_{-4p}) L(s,\chi_{12p}).                     \tag{3}
$$
Indeed for an ideal of odd normalized norm represented by a lattice element, its class sign is $\chi_{-4}$ of that norm. This follows directly with representatives $\mathcal O_4$ and the norm-seven ideal, since odd element norms in $\mathcal O_4$ are one modulo four. The ideals away from two correspond to the maximal-order ideals away from two. Each has two representatives in the corresponding sum, from the units of $\mathcal O_4$. The norm twist is therefore by $\chi_{-4p}$, whose product with $\chi_{-3}$ is $\chi_{12p}$. Both $L$-functions omit the Euler factor at two. The terms of even norm cancel exactly. For either representative $\mathfrak a$ the even elements form $2\mathfrak a\mathcal O_2$, with $\mathcal O_2$ the conductor-two order, by localization at two and away from two. After division by two the normalized lattice sums agree since that order has class number one. This proves (3).

Using the area $4\sqrt3/2$ for the principal lattice, the absolute value of the difference of the two real logarithms of $\Phi$ is therefore
$$
  \frac{4p\sqrt3}{8\pi}\,2
             \frac{\pi h_-}{2\sqrt p}
             \frac{2h_+\log\xi}{\sqrt{12p}}
             = \frac{h_-h_+}{2}\log\xi.
$$
Taking $\Psi$ instead of $\Phi$ divides this by two, and $|V(A)V(B)|=1$ gives one more factor of two for the individual logarithm. This proves the magnitude in (2).

For the sign compare $A$ with $Q_2$ over the reals. Both have positive invariant greater than 1728, so the product cover $\eta_X$ has the same real sign at both. By the identity of squareclasses in §1 of the exact calibration the ratio of signs of $V$ is the real Kummer sign against $D_2$. This comparison applies at arbitrary real points of the open curve, since the identity is one of rational double covers. At a zero of $R$ use its leading sign. In the real period path of [the quartic-unit theorem](R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs.md) take the endpoint with angular period $1/p$ on each of the two rectangular lattices
$$
                      \langle1,\sqrt{-3}\rangle,\qquad
                      \langle1,2\sqrt{-3}\rangle .
$$
In coordinates with the same Weil pairing the norm forms are proportional to $x^2+3y^2$ and $(x^2+12y^2)/2$, respectively, with one common scalar up to sign by the fixed determinant. Hence these endpoint cusp labels differ by a factor two up to sign and inversion. Their real Kummer sign is $(-1)^{(\log_b2)/2}$ by the even-shift cusp calculation in [the Gaussian collision theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md), $b$ a primitive residue modulo $p$. As $V(Q_2)=(-1)^{(\log_b2)/2+a_0}$, (2) follows.

## 2. The unit modulo four

We record that $v_2(h_+)=1$. In the real quadratic field of discriminant $12p$ the narrow class group has two-rank two by genus theory. The ramified prime ideals at two and three have independent images modulo squares. Indeed on the prime at two the genus characters of $-3$ and $p$ have respective values $-1,+1$. On the prime at three the character of $p$ has value $-1$. These evaluations can also be made by quadratic symbols of positive ideal norms away from the relevant discriminant, since norms of totally positive principal generators are squares modulo the corresponding ramified odd prime. Each ideal has order dividing two in the narrow class group. Thus its Sylow two group is elementary of order four. Norm minus one is impossible modulo three, so the ordinary class number has two-part two.

Write $\xi=X+Y\sqrt{3p}$ with positive integers $X,Y$. Then $X$ is even and $Y$ odd. Otherwise $X$ is odd, $Y$ even, and the coprime integers $(X-1)/2,(X+1)/2$ have product $3p(Y/2)^2$. Splitting their squarefree parts would produce an equation $a u^2-b v^2=1$ with $ab=3p$. For $a=3$ this contradicts $(3/p)=-1$, and for $a=p$ it contradicts $(p/3)=-1$. For $a=3p$ it contradicts the impossibility of norm minus one. For $a=1$ it gives a strictly smaller positive unit of norm one. This proves the claim. In particular $\xi^2\equiv-1\bmod4$, using $\xi^2+1=2X\xi$. Since $v_2(h_-h_+/8)=v_2(n)-2$, (2) gives
$$
                           V(A)\equiv(-1)^\rho\pmod4.                      \tag{4}
$$
This holds at either dyadic embedding. The unit and exponent are integral, and inversion does not change the residue in (4).

## 3. Reading the coefficient

The points $A,B$ specialize in the same marked disk as $Q_0,Q_2$. One way to see this is to specialize their two-isogenies from $Q_2$. The only order-two subgroup of the supersingular special fibre is the Frobenius kernel, and the normalized marking at the closed point is Frobenius stable. Their coarse parameters satisfy
$$
                              v_2(s(A))=v_2(s(B))=1/2 .
$$
Indeed on $X_0(2)$ the two invariants are $(x+256)^3/x^2$ and $(x+16)^3/x$. Setting the first equal to $54000$ gives the root $-16$ leading to $Q_0$, and the other two roots have valuation ten by the Newton polygon. For the latter roots the second invariant has valuation two, hence $v_2(s)=1/2$ by $j=s(s-24)^3/(s-27)$. Equivalently the parameters on $X_0(2)$ follow by taking $x=256B/(A^2-4B)$ for $y^2=z^3+Az^2+Bz$ with the kernel at the origin.

On the coarse disk the exact calibration gives
$$
                          V(s)-1=s(s-s(Q_2))G(s),
                     \qquad G(s)\in\mathbf Z_2[[s]] .
$$
At $s(A)$ the displayed product of the two linear factors has valuation one. By (4), $G(0)$ is a unit precisely when $\rho=1$, since $G(s(A))$ has the same residue as $G(0)$. If $\rho=0$, $G$ takes even values on all of $2\mathbf Z_2$. At $P$ the product of the two linear factors has valuation $k+1$. Subtract $v$ from the resulting valuation of $V(P)-1$ by the same lifting-the-exponent calculation of the exact calibration theorem. This proves (1).
