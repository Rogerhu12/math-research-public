# R2066 — The complete order distribution of the starred residue and a single progression criterion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-complete-order-distribution-of-the-starred-residue-and-a-single-progression-criterion.md)。以下保留全部证明正文。

# The complete order distribution of the starred residue and a single progression criterion

Use $A,B,C$ of coefficients $225,2025,25$ and $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. Take the starred residue
$$
                  Z_s^*=Z_s^{a_s(A)-\delta-\bar\delta}
$$
of [the single integer Brandt table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) at a good split rational prime $s$, with $\delta=\omega({\rm Fr}_{\mathfrak s})$ the multiplier for the cubic field $K(\sqrt[3]{3})$. The integer $d_0$ and the signed rational scale $k_0$ below are $d_0,k$ of that result. For every sufficiently large $p$ set
$$
              e_p=v_p c(p),\qquad
       2e_p=\log_p\big|\mathrm{Ш}(A/\mathbf Q)[p^\infty]\big| ,
$$
including $+\infty$, by [the signed adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md).

Fix a nonempty Frobenius condition in any finite Galois extension of $K$ containing $K(\sqrt[3]{3})$, with $\delta$ fixed. Probabilities mean relative natural densities among prime ideals of $K$ under that condition. Degree-one primes suffice. Without additional conditions one can equivalently count the underlying split rational primes, using $\delta=1$ or $\delta\ne1$. For all $p$ outside a fixed finite set depending only on the chosen field and the original data, and all $j\ge1$, the exact answer is
$$
 \boxed{\displaystyle
        {\rm Pr}\!\left(p^j\mid{\rm ord}(Z_s^*)\right)
                         =p^{-e_p-j} A_{p,\delta} .}              \tag{1}
$$
Here $p^{-\infty}=0$, and the events for any finite list of distinct such $p$ are independent under the fixed condition.

Put $x=1/p$, $\epsilon=\left(\frac{-3}{p}\right)$, and
$$
       R_i=1-\frac{1-x^i}{(p-\epsilon)(1-x^{i+1})}
                                          \quad(i=1,2,3,6).
$$
The positive rational factor in (1) is
$$
 \begin{split}
     A_{p,1}
       &=\frac{R_3+\dfrac{x^2}{1+x}R_6}{1-x^3},\\
     A_{p,\delta}
       &=\frac{R_2+R_1-1+\dfrac{x^2}{1+x}
                          (R_3+R_2+R_1-2)}{1-x^3}
                                       \qquad(\delta\ne1).
 \end{split}                                                       \tag{2}
$$
Both factors are $1+O(1/p)$. The formula includes all partial anomalies at $s$.

As a consequence, infinite prime support of these orders is equivalent to the failure of the identity $Z_s^*=1$ on **every** single invertible progression of split primes. We give also the finite-extension and finitely generated group versions in Section 5.

## 1. The marked identity at all split auxiliary primes

Suppose $h=v_p(s-1)\ge1$, $m=p^h$, $O_m=\mathcal O_K/m$, $R_m=\mathbf Z/m$. Let $\alpha=\psi_A(\mathfrak s)$, $u=\alpha\bmod m$. Then $u\bar u=1$. Put
$$
        M'=a_s(A)-\delta-\bar\delta,\qquad
        D_0=\bar\delta-\delta\bar\alpha.
$$
Use $N=L(P_1,P_2)-L(P_2,P_1)$, $\xi$ and the original fixed points $P_1,P_2$ of [the unrestricted Poincaré-fiber identity, (2)–(4)](../notes/2026-12-11-a-single-poincare-fiber-at-every-split-auxiliary-including-partially-anomalous-places.md). We claim at every such $s$, without retaining any marker condition,
$$
        \ell_s(Z_s^*)=
            \frac{d_0 c(p)}{k_0}\ M'\,
                         \frac{\bar\delta u-1}{\delta u}\ N
                                                   \quad\bmod m . \tag{3}
$$

