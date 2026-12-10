# R57.427. Removing the diagonal factorial with an ordinary unit, and the denominator threshold on every fixed progression

Use the diagonal $s=Bt$ of R426, $B=48h$, and $\theta=\psi/\bar\psi$ on $K=\mathbf Q(i)$. For all large $t$ put
$$
 \begin{split}
 D_s&=(2s+1)!\,\pi^{2s}L_K(1,\theta^{2s+1})/\Omega^{4s+2},\\
 T_t&=(2s+1)C_{s,s}/D_s
      =\frac{2L(f_s\times g_s,2s+1)}
                   {\sqrt{30003}\,L_K(1,\theta^{2s+1})}.
 \end{split}                                                        \tag{1}
$$
These are nonzero rational numbers. For all sufficiently large $p$ split in $K$ with $p-1\mid s$, $v_p(D_s)=0$. Thus at every matching ordinary prime of R426 §4,
$$
  v_p(T_t)=v_p(2s+1)+
      \operatorname{length}_{\mathbf Z_p}\operatorname{Sel}_{\rm BK}(\mathbf Q,A_{t,t,p}).
                                                                         \tag{2}
$$

Write $\operatorname{den}$ for the positive denominator in lowest terms, taking it to be 1 at any omitted small $t$. For **each fixed** $b\ge2$ we have
$$
 \liminf_{X\to\infty}\frac{\sum_{j\le X}\log\operatorname{den}(T_{2^b j})}
                                 {X\log X}
             \ \ge\ \begin{cases} 4(b+4) &\text{unconditionally},\\
                                     8(b+4) &\text{if G1 fails}. \end{cases}       \tag{3}
$$
We use only a subset of matching primes. The unconditional term is essential: even the known Mordell–Weil ranks already rule out any polynomial mean bound with exponent independent of $b$.

## 1. Rationality and units

For $r=2s+2$ the Rankin unfolding gives
$$
       \langle f_s,f_s\rangle_{\Gamma_1(32)}
            =128\,\frac{(r-1)!}{(4\pi)^r} L_K(1,\theta^{2s+1}) .          \tag{4}
$$
Here use the ordinary fundamental domain for the effective action. Indeed for $\Re z>1$ the Dirichlet series of the absolute squares of the unitary Fourier coefficients is
$$
 \frac{\zeta^{(2)}(z)L(z,\chi_{-4})L_K(z,\theta^{2s+1})}
      {\zeta^{(2)}(2z)} .
$$
At split places multiply the geometric series of the two Satake parameters and their conjugates (the adjoint parameters are 1 and the two ratios). At inert places the even coefficients have absolute value one and the odd ones vanish, giving $(1-l^{-2z})^{-1}$. At 2 both $f_s$ and the indicated odd power of $\theta$ have trivial local factor. The latter character has nontrivial finite unit part since the dyadic phase of $\psi$ on a Gaussian unit $i$ is $i^{-1}$, whose ratio with its conjugate is $-1$.

The residue at 1 is $L_K(1,\theta^{2s+1})/\pi$ by $L(1,\chi_{-4})=\pi/4$ and the omitted factors of zeta. Unfold at infinity (width 1), whose Eisenstein residue is the reciprocal of the volume $128\pi$ by the index formula. This proves (4) and positivity of the denominator value. Substitution in KLZ Theorem 2.7.2 as in R425 §1 shows $T_t$ is rational, since the power of $2\pi i$ is $r$, the factor $i^{1-r}$ leaves $i$, and $G(\chi_F)=i\sqrt{30003}$. Thus $D_s$ is rational by R425–426.

Apply the same primitive Hida–Tilouine interpolation as in R425 over the Gaussian field alone, to $\theta^{2s+1}\mathrm N_K^{-1}$ on the conjugate CM type. Here $m_0=2,\ d=2s$. This gives exactly the powers in $D_s$: $\Gamma(2+2s)$, $\pi^{2s}$, and $\Omega^{2+4s}$ in the denominator for the period. The finite conductor stays fixed (the dyadic character has order two), and the comparison constants are units off a fixed finite set by the elliptic version of R425 §2. At $p=\pi_p\bar\pi_p$ with $\pi_p=\psi(\mathfrak p)$ of positive valuation, the two subtracted quantities in the Euler multipliers have valuations $2s$ and $2s+1$: they are
$$
       (\pi_p/\bar\pi_p)^{2s+1}/p,\qquad
       (\pi_p/\bar\pi_p)^{2s+1},
$$
respectively. For $s=0$ the first is $\bar\pi_p^{-2}\not\equiv1\bmod p$ by the even Hasse-bounded trace; the second has positive valuation. So all Euler factors here are units.

The base value $D_0$ is fixed, nonzero by (4) at $s=0$, and algebraic by this same CM algebraicity formula. Thus the integral Katz value at $s=0$ is a unit off a fixed finite set. When $p-1\mid s$, the avatar of the twist $\theta^{2s}$ is 1 modulo $p$ on the entire ray Galois group by split Gaussian coefficients. Congruence of integrals of these characters against the same bounded integral measure proves the claimed unit assertion, hence (2).

## 2. Mean logarithmic size on every fixed progression

On any fixed progression $t=t_0+aj$ as in R426 one has
$$
                  \sum_{j\le X}|L_t|^2\ll_\epsilon X^{1+\epsilon}.        \tag{5}
