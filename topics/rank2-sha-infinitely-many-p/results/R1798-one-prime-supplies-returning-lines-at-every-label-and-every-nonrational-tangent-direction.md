# R1798 — One prime supplies returning lines at every label and every nonrational tangent direction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-prime-supplies-returning-lines-at-every-label-and-every-nonrational-tangent-direction.md)。以下保留全部证明正文。

# One prime supplies returning lines at every label and every nonrational tangent direction

Use the notation of [the rational supersingular fiber](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md) for $E_{225}$ and $p\equiv71\bmod120$ sufficiently large. A returning line at $V$ means a noneigenline $C\subset V[q]$ for which the quotient, with its old cyclic marking, is geometrically isomorphic to the original marked $V$. It gives an actual degree-$q$ self-isogeny after the terminal identification. Its disk map at $x_V$ has parameters $\lambda,d$ in [the central commutator formula](../notes/2026-12-10-the-central-commutator-in-degree-p-plus-two-on-the-actual-supersingular-disks.md) when the pullback has both diagonal entries one.

For each fixed $p$ a positive-density set of primes $q$ has all these properties:
$$
 q\equiv1\bmod p,\qquad v_p(q-1)=1,\qquad
          q\text{ split in }F=\mathbf Q(\sqrt{-p})
           \text{ and }K=\mathbf Q(\sqrt{-3}),\qquad
                    p\nmid a_q(E)-2 .
$$
At **every** source $V$ and for **each** old class logarithm label in $\mathbf F_p$ there are returning lines with
$$
         \lambda=\lambda_0(V)\,\zeta
             \qquad(\zeta\in\mu_{p+1}\setminus\{1,-1\}),            \tag{1}
$$
where $\lambda_0(V)\ne0$ is a fixed rational-direction parameter at that source, independent of the label. For each displayed $\lambda$ we can attain $p$ distinct values of $d$ in one affine $\mathbf F_p$-line. All lines are at the same $q$. The property of covering the labels is unaffected by changing the origin or the nonzero logarithm used to name them. No bound on the least such $q$ is asserted.

## Rotations and conjugations

Write $\pi=\sqrt{-p}$ for Frobenius and use the transported $i_V$ of the commutator proof. For each $\zeta$ choose $W_\zeta=c+d i_V$ with rational integral $c,d$ and $c^2+d^2$ prime to $p$. We choose the reductions so that conjugating $\pi$ by $W_\zeta$ multiplies its de Rham upper entry by $\zeta$. Indeed the two diagonal entries of $W_\zeta^*$ are conjugates in $\mathbf F_{p^2}$ and the ratio, in the order dictated by pullback, runs through the full norm-one group. This follows directly from the cyclic multiplicative group of $\mathbf F_{p^2}$. Put $\Pi_\zeta=W_\zeta\pi W_\zeta^{-1}$. Its square is $-p$, and it does not commute with $\pi$: a commuting square root of $-p$ in the quadratic centralizer would have to be $\pm\pi$.

We will also conjugate each $\Pi_\zeta$ by a common list
$$
           w_{js}=1+c_{js}\pi,\qquad
                c_{js}\equiv s\bmod p,\qquad (j,s)\in\mathbf F_p^2 .
$$
Choose these integers so that $\rho_{js}=w_{js}/\bar w_{js}$ are independent modulo $p$-th powers even over $L(\mu_p)$, $L=FK$. For this take a separate odd split prime of $F$ away from $6pN$ for each index. At one of its two places require $1+c_{js}\pi$ to have valuation one by the linear congruence modulo the square; at the other it is then a unit. Take every other $c$ zero modulo this prime. The simultaneous choice follows by CRT, and the indicated valuations give independence since there is no ramification there in $L(\mu_p)/F$.

Let $M$ be a single integer prime to $p$, divisible by $N$, making
$$
       M w_{js}\Pi_\zeta w_{js}^{-1},\qquad M\Pi_\zeta
$$
integral endomorphisms divisible by $N$ for all sources and choices. All the denominators to clear are prime to $p$. Enlarge $M$ by fixed factors away from $p$ when convenient.

## The prime choice with independent relative labels

Choose $b_0$ divisible by $2M$ with $p\nmid b_0$. We require a generator of the prime of $F$ over $q$ of the form
$$
          a+b\pi\equiv(1+b_0\pi)^2\bmod 2Mp^2 O .
                                                                    \tag{2}
$$
Thus $a,b$ are integers, $M\mid b$, $a\equiv1\bmod p$ and $b\equiv2b_0\bmod p$. Its norm is $q=a^2+pb^2\equiv1+2pb_0^2\bmod p^2$.

