# R1544 — 原曲线解析秩二及原 Fourier 核的二阶径向周期

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md)。以下保留全部证明正文。

# The complex analytic rank of the curve with coefficient 225 and the second radial period of its native Fourier kernel

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $N_E=24300$, and $c_0=2\pi/\sqrt{N_E}=\pi/(45\sqrt3)$. Put
$$
            \Lambda_E(s)=c_0^{-s}\Gamma(s)L(E,s).
$$
Then $E$ has complex analytic rank **exactly two**. For the original differential and newform normalization the following interval is rigorous:
$$
       352385849/10^6\ \le\ \Lambda_E''(1)\
                     \le\ 353008874/10^6,\qquad
               L''(E,1)=c_0\Lambda_E''(1)>0.                        \tag{1}
$$
We give a short proof of positivity independent of the interval computation. We also identify exactly which complex radial period of the original Fourier kernel is nonzero on every primitive split division layer.

## An elementary upper bound on the order of vanishing

The Hecke conductor is $(90)$, so automorphic induction from $K$ gives the stated rational conductor. The sign is plus: the isogenous cube-sum curve has index $30$ and the Birch–Stephens sign for this index is plus. The two independent rational points $(-6,3),(6,21)$ imply $L(E,1)=0$ by the analytic-rank-zero theorem. Both the conductor and this argument with its local signs are recorded in [the same-conductor comparison, §§K1–K2](R1081-e225-same-field-cubic-companion-and-full-correlation.md). By symmetry $\Lambda_E'(1)=0$. These facts give a lower bound of two for the analytic rank without identifying the order with the Mordell–Weil rank.

Write $f=\sum a_nq^n$ for the normalized weight-two newform. The completed Mellin transform is the integral of $f(iy/\sqrt{N_E})y^s\,dy/y$. Splitting at $y=1$ and using its plus functional equation gives
$$
  \Lambda_E''(1)=2\sum_{n\ge1}a_n K_n,\qquad
               K_n=\int_1^\infty e^{-c_0ny}(\log y)^2\,dy .         \tag{2}
$$
The Fourier coefficients are real and $a_1=1$. There are only additive factors at $2,3,5$; at every remaining inert prime the odd exponents have coefficient zero. Hence possible indices are $1$ modulo $6$, coprime to $30$. The Hasse bound and the local reciprocal quadratic polynomials give $|a_n|\le d(n)\sqrt n\le2n$, where at a good prime $r$ we also have $|a_r|\le2\sqrt r$.

Here $1/25<c_0<1/24$. The intervals $[8,16]$ and $[16,\infty)$ give
$$
     K_1>8e^{-2/3}\log^2 8+24e^{-2/3}\log^2 16>304/3.
$$
For the second inequality, $\log2>2/3$ follows from the positive power series for $2\operatorname{atanh}(1/3)$, hence $e^{-2/3}>1/2$. On the other hand, $\log^2y\le4y/e^2<9y/16$ for $y\ge1$. Thus
$$
          K_n<\frac9{16}e^{-n/25}\left(25/n+625/n^2\right).
$$
Below $49$ the only possible $n>1$ are $7,13,19,31,37,43$. Upper bounds for $e^{-n/25}$ at those six primes are respectively $76/100,60/100,48/100,31/100,25/100,20/100$. These follow by using $1+x+x^2/2+x^3/6\le e^x$ at $x=n/25$. Multiplying by $2\sqrt n$ in the last display gives elementary upper bounds $38,14,8,3,2,2$, totaling $67$. For the remainder sum over the entire progression $49+6j$ and use $|a_n|\le2n$. The absolute contribution is less than
$$
  \frac98(25+625/49)\frac{e^{-49/25}}{1-e^{-6/25}}<31 .
$$
The needed bounds $e^{-49/25}<1/7$ and $1-e^{-6/25}>1/5$ follow from the positive exponential series through degrees six and two. This proves $\Lambda_E''(1)>2(304/3-98)>0$. In fact only the fixed conductor, even sign, support and Hasse inequalities were used for this strict second-derivative bound. The central zero is separately supplied for the specified curve.

## An integer interval for the original coefficient

