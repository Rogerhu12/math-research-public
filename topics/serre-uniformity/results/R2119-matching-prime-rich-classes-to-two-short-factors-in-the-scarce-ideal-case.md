# Matching prime-rich classes to two short factors in the scarce ideal case

**Theorem (proved).** Let $K$ vary over imaginary quadratic fields of absolute discriminant $D\to\infty$. Assume that on no subsequence are there $D^{u+o(1)}$ primitive integral ideals of norm $\le D^{u+o(1)}$ for a fixed exponent $0<u<0.24$. Primitive means not divisible by any rational integer greater than one. One may exclude in advance any $O(D^{0.501-\xi})$ rational primes with fixed $\xi>0$.

After passage to a subsequence there are fixed exponents
$$
          0.239\le\alpha\le0.252,\qquad
          \gamma=0.505-\alpha,\qquad 0.253\le\gamma\le0.266 ,
$$
an integral primitive ideal $s$ of norm $D^{o(1)}$ and $D^{0.505-o(1)}$ **distinct ordered pairs** of primitive ideals $(a,b)$ of norms $D^{\alpha+o(1)},D^{\gamma+o(1)}$ such that in the ordinary class
$$
                              [ab]/[s]                              \tag{1}
$$
there are at least $D^{0.001-o(1)}$ prime ideals of pairwise distinct nonexcluded split rational prime norms $\le D^{0.501}$. The estimates on the pairs and their prime counts hold uniformly after selection. In particular the pairs form a graph of density $D^{-o(1)}$ between the two lists of participating ideals.

All decimals in the proof designate exact rationals. The proof uses the asymptotic $A(X)=HX+O(XD^{-c})$ for the count of all integral ideals at $X\ge D^{0.25+\epsilon}$ for fixed $\epsilon>0$, where $H=L(1,\chi_K)=D^{o(1)}$ in both directions. See [the logarithmic measure argument, §1](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md).

## 1. Sparse divisors and a positive intervening prime mass

For every compact interval $[u,v]\subset(0,0.24)$, the number of **all** ideals of norm at most $Y$ is $O(YD^{-c})$ uniformly for $D^u\le Y\le D^v$, with $c>0$ depending on the interval. For primitive ideals this follows by compactness. Otherwise one could choose exponents in this interval with a vanishing loss and pass to a subsequence on which the exponents have a limit there. This is why the hypothesis allows moving norm cutoffs.

