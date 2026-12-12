# Identifying the class-number parity and the exact dyadic disk constraint

**Theorem (proved).** Use [the primitive anti-invariant unit](R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace.md) $\Phi$ and [the ramified discrete logarithm theorem](R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) with $p>73$, $p\equiv1\bmod4$. Put $n_0=2$ when $p\equiv1\bmod8$ and $n_0=1$ otherwise. Write $\Psi^{n_0}=\Phi$ for its normalized anti-invariant root over $M=\mathbf Q(\sqrt p)$, and $\varepsilon=\eta_p^2$ for the positive generator of norm-one units, with $N\eta_p=-1$. Choose a maximal-order CM trace $Z_0$ of odd degree $h_0$, with its imaginary field inert at $p$, and define
$$
                       V=\Psi^{h_0}/\Psi(Z_0).
$$
For any integral rational point or rational divisor $Z$ supported on integral marked points, write
$$
                         V(Z)=(-1)^{u_Z}\varepsilon^{b_Z}.
$$
These are units by the ramified calibration theorem, with $a_Z=n_0 b_Z$ in its notation.

## 1. The rational squareclass of the anti-invariant unit

The function
$$
                         R=V+V^{-1}+2
$$
is rational. Its squareclass on $Z$ is exactly
$$
                      R(Z)=(-1)^{u_Z}p^{b_Z+u_Z}
                                 \pmod{\mathbf Q^{\times2}}.             \tag{1}
$$
At zeros use the leading term of even order. Indeed, putting $y=V(Z)$, one has $R(Z)=A^2/y$ where $A=(1+V)(Z)$ belongs to $M$ and its conjugate is $A/y$. At zeros this follows by taking leading terms with one common local parameter over the point field. Since $\bar\eta_p=-1/\eta_p$, the element $A/\eta_p^{b_Z}$ is rational or a rational multiple of $\sqrt p$ according to $b_Z+u_Z\bmod2$. This proves (1).

Write $\eta_X$ for the quadratic cover on $X$ given by the product of the nonsplit Cartan sign and the sign on the binary torsion of the underlying elliptic curve. In the interior it is unramified. At a generic point the two signs kill the scalar ambiguity. At invariant zero an automorphism of projective order three has both signs positive. At invariant 1728 the extra projective involution, when it preserves the marking, is split since $p\equiv1\bmod4$, and has both signs negative. Thus the product descends through stabilizers. At each cusp the sign cover has ramification index two, since the width-$p$ unipotent is trivial on $p$-torsion and acts by a transposition at two. Use the squareclass of a rational function for this quadratic extension, and evaluate it on divisors by the same local convention.

The divisor of $R$ is even in the interior and has pole order
$$
                      q=h_0(p^2-1)/(24n_0)
$$
at each cusp. Indeed $N_-\theta=\theta(-1)N_-$ and $\theta(-1)=-(p^2-1)/24$. The latter follows directly by summing the quadratic norm weight over the second coordinate. The inner sum is one for each nonzero first coordinate and $-(p-1)$ at zero, in the Bernoulli formula of the primitive unit calculation. The half-divisor of $R/\eta_X^q$ therefore gives a rational point of $J[2]$. The corresponding degree-zero Kummer evaluation is independent of any constant factor.

For $p\equiv5\bmod8$ this point is zero by [the rational torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md). For **every** $p\equiv1\bmod8$ it is the unique nonzero rational two-torsion point $D_2$.

First suppose $p\equiv1\bmod16$, so $q$ is even. A square root of $R$ geometrically would imply that $V$ is a square by $R=(1+V)^2/V$. But a quarter of the divisor $h_0 N_-\theta c$ is not principal. Otherwise by the cuspidal lattice there would be integral $A$ with $(h_0N_--4A)\theta=0$, impossible since its kernel consists of constant vectors and $h_0$ is odd. This proves the assertion in this case.

Now let $p\equiv9\bmod16$, so $q$ is odd. Choose a prime $r>3$ with $r\equiv3\bmod4$ and $(r/p)=-1$. Compare the two CM traces $Z_1,Z_2$ of conductors one and two for $\mathbf Q(\sqrt{-r})$ on the rational degree-zero divisor
$$
                        Z=Z_2-\gamma Z_1,\qquad
                        \gamma=2-\chi_{-r}(2).
