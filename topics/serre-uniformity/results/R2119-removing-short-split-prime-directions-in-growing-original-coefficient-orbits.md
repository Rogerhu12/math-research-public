# Removing the short split-prime directions in growing original coefficient orbits

**Proved.** Let $M=\mathbf Q(\sqrt{-3})$. In either splitting $\epsilon=\chi_{-3}(p)$, retain the genuine $x,w_x,C\asymp1+R_x$ and CM type of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md). Put $n=p-\epsilon$, $m_0=n$ in the inert case and $m_0=n/2$ in the split case. For every fixed $0<\beta<1$, let $b\mid m_0$, $(b,6)=1$, with
$$
                          6b\le \exp((\log p)^\beta).
$$
Take the characters of exact order $m_0/b$ and the same nontrivial cubic restriction as before. If $p>c_{\beta,\eta}(1+C)^{1+\eta}$, their positive-sign orbit has a nonzero central value and their negative-sign orbit has a nonzero central derivative, according to the actual sign $w_x$. The corresponding multiplicities in the specified inverse finite-character CM type are zero and one, respectively, by the modular rank-zero/rank-one theorem used in [the primitive central-value theorem](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md). These are statements about the single specified coefficient orbit; no hypothesis on the smallest noncentral directions of its kernel is needed.

For the local inputs, in the inert case the character exponent is odd, and in the split case it is even. Removing an index prime to six preserves the full 2- and 3-primary orders and the cubic restriction. At $p$ the order $m_0/b\gg p\exp(-(\log p)^\beta)$ remains large after the possible cubic twist, so the rational conductor is $p^2C^2$ with the original $C$. The original dyadic cancellation and unramified value $\epsilon$ at three persist. This gives the same actual sign and normalizer-fixed $p$-line, and the coefficient orbit remains transitive over $M$. For the negative sign, the target Hecke character restricts on rational ideles as in the cubic-support theorem: its induction has trivial nebentype, the quadratic self-twist by $\chi_M$, and the indicated two conjugate infinity types. These are exactly the rank-one hypotheses in §3 of the primitive central-value theorem.

This enlarges [the short-direction window](R2119-short-split-ideal-directions-in-growing-kernels-of-the-original-coefficient-orbits.md). Here the weighted mean is over the same physical characters as before. The weights remove all sufficiently small split axes before the product count; differentiation creates additional terms on single axes, treated in §4.

### 1. Primitive directions and individual rational lines

Write $P=\log p$, $\Phi_\theta=\psi_{A_x}\Xi_\theta$, $u=2\pi/(Cp)$, and $m=\mathrm{rad}(p^2C^2)$. The positive central value and the negative central derivative are twice the smoothed ideal series with respective kernels $e^{-s}$ and $E_1(s)=\int_s^\infty e^{-t}\,dt/t$. This is the weight-two central formula in the cited theorem. Choose a member $\theta_*$ of exact order $m_0/b$ of this orbit. All retained characters are $\theta_*^{1+3j}$, $j\bmod t_0=(m_0/b)/3$, with one residue excluded modulo each prime other than three dividing $m_0/b$. The varying character $\Theta=\Xi_{\theta_*}^3$ is unramified outside $p$. On the cyclic projective unit residue group of size $n$ it has kernel of size $a=n/t_0\le6b$. At a split $p$ the two nonunit lines do not occur. The normalized Ramanujan weight $w$ has
$$
   |w(L)|\le1/\varphi(d),\qquad
   \sum_L|w(L)|\le a\,2^{\omega(t_0)}
 \tag{1}
$$
when $d$ is the order of $L$ in the quotient, by the independent prime-coordinate computation (4)–(6) of the cited proof.

For every rational split prime $\ell\nmid m$ choose a prime ideal $\mathfrak l$ over it and a generator $\pi_\ell$, using class number one. Each integral ideal prime to $m$ is uniquely $(h)\mathfrak a_v$ with $h>0$, $(h,m)=1$, where the finitely supported signed exponent $v_\ell$ contributes $\mathfrak l^{v_\ell}$ for $v_\ell>0$ and $\overline{\mathfrak l}^{-v_\ell}$ for $v_\ell<0$. Inert primes are absorbed into $h$ and the ramified prime over three is excluded. Use the corresponding product generator $\alpha_v$, so
$$
 \lambda(v)=|\alpha_v|=\sqrt{N\mathfrak a_v}=\prod_\ell\ell^{|v_\ell|/2},
 \qquad K(v)=1/\lambda(v).
