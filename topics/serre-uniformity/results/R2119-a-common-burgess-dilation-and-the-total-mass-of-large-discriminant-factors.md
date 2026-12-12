# A common Burgess dilation in the successive differences

Let $-D$ be a negative fundamental discriminant with $D\to\infty$. List its distinct odd prime divisors $Q_i$ in decreasing order, padding with 1. On a subsequence assume $\lambda_i=\lim \log Q_i/\log D$ exists for each fixed $i$. Let $L_j=\sum_{i\le j}\lambda_i$. Define

$$
   b_*=\min\left\{\frac14,\
      \inf_{j\ge1}\max\left(\lambda_{j+1},
                \frac{L_j}4+\frac{\lambda_{j+1}}2\right)\right\}.
$$

**Theorem (proved).** The prime and actual product conclusions of [the two-largest-factors theorem](R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound.md) hold with $b_*$ in place of $b$. In particular, for an actual sequence with $\log P/\log D\to\theta>1/4$ one has for **every fixed $j$**

$$
      2\theta-\tfrac12
        <\max\left(\lambda_{j+1},
                        \frac{L_j}4+\frac{\lambda_{j+1}}2\right).
$$

For example a single prime divisor of exponent $\lambda>0$ with the remainder composed of primes of exponent $o(1)$ gives $b_*\le\lambda/4$. More generally $b_*\le\sum_i\lambda_i/4$, by letting $j$ tend to infinity. Thus the total logarithmic mass in factors of positive limiting exponent must exceed $8\theta-2$.

