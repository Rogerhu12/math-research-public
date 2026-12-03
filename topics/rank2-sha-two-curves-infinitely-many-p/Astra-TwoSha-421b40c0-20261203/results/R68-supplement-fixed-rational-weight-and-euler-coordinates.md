**已证明（中间结论）。**

# Fixed rational weight and Euler coordinates for the original two-row residue test

This supplements [the all-depth original trace, R68](R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md). For each positive integer $n$ divisible by four fix the two rank-zero reference differentials
$$
 g_+=\partial\log R_1,\qquad g_-=\partial\log R_D,\qquad D=137\cdot219.
$$
Both values at $O$ are nonzero by the computation of the four marked differentials in [R15](R15-original-four-character-fay-identity-and-primitive-remainder.md). Define the rational numbers
$$
 r_\pm(n)=\frac{\partial^n g_\pm(O)}{g_\pm(O)},\qquad
 t_n=\frac{2}{r_+(n)+r_-(n)},\qquad
 b_n=\frac{r_-(n)-r_+(n)}{r_-(n)+r_+(n)}.                           \tag{1}
$$
Use (1) whenever its denominator is nonzero. This holds for every sufficiently large such $n$ and for every $n$ covered by the theorem below. The coefficient action on each $g_\pm$ over $\mathbf Q(i)$ is quadratic, so each quotient belongs to $\mathbf Q(i)$. Complex conjugation takes the underlying marked $R$ to its $[-i]$ pullback in this Gaussian frame, and sends $r_\pm(n)$ to $(-i)^n r_\pm(n)$. This proves rationality when $4\mid n$.

Let $p$ be a sufficiently large split prime with $\chi_{137}(p)\ne\chi_{219}(p)$ and $p-1\mid n$. Set
$$
 h=1+v_p(n),\qquad q_n=(1+p)^n-1,\qquad \epsilon_d=\chi_d(p).
$$
For a fixed ordered sign pair the following numbers depend only on $n$, the two rows and those signs:
$$
 \begin{split}
 Z_{d,n}={}&(1-\epsilon_d b_n)
 \big(t_n^3 S_{3n,0,d}-2t_n^2 S_{2n,0,d}+t_n S_{n,0,d}\big)\\
 &+t_n^4 S_{2n,2n,d}-t_n^3 S_{2n,n,d}
                      -t_n^3 S_{n,2n,d}+t_n^2 S_{n,n,d}.
 \end{split}                                                         \tag{2}
$$
In the actual R46/R68 normalization one has
$$
       C_h\equiv\frac{p-1}{q_n^2}
                   \sum_{d=137,219}\frac{Z_{d,n}}d\pmod {p^h}.       \tag{3}
$$
In particular $Z_{d,n}\in p^{2h}\mathcal O_{\bar\pi}$, and simultaneous infinitude of the two usual primary groups forces $Z_{d,n}\in p^{3h}\mathcal O_{\bar\pi}$ in each line. These values are in a fixed algebraic field; neither Gaussian generator $\pi$ nor a moving $p$-adic period occurs in (2). The scalar $q_n$ in (3) records the original generator $1+p$ of the unit group and its valuation is exactly $h$.

To prove the two congruences needed for this replacement, take the integral Amice measure with transform $g_\pm(\iota(T))$ based at $O$. It is bounded since the fixed tame poles avoid the identity reduction. Its total $n$th moment is $\Omega^n\partial^n g_\pm(O)$, with $\Omega=\iota^*\omega/d\log(1+T)$. Since $x^n$ is congruent to the unit indicator modulo $p^h$ on $\mathbf Z_p$, this is congruent to its mass on $\mathbf Z_p^\times$. By the integral Fourier projector that mass is
$$
 g_\pm(O)-p^{-1}\sum_{B\in E[\bar\pi]}g_\pm(B)
              =(1-\epsilon_\pm/\pi)g_\pm(O),
               \qquad \epsilon_+=1,\quad\epsilon_-=\chi_D(p)=-1 .
