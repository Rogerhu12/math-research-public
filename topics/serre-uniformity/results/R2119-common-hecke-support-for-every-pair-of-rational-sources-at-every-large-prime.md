# A quantitative common-support bound between arbitrary supersingular reductions

Let $p$ be sufficiently large. Let $P,Q\in X_{\rm ns}^+(p)(\mathbf Q)$ specialize at multiplicity-one leaves, with respective rational supersingular invariants $x,y$. Use the notation $\mathcal F(P),\mathcal F(Q)$ of [the component pairing theorem](R2119-component-pairings-force-common-support-at-every-inertia-label.md). The two reductions need not coincide, and either can be special.

**Theorem (proved).** For each $0<\epsilon<1$ there is $s_0(\epsilon)$ with the following property. For every odd prime $s\ge s_0(\epsilon)$ dividing $p-1$, every $1\le j\le v_s(p-1)$ and every unordered inertia label of order $s^j$, there are at least
$$
                    \gg_\epsilon \min(s,p^{1/40})^{1-\epsilon}       \tag{1}
$$
common geometric systems in $\mathcal F(P)\cap\mathcal F(Q)$ at this label. The constants are independent of the two points.

In particular whenever $p$ is inert in a field of class number one we may use its maximal-order CM point as $Q$. This includes the **single fixed Gaussian field** at every $p\equiv3\bmod4$, without any restriction on $x$. All the resulting common systems satisfy $L'(f,1)L(f\otimes\chi_K,1)\ne0$ by [the CM period implication](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md). More generally the proof works for any two rational divisors satisfying the component pairing theorem whose reduction columns each consist of one vertex.

## 1. Short multiples of a shortest degree

Take the geometric Hom lattice $\Lambda=\operatorname{Hom}(E_x,E_y)$, with $q=\deg$ and
$$
         N=\min_{0\ne v\in\Lambda} q(v),\qquad
         F(m)=\tfrac12\#\{v\in\Lambda:q(v)=m\}.
$$
The Gram matrix of $q(u+v)-q(u)-q(v)$ has determinant $p^2$ and rank at most two modulo $p$ as in [the integral Hom lattice calculation](R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md). Indeed locally this lattice is the endomorphism lattice up to a unit scaling, using an isogeny of degree prime to the local prime. At $p$ the norm reduces through the quadratic residue field of the division algebra. Minkowski gives $N\ll\sqrt p$, so $p\nmid N$.

For every $\eta>0$ and $1\le T\le p^{1/20-\eta}$ one has
$$
                        \sum_{k\le T} F(Nk)\ll_\eta T^{1+\eta}.      \tag{2}
$$
The uniformity in $N$ is important here. Choose an integral reduced basis in which all the vectors counted have coordinates of size $O(\sqrt T)$. For instance in an LLL-reduced basis in dimension four each Gram–Schmidt length is $\gg\sqrt N$ by the first length and the adjacent reduction inequalities. The coordinate bound follows by backwards substitution with the bounded size-reduction coefficients. Write $S$ for this set of integral vectors.

First, some nonzero homogeneous quadratic polynomial $H$ with integral coefficients $O(T^9)$ vanishes on $S$. Otherwise the evaluations of the ten quadratic monomials have rank ten there. Using ten independent vectors of evaluations, Cramer's rule would give the coefficients of $q/N$ with common denominator and numerators $O(T^{10})$, since the right sides are integers $\le T$. The determinant of its bilinear Gram matrix would have numerator $O(T^{40})$. In lowest terms this determinant is $p^2/N^4$, a contradiction. A kernel vector of the claimed size follows by minors of a maximal independent set of rows, allowing the zero-rank case.