[The certificate script](../scripts/certify_e225_central_second_derivative.py) was committed at 009e89a15e2657c44c4a0cc9b8a1abd9d9cc2260 (blob cfdae8f3574f8d1c77177afe374a4bf8e0716b93). It computes $a_n$ for $n\le2048$ from the equation displayed above. At a good prime it counts the Legendre symbols of $x^3+225$ with the actual set of nonzero squares. At a bad prime the coefficients at all positive powers vanish. At the good powers it uses the quadratic Euler recursion, then coprime multiplicativity. The SHA-256 of the compact JSON array $[a_1,\ldots,a_{2048}]$ is cc936964434dab39e0ec5135dfb3a86ef676792b4f678c829803a3fc58ea7644.

All operations giving the interval are integer operations or rational fractions. Set $H=512$, $D=2^{128}$, $Y=1040$. The program bounds $e^{-c_0/H}$ at fixed-point scale $D$. The initial bounds on $\pi$ follow from Machin's identity with the alternating arctangent series through terms of degrees $11$ and $13$. The square root is bounded by squaring $173205/100000$ and $173206/100000$. Using these bounds on $c_0$, the fifth and sixth alternating Taylor sums at the respective endpoints enclose the exponential. All subsequent multiplications of endpoints round outward. A sign-separated interval for the positive and negative coefficient sums of the newform at $y=i/H$ then encloses it on each full panel: each positive term decreases with $y$, as does the absolute value of each negative term.

At that endpoint take only $k=\lfloor2048H/i\rfloor$ coefficients. With $q=e^{-c_0y}$ one has $q<26/27$ and $q^{k+1}<2^{-78}$ since $(k+1)y>2048$. The missing absolute tail is bounded by
$$
                 2q^{k+1}\left((k+1)/(1-q)+q/(1-q)^2\right)
                            <120000\,2^{-78}.
$$
This tail is included separately in the two upper sums. The lower and upper logarithm bounds start at zero at $i=H$ and are advanced using $1/(i+1)\le\log((i+1)/i)\le1/i$. Squaring, multiplying by the newform interval with its sign retained, and summing the lower and upper rectangles yields the enclosure through $Y$. For $y\ge Y$, $|\sum a_nq^n|\le2q/(1-q)^2\le8e^{-y/26}$ and $\log^2 y\le y^2$. The absolute tail in (2) is therefore bounded by
$$
        16(26Y^2+2\cdot26^2Y+2\cdot26^3)\,2^{-\lfloor Y/26\rfloor}.
$$
The last division rounds both endpoints outward to denominator $10^6$.

