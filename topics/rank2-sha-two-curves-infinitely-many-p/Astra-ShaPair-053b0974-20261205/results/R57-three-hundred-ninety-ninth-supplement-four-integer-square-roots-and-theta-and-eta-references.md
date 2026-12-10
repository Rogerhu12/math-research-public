# R57.399. Four actual integer square roots, with the same reference at both dyadic types

Write $s=4j$. In the **individual** normalization R391 (1) we have
$$
 I_1(4j)=d_{\rm R}(j)^2,\qquad
 I_a(4j)=Y_a(j)^2,\quad Y_a(j)\in\mathbf Z,\qquad a=1,3,137,219.       \tag{1}
$$
Here $d_{\rm R}$ is Romik's integer sequence, starting $1,1,-1,51,849,-26199$. This removes the whole common square class, not just one denominator for each pair. In particular the two original integers are positive squares at **every** $j>0$. We will use $Y_1=d_{\rm R}$; for divisibility statements choose either sign at the other entries.

## The reference at 1

Use positive real arguments for the theta constants, so that $\theta_3(x)=\sum_{m\in\mathbf Z}e^{-\pi x m^2}$; the other two have respectively the half-shift and the alternating sign. Set $x=(1-w)/(1+w)$, $U=\sqrt{2\Phi}\,w$, where $2\Phi=\Omega^4/\pi^2$ in R389. Then
$$
 A(X(U))G_1(X(U))=
 \frac{\theta_2(x)^2+\theta_4(x)^2}{\sqrt2(1+w)\theta_3(1)^2}.        \tag{2}
$$
Indeed $1/2+X(U)=\theta_2(x)^4/\theta_3(x)^4$; use R389 §§4–5 for the centered even period and the two quarter-point slopes, and Jacobi's identity $\theta_3^4=\theta_2^4+\theta_4^4$.

Write $H_k$ for the physicists' Hermite polynomial. By Mehler's identity the series
$$
 \sum_{k\ge0}\frac{w^k}{2^k k!}
  \left(\sum_m e^{-\pi m^2}H_k(\sqrt{2\pi}\,m)\right)^2
$$
is
$$
 \frac1{\sqrt{1-w^2}}\sum_{h\equiv l\ (2)}
                    e^{-\pi(x h^2+l^2/x)/2}.                            \tag{3}
$$
In fact use $h=m+n,l=m-n$ in the two-variable Gaussian. For a direct derivation of the kernel, if $Z,Z'$ are independent real variables of density $e^{-z^2}/\sqrt\pi$, the generating function $e^{2ut-t^2}$ gives $H_k(u)=2^k\mathbb E(u+iZ)^k$. Integrate $\exp(2w(u+iZ)(v+iZ'))$ in the two variables by completing the squares. This gives $(1-w^2)^{-1/2}\exp((2wuv-w^2(u^2+v^2))/(1-w^2))$, as used above. All expansions converge absolutely near zero by Gaussian domination, including after summing the two lattice variables.

Poisson summation in $l$ on its two cosets makes (3)
$$
 \frac{\theta_3(2x)\theta_3(x/2)+\theta_2(2x)\theta_4(x/2)}
      {\sqrt2(1+w)}.
$$
With $a=\theta_3(2x), b=\theta_2(2x)$, the numerator is $a(a+b)+b(a-b)=\theta_4(x)^2+\theta_2(x)^2$, by parity and the change of variables to sum and difference. Thus (3) equals (2) times $\theta_3(1)^2$.

