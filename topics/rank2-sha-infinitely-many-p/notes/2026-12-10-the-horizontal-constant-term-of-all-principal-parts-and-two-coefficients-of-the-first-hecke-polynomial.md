# The horizontal constant term of all principal parts and two coefficients of the first Hecke polynomial

**Proved.** Use the marked point $x_0$ and the first Hecke orbit of the [unweighted trace comparison](2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md) for the curve $C:y^2=x^3+225$. Use the actual old projector and its transport to the common residue disk. Write $p$ for a sufficiently large study prime, $\chi=\chi_{-3}(p)$, $e=p-\chi=6m$. The orbit comprises all $e$ neighbors at inert primes, the $e$ non-axis neighbors at split primes. Use the mean $\operatorname{tr}$, i.e. the sum divided by $e$. Work over the completed unramified integers $O$ with good markings.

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

One can instead take $X=(G/H_7)^{1/7}$ with tangent one, as in the [block theorem](2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md). Form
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
