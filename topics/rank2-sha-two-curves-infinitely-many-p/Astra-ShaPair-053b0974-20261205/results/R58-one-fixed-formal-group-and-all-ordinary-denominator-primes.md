# R58. One fixed formal group and a denominator sequence detecting all ordinary primes

**Status.** Proved intermediate global comparison. The [source kernel](R58-a-fixed-cm-kernel-for-the-original-principal-pole.md) is fixed over the rationals. The [invariant-derivative supplement](R58-supplement-the-original-invariant-derivative-with-exact-support.md) removes the auxiliary lcm below and gives the same exact support on unmodified Taylor coefficients. The successful primes in this statement are ordinary study primes for the original usual Sha group.


Use the fixed meromorphic kernel $h=1/t_E-1/z$ and $v_n=h^{(n-1)}(0)$ of the CM pseudomeasure note, the signed original integer row $P_{d,n}=P_d^{(n)}(0)$ of R43, and the original $M'_{d,p}(0)$. Take $d=137$ or $219$; exclude the same fixed finite set as in the signed usual-group comparison. For a good split prime the nonvanishing of this derivative is equivalent to finiteness of the usual original primary group. Write
$$
 z_E(t)=L_1(t)=\sum_{n\ge1}c_{n-1}{t^n\over n},\qquad
 c_{4k}=(-1)^k{2k\choose k},\qquad c_m=0\quad(4\nmid m)
$$
by $z'_E(t)=(1+4t^4)^{-1/2}$. For $r=2,3$ put
$$
 L_r(t)=\sum_{n\ge1}c_{n-1}^{\,r}{t^n\over n},\qquad
 {\cal F}_r(X,Y)=L_r^{-1}(L_r(X)+L_r(Y)).
$$
For $j=1,2$ define the *one fixed global formal series*
$$
 {\cal W}_{d,j}(t)=\sum_{4\mid n,\ n>0}P_{d,n}v_n^j
                    {L_{j+1}(t)^n\over n!},\qquad
 a_{d,n}=[t^n]{\cal W}_{d,2}(t),\quad
 x_{d,n}={\rm lcm}(1,\dots,n)a_{d,n}.                                 \tag{1}
$$
The coefficients belong to $\mathbf Q$ with the fixed signed normalization; the same statements hold after a fixed Gaussian or rational unit normalization away from its finite support. No convergence over $\mathbf C$ is assumed in defining (1).

**For every sufficiently large ordinary study prime**, without a tame-generation condition on any fixed integer,
$$
 \begin{array}{rcll}
 v_p([t^n]{\cal W}_{d,1})&\ge&-\lfloor\log_p n\rfloor &\text{always},\\
 v_p(a_{d,n})&\ge&-\lfloor\log_p n\rfloor&
                                     \text{if }M'_{d,p}(0)=0,\\
 {\rm rad}_p({\cal W}_{d,2})&=&p^{-1/(p-1)}&
                                     \text{if }M'_{d,p}(0)\ne0 .
 \end{array}                                                            \tag{2}
$$
In the second line the radius is at least 1. At every good inert place $v_p(a_{d,n})\ge-\lfloor\log_p n\rfloor$ unconditionally. Thus the good denominator support of the single sequence $x_{d,n}$ is *exactly* the successful ordinary primes. More precisely, for $H\ge1$,
$$
 b_H(p)=\max_{n\le H}\max(0,-v_p(x_{d,n})),\qquad
 \lim_{H\to\infty}{b_H(p)\over H}
   =\begin{cases}1/(p-1)&M'_{d,p}(0)\ne0,\\0&\text{otherwise},\end{cases} \tag{3}
$$
and the otherwise case has $b_H(p)=0$ at every good prime. The two previous global jet-ideal slopes used a varying collection of image generators. Formula (1) fixes each coefficient by the two original arithmetic rows, the single CM kernel and one explicit formal-group logarithm.

## 1. A global integral coordinate for the correct power of the ordinary period

For good split $p=\pi\bar\pi$, use the embedding at $\bar\pi$, with $\alpha=\pi$ a unit and $[\bar\pi](t)\equiv t^p\bmod p$ as in 421b R68; the Gaussian generator is the true Frobenius, not an independently selected associate. If $A,B\in t\mathbf Z_p[[t]]$ differ by an element of $p\mathbf Z_p[[t]]$, then $L_1(A)-L_1(B)\in p\mathbf Z_p[[t]]$. In the $m$-th term use ${m\choose j}/m={m-1\choose j-1}/j$; all positive powers of $A-B$ divided by $j$ are multiples of $p$. Hence
$$
    L_1(t^p)-(p/\alpha)L_1(t)\in p\mathbf Z_p[[t]],\qquad
 c_{pn-1}\equiv\alpha c_{n-1}\pmod {p^{\,1+v_p(n)}}\quad(n\ge1).