If $H$ has rank at most two, $S$ is contained in the union of at most two hyperplanes over $\mathbf C$. For the points on each hyperplane take their rational span. If it has dimension at most two there are $O(T)$ points by an injective coordinate projection. If it has dimension three, take three spanning points and project injectively onto three coordinates. The inverse linear map has common denominator $O(T^{3/2})$ by the spanning points, in particular a denominator prime to $p$. On these three coordinates the restriction of $q/N$ is positive definite and its bilinear Gram matrix has rank at most two modulo $p$. If the six quadratic monomials had independent evaluations on the projected set, the same argument would bound the nonzero determinant numerator by $O(T^{18})<p$, impossible. A nonzero quadratic relation therefore holds in the three projected coordinates, giving $O(T)$ points by the elementary polynomial bound on a box (induct on the number of variables, separating the vanishing leading coefficient).

Suppose then $H$ has rank at least three. By a linear change of bounded integer coefficients, allowing a bounded common denominator cleared by homogeneity, we may arrange that its first binary block is nonsingular with nonzero first diagonal entry. Indeed choose two vectors for which these two polynomial tests are nonzero, using a fixed grid larger than their combined degree, and complete by coordinate vectors. After fixing the last two coordinates and completing the square, the equation $H=0$ in the first two coordinates becomes
$$
                           U^2-DV^2=A,
$$
with $D\ne0$ an integer and $A$ the value of an integral **nonzero** binary quadratic form in the fixed two coordinates. Nonvanishing follows from the rank by the Schur complement. Here denominators can be cleared, $U,V$ are injective affine integral coordinates for the unfixed pair, and all quantities are bounded by a fixed power of $2T$. For $A\ne0$ the number of solutions is $O_\eta(T^\eta)$ uniformly. For square $D$ factor directly. Otherwise $U+V\sqrt D$ is an integer of the quadratic field with principal ideal of norm $|A|$. The number of ideals is bounded by the divisor function by prime factorization. For each ideal the generators in these bounds differ by units, giving $O(\log(2T))$ choices: both conjugate absolute values are polynomially bounded above and below, and the absolute value of a nontrivial expanding real quadratic unit is at least the golden ratio. In the imaginary case the unit count is bounded. This proves the assertion by the divisor bound. For $A=0$ there are $O(\sqrt T)$ choices of the last two coordinates, each allowing $O(\sqrt T)$ points on the nonzero binary equation in the original box. Summing proves (2).

We use also $\sum_{m\le2N} F(m)=O(1)$ by the same reduced-basis box bound.

## 2. An almost diagonal matrix on a dense set of indices

Use the weighted pairing in the component pairing theorem. By counting all order-$m$ subgroups and the target isomorphisms,
$$
                   (T_m[x],[y])_w=F(m)\qquad ((m,p)=1).
$$
Choose $0<\delta<1/20$ small in terms of $\epsilon$, put $Z=\min(s,p^{1/40})$, and take $X=Z^{1-\delta}$, assumed sufficiently large in terms of $\delta$. Let $\kappa=\delta/20$. We construct a set $\mathcal A\subset[X,8X]$ of $\gg X/(\log X)^3$ distinct integers for which the nonnegative integral matrix
$$
           M_{ab}=(T_{Na}[x],T_b[y])_w,\qquad a,b\in\mathcal A,
$$
satisfies
$$
             M_{aa}\ge a F(N)\ge X,\qquad
             \sum_{a,b\in\mathcal A} M_{ab}\ll_\delta X^{2+\kappa}. \tag{3}
$$
In both constructions below the rows and columns can subsequently be restricted to the ideals required by the component pairing theorem.

**Few auxiliary primes divide $N$.** If fewer than 32 distinct primes in $[X^{1/3},2X^{1/3}]$ divide $N$, take all products of three distinct primes in this interval not dividing $N$. The prime number theorem gives the asserted size. Here the Hecke product formula gives
$$
                 M_{ab}=\sum_{t\mid(a,b)} t F(Nab/t^2).