For all ideals strip the rational integer factor. Those divisible by integers $l>D^{u/4}$ cost $O(YD^{-u/4}\log(2Y))$ by the elementary upper bound $A(t)\ll t\log(2t)$ and summing $l^{-2}$. For smaller $l$ use the primitive estimate at $Y/l^2$ on $[u/2,v]$. It follows by dyadic summation that ideals of norm $\le X$ divisible by any ideal of norm in $[D^u,D^v]$ number $O(XD^{-c'})$ for polynomial $X$, with some $c'>0$.

Put
$$
 T_1=D^{0.501},\quad T_2=D^{0.505},\qquad
 Q_0=D^{0.239},\quad Q_1=D^{0.2505},\quad Q_2=D^{0.252}.
$$
Let $U_i$ be the sum of $1/N\mathfrak l$ over prime ideals with $Q_0\le N\mathfrak l\le Q_i$. Then
$$
                             U_2-U_1\ge D^{-o(1)}.                  \tag{2}
$$
Indeed at $X=D^{0.2515}$ consider the $XD^{-o(1)}$ ideals of norm in $(X/2,X]$. Discard those with a divisor in the sparse range $[D^{0.0005},Q_0]$. The rest must have a prime factor above $Q_0$, since otherwise multiplying prime factors until first reaching $D^{0.0005}$ gives a divisor in that range. The cofactor has norm $\le D^{0.0125}$ and therefore below $D^{0.0005}$. This puts the large factor strictly above $Q_1$ and at most $Q_2$. The upper bound $A(t)\ll t\log(2t)$ on cofactors proves (2).

## 2. Two different factorizations

At $T_1$, the number of ideals with a prime factor in $[Q_0,Q_1]$ is at most
$$
                          H T_1 U_1+O(T_1D^{-c_1}) .                \tag{3}
$$
This follows by summing $A(T_1/N\mathfrak l)$ using $T_1/Q_1=D^{0.2505}$ and $U_1\ll\log D$. Outside these ideals, with a power-saving exceptional set, every ideal at $T_1$ has the form
$$
                     \mathfrak q s_0,\qquad Ns_0\le D^\kappa       \tag{4}
$$
for any sufficiently small fixed $\kappa>0$, where $\mathfrak q$ has split nonexcluded rational prime norm. In detail discard norms below $T_1 D^{-\kappa}$ and divisors in $[D^\kappa,Q_0]$. If all prime factors were below $Q_0$, the same first crossing as in §1 would contradict the deletion. There is at most one factor above $Q_1$ as $Q_1^2=T_1$. All other factors are below $D^\kappa$, and the first crossing shows their product is also below $D^\kappa$. Prime ideals of inert or ramified type contribute $O((\sqrt{T_1}+\log D)D^\kappa\log D)$ possibilities with these cofactors. The excluded rational primes cost $O(T_1D^{-\xi+\kappa}\log D)$. Choose $\kappa<\min(0.0001,\xi/2)$.

At $T_2$ count instead the ideals with a prime factor $a$ of norm in $[Q_0,Q_2]$. Their number, even requiring total norm $>T_2D^{-\kappa}$, is
$$
                         H T_2 U_2+O(T_2D^{-c_2}).                 \tag{5}
$$
Indeed $T_2/Q_2=D^{0.253}$, and two such factors for an ideal above the cutoff would leave a divisor of norm between $D^{0.001-\kappa}$ and $D^{0.027}$, a sparse interval. The discarded norms and all multiplicities cost only a power-saving error, since there are at most two factors in the indicated range counting multiplicities. Write these ideals as $ab$ and fix one such expression per ideal. All savings here may depend on fixed $\kappa$.

## 3. Matching the classes without a lower bound for the prime proportion

Let $N_i(x)$ count all ideals of norm $\le T_i$ in the class $x$, and $h=|\operatorname{Cl}(K)|=D^{1/2+o(1)}$. On classes with minimal ideal norm $m_x\ge D^{0.4995}$,
$$
       N_i(x)=\frac{\pi T_i}{\sqrt D}
                       + O\big(1+\sqrt{T_i/m_x}\big).               \tag{6}
$$
For large $D$ there are two units. Multiply by a minimal ideal of the inverse class, and scale its complex lattice by the inverse square root of its norm. The covolume is $\sqrt D/2$, the shortest length $\sqrt{m_x}$, and ideals correspond to nonzero vectors modulo sign in the disk of radius $\sqrt{T_i}$. Counting along lines parallel to a shortest vector gives (6): the rounding error is bounded by the number of lines, and the sum of the chord lengths differs from the area divided by the line spacing by $O(\sqrt{T_i})$ by monotonicity on each half disk. The same estimate holds for other $x$. There are $O(V\log(2V))$ classes with $m_x\le V$ by the ideal count. Summing (6) dyadically, the total $N_i(x)$ on the omitted classes with $m_x<D^{0.4995}$ is $O(T_iD^{-c_3})$ for some $c_3>0$. On the retained classes the errors relative to $T_i/\sqrt D$ save a fixed power.

Let $F_1(x)$ count the ideals of type (4) and $F_2(x)$ those counted in (5). From (3)–(5), summing only over retained classes, we have
$$
 \sum_x\left(\frac{F_1(x)}{T_1}+\frac{F_2(x)}{T_2}
                             -\frac{N_1(x)}{T_1}\right)
                   \ \ge\ H(U_2-U_1)-O(D^{-c_4})\ge D^{-o(1)} .
$$
By (6) the summand is at most $\min(F_1(x)/T_1,F_2(x)/T_2)$ plus $O(D^{-1/2-c_5})$ for some $c_5>0$. Both normalized counts are $O(D^{-1/2})$. Hence $D^{1/2-o(1)}$ classes have **both** counts at least $(T_i/\sqrt D)D^{-o(1)}$ using the appropriate $i$. This follows by thresholding the minimum at half its average. In particular one need not assume a constant lower bound on $U_2-U_1$.

## 4. Removing the small factors

Let $\kappa$ tend to zero along a diagonal subsequence so that all the preceding power errors stay negligible relative to (2) times $H$. Also discard in (5) the $O(T_2 D^{-\kappa}\log(2T_2))$ ideals divisible by a rational integer $>D^\kappa$ before the class comparison. For each selected class choose one $s_0$ in (4) giving the largest number of prime ideals. There are only $D^{o(1)}$ choices. Fix the same $s_0$ on $D^{1/2-o(1)}$ classes, and remove its rational content to obtain $s$. Each rational prime gives at most two ideals. This proves the required prime count in the shifted classes.

The chosen classes supply $D^{0.505-o(1)}$ distinct products $ab$. Strip any rational contents from $a,b$, at a cost of at most $D^{o(1)}$ in multiplicity, with no change of classes. By dyadic selection of $Na$ and passage to a subsequence we have $Na=D^{\alpha+o(1)}$ in the given range. The cutoff and the content bounds give $Nb=D^{0.505-\alpha+o(1)}$. This proves (1) and all the asserted multiplicities.
