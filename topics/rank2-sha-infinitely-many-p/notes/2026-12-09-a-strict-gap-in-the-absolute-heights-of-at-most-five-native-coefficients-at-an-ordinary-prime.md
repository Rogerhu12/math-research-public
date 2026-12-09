# A strict gap in the absolute heights of at most five native coefficients at an ordinary prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take $p$ sufficiently large and split. Put $N=p^m$, $U=\mathbf Z_p^\times$, $g=\gcd(5,p-1)$, and choose one unit representative $u_i$ in each of the $g$ cosets of $U/U^5$. Using the original fivefold additive Fourier arrays and their multiplicative convolution in [the single-coefficient criterion](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md), define a projective point
$$
       \mathcal P_{p,m}=[1:R_m(u_1):\cdots:R_m(u_g)].
$$
All its coordinates are algebraic. The height below is the usual absolute logarithmic Weil height with the maximum norm at every place. Write $h_p$ for the order at the origin of the original trivial-tame ordinary measure $C_p$ of $E$. Let $\theta<1/2$ be an available exponent towards Ramanujan over $K$ and put $\Delta=(1-2\theta)/16>0$. Then
$$
 \begin{split}
 h_p\ge4&\quad\Longrightarrow\quad
          \limsup_{m\to\infty}\frac{h_{\rm abs}(\mathcal P_{p,m})}{m\log p}
                         \le 2-2\Delta,\\
 h_p<4&\quad\Longrightarrow\quad
          \liminf_{m\to\infty}\frac{h_{\rm abs}(\mathcal P_{p,m})}{m\log p}
                         \ge 2 .                                      \tag{1}
 \end{split}
$$
In particular $\limsup h_{\rm abs}(\mathcal P_{p,m})/(m\log p)>2-2\Delta$ implies finiteness of the usual $p$-primary group of the stated curve. If $5\nmid p-1$ the point can be taken to be $[1:R_m(1)]$. The finite tuple uses raw coefficients at every split prime and requires no additional global field of Teichmüller coefficients.

## Uniformity of the two finite-place contributions

All absolute values may be taken in any number field containing $K$ and the coordinates. The Galois rule is $sR_m(u)=R_m(u\psi_{\bar\pi}(s)^5)$ over $K$. The possible marked-place pole is on exactly one tame component. We show that if its order is positive then
$$
               v_{\mathfrak p}R_m(u)=1-m+O_p(1)
                      \quad\text{uniformly for }u\in U .              \tag{2}
$$
Take $M=p^{m-1}$, $y=(1+p)^{-1}$ and the polar decomposition (6) in the single-coefficient criterion. For the coefficient of its finite quotient at $Y^{M-1-j}$, $0\le j<M$, multiplying by $M$ gives $y^j(A+Bj)+o_p(1)$, where the error tends to zero uniformly in this whole range. Indeed $M/(y^M-1)$ tends to $1/\log_p y$ and $y^{M-1}$ tends to $y^{-1}$, whereas $j,y^j$ are integral and the bounded part times $M$ tends uniformly to zero. If $B=0$ then $A\ne0$ when the pole has positive order. If $B\ne0$, arithmetic Frobenius sends $A/B$ to $A/B+d$ with $d=-5\log_p(\bar\pi)/\log_p(1+p)\ne0$. Consequently $A/B$ is outside $\mathbf Q_p$. The continuous affine function $A+Bj$ on compact $\mathbf Z_p$ has absolute value bounded above and bounded away from zero. This proves the claimed valuation uniformly for the polar tame projection.

Recover each raw mass by Fourier inversion on $\mu_{p-1}$. Its polar component has a coefficient of modulus one times $(p-1)^{-1}$. Every other tame component is integral by the original elliptic pseudomeasure, with the unit-restriction Euler factors included. Thus once the polar coefficient has negative valuation the bounded remainder does not change it. This proves (2). When $h_p\ge4$ the original full additive bounded measure gives integrality of all these masses. The same statements hold after every embedding over the marked prime, because Galois acts by unit reindexing.

