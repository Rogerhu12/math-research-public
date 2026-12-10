# R1611 — Unweighted algebraic traces of the actual neighbors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md)。以下保留全部证明正文。

# Unweighted Frobenius traces of the actual neighbors and linear-length polynomials for every local digit

**Proved.** Keep the actual first Hecke orbit of the [all-prime point comparison](../notes/2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md) on the old Shimura curve of discriminant ten. Set $\chi=\chi_{-3}(p)$, $e=p-\chi$ and take $p$ sufficiently large. Use the transported old labels at the common reduction, the $e$ non-axis neighbors $y$ at split primes, all $e$ neighbors at inert primes. Write $\operatorname{tr}$ for the *average* over these neighbors, with no angular weights. Write $G=\log_C(\Phi_C-\Phi_C(x))$, with the full old projector, and $Z$ for the fixed horizontal parameter at the canonical center $x$. Thus $G=\sum H_jZ^j$ starts in degree seven. Choose **any** good algebraic uniformizer $T$ there with $T/Z$ of constant term one. We can take the fixed parameter with sixfold symmetry, but need no symmetry for the first formula. Write $G_{\le d}(T)$ for its characteristic-zero truncation in this uniformizer.

The following quotients are integral, with each denominator nonzero:
$$
 {\cal R}_{p,j}=
 \frac{\operatorname{tr}\!\left(T(y)^{n_j}G_{\le (2j+1)e+1}(T(y))\right)}
      {\operatorname{tr}\!\left(T(y)^{n_j+1}\right)},\qquad
              n_j=-\chi^j p^j,\quad j\ge1 .                         \tag{1}
$$
Let $\nu_p$ be the actual index of the marked local Heegner logarithm in the original finite lattice. Then
$$
      \min\{j+1,v_p{\cal R}_{p,j}\}=\min\{j+1,\nu_p\}.               \tag{2}
$$
In particular the **single unweighted algebraic** test
$$
 v_p\!\left(\operatorname{tr}
            (T(y)^{-\chi p}G_{\le e+1}(T(y)))\right)=1-\chi          \tag{3}
$$
is equivalent to $H_{1+e}$ being a unit and implies that $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$. The smaller truncation in (3) suffices. Thus the threshold in (3) is zero for the inverse powers at split primes and two for the positive powers at inert primes. No primitive roots of unity or choice of a generator of the first orbit occur in these tests. We give a second form for every digit using only polynomials of degree $O(pj)$, even for the weights in (1).

## Local estimates and the index

Use the strict tame parameter $w$ at the marked center, normalized so that $Z=w+O(w^{e+1})$. In this parameter the neighbors are exactly $\zeta w_0$, $\zeta\in\mu_e$, where $w_0^e=p\eta$ for an unramified unit $\eta$. These are the actual orbits, by the [split logarithm formula](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md) and [inert parameter calculation](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md), with the old markings of the all-prime comparison. Work over the completed unramified integers $O$, and set
$$
             L_G=\operatorname{tr}(G(y)/w(y)),\qquad
             L_T=\operatorname{tr}(T(y)/w(y)).
$$
By the marked logarithm comparisons, $v_p L_G=\nu_p$: the first angular sum is divided by $e w_0$, of valuation $1/e$, precisely the logarithm valuation of the primitive reference. The global projection and CM eigencharacter conventions are those of those comparisons. Also $L_T\equiv1\bmod p$ by the tangent normalization. Both traces lie over the unramified base.

Here are useful uniform estimates. In any one of these integral parameters, the coefficient of $G$ in degree $l\ge7$ has valuation at least
$-\lfloor\log_p(l/7)\rfloor$.
Indeed the pullback of an integral elliptic parameter has order seven, and the target formal logarithm has integral derivative. Thus $v_p G(y)\ge7/e$. Dividing by a uniformizer of the orbit, the error on truncating after $d_j=(2j+1)e+1$ has valuation strictly greater than $j$: for $l>d_j$, the lower bound is
$$
   (l-1)/e-\lfloor\log_p(l/7)\rfloor>j .
