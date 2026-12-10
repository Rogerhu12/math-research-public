# R1780 — The second moment in every fixed angular progression and a common denominator of the original CM inverse jet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md)。以下保留全部证明正文。

# The second moment in every fixed angular progression and a common denominator of the original CM inverse jet

Take the same section $C(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)$ of $E_1$ and the same additive uniformization and algebraic parameter $w=\wp^{-1/2}$ as in [the cyclotomic inverse calculation](../notes/2026-12-10-one-cyclotomic-cm-inverse-for-both-study-types-and-the-denominators-of-its-original-nonzero-coefficients.md). Write $d=90$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$, $\tau=d/(2A_\Lambda)$, $c_n=[z^n]C$ and
$
                      a_n=\frac{n!}{(2\tau)^n}|c_n|^2.
$
There are constants independent of $L$ such that for $L\ge2$
$
                       \sum_{n\le L}a_n^2\ll_C L\log(2L).             \tag{1}
$
For fixed $6\mid B$ and $b\equiv0\bmod6$, the mass in $L/2<n\le L,\ n\equiv b\bmod B$ is asymptotic to a positive constant times $L$. In particular at least $\gg_{C,B} L/\log(2L)$ of the original Taylor coefficients are nonzero in this progression and window. No lower bound for an individual central critical value enters the proof.

## Magnetic translations and the angular second moment

Put $g(z)=e^{-\tau|z|^2}C(z)$. Its absolute value is bounded and periodic on the hexagonal period lattice $\Lambda$. The exact multiplier at $\lambda\in\Lambda$ is
$
      g(z+\lambda)=e^{\tau(z\bar\lambda-\bar z\lambda)}g(z).
$
Indeed the completed weight-two Eisenstein series of the hexagonal lattice vanishes by the order-three rotation, so the quasi-period of sigma is $\bar\lambda/A_\Lambda$; the sign of its multiplier disappears in the even power $d$. In particular $\mathcal M_\lambda g=g$ for
$\mathcal M_t f(z)=e^{-\tau(z\bar t-\bar zt)}f(z+t)$. For $|u|=1$, set $g_u(z)=g(uz)$ and
$
 I_R(u)=\frac1{\pi R^2}\int_{\mathbf C}g_u(z)\overline{g(z)}
                            e^{-|z|^2/R^2}\,dA(z).
$
Angular integration and the Gaussian integral of a monomial give exactly
$
      I_R(u)=(1-x)\sum_{n\ge0}a_n x^n u^n,\qquad
                        x=\frac{2\tau R^2}{1+2\tau R^2}.              \tag{2}
$
The integrals converge absolutely, for each finite $R$. Formula (2) can also be obtained by radial limits of the Taylor polynomials on concentric circles followed by integration of the nonnegative diagonal series at $u=1$.

Use $\mathcal T=\{t\in\Lambda:|t|\le R\}$, with $J=|\mathcal T|\asymp_\Lambda R^2$ for $R$ sufficiently large. Substitution $z\mapsto z+t$ in $I_R$ replaces $g_u$ by $\mathcal M_tg_u$ and replaces the Gaussian weight by $e^{-|z+t|^2/R^2}$, retaining $\bar g(z)$. Average these exact identities. Cauchy–Schwarz with the factor $\bar g(z)e^{-|z|^2/(2R^2)}$ bounds $|I_R|^2$ by a constant times the sum over $t,t'\in\mathcal T$, divided by $J^2$, of the absolute normalized Gaussian integrals of
$
                     H_{t,t'}=(\mathcal M_tg_u)\overline{\mathcal M_{t'}g_u}.
$
Here the center of the Gaussian is $-t-t'$, the radius is $R$, and the extra factor is $e^{2\operatorname{Re}(t\bar t')/R^2}\le e^2$. This use of the translated weights accommodates a translation set of full radius $R$.