We verify the removal of the marker also for nonzero $c(p)$. Write $J_s=\sum_{x\ne0}\ell_s(x) f_A(x)$. In [the two-letter calculation, Sections 1–2, (3)–(4)](../notes/2026-12-11-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md), take $t$ satisfying (2) there, with its cubic factor one and $\psi_A(\mathfrak t)\equiv-1\bmod m$. The identity (4) there is proved before any use of the vanishing hypothesis on $c(p)$: its proof uses the high-order $t$-characters, reduction at the retained inert marker, continuation and integral character separation. None of those steps requires low point coefficients to vanish. The existence argument of Section 3 there likewise gives the indicated $t$ without prescribing the two extra lift classes: use the torsion and cubic conditions and the independent Kummer root of $\pi/\bar\pi$ ramified at $\mathfrak s=(\pi)$. The extra lift classes are needed there only for the later coefficient with both letters positive.

In (4) take $j=0$. At $y=0$ the two point multipliers in (3) of that proof have the same constant $a_t(A)-2$, and the two theta multipliers have common constant $\psi_A(\mathfrak t)-1$, both units modulo $m$. Only their constants enter the first coefficient in $x$: the original $s$-point has norm zero and $\mathcal M_A^s$ has mass zero. Hence the coefficient comparison is exactly
$$
      (\bar\delta\alpha-1)D_sW_{B,s}
                    =-2\lambda\bar\xi k_0\delta\, M' J_s Q\bmod m
$$
with the same sign as the single-letter computation, since the point array uses inverse translates. Insert the unrestricted point identity $D_sW_{B,s}=\bar\xi c(p)D_0 N Q$. The companion $Q$ remains primitive on restriction as in that proof. Since
$(\bar\delta\alpha-1)D_0=\delta M'\bmod m$, this gives
$$
                       M'\big(J_s+c(p)N/(2\lambda k_0)\big)=0 .
$$
Multiplying (6) of the integer table by $M'$ now proves (3). In particular we do not divide by any auxiliary Euler factor.

## 2. One Frobenius law even at the partially anomalous places

Write $X=P_1,\ Y=P_2,\ V=A[m]$. Use the Poincaré extension $G_Y$, its $W_Y=G_Y[m]$, the compact lifts and the Weil orientation of [the split point derivative, Section 1](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md). Fixed denominators are units at $p$. We can take simultaneous divisions of the lifts of $X,\lambda X$ projecting to $X',\lambda X'$ with $mX'=X$. Indeed the torus kernel is divisible over the algebraic closure, and lifts of a prescribed elliptic division can be adjusted in the torus to divide the given vector. For $\beta=b+c\lambda$ take the corresponding linear combination of these two divisions. The lift agrees with the compact one up to the fixed unit ambiguity, harmless under the logarithm. If necessary the span is taken over $\mathbf Z_{(p)}$. This suffices for $\beta$ and $(\alpha-1)\beta$.

Choose $mY'=Y$ and the splitting of $W_Y$ determined by $Y'$ as in the split point derivative. For the chosen arithmetic Frobenius $g$ write
$$
     x_g=gX'-X',\qquad y_g=gY'-Y',\qquad
         (z_\beta,\beta x_g)=
                    \kappa(\widetilde{\beta X}_{\,Y})(g)
                    \quad\text{in }\mu_m\oplus V .
$$
Here $\kappa(\cdot)(g)$ denotes the value from the chosen divisions. Use additive notation in $\mu_m$, identified with $R_m$ by the common index for which the torus Kummer value of a residue unit $b$ reads $\ell_s(b)$. This uses $b^{(s-1)/m}$ via the chosen prolongation. Replacing the index by any other rescales all torus readings by the same unit. At $g$ the action on the splitting is
$$
                (z,v)\longmapsto (z+e_m(uv,y_g),uv).
$$
There is no scalar on $\mu_m$, since $s\equiv1\bmod m$.

The reduced point $(\alpha-1)X'$ is $x_g$, since $\alpha$ reduces to Frobenius on the curve. The chosen division of $\widetilde{(\alpha-1)\beta X}_{\,Y}$ therefore reduces to an element projecting to $\beta x_g$. Subtract the splitting section at $\beta x_g$ **after reduction**, leaving a division in the torus. This subtraction is valid on the étale $m$-torsion at $s$. The compact divisions reduce after extending the residue field since their multiples are compact and the multiplication map on the good semiabelian model is finite on these fibers. The Frobenius difference of the resulting torus division gives exactly the quantity of (2) in the unrestricted Poincaré-fiber identity:
$$
                  t(\beta X,Y)
                     = z_{(\alpha-1)\beta}-e_m(u\beta x_g,y_g).
                                                                    \tag{4}