$$
The projective residue of $\alpha_v$ is multiplicative in the additive vector $v$, since $\pi_\ell\bar\pi_\ell=\ell$. Unit choices do not affect $\Theta$. Write $\xi_\theta(v)=\Phi_\theta(\mathfrak a_v)/\lambda(v)$, a unitary character of the additive exponent group, since the two unitary values at the conjugate split primes are reciprocal. For every shift $t$ in that group,
$$
           \left|\mathrm{Avg}_\theta\,\xi_\theta(v+t)\right|
             \le1/\varphi(d(v+t)),
$$
where $d(v+t)$ is the order in the $\Theta$ quotient.

Put $L_m(s)=L(s,\chi_{-3})\prod_{\ell\mid m}(1-\chi_{-3}(\ell)\ell^{-s})$ and $B=-\gamma_{\!E}-\log u+2L_m'(1)/L_m(1)$. The central estimates quoted there give $L_m(1)\gg1/(1+\log\log(3C^2))$, $B\asymp P$ in our range, and $2^{\omega(m)}\sqrt u\ll p^{-1/2}$. For $\lambda(v)\le p^{1/10}$, partial summation on the rational multiples $h$ replaces the half-series contribution by
$$
       L_m(1)\,\xi_\theta(v)K(v)
       \begin{cases}
          1 & (+),\\
          B-2\log\lambda(v) & (-).
       \end{cases}
 \tag{2}
$$
The absolute error per primitive direction is $O(2^{\omega(m)}\sqrt u)$ in each case. Indeed partial sums of the truncated rational character are $O(2^{\omega(m)})$. The two remainder functions $(1-e^{-u\lambda^2h^2})/h$ and $(E_1(u\lambda^2h^2)+\gamma_E+\log(u\lambda^2h^2))/h$ have total variation $O(\lambda\sqrt u)$ by rescaling. The logarithmic term sums using $L_m'(1)$. These short directions are genuinely shortest: if a generator and another vector of no larger size agree projectively modulo $p$, their integral determinant is divisible by $p$ and is $O(p^{1/5})<p$, so they are rationally proportional. The primitive ideal direction is then unique up to units when one passes from elements to ideals. There are $O(p^{1/5})$ such directions.

For each fixed shift $t$, multiply the central series by $\xi_\theta(t)$ before averaging. The normalized absolute error after summing (2) is $O(p^{-3/10})$. For the other directions use the index-$p$ planar and long-shortest-line estimates of §§1–3 of the primitive central-value theorem. Shifting $w$ only permutes the projective unit lines, preserving (1). The off-shortest error is $O(a2^{\omega(t_0)}\sqrt{C/p})$; the shortest directions with length $>p^{1/10}$ cost $O(a2^{\omega(t_0)}p^{-1/10}(1+\log\log(3C^2))(1+P))$ for either sign. The same proof applies to the split unit lines. Thus the half-average with any shift $t$ equals the sum of (2), with $\xi_\theta(v)$ replaced by $\mathrm{Avg}_\theta\xi_\theta(v+t)$, plus $O_{\eta,\beta}(p^{-c_\eta})$. Here $a=\exp(O(P^\beta))=p^{o(1)}$.

### 2. The finite Euler product and its truncation

Choose constants $2\beta<\kappa<2$ and $\beta<\tau<\kappa/2$, and set $Y=P^\kappa$. Let $\mathcal S$ be the rational split primes $\ell\le Y$ prime to $m$, and put $\rho_\ell=\ell^{-1/2}$. In the group ring of signed exponents define the real symmetric coefficients $m_t$ by
$$
 \sum_t m_t X^t
     =\prod_{\ell\in\mathcal S}
       \frac{(1-\rho_\ell X_\ell)(1-\rho_\ell X_\ell^{-1})}{1-\rho_\ell^2}.
 \tag{3}
$$
Its full $\ell^1$ mass is $\exp(O(\sqrt Y))=\exp(o(P/\log P))$. For every fixed $H>0$,
$$
       \sum_{\lambda(t)>p^{1/100}} |m_t|
                             \ll_{\kappa,H}\exp(-H P/\log P).
 \tag{4}
$$
Indeed take the Rankin exponent $200(H+1)/\log P$. The logarithm of the absolute mass weighted by $\lambda(t)$ to this power is $O_{\kappa,H}(\sqrt Y)$, by (3) and $\ell\le P^\kappa$. This is $o(P/\log P)$, proving (4). The constants are independent of the removed primes dividing the actual conductor.

