# Nonzero integer approximants to the original linear Mellin readings

The original sources and normalizations are [R43's signed factors](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), [their complete polynomial tables](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md), [the full autocorrelation and unmarked unit mass](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), and [R48's integral differential system](R48-original-binary-shift-congruences-and-positive-deep-resultants.md). This is an intermediate result; the infinitely-many-primes assertion is not established here.

Write $P_{d,m}=P_d^{(m)}(0)$ for R43's actual signed Jacobi factors, $d=137,219$, and $u_m=U^{(m)}(0)$ for R42's original unmarked section in the very same ordinary frame. All integers below are formed before choosing a study prime.

## The exact valuations at 2 in every weight

Let $a_{137}=6,\ a_{219}=8$. For every $i\ge1$,
$$
  v_2(u_{4i})=i,\qquad v_2(P_{d,4i})=i+a_d+v_2(i).                         \tag{1}
$$
We use the Hurwitz series ring over $\mathbf Z_2$, with multiplication given by binomial convolution of derivatives. For $\kappa=2^{-1/4}$ write $V=U(\kappa z)$ and use the integral system of R48 for $S=\kappa^{-1}s(\kappa z), T=t(\kappa z), C=S^2/2, L=(\log V)'$:
$$
 S'=T,\quad T'=-2CS,\quad C'=ST,\quad L'=C,\quad V'=LV .
$$
The initial values are $S=C=L=0,\ T=V=1$. In the underlying polynomial differential ring in characteristic two, the fourth power of $\nabla=D+L$ is multiplication by $T^2+C^2+L^4$, as proved directly in R48. Its value at zero is 1, giving $V^{(4n)}(0)\equiv1\bmod 2$, including $n=0$. The other derivative indices vanish by rotation. This proves (1) for $u$.

All the derivatives of $T-1$ and of $S-z$ are even. This follows from $T'=-2CS$, integrality, and $S'=T$. Moreover $S/z$ is integral in the same Hurwitz ring: the derivative in degree $j$ is $S^{(j+1)}(0)/(j+1)$, and only indices $j+1\equiv1\bmod4$ occur, with odd denominator. Thus $S/z\equiv1$ in that ring modulo 2. Write $X=s(\kappa z)^4=S^4/2=12(z^4/4!)(S/z)^4$. R43 gives the complete original $P_d(\kappa z)=V^d T^\delta A_d(X)$ with $\delta=0,1$, respectively. The contents of $A_d$ are 16 and 64; the linear coefficients are $1360$ and $-960$, with zero constants. It follows term by term that
$$
  2^{-a_d}P_d(\kappa z)=(z^4/4!)E_d(z),\qquad E_d\equiv V\bmod 2           \tag{2}
$$
in the integral Hurwitz ring. In detail $12[X]A_d/2^{a_d}$ is odd; for every higher power $j$ the factor $12^j[X^j]A_d/2^{a_d}$ is even. After taking out one $z^4/4!$, all the other displayed factors are integral. In characteristic two the square of any integral Hurwitz series is its squared constant, since each middle binomial coefficient in positive even degree is even and the other terms pair; thus $V^d=V\bmod2$. Take the $4i$-th derivative in (2). The last factor contributes an odd $E_d^{(4i-4)}(0)$ and $v_2\binom{4i}{4}=v_2(i)$. This proves (1). In particular R48's strictly positive $Z_{h,r}$ is now available for **all** positive $h$ divisible by four, since its generic projective transformation only required the two constant coefficients $P_{d,h}\ne0$. The special degree-one determinant value in R48 retains its stated progression.

## A linear-cost integer filter and its precision

For any $i,R\ge1$ let $l_R=\operatorname{lcm}(1,\ldots,R)$ and put
$$
 G_{d,i,R}=l_R\sum_{j=1}^R\frac{(-1)^{j-1}}{j}\binom Rj
           P_{d,4ij}\,u_{4i}^{\,j}\,u_{8i}^{\,R-j}\in\mathbf Z.             \tag{3}
