# R57.374. A prescribed nonzero simultaneous approximation to the two missing coefficients

Use the actual $B_s=P_{137}(s)/P_1(s)$, coefficient field $D$, split-prime order $r_p$ and fixed auxiliary prime $q$ of R372–373. Our two desired conclusions concern the usual groups. In this note we use
$$
  r_p=2\ \Longleftrightarrow\ \text{both usual primary groups finite},
  \qquad
  r_p=3\ \Longrightarrow\ \text{at least one finite}.
$$
The second implication need not be reversed. We prove a simultaneous estimate at **specified** windows, without a search over nonzero shifts. In contrast to the mixed differences, the linearly growing valuation bound for the two quantities below is equivalent, in the limit at each matched prime, to the two additional orders jointly. It is not forced by the rank-two baseline.

### Window and statement

Let $t$ run through sufficiently large multiples of $(q-1)q^{c_0}$ for a fixed $c_0\ge1$ chosen below. For any $H=q^h,\ h\ge0$, define
$$
 L=H+1,\qquad M=4tH+1,\qquad
 I=\{L,L+1,\ldots,L+M-1\}.
$$
Interpolate at the integer arguments $i\in I$ the following values in $D$:
$$
 F_{t,H}(i)=B_{ti}/(ti)^2,\qquad \deg F_{t,H}< M .
$$
Set
$$
 A=F_{t,H}(0),\qquad J=F'_{t,H}(0)/t,\qquad Z=A+\beta J,
$$
where $\beta$ is a fixed algebraic integer of degree two over $D$, e.g. a square root of a positive rational prime unramified in $D$. For all these windows **$A\ne0$ and $Z\ne0$**. For $h=0$ we use precisely $2\le i\le 4t+2$.

For every sufficiently large split $p$ with $p-1\mid t$, define
$$
 a=1+v_p(t),\qquad
 e_p=2+\min\left\{aM-\lfloor M/(p-1)\rfloor,\;
               tL-\lfloor\log_p(M-1)\rfloor\right\}-v_p(t).       \tag{1}
$$
When the Euler ratio $T_p$ of R373 is one, delete the second term of this minimum. At every coefficient place over $p$, the two limits we approximate are
$$
 (A_p,J_p)=\big([s^0],[s^1]\big)\,
           \frac{H_p((1+p)^{2s}-1)}{s^2},                      \tag{2}
$$
where $H_p$ denotes the actual analytic ratio in R373 (3). They are independent of the window and of $t$. Then
$$
              (A,J)\equiv(A_p,J_p)\pmod {p^{e_p}}.             \tag{3}
$$

In particular if both primary groups are infinite at each $p$ in **any** set $\mathcal P$ of the matched primes, then
$$
                    h(Z)\ge\sum_{p\in\mathcal P}e_p\log p .        \tag{4}
$$
Here $h$ on a number is the absolute logarithmic height. For fixed $t,p$, $e_p$ grows at least linearly in $H$. At a fixed place of $D$ over $p$, the minimum of the valuations of $Z$ at the places above it tends to infinity as $H\to\infty$ exactly when $r_p\ge4$; for $r_p<4$ it is eventually constant. Thus the two extra orders, not just ordinary analytic variation, are necessary for sustaining these bounds.

### The approximation at the original coefficients

The order $r_p\ge2$ guarantees that the power series in (2), denoted by $f_p(s)$, is regular at zero. In the variable $x$, write
$$
 f_p(tx)=\sum_{j\ge0} c_jx^j,\qquad
 v_p(c_j)\ge 2+aj-\lfloor j/(p-1)\rfloor .
$$
This is R373's factorial estimate with $b=2$, and holds for the whole series. The exact sample on $I$ is this analytic value times $T_p(p^{ti}/\alpha_{1,ti})$. The omitted part is either zero or has valuation at least $2+tL$.

For the analytic part, interpolation at $I$ is reduction modulo the monic integer polynomial $\prod_{i\in I}(x-i)$. It preserves all degrees less than $M$, while a monomial of any higher degree has integral remainder. Reduce partial sums first and pass to the limit coefficientwise, justified by the displayed estimate. Thus at both constant and linear coefficients the loss from all higher monomials has valuation at least $2+aM-\lfloor M/(p-1)\rfloor$.

For the omitted parts, a polynomial of degree $<M$ taking integral values at $M$ consecutive integers is integral-valued on all integers: expand it in $\binom{x-L}{j}$ by successive differences. Hence it also has integral coefficients in the basis $\binom{x}{j}$. The constant is integral and the linear coefficient costs at most $\lfloor\log_p(M-1)\rfloor$, since for $j\ge1$ the latter on the basis polynomial is $(-1)^{j-1}/j$. Apply this after removing $p^{2+tL}$ from the errors, then divide the linear coefficient by $t$. This proves (3). In the constant coefficient one can use the sharper error valuation
$$
        2+\min\{aM-\lfloor M/(p-1)\rfloor,\ tL\}.                \tag{5}
$$