Weight the true orbit by $\sum_{\lambda(t)\le p^{1/100}}m_t\xi_\theta(t)$. If all central values or all central derivatives under consideration were zero, their weighted mean would also be zero. By §1 its half equals the corresponding weighted sum (2), up to $O_{\beta,\eta}(p^{-c_\eta/2})$. Write $g=v+t$, and restrict to $\lambda(g)\le p^{2/25}$. In the complementary part $\lambda(v)>p^{7/100}$, so $K(v)(1+P)\ll p^{-7/100}(1+P)$. For fixed $t$, distinct primitive directions with $\lambda(v)\le p^{1/10}$ give distinct projective residue lines, up to at most the fixed number of units, by the same determinant argument. Summing (1) and then $|m_t|$ therefore discards an error $O(p^{-7/100+o(1)})$ apart from $L_m(1)(1+P)$.

For every remaining $g$ and every retained $t$, one has $\lambda(g-t)\le p^{9/100}<p^{1/10}$. Extend $t$ in this part back to the full finite product (3). Uniformly $K(g-t)(1+\log\lambda(g-t))\ll1$. Also $\sum_{\lambda(g)\le p^{2/25}}|\mathrm{Avg}_\theta\xi_\theta(g)|\ll a2^{\omega(t_0)}$ by (1) and the same injection. The elementary bound $\omega(t_0)=O(P/\log P)$ follows by comparison with the product of the first $\omega(t_0)$ integers. Hence (4), with a sufficiently large fixed $H$, bounds this last error by $O(\exp(-P/\log P))$, even with the factors $B$ or $L_m(1)$.

Convolution on the signed coordinates now removes every small axis exactly:
$$
 (m*K)(g)=
 \begin{cases}
 K(g),&g_\ell=0\text{ for all }\ell\in\mathcal S,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{5}
$$
Indeed for a single axis the product of (3) with $\sum_{j\in\mathbf Z}\rho^{|j|}X^j$ is one. Call an exponent with these coordinates zero rough. Every nonzero rough exponent has $\lambda>\sqrt Y$.

### 3. Counting rough directions in a translated residue subgroup

Uniformly for every shift $t$,
$$
 \sum_{\substack{g\ne0\ {\rm rough}\\\lambda(g)\le p^{2/25}}}
             K(g)\,\left|\mathrm{Avg}_\theta\xi_\theta(g+t)\right|=o_\beta(1).
 \tag{6}
$$
There is a power saving in $\log p$. For $R\le\lambda(g)<2R$, $\sqrt Y/2\le R$, and fixed order $d=d(g+t)$, the residues of $g$ lie in a single translate of the inverse image of the order-$d$ subgroup. Its size is $ad$. For $R\le p^{\epsilon_0}$, choose
$$
      k=\left\lfloor \min\left(P^\tau,\frac{P}{20\log(2R)}\right)\right\rfloor ,
$$
where $\epsilon_0>0$ is a sufficiently small constant depending only on $\beta,\kappa,\tau$. Designate one of the two primes above each split prime independently and retain a direction only if all its factors use designated sides. Each direction survives with probability at least $(2R)^{-2\log 2/\log Y}$, since its norm has at most $2\log(2R)/\log Y$ prime factors counted with multiplicity. Fix a designation retaining this fraction.

Ordered $k$-fold products remain primitive, have length at most $(2R)^k\le p^{1/20}$, and lie in a single translate of that same subgroup (the translate is now multiplied $k$ times). Equal projective residues force rationally proportional generators by the determinant bound, hence equal primitive ideals. Each product ideal has at most $k^{\,2k\log(2R)/\log Y}$ ordered factorizations: its prime factors are all $>Y$ on one side and assigning each occurrence to one of $k$ slots bounds the count. This bound allows repeated prime powers and overcounts harmlessly. The fixed unit convention costs at most an absolute constant after taking the $k$-th root, or one can count only ideals throughout. Thus the number $T_{R,d}$ of original directions at this order satisfies
$$
       T_{R,d}\ll (ad)^{1/k}(2R)^{(2\log k+2\log 2)/\log Y}.
 \tag{7}
$$
The shift is absent from the bound.

