# R1815 — One compatible quadratic on all tame directions in the ramified test and two coordinates sufficient after any prescribed tail

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-compatible-quadratic-on-all-tame-directions-in-the-ramified-test-and-two-coordinates-sufficient-after-any-prescribed-tail.md)。以下保留全部证明正文。

# One compatible quadratic on all tame directions in the ramified test and two coordinates sufficient after any prescribed tail

Take $p\equiv71\bmod120$ sufficiently large, $F=\mathbf Q(\sqrt{-p})$ and $E=E_{225}$. Use the actual mixed trace, the [ramified comparison](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md) and [both local coordinates](../notes/2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md). Let $\mathcal P$ be all good primes $q\ne p$ split in $F$ with $p\mid q-1$ and $p\nmid a_q(E)-2$. Normalize the wild character through $\operatorname{Pic}(O_p)$ once, and at every $q$ choose one nonzero additive character $u_q$ through $\operatorname{Pic}(O_q)$ as in [the rational fiber construction](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md). In particular these choices are made before choosing the support. We work with the space of finitely supported slope vectors
$$
               \mathcal V=\bigoplus_{q\in\mathcal P}\mathbf F_p .
$$
For a finite set $S$ containing the support of $s$ put $m=\prod_{q\in S}q$. Let $D_s/F$ be the degree-$p$ field for $\chi_0+\sum_q s_q u_q$, and put
$$
          P_{S,s}=\operatorname{Tr}_{F[pm]/D_s}Y[pm],\qquad
                      e_S=\prod_{q\in S}(a_q(E)-2)\bmod p .
$$
These are traces from the entire indicated ring class field, with the same compatible old marking.

Use a common local parameter $T$ as in the two-coordinate result, and let $a_j(P)$ be the coefficient at degree $j$ modulo $p\mathfrak m$ of $\log_E([p+1]P)$ in this parameter. Put
$$
        Q(s)=a_3(P_{S,s})/e_S,\qquad
        L(s)=(a_3(P_{S,s})-a_{p+2}(P_{S,s}))/e_S.                  \tag{1}
$$
These functions on $\mathcal V$ are **independent of $S$**. On every finite set of variables $Q$ has total degree at most two and $L$ has degree at most one. Thus there is just one system of coefficients for all finite supports together, possibly with infinitely many nonzero entries. The two tests detect exactly the same local obstruction as [the six-dimensional quotient](../notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md) upon varying the slopes.

At each such $p$ there is the following dichotomy.

* Either every trace passes the local divisibility by two differences in the trace kernel.
* Or there is a fixed set $B\subset\mathcal P$ of size at most two with this property. Prescribe **arbitrarily** every other slope, of finite support disjoint from $B$. Then at least a proportion $1-2/(p-1)$ of assignments of nonzero slopes on $B$ give a failure of the local divisibility. The conclusion holds for the actual traces of exact conductor including every prescribed nonzero slope. Over all assignments on $B$ including zero the lower bound is $1-2/p$. If $L$ is nonzero the same assertions hold with at most one prime and with the numerators two in the loss replaced by one.

The second alternative implies $\Sha(E/\mathbf Q)[p^\infty]=0$. In particular for this test an unrestricted number of tame primes cannot give the first failure if there is no failure on supports of size at most two. Conversely, in the second alternative one can choose exact conductors with arbitrarily many additional primes and prescribe all their nonzero slopes.

## Independence of the auxiliary set

Fix a place above $p$ in the full algebraic closure. Every tame additive character is trivial on the decomposition group there: it is unramified and the Frobenius ideal has order at most two in the corresponding ring class group. Consequently the restrictions of all the normalized characters are identical there. The completions of the $D_s$ coincide inside this closure with the same generator; in particular we can use a common reflection and parameter. The logarithms have trace zero and order at least three by the wild calculation. For each, $a_1=a_2=a_{p+1}=0$ by the trace identity in the two-coordinate result. Its formula (6) shows that both $a_3$ and $a_{p+2}$ are invariant under every translate. This applies even when the translates of the points themselves differ. After a translation the point can be made anti-invariant for the chosen reflection, so the two coefficients give the indicated full local test.

For $l\in\mathcal P$ outside $S$, hold $s_l=0$. Transitivity and the split Hecke relation give
$$
      P_{S\cup\{l\},s}
                =(a_l(E)-\Phi_l-\Phi_l^{-1})P_{S,s},
$$
up to the harmless common translation from choosing representatives. Here $\Phi_l$ is the Artin element of a prime above $l$ acting on $D_s$. Indeed the missing two horizontal neighbors are the two inverse Frobenius translates; the other $l-1$ neighbors are the entire conductor-raising trace, as the unit group is unchanged. After localization the two translates preserve both coefficients. Thus the two coefficients scale by exactly $a_l(E)-2\bmod p$, a unit. This proves the assertion under enlargement, hence under arbitrary comparison by taking a union.

For fixed $S$, formula (6) of the two-coordinate comparison gives a quadratic in $\sum s_q u_q(h)$ and the difference gives only an affine linear function. The input coefficients may first be read over an unramified extension. The output values are in $\mathbf F_p$ by the common completion. Since $2<p$, polynomial interpolation puts every coefficient over $\mathbf F_p$ and also makes the coefficients on any two supports compatible. Explicitly the coefficient of $s_qs_{q'}$ for $q\ne q'$ in $Q$ is
$$
                      Q(e_q+e_{q'})-Q(e_q)-Q(e_{q'})+Q(0)
$$
where $e_q$ now denotes the unit vector, and the square coefficient is $(Q(e_q)+Q(-e_q)-2Q(0))/2$. Thus there is no need to choose origins at more complicated conductors to recover them.

## The fixed set of one or two primes

If $L$ is nonzero take a nonzero monomial of maximal total degree in $L$. Otherwise if $Q$ is nonzero take one of maximal degree there. Let $B$ consist of its variables. After fixing all other variables at arbitrary values with finite support, this monomial retains its original coefficient: any other monomial contributing to it would have higher total degree. The resulting polynomial is nonzero of degree at most $d$, with $d\le1$ or $d\le2$ respectively. It has zero proportion at most $d/|A|$ on $A^{|B|}$ for $A=\mathbf F_p^\times$ or $\mathbf F_p$, by the polynomial zero bound. For completeness write it as a polynomial of degree $j$ in the last variable. The leading coefficient has degree at most $d-j$, so induction gives exceptional proportion at most $(d-j)/|A|$ before the last variable, and otherwise at most $j$ roots remain. For a nonzero constant take the empty set and the single empty assignment. Since the tame inertia at each prime is independent, nonzero assignments give precisely the asserted local conductors, and distinct vectors give distinct fields by the fixed normalization on wild inertia.

The local implication uses the actual wild Kummer descent and the rank two of the original curve. The polynomial argument makes no assertion forcing either polynomial to be nonzero. Establishing that for infinitely many primes in this progression remains open.