The [workflow](../../../.github/workflows/rank2-e225-central-second-derivative.yml) was run at 26a9e41f1d6f0346d06c1e145a4610ed78ca7ef7 (workflow blob 024c72b244a782a1dcd1e0696d4844c594ee7efa). The pinned checkout verified script SHA-256 2e3abd5de86cd4ddb79221dafb5cc5f4582273244c9d802723cc698786c75d3d. [Actions run 48329287287, job 148392951733](https://github.com/Rogerhu12/math-research-public/actions/runs/48329287287/job/148392951733) returned the two integers in (1), with certificate JSON SHA-256 bf05302e06d34dde745016cc6ab4d767873a40dfc1352a496e85d5ae33f7bc5e. The conversion to the uncompleted derivative uses the two lower zeros before differentiating the gamma and conductor scales.

## The second radial period of the genuine transposed kernel

Keep the actual CM differential lattice $\Lambda=\Omega\mathcal O_K$, $A_\Lambda=\mathrm{area}(\Lambda)/\pi$, $M_0=90$, and the primitive character $\chi=\eta^{-1}$, extended by zero off the units at $M_0$. Thus $\bar\psi((x))=\chi(x)\bar x$, with arithmetic Frobenius convention. Let $H^{\rm hol}$ be the holomorphic representative at the origin of the genuine first factor on the opposite ordinary side of the [native fivefold Fourier comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (4) and (6). Write $\epsilon_0\in\{1,-1\}$ for its signed old Fourier constant. Its complete plane of residues is
$$
         \operatorname{res}_{z=s} H^{\rm hol}
              =\epsilon_0 M_0\bar s\,r_s/A_\Lambda,\qquad
         s=\Omega x/M_0,\qquad r_s=-\chi(x)/6 .
$$
This formula uses the primitive old character, not the fourth power of the character in the [low-height comparison](../notes/2026-12-09-a-strict-gap-in-the-absolute-heights-of-at-most-five-native-coefficients-at-an-ordinary-prime.md). Since each principal ideal prime to $90$ occurs with all six generators, for $\Re w>3/2$ the absolutely convergent sum is
$$
   \mathcal M(w)=\sum_{s\ne0}\operatorname{res}_{z=s}H^{\rm hol}\,|s|^{-2w}
       =-\frac{\epsilon_0\bar\Omega}{A_\Lambda}
                |\Omega/M_0|^{-2w}L(\bar\psi,w).                     \tag{3}
$$
The Hecke $L$-function equals $L(E,w)$: conjugation permutes the ideals and conjugates $\psi$. Equation (3) continues the sum to the central point. Its value and first derivative vanish, while
$$
       \mathcal M''(1)=-\frac{\epsilon_0\bar\Omega}{A_\Lambda}
                  |\Omega/M_0|^{-2}L''(E,1)\ne0 .                    \tag{4}
$$
The interpretation with a squared logarithm is by differentiated analytic continuation; termwise absolute convergence at $w=1$ is not required.

There is a division-layer version on the original marked elliptic curve. For $z$ away from the old poles put
$$
 \mathcal Z(w,z)=\sum_{x\in\mathcal O_K}
         \chi(x)\frac{\overline{x+M_0z/\Omega}}{|x+M_0z/\Omega|^{2w}} .
$$
A zero-character term is omitted. This is elliptic in $z$ and $\mathcal Z(w,0)=6L(E,w)$. It continues at $w=1$ by the usual theta integral: prefactor $\Gamma(w)$ replaces the denominator by the integral of $t^{w-1}\exp(-t|x+M_0z/\Omega|^2)$. On each lattice coset the Gaussian with a linear conjugate factor has zero Fourier mode zero, because the integral of $\bar u e^{-t|u|^2}$ on the plane vanishes. Hence Poisson summation at $t=0$ and exponential decay at infinity give continuation and parameter differentiation at $1$. The value at $1$ is precisely $(6\Omega/M_0)G(z)$ from the completed weight-one Eisenstein–Kronecker relation $Z(z)=\zeta(z)-\bar z/A_\Lambda$ after grouping by the 90-level residue classes. This is the same initial marked $G$ as in the Fourier coefficients. See [Bannai–Furusho–Kobayashi, §2](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).

For any $\lambda\in\mathcal O_K$ prime to $90$, CRT in the absolutely convergent range and then continuation yield
$$
     \sum_{P\in E[\lambda]}\mathcal Z(w,z+P)
           =\chi(\lambda)^{-1}\frac{|\lambda|^{2w}}{\bar\lambda}
                                  \mathcal Z(w,\lambda z).           \tag{5}
$$
Take representatives $P=\Omega k/\lambda$. The numerator after clearing the denominator is indexed by $\lambda x+M_0k$. These indices cover $\mathcal O_K$ exactly once, and their old character is $\chi(\lambda)\chi(x)$. At $z=0$ the two vanishing lower derivatives of $\mathcal Z$ eliminate both differentiated scale terms. For a good split $\pi$ prime to $90$, write $\alpha=\chi(\pi)^{-1}\pi$. Subtracting successive layers in (5) gives the exact nonzero primitive trace
$$
   \sum_{P\in E[\pi^m]\setminus E[\pi^{m-1}]}
                  \partial_w^2\mathcal Z(1,P)
         =6\alpha^{m-1}(\alpha-1)L''(E,1),\qquad m\ge1 .             \tag{6}
$$
Its complex magnitude grows as a fixed nonzero constant times $|\pi|^{m-1}$ for each fixed prime. This retains a rank-two-specific period of the original old marking on every layer. The derivative in (6) varies the complex radial exponent. The previous projective height uses algebraic Fourier coefficients of the undeformed kernel. A comparison transferring (6) to a lower bound for that absolute height, or to a nonintegral marked coefficient, is still needed to obtain a result for infinitely many study primes.