For $d\le(2R)^2$, (7) is $O_\beta(R^{1-c_\beta})$ for a fixed $c_\beta>0$. Indeed the exponent from the second factor is at most $2\tau/\kappa+o(1)<1$. When $k=\lfloor P^\tau\rfloor$, $\log a/k=o(1)$ and $2/k=o(1)$. Otherwise $k\ge P/(40\log(2R))$ after decreasing $\epsilon_0$; hence $\log a/k\le40P^{\beta-1}\log(2R)$. In this latter case $2/k\le 100\epsilon_0$ for large $p$. Take $\epsilon_0<(1-2\tau/\kappa)/400$. Using $\sum_{d\le X}1/\varphi(d)\ll\log(2X)\log\log(3X)$, the interval's weighted sum at these orders is $O(R^{-c_\beta}\log(2R)\log\log(3R))$. At $d>(2R)^2$, the whole disk contains $O(R^2)$ possible vectors, while $1/\varphi(d)\ll\log\log(3R)/R^2$ by the elementary totient bound. Their contribution is $O(\log\log(3R)/R)$. The geometric sum from $\sqrt Y/2$ tends to zero with a power saving in $P$. For $R>p^{\epsilon_0}$ use the projective-line injection and (1) to obtain $O(p^{-\epsilon_0+o(1)})$ for the entire remaining portion of (6). This proves (6).

### 4. The two central means

For the positive sign, (5)–(6) leave the unit ideal $g=0$, with weight one. The weighted half-mean is $L_m(1)(1+o(1))+O(\exp(-P/\log P))$, so some orbit member has nonzero central value.

For the negative sign one must also handle the factor $\log\lambda(v)$ before convolution. Write $K_{\rm out}$ for the kernel on the coordinates outside $\mathcal S$; the contribution of $\log\lambda_{\rm out}$ after convolution is supported on rough vectors, with weight $K_{\rm out}\log\lambda_{\rm out}$. The zero vector gives zero, and by (6) its total absolute contribution is $o(P)$ before multiplication by $L_m(1)$. For the small coordinates, convoluting the one-dimensional factor $|j|\rho^{|j|}$ with the corresponding factor in (3) gives
$$
          -2\rho^2/(1-\rho^2)\quad (j=0),\qquad
                        \rho^{|j|}\quad(j\ne0).
$$
This is immediate by multiplying the three coefficients of $1+\rho^2-\rho(X+X^{-1})$. All other small coordinates are forced to zero by (5). Including $\tfrac12\log\ell$, the sum of absolute coefficients on these exceptional one-prime axes is $O(\sum_{\ell\le Y}\log\ell/\sqrt\ell)=O(\sqrt Y)$, by Chebyshev and partial summation. For each fixed small-axis component $t$, the remaining rough sum has absolute value at most $1+o(1)$ by (6) with that shift; restricting to $\lambda(g)\le p^{2/25}$ only decreases the absolute bound, since the disjoint prime supports have multiplicative lengths. The total correction is $O(\sqrt Y)=o(P)$. The term multiplied by $B$ equals $B(1+o(1))$ by (5)–(6). Since $B\asymp P$, the weighted derivative half-mean is nonzero as well.

### 5. The original pole and the removable primary factors

Let $D$ be any product of complete primary factors of $m_0$ at primes $\ell\ge5$, with $6D\le\exp((\log p)^\beta)$. Apply the positive orbit statement to every index $b\mid D$. The original toric first-coefficient obstruction may consequently impose full primary order only at primes outside $D$. Indeed if every applicable half-orbit first coefficient vanished at the specified pole, the corresponding test function's Fourier support would have to be trivial on at least one of the retained prime-order subgroups. This is the same prime-subgroup difference argument in the marked split and inert tests. Twisting by the quadratic norm-circle character at inert $p$, and dividing the resulting even exponents by two when $2\parallel p+1$, preserve the odd-primary indices. Both 2 and 3 keep their full physical requirements.

Precisely, the split-reference test uses $L=2^{\,1+\#\{\ell\mid m_0:\ell\nmid D\}}$ with $\sqrt p>2^L(L+2)$. The nonsplit-reference test uses $L=2^{\#\{\ell\mid p+1:\ell\nmid D\}}$ with $p>2^L(L+2)$. The same root sign and conductor window, original pole $q$, marked torus, cusp and frequency are used. The shifted Euler estimate also applies to the negative orbit without inferring a contradiction from the existence of a single point in its one-dimensional CM character space.
In particular if $J$ is nonintegral, either stated numerical test in its respective splitting gives
$$
                 w_x=+1\quad\Longrightarrow\quad
                 p\ll_{\beta,\eta}(1+R_x)^{1+\eta}.
$$
Indeed [the two-splitting pole theorem](R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md) and [the previous full-primary deletion argument, §5](R2119-short-split-ideal-directions-in-growing-kernels-of-the-original-coefficient-orbits.md) require a unit first coefficient for just one of the allowed orders. At each order inversion supplies both cubic halves in the Fourier obstruction. All orders here tend to infinity, the sign and parity are unchanged, and the same finite-cusp zero-integral contradiction applies. This does not cover unrestricted factorizations.