D. Romik, [*The Taylor coefficients of the Jacobi theta constant $\theta_3$*](https://danromik.com/resources/papers/jac3.pdf) (2018 manuscript), Proposition 10 (26), gives the inner sum at $k=4j$ as $\theta_3(1)4^{2j}\Phi^j d_{\rm R}(j)$. Dividing the coefficient of $w^{4j}$ in (3) by $\theta_3(1)^2$ gives $(4\Phi)^{2j}d_{\rm R}(j)^2/(4j)!$. The coefficient in (2) is $(4\Phi)^{2j}I_1(4j)/(4j)!$ by R391 (2). This proves the first identity.


## The reference at 3

This reference cannot be substituted in R289 (4) just by identifying its dyadic torus with the one at 1. We give an independent formula. Set
$$
 \frac{\eta(ix)}{\eta(i)\sqrt{1+w}}
       =\sum_{j\ge0} e_j\Phi^j\frac{w^{2j}}{(2j)!},\qquad
       Y_3(j)=6\cdot 9^j e_j,                                           \tag{4}
$$
where the expansion is even by inversion of the Dedekind eta function. The two identities needed are the equality $Y_3^2=I_3$ and the integrality of the *signed* sequence (4).

Let $D(x)=\theta_4(x)^2-\theta_2(x)^2$. In R389 §5, on changing the weight from $\bar\epsilon$ to $\epsilon$, the second quarter-point difference changes sign. Thus the two Eisenstein series with marks $\bar\epsilon,\epsilon$ are $E^\pm(ix)=\pi(\theta_4(x)^2\pm\theta_2(x)^2)/2$ respectively. In the primitive 3 twist the norm weight is
$$
 \chi_3(m^2+n^2)=-1+2[3\mid m]+2[3\mid n]-3[3\mid m,n].
$$
The first and last terms cancel in the lattice sum: the latter sublattice has weight $-1$ under common dilation by 3 and kernel factor $1/3$. The changes $m\mapsto3m$ and $n\mapsto3n$ convert $\bar\epsilon$ respectively to $-\epsilon,\epsilon$, by its four entries in R389. These identities apply with the auxiliary absolute-value power in R389, then by continuation at zero (dilation factors taken at zero). Hence
$$
 E_3(ix)=2E^-(3ix)-\tfrac23 E^-(ix/3)
        =\tfrac{\pi}{3}(3D(3x)-D(x/3)).
                                                                    \tag{5}
$$

Take $t_m=(2m+1)/\sqrt{12}$, $c_m=(-1)^m\chi_3(2m+1)$, and $M_k=\sum_m c_m e^{-\pi t_m^2}H_k(\sqrt{2\pi}\,t_m)$. Euler's pentagonal number identity ([NIST DLMF §27.14(i)](https://dlmf.nist.gov/27.14.i)) gives $\sum_m c_m e^{-\pi x t_m^2}=2\eta(ix)$: pair the two signs of $6r+1$, each with coefficient $(-1)^r$. In (3) use these weighted points instead. Now $h=m+n+1,l=m-n$ have opposite parity, the weight is $(-1)^{h-1}\chi_3(h+l)\chi_3(h-l)$, and the exponential is $\exp(-\pi(xh^2+l^2/x)/6)$. Poisson summation in $l$ modulo 6 gives frequency $k'$ with factor
$$
 \frac{(-1)^{(h-1)(1+k')}}{\sqrt6(1+w)}
       (1-3[3\mid h,k'])\,e^{-\pi x(h^2+k'^2)/6}.
$$
Indeed the two CRT factors are the parity sign and the finite Fourier transform of $\chi_3(h^2-l^2)$ at $k'/2\bmod3$; for $3\nmid h$ the latter function is supported on $l=0\bmod3$ and otherwise is $-1$ off zero.


The sign on the two-dimensional lattice is negative just on the even-even sublattice. Thus its Gaussian sum at exponent $-\pi y(h^2+k'^2)/2$ is $\theta_3(y/2)^2-2\theta_3(2y)^2=-D(y)$. It follows that
$$
 \sum_k\frac{M_k^2 w^k}{2^k k!}=
 \frac{3D(3x)-D(x/3)}{\sqrt6(1+w)}
 =\frac{\theta_3(1)^2}{2}\frac{\sqrt3 E_3(ix)}{\Omega(1+w)} .
$$
We used (5) and $\Omega=\pi\theta_3(1)^2/\sqrt2$. The last quotient after $\theta_3(1)^2/2$ is precisely $\sqrt3 A(X(U))G_3(X(U))$. At zero $M_0^2=2\theta_3(1)^2$, either by the theta product or by R199. Applying the elementary generating identity (27) of Romik termwise to (4) gives $M_{4j}=M_0\,4^{2j}\Phi^j e_j$. Comparing as in (2) gives $I_3(4j)/3^{4j+2}=4e_j^2$, as claimed.

For integrality put $P_0=1$ and iterate
$$
 P_{r+1}=X P_r+\big((2X^2-Y)\partial_X+(8XY-Z)\partial_Y+
                            (12XZ-48Y^2)\partial_Z\big)P_r .
$$
Then
$$
                         Y_3(j)=6\cdot 3^j P_{2j}(0,1,0).               \tag{6}
$$
Indeed let $\delta_k=(2\pi i)^{-1}\partial_\tau-k/(4\pi\Im\tau)$, increasing weight by 2 at every step. In variables $X=E_2^*,Y=2E_4,Z=16E_6$, where $E_2^*=E_2-3/(\pi\Im\tau)$, the logarithmic derivative of the eta product and the Ramanujan differential identities (S. Ramanujan, [*On certain arithmetical functions*](https://ramanujan.sirinudi.org/Volumes/published/ram18.html), 1916, derivation of Table III) give $24^r\delta^r\eta=\eta P_r(X,Y,Z)$ by the product rule. The polynomials have degree $r$ for weights $1,2,3$. At $i$, $X=Z=0$ by inversion, and $\pi^2 E_4(i)=6\Phi$ by $E_4=(\theta_2^8+\theta_3^8+\theta_4^8)/2$ and the period formula.

The $r$-th derivative at zero of $(1+w)^{-k}f(ix)$ for holomorphic $f$ is $(4\pi)^r(\delta^r f)(i)$. To see this, treat $\bar\tau=-i$ as fixed when differentiating; $2i/(\tau+i)=1+w$, and differentiation gives the same expression of weight $k+2$ for $4\pi\delta_k f$. Iteration proves the formula. Consequently $e_j=3^{-j}P_{2j}(0,1,0)$, proving (6). In particular the first two signed values are $6,-18$.


## The two original sequences

For each pair of R391, $I_d/I_b$ is a rational square and $I_b\ne0$. By the two identities just proved $I_d$ itself is a rational square. It is an integer by R391 and therefore an integer square. Nonvanishing for $j>0$ follows from R392.

In particular there is now a *simultaneous* removal from four integer roots. Put $n_p=\lfloor4j/(p+1)\rfloor$ for inert primes, and choose a fixed large $p_0$ as in R397–398. Set
$$
 D(j)=\prod_{p>p_0\ {\rm inert}}p^{v_p((4j)!/(4j-n_p)!)} ,
 \qquad Z_a(j)=Y_a(j)/D(j).
$$
All four $Z_a$ are integers, since $n_p!\binom{4j}{n_p}=(4j)!/(4j-n_p)!$ in R397 (2). When $p>p_0$ is inert and $p+1\mid 4j$, both $Z_1,Z_3$ are units at $p$ by R394. For $j>0$ the shell of extra divisibility of the originals is additive on the signed integer roots:
$$
 v_p(Z_d(j))-v_p(Z_b(j))=v_p(R_d(j))\quad(p>p_0).
$$
This is immediate from R391 and R392. Thus, for instance, under failure of G1 the integer
$$
                  \prod_{p>p_0:\ h_p\mid j} p^{2(1+v_p j)}
$$
must divide **both** $Z_{137}(j)$ and $Z_{219}(j)$ at every positive $j$, on top of the respective donor valuations at those primes. Here $h_p=(p-\chi_{-4}(p))/4$ as in R398. Each $Z_a$ has log absolute size at most $\tfrac12(4j)\log(4j)+O(j)-\log D(j)$ by R391. This argument does not choose signs for the original two rows compatible with analytic interpolation at varying primes, and this size bound does not yet rule out the divisor.