$$
In fact the subtracted integer is at most $(l-1)/(2e)$, since $l\ge7p^b$ implies $l-1>2be$ for every $b\ge1$. At $j=1$ one may take $d_1=e+1$ instead, since up to degree $7p-1$ there is no loss and beyond that the half bound suffices.

Put $B_y=T(y)/w(y)=1+O(w(y))$. By the binomial theorem
$$
                    v_p(B_y^{n_j}-1)\ge j-1/e .
$$
Indeed the first $p$-power takes a depth of at least $1/e$ to at least $\min(1+1/e,p/e)\ge1-1/e$; each further power gains a full digit, and taking a reciprocal preserves the bound. As $e\mid n_j+1$, the scalar $w(y)^{n_j+1}$ is constant on the orbit. Divide both traces by this scalar. Then the numerator in (1) differs from $L_G$ by terms of valuation greater than $j$, using $7/e-1/e=6/e$ and the truncation estimate. The denominator similarly differs from $L_T$ by terms of valuation at least $j-1/e$. Since both normalized traces belong to the unramified base, the respective errors have valuations at least $j+1$ and $j$. Finally $L_G\in pO$, by the positive valuation of each summand. We have proved the stronger congruence
$$
                 {\cal R}_{p,j}\equiv L_G/L_T\bmod p^{j+1}.          \tag{4}
$$
It also proves that the denominator before normalization has valuation $(n_j+1)/e$. Setting $j=1$ proves (3) since $(1-\chi p)/e=-\chi$. The equivalence between index one and the stated horizontal unit, and its usual primary consequence, are from the all-prime comparison. The determination of the index uses (4) only to finite precision, not a nonvanishing assertion about the formal expression at the limit.

## A polynomial version over the actual first fiber

Write
$$
       P(Y)=\prod_y(Y-T(y))=Y^e+pD(Y),\qquad D(0)\in O^\times .
$$
The polynomial is Eisenstein by the orbit and the uniformizer property. It is the unweighted Hecke fiber polynomial in the chosen parameter (omit the two CM axes at split primes). Put
$$
           B(Y)=(D(Y)/D(0))^{1/e}\in1+YO[[Y]] .
$$
The root is well defined since $p\nmid e$. Then $\tilde w(y)=T(y)/B(T(y))$ has $e$-th power $-p D(0)$ independent of $y$. Its ratios over the orbit are the original ratios of the $w(y)$: they are $e$-th roots of unity with identical reductions, by the tangent normalization. Thus $\tilde w(y)/w(y)$ is a common scalar.

It follows without approximation that
$$
 \frac{L_G}{L_T}=
 \frac{\operatorname{tr}((G(T(y))/T(y))B(T(y)))}
      {\operatorname{tr}(B(T(y)))} .
$$
Here $G(T(y))=G(y)$ denotes the same germ. Replace $B$ by its polynomial truncation to degree $je$ and $G$ by its truncation to $d_j$ above. Both averaged errors have valuation at least $j+1$ by the truncation estimates, integrality of $B$ and unramifiedness after taking the average. The denominator is a unit. These averages require polynomials of degrees at most $(3j+1)e$, and can be computed just by Newton sums of $P$. Only the coefficients of $D$ through precision $p^{j+1}$ are needed, since the integral binomial coefficients for the exponent $1/e$ preserve coefficient congruences and $D(0)$ is a unit. In this last precision statement the coefficients of $G_{\le d_j}$ are kept exact; when changing $P$ in the Newton sums, evaluation of a power can involve denominators from $G$. We detail the bound to avoid a uniform-integrality assumption on that logarithm.

