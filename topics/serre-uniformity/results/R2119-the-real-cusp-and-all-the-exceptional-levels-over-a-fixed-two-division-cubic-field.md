# The real cusp, the original two-division field, and all the exceptional levels of a nonintegral curve

Let $E/\mathbf Q$ be non-CM with $J=j(E)$, $H=h(J)$, $D=\operatorname{den}J$, and $L_\infty=\log\max(1,|J|)$, so $H=\log D+L_\infty$. For a nonempty finite set of actual exceptional primes $p>37$, choose any attained nonsplit Cartan-normalizer depths $a_p\ge1$ on this same curve and put $N=\prod p^{a_p}$. The three nonzero points of $E[2]$ are conjugate by the [original rational-isogeny exclusion](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). Let $F$ be the cubic field of definition of one of them. All constants in this statement are effective.

**Theorem.** For each fixed isomorphism class of $F$,
$$
        L_\infty\ll_F \left(1+\frac{H}{N}\right)\log(2N).       \tag{1}
$$
Consequently, given $F$ and any $\alpha>0$, the entire product $N$ is uniformly bounded on curves with $L_\infty\ge\alpha H$. There is no restriction on the number, size or variation of the primes in the denominator. The Cartan quadratic fields may vary. In particular this gives a uniform first-layer bound also for nonintegral $J$. For each fixed cubic field there are infinitely many distinct nonintegral rational invariants realized by non-CM curves with this two-division field and $L_\infty/H\ge2/3-o(1)$, as shown in §4.

For nonintegral $J$, and also for all sufficiently large attained $N$ at a fixed $F$, the stronger estimate is
$$
                 \frac{L_\infty}{H}\ll_F \frac{\log(2N)}{N}.    \tag{2}
$$
There is no degree-of-compositum factor in this estimate. The estimates address approximation to the real cusp on original curves. When $J$ stays in a bounded real interval and $D$ grows, (1) alone does not exclude an isolated exceptional prime.

## 1. Removing the whole exceptional level at every denominator prime

Recall the exact invariant cubic from [the original regulator theorem](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md), §§1–2. With $b$ the signed sixth-power-free representative of $-1728\Delta_E$, choose the rational marked point $(x,y)$ on $y^2=x^3+b$ obtained by scaling $(c_4,c_6)$. Write $X=t^2 x,\ Y=t^3y$ with $t>0$ its denominator parameter and $X,Y$ integral. Put
$$
 k=bt^6,\qquad g(Z)=Z^3-3XZ+2Y,\qquad
 \theta\text{ a root of }g,\qquad \gamma=g'(\theta).
$$
Then $Y^2=X^3+k,\ J=-1728X^3/k,\ F=\mathbf Q(\theta)$,
$|N_{F/\mathbf Q}\gamma|=108|k|$, and $\log(2|k|)\ll H+\log(2\Delta_F)$, where $\Delta_F=|\operatorname{disc}F|$. In particular
$$
 h(\gamma)\ll H+\log(2\Delta_F).                                 \tag{3}
$$
Indeed the identities bound $\log(2+|X|+|Y|)$ by the right side, and the roots of the monic polynomial and their derivatives have the same logarithmic bound.

At a true pole $q\mid D$, put $d_q=-v_qJ$. The [full-depth Tate input](R2118-full-depth-inertia-and-principal-ideals.md) gives $p^{a_p}\mid d_q$ for every chosen slot, hence $N\mid d_q$. Each original pole satisfies $q\equiv\pm1\bmod p^{a_p}$ in each slot and $q\ge2p-1$, since $q$ and $p$ are odd (the good-at-small-denominator conclusion also excludes $q=2$). In particular $q>3$ and $d_q\ge41$. Equivalently these assertions follow by intersecting the Tate line stabilizer with the nonsplit normalizer: the unipotent inertia has to be trivial at the attained level, and the Frobenius ratio in a line-preserving normalizer is $1$ or $-1$. A pole at the coefficient prime itself is excluded by the residual ordinary Tate characters.

If $q\nmid t$, then $v_qJ=3v_qx-v_qb\ge-5$, contradiction. Thus $q\mid t$, both $X,Y$ are $q$-units and $v_qk=d_q$. In the residue field, $r=Y/X$ obeys $r^2=X,\ r^3=Y$, and
$$
                  g(Z)\equiv (Z-r)^2(Z+2r)\pmod q.
