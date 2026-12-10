# The original cubic partition character and the fourth power of every non-Eisenstein same-field level

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)\notin\mathbf Q^{\times3}$, and $M=\mathbf Q(\sqrt{-3})$. Take any actual imaginary quadratic nonsplit-normalizer quotient $K\ne M$, of any class number. Let $P=\prod_i p_i^{h_i}$ be any product of attained levels at distinct exceptional primes $p_i>37$ with this same $K$. Put
$$
 D=|\operatorname{disc}K|,\qquad
 T=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q .
$$
The support includes both positive nontriple contacts and nontriple pole orders. Then, for each $\epsilon>0$,
$$
                         DT\gg_\epsilon P^{4-\epsilon}.             \tag{1}
$$
There is no growth condition on $D$, $T$, or the denominator. The constants may be ineffective. In particular with $U$ the positive nontriple contact radical and $V$ the positive odd $J-1728$ contact radical, the radical of $UV\,\operatorname{den}(J)$ outside every selected coefficient is $\gg_\epsilon P^{3-\epsilon}$. Here $D$ away from six is supported on $V$: a normalizer quotient is unramified at true poles and at its coefficient, and away from $2,3,p_i$ the nontrivial quotient inertia at a potentially good prime requires geometric inertia with a fourth-order part. The minimal tame types give $v_q(J-1728)>0$ odd there. Thus the odd moving support of $D$ is disjoint from $T$. The exponent at two in a quadratic discriminant is bounded and squarefree radical deletion costs at most $P$.

## What an outside trace implies on the four original three-lines

On the fixed field $M$, let $\gamma$ be either character of the cubic extension $M(\sqrt[3]J)/M$ and $\xi=\chi_K\circ N_{M/\mathbf Q}$. Both are nonprincipal: a rational noncube remains a noncube in a quadratic field and $K\ne M$. The first is the genuine action on the three partitions into pairs of the four cyclic order-three subgroups of $E[3]$, restricted to its even part. One can see the field directly from the quartic in the four three-line coordinates: on $y^2=x^3+Ax+B$ these are the roots of $x^4+2Ax^2+4Bx-A^2/3$. Its cubic resolvent for the pair sums $x_1x_2+x_3x_4$ is
$$
 Z^3-2AZ^2+(4A^2/3)Z-8A^3/3-16B^2;
 \quad (Z-2A/3)^3=(16/27)(4A^3+27B^2).
$$
The ratio of $J=6912A^3/(4A^3+27B^2)$ to the inverse of the right-hand side is $(16A)^3$. Thus these Kummer generators define the same cubic field over $M$. Non-CM excludes $A=0$ and the singular case. In projective notation an element of order dividing two in $A_4=\mathrm{PSL}_2(\mathbf F_3)$ lies in the Klein four group, so it fixes all three partitions.

For the conductors, $Q_\gamma\ll T^2$, $Q_\xi\ll D^2$, and $Q_{\xi\gamma}\ll(DT)^2$; each is squarefree as an ideal outside six, with bounded factors there. Use common Euler deletion over $6DT$, denoted by stars. On an inert rational prime of $M$, $\gamma=1$ where unramified by anticyclotomicity and the square-of-Frobenius test. Now take a split prime $q$ outside the deletion and $q<P^2/16$. If $\xi=-1$, the rational prime is inert in $K$. Suppose first it is potentially good and is not a selected coefficient. Choose one good-model Frobenius lift over $\mathbf F_q$. Its trace $a$ is an integer divisible by every $p_i^{h_i}$ since the selected normalizer actions are all outside-Cartan. Since $|a|\le2\sqrt q<P$, it is zero. At a selected coefficient, potential good supersingular reduction gives trace zero at that degree-one good fiber directly. The determinant on the original ternary module is $q=1\bmod3$; the trace is zero. Cayley–Hamilton gives the square of the matrix as $-I$, so its projective image in $A_4$ fixes the cubic partition. Thus $\gamma=1$. The deleted ramified factors ensure that the tested values are independent of the lift.

At a true pole with $\xi=-1$, the Tate diagonal characters up to common sign have sum $1+q$; an outside-Cartan Frobenius at all selected levels forces $q\equiv-1\bmod P$. We allow all such poles as exceptions. Their reciprocal sum up to $Y\le P^2$ is $O((1+\log Y)/P)$, by majorizing with all integers in the progression beginning at $P-1$. No restriction on the total number or sizes of the poles is needed.

## The principal-factor comparison with sparse exceptions

Except at those pole ideals, at every undeleted prime ideal of norm below $P^2/16$ at least one of $\xi,\gamma$ is one. Thus the unordered local pairs $\{1,\xi\gamma\}$ and $\{\xi,\gamma\}$ agree to all powers. Compare the ideal coefficients in
$$
          \zeta_M^*(s)L_M^*(s,\xi\gamma),\qquad
          L_M^*(s,\xi)L_M^*(s,\gamma).
$$
Use the [two-factor ideal hyperbola estimate](R2119-two-euler-factors-and-a-binary-mismatch-on-a-common-actual-eisenstein-companion.md), with $Z=2DT$ and $X=Z^{1/2+\eta}$. Its hypotheses hold by the conductor bounds, and $\xi\gamma$ is nonprincipal of order six. For a fixed nonnegative nonzero smooth weight in $(1/2,1)$, the left smooth sum has magnitude $\gg_{\eta,\tau} XZ^{-\tau}$ for arbitrarily small $\tau>0$, while the right sum is $O_\eta(XZ^{-c(\eta)})$. The principal residue uses the nonzero $L_M(1,\xi\gamma)$; the conductor product controls the two lengths separately. Constants here may be ineffective.

If $X<P^2/16$, the difference of these smooth sums can only be supported on ideals divisible by an exceptional pole ideal of norm at most $X$. Both absolute coefficient sequences are bounded by the ideal divisor function $d_2$ of the fixed field. At $\mathfrak q\mathfrak b$ one has $d_2(\mathfrak q\mathfrak b)\le2d_2(\mathfrak b)$, and $\sum_{N\mathfrak b\le H}d_2(\mathfrak b)\ll H\log(2H)$ for $H\ge1$ by the linear ideal count. It follows that the difference is
$$
 \ll X\log(2X)\sum_{\mathfrak q\ {\rm exceptional},\,N\mathfrak q\le X}
                  (N\mathfrak q)^{-1}
       \ll X(1+\log(2X))^2/P .
$$
In this range $Z$ is bounded by a fixed power of $P$. The displayed error is smaller than the principal main term for sufficiently large parameters by choosing $\tau$ small. If $Z$ is bounded the finitely many fixed character comparisons instead have a bounded witness prime, and $P$ is bounded since the first possible exceptional pole is $P-1$. Hence $P^2\ll_\eta Z^{1/2+\eta}$. Choosing $\eta$ to fit the prescribed $\epsilon$ proves (1).