If $P$ is perturbed by a multiple of $p^{j+2}$ in its nonleading coefficients, the normalized Newton sums of degree $l\ge1$ change by a multiple of $p^{j+1+\lceil l/e\rceil}$: as polynomials in the coefficients of $P$ they are homogeneous of weight $l$ for weights $1,\ldots,e$ and thus each monomial has at least $\lceil l/e\rceil$ factors divisible by $p$. Division by $e$ is harmless. A degree $l$ term of $(G/Y)B$ loses at most $\lfloor\log_p((l+1)/7)\rfloor$ digits from the primitive when $l\ge6$, which is covered by $\lceil l/e\rceil$. This proves the precision assertion. Neither the polynomial computation nor the Frobenius traces show that the first threshold is met at infinitely many primes.


## 补证：A uniform bound on the digits needed from the single elliptic polynomial

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-uniform-precision-bound-for-the-actual-heegner-index-from-one-elliptic-polynomial-with-no-labels.md)。以下保留全部证明正文。

# A uniform precision bound for the actual Heegner index from one elliptic polynomial with no labels

**Proved.** Use either type of sufficiently large study prime $p$ and the actual marked first Hecke orbit of the coefficient-$225$ curve. Write $e=p-\chi_{-3}(p)$ and $g=\gcd(7,e)$. Use the full old torus choice including the ramified uniformizer at three. Put
$$
 v_y=(-x_C/y_C)\big(\Phi_C(y)-\Phi_C(x_0)\big),\qquad
               P(B)=\prod_y(B-v_y),
$$
where $x_0$ denotes the actual canonical center and we use the non-axis neighbors at split primes. Work over the unramified base $F$ of the [one-coordinate theorem](../notes/2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md), with integers $O$; $v_p(p)=1$. The polynomial $P$ is the minimal polynomial of one **elliptic coordinate**, not a parameter on the Shimura curve. In particular the coordinate is of valuation $7/e$ rather than $1/e$. Denote by $\nu_p$ the index exponent of the true projected Heegner logarithm in its local lattice.

For any $j\ge1$, the following data alone determine $\min(\nu_p,j+1)$:
$$
          P\bmod p^N,\qquad
          N=\begin{cases}
                 j+7,&7\nmid e,\\
                 j+8,&7\mid e .
             \end{cases}                                         \tag{1}
$$
The elliptic equation and its Néron differential are fixed. In particular **eight or nine base digits**, respectively, suffice to test $\nu_p=1$ at all these primes. This condition implies $\mathrm{Sha}(E_{225}/\mathbf Q)[p^\infty]=0$. Neither a labeling of the roots nor a reference point or second polynomial is needed in (1). The bound is for coefficients of the unscaled monic polynomial, and concerns sufficiency of a precision, not its optimality.

## Separation and perturbation

Write $L/F$ for the cyclic, totally tamely ramified extension of degree $e$ of the first orbit. Each $v_y$ generates $L$. The first two orders of the true coordinate in the linearized parameter $w$ are seven and thirteen, with unit coefficients and no intervening terms. Indeed $Z=cw+O(w^{e+1})$ in the horizontal parameter, and the target exponential has no nonlinear contribution this early. The two nonvanishings and exclusion of order ten use the [full fixed old projection](../notes/2026-12-10-the-thirteenth-angular-differential-of-the-original-heegner-map-and-the-two-smallest-rotation-types.md); a projection by just the cubic tangent action would not exclude that order.

