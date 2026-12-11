# R1894 — One closed CM isogeny path for all rational sources and their actual positive logarithm sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-closed-cm-isogeny-path-for-all-rational-sources-and-their-actual-positive-logarithm-sums.md)。以下保留全部证明正文。

# One closed CM isogeny path for all rational sources and their actual positive logarithm sums

Use the common rough squarefree divisor and the ordered cluster of [the simultaneous class number calculation, especially Section 4](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md). Choose $q<w$ there. In particular
$$
           q=d_q n-1,\qquad w=d_w n-1,\qquad q\asymp w,
                     \qquad h=h(-w),\qquad h/\sqrt w\longrightarrow\infty .
$$
We use the nonsplit auxiliary prime at $-w$ as there. Take exactly the $h$ marked rational sources $x$ of discriminant $-w$, with $\pi_x^2=-w$, $(\pi_x-1)/2$ integral preserving the marking, and $\nu(\pi_x)=1\bmod60$. Thus the order is
$$
                       \mathcal O=\mathbf Z[(1+\sqrt{-w})/2] .
$$
Only the maximal order and the selected marking root are used here. Write
$$
                 T=(\mathcal O/q)^\times/\mathbf F_q^\times
                        \simeq\mathbf F_{q^2}^\times/\mathbf F_q^\times .
$$
Every set of $q$-lines at a source is a torsor for this same cyclic group. Fix a surjection $\ell:T\to\mathbf Z/n$ and use the positive projection
$$
             f(y)=[d_w]\big(Y(y)+\pi_w Y(y)\big)
                             \in E(\mathbf F_w)[n]
$$
of [the common-modulus calculation](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md). Put $f_x(U)=f(y_U)$ for the actual quotient by $U$. The full sum at each source satisfies $\sum_U f_x(U)=0$ by $a_q(E)=0$ and the clearing of the cuspidal images in $Y$.

We give a way of combining all sources using **one fixed closed path of horizontal isogenies**. Every edge has the same degree, prime to $2Nwq$, and intertwines the selected $\pi_x$ and the cyclic marking of order $N=24300$. All paths used for observing the lines can also be taken of one fixed degree. Choose just one starting $q$-line, with subsequent starting lines forced by transport along this path. The only remaining choice is where to start one traversal of the path.

**Theorem.** For a suitable single starting line, a positive proportion of the $h$ starting positions give a nonconstant function of the one common $q$-line label after adding all $h$ sources with their logarithm weights and positive Frobenius projections. This holds both with fixed logarithm origins and with origins transported afresh in each traversal, with the two proportions counted separately. For each such nonconstant sum some prime $p\mid n$ detects nonconstancy. The pair of conjugate lines under the source Frobenius can be kept combined as well.

The construction and its monodromy are fixed before testing any of the values $f_x(U)$. In particular it does not require independent angular choices at the individual sources.

## 1. Three distinct values on most rational sources

As in [the balanced-source calculation, Section 1](../notes/2026-12-11-balanced-sources-and-isolated-actual-directions-with-the-common-modulus-and-positive-frobenius-projection.md), the positive projection on rational vertices is $[2d_w]Y$ and has uniformly bounded fibers there for the fixed list of multipliers. Split the $h$ selected rational sources into three sets with disjoint sets of $f$-values, each of cardinality $\gg h$. This is possible for large $h$ by grouping equal values. Use these sets as targets in the marked supersingular $q$-graph. For any of them, the number of sources missing the set is
$$
                         O\big(w^2/(qh)\big)=o(h)
$$
by the weight-two bound on the complement of constants, since $q\asymp w$ and $h^2/w\to\infty$. Consequently all but $o(h)$ of the selected sources have at least three distinct values of $f_x(U)$ in the full $n$-torsion group. This part uses no choice of a detecting prime.

## 2. A circuit with common degree and prescribed transport

Order the $h$ sources in any fixed order $x_0,\ldots,x_{h-1}$. By the CM description they form a torsor under $\mathrm{Pic}(\mathcal O)$ with the marking root fixed. The class group has odd order by genus theory for the prime discriminant $-w$. Hence for each $i$ there is an ideal $\mathfrak b_i$ prime to $2Nwq$ whose square carries $x_0$ to $x_i$. We can impose this coprimality by choosing representatives of the classes away from any finite set. Take $\mathfrak b_0=(1)$. Let
$$
                       \beta_i:x_0\longrightarrow x_i,
              \qquad \deg\beta_i=b_i^2,\qquad b_i=\mathrm N\mathfrak b_i
$$
be the isogeny of $\mathfrak b_i^2$. It intertwines the chosen Frobenius endomorphisms by the oriented CM action, hence is defined over $\mathbf F_w$ with the indicated rational models. It respects the marked subgroups, which are transported by the same ideal action. The dual isogeny respects them in reverse since the degree is a unit at $N$. The only oriented unit ambiguity is a sign and has no effect on the line action.

Choose $\alpha\in\mathcal O$ with $\alpha\equiv1\bmod 2Nw\mathcal O$ and with reduction generating $T$ projectively. This is possible by the Chinese remainder theorem. If desired one can take $(\alpha)$ of rational prime norm by taking a degree-one prime in this ray class modulo $2Nwq$ and adjusting its generator. Only the congruences are needed. Write $b=\mathrm N\alpha$. Multiplication by $\alpha$ at $x_0$ respects the marking and the chosen Frobenius. Use the edges
$$
     \beta_{i+1}\widehat\beta_i\quad(0\le i<h-1),\qquad
                      \alpha^2\beta_0\widehat\beta_{h-1}
                                     \quad(i=h-1)