$$
The Green-function relation in the ramified calibration theorem gives $b_Z=0$ since $\chi(2)=1$. Thus (1) gives real sign bit plus $p$-valuation bit zero for $R(Z)$. In contrast, the value of $\eta_X$ on this divisor has negative real sign and is unramified at $p$. Indeed each CM orbit has just one real class, the principal class, since the class numbers are odd. Its invariant is negative for the maximal order and greater than 1728 for conductor two, as is seen at the lattices with parameters $(1+\sqrt{-r})/2$ and $\sqrt{-r}$. This also follows from the standard real fundamental domain. The Cartan sign at complex conjugation is negative in both cases and the binary sign is the sign of $j-1728$. At $p$ the CM point fields are unramified and the Cartan sign is unramified since the CM field is unramified there and its Galois group over that field acts by CM-linear transformations. The binary sign is unramified because the invariant specializes to a supersingular invariant whereas 1728 is ordinary. Thus $R/\eta_X$ is nontrivial on this degree-zero divisor. This proves the assertion in all cases.

It follows for integral rational points $P,Q$ where $\eta_X$ is unramified at $p$, and $p\equiv1\bmod8$ that
$$
 b_P-b_Q\equiv \epsilon_P+\epsilon_Q+\delta_P+\delta_Q
          +\frac{p-1}{8}(\nu_P+\nu_Q)\pmod2,                          \tag{2}
$$
where $\epsilon$ and $\delta$ are the real and supersingular bits of [the two-point theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md), and $\nu_P$ is the sign bit of $\eta_X(P)$ at infinity. We use here that $\eta_X$ is unramified at $p$ at the points in question, as for actual sources and the indicated CM points. For ordinary nonstacky real models $\nu_P=1$ when $j>1728$ and $0$ when $j<1728$. For $p\equiv5\bmod8$ the right side is simply $\nu_P+\nu_Q$ under the same unramifiedness assumption. These comparisons also hold on degree-zero combinations of odd CM traces with their surviving real and $p$-bits.

In particular the mod-four class number test of the ramified calibration theorem for $p\equiv1\bmod8$ is precisely the previous octic reflection test expressed by CM trace values. To see this substitute (2) on the odd maximal CM trace and the actual source. The former has real $\eta_X$ bit zero. Passing between the two CM conductors leaves the mean $b$ unchanged since $\chi(2)=1$, exactly compensating the two-isogeny orientation sign in the ray theorem. This identification concerns the parity alone. It need not capture the full discrete logarithm.

## 2. An exact local choice in the cubic disk

Assume $p\equiv17\bmod24$ and use the rational CM point $Q_0$ as $Z_0$. Write $Q_2$ for the rational CM point of invariant 54000. Thus $V(Q_0)=1$ and the Green-function two-isogeny calculation gives $V(Q_2)=\pm1$. In fact
$$
 V(Q_2)=(-1)^{(\log_b2)/2+(p-1)/8},                                   \tag{3}
$$
with $b$ a primitive residue modulo $p$. Indeed the real bit of $R(Q_2-Q_0)$ is the real Kummer bit $(\log_b 2)/2$ by [the Gaussian collision calculation, §1](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) using $T_2Q_0=3Q_2$, plus the indicated $\eta_X$ correction. At the stacky point $Q_0$ the sign is also given by the CM model of invariant zero, since the order-three ambiguity does not change either sign.

Put $v=v_2(\varepsilon-1)$ at either place of $M$ above two. Then $v\ge3$, and the sign in (3) is negative precisely for $v=3$. Indeed write $\eta_p=x+y\sqrt p$ with $x,y\in\mathbf Z$, since odd half-integral coordinates cannot give norm $-1$ when $p\equiv1\bmod8$. One has $x^2-py^2=-1$, with $4\mid x$ and $y$ odd, and $\varepsilon-1=2x\eta_p$. Also $(1+x)^4\equiv-4\bmod p$ and
$$
                 ( (1+x)/p )=(p/(1+x))=(2/(1+x))=(-1)^{x/4}