$$
It gives the diagonal lower bound from $t=a$. For the sum use (2) for $T=(8X/t)^2$ and the divisor bound for the number of ordered factorizations of an integer $k$ as $(a/t)(b/t)$. Choosing $\eta$ sufficiently small compared with $\kappa$ is allowed because $64X^2\le p^{1/20-\eta}$ for large $p$. Thus the sum is bounded by
$$
          \ll_\delta \sum_{t\le8X} t (8X/t)^{2+\kappa/2}
          \ll_\delta X^{2+\kappa}.
$$

**Many auxiliary primes divide $N$.** Otherwise choose 32 such primes and partition their full powers in $N$ into four products $H_1,\ldots,H_4$ of eight powers each. Write $N=N_0 H_1\cdots H_4$. These five integers are pairwise coprime. Each $H_i\ge X^{8/3}>4X^2$. Take $\mathcal A$ to be the primes in $[X,2X]$, none dividing the $H_i$. Now
$$
                 M_{ab}=F(Nab)+\mathbf 1_{b\mid Na}\ bF(Na/b).
$$
The first term has sum $\ll_\delta X^{2+\kappa}$ by (2), the diagonal of the second term contributes $\sum_a aF(N)\ll X^2$, and the off-diagonal contribution of the second term is $O(X)$. Indeed the fractions $a/b$ with distinct primes are all distinct and $Na/b\le 2N$, so the short box bound at the end of §1 applies. This proves (3) also in this case.

## 3. Determinants and removal of degree

First delete indices with $M_{aa}>X^{1+2\kappa}$. By (3) this removes $O_\delta(X^{1-\kappa})$ indices, leaving $\gg X/(\log X)^3$. On the remaining indices take a random subset by independent selection with probability $X^{-2\kappa}$. The expected size is $\gg X^{1-2\kappa}/(\log X)^3$. The expected total off-diagonal sum divided by $X$ is $O_\delta(X^{1-3\kappa})$ by (3). Thus one can retain
$$
                       R\gg_\delta X^{1-2\kappa}/(\log X)^3
$$
indices with off-diagonal row sums strictly less than $X$ on the corresponding principal submatrix. Indeed maximize the subset size minus the off-diagonal sum divided by $X$, then remove all rows and corresponding columns with row sum off the diagonal at least $X$. The remaining matrix is strictly diagonally dominant and has nonzero integral determinant of absolute value at most $(2X^{1+2\kappa})^R$ by the row norm bound. If its rank modulo $s$ is $r$, the determinant is divisible by $s^{R-r}$. Since
$$
             \log(2X^{1+2\kappa})\le (1-\delta/2)\log s
$$
for large $s$, we obtain $r\ge\delta R/2$.

In the first construction replace $T_{Na}=T_N\prod_{q\mid a} T_q$ by $T_N\prod_{q\mid a} B_q$, where $B_q=T_q-1-q$, and similarly replace $T_b$ by $\prod_{q\mid b}B_q$. The error on the row side belongs to the span of $T_N T_u$ for $u\le4X^{2/3}$, since it involves at most two prime factors. Thus it changes the matrix rank by at most $4X^{2/3}$, and the column replacement costs at most the same by the identical argument after the row replacement. We retain rank $\gg_\delta R$ over $\mathbf F_s$ and both sides are now in $I^3$.

In the second construction let $A_i=T_{H_i}-\sigma_1(H_i)$, with $\sigma_1$ the sum of divisors. These operators are in $I$ by the Hecke relations, since the $H_i$ are odd and prime to $p$. Use rows $A_1 T_{N_0 a}$ and columns $A_2 A_3 A_4 T_b$. They give **exactly** $M_{ab}$. In fact by self-adjointness move all $A_i$ to the row side. The leading term is $T_{Na}$ by coprimality. Every lower term after multiplying by $T_b$ has all its Hecke indices bounded by $Nab/\min_i H_i<N$, so pairs to zero by minimality of $N$.

