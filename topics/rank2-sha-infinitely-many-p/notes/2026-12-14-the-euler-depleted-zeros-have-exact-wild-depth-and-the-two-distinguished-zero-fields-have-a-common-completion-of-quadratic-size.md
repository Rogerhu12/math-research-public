# The Euler-depleted zeros have exact wild depth and the two distinguished zero fields have a common completion of quadratic size

Let $p=\pi\bar\pi$ be sufficiently large and ordinary, let $j\ge1$ and $n=(p-1)p^j$. For the true Euler-depleted spatial function $H_p=G-G\circ[\pi]/(\bar\pi t(\pi))$, every original old pole disk contains exactly $pn$ zeros of $\partial^n H_p$, counted with multiplicities. Every such zero $Z$ has the single exact depth
$$
 v_\pi(t(Z-P))=\frac1{p-1}-\frac1{pn}
                    =\frac{1+p+\cdots+p^j}{p^{j+1}} .
 \tag{1}
$$
Thus its Weber completion has ramification index divisible by $p^{j+1}$.

Let $r_n,s_n$ be the two specific Weber zeros in the disk of the origin of $\partial^nG$ and $\partial^nH_p$, respectively, which give [the actual central interpolation](2026-12-14-an-integral-weber-zero-curve-over-the-marked-base-field-and-one-fixed-division-shell-on-the-actual-critical-zeros-converging-to-the-native-quadratic-coefficient.md). There is a constant $C_G$ such that, for all $j\ge C_Gp$, the compositum $J=K(r_n,s_n)$ has a place over $\pi$ of ramification index divisible by
$$
                              p^{j+1}(p^j-1).
 \tag{2}
$$
At the marked embedding it has local degree one and $v_\pi(r_n-s_n)=n+v_\pi(r_n)$. For fixed $p$ its degree is consequently of order $n^2$ as $j$ grows, and
$$
                  [K(r_n)\cap K(s_n):K]\ll_G p^2
 \tag{3}
$$
on the indicated range. The two actual algebraic approximants become arbitrarily close at their marked place while their field degrees grow almost independently.

## Comparing the two terms in each annulus

Put $e=p-1$, and write $v=v_\pi(t(Z-P))>0$. At $P$ the raw derivative has pole order $n+1$. Its reduction as a rational function has pole order $p$, and its entire characteristic-zero zero divisor in this disk has $n+1-p$ points with multiplicity, all at formal-parameter valuation $1/e$. These facts follow from [the first-circle calculation](2026-12-14-every-zero-in-an-old-pole-disk-at-the-genuine-central-approximating-weights-is-closer-to-a-unique-first-connected-division-point-and-contains-its-tame-field.md). The local preparation of $t^{n+1}\partial^nG$ has a unit factor. The constant coefficient has valuation $v_p(n!)=n/e-1$. Consequently the raw valuation at $Z$ is
$$
 \begin{cases}
             -p v,&0<v<1/e,\\
             \ge -p/e,&v=1/e,\\
             v_p(n!)-(n+1)v,&v>1/e.
 \end{cases}
 \tag{4}
$$
The same is true at the old pole $[\pi]P$. The centered parameter of $[\pi]Z$ there has valuation $v'=\min(1+v,pv)$ if $v\ne1/e$, and $v'\ge p/e$ at equality. This follows from the ordinary height-one multiplication series, or from the binomial formal group after an integral unramified trivialization.

The second term in the depleted derivative has valuation $n$ plus the raw valuation at $[\pi]Z$. When $0<v<1/(pe)$ it has valuation $n-p^2v$, strictly above $-pv$. At $v=1/(pe)$ its valuation is at least $n-p/e$, which is still strictly above the first. In the middle interval $1/(pe)<v<1/e$ the two valuations can agree only when
$$
                   -pv=n+v_p(n!)-(n+1)pv.
$$
This gives precisely (1). At $v=1/e$ the second term has valuation at most $-1-p/e$, below the first; if its argument is the pole itself there is no zero. For $v>1/e$ it is exactly one unit of valuation below the first. Thus every zero in this old disk lies on the radius (1).

There are $p$ distinct generic poles in the disk, the preimages of $[\pi]P$, and all are simple before differentiating. At the shared old pole the residue of $H_p$ is $r_P(1-1/p)\ne0$ by [the exact separation theorem](2026-12-14-the-exact-distance-between-the-two-actual-critical-zeros-and-a-uniform-lower-bound-for-the-degree-of-their-compositum.md). The generic total polar multiplicity in the disk is therefore $p(n+1)$. The vertical valuation of $\partial^nH_p$ is zero, and its reduction agrees with the raw derivative because the second term is $\pi^n$ times a vertically integral pullback. Its reduced pole order at $P$ is $p$. Specializing the signed principal divisor on the good model gives exactly $p(n+1)-p=pn$ zeros there. Equivalently one may clear all the pole sections in the disk and apply preparation. The fraction in (1) is reduced with denominator $p^{j+1}$. Since the Weber map is étale at $P$ and the old marking is unramified, its local ramification index is divisible by that denominator.

## Simultaneous conjugates of the two specified roots

Put $g_0=\deg(G:\mathbf P^1_u\to\mathbf P^1)$ for the Weber coordinate $u=x^{-3}$. Away from the old poles both reduced rational functions are a nonzero scalar times $G^p-a_pG$. Thus at most $p g_0$ geometric conjugates of either distinguished root lie outside all old pole disks, counted with multiplicity. In the old disks every completion of the raw root has index divisible by $p^j-1$ by [the exact inner-circle theorem](2026-12-14-the-exact-depth-of-every-undepleted-critical-zero-beyond-its-first-connected-division-point-and-all-derivative-valuations-at-that-point.md). Every such completion of the depleted root has index divisible by $p^{j+1}$ by (1).

The degrees of each of the two roots exceed $2p g_0$ for $j\ge C_Gp$. Indeed both have marked valuation at least $2(j+1)$. For either lift to $E$, of absolute old-field degree $D$, the single marked local height gives $2(j+1)\log p\le 6D(\widehat h+O_G(1))$. The [uniform height estimates for both rows](2026-12-14-the-exact-distance-between-the-two-actual-critical-zeros-and-a-uniform-lower-bound-for-the-degree-of-their-compositum.md) bound the height by $\frac12\log D+\frac12\log p+O_G(1)$, and $D$ is at most a fixed constant times the Weber degree. A Weber degree at most $2p g_0$ would force $j\ll_G p$. Choosing $C_G$ larger proves the assertion.

Give all embeddings of $J$ over $K$ into an algebraic closure of $K_\pi$ equal weight. Restriction is uniform on the embeddings of each of its two subfields. For each row the probability of missing its old disks is strictly less than one half, so there is a joint embedding which meets old disks in both rows. At its corresponding place the compositum has ramification index divisible by the two coprime integers in (2). This proves (2). The marked embedding and the distance statement are given by exact separation.

Finally the two degrees are at most $O_G(n)$ and $O_G(pn)$ by the generic divisors. The elementary inequality
$$
 [K(r_n)\cap K(s_n):K]\,[J:K]\le [K(r_n):K][K(s_n):K]
$$
proves (3) upon substituting (2) and $n=(p-1)p^j$. The marked agreement and the opposite ramification concern genuine roots of the original central interpolation system; their degree growth alone does not determine its quadratic coefficient.