$$
For the second assertion compare the degree $pn$ coefficient, then multiply by $\alpha n$. Raising the coefficient congruence to its $r$-th power gives $L_r(t)-(\alpha^r/p)L_r(t^p)\in\mathbf Z_p[[t]]$, including degrees not divisible by $p$.

Let $W$ be the integer ring of the completed maximal unramified extension and $\sigma$ its arithmetic Frobenius. Choose $\theta\in W^\times$ with $\sigma\theta=\alpha\theta$: solve the multiplicative residue equation over the algebraic closure, then lift one step at a time by solving an additive Artin–Schreier equation for the error. The series
$$
          \Xi_r(t)=\exp(\theta^r L_r(t))-1                               \tag{4}
$$
and its inverse have integral coefficients, with unit linear term. Indeed for $F=1+\Xi_r$, the quotient $F(t)^p/F^\sigma(t^p)$ is the exponential of a series in $ptW[[t]]$, so belongs to $1+ptW[[t]]$. To see the integral-series criterion directly, approximate $F$ through degree $m-1$ by an integral unit series $G$. Write $F/G=1+w t^m+\cdots$. Since $G(t)^p/G^\sigma(t^p)\in1+ptW[[t]]$, the degree $m$ coefficient of the quotient for $F/G$, namely $pw$, lies in $pW$. Induction gives $F\in W[[t]]$; its tangent-unit inverse is integral. Thus (4) identifies ${\cal F}_r$ over $W$ with $\widehat{\mathbf G}_m$. For $r=1$ this is the original ordinary elliptic formal group. Two integral multiplicative identifications of it differ by $[u]$ with $u\in\mathbf Z_p^\times$ (the endomorphisms of the multiplicative formal group over $W$ are $(1+T)^u-1$ for $u\in\mathbf Z_p$, for example by the compatible actions on all $p$-power roots of unity). Thus for the given original Igusa period $\Omega$ one may take $\theta=1/\Omega$, and (4) then has period **exactly $\Omega^r$**. This avoids an unsupported substitution by a general unit of $W$ in the multiplicative coordinate. It also shows the rational coefficients of the formal group law are integral at these primes.

At an odd inert $p$, $[-p]t\equiv t^{p^2}\bmod p$ by Frobenius squared on this trace-zero curve. Thus $L_1(t^{p^2})+pL_1(t)\in p\mathbf Z_p[[t]]$. For $m$ of $p$-valuation $s\ge2$ this gives
$c_{m-1}\equiv-p c_{m/p^2-1}\bmod p^s$. For $s=1$ it gives $p\mid c_{m-1}$. Induction yields $v_p(c_{m-1})\ge\lceil s/2\rceil$, so $L_r$ and its tangent-one inverse are themselves integral for $r\ge2$. The single law ${\cal F}_r$ is consequently defined away from 2, with height one at the good split primes and additive reduction up to integral strict isomorphism at the inert primes. This part invokes no geometric formal-Brauer-group identification.

## 2. From all tame components to the entire positive additive moment series

Choose $r=j+1$. On the unit group use the original signed measure $\mu_P^\times$ and $Z_{E,p}$ of the CM pseudomeasure note. In the $\bar\pi$-connected convention R45's annular identity gives its $n$-th signed unit moment as
$\Omega^n P_{d,n}(1-(\epsilon/\pi)(\bar\pi/\pi)^n)$. The $n$-th moment of $Z_{E,p}$ is $\Omega^{n-1}(1-\bar\pi^n/p)v_n$. On every allowed branch and every $n\ge2$ this is the rational specialization of the corresponding Mellin element, including branches on which it vanishes. The convolution
$$
       \eta=\Omega^j\,\mu_P^\times Z_{E,p}^{\,j}
$$
is a bounded integral unit-group measure unconditionally for $j=1$, and for $j=2$ if $M'=0$. Indeed the only pole of $Z_{E,p}$ is the principal simple pole with unit numerator, and $\mu_P^\times$ vanishes on the principal augmentation to order at least one, at least two if $M'=0$. In this bounded case its positive moments are
$$
   \Omega^{rn}P_{d,n}v_n^j
        (1-(\epsilon/\pi)(\bar\pi/\pi)^n)(1-\bar\pi^n/p)^j.             \tag{5}