At the opposite prime use [the opposite denominator comparison](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (8)–(12). For $u,v\in U$ the bounded measure used there satisfies
$$
                          \mathcal A^{uv^5}=[v]_*\mathcal A^u .        \tag{3}
$$
This follows in every frequency block by the bijection $s\mapsto vs$ among all fifth roots, including when none exists. At least one coset has nonzero bounded measure: otherwise their weighted sum would have zero units-only $(5p-10)$th moment, contradicting (12) of that comparison. On a nonzero coset let $\mu$ be its minimum coefficient valuation and $\ell$ the first index attaining it in the Amice series for one representative. A unit change $T\mapsto(1+T)^v-1$ preserves $\mu$ and the order $\ell$ of the reduction after division by $p^\mu$. In particular, uniformly on this coset, the value of its bounded series at any primitive $p^m$ parameter has valuation $\mu+\ell/\varphi(p^m)$ for all large $m$. The raw coefficient differs after normalization from this value by $O(p^{2m-4})$, uniformly on units. All other cosets satisfy the general lower bound $v_{\bar{\mathfrak p}}R_m(u)\ge-3m$. Hence
$$
   \log\max(1,|R_m(u_1)|_{\bar{\mathfrak p}},\ldots,
                           |R_m(u_g)|_{\bar{\mathfrak p}})
                         =(3m+O_p(1))\log p .                         \tag{4}
$$
Under each embedding over the opposite prime the tuple still covers every fifth-power coset. Thus (4) computes the contribution at *every* such embedding. At fixed $p$ the remaining finite-place height contribution is $O(1)$ since the bad denominators away from $p$ are uniformly bounded in $m$. Only the marked prime can change branch. As $p$ splits in $K$, the averages of the two sorts of $p$-adic embeddings each have total weight $1/2$ in the absolute height.

## Mean archimedean height over the actual conjugates

Use the multiplicative transforms $\Theta_{DG,Q},\Theta_{J,Q}$ in (13)–(15) of the opposite comparison, with $Q=p^j$ the primitive conductor. There we proved $\|\Theta_{DG,Q}\|_\infty\ll Q^{1/2}(1+\log Q)$ and $\sum_{\operatorname{cond}\vartheta=Q}|\Theta_{J,Q}(\vartheta)|^4\ll_\varepsilon Q^{1+\varepsilon}$. The primitive transform of $J$ is a bounded linear combination, with bounded coefficients, of $L(1/2,\nu_\vartheta)$ for Hecke characters of $K$ of conductor norm $\asymp Q$ and fixed angular types. In particular their analytic conductors are also $\asymp Q$. [Han Wu, Burgess-like subconvexity for GL(1), Theorem 1.1](https://arxiv.org/pdf/1604.08551#page=3) gives
$$
                 \|\Theta_{J,Q}\|_\infty\ll_{\varepsilon}
                              Q^{1/4-\Delta+\varepsilon}.
$$
The estimate applies to all the surviving old characters. Fixed old Euler factors and generator phases are uniformly bounded. Combining the maximum and fourth moment gives $\sum_{\operatorname{cond}\vartheta=Q}|\Theta_{J,Q}(\vartheta)|^8\ll_\varepsilon Q^{2-4\Delta+\varepsilon}$.

Let $U_N=(\mathbf Z/N)^\times$. With the unnormalized multiplicative transform and its $1/\varphi(N)$ inverse, Parseval on the finite unit group gives
$$
 \frac1{\varphi(N)}\sum_{u\in U_N}|R_m(u)|^2
   =\frac1{\varphi(N)^2}\sum_{\vartheta}
           |\Theta_{DG,N}(\vartheta)|^2|\Theta_{J,N}(\vartheta)|^8
     \ll_\varepsilon N^{1-4\Delta+\varepsilon}.                       \tag{5}
$$
Indeed at conductor $Q$ the summands total $O_\varepsilon(Q^{3-4\Delta+\varepsilon})$. The imprimitive transform is the one at its primitive layer. The trivial term is zero by oddness. Summing over the powers of $p$ and using $\varphi(N)\asymp N$ gives (5).

Inertia at the opposite place has full image on the $\bar\pi$-torsion in $U_N$. On this connected ordinary line its action is cyclotomic times an unramified character by the determinant and the étale line. The local base field at the split good place is $\mathbf Q_p$, so cyclotomic inertia surjects onto $U_N$. Consequently conjugation over $K$ in the formula for $R_m$ applies the **same** fifth-power unit shift to all coordinates, uniformly over $U_N^5$. The average of $|R_m(u_i)|^2$ over embeddings extending either complex embedding of $K$ is at most $g$ times the mean in (5); a conjugate complex orientation has the same absolute values. This remains true if different indices happen to have equal values. Since $g\le5$, the sum of the average squares over the tuple has the same bound. Jensen's inequality and $\max(1,|z_1|,\ldots,|z_g|)^2\le1+\sum_i|z_i|^2$ give an average logarithmic positive archimedean contribution at most
$$
                (1/2-2\Delta+\varepsilon)\log N+O_\varepsilon(1).    \tag{6}
$$

For $h_p\ge4$ add (6), half of (4), and the fixed bad-place contribution. Dividing by $\log N$ and letting $\varepsilon$ decrease proves the first line of (1). For $h_p<4$, half of (2) as a denominator contribution and half of (4) already give $2\log N+O_p(1)$, and the archimedean terms are nonnegative. This proves the second line. The finite-place signs used here are the usual signs in the definition of a projective height and involve no assumption on the support of a numerator. To deduce finiteness at infinitely many study primes from this dichotomy one would still need an independent lower estimate excluding the smaller height growth along infinitely many of these native towers.
