# R50. The ordinary moving Hecke trace of the fixed Gaussian difference germ

**已证明（中间结论）。** Use either original signed theta row $F=F_\theta$ and the fixed, center-normalized $H_\alpha$ of [R44](R44-fixed-gaussian-difference-equation-and-original-moving-hecke-trace.md). At a sufficiently large Gaussian split prime $p$ prime to $\alpha\bar\alpha$, use the marked ordinary target and the coordinate $q=1+s$ of [R49](R49-ordinary-serre-tate-measure-and-the-original-signed-square.md). Write $G(q)=B(t(s))F(t(s))$, $H(q)=B(t(s))H_\alpha(t(s))$ and let $\gamma$ be the fixed Gaussian action on $X$. Thus $\gamma\in\mathbf Z_p^\times$ has infinite order and $H(q^\gamma)-H(q)=G(q)$ at $q=1$. Write $L=\log_p(1+p)$, $K=K_\theta$ for (4) of R49.

On the target disk before the primitive $p^2$-th roots, $H$ has a canonical extension by finitely many logarithms at the nontrivial $p$-th roots. Its complete $p$-root trace is regular at the source center and satisfies
$$
 \boxed{\quad \left.\frac1p\sum_{\zeta^p=1}H(\zeta q)\right|_{q=1}
                    = -\frac{L}{\log_p\gamma}\,K'(0).\quad}      \tag{1}
$$
Here one first sums the logarithmic terms by their norm, as proved below. If $\gamma\bmod p$ generates $\mathbf F_p^\times$, every summand itself extends analytically at the first roots. These are the actual $p$ étale-degree-side targets, including the horizontal étale target: using the inverse transported source marking if necessary, Katz's lifting formula describes them by the full root fiber of a $p$-th power, and at the source center their ST parameters are precisely $\mu_p$. Formula (1) is in the $B$ frame of the designated target.

For the full moving weight-one trace assume in addition that $p$ splits in the full Gaussian ray of the common fine marking. Specifically choose a generator $\pi\bar\pi=p$, $v_p(\pi)=1$, with $\pi,\bar\pi\equiv1$ on the marking. Then both horizontal quotient centers are identified with that same marked source by the actual endomorphisms and $r=\pi/\bar\pi=p/\bar\pi^2$. For a scalar in the $B$ frame define the actual normalized operator
$$
 \mathcal T H(q)=\frac1p\left\{\pi H(q^r)+
            \bar\pi\sum_{Y^p=q^{\bar\pi^2}} H(Y)\right\}.         \tag{2}
$$
The full moving identity of ordinary germs at the source is
$$
 \boxed{\quad(\mathcal T-a_p)H(q)
             =-\bar\pi\,\frac{L}{\log_p\gamma}K'(0).\quad}       \tag{3}
$$
Here $a_p=\theta(\mathfrak p)+\theta(\bar{\mathfrak p})$, equal to $2$ when the ray also contains the conductor of $\theta$, as it does for the common R23 data. In the original raw frame the right side is divided by $B$. Hence original usual infinity at such a prime gives the homogeneous moving Hecke equation for this fixed characteristic-zero formal germ. The proof includes all $p-1$ nonhorizontal targets.

## Extension of the one fixed germ

For a strict disk $|q-1|\le R$ with
$$
       p^{-1/(p-1)}<R<p^{-1/(p(p-1))}
$$
the only zeros of $\log q$ are the $p$-th roots of unity, each simple. Indeed $q^{p^n}\to1$ for $|q-1|<1$ and $\log$ is injective in a sufficiently small disk. This checks both the known kernel and the listed valuations of its first two nontrivial shells. On this disk consider the based primitive $I$ of $G(q)d\log\log q$. At $1$ it is regular since $G(1)=0$, with $I(1)=0$. Its only possible logarithmic residues are $G(\zeta)$ at the other first roots. For $\zeta\ne1$ put $\mathcal L_\zeta(q)=\log((q-\zeta)/(1-\zeta))$, normalized to zero at $q=1$. On the disk $I$ is an analytic function plus $\sum_{\zeta\ne1}G(\zeta)\mathcal L_\zeta$. Indeed subtract the simple polar differentials on a slightly larger disk before the next roots, then integrate its analytic remainder on the stated smaller disk. The sum of the residues is zero, at every split prime in question: $\frac1p\sum_{\zeta^p=1}G(\zeta)=\mu_F(p\mathbf Z_p)=G(1)-K(0)=0$ by R49(2),(4),(6).

Here are details of the extension of $H$ even when the tame angular action is not transitive. Adjoin to the radius-$R$ Tate algebra the finite-dimensional vector space on the $\mathcal L_\zeta$, with its coefficient maximum norm, using $R$ in the value group after scalar extension. An expression in this direct sum is determined by its analytic germ at $1$, since a relation differentiated on the larger disk has zero residues at all $\zeta$ and then has zero analytic part. For $e\in\mathbf Z_p^\times$ the substitution $P_e:q\mapsto q^e$ acts on this space. It permutes the residues by the permutation on $\mu_p$, with the difference between each substituted logarithm and its normalized permuted logarithm analytic. In fact the quotient of their normalized arguments is an analytic unit taking value one at $1$. Its logarithm is analytic on the closed disk, by the one-variable unit criterion after normalizing the disk coordinate.

Let $s_0$ be the order of $\gamma$ modulo $p$. For $e_k=\gamma^{s_0 p^k}$ the substitutions converge in operator norm to the identity. On the Tate algebra this follows from $\|q^{e_k}-q\|_R/R\to0$, by coefficientwise convergence of bounded binomial coefficients and uniform control of the tails. On the added basis, $e_k$ fixes every $\zeta$ and $(q^{e_k}-\zeta)/(q-\zeta)\to1$ in the Tate algebra: division of the difference by $q-\zeta$ costs at most $R^{-1}$ in Gauss norm. The logarithms of these quotients therefore tend uniformly to zero. All other fixed $P_e$ are bounded operators as well.

Now average $I(q^{\gamma^j})$ over $0\le j<s_0p^k$ with factor $(s_0p^k)^{-1}$. On each such disk the averages converge in the enlarged Banach space. Indeed for a sufficiently large starting $k$, putting $D_0=P_{e_k}-1$ with $\|D_0\|<1$, the subsequent normalized averaging operator is
$$
 \sum_{a=0}^{p^u-1}\frac{\binom{p^u-1}{a}}{a+1}D_0^a
 \ \longrightarrow\ \sum_{a\ge0}\frac{(-1)^a}{a+1}D_0^a .
$$
The geometric bound times $|a+1|_p^{-1}$ proves convergence in norm, as in R44. At the center $I=\sum_{m>0}\kappa_{\theta,m}(C\log q)^m/m$ by R49(1). The average multiplier at degree $m>0$ tends to $m\log_p\gamma/(\gamma^m-1)$, proving that the limit is $(\log_p\gamma)H(q)$ as a normalized germ and hence in the stated extension. Each residue of the limit is the mean of $G(\zeta)$ on the $\gamma$ orbit through that root. Thus their full sum remains zero, and they all vanish when $s_0=p-1$. These assertions require no condition on the first principal digit of $\gamma$.

For arbitrary $s_0$, choose any branch of the $p$-adic logarithm when evaluating away from the roots. For a normalized logarithm, summation over the complete fiber $Y^p=w$ gives $\log((w-1)/(1-\zeta)^p)$, by taking the product of all $Y-\zeta$. Consequently the common logarithmic term in $w-1$ vanishes in the trace of $H$ by the zero sum of its residues. The remaining constant is independent of the logarithm branch since all $1-\zeta$ here have the same valuation. The trace of the analytic part is analytic near $w=1$ by the finite power correspondence. In particular (1) and (2) have a regular source value even when individual summands have logarithms at their centers.

## Recovering the constant from the actual prime-weight sequence

Project temporarily by the independent finite tame average $P_0 h(q)=(p-1)^{-1}\sum_{\epsilon\in\mu_{p-1}}h(q^\epsilon)$. Since the finite action is transitive on $\mu_p-\{1\}$, $J=P_0H$ is analytic on every preceding disk. The central value of its full $p$-root trace is the same as that of $H$. Indeed on the punctured source the full root lists are permuted under powering by $\epsilon$, with source $w$ simultaneously sent to $w^\epsilon$. Taking the finite average and then the regular source value $w=1$ leaves it unchanged. This uses the analytic continuation established by the norm calculation, without individually assigning values at logarithmic singularities.

Choose $R$ additionally satisfying $R>p^{-1/p}$, which is possible before the next shell. The power map $w=q^p$ on this closed disk is finite free of degree $p$ onto the disk of radius $R^p$ about $1$. More explicitly the relation $(1+(q-1))^p-w=0$ has dominant leading nonconstant term $(q-1)^p$ on the boundary, since $R^{p-1}>1/p$. Weierstrass division makes the Tate algebra free over the target with basis $1,q,\ldots,q^{p-1}$, by the triangular change from the basis in $q-1$. Hence write $J(q)=\sum_{j=0}^{p-1}q^j J_j(q^p)$. Its full fiber mean is $J_0(w)$. On term $j$, the operator $D=q\partial_q$ becomes $j+pD_w$ with $D_w=w\partial_w$. One has $\|pD_w\|\le p^{-1}R^{-p}<1$. For $m_\nu=(p-1)p^\nu$, the powers $(j+pD_w)^{m_\nu}$ tend in operator norm to $1$ if $1\le j<p$, and to $0$ if $j=0$. For $j$ a unit this follows from $j^{m_\nu}\to1$ and the convergence $(1+V)^{p^\nu}\to1$ for a Banach-algebra element of norm $<1$, by binomial expansion. Consequently
$$
       \lim_\nu (D^{m_\nu}J)(1)
             =J(1)-J_0(1)= -\frac1p\left.\sum_{\zeta^p=1}
                                                        H(\zeta q)\right|_{q=1}.
$$
At these $m_\nu$ the finite average leaves the central $D^{m_\nu}$ unchanged, while (1) of R44 and (3) of R49 give $(D^{m_\nu}H)(1)=d_{\theta,m_\nu}/(\gamma^{m_\nu}-1)$. By integrality of the original measure this numerator differs from $K((1+p)^{m_\nu}-1)$ by an element of $p^{m_\nu}W$. Since $K(0)=0$ and $\log_p\gamma\ne0$, the limit is $L K'(0)/\log_p\gamma$. This proves (1). The temporary full tame average was removed from the result by the preceding complete-fiber calculation.

## Exact horizontal and nonhorizontal Hecke terms on the full ray

Use the same physical Tate bases on the source and the centers of the two targets identified by $[\pi]$ and $[\bar\pi]$. Katz's homomorphism-lifting formula states $Y^{\bar\beta}=q^\beta$ where $\beta$ is the differential embedding of the reduced Gaussian morphism, acting as $\bar\beta$ on the physical Tate module. For $\beta=\pi$ it gives the unique connected-side branch $Y=q^r$. For $\beta=\bar\pi$ it gives precisely $Y^p=q^{\bar\pi^2}$, including the étale horizontal branch $Y=q^{1/r}$ as a characteristic-zero germ at $q=1$. On this latter side each one of the $p$ roots yields a unique lifted isogeny by Katz's criterion. They share the same reduced étale quotient. Together with the connected-side isogeny they account for the full degree-$p$ correspondence. On $q=1$ the $p-1$ roots different from $1$ are exactly the noncoordinate lines of R18. The full ray assumption ensures the two central markings are literally the designated marking.

For the algebraic differential multiplier $\lambda$ the frame identity is $\lambda B_{\rm src}=\beta B_{\rm tgt}$ in each indicated family. On a horizontal germ this is exactly the mother calculation using $Z\mapsto(\beta/\bar\beta) Z$ in characteristic zero, valid for either Gaussian norm-$p$ endomorphism. It holds throughout the connected-side disk by analytic continuation. For the other family use $Y$ as parameter on the connected covering disk, $q=Y^{p/\bar\pi^2}$. There the universal lift of the reduced étale isogeny has analytic multiplier by the same Serre–Tate lifting formula. In a neighborhood of $Y=1$ it agrees with the horizontal germ, so the cleared identity holds throughout that disk by the one-variable identity theorem. This proves that the single factor $\bar\pi$ in (2) applies to all $p$ transported targets. With weight-one normalization $T_p=p^{-1}\sum_C q_C^*$ this proves (2) and $\mathcal T G=a_pG$ for the R23 unramified dihedral vector. For instance, differentiating at the source gives the exact depletion at any nonnegative $m$ on this full ray:
$$
 \int_{\mathbf Z_p^\times}x^m\,d\mu_F
 =\left(1-\frac{a_pr^m}{\bar\pi}+\frac{r^{2m}}{\bar\pi^2}\right)d_{F,m}.
 \tag{4}
$$
To check it, $D^m$ applied to the full $p$-root sum in (2) gives $p r^{-m}\int_{p\mathbf Z_p}x^m\,d\mu_F$, and the connected branch gives $r^m d_{F,m}$. The central character at this split prime is one.

The Gaussian substitution commutes with $\mathcal T$: each $Y\mapsto Y^\gamma$ permutes the full target list for $q\mapsto q^\gamma$, and the connected power commutes as well. This holds on punctured disks with the same choice of logarithm and therefore for the regularized traces. Since $H(q^\gamma)-H(q)=G(q)$ in the logarithmic extension and $\mathcal T G=a_pG$, the difference $\mathcal T H-a_pH$ is regular at the source center and invariant under $q\mapsto q^\gamma$. The characteristic-zero $\log q$ coordinate makes an invariant germ constant. At $q=1$ the connected term and $H(1)$ both vanish, so (1) gives the constant in (3).

The two horizontal contributions cannot be extracted as a vanishing pair. In the formal variable $\log q$ their degree-four sum before the factor $1/p$ is
$$
       \frac{C^4\kappa_{\theta,4}}{\gamma^4-1}
                      \bigl(\pi r^4+\bar\pi r^{-4}\bigr)\ne0 .
$$
The first factor is nonzero by R25 and the last summands have respective $p$-valuations $5,-4$. Even after subtracting the full scalar $p a_pH$, the term of valuation $-4$ in the parenthesis persists. Thus when the full homogeneous equation holds, the $p-1$ nonhorizontal branches supply a nonzero compensating germ. Equations (1)–(4) identify the original ordinary obstruction in the complete moving correspondence. They do not assert a separate vanishing of the horizontal germs or give a common complex interpretation of the continued nonhorizontal values.