$$
Here is a proof using the geometry of R426, without needing any lower bound for an individual central value. Work dyadically with $j\asymp X$; majorize the cutoff by a smooth nonnegative function of $j/X$ supported on a slightly larger compact interval of positive reals. Use the short functional equation there and truncate at $NI\le X^{1+\rho}$ with a fixed arbitrarily small $\rho>0$. By Cauchy it suffices to treat one dyadic ideal shell $A\le NI<2A$, one ideal class, and one of a fixed finite partition into short arcs of the projective direction of $\alpha_1$ in R426 §3. Partition so that the phase map $\arg\alpha_1\mapsto4Ba\arg\alpha_1+\text{constant}$ has image length below $\pi$ on each arc, before reduction modulo $2\pi$.

Group the terms by projective lines over $R=M^+$. By R426 §3 their frequencies in turns are separated modulo 1 by $\gg A^{-1}$. The coefficient of a line of height $H$, after extracting the frequency in $j$, and all fixed-order derivatives in $j/X$, are $O(1/H)$ by that same multiplicity bound and the cutoff estimates. The number of lines with $H\le Y$ is $O(Y^2)$ for $Y\ge1$, since one can balance integral coordinates of both embedding lengths $O(\sqrt Y)$ in a fixed rank-four lattice. Heights are bounded below and $H\ll A^{1/2}$. Hence the sum of the squared bounds is $O(\log(2A))$.

On expanding the square, summation by parts twice bounds the contribution of each pair by
$$
        \ll X(H_1H_2)^{-1}(1+X\|\xi_1-\xi_2\|)^{-2}.
$$
Each row sum of the last kernel is $O(1+A/X)$ by separation. Use $2/(H_1H_2)\le H_1^{-2}+H_2^{-2}$ to get $O((X+A)\log(2A))$ in the block. Restoring the $O(\log X)$ shells costs only powers of logarithms. Taking $\rho<\epsilon$ gives (5) by dyadic summation.

We also have $L_K(1,\theta^{2s+1})^{-1}\ll_\epsilon s^\epsilon$. For details put $\chi=\theta^{2s+1}$; neither $\chi$ nor $\chi^2$ is trivial. For $1\le\sigma\le2$,
$$
            |L_K(\sigma,\chi^2)|+|L'_K(\sigma,\chi)|\ll_\eta s^\eta
$$
for each $\eta>0$. Indeed on $1+\alpha$ the Euler series is absolutely bounded for fixed $\alpha>0$, and on $-\alpha$ the Hecke functional equation and Stirling give $O_\alpha((s+|\Im z|+2)^{1+2\alpha})$ for both functions, since the finite conductors are bounded. Applying the three-lines principle with Gaussian decay in the imaginary direction gives $O_\alpha(s^{2\alpha})$ on $1-\alpha\le\Re z\le1+\alpha,\ |\Im z|\le1$; Cauchy's formula with smaller fixed radius gives the assertion. Positivity of $3+4\cos x+\cos2x$ in the logarithms of the Euler products gives
$$
            \zeta_K(\sigma)^3 |L_K(\sigma,\chi)|^4
                                  |L_K(\sigma,\chi^2)|\ge1\quad(\sigma>1)
$$
(the omitted dyadic local factor of $\chi$ causes no problem since $3-1>0$). At $\sigma=1+s^{-12\eta}$ it follows that $|L_K(\sigma,\chi)|\gg_\eta s^{-37\eta/4}$, whereas moving to 1 costs $O_\eta(s^{-11\eta})$. This proves the inverse bound.

By (5), this inverse bound and Jensen's inequality for $\log(1+|T|^2)$, we obtain
$$
              \sum_{j\le X}\log^+|T_{t_0+aj}|=o(X\log X)               \tag{6}
$$
on each fixed progression. This bound requires no sign assertion about the primitive center.

## 3. Counting the same eligible primes in each term

At $t=2^b j$ take all sufficiently large primes splitting in both $K,F$ and satisfying $p-1\mid 48\cdot 2^b j$. Use $n=1+v_p(j)$, so both conditions of R425 (2) hold. Put $D=48\cdot2^b$, $g_p=(D,p-1)$. Even counting just depth one, the total log of the selected primes with multiplicity over $j\le X$ is
$$
     \sum_{\substack{p\le DX+1\\p\ \mathrm{split\ in\ both}}}
          \log p\left\lfloor\frac{Xg_p}{p-1}\right\rfloor
             =(b+4+o(1))X\log X.                                   \tag{7}
$$
The floor errors cost $O_D(X)$. Expand $g_p=\sum_{r\mid D,\,r\mid p-1}\varphi(r)$. Each summand gives leading coefficient
$$
             \frac{\varphi(r)}
                       {[\mathbf Q(\mu_{\operatorname{lcm}(4,r)},F):\mathbf Q]}
               =\frac{\varphi(r)}{2\varphi(\operatorname{lcm}(4,r))}
$$
by the prime number theorem in fixed progressions and partial summation. Indeed $F$ has conductor divisible by 73 and 137 and is not in any of these cyclotomic fields.

For $r=2^a,\ 0\le a\le b+4$, the terms are $1/4,1/4$, then $1/2$ for every $a\ge2$. The divisors $3\cdot2^a$ give the same list, proving (7). Excluding finitely many $p$ changes only $O(X)$.

Now (2) and R426 imply divisibility of the reduced numerator by the fourth powers of the selected primes unconditionally and their eighth powers if G1 fails. The identity $\log\operatorname{den} T=\log|\operatorname{num} T|-\log|T|$, (6) and (7) give (3). Thus an upper liminf strictly below $8(b+4)$ for even one such progression suffices for G1. This argument provides no such upper estimate.