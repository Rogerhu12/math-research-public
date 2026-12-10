# Full original rotation support at almost every squarefree auxiliary level below the original prime

**Proved.** Keep the non-CM curve, exceptional $p>37$, invariant $J$, torus $T$ of order $n=p+1$, allowed orders and marked-point convention of [the leading fractions theorem](R2119-a-single-original-prime-forces-full-rotation-support-at-almost-every-small-auxiliary-cm-level.md). Fix any $0<\delta<1$. Allow **all** odd squarefree $d$ such that
$$
              d\le p^{1-\delta},\qquad (d,n)=1,\qquad
                               pd\equiv3\bmod4 .
$$
Use the entire projective marking at every prime of $pd$, with $D=pd$, $k=\mathbf Q(\sqrt{-D})$ and the conductor-$(\sqrt{-D})$ CM system on $X_0(D^2)$. Then for each $\epsilon>0$, all but $O_{\delta,\epsilon}(p^\epsilon)$ such $d$ have every allowed $p$-rotation on the marked point at every coefficient embedding. No condition is imposed on the actual image at the primes dividing $d$ or on $J$.

In particular for **prime** auxiliary levels the coprimality restriction can be dropped by adding at most $\omega(n)$ exceptions. One may also prescribe a squarefree divisor of $d$ coprime to $2n$, with the same absolute count of exceptions. The gain from $1/3$ to $1-\delta$ uses a uniform bound for pairwise intersections of sets of labels, even when the denominators have large common divisors.

## 1. The simultaneous orbit over the original cyclotomic field

At each $l\mid D$ prescribe the ramified residue symbol modulo $l$ as in §1 of the leading fractions theorem. The product gives $-1$ on $-1$ and restricts to $\chi_{-D}$ on rational units. All $h=h(k)$ extensions of the prescribed character on principal ideals give the indicated weight-two forms, with finite type at each $l$ the same quartic type depending only on $l\bmod4$. The only issue for independence from the $p$-rotations is the larger genus group. We detail that step.

Write $\psi$ for an extension and $U=k(\zeta_n,\zeta_h)$. Here $h\ll\sqrt D\log(2D)<p$ for large $p$ in terms of $\delta$. The inversion argument in §1 there again shows that the annihilator of the image of $G_U$ under $\sigma\mapsto\psi^\sigma/\psi$ is a subgroup of the two-torsion of the class group. This two-torsion is freely generated over $\mathbf F_2$ by the ramified ideals $\mathfrak l$ for $l\mid d$. Indeed genus theory gives dimension $\omega(d)$ and no nonempty subproduct is principal, since its norm is a squarefree integer in $(1,d]$ whereas every nonrational integer of $k$ has norm at least $D/4$.

For a class $[\mathfrak l]$, represent it by $\mathfrak a=(x)\mathfrak l$ prime to $D$. Then
$$
                  \psi(\mathfrak a)^2=x^2 l^*,\qquad
                          l^*=(-1/l)l.
$$
In the principal multiplier of $x^2l$, the sign at $l$ is the Legendre symbol of $-1/(D/l)$, and the signs at $r\mid D/l$ are $(l/r)$. Reciprocity and $D\equiv3\bmod4$ give their product $(-1/l)$. The radicals $\sqrt{l^*}$, $l\mid d$, are independent over $k(\zeta_n)$. In fact the field they generate together with $k$ is multiquadratic, with independent square classes for every prime of $D$, and each nontrivial quadratic subfield ramifies at some prime of $D$ coprime to $n$. Thus the choices of signs of the values at the two-torsion classes are all realized over $k(\zeta_n)$. Over $U$ the image is a subgroup of the full dual class group, and its cosets are distinguished precisely by restriction to its annihilator. The sign choices therefore meet every coset. Composing with $G_U$ supplies every twist within each coset since $G_U$ fixes all values of class characters. As in the prime case this proves that the forms constitute one rational orbit of degree $h$, still transitive over $\mathbf Q(\zeta_n)$.

