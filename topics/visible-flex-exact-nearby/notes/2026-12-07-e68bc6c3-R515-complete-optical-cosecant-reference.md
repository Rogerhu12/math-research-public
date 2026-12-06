# A complete two-turn comparison in the locked optical cylinder

The input for this comparison is the self-adjoint scalar row of R501 at its zero KW-multiplier anchor. Take the real locked constant of R513, and use compatible smooth labels on both null families on the main negative band. In these labels each material turning circle is a level of the optical time. Denote the time by $s\in[0,S]$ and the periodic angle by $x$, with material angular frequencies $n=3j$. The eigenvalue parameter in the reference ODE is $\mu=|n|S/\pi$. For the two-leg lift in R515 this is $|j\alpha|$. All the high-tail estimates below measure $N$ in physical frequency units $|n|$.

## Reference at both ends

Set $z=\sqrt{-k}$, $h=z/(wW)$, and let $J=|\partial(s,x)/\partial(\tau,\theta)|$. The indicatrix for $-\widetilde A/h$ is the flat wave indicatrix in null coordinates. In divergence form the full transformed scalar equation for $Y=\sqrt h\,y$ has potential
$$
\mathscr V=-\frac{(\partial_s^2-\partial_x^2)\sqrt h}{\sqrt h}
  +\frac{w^2 V}{Jh},\qquad V=\frac{2K}{W^{3/2}}+\frac{3F}{W^{5/2}} .
$$
Here $C=B_{\theta\theta}<0$ fixes the sign of the chronology as in R508. At an endpoint take $t$ to be the inward material-time distance. The two foot ODEs have a common smooth center speed and opposite speeds $\sqrt{t}$ times a regular coefficient. Their half-difference is $t^{3/2}$ times a positive function with a first-order expansion in $t$, and their half-sum has a first-order expansion in $t$ with a nonvanishing angular derivative. These statements also follow by setting $t=\sigma^2$ and interchanging the legs under $\sigma\mapsto-\sigma$. Inverting the half-sum gives
$$
\sqrt h=s_e^{1/6}\big(A(x)+B(x)s_e^{2/3}+O(s_e^{4/3})\big),\qquad
s_e=s\ \text{or}\ S-s,\quad A>0 .
$$
For the differentiated expansion one may use smooth jets in the endpoint material neighborhood, with the corresponding angular derivatives bounded. The physical trial has such one-sided expansions at its two simple roots, which lie in regular open scalar and metric pieces. Since both $a=1/6$ and $b=5/6$ satisfy $a(a-1)=b(b-1)=-5/36$, the terms in $s_e^{-4/3}$ cancel identically in $\mathscr V$. Also $Jh$ is of order $t$, so the physical zeroth-order term is $O(s_e^{-2/3})$. It follows that
$$
U=\mathscr V-\frac5{36}\left(\frac{\pi}{S}\right)^2\csc^2\left(\frac{\pi s}{S}\right)
  \in L^1((0,S);L^\infty_x).
$$
The comparison uses one equation over the entire negative region. No interior boundary condition enters its propagator.

## The exact connection

With $X=\pi s/S$ write the equation $f''+(\mu^2+\tfrac5{36}\csc^2 X)f=0$. The solution normalized by $f_a/X^a\to1$ at the south end with pure exponent $a$ is
$$
f_a=(\sin X)^a\,{}_2F_1(a-\mu,a+\mu;a+\tfrac12;\sin^2(X/2)).
$$
The solution $f_b$ is obtained by replacing $a$ with $b$. Substitution supplies the ODE and normalization. The Gauss connection at $1-\sin^2(X/2)$ gives the coefficient of $f_a(\pi-X)$ equal to $\cos(\pi\mu)/\cos(\pi a)$ and the coefficient of $f_b(\pi-X)$ equal to
$$
2^{2a-1}\frac{\Gamma(a+1/2)\Gamma(a-1/2)}
                   {\Gamma(a+\mu)\Gamma(a-\mu)} .
$$
The coefficients extend through their isolated inverse-gamma zeros. Put
$$
r_* = r_c\,\frac{\Gamma(\mu+5/6)}{\Gamma(\mu+1/6)},\qquad
r_c=3\,2^{-2/3}\Gamma(2/3)/\Gamma(1/3).
$$
In the coefficient basis $(f_a,r_* f_b)$, with inward endpoint coordinates at each end, the map for one crossing is
$$
M=\frac2{\sqrt3}
 \begin{pmatrix}
 \cos\pi\mu&\sin(\pi/6+\pi\mu)\\
 -\sin(\pi/6-\pi\mu)&-\cos\pi\mu
 \end{pmatrix}.