$$
In particular no uniqueness of a local elliptic division is required.

Let $D\in O_m$ satisfy
${\rm coeff}_\lambda(\beta D)=e_m(\beta x_g,y_g)$ for all $\beta$. This determines $D$ by $\beta=1,\lambda$. Similarly the element for $z_\beta$ is $Z=z_\lambda+\lambda z_1$ by linearity. Thus $L(X,Y)=(u-1)Z-uD$. Using $L(Y,X)=u\overline{L(X,Y)}$ of that result gives
$$
              \boxed{\displaystyle
                      N=2(u-1)z_\lambda+\bar D-uD.}                \tag{5}
$$
Only the compact division of $\lambda X$ over $Y$ is needed in (5). The formula also recovers the elliptic determinant term when $u=1$.

## 3. The common Galois count

For the indicated $p,h$ take the field over $K$ generated by $A[p^{h+1}]$, the two elliptic $m$-divisions and the division of the fixed compact lift of $\lambda X$ over $Y$, including $W_Y$. Clear one fixed denominator in the latter point prime to the retained primes. The field is Galois over $K$. Over the torsion field its group is exactly the group of the triples
$$
        (x,y,z)\in V^2\times\mu_m,\qquad
        (x,y,z)(x',y',z')
          =(x+x',y+y',z+z'+e_m(\lambda x',y)).
$$
Clearing the denominator just rescales the torus and projected first coordinates in this formula by a unit, which we undo. Indeed the full two-division image modulo $p$ follows by CM and point independence as in the directed norm calculation: $X,Y$ are independent over $\mathcal O_K/p$ for all sufficiently large $p$, and the group of CM units spans this algebra. The scalar $-1$ kills first cohomology of the abelian residual torsion quotient, and its negative action on the two Kummer coordinates prevents any loss over the higher abelian torsion field. Reduction and Nakayama give the full pair image at $m$. Commutators give the entire torus since $\lambda$ is a unit and the Weil pairing is perfect. This proves the group assertion. For any fixed action on $A[p^{h+1}]$, the three coordinates of a lift are uniform and independent: translating a fixed lift by this relative group adds the elliptic coordinates and then translates the free central coordinate.

We justify independence at distinct primes, including after imposing the fixed condition of the introduction. The field just constructed is unramified outside $p$ and a fixed set of primes by good reduction and the étaleness of the divisions of the fixed points off that set. The normal subgroup generated by inertia over $p$ is the whole Galois group over $K$. First, its projection to the CM torsion group $(\mathcal O_K/p^{h+1})^\times$ is full, since the local units give the whole corresponding factor at every prime above $p$ by CM reciprocity. The conductor of the CM character is prime to $p$. This is the same principal-generator calculation as in the directed norm result. In particular the normal subgroup contains a lift of $-1$. Its commutators with the relative group project onto $V^2$, since the scalar acts by $-1$ there. The commutators of these elements give the entire center. Thus the normal subgroup contains the relative group too. It follows that our field has trivial intersection with every Galois extension unramified over $p$. After excluding primes of the fixed condition and the fixed ramification sets, this proves the needed joint linear disjointness, by applying the argument to one prime and the compositum at all the others.

At a fixed auxiliary $s$ the order event is intrinsic, independent of the prolongation or index: (4) computes the actual finite-field reading and changes of index multiply by units. Thus Chebotarev permits the element counts above, or equivalently one can mark a uniformly chosen prolongation and then forget it. As $s$ varies, its norm modulo $p^{h+1}$ is the norm of the uniform CM unit there. It is uniform among the rational units by surjectivity of the local norm for these unramified or split algebras. Hence $v_p(s-1)=h$ has probability $p^{-h}$ for $h\ge1$. Conditional on this event, $u$ is uniform in the norm-one torus modulo $p^h$. Indeed each norm-one residue has the same number of lifts to level $h+1$ with norm different from one there, by surjectivity on the last kernel. These counts are independent of the three uniformly distributed relative coordinates and of the fixed cubic data.

