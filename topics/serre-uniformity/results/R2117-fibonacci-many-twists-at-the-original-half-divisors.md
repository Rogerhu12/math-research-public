# Many quadratic twists of one Jacobian at the actual divisors of a half index

**Proved.** Keep the original half, endpoint $b$ and positive odd index $N$ of the [valuation theorem](../notes/2026-12-08-an-odd-valuation-at-every-divisor-of-the-original-half-index.md). On $E:y^2=x^3+3x$ write $G=(1,2)$. Let $\mathcal R$ be the set of primes $r\ge5$ dividing $N$, $m=\#\mathcal R$, and put $\nu=1$ when $3\mid N$, $\nu=0$ otherwise. Define the finite set of actual pole primes
$$
 \mathcal U=\{q\mid b:v_q(b)\text{ is odd or }q\mid N\}.
$$
Adjoin all $\sqrt q$ for $q\in\mathcal U$ to $\mathbf Q$, and also $\sqrt3$ when $\nu=1$. Denote the resulting real multiquadratic field by $L$. Let $J$ be the single fixed Jacobian of $y^2=x^5-48x$, and write $F_n$ for the Fibonacci numbers with $F_0=0,F_1=1$. Then
$$
 \operatorname{rank}J(L)\ge(1+\nu)F_{m+2},\qquad
 \operatorname{rank}J(L(\sqrt2))\ge2(1+\nu)F_{m+2}.                 \tag{1}
$$
If $\gcd(N,b)=1$, replace $F_{m+2}$ by $2^m$. The same improvement holds whenever the specific edges in the proof are all absent. Each of the characters counted before adjoining $\sqrt2$ comes with an explicitly specified divisor on its rational quadratic twist. Its image in the torsion-free quotient is nonzero modulo two. For $P_+$ exchange $a,b$ throughout.

## The rational point and its fixed Kummer image

The original index satisfies $v_3(N)\le1$ because its scaled denominator is prime to three. Indeed the formal valuation computation below, applied at $d=N$ if $3\mid N$, proves this assertion. Take any positive $d\mid N$. The [fixed-point divisor factorization, equations (3)–(5)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) gives positive coprime $x_d,y_d$, the scaled denominator square root $B_d^*=x_dy_d$, and
$$
 3^{j_d}x_d^4-y_d^4=2z_d^2,\qquad j_d\in\{1,5\},
 \qquad (B_d^*,6)=1 .
$$
Here $j_d=1$ if $3\nmid d$ and $j_d=5$ if $3\mid d$. In detail, on the unscaled model $G$ has nonsingular order three at three, so $3\nmid d$ gives a unit abscissa and valuation one of the scaled square-root numerator. If $3\mid d$, one has $x(3G)=121/9$; the formal logarithm gives denominator valuation $v_3(d)$ on the unscaled model, and $(B_d^*,3)=1$ forces $v_3(d)=1$. Thus the scaled square-root numerator is a unit. The factorization uses $j_d=5-4v_3(A_d)$ for that numerator $A_d$. This also follows from the [three-adic calculation at each index](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md). At $d=1,3$ the two factors are both one.

Set $s_d=\operatorname{sf}(B_d^*)$, $\lambda_d=y_d/x_d$, $w_d=z_d/x_d^2$ and $e_d=3^{(j_d-1)/4}s_d$. The square class of $\lambda_d$ is $s_d$ because $\lambda_d/(x_dy_d)=1/x_d^2$. In particular there is a positive rational $h_d$ with $h_d^2=s_d\lambda_d$. The rational twist
$$
 C^{(e_d)}:\quad y^2=x^5-48e_d^4 x
$$
has the point
$$
     U_d=(-2s_d\lambda_d,\ 8s_d^2 h_d w_d).
                                                                    \tag{2}
$$
Indeed $48e_d^4=16\cdot3^{j_d}s_d^4$ and $2w_d^2=3^{j_d}-\lambda_d^4$. Substituting $x=-2s_d\lambda_d$ gives $64s_d^5\lambda_d w_d^2$ as necessary. At $d=1,3$ the known choices are $(-2,8)$ and $(-2,88)$ on the respective models. Dividing the coordinates of $U_d$ by $(e_d,e_d^2\sqrt{e_d})$ maps the point to the fixed curve over $\mathbf Q(\sqrt{e_d})$. On its Jacobian the class of the image minus $\infty$ transforms by the quadratic character of $e_d$.

For every positive rational $e$, the only nonidentity rational two-point of $J^{(e)}=\operatorname{Jac}(C^{(e)})$ is $T=[(0,0)-\infty]$. Indeed $x^4-48e^4$ is irreducible over $\mathbf Q$ by scaling from $x^4-3$. In the description of two-torsion by even subsets of the six Weierstrass points modulo complements, one can choose the representative omitting the rational $\infty$. The transitive orbit of four remaining nonrational roots and the rational root $0$ give exactly the two classes asserted.

The rational function $x$ has divisor $2(0,0)-2\infty$. Its evaluation on degree-zero divisor classes gives a homomorphism
$$
          \delta:J^{(e)}(\mathbf Q)/2J^{(e)}(\mathbf Q)
                        \longrightarrow \mathbf Q^\times/\mathbf Q^{\times2}.