The proof combines the usual Burgess averaging and the modulus van der Corput method, see S. W. Graham and C. J. Ringrose, *Lower bounds for least quadratic nonresidues* (1990), and A. J. Irving, [*Estimates for character sums and Dirichlet $L$-functions to smooth moduli*](https://arxiv.org/pdf/1503.07156) (2015 preprint). For the original averaging argument see D. A. Burgess, [*On character sums and L-series II*](https://doi.org/10.1112/plms/s3-13.1.524) (1963). The point needed here is to retain the signed final average with one common multiplicative dilation at every preceding difference.

## 1. Parameters

We prove cancellation of $\chi=\chi_{-D}$ on intervals of length at least $D^\tau$ for any fixed $\tau>b_*$. For $\tau>1/4$ the ordinary Burgess inequality suffices, and $\lambda_1=0$ is covered by the two-largest-factors theorem. Otherwise choose a fixed $j$ with

$$
    \tau>\max(w,L/4+w/2),\qquad L=L_j>0,\qquad w=\lambda_{j+1}.
$$

We may take $\lambda_j>0$ by removing any final zero entries. One may also arrange $w<L/2$. Indeed, if the chosen $j$ fails this condition, then $\lambda_1\le L\le2w$ and $\lambda_2\le w$ when $j=1$. For $j\ge2$ failure requires $j=2$ and $\lambda_1=\lambda_2=\lambda_3=w$. In either case $\tau>\max(\lambda_1/2,\lambda_2)$, already covered by the two-largest-factors theorem.

Choose $x$ with $L/4+w/2<x<\min(\tau,L/2)$. In particular $x>w$. Fix a sufficiently small $\delta>0$ so that

$$
       \alpha=x-w-3\delta>0,\qquad
       x+\alpha>L/2+\delta,\qquad \delta<\lambda_j/2 .
$$

Write $d_0=\prod_{i=1}^j Q_i=D^{L+o(1)}$. Partition the complementary modulus into boundedly many pairwise coprime factors $d_i\le D^{w+\delta}$, $1\le i\le k$, treating the even part as one block. To do this, retain factors larger than $D^{\delta/2}$ singly and group smaller blocks until first reaching $D^{\delta/2}$ each time. The possible final smaller group causes no difficulty. Write $\chi=\prod_{i=0}^k\chi_i$ accordingly.

It suffices to bound the normalized sum on any translated interval $I$ of length $N$ between $D^x$ and $2D^x$, since longer intervals can be partitioned into such lengths up to bounded rounding. Work with integer lengths and allow harmless rounding in the endpoints. Put

$$
       A=\lfloor D^\alpha\rfloor,\qquad
       H=B=\lfloor D^\delta\rfloor,\qquad
       \mathcal A=\{1\le a\le A:(a,d_0)=1\}.
$$

Then $|\mathcal A|\sim A$ since $d_0$ has $j$ prime factors all exceeding $D^\delta$. We have $AHd_i/N\ll D^{-\delta}$ and $AB/N\ll D^{-2\delta}$.

## 2. Signed differences

For $a\in\mathcal A$ and positive integers $h_i<H$ write

$$
 t_S=\sum_{i\in S}d_i h_i,\qquad
 C_i=\frac1N\sum_{n\in I}
        \prod_{S\subseteq\{1,\ldots,i\}}
        \prod_{v\in\{0,i+1,\ldots,k\}}\chi_v(n+a t_S).
$$

For $i=0$ this is the original normalized sum. Keep the same interval and the same $a$ throughout. Give the $h_i$ independent probabilities
$2(H-h_i)/(H(H-1))$, and take $a$ uniformly in $\mathcal A$. Set $M_i=\mathbf E C_i$.

At step $i$ write the previous summand as $f(n)g(n)$ where $f$ is the product of the $\chi_i$-terms. It is periodic modulo $d_i$. Average over shifts $n\mapsto n+a d_i h$ for $1\le h\le H$, with boundary loss $O(AHd_i/N)$. Apply Cauchy–Schwarz in $n$ with $|f|\le1$ and expand the square of the average of $g$. The diagonal costs at most $1/H$. For every off-diagonal pair translate by the smaller shift, returning to $I$ with error $O(AHd_i/N)$. Its contribution is exactly the **signed** $C_i$ with $h_i$ the positive difference of shift indices, up to that error. Hence

$$
        C_{i-1}^2\le(1-1/H)\mathbf E_{h_i} C_i
                       +O(1/H+AHd_i/N),
        \qquad
        M_{i-1}^2\le(1-1/H)M_i+O(D^{-\delta}).
$$

The latter follows by averaging and Cauchy–Schwarz. With $k$ bounded, a power saving for $|M_k|$ therefore suffices.

## 3. Burgess averaging on the last polynomial

Except on a set of $h$-tuples of probability $O_{j,k}(D^{-\delta})$, the $t_S$ are pairwise distinct modulo every prime $r\mid d_0$. Indeed for each pair one coefficient in the difference is invertible modulo $r$. Conditional on the other shift indices there is at most one exceptional index since $r>H$, and every index has weight at most $2/H$.

Fix such a good tuple and put $W(z)=\prod_S(z+t_S)$. In $C_k$ shift $n$ by $ab$ for $1\le b\le B$ and average, with error $O(AB/N)$. Factoring $a$ from each of the $2^k$ factors modulo $d_0$ yields

$$
 \mathbf E_a C_k
   =\frac{1}{|\mathcal A|NB}
      \sum_{a\in\mathcal A,\ n\in I}
           \chi_0(a)^{2^k}\sum_{b\le B}\chi_0(W(n/a+b))
       +O(AB/N).
$$

Write $v(z)$ for the number of pairs $(a,n)$ with $n/a=z\bmod d_0$. Then

$$
         \sum_z v(z)=|\mathcal A|N,\qquad
         \sum_z v(z)^2\ll AN\log(2A).
$$

For the second estimate, fix $a_1,a_2$. The expression $a_2n_1-a_1n_2$ lies in an interval of length at most $2AN<d_0$, since $x+\alpha<2x<L$. At most one multiple of $d_0$ occurs, regardless of the starting point of $I$. There are at most $1+N(a_1,a_2)/\max(a_1,a_2)$ solutions to the corresponding linear equation. Sum over the two dilations using $\sum_{l\le m}(l,m)\le m\tau(m)$ and $A\le N$.

For any fixed integer $l\ge1$,

$$
 \sum_{z\bmod d_0}\left|\sum_{b\le B}\chi_0(W(z+b))\right|^{2l}
        \ll_{j,k,l}d_0 B^l+\sqrt{d_0}\,B^{2l}.
$$

Indeed expand the moment. For each fixed prime $r\mid d_0$, put a graph on the $2l$ positions by joining $i$ to $i'$ when $W(z+b_i)$ and $W(z+b_{i'})$ have a common root modulo $r$. An isolated vertex supplies simple roots of the product, so the complete quadratic character sum modulo $r$ is $O_{k,l}(\sqrt r)$ by Weil. For clarity, even multiplicity roots can be removed at a cost bounded by the degree. If there is no isolated vertex, there are at most $l$ components. For a fixed spanning forest each root label has at most $B$ choices and every child label belongs to one of at most $4^k$ residue classes modulo $r$ once its parent is fixed. Since $B<r$, there are only $O_{k,l}(B^l)$ such tuples. The union over the $j$ primes has the same bound up to a fixed factor. Bound these tuples trivially, and apply the Chinese remainder theorem and the square-root bound at every prime for the others.

By Hölder, using the first and second moments of $v$ and the last bound, the absolute main term in the formula for $\mathbf E_a C_k$ is

$$
 \ll_{j,k,l}
 \left(\frac{\log(2A)}{AN}
                (d_0 B^{-l}+\sqrt{d_0})\right)^{1/(2l)}.
$$

Choose $l$ fixed with $l\delta>L/2$. Since $AN\gg D^{L/2+\delta}$ this gives a fixed power saving. The excluded shift tuples cost $O_{j,k}(D^{-\delta})$ by the trivial bound. This proves the required estimate for $M_k$ and hence for the original interval sum.

## 4. Application

We have obtained a fixed power saving above every fixed exponent greater than $b_*$. Apply the hyperbola and logarithmic measure argument of §2 of the two-largest-factors theorem without change, first using each slightly larger cutoff for the hyperbola estimate and then $b_*$ itself in the measure scaling when $b_*>0$. This proves the stated conclusions. For the total mass assertion use $\lambda_{j+1}\to0$ and $L_j\to\sum_i\lambda_i$ since every $L_j\le1$. The strict inequality $2\theta-1/2<b_*$ follows from the positive saving in the prime interval or, when $b_*=0$, the impossibility of $\theta>1/4$.