$$
using the Jacobi symbol, since $p y^2\equiv2\bmod 1+x$. The left side is positive precisely if $-4$ is an eighth power modulo $p$. This proves the claim. Equivalently $v=3$ is the case $|\operatorname{Cl}(-4p)[2^\infty]|=4$ by [the quartic ray theorem](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md) and [the octic theorem](R2119-octic-residues-and-ideal-classes-of-the-actual-ramified-primes.md).

Let $P$ lie on the order-three projective inertia branch at two of [the integral sign theorem](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md). In the cubic disk of [the dyadic refinement](R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit.md) put
$$
 (Q,k)=
 \begin{cases}
 (Q_0,v_2(j)-9)&v_2(j)\ge13,\\
 (Q_2,v_2(j-54000)-4)&v_2(j)=4 .
 \end{cases}
$$
Then $k$ is the exact valuation of the difference of coarse parameters $s(P)-s(Q)$. The first case follows directly from the invariant formula. In the second case write $s=2u$. The expression $j/16=u(u-12)^3/(2u-27)$ and the congruence $j/16\equiv7\bmod8$ imply $u\equiv3\bmod4$. This holds for $Q_2$ as well. Hence $k\ge3$ in parameter distance, and the derivative of $j=s(s-24)^3/(s-27)$ has valuation four there. Indeed it is $(s-24)^2(3s^2-108s+648)/(s-27)^2$. In the expansion at $s(Q_2)$ the quadratic coefficient is divisible by $4$ by expanding the numerator and unit denominator. For parameter difference of valuation at least three the linear term strictly dominates the higher terms. This proves the formula for $k$.

The regular unit $V$ on this disk takes integral unit values. The normalization at $Q_0$ cancels the vertical coefficient. For a non-CM source the following assertions hold, with $v_2(0)=+\infty$:
$$
 \begin{array}{ll}
  v=3 &: v_2(b_P)=k-3,\\
  v\ge4 &: v_2(b_P)\ge k+1-v.
 \end{array}                                                           \tag{4}
$$
In fact when $v=3$ the values at $Q_0,Q_2$ differ by $2$ up to sign and their parameters differ by valuation one. Thus the first derivative of $V$ at zero is a unit, so all differences on the disk have exactly the parameter distance. When $v\ge4$ these two values agree. The series $V(s)-1$ is divisible in $\mathbf Z_2[[s]]$ by $s(s-s(Q_2))$ by the two roots. At $P$ its valuation is at least $k+1$. In both cases the value at $P$ has the same sign factor as at $Q$ because the two values agree modulo four and $\varepsilon\equiv1\bmod8$. The valuation formula for $\varepsilon^{b_P}-1$ gives (4).

Thus for $v=3$ the common octic sign of the ramified reflection primes is the sign of three except when $v_2(j)=4$ and $v_2(j-54000)=7$. In that case it is the opposite sign, so in particular three cannot itself be ramified. Indeed (2) and [the calibrated reflection identity](R2119-the-ramified-cm-trace-calibrates-every-reflection-sign.md) give $w_p(r)/w_p(3)=(-1)^{b_P}$. When $v\ge4$, the same positive comparison follows whenever $k\ge v$. These statements fix the actual sign even in cases where there is no ramification at three.

## 3. A gain beyond parity for the opposite lift

Take $p\equiv1\bmod8$, $r\equiv7\bmod8$ with $(r/p)=-1$ and $h(-r)=3$. For the opposite orientation $X_2$ in the ramified calibration theorem there is a stronger divisibility
$$
                         3a\equiv c_{r,2}\pmod{\gcd(16,r+1)}.           \tag{5}
$$
In fact two splits, and a prime above two is nonprincipal since the least possible norm of an element outside the rational integers is $(r+1)/4>2$. Thus the two horizontal targets of $X_1$ are precisely the other two maximal CM classes, and the third target is $X_2$. Equation (3) of the ramified calibration theorem gives
$$
                    W(X_2)=W(X_1)^4/W(Z_1).
$$
The logarithm identity is exact here because the principal and trace real values of the squared normalized unit are positive. Also $W(Z_2)=W(Z_1)$. Consequently $Y_2=Y_1^4$. The residue of $Y_1$ is a fourth power in the norm-one subgroup by the paired inertia calculation, proving (5). Examples of the discriminants in this statement are $-23,-31$.