We have thus produced a matrix allowed by the component pairing theorem of residue rank $\gg_\delta X^{1-2\kappa}/(\log X)^3$. Taking, for example, $\delta=\epsilon/30$ and using the component pairing theorem proves (1).

## 4. A single determinant for all prime powers, including small primes

There is a uniform consequence with no lower bound on any prime dividing $p-1$. Use the lists $\mathcal D_s$ and weights $c_d$ of the component pairing theorem, so that the weight is one except for $c_2=2$ when order two occurs. Denote by $r_d$ the common number of systems **per unordered label** of order $d$. It is independent of that label by Galois conjugation of both rational supports. For every fixed $0<\epsilon<1/40$ and all sufficiently large $p$,
$$
 \sum_{s\mid p-1\ {\rm prime}}\
       \sum_{\substack{d\in\mathcal D_s\\ r_d\ge p^{1/40-\epsilon}}}
              c_d\log s
        \ \ge\ (1-1/40-\epsilon)\log(p-1).                            \tag{4}
$$
The sum of the weights without the restriction is $\log(p-1)$. In particular any two rational sources as above share $\ge p^{1/40-\epsilon}$ characteristic-zero systems for every sufficiently large $p$, independently of its congruences and of the size of the prime factors of $p-1$.

To see this, first take **any** integral square submatrix of the pairing in the component pairing theorem, of size $R$ and nonzero determinant $\Delta$. Then
$$
                  \sum_{s\mid p-1\ {\rm prime}}\sum_{d\in\mathcal D_s}
                       c_d(R-r_d)_+\log s \le\log|\Delta|.            \tag{5}
$$
In fact for $s^v\Vert p-1$ and any $J\subseteq\mathcal D_s$ put $a=\sum_{d\in J}c_d$. In §3 of the component pairing theorem replace the operator selecting an individual order by the product of the $P_d(Z)$ for $d\notin J$ in that list. Its image lattice $W$ maps onto $s^{v-a}M$ in the notation there. The length of $W/(Z-2)W$ is $\sum_{d\in J} c_d r_d$ by the same determinant computation. On the other side the selected rows at the selected columns, viewed modulo $s^a$, have image of length at least $aR-v_s(\Delta)$ by Smith form. This is a lower bound for the length of $s^{v-a} M$. Choosing $J$ to consist of the orders with $r_d<R$, multiplying by $\log s$ and summing proves (5).

Now take $X=p^{(1-\delta)/40}$ independently of $s$, where $\delta>0$ is sufficiently small in terms of $\epsilon$. Construct the strictly diagonally dominant matrix of §3, of size $R_0\gg_\delta X^{1-2\kappa}/(\log X)^3$. In the second construction of §2 it already comes from the required ideals. In the first construction the replacement by degree operators changes the matrix by a matrix of rank $\le 8X^{2/3}$ over $\mathbf Q$, with entries bounded by a fixed power of $X$. For the entry bound, the same Hecke product formula used in §2 applies also to products of subsets of the three primes at each index. Their coefficients are polynomially bounded, and the reduced-basis box bound gives $F(Nk)\ll k^2$ for all relevant $k\le64X^2$. Thus in either case there is a nonzero minor after replacement of size $R\ge R_0-8X^{2/3}$. Its determinant satisfies
$$
                 \log|\Delta|\le (1+2\kappa+o(1))R\log X .
$$
Indeed expand along the rows, choosing each from the original or the error matrix. Terms using more than $8X^{2/3}$ error rows vanish. The other rows have norm at most $2X^{1+2\kappa}$ by construction and the error rows have polynomially bounded norm. The factor $2^R$ from expansion is harmless.

Here $p^{1/40-\epsilon}=o(R)$ on taking $\delta$ sufficiently small. Each order below this threshold therefore costs at least $(1-o(1))R c_d\log s$ in (5). Since $(1+2\kappa)(1-\delta)<1$, this proves (4).
