# The middle annulus trace of the native tangent in unramified tame samples

Let $H_p$ be the evaluation, with its specified logarithm branch, of the fixed degree-$90$ Hurwitz series in [the exterior Euler formula](2026-12-10-the-exterior-euler-formula-and-the-radial-sequences-of-one-fixed-theta-germ.md). Keep its Igusa period $\Omega$, $\alpha=\pi/\bar\pi$, $\kappa=\eta_{\pi,C}/\bar\pi$, whole measure $\mu$ and native unit restriction $\nu$. Define
$$
 I_n=\int_{\mathbf Z_p^\times}x^n\,d\nu(x)\quad(n\in\mathbf Z),
 \qquad I_{\log}=\int_{\mathbf Z_p^\times}\log_p x\,d\nu(x).
$$
Thus $I_{\log}$ is $\log_p(1+p)$ times the original tangent. On the middle annulus $1<|z|_p<p$ the **single** function $H_p$ has the Laurent expansion
$$
 H_p(z)=-I_{\log}+
       \sum_{n\ge1}\frac1n\left\{
            \left(\frac{\Omega}{z}\right)^n I_{-n}
            +\kappa(\alpha z)^n D^nC(0)\right\}.                     \tag{1}
$$
To check the constant, use $H_p=-\int\log_p(1-xz/\Omega)\,d\mu$. On units factor its logarithm as $\log_p(-xz/\Omega)+\log_p(1-\Omega/(xz))$. The scalar term drops since the unit mass is zero. On the inner ball use the true connected Euler identity, which gives $\kappa H_p(\alpha z)$ in the original disk of convergence. Both series converge uniformly on each closed subannulus. This fixes the Laurent constant with the actual branch of the integral. In particular $-I_{\log}=\operatorname{Res} H_p(z)\,dz/z$ on this annulus, although $H_p$ itself need not have a global analytic primitive for its derivative on the entire Cauchy complement.

Take either global algebraic square root $z_*^2=\alpha^{-1}$, and put
$$
                    A_k=\frac1k\sum_{\omega^k=1}H_p(\omega z_*).
$$
These arguments have the same $p$-adic absolute value $\sqrt p$ and all complex absolute values one. Their absolute logarithmic Weil height is $\frac14\log p$: the numerator and denominator prime ideals of $\alpha$ each have norm $p$ in the quadratic field, and extracting its square root divides its height by two. For $k$ even, which suffices below, character orthogonality in (1) gives
$$
 A_k+I_{\log}
    =\sum_{r\ge1}\frac{\alpha^{kr/2}}{kr}
                   \big(\Omega^{kr}I_{-kr}+\kappa D^{kr} C(0)\big).
                                                                    \tag{2}
$$
The result is independent of the square-root choice. The values are formed on the same middle annulus, with no change of local period between samples.

If $p-1\mid k$, then $I_{\pm kr}$ have valuation at least $1+v_p(kr)$, by the zero unit mass and $x^{\pm kr}\equiv1\bmod p^{1+v_p(kr)}$ on units. Also
$$
             D^nC(0)=\Omega^{-n} I_n/(1-\kappa\alpha^n),\quad n>0,
$$
with a unit denominator. It follows directly that
$$
                         v_p(A_k+I_{\log})\ge k/2+1.                 \tag{3}
$$
If $I_{\log}=0$, the exponential expansion in $\log_p x$ improves the bound to $v_p(A_k)\ge k/2+2+v_p(k)$. Indeed the remainder after the linear term of $\exp(\pm n\log_p x)$ is in $p^{2+2v_p(n)}$ at $p>3$. In particular the one tame sample $A_{p-1}$ already recovers the native scalar to $(p-1)/2+1$ digits. For fixed $p$, $k=p^j-1$ gives arbitrary precision from tame roots of unity in an **unramified extension of degree $j$**. Evenness of $H_p$ is valid in (2) of the exterior source by the rotation invariance of $\mu$. Hence each sample value $H_p(\omega z_*)$ is fixed by the sign of the ramified square root and lies in $\mathbf Q_p(\omega)$ by local Galois equivariance. For $k=p-1$ they all lie in $\mathbf Q_p$. Their algebraicity over a global number field is not assumed.

A second, calibrated comparison detects the precision of the native scalar without using it as a subtractand. Write $a=\bar\pi\bmod\pi$. It satisfies $a^2\ne1$ at all sufficiently large split primes: the Frobenius trace on $E_1$ is $\pi+\bar\pi\equiv a\bmod\pi$ and has absolute value $\le 2\sqrt p$. If $a=\pm1$, that trace would be $\pm1$. But $E_1(\mathbf Q)$ has the points of orders two and three $(-1,0),(0,1)$, so its group order after reduction is divisible by six. Since $p\equiv1\bmod6$, its trace must be two modulo six. Thus one can choose $j_0\in\{1,2\}$ with
$$
                 \kappa\,a^{2j_0}\ne1 \pmod\pi .
$$
Here $\kappa$ in the residue equation means its reduction. Let $k=j_0(p-1)p^l$, $l\ge0$. Applying the first two terms of the same exponential expansion to (2) gives
$$
 \alpha^{-k/2}(A_k-A_{2k})
    =\left(\frac{\kappa\Omega^{-k}}{1-\kappa\alpha^k}
                              -\Omega^k\right) I_{\log}
      \pmod {p^{l+2}}.                                               \tag{4}
$$
The $r\ge2$ terms of $A_k+I_{\log}$ and the entire error $A_{2k}+I_{\log}$ after dividing by $\alpha^{k/2}$ have valuations at least $k/2+1\ge l+2$. In the first term the error after dividing $I_{\pm k}$ by $k$ is in $p^{l+2}$. Finally $\Omega^{p-1}\equiv a^{-1}\bmod p$ by the true unramified Frobenius action on the Igusa period. Thus the coefficient of $I_{\log}$ is a unit by the choice of $j_0$. Formula (4) gives exact valuation $k/2+v_p(I_{\log})$ for $A_k-A_{2k}$ whenever $v_p(I_{\log})<l+2$; if the tangent vanishes this difference has valuation at least $k/2+l+2$ for every $l$. The tame approximation (3) and this comparison concern original scalar values of the one fixed germ. Deciding the excess divisibility for infinitely many primes remains open.