$$
Fix a place of the splitting field above $q$ with $v(q)=1$. The two differences between a lift of the simple root and one of the double root's two lifts are units. The remaining difference has valuation $d_q/2$, by the discriminant identity. For every place $\mathfrak q$ of $F$ over $q$ the integral valuation $v_{\mathfrak q}(\gamma)$ is therefore either zero or $e(\mathfrak q/q)d_q/2$. Both are multiples of the **odd** integer $N$. This also treats $q\mid \Delta_F$ and odd $d_q$, when an integral positive valuation requires even ramification index.

At $q\ge5$ away from $D$, the identity $6v_qt=v_q(1728)-v_qb-v_qJ$ whenever $q\mid t$ excludes $q\mid t$. For $q\nmid\Delta_F$ here, potential good reduction and trivial 2-torsion inertia imply $6\mid v_q\Delta_E$, by §1 of the regulator theorem, hence $q\nmid b$. For the other nonpole $q\ge5$ one has $v_qk\le5$. At 2,3, both nonpoles, $v_2t\le1,\ v_3t=0$, and $v_2(108k)\le13,\ v_3(108k)\le8$. Thus there are integral ideals with disjoint support such that
$$
       (\gamma)=\mathfrak c\,\mathfrak a^N,\qquad
       \operatorname{supp}N\mathfrak a\subset\{q:q\mid D\},
       \quad \operatorname{supp}N\mathfrak c\subset\{q:q\mid6\Delta_F,\ q\nmid D\},
       \quad \log N\mathfrak c\ll \log(2\Delta_F).                \tag{4}
$$
Here and below $N\mathfrak c$ denotes the absolute ideal norm. The bound uses the norm of $\gamma$ at the remaining primes, so that the exponents cause no dependence on $D$.

## 2. One small variable in a complex logarithm

Put $h=h_F,\ R=1+R_F,\ B_F=\log(2\Delta_F)$. The rank $r$ of the true unit group is one or two. Choose fundamental units $\varepsilon_1,\ldots,\varepsilon_r$ with $\prod_i\max(1,h(\varepsilon_i))\ll R$; in this formula $h(\cdot)$ denotes absolute logarithmic Weil height. Here is one direct justification. Give the logarithmic unit hyperplane its Euclidean metric with the complex coordinate doubled. The unit lattice has covolume comparable to $R_F$ and effective absolute positive minimum in degree three. In rank two take a shortest primitive vector and a complementary basis vector with parallel component reduced to at most half the shortest length. Its perpendicular component is the covolume divided by the shortest length. The shortest length squared is $O(R)$ by Minkowski. Thus the product of the basis lengths is $O(R)$; the rank-one case is immediate. Log norm and unit height are comparable on this hyperplane.

Choose $c$ generating $\mathfrak c^h$. Multiplication by a unit moves its log vector, after subtracting its mean, into a fundamental parallelepiped of diameter $O(R)$. Its coordinate sum is $h\log N\mathfrak c$. The generator is integral, hence
$$
              \max(1,h(c))\ll h B_F+R.                            \tag{5}
$$
Let $\beta_0$ generate $\mathfrak a^h$. The quotient $\gamma^h/(c\beta_0^N)$ is a unit. Divide its exponents in the fundamental basis by $N$, placing the quotients in $\beta$ and the remainders in $b_i$. We obtain a single equality
$$
       \gamma^h=\xi\,c\,\beta^N\prod_i\varepsilon_i^{b_i},
       \qquad 0\le b_i<N,\qquad \xi\in\mu(F).
                                                                    \tag{6}
$$
In particular $N h(\beta)=h(\beta^N)$, so subadditivity of height, (3), (5), and $\sum h(\varepsilon_i)\ll R$ give
$$
       \max(1,h(\beta))\ll R+\frac{h(H+B_F)}{N}.                 \tag{7}
$$
Thus all exponents applied to the possibly varying algebraic numbers have size $O(N)$, including the unit exponents. Neither the class number nor an archimedean estimate for a generator of $\mathfrak a$ has been silently absorbed into those exponents.

Order the three conjugate roots with $\theta_2,\theta_3$ the closest pair in $\mathbf C$, write $\sigma_i(\theta)=\theta_i$, and put $\eta=\sigma_2(\gamma)/\sigma_3(\gamma)$. The two other root distances are comparable and $\gg |X|^{1/2}$. The identity for the discriminant gives
$$
     0<|1+\eta|=\frac{|\theta_3-\theta_2|}{|\theta_3-\theta_1|}
             \ll\frac{\sqrt{|k|}}{|X|^{3/2}}
             =\frac{\sqrt{1728}}{\sqrt{|J|}}\cdot O(1).         \tag{8}
