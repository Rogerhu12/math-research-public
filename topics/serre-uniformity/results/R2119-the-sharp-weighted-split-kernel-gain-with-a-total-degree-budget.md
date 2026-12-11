# The sharp weighted split-kernel gain with a total degree budget

Retain $W_{\rm out},H,p$ of [the two-torus calculation](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). Put
$$
         L=\log p,\qquad l=\log L,\qquad \mathcal C=\sqrt{2\log 2}.
$$
For every fixed $c<\mathcal C$ the simultaneous estimates of [the conductor theorem](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) hold with
$$
          \eta=\exp(-c\sqrt{L/l}),\qquad W_{\rm out}\ll_c \eta H .
                                                                    \tag{1}
$$
We give the matching leading constant for the following optimization in [the divisor operator](R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings.md). Allow squarefree products of primes $q\equiv1\bmod4$. On finitely supported vectors let
$$
       (Ra)_m=\sum_{f\mid m}\frac{2^{\omega(m/f)}}{\sqrt{m/f}}a_f .
$$
Then
$$
 \log\sup_{\substack{\varnothing\ne S,\ Y=\sum_{m\in S}m\le p\\
                              \Vert a\Vert_2=1,\ a\ge0}}
        \frac{\sum_{m\in S}\sqrt m\,(Ra)_m}{\sqrt Y}
              =(\mathcal C+o(1))\sqrt{L/l}.                         \tag{2}
$$
This specifies the limitation for this degree budget and transfer, without an optimality claim for the arithmetic bound itself. The sum of degrees in (2) matters even when all the individual degrees are much smaller than $p$.

## 1. Upper bound by changing the input norm

Set $A=(\log2)/2$, $\delta=\sqrt{A/(L l)}$ and $1/v=1/2+\delta$. Use the transpose of $R$ on the vector $x_m=\sqrt m\,\mathbf1_S(m)$. For $z_m=m^\delta x_m$ we have $\Vert z\Vert_v=Y^{1/v}$. Thus the expression in (2) is bounded above by $p^\delta$ times the $v$-to-$2$ norm of the tensor product, over the primes used, of the matrices
$$
               T_q=\begin{pmatrix}1&2q^{-1/2-\delta}\\0&q^{-\delta}\end{pmatrix}.
$$
This norm is at most the product of the corresponding individual norms. Indeed apply the first operator fiberwise, interchange the outer $v$ and inner $2$ norms to outer $2$ and inner $v$ by Minkowski with exponent $2/v$, and apply the second operator fiberwise. Iteration proves the assertion.

For $q<L$ the log norms are at most $2/\sqrt q$ by the Euclidean norm bound, summing to $O(\sqrt L/l)$ by the prime number theorem. Write $x=q^{-\delta}, z=2x/\sqrt q$. The square of the local norm is the supremum for $t\ge0$ of
$$
               \frac{1+2zt+(x^2+z^2)t^2}{(1+t^v)^{2/v}}
$$
by positivity and homogeneity, allowing a limiting value. For $q\ge L$, $1-x^2-z^2\gg\min(1,\delta\log q)$, and a value exceeding one requires $t<2z/(1-x^2-z^2)=o(1)$, since the denominator is at least $1+t^2$.

Fix $B>1$. For $L\le q\le L^B$ such a $t$ satisfies
$$
 \log(1/t)\ge(\log q-l)/2-O(\log l).
$$
Now $(1+t^v)^{2/v}\ge 1+t^v\ge1+t^2+(2-v)t^2\log(1/t)$. The numerator minus the denominator is at most
$$
               2zt-(2-o(1))\delta(2\log q-l)t^2 ,
$$
uniformly here since $2-v\sim4\delta$, $1-x^2\sim2\delta\log q$, and $z^2=o(\delta\log q)$. Maximizing the quadratic gives
$$
                \log\Vert T_q\Vert_{v\to2}
                     \le\frac{1+o(1)}{\delta q(2\log q-l)} .
$$
For $q>L^B$ use only the denominator $1+t^2$. The same maximization gives a log norm at most $z^2/(2(1-x^2-z^2))\ll1/(\delta q\log q)$ since $e^{2\delta\log q}-1\ge2\delta\log q$.

For $1\le b<B$ the prime number theorem in the fixed progression, by partial summation, gives
$$
 \sum_{\substack{L^b\le q\le L^B\\ q\equiv1\bmod4}}
           \frac{1}{q(2\log q-l)}
     \sim \frac{A_{b,B}}l,\qquad
 A_{b,B}=\frac12\int_b^B\frac{dt}{t(2t-1)} .
$$
Here $A_{1,\infty}=A$. The sum of the tail bounds is $O(1/(\delta B l))$. Letting $B$ grow after the limit in $p$ gives the upper constant $\delta L+A/(\delta l)=2\sqrt{A L/l}$.

## 2. The matching test set

Fix $1<b<B$ and $0<\epsilon<1$. Use the primes in the last finite sum, allowing omission of any bounded number of them. Set
$$
    u=\sqrt{\frac{(1-\epsilon)L l}{A_{b,B}}},\qquad
    \rho_q=\frac{u}{\sqrt q(2\log q-l)},\qquad
    \beta_q=\rho_q+2/\sqrt q .