Here are the simultaneous Chebotarev details. In $K$ choose a $p$-unit $\eta$ of norm one with $\bar\eta_{\rm res}^2\notin\mu_6$ in the residue field, where the subscript denotes reduction. This is possible by lifting a quotient of conjugates, taking it a unit also at the primes of $2M$ by approximation. Use the ray class of the principal element $(1+b_0\pi)\eta$ in $L$, for modulus $2Mp^2$ (one may include other fixed old factors using CRT). Both factors are units at this modulus. A degree-one prime in this ray has a generator congruent to that element at the modulus. Taking its norm to $F$ gives (2). Its norm to $K$ gives a generator congruent to $\eta^2\bmod p$ because $1+pb_0^2\equiv1\bmod p$. The CM Frobenius of $E$ is a unit multiple of this latter generator or its conjugate. Since the only global units of $K$ are $\mu_6$, it cannot reduce to one. Its norm reduces to one, so its trace cannot reduce to two.

The ray condition is trivial on $L(\mu_p)$ by the norm congruence. Over $L(\mu_p)$ adjoin $p$-th roots of the $\rho_{js}$. Kummer theory gives the full independent group. This extension is Galois over $L$ and is disjoint over $L(\mu_p)$ from the compositum of that cyclotomic field with the ray field. Indeed the cyclotomic action on the Kummer group is scalar by the nontrivial cyclotomic character on $\operatorname{Gal}(L(\mu_p)/L)$, since every radicand is in $L$. Thus the entire Kummer group is generated by commutators, and any abelian subextension over $L$ is contained in $L(\mu_p)$. Here $p$ is sufficiently large as $[L:\mathbf Q]=4$.

We may therefore prescribe the $p$-th power residue symbols of the $\rho_{js}$ at that prime to be $\zeta_p^j$ simultaneously, with a fixed primitive $\zeta_p$. Chebotarev gives positive density, choosing a prime above the degree-one prime to specify the Frobenius representative. Dropping all higher residue degrees does not affect the prime ideal density. Equivalently apply Chebotarev in a normal closure over $\mathbf Q$ and take primes inducing the chosen restriction; the finite union of allowed rational conjugacy classes has positive density. Discard also all primes dividing the finite collection of denominators, norms of the $w_{js}$ and reduced norms of nonzero commutators $[\pi,\Pi_\zeta]_{\rm add}=\pi\Pi_\zeta-\Pi_\zeta\pi$. For the labeling of the two eigenvalues use the place in (2). The logarithm given by $x\mapsto x^{(q-1)/p}$ with that identification of $\mu_p$ now sends the ratio of the two eigenvalues of $w_{js}$ to $j$. Reversing the ordering changes all signs together.

## Actual isogenies with these data

For each $V$ take the degree-$q$ endomorphisms
$$
       \beta_\zeta=a+b\Pi_\zeta,\qquad
       \beta_{\zeta,js}=w_{js}\beta_\zeta w_{js}^{-1}.
$$
The integrality and level conditions follow from (2) and the definition of $M$. They act by the scalar $a$ on the old level, a unit there. On de Rham cohomology the diagonal entries are one, and their common parameter for fixed $\zeta$ is as in (1) with $\lambda_0(V)$ the parameter of the rational direction $1+2b_0\pi$. The kernel of $\beta_\zeta$ is not a Frobenius eigenline. Indeed $b$ is invertible modulo $q$ (otherwise $q$ would divide both $a,b$), and an eigenline in the kernel would be invariant by $\Pi_\zeta$ as well. The additive commutator would kill it, contrary to the norm exclusion. The same holds after conjugation by $w_{js}$.

The new kernel line is the image of the old one under $w_{js}$ on $q$-torsion. Thus **at the same source** its coordinate is the coordinate of the initial line plus $j$, by the ratio rule in the rational-fiber proof. No choice of independent offsets at different old sources is involved. For this fixed $j$, as $s$ varies, the change of the Laurent parameter $d$ is
$$
            -2s\big(\lambda_1^p\lambda-\lambda^p\lambda_1\big),
$$
where $\lambda_1$ is the parameter of $1+\pi$ on the underlying deformation disk. This follows from the central commutator formula since $\lambda_{w_{js}}=s\lambda_1$. It gives $p$ different values because $\lambda/\lambda_1=2b_0\zeta\notin\mathbf F_p$. Different resulting disk maps with the same marking have distinct kernel lines. Indeed the only automorphisms of the terminal marked curve are the ineffective signs, since $4,9\mid N$. This proves all the assertions. The construction specifies a subset of actual terms at one prime. It does not give the right to discard the other terms in the prescribed moment.