$$
Every term has total theta derivative weight $8iR$. For all these indices
$$
 v_2(G_{d,i,R})=2iR+a_d+v_2(i)+v_2(l_R).                                   \tag{4}
$$
Indeed, after removal of $2^{2iR+a_d} i l_R$, the $j$-th term is $(-1)^{j-1}\binom Rj$ times a 2-adic unit by (1); the factor $j$ in the denominator cancels the valuation of the extra $j$ in the marked term at $ij$. The sum is odd since the sum of the nonconstant binomial coefficients is $2^R-1$. In particular (3) is nonzero for every $i,R$ on each original curve separately.

Now take any sufficiently large good ordinary split prime, $h=p-1$, with $4i=hk$, and suppose $R+1\le p-2$. Write $v=v_p(k)$. In the exact measure normalization of R43,
$$
 \boxed{\quad
 \frac{G_{d,i,R}}{l_R u_{8i}^{\,R}}
 \equiv k h\log(1+p)\,\mathcal M'_{d,p}(0)
                  \pmod {p^{(R+1)(1+v)}W}.\quad}                             \tag{5}
$$
Both divisors on the left are study-prime units. To prove this, use the two bounded ordinary measures $\mu_d,\mu_U$ and their common $\Omega$; set
$$
 A_e(t)=\int_{\mathbf Z_p^\times}\exp(t\log(x^h))\,d\mu_e(x)\qquad(e=d,U).
$$
We have $A_d(0)=0$ and $A_U(0)=1-\bar\pi^{-1}$ is a unit by the complete ray computation of the R43 autocorrelation supplement. Moreover $A_d'(0)=h\log(1+p)\mathcal M'_{d,p}(0)$. For positive $j$,
$$
 \Omega^{4ij}P_{d,4ij}\equiv A_d(kj)\pmod {p^{hkj}},
 \qquad \Omega^{4ij}u_{4ij}\equiv A_U(kj)\pmod {p^{hkj}},
$$
by discarding the integral over $p\mathbf Z_p$. Hence $u_{4i},u_{8i}$ are units. The $j$-th ratio in (3), after removal of $u_{8i}^R$, is congruent modulo $p^{hk}$ to the value at $j$ of
$$
 B_k(t)=A_d(kt)\exp(t\log r_k),\qquad r_k=A_U(k)/A_U(2k)\in1+p^{1+v}W .
$$
Indeed $u_{4i}/u_{8i}\equiv\Omega^{4i}r_k\bmod p^{hk}$, exactly cancelling the marked period. The claim on $r_k$ follows from $x^{hk}\in1+p^{1+v}\mathbf Z_p$ uniformly on the units. The constant coefficient of $B_k$ vanishes. Its linear coefficient is exactly $k A_d'(0)$. Its coefficient in degree $a$ has valuation at least $a(1+v)-v_p(a!)$, by writing the integrand as $\exp(t(k\log(x^h)+\log r_k))$. For $R+1\le p-2$ the bound for every $a\ge R+1$ is at least $(R+1)(1+v)$: for $a<p$ this is immediate, and for $a\ge p$ use $v_p(a!)\le (a-1)/(p-1)$. Also $hk\ge(R+1)(1+v)$. Finally the weights in (3) return the linear coefficient of every polynomial of degree at most $R$ with zero constant. This is the binomial difference identity $\sum_{j=1}^R(-1)^{j-1}\binom Rj j^{a-1}=1$ for $a=1$ and zero for $2\le a\le R$. They are $p$-integral here. This proves (5), on the full original marked measures.

The fixed $R=1$ instance also gives an exact descent by taking $k=p^t$ and dividing (5) by $p^t$:
$$
 h\log(1+p)\mathcal M'_{d,p}(0)
 =\lim_{t\to\infty}
   \frac{P_{d,hp^t}\,u_{hp^t}}{p^t\,u_{2hp^t}}\ \in\mathbf Q_p .