The analytic parameter change has nonzero derivative, so $\operatorname{ord}_s f_p=r_p-2$. The two coefficients in (2) vanish together exactly if $r_p\ge4$. At each sufficiently large $p$ the minimum valuation of $A+\beta J$ over the places over a given coefficient place is $\min(v_p(A),v_p(J))$. Indeed both conjugates over $D$ have at least this valuation and their two-by-two coefficient matrix has unit determinant outside the fixed discriminant. Their local valuations are precisely those obtained by extending the place, up to repetitions. This proves the assertions about the limit. Under the hypothesis for (4), at all these places both coefficients are zero in (2), by R372. Taking the indicated terms of the height of $1/Z$ proves (4) once nonvanishing is established.

### Why the very first term in the Euler error cannot cancel

Fix one place over $q$. Write $r=r_q$ and $u=v_q([s^{r-2}]f_q(s))<\infty$ by R372. Take $c_0$ large enough that the leading term strictly dominates on $0<v_q(s)$ with $v_q(s)\ge c_0$; for instance take $c_0>\max(1,u)$, using integrality of all coefficients above. Then for every $i\in I$
$$
 v_q(f_q(ti))=u+(r-2)v_q(ti)\ge u+(r-2)v_q(t),
$$
with equality at $i=L$, which is prime to $q$. If $r=2$, the constant being approximated has valuation $u$. By (5) the approximant $A$ has the same valuation for all large $t$.

Suppose $r>2$. Then $f_q(0)=0$. The error of analytic interpolation on the constant term has valuation at least $2+(1+v_q(t))M-\lfloor M/(q-1)\rfloor$. On the other hand the Euler error at the individual node $i$ has **exact** valuation
$$
                         ti+u+(r-2)v_q(ti),
$$
since $T_q(Z)-1=-8Z+O(Z^2)$ with integral higher coefficients. In evaluating the interpolation polynomial at zero the weight of $L$ is
$$
                  \prod_{j=1}^{M-1}\frac{L+j}{j}=\binom{L+M-1}{M-1}.
$$
It is a $q$-unit: $M-1=4tH$ is divisible by $qH$ and $0<L<qH$, so adding $M-1$ to $L$ entails no base-$q$ carry. All other weights are integers as proved above.

Consequently the term for $L$ uniquely attains the least valuation among these errors. That valuation $tL+u+(r-2)v_q(t)$ is strictly below the analytic bound for all sufficiently large $t$, uniformly in $H$, since $L\le2H,\ M>4tH$ and $q\ge5$. Thus
$$
               v_q(A)=tL+u+(r-2)v_q(t)\qquad(r>2).              \tag{6}
$$
This proves $A\ne0$ in both cases without deciding $r$. Since $A,J\in D$ and $\beta\notin D$, also $Z\ne0$.

### Separating the height of the interpolation from that of the arithmetic vector

There is no product of the absolute heights of the individual samples in the following estimate. Form the single projective vector
$$
                      Y=[1:(B_{ti})_{i\in I}].
$$
Then, with a fixed implied constant,
$$
             h(Z)\le h(Y)+O(M),\qquad
             h(Y)\ge\sum_{p\in\mathcal P}e_p\log p-O(M)          \tag{7}
$$
under the hypothesis of (4) for the second inequality. Indeed write $w_i(x)$ for the Lagrange basis on $I$. The coefficients of $B_{ti}$ are
$$
           (w_i(0)+\beta w_i'(0)/t)/(ti)^2.
$$
A common integral denominator is $t^3\operatorname{lcm}(1,\ldots,L+M)^3$, by the same integer-valued argument for each basis polynomial. Its logarithm is $O(M)$ by Chebyshev. At infinity one has
$$
 |w_i(0)|=\binom{i-1}{L-1}\binom{L+M-1}{i},\qquad
 |w_i'(0)|\le |w_i(0)|\sum_{j\in I}\frac1j .
$$
Thus the sum of coefficient absolute values at any embedding is at most $\exp(O(M))$. Apply these inequalities to the local maxima defining the two heights. This proves (7).

For a concrete simultaneous scale, take the split lists in R354 (2), omitting any fixed number of primes, and multiply the common step there by the fixed factor $(q-1)q^{c_0}$ to obtain $t$. Set $H=1$. For all matched sufficiently large $p$, (1) gives $e_p\ge 2t-O(\log t)$ uniformly in $p$. Thus if the infinitude goal fails, the nonzero number $Z$ from precisely the samples $2t,3t,\ldots,(4t+2)t$ must satisfy
$$
      h(Z)\ \ge\ t\,\exp\!\left(0.31\frac{\log t}{\log\log t}\right)
$$
on this unbounded sequence. Indeed the number of matched primes there is at least $\exp((0.32-o(1))\log t/\log\log t)$. The auxiliary constant $c_0$ need not be known to fix a sequence in advance: one may replace the fixed factor $q^{c_0}$ in constructing $t$ from the R354 step $t_0$ by $q^{\lfloor\log\log t_0\rfloor}$, which does not change that estimate.

The point of (4) is the height of the **particular value** $Z$, not just a lower bound for the entire input vector, which can already have large height for unrelated reasons. Neither (7) nor R373 supplies a contradictory upper bound for this particular value. No assertion that $r_p\le3$ occurs at unbounded primes is made.