$$
Indeed move a rational divisor away from the zero and pole, take the product of the residue norms of $x$ with multiplicities, and apply Weil reciprocity to a change by a principal divisor. The divisor of $x$ is even, so the change is a square. The rational point $\infty$ allows rational divisor representatives of rational classes. Equivalently at the zero and pole one evaluates the leading unit with respect to a rational local parameter. At $\infty$ the parameter $x^2/y$ gives leading unit one. At $(0,0)$ the parameter $y$ gives leading unit $1/(-48e^4)$, of class $-3$. Thus
$$
 \delta(T)=[-3],\qquad \delta([U_d-\infty])=[-2s_d\lambda_d]=[-2].
$$
In particular $T$ has no rational half. It follows that the two-primary part of the rational torsion is exactly $\langle T\rangle$, and odd torsion has trivial image under $\delta$. Since $[-2]$ is distinct from both $[1]$ and $[-3]$, the class in (2) is nonzero modulo two in the free quotient. This proves non-torsion as well.

## Distinguishing the quadratic characters

For every $r\in\mathcal R$ the valuation theorem gives a prime $q_r$ dividing $B_r^*$ to odd order. Its reduction order on $G$ is exactly $r$ and $q_r>r$. Thus the $q_r$ are distinct. On the vertex set $\mathcal R$, draw an edge from $r$ to $q_r$ if $q_r$ also belongs to $\mathcal R$. Each vertex has outdegree and indegree at most one. All edges go strictly upwards, so the graph is a disjoint union of paths, including isolated vertices.

Let $S$ be any independent set of vertices, including the empty set, and set $d(S)=\prod_{r\in S}r$. For $r\notin S$, the order $r$ does not divide $d(S)$, so $q_r$ does not divide $B_{d(S)}^*$. For $r\in S$, independence implies $q_r\nmid d(S)/r$. The exact formal-group identity gives
$$
 v_{q_r}(B_{d(S)}^*)=v_{q_r}(B_r^*)+v_{q_r}(d(S)/r)
                      \equiv 1\pmod2 .
$$
Consequently $q_r\mid s_{d(S)}$ holds precisely for $r\in S$. The same detection holds for $3d(S)$ when $\nu=1$: the marker primes are all larger than three and their orders are the primes $r\ge5$. Hence the characters of all the $s_{d(S)}$ are distinct. So are the characters of the $3s_{3d(S)}$; valuation at three separates the second collection from the first. The empty choices yield $e_1=1$ and, when available, $e_3=3$.

All these characters factor through $\operatorname{Gal}(L/\mathbf Q)$. For any $q\mid s_d$, the exact local identity at $q$ gives $v_q(B_d^*)=p\,v_q(b)-v_q(N/d)$, so $q\mid b$ and either $v_q(b)$ is odd or $q\mid N$. The compositum specified in the theorem therefore suffices.

Let $I$ be the number of independent sets of the graph. A path on $k$ vertices has $F_{k+2}$ independent sets, by distinguishing whether it contains the last vertex. The collections for different paths can be chosen independently. Equivalently, adding edges between path components to obtain a path with $m$ vertices only decreases the number of independent sets, proving $I\ge F_{m+2}$. When $\gcd(N,b)=1$ all the $q_r$ lie outside $\mathcal R$ and $I=2^m$. Distinct quadratic characters have disjoint eigenspaces in $J(L)\otimes\mathbf Q$; projecting by their character idempotents gives linear independence of the $(1+\nu)I$ explicitly constructed non-torsion classes. This proves the first bound in (1).

Finally, $2$ is independent modulo squares of all the positive odd prime generators defining $L$, so $\sqrt2\notin L$. The [isogeny in the square-endpoint proof](../notes/2026-12-08-square-endpoints-at-every-original-half-index.md) works on this fixed Jacobian as well: with $\rho(x,y)=(i x,\zeta_8 y)$ the endomorphism $H=\rho+\rho^{-1}$ satisfies $H^2=[2]$ and $H^\sigma=(2/\sigma)H$, where the sign is the character of $\mathbf Q(\sqrt2)$. It acts over $L(\sqrt2)$. For a rational vector in $J(L)\otimes\mathbf Q$, its image under $H$ is in the minus eigenspace for the nontrivial element of $\operatorname{Gal}(L(\sqrt2)/L)$, and $H$ is injective on the rational vector space. This gives the second bound in (1). The lower bounds concern the given varying extension of a fixed Jacobian; a uniform upper bound on the primes $p$ does not follow from them alone.


## Verification and the remaining original quantifiers

The complete source was read and checked at immutable commit `7108fc6a56231742186b6e92c6610b1216a0a7eb`, blob `e120ed54f67b1cbc93a80836df807970a483c879`. The root independently checked the exact three-adic assignment of `j_d`, the substituted rational point and its `h_d` factor, the rational two-torsion and Kummer-image argument, the distinction of characters by actual reduction orders, and the independent-set count. The endomorphism `H` is the actual one from the [square-endpoint proof](R2117-no-square-endpoint-at-any-original-half-index.md), so its action sends all of the constructed plus eigenspace injectively to a new minus eigenspace. The requisite [odd-valuation theorem](R2117-odd-valuations-at-all-divisors-of-an-original-half-index.md) allows primes common to `N` and `b` and supplies the actual marker primes used here.

The field `L` varies with the given endpoint and index. These are explicit rank lower bounds in that prescribed field, with explicit non-torsion points in distinct character components. No uniform rank upper bound for this family of fields has been proved here, and no uniform upper bound on an original exceptional prime follows from the lower bounds alone. The original half also remains a hypothesis. All of these restrictions remain in [open.md](../open.md) and [GAPS.md](../GAPS.md).