## 4. Evaluation of the count

For clarity, lift the random norm-one element modulo $p^h$ uniformly to the compact norm-one torus $T\subset(\mathcal O_K\otimes\mathbf Z_p)^\times$ and denote the lift by $u$ also. For the three marked points set
$$
           a=v_p(u-1),\quad b=v_p(u-\delta),\quad
                  c=v_p(u-\bar\delta),\qquad j_0=2b+c .
$$
At split $p$ the two components have equal valuations for each difference, since both endpoints have norm one. The factors of $M'$ modulo $p^h$ are those of $(u-\delta)(u-\bar\delta)/u$. Together with the additional factor $\bar\delta u-1$, their combined valuation is $j_0$, truncated at $h$. Thus (3) gives the order event exactly when
$$
     r=h-e_p-j-j_0+1\ge1,\qquad N\notin p^r O_m .                 \tag{6}
$$
For $e_p=\infty$ this event is empty. All infinite valuations of individual differences may otherwise be ignored since they have measure zero.

For $1\le r\le h$ we compute from (5)
$$
      {\rm Pr}(N\in p^r O_m\mid u)
                  =p^{-r}\big(1+p^{-1}-p^{-1-\min(a,r)}\big).     \tag{7}
$$
Indeed $N$ belongs to the line $N+u\bar N=0$. For $a=0$ this line is generated over $R_m$ by $u-1$: division by that unit identifies it with the invariant elements. The central coordinate is uniform and gives (7). For $a>0$ the same argument with generator $\lambda(1+u)$ applies. In this coordinate the central summand is uniform in $p^a R_m$. Write $l=\min(a,r)$. Modulo $p^l$ the other summand is
$$
                   \bar D-D=-2\lambda e_m(x_g,y_g).
$$
The Weil pairing of two uniform independent vectors is a uniform-unit multiple of their determinant in a fixed basis. Its vanishing probability modulo $p^l$, conditioning on the common divisibility of the first vector by $p^i$, is
$$
     \sum_{i=0}^{l-1}(1-p^{-2})p^{-2i}p^{-(l-i)}+p^{-2l}
                    = p^{-l}\big(1+p^{-1}-p^{-1-l}\big).
$$
When it vanishes, the center supplies the remaining factor $p^{l-r}$. This proves (7).

Sum first over the possible $h$ in (6) with weights $p^{-h}$. This summation and the corresponding joint summations for any fixed finite set of primes give natural densities: the omitted tail at a given $p$ is bounded in upper density by the cyclotomic condition $s\equiv1\bmod p^H$, tending to zero as $H$ grows. Hence they preserve the independence from Section 3. With $x=1/p$, the result for (1) is $A_{p,\delta}=\mathbf E_T[x^{j_0}F(a)]$, where
$$
 \begin{split}
  F(a)&=\sum_{r\ge1}x^{r-1}
                \big(1-x^r(1+x-x^{1+\min(a,r)})\big)\\
      &=1+\frac{x^3(1-x^{3a})}{1-x^3}
                            +\frac{x^{3a+2}}{1-x^2}
        =\frac{1+x^{3a}x^2/(1+x)}{1-x^3}.
 \end{split}
$$
The norm-one group modulo $p^i$ has size $p^{i-1}(p-\epsilon)$ for $i\ge1$, by the two residue-field counts and the successive trace kernels. Thus ${\rm Pr}(a\ge i)=1/(p^{i-1}(p-\epsilon))$ and $\mathbf E_T[x^{n a}]=R_n$. For $\delta=1$, $j_0=3a$. Otherwise the three events $a>0,b>0,c>0$ are disjoint, with each valuation separately distributed as $a$. These two cases give (2). The expectation is positive in either case.

The two markings over $s$ give identical tests: $u,\delta$ are conjugated and the readings $t$ at the conjugate place are those for the conjugated arguments up to the common unit changing the index. Thus $N$ changes to a unit times $\bar N$, by its definition with ${\rm coeff}_\lambda$ and the rationality of $P_1,P_2$. This justifies counting the rational primes when the base condition is stable under conjugation.