$$
It satisfies $M^2=I$, $\det M=-1$ and $\|M\|_2\le\sqrt3$. The north second-minus-first component for south data $(1,1)$ is $-2\sqrt3\cos\pi\mu$. This fixes the half-turn phase convention without a matching face in the middle. The working functions and connection follow from the Gauss second summation and connection formulas. [NIST DLMF §15.4](https://dlmf.nist.gov/15.4) and [§15.8](https://dlmf.nist.gov/15.8).

Writing $G_\mu=r_*/r_c$, the digamma integral gives
$$
\frac{d}{d\mu}\log(G_\mu/\mu^{2/3})
 =\int_0^\infty e^{-\mu t}
    \left(\frac{\sinh(t/3)}{\sinh(t/2)}-\frac23\right)dt .
$$
The product for $\sinh$ and $1-\prod(1-x_i)\le\sum x_i$ bound the negative bracket in absolute value by $5t^2/324$. Integration to infinity, with the gamma ratio asymptotic there, gives $0\le\log(G_\mu/\mu^{2/3})\le 5/(324\mu^2)$.

## Global Green bound, including every projected repetition

Let $a$ now stand for either exponent in the next midpoint formulas, $u=(\mu-a)/2$, $v=(\mu+a)/2$ and $C_0=\Gamma(a+1/2)/\sqrt\pi$. Gauss summation gives
$$
 f_a(\pi/2)=C_0\cos(\pi u)\frac{\Gamma(u+1/2)}{\Gamma(v+1/2)},\qquad
 f'_a(\pi/2)=-2C_0\sin(\pi u)\frac{\Gamma(1+u)}{\Gamma(v)} .
$$
For $q=\mu^2+5/(36\sin^2 X)$ the Sonin expression $f^2+(f')^2/q$ has derivative $-(f')^2q'/q^2$ and maximum at $\pi/2$. Gamma log-convexity in the form $x^{1-d}\le\Gamma(x+1)/\Gamma(x+d)\le (x+d)^{1-d}$ for $0<d<1$ bounds the first midpoint ratio by $(u+a+1/2)^{1-a}/(u+1/2)$ and the second by $(u+a)^{1-a}$. Taking instead the sharper first-ratio bound $x^{-a}(1+a/x)^{1-a}$ with $x=u+1/2\ge\mu/2$ shows that, for $\mu\ge2$, both terms in the Sonin norm have the common coefficient bound
$$
 \sup_X |f_a(X)|\le C_a(1+2/\mu)\mu^{-a},\qquad C_a=2^a\Gamma(a+1/2)/\sqrt\pi.
$$
In fact $\cos^2\pi u+\sin^2\pi u=1$ so no factor $\sqrt2$ is required. For $a=1/6,b=5/6$, $C_a/C_b=r_c$ and $C_aC_b=4/(3\sqrt3)$.

Use the row of solutions $E_n=(\mu^a f_a,\mu^a r_* f_b)/\sqrt{\Omega_n}$ with $a=1/6$ and
$$
 \Omega_n=(\pi/S)(2/3)\mu^{2a}r_* .
$$
Its Wronskian in physical $s$ is one. Uniformly in $s$,
$$
 |n|\,|E_n(s)|_2^2\le B(\mu)=
 \frac4{\sqrt3}\cosh(5/(324\mu^2))(1+2/\mu)^2 .
$$
Cauchy–Schwarz for $E_n(s)J_2 E_n(t)^T$ gives this same coefficient divided by $|n|$ for the retarded Green kernel. Here $J_2$ is the standard symplectic matrix, with an immaterial overall sign for the bounds. The bound is $<2.312/|n|$ for the R513 lift at $j\ge8192$.

For material frequencies $|n|\ge N$ let $P$ be their orthogonal projection, $D=|D_x|$ and $B_*=B(NS/\pi)$. In the canonical coefficient variables each interaction with the true multiplication $U(s,\cdot)$ is $J_2 E(s)^*M_{U(s)}E(s)$ up to the same sign. Both exterior $D^{1/2}$ factors cost at most $\sqrt{B_*}$ on each adjacent solution row. Each intervening solution-row pair costs $B_*/N$. For the ordered sum $\mathcal R_{\ge2}^{P}$ with a projection $P$ at **every** intervening frequency, its coefficient-space norm therefore satisfies
$$
 \|D^{1/2}\mathcal R_{\ge2}^{P}D^{1/2}\|
 \le \sum_{k\ge2}B_*^k N^{1-k}L^k/k!
 \le \frac{B_*^2 L^2}{2N}\exp(B_*L/N),\qquad
 L=\int_0^S\|U(s,\cdot)\|_\infty ds .
$$
An endpoint change from south to north reference coefficients costs at most $\sqrt3$. This estimate includes all projected orders above one, without a radial derivative of the physical perturbing potential. The complete first interaction, excursions through complementary frequencies, the quantitative value of $L$, and the two full polar trace maps enter the actual matching calculation separately. R515 supplies a signed mean and a model chord. Those two quantities alone do not bound these additional operators.

For the present nonlinear problem the high self-adjoint anchor uses the same physical constant and southern metric as R513 and zero KW multiplier. R514 prices the weak low block at the actual small multiplier. A genuine high-frequency transfer between those multipliers requires the first-order transport induced by the multiplier, or a simultaneous bordered construction based at zero. A small bound in the weak low norm does not furnish that transfer for a one-derivative-loss inverse.
