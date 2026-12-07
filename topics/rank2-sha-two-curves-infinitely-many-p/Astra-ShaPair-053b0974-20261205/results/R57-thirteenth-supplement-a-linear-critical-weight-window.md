# A linear bound for the critical weights needed by both original tame moments

Fix an allowed pair $s,\ell$, $m=p^a\mid(s+1,\ell+1)$, and the original functions $V_j$, weights $J_s,J_\ell$, Gaussian old modulus $F$, Euler factors $e_j$ and Néron frames of the high-critical-value comparison. Let $V_+$ denote the same sum formed from $D\log g_+$ before quadratic projection. The following coefficients depend only on the study prime, its chosen place, the fixed Néron model, and the precision. They work for all the admissible pairs at that prime.

Take $t=-x/y$ on $E_j:y^2=x^3-d_j^2x$, with $t(O)=0$. At an ordinary prime put $G=E_j[\beta_j]$, where $\beta_j$ is the connected Gaussian prime element used in the actual old norm, and put $\alpha_j=p/\beta_j$. At a supersingular prime put $G=E_j[p]$. Write $n=|G|-1$, so $n=p-1$ or $p^2-1$ respectively. Define the finite algebraic Newton sums
$$
 S_{j,r}=\sum_{W\in G\setminus\{O\}}t(W)^r,\qquad
 c_{j,r}=[t^r]V_j(t).
$$
Then $S_{j,r}=0$ for $4\nmid r$; for $r\ge1$ one has
$v_p(S_{j,r})\ge\lceil r/n\rceil$. In the marked embedding,
$$
 -\sum_{\substack{1\le r\le an\\4\mid r}}\frac{S_{j,r}}p c_{j,r}
 \equiv
 \begin{cases}
 (1-\alpha_j^{-1})\,2Fs\ell e_j\,\epsilon_m\mathscr H_{d_j}
                  &\text{ordinary},\\
 (1+p)\,2Fs\ell e_j\,\epsilon_m\mathscr H_{d_j}
                  &\text{supersingular}
 \end{cases}
 \pmod {p^a}.                                                     \tag{1}
$$
Here each outer summand is integral. Both displayed Euler factors are units under the hypotheses of the preceding comparison. On the common model of $g_+$ use $S_{1,r}$ and $c_{+,r}=[t^r]V_+(t)$. The right side is $(1-\alpha_1^{-1}\sigma^e)V_+(O)$ at an ordinary prime and $(1+p)V_+(O)$ at a supersingular prime, with $e\in\{0,1\}$ the old character label at the connected prime. Both eigenvalues at a split study prime are units as in the common-function comparison.

To prove the Newton-sum bounds, in the formal coordinate $t$ the kernel in question is defined by $[\beta_j]$ at an ordinary prime and by $[-p]$ at a supersingular prime. Its nonzero parameters have valuation $1/n$. Indeed division of the endomorphism series by $t$ gives a constant of valuation one, its first unit coefficient in degree $n$, and lower intermediate coefficients divisible by $p$. Weierstrass preparation, or the first segment of its Newton polygon, gives the assertion for all $n$ roots. The kernel is defined over the unramified study field, so the sum is Galois invariant there and its valuation is integral. Since $[i]^*t=it$, the vanishing outside $4\mid r$ follows from permuting the roots. The parameters are finite: the poles of $t$ are supported on the nonzero two-torsion whereas $|G|$ is odd.

The translates defining $V_j$ have no poles on the formal disc, by the original separation of their punctured $s$- and $\ell$-torsion grids from the old divisor. They have integral Taylor series over an unramified field. Substitution at $t(W)$, followed by the finite sum, gives
$$
 \sum_{W\in G}V_j(W)=|G|\,V_j(O)+\sum_{r\ge1} S_{j,r}c_{j,r}.
$$
The left side is $-pV_j(O)$ exactly in the supersingular case. In the ordinary case it is $\beta_jV_j(O)$ modulo $p^{a+1}$: take the actual connected norm, reindex the two angles modulo $m$, and use both zero axes of the original array. A wrap of an integral lift, and any vanished lower-weight sum, is multiplied by $\beta_j$, of valuation one. For the common unprojected function the corresponding right side before reduction is $\beta_1\sigma^e V_+(O)$ modulo $p^{a+1}$, by the same two original axis identities. Subtract the constant term and divide by $p$ in characteristic zero. For $r>an$, the divided summands are in $p^a$, establishing (1).

In particular (1) is a finite linear combination of the actual critical Hecke values through $k=an$. With $\mathcal L_j(t)=\int_0^t\omega_j$ in this coordinate, $\mathcal L_j(t)=t+\cdots$ and $\mathcal L_j(it)=i\mathcal L_j(t)$. For the indices used in (1),
$$
 c_{j,r}=2Fs\ell\sum_{\substack{4\le k\le r\\4\mid k}}
 [t^r]\mathcal L_j(t)^k\frac{\mathcal A_{j,k}}{k!},                \tag{2}