$$
Under usual $p$-primary infinitude R43 gives the exact vanishing of this derivative. In that case (5) yields $v_p(G_{d,i,R})\ge(R+1)(1+v)$ in the nonzero integer (3). If the derivative is nonzero and the precision exceeds its indicated valuation, (5) gives its valuation without the unramified period. The logarithmic size bound $\log|G_{d,i,R}|=O(Ri\log(2Ri))$ follows from $|P_{d,n}|,|u_n|\le C^n\sqrt{n!}$, termwise in (3). A fixed $i$ is eligible at primes $p$ with $p-1\mid4i$; the formula does not allow using every prime in a window for this one integer.

## An integer matrix with no prescribed local targets

For an integer $M\ge1$ take all odd $1\le i\le M$, and the integer columns $1\le t\le8M+1$. Use the single rectangular matrix
$$
  B_{i,t}=P_{137,4i}\,u_{4i}\,t^{4i}+P_{219,8i}\,t^{8i}.                    \tag{6}
$$
Its row polynomials are independent: the $4i$ are distinct and $4\bmod8$, all $8i$ are $0\bmod8$, and (1) makes every $4i$ coefficient nonzero. Evaluation on $8M+1$ distinct nodes is injective at these degrees. Thus $D_M=\det(BB^t)$ is a positive integer. All source coefficients and all nodes in (6) are fixed before choosing $p$. Hadamard gives $\log D_M=O(M^2\log(2M))$.

Let $p\equiv5\bmod 8$ be a sufficiently large good prime, $n=(p-1)/4$, and $m$ the number of odd $i\le M$ divisible by $n$. Suppose $m+2\le p-2$. Then
$$
 v_p(D_M)\ \ge\ 2\left(mj_0+\binom m2\right),\qquad
 j_0=1,\quad\text{or }j_0=2\ \text{if both native derivatives vanish}.       \tag{7}
$$
For the selected row $i=nk$ multiply by the unit $\Omega^{8i}$. At each $p\nmid t$ its entries agree modulo $p^h$ with the evaluation at $k$ of the one-variable series
$$
 A_{137}(k)A_U(k)\exp(k\log(t^h))
       +A_{219}(2k)\exp(2k\log(t^h)).
$$
If $p\mid t$ the whole selected column restriction is already zero modulo $p^h$, by its powers of $t$. Each displayed series starts in degree $j_0$, and its coefficient in degree $a$ has valuation at least $a-v_p(a!)$, either by the exponential integral or by multiplying two such integrals. For $a\ge j_0+m-1$ the lower bound is at least $j_0+m-1$ under the size hypothesis, and $h$ is at least this bound. The column on the $m$ marked rows is therefore a sum of fixed row-vectors $(k^a)_k$, one in each degree $j_0,\ldots,j_0+m-2$, with scalar in $p^aW$, plus a vector in $p^{j_0+m-1}W^m$. Every $m$-fold exterior product has valuation at least $\sum_{a=j_0}^{j_0+m-1}a$: a low-degree vector cannot be used twice, and each replacement by a remainder has at least the largest weight in the list. Expand any full rectangular minor along those rows and use Cauchy–Binet to obtain (7). The extra $2m$ in the squared determinant uses each marked row once. Each of its two actual coefficients also gains one factor of $p$ when both derivatives vanish, so those direct divisibilities must not be added a second time to (7).

Neither (5) nor (7) proves an infinite supply of good study primes. Even using the additional $2m$ over all eligible primes costs at most $O(M\log M)$ in logarithmic lower bounds for (6), versus the stated upper bound. In (5) the gain at $i=(p-1)/4$ grows linearly with $R$, as does the weight before its factor of order $p$. The formulas isolate a valuation gain on specified nonzero integers and locate the remaining size comparison.