$$
with $\beta_0$ the identity. They have square degrees prime to $2Nwq$. Choose a common multiple $D$ of their positive square roots with the same coprimality. Compose each edge with multiplication by $D$ divided by that square root. We now have $h$ fixed edges of degree $D^2$. The additional scalar multiplications preserve all the marked directions and induce the identity on the projective $q$-lines.

The transport around one full circuit on the $q$-lines is
$$
                             t=[\alpha]^2\in T.                    \tag{1}
$$
Indeed the adjacent $\widehat\beta_i\beta_i$ are scalar and all the edges are $\mathcal O$-linear. The same transport occurs at every starting point. It generates $T^2$, of index two, and $\ell(t)$ is a unit modulo $n$ since $n$ is odd. A prefix of $j$ edges, $0\le j\le h-1$, can be followed by multiplication by $D^{h-1-j}$ at its endpoint. Thus the paths from a given start to all observed sources have the identical degree $D^{2(h-1)}$ without changing their action on the lines. This gives all the required transports on the same markings.

## 3. Two consecutive starts

Choose one line $U_0$ at $x_0$. Write $U_i$ for its successive transports in the first traversal. In particular $U_h=t U_0$. Label a common line by $z\in T$. Starting at $x_j$ with line $z U_j$, traverse the circuit once and record the line at each source when first reached. The recorded lines are $zU_i$ for $i\ge j$ and $tzU_i$ for $i<j$. This holds because all the transports intertwine $T$ and (1) is the full monodromy. Consecutive starts $j,j+1$ therefore differ at just $x_j$, with **the same** paths around the circuit and the same initial choice $U_0$.

For the fixed origins put
$$
              W_i(z)=\ell(z) f_{x_i}(z U_i),\qquad
            A_j(z)=\sum_{i\ge j}W_i(z)+\sum_{i<j}W_i(tz).
$$
These are the actual logarithms measured from the origins $U_i$ in the first traversal. Alternatively, with origins given afresh by transport of $U_j$ one gets
$$
            A'_j(z)=\ell(z)\left(
                    \sum_{i\ge j}f_{x_i}(z U_i)
                        +\sum_{i<j} f_{x_i}(tz U_i)\right).
$$
Both conventions give exactly the same total on summing over $z$, since each unweighted source list has sum zero. In the first convention each summand even keeps its original logarithm when its label changes. For $0\le j<h-1$ we have
$$
 \begin{aligned}
         A_{j+1}(z)-A_j(z)&=W_j(tz)-W_j(z),\\
         A'_{j+1}(z)-A'_j(z)
              &=\ell(z)\big(f_{x_j}(tz U_j)-f_{x_j}(z U_j)\big).
 \end{aligned}                                                       \tag{2}
$$
These are equalities of functions on one common cyclic group, with no terms from any other source.

## 4. One initial line works at many consecutive pairs of starts

For each source of Section 1 with at least three distinct values, choose two lines $V_i,tV_i$ with
$$
                           f_{x_i}(V_i)\ne f_{x_i}(tV_i).
$$
Such a pair exists because translation by $t$ has just two orbits. Take a prime $p_i\mid n$ whose projection distinguishes these two values. For a uniform initial $U_0$ the transported line $U_i$ is uniform. Writing $V_i=z_i U_i$, both $\ell(z_i)$ and $\ell(tz_i)$ are nonzero modulo $p_i$ except with probability $2/p_i$, since $\ell(t)$ is a unit. By averaging there is **one** initial $U_0$ for which these two conditions hold at at least
$$
                       (1-2/p_{\min}-o(1))h
$$
sources, with $p_{\min}$ the smallest prime divisor of $n$. We call those sources good. Only the starting line is selected by this argument, and the line $V_i$ is used for the proof alone.

At a good source the second difference in (2) is nonzero at $z_i$ modulo $p_i$, and vanishes at the identity. For the first difference, suppose it were a constant $c$ after projection. On each orbit of $t$, the function $W_i(z)$ would have the form
$$
                       W_i(z)=\ell(z)\,c/\ell(t)
                                                    \pmod{p_i}.
$$
Indeed every orbit contains a point of zero logarithm modulo $p_i$, where $W_i$ vanishes, and the claimed formula follows by adding the constant difference. On both orbits the slope is the same. It would follow that the two values at $V_i,tV_i$ are equal after projection since their logarithms are nonzero. This contradicts the choice of $p_i$. Thus both differences in (2) are nonconstant after projection.

Each good edge between consecutive starts forces a nonconstant function at at least one endpoint, for each convention. Every start belongs to at most two such edges. Discarding the last possible wrap-around edge gives at least
$$
                        (1/2-1/p_{\min}-o(1))h
$$
nonconstant starts for each convention, which proves the theorem.

Finally the projective class of $\pi_x$ is the same element of order two in $T$ for every source. Its logarithm is zero and $y_{\pi_x U}$ is the Frobenius conjugate of $y_U$, defined over $\mathbf F_{w^2}$ because $\pi_x^2$ is scalar. Thus the positive projection takes equal values at the two lines. Grouping each such pair on the common label set multiplies its value by two, a unit at all the detecting primes. The nonconstancy is preserved.

The argument distinguishes the common line label up to this pairing. The complete sum over that label is unchanged by the starting position, and its nonvanishing does not follow from (2).
