# R1477 — 混合Hamilton壳的两个真端点与同一个环类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-two-marked-endpoints-of-a-mixed-hamilton-shell-and-its-single-ring-class-at-both-conductors.md)。以下保留全部证明正文。

# The two marked endpoints of a mixed Hamilton shell and its single ring class at both conductors

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $B=K+bK$ with $b^2=-2$ and $ba=\bar a b$. Use the integral Hamilton vector $f$ for the lift $\pi_{300}$, with its actual complete old toric character for $E_{225}$ and $E_{400}$. Write $w=s(f-\bar f)/(2\delta)$ for the fixed integral weight and $R(b^{\rm old})f=\bar f$. Let $\mathcal P_n$ be all primitive Hurwitz generators of reduced norm $n$, prime to the fixed bad level, including all 24 generators per right ideal. We use the original matrix and function
$$
 qT=\frac{xT-2\bar y}{yT+\bar x},\quad q=x+by,\qquad
 F_n(T)=\prod_{q\in\mathcal P_n}(qT)^{w(q_{\rm old}^{-1})},\qquad
 V_n=F_n(0)=F_n(\infty).
$$
Both old functions vanish on $K^\times$ and $bK^\times$. We may omit these zero weights at either endpoint. The two endpoint values coincide *with sign* by the $b$-conjugation and orbit convention of [the original rational Hecke function](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md).

Fix a good rational prime $\ell=\lambda\bar\lambda$ split in $K$, with $\ell\nmid n$. Take a principal generator $\lambda$ which equals one on the entire fixed old ray, including a normal congruence subgroup whose translates preserve all the required old finite functions. Let $\operatorname{ac}(x)$ be the angular component of $x\in K_\lambda^\times=\mathbf Q_\ell^\times$, using the rational uniformizer $\ell$. Put $G=\mathbf F_\ell^\times$ or its $p$-quotient for an odd study prime $p>5$. For $z=\infty,0$ set
$$
 P_{n,z}=\frac1{24}\sum_{q\in\mathcal P_n}f(q_{\rm old}^{-1})
                         [\operatorname{ac}(qz)]\in K[G].
$$
The symbols $[\,]$ denote classes in the specified group. Put $\Theta_\ell=\sum_{u\in\mathbf F_\ell^\times} f(v_u)[u]$ using the first-over-second image lines of the original local split circle. Both axial neighbour values vanish. Define the scalar
$$
 c(n)=\prod_{r^a\parallel n}
      \left(a_{r^a}(\pi_{300})-\mathbf1_{a\ge2}a_{r^{a-2}}(\pi_{300})\right).
                                                                    \tag{1}
$$
Here $a_{r^0}=1$ and the term with negative exponent is omitted. On the full lattice of index $r^a$ the eigenvalue is $a_{r^a}$. Those sublattices contained in $r\mathbf Z_r^2$ are precisely $r$ times *all* sublattices of index $r^{a-2}$, with trivial central character. This proves (1) for the primitive cyclic sphere even at repeated primes. Coprime local choices are independent.

## An exact identity before endpoint evaluation

Split the matrices in $\mathcal P_{n\ell}$ according to the image line of their rank-one reduction at $\lambda$. The first axial set consists exactly of $\lambda q$ for $q\in\mathcal P_n$, and the opposite set of $\bar\lambda q$ for $q\in\mathcal P_n$. Indeed division on the left at the unique marked place removing the zero row is integral, and removing the determinant factor $\ell$ leaves the same primitivity at all divisors of $n$. All rational central factors here have been retained in the fractional linear action. On both sets $f((\lambda q)_{\rm old}^{-1})=f((\bar\lambda q)_{\rm old}^{-1})=f(q_{\rm old}^{-1})$. Thus their entire rational-function product is $F_n(T)^2$: their actions are $(\lambda/\bar\lambda)\,qT$ and $(\bar\lambda/\lambda)\,qT$, respectively.