$$
If $\eta$ is a root of unity, its degree is at most six and $\eta\ne-1$, so (8) bounds $L_\infty$ absolutely. Otherwise $\eta^{2h}\ne1$. The only roots of unity in a cubic field are $\pm1$; applying $\sigma_2/\sigma_3$ to (6) and then squaring gives $\eta^{2h}$ as a product of ratios of conjugates of $c,\beta,\varepsilon_i$ with exponents at most $2N$. They lie in the common splitting field of degree at most six. The published complex Baker–Wüstholz bound, in the exact form explained in §2 of the regulator theorem, now yields
$$
 -\log |1-\eta^{2h}|
 \ll R(hB_F+R)\left(R+\frac{h(H+B_F)}{N}\right)\log(2N).       \tag{9}
$$
For precision, discard arguments equal to one. Take principal logarithms of the remaining ratios and add a multiple $O(N)$ of $2\log(-1)$ to give the logarithm near zero of their product when that product is near one. The form is nonzero. There are at most five logarithms, including that of $-1$, and the degree is at most six. Each modified height is $O(\max(1,h(\cdot)))$ for the indicated original generator; their product has the stated bound by (5) and (7). The complementary case in which the product is bounded away from one satisfies (9) immediately.

When $|1+\eta|\le1/(4h)$, the factorization at $-1$ gives $|1-\eta^{2h}|\ll h|1+\eta|$ with an absolute constant. In the other case (8) already implies $L_\infty\ll\log(2h)$. We have proved the uniform estimate
$$
 L_\infty\ll \log(2h)+
 R(hB_F+R)\left(R+\frac{h(H+B_F)}{N}\right)\log(2N).           \tag{10}
$$
In particular (1) follows, with no hypothesis of integral $J$.

## 3. Actual uniformity and varying fields

For nonintegral $J$, choose any true pole $q$. The exact local assertions in §1 give both $N\mid d_q$ and $N\mid(q^2-1)$. Since $q^2-1$ is a positive integer, $q\ge\sqrt{N+1}$, and therefore
$$
                H\ge\log D\ge N\log q\ge\frac N2\log(N+1).
$$
Dividing (1) by $H$ proves (2) directly, for every finite selection of attained levels on a nonintegral curve. In particular a fixed lower bound $\alpha$ for the real-place proportion bounds the entire $N$, with no condition on how the quadratic rotation fields intersect.

For completeness, the integral curves at a fixed $F$ have $H\ll_F1$ by the regulator theorem. If $d_T$ is the degree of the compositum of the actual quadratic rotation fields, [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $N\ll d_T(1+H+\log d_T)$. For every $\epsilon>0$, effectively $d_T\le2^{\omega(N)}\ll_\epsilon N^\epsilon$: the primes below $2^{1/\epsilon}$ cost a constant, and each remaining prime contributes at most $p^\epsilon$. With $\epsilon=1/4$, the displayed inequality bounds $N$ on the integral part as well. Thus all sufficiently large $N$ in a fixed $F$ must be nonintegral and satisfy (2). An effective bound on every finite selection bounds the full product of attained powers. For a single attained prime power $d_T=2$, so the same period estimate gives $H\gg N$ once $N$ is sufficiently large, even when the cubic field varies.

One may also read (10) when the original field varies. For a single attained $N=p^a$, assume first $\Delta_F\le N$. We have $H\gg N$ for sufficiently large $N$; in particular $H\gg B_F$. By the effective cubic class number and regulator bound $hR\ll\sqrt{\Delta_F}\log^2(2\Delta_F)$ used in §3 of the regulator theorem, (10) gives
$$
 \frac{L_\infty}{H}
       \ll \frac{\Delta_F^{3/2}\log^8(2\Delta_F N)}{N}.          \tag{11}
$$
For example the constant-in-$H$ part of the product in (10) is $R^2(hB_F+R)\ll \Delta_F^{3/2}\log^7(2\Delta_F)$; the coefficient before $H/N$ is $Rh(hB_F+R)\ll\Delta_F\log^5(2\Delta_F)$. If $L_\infty\ge\alpha H$, it follows that $\Delta_F\gg_{\alpha,\epsilon} N^{2/3-\epsilon}$ for each fixed $\epsilon>0$, also when $\Delta_F>N$. This conclusion uses a true real-place hypothesis; it does not replace the earlier, stronger discriminant bounds when their hypotheses apply.

## 4. Infinitely many nonintegral inputs in each fixed field

Choose an integral primitive generator of $F$ with trace zero, for example $3\alpha-\operatorname{Tr}(\alpha)$ from any integral primitive $\alpha$. Write $f(Z)=Z^3+A Z+B$ for its separable minimal polynomial with roots $\theta_i$, and select a real one, $\theta_0$. For $s\in\mathbf Q$, consider the rational curve of elliptic curves
$$
    E_s:\quad y^2=\prod_{i=1}^3\bigl(x-\theta_i^2-s\theta_i\bigr).
$$
For $i,j,k$ distinct the difference of its $i,j$ roots is $(\theta_i-\theta_j)(s-\theta_k)$. Thus for rational $s$ the roots are distinct and conjugate and each generates the original cubic field up to conjugacy. At each of the three values $s=\theta_k$ precisely two roots collide simply, the third stays distinct, and the $j$-function has a pole of order two. Indeed its discriminant has a double zero and its $c_4$ is nonzero there by translation to a cubic with exactly one double root. There are no other poles: at infinity divide the roots by $s$ to see three distinct limiting roots and note that this common scaling preserves the geometric invariant. Hence $j(s)$ is a rational function of degree six, and $h(j(s))=6h(s)+O_f(1)$. The latter is the elementary height bound for a fixed pair of coprime degree-six homogeneous forms, using their nonzero resultant for the reverse inequality.

Take the rational convergents $s=a/b'$ to $\theta_0$. Their denominators $b'$ grow arbitrarily large, $h(s)=\log b'+O_f(1)$, and $|s-\theta_0|\le (b')^{-2}$. The double pole gives
$$
      L_\infty(j(s))\ge4\log b'-O_f(1),\qquad
      H(j(s))=6\log b'+O_f(1).
