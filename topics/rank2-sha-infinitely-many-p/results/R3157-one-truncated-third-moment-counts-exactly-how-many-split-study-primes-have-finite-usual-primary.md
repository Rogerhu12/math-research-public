# R3157 — One truncated third moment counts exactly how many split study primes have finite usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-truncated-third-moment-counts-exactly-how-many-split-study-primes-have-finite-usual-primary.md)。以下保留全部证明正文。

# One truncated third moment counts exactly how many split study primes have finite usual primary

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $\mathcal P$ be all sufficiently large split rational primes, omitting a fixed finite initial range as in the [all-split theorem](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md). Use the [single auxiliary trace test](../notes/2026-12-13-no-density-loss-at-polylogarithmic-height-and-degree-by-using-nonfaithful-traces-at-a-single-auxiliary-prime.md) with $\varepsilon=1$ throughout. Thus the point class at $p^b$ is the actual $Y_b$ modulo $p^b$, the auxiliary field uses one Frobenius fixed field and one real quadratic adjunction, and the representative has height at most $(\log q)^4$ and entire reduction annihilator $(p^b)$. No localization index, primary order or character value is used to select a successful test.

At each degree-one prime $\mathfrak q$ of $K$ of rational norm $q\nmid30$, put
$$
 D(\mathfrak q)=\operatorname{lcm}
       \{p^b:p\in\mathcal P,\ p\ne q,\ b\ge1,\ \text{the test succeeds at }\mathfrak q\}.
$$
Use one fixed orientation at each study prime and the empty lcm one. There is the pointwise size bound
$$
                       D(\mathfrak q)^3\mid \# A(\mathbf F_q).
$$
Indeed a successful mark forces the two CM group exponents at $p$ to be at least $b,2b$ in that order, by the [local criterion](../notes/2026-12-13-the-density-exponent-of-small-primitive-lifts-of-the-original-point-is-three-or-four-according-to-the-entire-usual-primary.md). In particular the lcm and the search are finite. Define the truncated moment
$$
          M(Z)=\lim_{X\to\infty}
             \frac1{\pi_K(X)}
             \sum_{\substack{\mathrm N\mathfrak q\le X,\ \deg\mathfrak q=1\\
                        q\nmid30,\ D(\mathfrak q)\le Z}} D(\mathfrak q)^3,
                  \qquad Z\ge1,
$$
where $\pi_K$ counts prime ideals. The limit exists. Let $m$ be the number of $p\in\mathcal P$ with **finite entire usual** $\Sha(A/\mathbf Q)[p^\infty]$, allowing infinity. We obtain
$$
               \boxed{\displaystyle
                 \lim_{Z\to\infty}\frac{\log M(Z)}{\log\log Z}
                         =m+\tfrac12 .}                                \tag{1}
$$
More precisely if $m$ is finite then $M(Z)\sim C_A(\log Z)^{m+1/2}$ with a strictly positive constant depending also on the initial exclusions. If $m$ is infinite this moment grows faster than every fixed power of $\log Z$.

The earlier [joint law of the quadratic halves](../notes/2026-12-13-an-entire-joint-law-over-all-study-primes-on-one-rational-reduction-and-an-unconditional-fourth-root-asymptotic.md) used different fields, a restricted set of study primes, and one depth selected by the reduction order. Here the maximum over all depths matters. In fact the success events are not in general nested.

## A coherent valuation across depths

Write $k=k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]$ with infinity allowed. At the two CM coefficients put $g_x,g_y$ equal to the valuations of Frobenius minus one as in the local criterion. When $g_x,g_y\ge b$, let $j_b$ be the valuation truncated at $b$ of the $x$-component of $\widetilde Y_b$ modulo $p^b$.

For successive levels,
$$
                  Y_{b+1}\equiv u_bY_b\bmod p^b A(L_{b+1})
                         \qquad(u_b\in\mathbf Z_p^\times).             \tag{2}
