# R57. A single fixed negative quadratic field for both original curves

**Status.** Proved intermediate result. This gives one explicit fixed rank-one negative donor for each of the two original curves, with every old bad prime split in the same imaginary quadratic field. It does not prove the required infinitude of finite original primary groups.

## 1. Statement and exact arithmetic output

Put $D=-311$ and $J=\mathbf Q(\sqrt D)$. Then $D$ is a fundamental discriminant, and all primes dividing $2\cdot3\cdot73\cdot137$ split in $J$. Both negative twists
$$
 E_{137}^{D}\simeq E_{42607},\qquad
 E_{219}^{D}\simeq E_{68109}
$$
have analytic rank one, rational rank one, and finite usual Tate–Shafarevich group. The sign of the twisting parameter does not alter the displayed model $y^2=x^3-n^2x$.

The finite certificate below proves, entirely with integer arithmetic after the analytic estimates have been proved,
$$
 \frac{L'(E_{42607},1)}2
 \ \ge\frac{401971201}{10^8}-\frac{85214}{2^{32}}>4.01969,
 \qquad
 \frac{L'(E_{68109},1)}2
 \ \ge\frac{560402025}{10^8}-\frac{136218}{2^{32}}>5.60398.       \tag{1}
$$
These are rigorous lower bounds, not decimal approximations to an $L$-value. The proof uses the finite coefficient ranges $1\le k<32n$ and a tail bound with no uncomputed sign.

The executable certificate is [R57-negative311-certificate.mjs](R57-negative311-certificate.mjs); its complete output is [R57-negative311-certificate.json](R57-negative311-certificate.json). It uses only ECMAScript integer operations and BigInt, with no external packages or network. The square root operation only proposes a Gaussian integer representation, which is checked by exact equality before use. The root session independently executed both complete ranges and reproduced the displayed integers on 2026-12-05 12:09 UTC; the final safety-check version was executed as well.

## 2. Field, splitting, conductor and sign

Trial division through $17$ proves that $311$ is prime; $311\equiv3\pmod4$, so $-311$ is fundamental. Since $D\equiv1\pmod8$, the prime $2$ splits. For an odd prime $\ell\ne311$, quadratic reciprocity gives $(D/\ell)=(\ell/311)$. The exact congruences
$$
 25^2\equiv3,\qquad138^2\equiv73,\qquad124^2\equiv137\pmod{311}
$$
prove the other three splitting assertions. The two displayed twisting parameters are squarefree:
$42607=137\cdot311$ and $68109=3\cdot73\cdot311$.

We use the original CM modular forms and conductor convention already fixed in R43 and R51: for odd squarefree $n$, $N(E_n)=32n^2$. The original two root numbers are $+1$; equivalently the standard congruent-number root table is $+1$ at $n\equiv1,3\pmod8$ and $-1$ at $n\equiv5,7\pmod8$. Here the twisted parameters are $7$ and $5$ modulo $8$, so both signs are $-1$.

One can obtain their signs directly from the original positive signs without using the whole table. For a primitive quadratic character of discriminant coprime to $N$, the twist root-number ratio is $\chi_D(-N)$. At an old prime the unramified twist contributes its value at the conductor; at a new ramified quadratic prime the normalized Gauss sum contributes $\tau(\chi)^2/\ell=\chi(-1)$. Multiplication gives this formula, including the archimedean odd character. All old primes split in $J$, and $\chi_D(-1)=-1$, so the ratio is $-1$ for both original forms.

## 3. Exact coefficients

Write $L(E_n,s)=\sum_{k\ge1}a_k k^{-s}$. For every prime $\ell\mid2n$, the local Euler factor is one, so $a_{\ell^r}=0$ for $r\ge1$. For a good prime $\ell\equiv3\pmod4$, $a_\ell=0$. If $\ell\equiv1\pmod4$, choose integers $u$ odd and $v$ even with
$$
 \ell=u^2+v^2,\qquad u+v\equiv1\pmod4.
$$
The CM character of $y^2=x^3-x$ gives
$$
 a_\ell=2u\left(\frac n\ell\right).                              \tag{2}
$$
The two possible signs of $v$ give the same congruence because $v$ is even. Thus the choice does not affect $a_\ell$. The formula follows as well by selecting the primary generator of the split prime ideal and taking its trace; the finite quadratic twist multiplies that trace by $(n/\ell)$.

Use multiplicativity and, at every good prime,
$$
 a_{\ell^r}=a_\ell a_{\ell^{r-1}}-\ell a_{\ell^{r-2}}.             \tag{3}
$$
The sieve in the certificate computes (2)–(3) exactly, using a smallest-prime-factor array. Its binary Jacobi algorithm computes $(n/\ell)$ with the two elementary quadratic reciprocity rules. No $L$-function software or approximate modular-form coefficients enter the certificate.

We also require the elementary global estimate
$$
                         |a_k|\le d(k)\sqrt k\le2k.             \tag{4}
$$
Indeed the two roots at a good prime have complex modulus $\sqrt\ell$, so (3) gives $|a_{\ell^r}|\le(r+1)\ell^{r/2}$; multiply and pair the divisors of $k$. The implementation checks the resulting bound for every computed integer before putting it in the signed integer array. All intermediate ordinary-number integer calculations are below $2^{53}$; the bounds here in fact put the coefficient products below $4(32n)^{3/2}$ for the two given inputs. All divisions requiring mathematical floor are performed with BigInt, including negative numerators.

## 4. Analytic identity and interval lower bounds

For the odd functional equation, Mellin inversion and its functional equation give
$$
 \frac{L'(E_n,1)}2
     =\sum_{m\ge1}\frac{a_m}{m}E_1(cm),
 \qquad c=\frac{2\pi}{\sqrt{32n^2}},
 \qquad E_1(x)=\int_x^\infty e^{-u}\frac{du}{u}.                 \tag{5}
$$
For completeness, write the completed Mellin integral at the central point, split it at the Fricke fixed height $1/\sqrt N$, and change the lower integral by the Fricke transformation. The sign is negative, so the undifferentiated integrals cancel. With $\Lambda(s)=N^{s/2}(2\pi)^{-s}\Gamma(s)L(s)$, differentiation gives $\Lambda'(1)=2\sqrt N\int_{1/\sqrt N}^{\infty}f(iy)\log(y\sqrt N)\,dy$. On the other hand $\Lambda'(1)=\sqrt N L'(1)/(2\pi)$. Integration by parts gives $\int_{1/\sqrt N}^{\infty}e^{-2\pi my}\log(y\sqrt N)\,dy=E_1(cm)/(2\pi m)$, proving (5). Absolute convergence on the upper interval follows from (4). Since $L(E_n,1)=0$, derivatives of the gamma and conductor factors contribute no additional term.

Set
$$
 A(k)=\sum_{m=1}^k\frac{a_m}{m}.
$$
The exponentially convergent identity (5), or an interchange justified by (4), gives
$$
 \frac{L'(E_n,1)}2
   =\int_1^\infty A(\lfloor t\rfloor)e^{-ct}\frac{dt}{t}.         \tag{6}
$$
The elementary bounds on $\pi$ and $\sqrt2$ give
$$
                       \frac1n<c<\frac9{8n}.                  \tag{7}
$$
Take $B=32n$. Define integers
$$
 J_0=0,\qquad
 J_k=J_{k-1}+\left\lfloor10^6\frac{a_k}{k}\right\rfloor.
$$
Then $J_k/10^6\le A(k)$ for every $k$, including those for which the partial sum is negative. For $1\le k<B$ define
$$
 T_k=
 \begin{cases}
 \displaystyle\frac{J_k}{10^6}
       \frac{\max(0,\,1-9(k+1)/(8n))}{k+1},&J_k\ge0,\\[6pt]
 \displaystyle\frac{J_k}{10^6}
       \frac1{k(1+k/n+k^2/(2n^2))},&J_k<0 .
 \end{cases}                                                   \tag{8}
$$
Then
$$
       \int_k^{k+1} A(k)e^{-ct}\frac{dt}{t}\ge T_k.              \tag{9}
$$
For $J_k\ge0$, use $e^{-ct}\ge\max(0,1-ct)$, (7), and $1/t\ge1/(k+1)$. For $J_k<0$, use $e^{ct}\ge1+ct+(ct)^2/2$, (7), and $1/t\le1/k$, giving an upper bound for the positive weight. Multiplication by the negative lower bound reverses this weight inequality, which proves (9) also in this case. This sign distinction is why no heuristic cancellation estimate is needed.

The tail satisfies
$$
 \left|\int_B^\infty A(\lfloor t\rfloor)e^{-ct}\frac{dt}{t}\right|
 \le 2\int_B^\infty e^{-ct}\,dt
 <2n e^{-32}<\frac{2n}{2^{32}},                                 \tag{10}
$$
because (4) implies $|A(k)|\le2k$, (7) implies $c^{-1}<n$, and $e>2$.

Finally put $S_n=\sum_{k=1}^{B-1}\lfloor10^8T_k\rfloor$. Equations (6), (9), and (10) prove
$$
                       \frac{L'(E_n,1)}2
                       \ge\frac{S_n}{10^8}-\frac{2n}{2^{32}}.  \tag{11}
$$
For a nonnegative $J_k$, the summand in $S_n$ is exactly
$$
 \left\lfloor
  \frac{100J_k\max(0,8n-9(k+1))}{8n(k+1)}
 \right\rfloor;
$$
for a negative $J_k$ it is exactly
$$
 \left\lfloor\frac{200n^2J_k}{k(2n^2+2nk+k^2)}\right\rfloor.
$$
These are the two BigInt expressions executed in the certificate. They produce $401971201$ and $560402025$, proving (1).

## 5. Arithmetic consequence and use in the main question

The CM elliptic curves are modular. Their functional-equation signs are negative and (1) proves a nonzero first derivative, so their analytic ranks are exactly one. The Gross–Zagier–Kolyvagin theorem gives rational rank one and finiteness of the whole usual $\Sha$; for the version used here, see S. Zhang, *Gross–Zagier formula for GL(2)*, [arXiv:math/0101269](https://arxiv.org/pdf/math/0101269), Theorem A. The root session read that statement in the original paper. This is an application of an established theorem to a certified nonzero derivative.

Choose once and for all a nontorsion rational point on each of these two fixed curves. Finiteness of their usual $\Sha$ implies that for all sufficiently large study primes $p$, the usual $p$-Selmer group of each is the one-dimensional Kummer line. The finitely many primes dividing the point indices, torsion, bad reduction, or these finite Sha groups are harmless fixed exclusions.

This gives an explicit common donor field for a finite-family transfer of the registered large-factor argument (private 834/R185 and SA/R2228). Its Heegner splitting hypotheses at the original bad primes are now verified directly. It does not supply primitivity of the specified original positive Cartan point, a nonzero original horizontal $\Gamma$, or a finite original primary group at infinitely many primes. Those remain the main arithmetic obligation.