## 5. One progression and more general open conditions

The following assertions are equivalent.

1. Only finitely many $p$ have finite usual $p$-primary for $A/\mathbf Q$.
2. There exists one invertible residue class modulo some integer multiple of three, equal to one modulo three, on which $Z_s^*=1$ for all sufficiently large prime $s$.
3. There exist a nonempty Frobenius condition in some finite Galois extension of $K$ and a fixed finitely generated subgroup $\Gamma\subset\overline{\mathbf Q}^{\,\times}$ such that $Z_s^*\in\Gamma_s$ for almost all primes subject to the condition. Here $\Gamma_s$ denotes the reductions lying in $\mathbf F_s^\times$, allowing arbitrary products in $\Gamma$ before reduction. A relative density-one interpretation suffices.

Indeed under the first assertion the integer table criterion puts all orders of $Z_s^*$ on one fixed finite set of primes. Moreover $Z_s$ is always a sixth power. The weight is invariant under the full $\mu_6$, by the corresponding invariance of $S_C$ in the ray sum (4) of the integer table, and the full weight has sum zero. On grouping $j$ into $\mu_6$-orbits, the sign from the product of the six units has total exponent zero. Now require $s\equiv7\bmod36$, and $s\equiv-1$ modulo every prime at least five in the finite set. These conditions define one invertible class. Since $v_2(s-1)=v_3(s-1)=1$, all the indicated orders on this class are one. This gives assertion 2, which implies assertion 3 by taking the trivial group and a cyclotomic condition. For the trivial group alone, (1) already gives the converse.

To prove the full converse, suppose infinitely many $p$ have $e_p<\infty$. Enlarge the fixed field in assertion 3 to a finite Galois field $F$ over $\mathbf Q$ containing the cubic field over $K$, all generators of $\Gamma$ and their conjugates. Fix one compatible automorphism over $K$ of $F$. We may enlarge $\Gamma$ by all its conjugates. For each sufficiently large one of these $p$, for every prescribed $j\ge1$, take $h\ge e_p+j$. By Section 3, in the field of the divisions together with $F$ one can prescribe that automorphism and $-1$ on $A[p^{h+1}]$. Adjoin also all $m$-th roots of the multiplicative generators, $m=p^h$. Lift to the compositum and take a power giving order prime to $p$ and preserving the two prescriptions. This is possible since both prescribed orders are prime to $p$. Call the resulting element $\tau$.

Over $F(A[p^{h+1}])$, the new radicals give an abelian extension. The center in Section 3 is the commutator subgroup of the relative group, so each of its elements lifts to an automorphism fixing those radicals. Multiplying $\tau$ by one of these lifts, make $N$ a unit by (5), since $u=-1$. The resulting Frobenius prescription fixes the action on the radicals, and $M'$ and $\bar\delta u-1$ are units for every $\delta$. Formula (3), valid also at a smaller depth than $v_p(s-1)$ by reduction, gives a residue of order $p^{h-e_p}$ modulo $(\mathbf F_s^\times)^m$.

As in [the deep quotient calculation, Section 4](../notes/2026-12-11-an-integral-square-at-eighty-nine-and-unbounded-orders-modulo-every-fixed-finitely-generated-group.md), $\Gamma_s\subset(\mathbf F_s^\times)^m$ on this prescription. In fact any product from the group has a root in the radical extension. This root reduces into an extension of degree prime to $p$ by the order of $\tau$ on that field. If the product itself reduces to the base field, the Frobenius ratio of the reduced root lies in the base $\mu_m$ and has prime-to-$p$ order, hence is one. This argument works at every reduction place by including the conjugates. Chebotarev therefore gives positive relative density with order in $\mathbf F_s^\times/\Gamma_s$ divisible by $p^j$. This contradicts assertion 3 and proves the equivalences.

The progression criterion requires ruling out an identity on even a single open class where the known finite set of prime divisors has been removed. Independence in (1) concerns finite lists of study primes and does not by itself prove that infinitely many factors $p^{-e_p}$ are nonzero.