## 2. Bounds for individual auxiliary levels

Fix an allowed order $m$. At each $d$ missing this order use $\mathcal A_d$ of §2 of the leading fractions theorem. Uniformly,
$$
                 |\mathcal A_d|\ge (pd)^{1/2-o(1)}.                \tag{1}
$$
Indeed the inverse Euler factors at primes of $6D$ in that proof now have at most $4^{\omega(6D)}=D^{o(1)}$ terms with multiplicity, the absolute series at $3/4$ costs at most $D^{o(1)}$, and the value of the multiplier at one is at least $D^{-o(1)}$. This preserves the power saving in the Burgess calculation with its indicated truncation, and the remaining divisor and Siegel losses are unchanged.

The local bounds of §§3–4 there apply with the following modifications. At all auxiliary primes insert simultaneously the commuting integral filters
$$
                     \prod_{l\mid d}\left(l-\sum_{u\in U_l}u\right).
$$
Their total coefficient mass is at most $2^{\omega(d)}d$, polynomial in $p$. Only terms prime to $d$ survive, scaled by $d$, and we have $4a<p$ and $4d<2p-2$ once $p$ is large. Every order and denominator used in the good-pole computation is prime to $q\ge2p-1$. At infinity use that computation of periods when $\log^+|J|\ge p^{1-\delta/4}$. Both the mean decay exponent and $a t$ at the selected norms are now at least
$$
                p^{1-\delta/4}D^{-1/2-o(1)}
                                \ge p^{\delta/4-o(1)}.
$$
This still dominates the exponent from class-by-class reciprocity and all polynomial losses. Thus (3) and (4) there hold with the same label $ra/d$ and this new threshold.

In particular for **any subset** of pairs $(a,d)$ with distinct $a/d\bmod p$, the norm comparison (5) there gives
$$
        \sum_{(a,d)\text{ selected}} a/d \ \le\ p^{1+o(1)}.          \tag{2}
$$
The height term in its numerator is at least $p^{1-o(1)}$ by the same original height bound. Distinctness need only hold on the selected set, since every unselected conjugate has the polynomial upper bound at infinity and is integral at finite places.


## 3. Collisions with noncoprime denominators

In a dyadic interval $X\le d<2X$ put $Y=\sqrt{pX}$ and write $b$ for the number of offending $d$ for this order. For each such $d$ let $I_d$ be the set of labels $a/d\bmod p$, $a\in\mathcal A_d$. It has size between $Yp^{-o(1)}$ and $O(Y)$ since the numerators are less than $p$. For distinct $d,d'$ put $g=(d,d')$. Each coincidence gives
$$
                     a d'-a'd=j p,\qquad
                    0<|j|\ll YX/p,\qquad g\mid j.
$$
The value zero is impossible since both fractions are reduced. There are $O(YX/(gp))$ possibilities, with no additive one because zero was omitted. For fixed $j$, the numerator $a$ lies in one residue class modulo $d/g$, and determines $a'$. Thus there are $O(1+Yg/X)=O(Yg/X)$ solutions per $j$, and
$$
                       |I_d\cap I_{d'}|\ll Y^2/p=X .
$$
Cauchy–Schwarz on the multiplicities gives, for $b>0$,
$$
 \left|\bigcup_d I_d\right|
       \ge\frac{b^2Y^2 p^{-o(1)}}{O(bY+b^2 X)} .
$$
Selecting one pair at each of these indices in (2), at cost $a/d\gg Y/X$ apiece, gives an upper bound $Y p^{o(1)}$ on this union. Hence
$$
                    \frac b{1+b\sqrt{X/p}}\le p^{o(1)} .
$$
Since $\sqrt{X/p}\le p^{-\delta/2}$, we have $b\le p^{o(1)}$. The dyadic intervals and all admissible orders together cost only $p^{o(1)}$. This proves the assertion including arbitrary overlaps of the auxiliary prime sets.