$$
To check this let $P_b=e_\theta X_b$ in the connected component, $P_0=0$, and $\alpha$ be the ordinary unit root. Trace compatibility of $\alpha^{-b}(P_b-\alpha^{-1}P_{b-1})$ in the [direct point calculation](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md) gives
$\operatorname{Tr}P_{b+1}=a_p P_b-P_{b-1}$ since $a_p=\alpha+p/\alpha$. The point trace follows also from the Hecke relation at the descending graph, where precisely one neighbor returns to the parent. The moment modulo $p^b$ uses only this tame exponent and coefficient as in the all-split theorem. On reducing the weights from level $b+1$ to $b$, the lifts of each unit give the trace to level $b$. On a parent point at level $b-1$ there are $p$ lifts per unit and the sum of their weights is $p$ times the earlier weight modulo $p^b$ (use the sum of all lifts of the inverse label). Thus
$$
            Y_{b+1}\equiv a_pY_b-pY_{b-1}\pmod {p^b},
$$
with zero parent at $b=1$. Take $u_1=a_p$ and $u_b=a_p-p/u_{b-1}$ for $b\ge2$. They are units by ordinarity and induction proves (2). Consequently $j_b=\min(b,j_{b+1})$ whenever the deeper mark is defined, since reductions at compatible places can be used and changing the place only scales the class by a unit.

It suffices at first to work with the finite Frobenius conditions
$$
       E_b:\qquad g_x\ge b,\qquad g_y\ge 2b,\qquad
                           j_b=\min(b,g_x-b).                         \tag{3}
$$
At each fixed level the difference from the actual test has density zero by the single auxiliary trace theorem. In the Haar distribution the scalar components are independent uniform units, and conditional on their finite residues fixing $A[p^b]$, $j_b$ is the valuation of a uniform element of $p^{\min(k,b)}\mathbf Z/p^b$. This holds upon fixing arbitrarily many further scalar digits: the Kummer image over $K^{\rm ab}$ already has full order $p^{(b-k)_+}$ in the indicated component, by the all-split theorem. It follows by counting in finite Galois groups and Chebotarev.

## The law of the largest exponent

Let $B_p$ be the largest successful exponent, zero if absent. Write $T_p(b)=\Pr(B_p\ge b)$ for the limiting law. Put
$$
       A_p^*=\frac1{(1-p^{-2})(1-p^{-3})},
       \qquad B_p^*=\frac1{(1-p^{-1})^2}.
$$
Then
$$
 T_p(b)=
   \begin{cases}
       B_p^*p^{-4b}, & b\le k,\\
       A_p^*p^{-3b-k}+(B_p^*-A_p^*)p^{-5b+k}, & b>k .
   \end{cases}                                                       \tag{4}
$$
For the proof first count $g_x,g_y\ge2b,\ j_b=b$. This event gives success at $b$, with probability $B_p^*p^{-4b}p^{\min(b,k)-b}$. Any other success at a level $d\ge b$ must have $j_d=c<b$ by (2) and (3): otherwise $g_x\ge d+b$ and the event already counted holds. For each such $c$ one must have $k\le c<b$, $g_x=d+c$, $g_y\ge2d$. These events over $(c,d)$ are disjoint, since the common valuation below $b$ is fixed and then $g_x$ determines $d$. Each has probability
$$
      p^{-d-c}\,\frac{p^{-2d}}{1-p^{-1}}\,(1-p^{-1})p^{k-c}
                         =p^{-3d+k-2c}.
$$
Summing over $d\ge b$ and $k\le c<b$ proves (4), including the empty sum. Passing to infinitely many depths costs no density error at fixed $p$, since a success with $d\ge h$ forces $g_x\ge h,g_y\ge2h$, of probability tending to zero. In particular the same law holds for the actual test even though its density-zero exceptions were asserted only level by level.

## Independence and passage to the actual lcm

For different $p$ the variables in (4) are independent. For any finite set of primes and depths the joint CM torsion scalars are full by inertia at the individual split primes, or by the CM formula on generators one at the old conductor and arbitrary specified units at the new primes. After fixing the scalars to the required depths, the images of $G_{K^{\rm ab}}$ in all the required Kummer translation groups form a product across the different study primes. Indeed each individual block is a $p$-group, the projections are onto the individual images, and the orders for different primes are coprime. On the primes with the required scalar splitting, translation by these images is uniform even conditional on all the scalar data. More explicitly, for any intersection of events (3), retain for each study prime just the deepest Kummer reading needed, since its valuation determines all shallower ones by (2). Each reading is uniform on the indicated ideal, independently across study primes, by the preceding product assertion. Chebotarev on the finite normal closures now gives product probabilities for all intersections, hence for all Boolean combinations as well.