For a nonaxial image line $u$, numerator and denominator of $q'T$ both have Gauss valuation zero at $\lambda$, and their ratio reduces to the *constant* $u$ in $\mathbf F_\ell(T)$. This is true even when the reduction has a kernel and a particular specialization hits that kernel. The sum of the $f$-weights in that row is exactly $24c(n)f(v_u)$. To see this, range over primitive right ideals by their independent local data at $\ell$ and at $r^a\parallel n$. Specifying the marked image line fixes just the component at $\ell$. For a right ideal of these local shapes rational left invariance makes its old value the value at the full product of the corresponding vertices; all good components outside the specified primes are spherical. Summing over the cyclic choices at $n$ applies their commuting primitive Hecke operators to $f$ at $v_u$. Each ideal then contributes its 24 original generators. The same statement holds for $w$, since $c(n)$ is rational. At $n=1$ the full-old first-column argument identifies $\prod_u u^{24w(v_u)}$ with $V_\ell\bmod\lambda$: a generator with first column zero is $\epsilon\lambda$, $\epsilon$ a Hurwitz unit, and has old weight zero. On a left-axis every generator has zero weight. The same observation for the second column gives $\epsilon\bar\lambda$; hence on every nonzero-weight part at $n=1$ both columns have both entries units at the marked split place. This recovers that analysis at the conjugate place as well. Consequently for *all* $n$ as above,
$$
 R_{n,\ell}(T)=\frac{F_{n\ell}(T)}{F_n(T)^2},\qquad
 \operatorname{red}^{\rm Gauss}_{\lambda} R_{n,\ell}(T)
                  =(V_\ell\bmod\lambda)^{c(n)}\in\mathbf F_\ell^\times .
                                                                    \tag{2}
$$
Conjugation gives the inverse reduction at the other prime. In particular there is no $\ell$-dependent numerator scale missing from (2). This identity in the residue rational function field requires no relative size assumption on $n,\ell$.

## The complete angular group ring at the two marked points

For $t\in\mathbf P^1(K_\lambda)$ let $e(t)$ be $1$ if its reduction at the marked place is neither zero nor infinity and $0$ otherwise. The finite sum below omits global zero rows as before. Write $x_{q,z}=[\operatorname{ac}(qz)]$ and $A=[d]+[d^{-1}]$ where $d=\operatorname{ac}(\lambda/\bar\lambda)$. With $\overline\infty=0,\ \bar 0=\infty$ denoting just the other endpoint in subscripts, the exact formula is
$$
 \begin{split}
 P_{n\ell,z}
    &=c(n)\Theta_\ell+A P_{n,z}+E_{n,z},\\
 E_{n,z}
    &=\frac1{24}\sum_{q\in\mathcal P_n}
        f(q_{\rm old}^{-1})\,e(q\bar z)\,(x_{q,z}-x_{q,\bar z}).
 \end{split}                                                        \tag{3}
$$
To prove it, the two left axial sets give the two translations forming $A$. In the nonaxial sets the generic image-slope term is $c(n)\Theta_\ell$ as above. At $z=\infty$ the only disagreement occurs if the first column of the generator at $n\ell$ is zero modulo $\lambda$. Such generators are *exactly* $q\lambda$: at $\lambda$, dividing on the right by the diagonal matrix for $\lambda$ divides its first column by a uniformizer and its second by a unit. At other places this preserves integrality and the specified primitivity. For this exceptional generator the generic image is the reduction of $q0$ and the actual infinity is $q\infty$. It is in the nonaxial part of the decomposition precisely if $e(q0)=1$. Its whole old weight still equals $f(q_{\rm old}^{-1})$: now $\lambda_{\rm old}^{-1}$ is on the left of this old argument and the chosen normal congruence is required. For $z=0$ the corresponding list is $q\bar\lambda$ with generic image the reduction of $q\infty$. This proves (3), including when *one* of $q0,q\infty$ reduces to an axis and the other does not. The angular component can then differ from ordinary reduction at the exceptional endpoint.

For fixed $n$ and all $\ell$ outside its finitely many coordinate prime divisors, $e(q0)=e(q\infty)=1$ for every nonzero-weight generator. There is the same conclusion whenever $\ell>3n$ and $\ell$ is good: the integral coordinates $X=\delta x,\ Y=\delta y$ satisfy $NX+2NY=3n$. With $xy\ne0$, no prime above such $\ell$ can divide any one of $X,Y,\bar X,\bar Y$. In this case $E_{n,z}=P_{n,z}-P_{n,\bar z}$.