Under translations by $\lambda\in u^{-1}\Lambda$, $H_{t,t'}$ transforms by the character
$\exp[-2\tau(\lambda\overline{t-t'}-\bar\lambda(t-t'))]$, as follows by commuting the two magnetic translations. Identify the dual of $\Lambda$ with $\Lambda$ by the alternating form $\operatorname{Im}(z\bar w)/\operatorname{area}(\Lambda)$. The Fourier frequencies of $H_{t,t'}$ are thus the translate of $u^{-1}\Lambda$ by $\pm d(t-t')$ in these units. Its coefficients are bounded uniformly since $H_{t,t'}$ has uniformly bounded absolute value. This follows by removing the unitary character and integrating the resulting periodic function over one fundamental cell. Convolution with the Gaussian is absolutely summable in these frequencies, and changing the center only changes their phases. Taking multiplicities of $t-t'$ into account gives, for a fixed $c>0$,
$
      |I_R(u)|^2\ll_C R^{-2}
       \sum_{\substack{\Delta\in\Lambda\\|\Delta|\le 2R}}
        \sum_{\lambda\in\Lambda}
                  e^{-cR^2|du\Delta-\lambda|^2}.                      \tag{3}
$
With Haar probability measure on $|u|=1$, the integral of the double sum is $O_{C}(\log(2R))$. Here are the arithmetic details. Up to a fixed rescaling of length, the lattice norm is the Eisenstein integer norm. Put $a(v)=\#\{\alpha\in\mathcal O_K:N\alpha=v\}/6$ for $v\ge1$, and set $a(v)=0$ for $v\le0$. Counting lattice points gives $\sum_{v\le Y}a(v)\ll Y$. Moreover $a(v)^2\le(a*a)(v)$ for Dirichlet convolution. At a split prime this follows from $(j+1)^2\le\binom{j+3}{3}$, at an inert prime by counting pairs of even exponents, and at the ramified prime from $1\le j+1$. Thus
$
                      \sum_{v\le Y}a(v)^2\ll Y\log(2Y).               \tag{4}
$
The contribution of $\Delta=0$ is bounded. For $\Delta\ne0$ the contributions of $\lambda=0$ decay exponentially. For the remaining pairs put $v=N\Delta$ and $N\lambda=d^2 v+h$ in the rescaled lattice. Integrating the Gaussian as a function of the angle first bounds its contribution by
$
             \frac{C}{R\sqrt v}\exp\!\left(-c'
                         \frac{h^2}{1+|h|}\right).                    \tag{5}
$
Indeed for two radii $r,s$, the angular integral is bounded by $C(1+R\sqrt{rs})^{-1}e^{-cR^2(r-s)^2}$ using $1-\cos\theta\gg\theta^2$ on $[-\pi,\pi]$. If $s$ and $r=d\sqrt v$ are not comparable, part of the radial exponential absorbs replacement of the denominator by $R\sqrt v$. Since $v\ll R^2$, the remaining radial exponent is bounded below by $c'h^2/(1+|h|)$.

For fixed $h$, Cauchy–Schwarz and (4) bound the contribution of $Y\le v<2Y$ to $\sum v^{-1/2}a(v)a(d^2v+h)$ by
$C\sqrt{Y+|h|}\log(2Y+2|h|)$. Summing the dyadic intervals up to $CR^2$, dividing by $R$, and summing (5) over $h$ gives $O(\log(2R))$. For instance use $\sqrt{Y+|h|}\le\sqrt Y+\sqrt{|h|}$; the second part costs $O(R^{-1}\log^2(2R))$ after the exponentially convergent $h$-sum. Parseval in (2) and (3) with $R^2=L$ now give (1).

For the first moment on a progression, take a fixed rotation $u\notin K$. In the same Cauchy–Schwarz calculation take first a fixed finite set of $J$ distinct translations. For each nonzero difference $\Delta$, $du\Delta\notin\Lambda$, so its Gaussian frequency sum tends to zero as $R$ tends to infinity. The diagonal contribution is $O_C(1/J)$, uniformly in the choice of this fixed set after taking the limit. Letting $J$ grow gives $I_R(u)\to0$. The roots of unity in $K$ are exactly $\mu_6$. For those rotations $C(uz)=C(z)$, and periodic Gaussian averaging gives $I_R(u)\to c_\Lambda>0$, the mean of $|g|^2$. Averaging (2) over the $B$-th roots of unity with the factor $u^{-b}$ therefore gives Abel mean $6c_\Lambda/B$.

For completeness this Abel mean gives the claimed dyadic sum with no pointwise Tauberian bound. With $u$ now denoting a real variable in $[0,1]$, put mass $L^{-1}a_n e^{-n/L}$ at $u=e^{-n/L}$ for $n\equiv b\bmod B$. Formula (2) and the Abel mean at $x=e^{-(k+1)/L}$ show convergence of moment $k$ to $6c_\Lambda/(B(k+1))$ for every $k\ge0$. Polynomial approximation gives weak convergence to $6c_\Lambda\,du/B$. Integrate $1/u$ on $[e^{-1},e^{-1/2}]$; the two endpoints have zero limiting mass. The asserted first moment and the nonzero count follow, the latter by (1) and Cauchy–Schwarz.

## A denominator on the same algebraic jet

Let $m$ be a prime in $[K_0 L,2K_0L]$ for a sufficiently large fixed $K_0$, and use the unique $F_m=\mathbf Q(\zeta_m)$ preimage $f$ in the cyclotomic inverse calculation. Put $U=(\sigma/w)^{90}$. Define $\mathfrak d_L$ as the least integral common denominator ideal of all coefficients through $w^L$ in
$
                         f(z(w))/U(w)
$
retaining just the places over rational primes $q\equiv1\bmod m$. Explicitly its exponent at each retained prime is the maximum of zero and the negatives of the valuations of these coefficients, and elsewhere it is zero. Then
$
                \frac{\log N\mathfrak d_L}{[F_m:\mathbf Q]}
                              \gg_{C,\ell_1,\ell_2} L^2/\log(2L).     \tag{6}
$
This is an estimate for the common denominator, with repeated contributions at a single place counted only to their maximum. It is unchanged if the coefficients in the additive parameter $z$ are used. Indeed $q>m>L$; through degree $L$ the two systems of coefficients are related by an invertible integral triangular matrix with unit diagonal, since every needed Taylor factorial is prime to $q$. Integrality of all the changes also follows from the fixed polynomial differential system for $w,s,t,B_0,U$ in the cyclotomic inverse calculation. Thus their exact maximum denominator exponents agree at every retained prime.

Choose a fixed progression $n\equiv6\bmod B$ so that $6\mid B$ and $v_{\ell_1}(d_2(n))$ is constant on that progression. For example take $B=6\ell_1 o$, where $o$ is the order of $\beta_2$ in the residue group at a prime over $\ell_1$. If $o\nmid6$ this valuation is zero. Otherwise $\ell_1\nmid n$ and lifting powers gives the same fixed valuation at every such $n$. For these $n$ the reduced positive fractions $A_n/B_n=d_1(n)/d_2(n)$ are pairwise distinct: their $\ell_1$-adic valuations are $-n-v_{\ell_1}(d_2(n))$. Select all indices in $L/2<n\le L$ in this progression with $c_n\ne0$, of which there are $J_L\gg L/\log(2L)$.

The individual distinguished-prime denominator contributions of these coefficients have normalized size at least $c_1 L$ each, by (6) of the preceding cyclotomic calculation and $h_+(c_n)\ll n\log(n+2)$. To handle repeated primes we can restrict each individual lower bound to the divisor with exponents
$
    \max(0,v_{\mathfrak Q}(A_n+\kappa B_n)-v_q^+(c_n)),
       \qquad \mathfrak Q\mid A_n+\kappa B_n,\ q\ne m.
$
This lower divisor still has normalized logarithmic size at least $c_1L$. If a prime ideal occurs also at an index $j\ne n$, its common multiplicity before cancellation is at most $v_q(A_nB_j-A_jB_n)$, since $q\nmid B_n B_j$. For each pair and each $q$ there is at most one such prime ideal above $q$. The determinant is a nonzero rational integer with $\log|A_nB_j-A_jB_n|\le C_2 L$, by $d_i(n)\ell_i^n\le4\ell_i^n$. Therefore each pair costs at most $C_2L/(m-1)$ after normalization by the field degree. The sum of individual divisors, minus their pairwise common parts, is a lower bound for the maximum divisor prime by prime. The resulting lower bound for the left of (6) is
$
                  c_1 J_L L-\binom{J_L}{2}C_2L/(m-1).
$
Since $J_L\le L$, a fixed sufficiently large $K_0$ makes the second term at most half the first. This proves (6) in the original algebraic jet. The degree of the cyclotomic field grows here with $L$, and the estimate is for this specific scalar inverse; it provides no vanishing or nonvanishing statement for the original native derivative at the charged primes.