$$
where $\mathcal A_{j,k}$ is the normalized series (1) of the high-critical-value comparison. This is ordinary characteristic-zero Taylor expansion in the invariant logarithm. Substituting its Gaussian ideal sum into (2) cancels the displayed factorial exactly. Integrality applies after forming each $c_{j,r}$; dividing an individual integral derivative by $k!$ need not preserve integrality. Both positive original curves admit literally the same coefficients after scaling the derivatives: if $S_{*,r}$ and $\mathcal L_*$ are taken on $y^2=x^3-x$ at the same study place, then
$$
 S_{j,r}[t^r]\mathcal L_j(t)^k
   = d_j^{-k/2}S_{*,r}[t^r]\mathcal L_*(t)^k .
$$
Indeed $(x,y)\mapsto(x/d_j,y/d_j^{3/2})$ makes $t_*=\sqrt{d_j}\,t$ and $\omega_*=\sqrt{d_j}\,\omega_j$, and identifies the connected kernels. The formula is independent of the choice of the square root because $4\mid k$. It retains the $e_j$, the two old characters and the ordinary unit root of each original curve in (1).

The precision loss at the endpoint of the universal Taylor cutoff is exact for the coefficient itself. Write $[\gamma]t=\gamma t+\cdots+u t^{n+1}+\cdots$, with $\gamma=\beta_j$ or $-p$, and $u$ a unit. Dividing the equation for any nonzero kernel point by $p\,t(W)$ gives $t(W)^n/p\equiv-\gamma/(pu)$ in the geometric residue field. All intermediate terms have positive valuation there. Thus $S_{j,an}/p^a\equiv n(-\gamma/(pu))^a\ne0$. The last coefficient in (1) has valuation precisely $a-1$. This says nothing by itself about the value of the accompanying Taylor coefficient of $V_j$ or the nonvanishing of the sum.

The same $S_{j,r}$ can be computed without constructing a division field: take the finite étale characteristic-zero algebra of the nonzero kernel points, form the characteristic polynomial of multiplication by $t$, and use its ordinary Newton identities, with repetitions of $t(W)$ retained. At a supersingular prime the kernel is all of $E_j[p]$, and these coefficients are rational. In the ordinary case the specified Gaussian kernel gives coefficients in $\mathbf Q(i)$. This finite calculation and (2) do not bound the mixed valuation as the study prime varies.

There is also a sparse form of (1) using at most the $a$ critical weights $n,2n,\ldots,an$. Put $\gamma=\beta_j$ or $-p$ as above and $q=n+1$. In the ordinary case $[\beta_j]$ is the actual endomorphism reducing to the $p$-power Frobenius: its action on the tangent line is zero, which distinguishes the connected root of the CM Frobenius polynomial from its unit root. In the supersingular case $[-p]$ reduces to the $p^2$-power Frobenius. Thus in both cases $[\gamma](t)\equiv t^q\bmod p$. Choose the strictly isomorphic standard Lubin--Tate coordinate $T$ in which $[\gamma](T)=\gamma T+T^q$. Its logarithm $L_\gamma(T)=T+\cdots$ is uniquely determined by $L_\gamma(\gamma T+T^q)=\gamma L_\gamma(T)$ and identifies the original invariant differential under the strict isomorphism. For $\zeta^n=1$ the standard endomorphism is $\zeta T$, as is seen by commuting with the displayed $[\gamma]$. Hence $L_\gamma(\zeta T)=\zeta L_\gamma(T)$.

Each nonzero $G$-parameter in this coordinate satisfies $T(W)^n=-\gamma$. Its $r$-th Newton sum is zero unless $n\mid r$, and is $n(-\gamma)^j$ at $r=jn$. Consequently the left side of (1) can equivalently be computed modulo $p^a$ as
$$
 -\frac np\sum_{j=1}^a(-\gamma)^j
 \sum_{h=1}^j [T^{jn}]L_\gamma(T)^{hn}\,
                   \frac{D^{hn}V(O)}{(hn)!}.
$$
In fact the inner sum is exactly the integral coefficient $[T^{jn}]V$ in the strict coordinate. The same expression applies to $V_+$, with the original deck action retained on the right side of (1). In the supersingular case the two original models now have identical coefficients at every weight. The formula makes no separate integrality assertion for the individual terms indexed by $h$.

The function V, its exact norm identity, all fixed Euler factors and the critical values used here are those in [the high-critical comparison](R57-thirteenth-supplement-high-critical-values-for-the-original-tame-moments.md), built from [the original common Robert function](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md). The sparse coordinate change is strict, so it leaves the original Néron invariant differential unchanged.