$$
Extend $\rho,\beta$ multiplicatively on the finite squarefree cube. With $Z^2=\prod(1+\rho_q^2)$ take $a_m=\rho(m)/Z$. Then $(Ra)_m=\beta(m)/Z$ there. Put $V^2=\sum_m\beta(m)^2$. Since $\max_q\beta_q=o(1)$, uniformly $2/\sqrt q=o(\rho_q)$, and the removal of boundedly many primes is negligible, we get
$$
        \log(V/Z)=(2+o(1))u\, A_{b,B}/l
           =(2\sqrt{(1-\epsilon)A_{b,B}}+o(1))\sqrt{L/l}.            \tag{3}
$$

Use the product probability $\mu(m)=\beta(m)^2/V^2$, so inclusion probabilities are $\lambda_q=\beta_q^2/(1+\beta_q^2)$. The relevant random variable is
$$
          X(m)=\log(m/\mu(m))=\log V^2+
                           \sum_{q\mid m}(\log q-2\log\beta_q).
$$
Here $\log V^2=O(L/l)$, since $\sum_q\beta_q^2\ll u^2/l^2$. The individual costs are $2\log q-l+O(\log l)$ and $\lambda_q=(1+o(1))\rho_q^2$. Thus
$$
       \mathbf E X=(1-\epsilon+o(1))L,\qquad
       \operatorname{Var}X=O(Ll)
$$
by independence and the bound $O_B(l)$ on each cost. With probability tending to one, $0\le X\le(1-\epsilon/2)L$. Choose a unit-length interval there carrying mass $\gg 1/L$ and let $S$ consist of its indices. On $S$ the ratios $m/\mu(m)$ are within a factor $e$ of one another, and
$$
           Y\le p^{1-\epsilon/2},\qquad
           \frac{\sum_{m\in S}\sqrt m\,(Ra)_m}{\sqrt Y}
                \gg (V/Z)\sqrt{\mu(S)} .
$$
Equation (3), followed by $\epsilon\downarrow0$, $b\downarrow1$, $B\to\infty$, proves (2).

## 3. Application to all outside inertia primes

Use the tests of [the split-kernel estimate](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md) for all $m\in S$, retaining only targets indexed by divisors $f$ of at least one selected $m$. Use the weights $c_0p^2a_f/\sqrt{Yf}$ with sufficiently small absolute $c_0$. The argument of §1 of the divisor operator applies with the following checks. Each $m\le p^{1-\epsilon/2}$, and all primes in it exceed $L^b$, so uniformly
$$
             \psi(m)=(1+o(1))m,\qquad
             \prod_{q\mid m}(1-1/q)=1+o(1).
$$
The sum of the retained $f$ is at most $\sum_{m\in S}\psi(m)\ll Y$. The number of tests is $\asymp p^2Y\le O(p^3)$, the target heights are $O(\log p)$, and the test heights are $O(H+\log p)$ as there. The weighted first moment of target counts is $O(c_0p^3)$ and the second is $O(p^5/Y)$ by Cauchy–Schwarz and $\sum_f a_f^2=1$. Thus [the jet inequality](R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md) still costs $O(p^3(H+p\log p))$. The previous individual degree cutoff $p^{1/3}$ is unnecessary under these checks.

At a contributing prime $q$, use just the tests with $q\nmid m$ for that place. All their target degrees dividing $m$ are also prime to $q$, as required for the truncated identifications. The same subgroup and embedding count, restricted at that place, gives
$$
   \sum_{q\ {\rm outside}} v_q(J-1728)\log q\
           \frac{\sum_{m\in S,\ q\nmid m}\sqrt m\,(Ra)_m}{\sqrt Y}
                   \ll H+p\log p .                                 \tag{4}
$$
Here the outside primes are exactly those of $W_{\rm out}$. In detail, each fixed basis label matches on a fraction at least $1/(p+1)$ of embeddings, there are $\asymp p^2$ labels, and per match the sum over kernels is $\gg p^2\sqrt m\,(Ra)_m/\sqrt Y$. Summing the bounded number of inertia classes and dividing the jet bound by $p^3$ gives (4). A missing test at one prime only deletes records, so the per-test depth bound is unchanged.

Call a prime heavy if $\mu(\{m\in S:q\mid m\})>\mu(S)/2$, meaning conditional probability of divisibility. There are $O_b(1)$ heavy primes. Indeed $\lambda_q\le L^{-(b-1)/2}$ for large $p$. If there were $d$ such primes, conditioned on $S$ the expected count among them would exceed $d/2$, so a proportion at least $1/3$ would have count at least $d/4$. The unconditional probability of that event is at most $2^d L^{-d(b-1)/8}$ by independence. Since $\mu(S)\gg1/L$ this bounds $d$.

For every other prime the ratio in (4) is at least a constant times $(V/Z)\sqrt{\mu(S)}$, by comparability of $m/\mu(m)$ on $S$. Redo §2 omitting the bounded set of heavy primes from the start and apply (4) to these primes alone. All degrees now avoid them, and (3) is unchanged at its stated precision. Combining the two estimates proves (1) for every $c<\mathcal C$, since $p\ll H$ and the logarithmic losses are absorbed by an arbitrarily small reduction in the constant. The other defect, conductor and radical estimates now follow by substitution in the conductor theorem.