$$
The row is supported in the fourth-rotation-invariant component; invariance here means that its moments of degrees 1, 2, 3 vanish as well. This follows directly by rotation of $R=1/t$ with the $x^{-1}$ twist, or by the same equivariance of $\mu_P^\times$. The conclusion also holds after bounded smoothing by $1-[g]$. In particular, after extending it by zero to the additive line, subtract the actual mass $\eta(1)\delta_0$. The resulting Amice series $C(T)$ has order at least four, since its first three positive moments and its constant term are all zero. **Its original mass need not be zero.** This subtraction affects no positive moment.

In the additive multiplicative-frame variable use the series
$$
 \sum_{a_0,a\ge0}(\epsilon/\pi)^{a_0}{a+j-1\choose j-1}p^{-a}
                C\big((1+T)^{(\bar\pi/\pi)^{a_0}\bar\pi^a}-1\big).    \tag{6}
$$
For the term indexed by $a_0,a$ put $k=a_0+a$, and fix degree $n>0$ with $B_n=\lfloor\log_p n\rfloor$. For $1\le l\le n$ and $\xi\in p^k\mathbf Z_p$, ${\xi\choose l}=(\xi/l){\xi-1\choose l-1}$ has valuation at least $\max(0,k-B_n)$. Since $C$ starts in degree four, the degree $n$ coefficient of this term has valuation at least
$$
               4\max(0,k-B_n)-a\ \ge -B_n .                           \tag{7}
$$
It tends to infinity as $k\to\infty$ for fixed $n$. On every closed subdisk of radius less than one the sum converges normally as well: the norm of $(1+T)^{p^k u}-1$, $u\in\mathbf Z_p^\times$, is $O_R(p^{-k})$ for large $k$ on $|T|\le R<1$, by iterating $[p]$ into the logarithm/exponential isometry disk. The fourth-order zero overcomes the loss $p^a$.

For positive nonzero weights $4\mid n$, summing the two convergent geometric moments in (6) removes both Euler factors in (5), with the indicated binomial series for the repeated second factor. All remaining positive weights are zero by the rotation character, and the constant of (6) is zero. Its entire formal series is therefore
$$
 \sum_{4\mid n>0}\Omega^{rn}P_{d,n}v_n^j\,{\log(1+T)^n\over n!}
                ={\cal W}_{d,j}(\Xi_r^{-1}(T)).
$$
The bound (7) passes back to native $t$, since substitution by an integral zero-constant series in degree $n$ uses only coefficients through $n$. This proves the bounded cases of (2). In particular one does not invert the factor with scalar $p^{-1}$ as a bounded full-additive operator.

For $j=2$ at a successful $p$, the same argument applies after multiplying the Mellin product by $1-[g]$ with $g$ primitive modulo $p^2$. Its principal augmentation is a unit times the nonzero $M'$. The resulting weak additive series is
$A=(1-[g]){\cal W}_{d,2}(\Xi_3^{-1}(T))$ by moments. It satisfies (7). Its unit-shell mass, computed by
$\mathscr U(A)=A(0)-p^{-1}\sum_{\zeta^p=1}A(\zeta-1)$, is exactly the nonzero mass of the smoothed unit product. Indeed (6) converges normally at these roots; each term with $k>0$ has argument zero there, whereas the $k=0$ term is the genuine unit measure with its mass subtracted at $\delta_0$. The latter subtraction gives zero after unit projection.

## 3. Radius, exact denominator slope, and height accounting