$$
Thus the heights are unbounded and the stated proportion holds. The integral-invariant theorem for $F$ cited in §1 bounds $H$ at $D=1$ even in the absence of any exceptional prime, so only finitely many of these invariants are integral. Rational CM invariants form a finite set; those too disappear after a finite initial portion. This realizes actual non-CM rational curves with a uniformly bounded exceptional product, without presupposing that any of those curves has a particular exceptional prime.

A fixed CM comparison at level six fixes the isomorphism class of $F$ on the non-CM side by its 2-torsion module isomorphism. Hence (1)–(2) also apply there. The four fixed rank-one Mordell parametrizations already have separate archimedean bounds from elliptic logarithms on their generators. The new one-parameter examples above range over the fixed two-division field without fixing a Mordell sextic twist. The remaining regime includes denominators with $\log D/H\to1$.

## 5. Exact comparison with the earlier fixed-field bounds

The [earlier full-depth comparison with the same CM curve](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md) already bounds, by a power of $6DU$, the product of all original levels except simultaneous $E[2P]\simeq A[2P]$ comparisons with the same rational CM curve. Here its $D$ is the discriminant of the two-division sign field and $U$ is the positive nontriple contact support. Both are fixed when the present cubic field $F$ is fixed: outside 2 and 3, a positive nontriple contact gives genuine three-cycle inertia in $E[2]$, and conversely its cubic ramification support determines these primes. The sign is determined by the normal closure of $F$. The earlier integral bound likewise already treats all levels at integral $J$.

Thus the fixed-$F$ uniformity conclusion here is not a new removal of those previously detected levels. After their removal, the earlier theorem leaves $K=k=\mathbf Q(\sqrt{-3})$ with the two cubic CM parameters determined by $E[2]$, or the fixed same-CM two-torsion comparisons for $d=11,19,43,67,163$. Formulae (1)–(2) apply to those actual remaining levels as well, without an elliptic rank hypothesis or a fixed sextic twist. The already registered archimedean estimates on the four fixed rank-one Mordell parametrizations are not counted again. In the $M$ cases the two-division cubic field fixes the Cardano Kummer class; it does not fix the cube class of the entire $J$ or a single Mordell sextic twist. The unrestricted finite-real-region regime still remains. The separate explicit estimate (10) retains all field dependence when $F$ varies.


The closer predecessor [R1300, (HM.1)](R1300-original-archimedean-height-and-weighted-Fermat-cusp-denominators.md) already gives
$$
 2p\log B\le h(J)\le(2p+C\log(2p))\log B
$$
on the five fixed same-CM two-division fields $d=11,19,43,67,163$, under its original $p\equiv1\pmod3$ and strict marked-comparison hypotheses. It allows every original global scalar, not just cube $J$, and no fixed Mordell-rank hypothesis. Thus on that branch the single-prime real-place estimate $L_\infty/H\ll\log p/p$, and its positive-proportion exclusion, were already established. Its proof also uses a one-variable complex logarithm after extracting the genuine pole exponent. The present derivative-ideal argument removes the five-field/strict-marking restrictions, permits the $M$ cubic-field cases and the other prime congruence, and keeps the entire simultaneous attained product $N$ and explicit varying-field costs. Only those changes in quantifiers are counted as new.