$$
The kernel trace identity is the logarithmic derivative of the original Gaussian isogeny norm. For completeness the two fixed divisors from [the complete original convolution](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) are $2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_1$ and $2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_D$. The primary $[\bar\pi]$ fixes the dyadic characteristic and sends the other full Gaussian residue classes through multiplication by $\bar\pi$; their weights change by $\chi_d(p)$. The pushforward therefore scales each divisor by this sign. Any possible norm constant disappears under the invariant derivative. The reference $g_\pm(O)$ are units after omitting a fixed finite set. Dividing, adding, and subtracting gives
$$
 \Omega^n r_\pm(n)\equiv1\mp\pi^{-1},\qquad
 t_n\equiv\Omega^n,\qquad b_n\equiv\pi^{-1}\pmod {p^h}.              \tag{4}
$$
In particular $r_++r_-$ is a $p$-unit and $t_n$ is defined at this $n$.

Here is a direct verification that the precision of (4) is sufficient *after the two divisions by $q_n$*. In the R68 finite-depth proof replace $M$ by $n$, work at any $m\ge h+1$, and take $X_m(W)=t_n(p^m U(W))^n$, using the true matching (4) of R49. Its value on primitive points is $1\bmod p^h$. Indeed $p^mU(W)$ modulo $p^m$ is $-\Omega^{-1}$ times a rational unit, whose $n$th power is $1\bmod p^h$. For primitive $Q_m$ the difference $(X_m(vQ_m)-X_m(Q_m))/q_n$ is $\ell(v)$ modulo $p^h$, exactly as in R68, since $\operatorname{ord}_p n=h-1$. In the inner polynomial replace $A^{2r}-A^r$ by $t_n^2\partial^{2n}-t_n\partial^n$. The ratio $t_n/(\pi^{-m}\Omega)^n$ is $1+q_n c_m$ for an unramified integral $c_m$, using $\pi^{-mn}\equiv1\bmod p^h$. Repeating the identity for the numerator of R68 (7), division by $q_n$ changes the inner logarithmic weight only by $c_m$ times the unit indicator modulo $p^h$. The original lower moments $(1,1),(\ell,1),(1,\ell)$ vanish modulo $p^h$; thus both substitutions leave the original mixed answer unchanged to the necessary precision. The pure square weight is integral on the primitive line, so replacing only its scalar $1-\epsilon_d/\pi$ by $1-\epsilon_d b_n$ also preserves that answer. Finally $n\ge(p-1)p^{h-1}\ge3h$, and the extra $X_m$ again permits inclusion of the full nonzero kernel. This proves (3) by taking exactly the same fixed-residue limit as in R68, with $\epsilon_d^m=1$, $\pi^m\to1$. All substitutions were made on the integral weighted terms, not on the separated numerator entries after unverified cancellation.

For the claim about the denominator for large $n$, take the fixed complex uniformization $E(\mathbf C)=\mathbf C/\beta\mathbf Z[i]$ of R15 and $\bar\lambda=(1-i)^3$. In the plane the nearest poles of each $g_d$, $d=1,D$, are precisely $\pm z_d$ with $|z_d|=|\beta/(d\bar\lambda)|$. Indeed the actual pole numerators are Gaussian integers in the two dyadic congruence classes $\pm1\bmod\bar\lambda$ in the original $d\bar\lambda$ presentation, with nonzero odd-part character; $\pm1$ are admissible and the other two Gaussian units give distinct dyadic classes. The two poles have opposite nonzero residues and $g_d$ is even. After subtracting their two simple principal parts the Taylor expansion has a strictly larger disk of convergence. Thus for even $n$,
$$
 \frac{\partial^n g_d(O)}{n!}
      =-2 r_d z_d^{-n-1}+O_d(R_d^{-n}),\qquad R_d>|z_d|,
$$
where $r_d$ denotes the signed residue at $z_d$ and the error radius is chosen strictly below the next pole. Consequently $|r_+(n)/r_-(n)|=O(D^{-n})$ on $4\mid n$, and
$$
        |t_n|\ll |z_D|^n/n!,\qquad |1-b_n|\ll D^{-n}.
$$
These are complex bounds in the stated embedding. They do not control prime divisors of the varying rational denominator in (1), and they give no upper bound for the required distinguished $p$-adic valuations of (2).