Define the additive, coefficient-semilinear involution $J\nu=[-2]\,\bar\nu^\iota$ on $K[G]$, where $\iota$ inverts group elements and the bar conjugates coefficients. Thus $J(B\nu)=\bar B^\iota J\nu$ and $J^2=1$. In particular $J$ commutes with multiplication by $A$ because $\bar A^\iota=A$. Conjugating $q$ by the rational $b$ preserves each shell, sends $\infty$ to $0$ and the slope to $-2/t$, and conjugates the old coefficient. Thus $JP_{n,\infty}=P_{n,0}$ and $J\Theta_\ell=\Theta_\ell$. On putting $P_n^\pm=(1\pm J)P_{n,\infty}/2$, equation (3) at every coordinate-safe $\ell$ becomes
$$
 P_{n\ell}^+=c(n)\Theta_\ell+A P_n^+,\qquad
 P_{n\ell}^-=(A+2)P_n^-.                                            \tag{4}
$$
These are additive projections with all finite characters retained. Formula (3) gives their corrections at the other primes.

For a cyclic $p$-quotient of order $p^k$, let $d_\ell$ be the marked exponent defined using a compatible residue root. In (4) the angular image of the integer weight $w$ at $\infty$ agrees with that at $0$ after taking the first index: indeed the product defining $F_n(0)$ equals $F_n(\infty)$ globally. Alternatively specialize each factor in (3). The two axial products again multiply to $V_n^2$, while the exceptional replacement contributes $F_n(\infty)/F_n(0)=1$. It follows at every coordinate-safe prime that $V_{n\ell}$ is a $\lambda$-unit and
$$
             V_{n\ell}\equiv V_n^2 V_\ell^{c(n)}\pmod\lambda.        \tag{5}