Consequently, at any root $v$,
$$
      D=v_p(P'(v))=
      \frac{7(e-g)+13(g-1)}{e}
        =\begin{cases}7-7/e,&g=1,\\7+29/e,&g=7,\end{cases}
$$
by the pairwise separation in the one-coordinate theorem. The largest valuation of a difference from any other root is at most $13/e$. Let $Q$ be any monic integral lift of the data (1) of the given degree. We claim that its roots $v'$ can be paired uniquely and equivariantly with the true roots so that
$$
                     v_p(v'-v)\ge N-D>j+1/e .                      \tag{2}
$$
The last inequality holds for $e>30$. To see the lifting claim, take $\lambda\in L$ of valuation $N-D$, which belongs to $e^{-1}\mathbf Z$. Then
$$
      \frac{P(v+\lambda z)}{\lambda P'(v)}
                  = z\prod_{u\ne v}\left(1+\frac{\lambda z}{v-u}\right)
                     \equiv z\bmod\mathfrak m_L.
$$
Replacing $P$ by $Q$ adds an integral constant and terms divisible by $\mathfrak m_L$ in every positive degree, since $\lambda P'(v)$ has valuation $N$ and $\lambda$ has positive valuation. Simple-root lifting gives exactly one solution in this disk. The disks are disjoint, and Galois transport preserves the pairing. Thus $Q$ itself defines the same field and all corresponding pairwise valuations. This argument avoids a double loss of the derivative valuation.

Write $\ell(B)$ for the Néron logarithm in the fixed elliptic coordinate. The change in $\ell$ at these paired inputs has valuation at least $N-D$: for a term of positive degree $n$ its change has valuation at least
$$
              N-D+(n-1)7/e-v_p(n)\ \ge\ N-D ,
$$
using integrality of the derivative and $p^b-1\ge b(p-1)$ for $b\ge1$. The formal logarithm converges at all these inputs.

## A uniformizer using only the lifted polynomial

Make all computations in $F[B]/Q(B)$, identifying the class $b$ of $B$ with one lifted root. Use $\operatorname{tr}$ for the field trace divided by $e$. In the first case of (1), choose $1\le a<e$ with $7a=1+de$, and take
$$
                         t=b^a/p^d.
$$
Then $v_p(t)=1/e$. In the second case put $h=e/7$ and take
$$
                       t=\frac{p b}{b^h-\operatorname{tr}(b^h)} .
$$
To check this formula, use the tame uniformizer $w$ from the true orbit, so $w^e=p\eta$ with $\eta\in O^\times$. By (2), $b$ has the same first two terms $a_7w^7+a_{13}w^{13}$ as the true root, with both coefficients units in the unramified base. Raising to $h$ gives the constant $a_7^h w^e$ followed by a unit times $w^{e+6}$ since $p\nmid h$. The trace removes the former and kills the latter in the average, since $e>6$. Thus the denominator has valuation $1+6/e$, giving $v_p(t)=1/e$ again.

Set
$$
          c=\operatorname{tr}(t^e),\qquad
          U=(t^e/c)^{1/e},\qquad w'=t/U,
$$
where the root in $1+\mathfrak m_L$ is taken. Indeed $t/w$ reduces to a unit in the residue field of the base. Hence $t^e$ has valuation one, with common leading residue after division by $p$ at every conjugate. This proves the asserted choice is possible. Now $(w')^e=c$ and $w'/w$ is a unit of the base: the $e$-th power of this ratio is in $F$ and all its conjugates have the same reduction; distinct $e$-th roots of unity have distinct reductions. This is the step fixing the first character without a labeling.

The desired answer is therefore
$$
            \min\{j+1,v_p\operatorname{tr}(\ell(b)U/t)\}.             \tag{3}
$$
For the true root this follows from the angular logarithm formula in the [unweighted trace comparison](../notes/2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md), since division by $w'$ realizes the original angular projector up to an unramified unit. Using $b$ instead changes the average by valuation strictly greater than $j$ by (2). The average lies in $F$, so the change has valuation at least $j+1$.

One can use finite arithmetic throughout: take the binomial expansion of $U$ through index $je$ and the elliptic logarithm through index $(2j+1)e$. The former has integral coefficients and omitted terms of valuation $>j$, while $\ell(b)/t$ is integral. For the latter, the tail divided by $t$ has term valuations at least $(7n-1)/e-v_p(n)>j$ in the omitted range, since $p^d-1\ge d(p-1)$ implies $v_p(n)\le (n-1)/(p-1)$. Taking the trace rounds errors up to $j+1$. Thus (3) can use any exact lift of the available coefficient digits and ordinary arithmetic in the finite algebra. It is independent of the lift by (2).

For this construction a single order-seven leading term would not justify the second uniformizer: the next term decides whether the centered power actually has the required valuation. The bound (1) transfers the arithmetic question to the symmetric coefficients of one elliptic polynomial but does not imply that its first test succeeds at infinitely many primes.


## 补证：All subcritical horizontal constants as Hecke means

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-horizontal-constant-term-of-all-principal-parts-and-two-coefficients-of-the-first-hecke-polynomial.md)。以下保留全部证明正文。

# The horizontal constant term of all principal parts and two coefficients of the first Hecke polynomial

**Proved.** Use the marked point $x_0$ and the first Hecke orbit of the [unweighted trace comparison](../notes/2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md) for the curve $C:y^2=x^3+225$. Use the actual old projector and its transport to the common residue disk. Write $p$ for a sufficiently large study prime, $\chi=\chi_{-3}(p)$, $e=p-\chi=6m$. The orbit comprises all $e$ neighbors at inert primes, the $e$ non-axis neighbors at split primes. Use the mean $\operatorname{tr}$, i.e. the sum divided by $e$. Work over the completed unramified integers $O$ with good markings.

Let $T$ be a good algebraic local parameter normalized by $T=Z+O(Z^7)$ in the fixed horizontal coordinate. We can and do take it equivariant under the original six rotations. Set
$$
 P_T(t)=\prod_y(t-T(y))=t^e+pD_T(t),\qquad d_T=D_T(0).
$$
Here $d_T$ is a unit. There is an identity of **all** the lower coefficients:
$$
             D_T(t)/d_T\equiv (Z(t)/t)^\chi \pmod{p,t^e}.           \tag{1}
$$
Consequently for every Laurent germ $f$ with coefficients in $O$ in $T$, with pole order strictly less than $e$,
$$
               \operatorname{tr} f(y)\equiv [Z^0] f \pmod p.       \tag{2}
$$
Both sides lie in $O$. Germs may depend on $p$. In particular this applies to rational functions on the original curve with integral expansion at the center, without conditions at other points.

## The ramified quotient

Use the strict tame parameter $w$ of the trace comparison, normalized so that $Z=w+O(w^{e+1})$. The actual orbit is $w(y)=\zeta w_0$ with $\zeta\in\mu_e$, $w_0^e=p\eta$ for a base unit $\eta$. Write $T=w B(w)$ with $B\in1+w^6 O[[w]]$. In the ring of integers of the first field modulo $p$, evaluation at one neighbor identifies
$$
           (O/p)[t]/t^e \ \simeq\ O_L/pO_L,\qquad t\mapsto T(y).
$$
This follows from the tame orbit and the unit linear coefficient. In this quotient $B(w)^p=1$, even at $e=p+1$; killing the linear term matters here. Thus
$$
       -D_T(T(y))=T(y)^e/p=\eta B(w(y))^e
                      \equiv\eta B(w(y))^{-\chi}.
$$
The constant gives $d_T\equiv-\eta$. In degrees below $e$, $w(t)/t$ is precisely the truncation of $Z(t)/t$. This proves (1) by the isomorphism. No infinite horizontal series is evaluated on the boundary.

For $0<r<e$, logarithmic differentiation of $P_T(t)/P_T(0)$ gives
$$
 \operatorname{tr} T(y)^{-r}
    =-\frac1e[t^r]\frac{tD_T'(t)}{D_T(t)}
    \equiv [t^r]\,t\frac{d}{dt}\log(Z(t)/t),
$$
using $e\equiv-\chi$. No division by $r$ occurs. The last expression is the residue of $t^{-r}d\log Z$, hence the horizontal constant term. Constants are preserved and positive powers have average in $pO$ by positive valuation and descent. This proves (2). The range is sharp: for $f=T^{-e}$ the mean has valuation $-1$, since $pT(y)^{-e}=-1/D_T(T(y))$ has the same nonzero reduction at each neighbor modulo the maximal ideal.

## The original scalar from an algebraic fiber

Write $G=\log_C(\Phi_C-\Phi_C(x_0))$ and $H_j=[Z^j]G$. The coefficients of $G(t)$ needed below are integral, since the argument of the formal logarithm has order seven and its differential is integral. From (1) and (2),
$$
 \begin{aligned}
 H_p &\equiv \operatorname{tr}\big(T(y)^{-p}G_{\le p}(T(y))\big)
                                          &&(\chi=1),\\
 H_{p+2}&\equiv \tfrac12[t^{p+1}]G'(t)(D_T(t)/d_T)^2
                                          &&(\chi=-1)
 \end{aligned}                                                     \tag{3}
$$
modulo $p$.
Indeed the split residue is the constant term of $G/Z^p$, where replacing $Z^p$ by $t^p$ changes no residue modulo $p$: the extra factor $(t/Z)^p$ is one through degree $p-7$ modulo $p$. The pole order is only $p-7$. At inert primes integrate by parts:
$$
 (p+2)H_{p+2}=\operatorname{Res} Z^{-p-2}dG.
$$
The same power-map argument through degree $p-5$, now retaining $(t/Z)^2$, proves the second formula. Thus $P_T\bmod p^2$ suffices in both cases: for the split formula the negative Newton sums of the required orders involve only $D_T/d_T$.

## Removing the elliptic series from the coefficient extraction

One can instead take $X=(G/H_7)^{1/7}$ with tangent one, as in the [block theorem](../notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md). Form
$$
 M(S)=\prod_{y\bmod\mu_6}(S-X(y)^6)=S^m+pD(S),\qquad d=D(0).
$$
Here the sixth powers agree on each sixfold orbit, and $d$ is a unit. Then the two tests become
$$
 \boxed{\quad
 \frac{H_{1+e}}{7H_7}\equiv
 \begin{cases}
   -[S^{m-1}]\log(D(S)/d), &\chi=1,\\[2mm]
   \tfrac12[S^{m-1}](D(S)/d)^2,&\chi=-1 .
 \end{cases}\quad}                                                \tag{4}
$$
In the first case the right side is also $m\operatorname{tr} X(y)^{6-e}/(m-1)$ modulo $p$ by Newton sums.

For precision, these $X(y)$ are well defined in the actual tame field. The pullback of the integral target parameter has order seven. After dividing its logarithm by $H_7 w^7$, each term of target degree $l$ with $p\mid l$ has valuation at least $7(l-1)/e-v_p(l)>1$ at the neighbors. The same holds for the tail with $l\ge p$. Thus $X(y)/w(y)$ is a principal unit, obtained by the unique seventh root with residue one. Modulo $pO_L$ that ratio agrees with the integral truncation of $X(w)/w$ in degrees below $e$. Consequently the proof of (1) applies using this truncation: $X(y)$ is still a uniformizer, and $X(y)^e/p$ modulo $p$ is computed by the $e$-th power of the truncated ratio times $\eta$. The monic polynomial of all the $X(y)$ is $M(t^6)$ by the sixfold symmetry. Thus
$$
             D(S)/d\equiv (Z/X)^\chi \pmod{p,S^m},\qquad S=X^6.
$$
The two Lagrange residues in the block theorem give (4). Only logarithms through degree $m-1<p$ occur on the right. In particular the inert test is a single elementary symmetric coefficient for **two copies** of the same first orbit, without a reference orbit or an angular weighting. A nonzero residue in (3) or (4) gives triviality of the whole usual primary group by the original comparison. The missing assertion is success at infinitely many distinct primes.