For every good ordinary $p$ and every $4\mid n>0$, $v_p(P_{d,n}v_n^2)\ge-1-\lfloor\log_p n\rfloor$. When $p-1\nmid n$ both factors are integral. On the principal weights the relevant signed moment is divisible by $p^{1+v_p n}$ unconditionally and $v_p(v_n)=-1-v_p n$. At a successful prime, writing $c=v_p(M')$, the raw valuation for $n=(p-1)p^e$, $e+1>c$, is *exactly* $c-1-e$. Thus the raw moments are unbounded. Write $a'_n$ for the coefficients in the $\widehat{\mathbf G}_m$ parameter. Signed Stirling numbers of the first kind give
$$
         v_p(n!a'_n)\ge-1-\lfloor\log_p n\rfloor
$$
by triangularity applied to the invariant moments just bounded. This gives the radius lower bound $p^{-1/(p-1)}$. If the radius were larger at a successful prime, $n!a'_n$ would tend to zero; the integer Stirling numbers of the second kind would then uniformly bound all invariant moments, contrary to the exact negative valuations above. The coordinate (4) and its inverse are integral and tangent-unit, so they preserve all centered open disks of radius less than one and the asserted exact radius.

For the sharp lower bound in (3) set $D_H(p)=\max_{n\le H}(-v_p a'_n)_+$. This also equals the identical maximum in the native coordinate, by the two inverse integral substitutions. Let $B(T)$ be the degree-$H$ truncation in the multiplicative parameter and set $C_H=A-(1-[g])B$. It has order $>H$. The unit mass of the finite additive measure $(1-[g])B$ is zero because a unit dilation preserves the units. Here a polynomial in $T$ is the Amice transform of a finite linear combination of point masses at ordinary integers. Thus $\mathscr U(C_H)=\mathscr U(A)\ne0$. Coefficients of $(1-[g])B$ have valuation at least $-D_H(p)$, and those of $A$ at least $-\lfloor\log_p n\rfloor$. At $\zeta-1$ with $\zeta$ primitive of order $p$, the tail estimate gives
$$
 v_p(\mathscr U(A))\ge
 \min\left\{\inf_{n>H}\left({n\over p-1}-\lfloor\log_p n\rfloor\right),
                 {H+1\over p-1}-D_H(p)\right\}-1 .
$$
The first term tends to infinity with $H$; the left side is a fixed finite valuation. Hence $D_H(p)\ge(H+1)/(p-1)-O_{p,d}(1)$. The preceding Stirling estimate in the original coefficients, transported by both integral substitutions, gives the pointwise upper bound
$-v_p(a_{d,n})\le v_p(n!)+1+\lfloor\log_p n\rfloor$. Multiplication by ${\rm lcm}(1,\ldots,n)$ therefore gives $b_H(p)\le v_p(H!)+1$ and lowers $D_H(p)$ by at most $\lfloor\log_p H\rfloor$. This proves the positive case of (3) along *all* $H$. For $p>H+1$ there is no principal positive weight in this window and no factorial denominator, so $b_H(p)=0$.

At a good inert $p$, the fixed CM estimate gives
$v_p(v_n)\ge v_p((n-1)!)-\lfloor n/(p^2-1)\rfloor$. Since $p^2-1\ge2p+1$,
$\lfloor(n-1)/p\rfloor\ge 2\lfloor n/(p^2-1)\rfloor$.
Together with the integrality of $P_{d,n}$ this yields
$v_p(P_{d,n}v_n^2/n!)\ge-v_p(n)$ for $4\mid n>0$. Composing with the integral $L_3$ proves the inert assertion of (2) and (3). At a fixed excluded place all series used here have positive local radius: $t_E(z)$ and its invariant derivatives satisfy the usual positive-radius elliptic formal logarithm and exponential estimates, $L_r$ has coefficients $c_{n-1}^r/n$, and $P_{d,n}$ are integers. Consequently these places cost $O_{S_0}(H)$ in the logarithm of a common coefficient denominator.

Define $D_H^{\rm good}$ to be the lcm of the positive reduced good denominators of $x_{d,1},\ldots,x_{d,H}$. From (2)–(3),
$$
    \lim_{H\to\infty}{\log D_H^{\rm good}\over H}
           =\sum_{p\ {\rm good\ ordinary},\,M'_{d,p}\ne0}{\log p\over p-1}.
$$
Use $b_H(p)/H\le 2/(p-1)$ on $p\le H+1$, ordinary dominated convergence if the series is finite, and Fatou or increasing finite subsets otherwise. The lcm across the two original rows gives the corresponding union. Over $\mathbf Q(i)$ taking both prime ideals gives the expected factor 2. In particular finitely many successes imply an $\exp(O_S(H))$ common denominator for the *unscaled coefficients* of (1), with all good ordinary and inert costs paid (include the ordinary integer ${\rm lcm}(1,\ldots,H)$). No converse from that big-$O$ alone is asserted.

The fixed global coordinate does not transfer the inert factorial savings of the invariant coefficients term by term to its native Taylor coefficients: a triangular substitution with integral coefficients can mix lower terms into higher degrees. Likewise the archimedean estimate $\log|P_{d,n}| \le \tfrac12 n\log n+O_d(n)$ and the exact $\log|v_n|=\log((n-1)!)+O(n)$ give a Gevrey upper bound, not an analytic entire germ for (1). No strict all-place surplus or infinite ordinary-success support follows here merely from the exact polar test.

## Exact complex obstruction

The complex radius of $\mathcal W_{d,2}$ is zero. By [R49](R49-nonzero-original-integer-logarithm-filters-at-every-weight.md), $P_{d,n}$ is a nonzero integer for every positive $4\mid n$. The source kernel's partial-fraction formula gives $|v_n|\asymp(n-1)!|\tau|^{-n}$ on these weights. Therefore the invariant Taylor coefficients $P_{d,n}v_n^2/n!$ have unbounded $n$-th roots. Since $L_3$ and its local inverse are complex analytic, convergence after the native substitution would imply convergence beforehand. Thus a finite denominator support here would give a rescaled integral **divergent formal series**, not an analytic function to which an arithmetic algebraicity theorem can immediately be applied.