$$
The opposite reduction follows by conjugation. On a deep auxiliary ray define $h=v_p(\#E_{225}(\mathbf F_\ell))/2$, $k=v_p(\ell-1)\ge4h$. Then (5) and the [divided first residue](../notes/2026-12-09-the-divided-first-residue-on-a-deep-split-auxiliary-ray-of-the-hamilton-and-quartic-tables.md) give
$$
 \frac{ d_\ell(V_{n\ell}/V_n^2)^2}{\#E_{225}(\mathbf F_\ell)}
      \equiv c(n)^2 C_{H,p} b_\ell^2\pmod {p^{h-b(p)}} .            \tag{6}
$$
This uses the same fixed scalar and the Weil-pairing index from that proof, with the same auxiliary admissibility conditions. No division by $c(n)$ occurs. If $v_p(c(n))>0$, using the already established congruence of exponents modulo $p^k$ can improve the lower precision by keeping track of that factor. When $c(n)=0$ equation (5) still gives $V_{n\ell}\equiv V_n^2$ exactly in the entire residue field.

## Both reductions of one ideal generated by coefficients

Take $n=p^{2m}$, $m\ge1$, with $p$ a sufficiently large inert study prime. Write $L=p^{2m}\ell$. Use the ratio $R=R_{n,\ell}$ of (2). It has an orientation
$$
                         R=A/\bar A,\qquad A\in\mathcal O_K[T]
                     \ \text{primitive, in lowest terms}.           \tag{7}
$$
To check this on the mixed shell, $\zeta\in\mu_6$ acts freely by left multiplication on each of $\mathcal P_n,\mathcal P_{n\ell}$, without changing the full integer weight: the product of the old toric characters at the rational $\zeta$ is one. Each slope is multiplied by $\zeta/\bar\zeta$, whose product over this orbit is one. Thus the ratio is $H^6$ for $H\in K(T)$, by taking one representative per orbit in the two shells. Conjugation on coefficients sends $R$ to $R^{-1}$ because $q\mapsto bqb^{-1}$ conjugates the argument and negates the integer weights. Consequently $H\bar H$ is a sixth root of unity, and positive at a regular real argument, so it is one. The vertical Gauss valuations of the two $F$'s are zero as in [the Gauss-content theorem](../notes/2026-12-09-a-quadratic-order-and-an-absolute-frobenius-test-for-the-two-hamilton-logarithms.md). Here one can check the split divisor $\ell$ of the mixed shell immediately by (2) and by integrality of each primitive matrix and its inverse for $\ell\nmid n$. At the remaining good inert factor $p$, each coordinate of every matrix of norm divisible by $p$ is a unit by primitivity and the norm equation. The fixed old Gauss valuations use the same Hamilton order as in the cited theorem. Thus $H$ also has all vertical Gauss valuations zero. With $\mathcal O_K$ principal, writing $H=\kappa B/\bar B$ in lowest terms for a primitive numerator $B$ gives $\kappa\in\mu_6$. Taking its sixth power proves (7); in the constant case take $A=1$. This last assertion follows because a constant $H$ with unit norm and zero vertical valuations is in $\mu_6$.

At $p$ the identity $qT/(q\infty)-1=-\mathrm{Nrd}(q)/(x(yT+\bar x))$ holds for each term of nonzero weight. Its Gauss denominator at $p$ is a unit. Equations (2) and (7) therefore give two coefficientwise congruences in the respective valuation rings:
$$
 A\equiv K_p^0\,\bar A\bmod p^{2m},\qquad
 A\equiv K_\ell^0\,\bar A\bmod\lambda,\qquad
 K_p^0=V_{n\ell}/V_n^2,\quad K_\ell^0=(V_\ell\bmod\lambda)^{c(n)}.  \tag{8}
$$
Here the symbols $K_p^0,K_\ell^0$ denote units in the indicated residue rings. At $\bar\lambda$ the conjugate congruence uses the inverse. Crucially the second congruence comes from the **generic reduction**, so it is valid regardless of coordinate safety for the endpoint $0$ or $\infty$.

Take the additive lattice of coefficients $M(A)=\sum_j\mathbf Z a_j$ and put $\mathcal O_L=\mathbf Z+L\mathcal O_K$. Then $I=M(A)+L\mathcal O_K$ is a proper invertible fractional $\mathcal O_L$-ideal contained in $\mathcal O_K$. In particular $LI$ is an integral $\mathcal O_L$-ideal. At $p$ choose any unit coefficient pivot; dividing (8) by its congruence puts every coefficient ratio in $\mathbf Z/p^{2m}$. At $\ell$ choose a coefficient nonzero at $\lambda$. Its conjugate is nonzero there by (8), so the chosen coefficient is a unit in both factors of $\mathcal O_K/\ell$. Every other coefficient divided by it has equal reductions in the two factors. Thus at each prime of the conductor the full ideal is a unit pivot times the local order. Away from the conductor it equals the maximal order. The [class-number-one ring-class description](../notes/2026-12-09-the-coefficient-lattice-and-a-ring-class-of-the-original-primitive-hamilton-shells.md) now gives, with its $x\mapsto x/\bar x$ convention,
$$
 [I]\longleftrightarrow (K_p^0,K_\ell^0)
    \quad\text{in }
 \left((\mathcal O_K/p^{2m})^{N=1}\times\mathbf F_\ell^\times\right)/
               \operatorname{im}(\mu_3) .                            \tag{9}
$$
The global cube roots of unity have a single diagonal image. There is no independent choice at the two residue factors.

The two $p$-primary components of this one class have exact or controlled orders. Use the fixed normalization of the signed supersingular coefficient $A_p$ for which [the original Hamilton integral](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md) gives $\delta\log_p V_{p^{2m}M}^2\equiv-24(-p)^m c(M)A_p\bmod p^{2m}$ and $V_{p^{2m}M}^2\equiv1\bmod p$. Hence
$$
  \delta\log_p (K_p^0)^2
        \equiv -24(-p)^m(a_\ell-2)A_p\pmod {p^{2m}}.                \tag{10}
$$
On the deep full ray $v_p(a_\ell-2)=2h$: here $a_\ell(\pi_{300})=a_\ell(E_{225})=u+\bar u$ for $u=\varphi_E(\lambda)$ because the old character is trivial on the chosen ray and $a_\ell-2=(\ell-1)-\#E(\mathbf F_\ell)$. The first $p$-primary component has order $p^{\max(0,m-2h-v_p(A_p))}$, since the square has the same $p$-primary order and its logarithm is an isometry on $1+p\mathcal O_{K_p}$. The second component has order
$$
  p^{\max(0,k-m+1-v_p(D_{H,\ell}))},\qquad
 D_{H,\ell}=d_\ell(V_\ell\bmod\lambda).                              \tag{11}
$$
Here $v_p(c(p^{2m}))=m-1$, since (1) and $a_p=0$ give $c(p^{2m})=(-p)^m-(-p)^{m-1}$. The valuation of an exponent in $\mathbf Z/p^k$ in (11) is truncated at $k$. If the usual primary group is finite and the Weil index $b_\ell$ is a unit, at sufficiently large depth the divided-residue formula gives $v_p(D_{H,\ell})=h+\frac12v_p\#\Sha(E/\mathbf Q)[p^\infty]$. If the usual primary group is infinite the bound is $v_p(D_{H,\ell})\ge\lceil3h/2\rceil$. The available congruences allow $k$ as large as needed after $m,h$ have been chosen, by prescribing the CM unit of norm one to that greater precision and keeping the independent Kummer choices. Thus the $c(p^{2m})$ loss at the auxiliary component is explicit even when both components are read on an unbounded range of $m$.

Formula (9) exhibits two arithmetic readings of one actual Hamilton coefficient ideal. Its $p$-primary ambient group is the direct product of the two local $p$-primary residue groups, because the diagonal quotient has order prime to $p$. Its class alone therefore gives no equality between their orders. For the same reason (6) by itself supplies no second independent equation forcing $C_{H,p}$ nonzero. A relation of that kind would need more information about these specific coefficient ideals or their generators than their two computed local images.

## Independent raw readings on any fixed finite collection of mixed shells

There is a useful distinction between (6) and the full residue of $V_{n\ell}$ itself. Choose any number $d$ of fixed indices $n_1,\ldots,n_d$ with primes $r_j$ split in $K$ having $v_{\mathfrak r_j}V_{n_j}\ne0$ and $v_{\mathfrak r_j}V_{n_i}=0$ for $i<j$. Such indices can be selected successively using [the private-prime construction](../notes/2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md), each time taking $r_j$ larger than all the previous finite supports and outside the fixed bad level. Let $p$ be a sufficiently large inert prime, also excluding the divisors of the finitely many nonzero integers $v_{\mathfrak r_j}V_{n_j}$. For every $h\ge1$ and prescribed $k\ge4h$, on a positive-density set of auxiliary primes one may arrange **simultaneously** the exact depths $h,k$, the full old ray, a primitive Weil pairing $b_\ell$, and arbitrary values for
$$
        \big(d_\ell(V_{n_1\ell}),\ldots,d_\ell(V_{n_d\ell})\big)
                          \pmod {p^h}.                               \tag{12}
$$
In particular these raw readings may all be units. No assumption about either primary finiteness or the signed derivative enters this assertion.

Indeed the finite field used for the full deep auxiliary conditions, including the $p^h$-division points of $P,Q$ and splitting of $X^{p^h}-p$ if retained, is unramified above all of the $r_j$. At such good primes the $p$-power torsion and the two point-division torsors of the proper good elliptic model are finite étale; the old ray and the radical of $p$ are likewise unramified there. Include $\mu_{p^k}$ in this base field. The classes of the $V_{n_j}$ freely generate $(\mathbf Z/p^h)^d$ in its multiplicative group modulo $p^h$-th powers. Taking valuations above the largest marked index with a putative nonzero exponent, and then descending the triangular system, proves this: each ramification index is one and each diagonal valuation is coprime to $p$. Kummer theory therefore supplies the full independent group of translations of their $p^h$-th roots over the base. The deep auxiliary Frobenius already fixes their cyclotomic coefficients; choose a lift to prescribe the $d_\ell(V_{n_j})\bmod p^h$ arbitrarily. Reduction of the $p^k$ index to $p^h$ is the $p^h$ residue power symbol with the compatible root. Taking the conjugacy class and a marked prime above each underlying ideal gives the required Chebotarev family. Degree-two ideals have density zero, and choices of a marked prime and root are retained in (12). Coordinate safety for these fixed indices removes only a finite set. Since $c_{1,H}$ and hence $D_{H,\ell}$ are always divisible by $p^h$ on this ray, (5) reduces to $d_\ell(V_{n_j\ell})=2d_\ell(V_{n_j})\bmod p^h$ simultaneously, proving (12).

What reads the usual primary order is the *subtracted* index $d_\ell(V_{n_j\ell})-2d_\ell(V_{n_j})$ of (6). It is constrained on all these primes by the single native $D_{H,\ell}$ with multiplier $c(n_j)$. Thus the independent genuine residues in (12) can coexist with that shared constraint.