Here is a uniform tail bound so that an exceptional set depending on a varying study prime cannot alter the law. A success at any level implies
$$
                \psi_A(\mathfrak q)-1\in\mathfrak p\bar{\mathfrak p}^{\,2}
$$
with the fixed orientation. For $p\le\log X$ the Hecke Siegel–Walfisz estimate over $K$ counts this event with probability $1/((p-1)\varphi(p^2))$ up to error $O_D((\log X)^{-D})$ for any fixed $D$ in the normalized count. This uses only the abelian torsion characters with conductor dividing a fixed old modulus times $(p^2)$, exactly as in the [polylogarithmic estimate](../notes/2026-12-13-polylogarithmic-height-and-degree-in-the-exact-density-test-for-the-genuine-heegner-point.md). For $p>\log X$ use the lattice instead. The nonzero difference has absolute value at most $1+\sqrt X$ and the shortest vector of this ideal has length $p^{3/2}$. Thus $p^3\le4X$ and there are $O(X/p^3)$ possibilities for the difference when it is possible at all. Each determines the prime ideal up to bounded multiplicity by the CM norm formula. The sum of these bounds divided by $\pi_K(X)$ is $O(1/\log X)$. Consequently the upper density of any success at $p>Y$ tends to zero as $Y\to\infty$. The fixed-prime depth bound above handles the remaining tails.

Thus $D$ has limiting distribution that of the almost surely finite product $\prod_{p\in\mathcal P}p^{B_p}$ with independent exponents (4). In particular $M(Z)$ is its truncated third moment. Notice that the proof uses the necessary scalar inequalities even on the exceptional sets of the small height construction.

## The half-integer exponent

For $0<s<1$ a single exponent gives the factor
$$
        F_p(s)=\mathbf E p^{(3-s)B_p}
             =1+(1-p^{s-3})\sum_{b\ge1}p^{(3-s)b}T_p(b).
$$
For finite $k$ formula (4) yields
$$
           \lim_{s\downarrow0}s F_p(s)
                   =\frac{p^{-k}}{(1-p^{-2})\log p}>0.
$$
For infinite $k$ we get
$$
         F_p(s)=
     \frac{1+\big((1-p^{s-3})B_p^*-1\big)p^{-1-s}}{1-p^{-1-s}}.
$$
The numerators over these primes have a product with positive finite limit, since they are $1+O(p^{-2})$ uniformly for $0<s<1$. If $m$ is finite the remaining denominator factors range over all split primes up to finitely many omissions. Their reciprocal product is asymptotic to a positive constant times $s^{-1/2}$ by the simple pole of $\zeta_K(1+s)$: the split Euler factors there are squared and the inert factors converge absolutely at one. Independence and monotone convergence for the partial products now give
$$
           \mathbf E D^{3-s}\sim C s^{-m-1/2}
                       \quad (s\downarrow0),\qquad 0<C<\infty .
$$
By the Laplace–Stieltjes form of the Hardy–Littlewood–Karamata theorem applied to the positive measure putting mass $n^3\Pr(D=n)$ at $\log n$, this gives
$$
              M(Z)\sim\frac{C}{\Gamma(m+3/2)}
                              (\log Z)^{m+1/2}.
$$
For the Tauberian step one may also dilate by $u=\log Z$ and divide the masses by $u^{m+1/2}$. Their Laplace transforms at $v>0$ tend to $Cv^{-m-1/2}$. Multiplying the measures by $e^{-x}$ first gives convergence of finite measures after $y=e^{-x}$ by convergence of all polynomial moments on $[0,1]$. The limiting undamped density is $Cx^{m-1/2}/\Gamma(m+1/2)$, with no atom at 1, giving the displayed result on $0\le x\le1$.

If $m$ is infinite, retain any $h\ge1$ primes with finite $k$ and impose zero exponents at every other prime. This event has positive probability because $\sum_p T_p(1)<\infty$ and each $T_p(1)<1$. Its contribution alone is asymptotic to a strictly positive constant times $(\log Z)^h$ by the same argument with the $h$ simple poles. Taking $h$ arbitrarily large proves (1). In particular the universal lower bound of order $\sqrt{\log Z}$ alone supplies no infinitude theorem. What is missing is superpolynomial growth in $\log Z$ for this one truncated moment.
