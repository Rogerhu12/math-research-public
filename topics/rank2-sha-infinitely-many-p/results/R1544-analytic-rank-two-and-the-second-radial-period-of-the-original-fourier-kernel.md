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


## 补证：原五 Fourier 因子的径向双极及 unit 坐标的精确双零

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-exact-double-pole-of-the-five-native-fourier-factors-and-the-double-zero-on-their-unit-coordinates.md)。以下保留全部证明正文。

# The exact double pole of the five native Fourier factors and the double zero on their unit coordinates

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $M=90$, $\Lambda=\Omega\mathcal O_K$ and $A_\Lambda=\mathrm{area}(\Lambda)/\pi$. Use $\chi=\eta^{-1}$, the inverse finite part of the primitive CM character of this curve, extended by zero on the nonunits modulo $90$. Thus $\bar\psi((x))=\chi(x)\bar x$ and $\chi(v)=v$ for $v\in\mu_6$. In particular the value of $\bar\psi$ is independent of the generator. We use the two genuinely transposed functions $H,L$ of [the opposite ordinary comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), equations (4) and (5). The original finite coefficient has one $H$ factor and four $L$ factors. All coefficients and normalizations below retain these multiplicities.

Write $\mathbf 1^{(3)}(\mathfrak a)=1$ on integral ideals prime to $(3)$ and zero otherwise. Extend $\bar\psi$ by zero at ideals meeting $(90)$. Define on the nonzero integral ideals of $K$ the fixed Dirichlet convolution
$$
             b=\bar\psi*\mathbf1^{(3)}*\mathbf1^{(3)}
                        *\mathbf1^{(3)}*\mathbf1^{(3)}.              \tag{1}
$$
For $d\ge5$, $d\equiv5\bmod6$, let $h_d,l_d$ be the coefficients of $z^d$ in the holomorphic representatives at the origin of the two completed functions. For an integral or fractional ideal $\mathfrak a=(a)$ put $\vartheta_d(\mathfrak a)=a^{-(d+1)}$. The unit ambiguity is killed by $6\mid d+1$. Then
$$
 h_d l_d^4=\frac{c\bar\Omega}{A_\Lambda}
       \left(\frac9M\right)^4\left(\frac M\Omega\right)^{5(d+1)}
            \sum_{\mathfrak a} b(\mathfrak a)\vartheta_d(\mathfrak a),\qquad
                       c\in\{1,-1\}.                               \tag{2}
$$
Here $c$ is the Fourier sign computed on the entire primitive old mask. In fact the actual pole at $s=\Omega x/M$ has residue $-cM\bar s\,\chi(x)/(6A_\Lambda)$. Grouping the six generators in the Cauchy coefficient formula (6) of that comparison gives $h_d=(c\bar\Omega/A_\Lambda)(M/\Omega)^{d+1}\sum\bar\psi(\mathfrak a)\vartheta_d(\mathfrak a)$. For $L$ the coefficient there is $-(3/2)M^d(1-\delta^{-(d+1)})\sum_{v\in\Lambda\setminus0}v^{-(d+1)}$. The six generators and the actual factor at $\delta$ give $l_d=-(9/M)(M/\Omega)^{d+1}\sum \mathbf1^{(3)}(\mathfrak a)\vartheta_d(\mathfrak a)$. These series converge absolutely. Their ordinary multiplication proves (2). In particular replacing any of the four factors by a spherically normalized zeta value without its removed $\delta$-factor would change (1).

## The radial character on the same ideal coefficients

On the very same ideals in (2) evaluate the character $\mathfrak a\mapsto N\mathfrak a^{-w}$, initially for $\Re w>3/2$. The series is exactly
$$
 \mathscr B(w)=\sum_{\mathfrak a} b(\mathfrak a)N\mathfrak a^{-w}
       =L(E,w)\big((1-3^{-w})\zeta_K(w)\big)^4 .                    \tag{3}
$$
Complex conjugation permutes the ideals and takes $\bar\psi$ to $\psi$. This gives the original rational $L(E,w)$, including its bad factors. The unique ideal over three has norm three. The class number formula gives $\operatorname{res}_{1}\zeta_K=\pi/(3\sqrt3)$; put $r=(2/3)\operatorname{res}_{1}\zeta_K$. By [the original strict central certificate](../notes/2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md), $L(E,1)=L'(E,1)=0$ and $L''(E,1)>0$. Consequently
$$
      \mathscr B(1+s)=C_{-2}s^{-2}+C_{-1}s^{-1}+O(1),\qquad
                 C_{-2}=\tfrac12 L''(E,1)r^4>0 .                   \tag{4}
$$
This double pole reads the exact central order from the native fivefold product. A central zero of order at least four would remove the pole.

For example, fix $0<\eta_0<1$. The arithmetic weights in (1) satisfy the signed mean-value formula
$$
 \sum_{\mathfrak a} b(\mathfrak a)e^{-N\mathfrak a/X}
 =C_{-2}X\log X+(C_{-1}-\gamma_{\rm Euler}C_{-2})X
             +O_{\eta_0}(X^{1-\eta_0})\qquad(X\ge1).                \tag{5}
$$
Pairing conjugate ideals makes the sum real. Mellin inversion inserts $\Gamma(w)$ on a right vertical line. Shift to $\Re w=1-\eta_0$. The only pole crossed is (4). The fixed zeta and elliptic $L$-functions have polynomial growth in this strip by their functional equations and the strip bound, and the gamma factor decays exponentially. This proves (5) without a positivity hypothesis on individual ideals.

## The true five unit restrictions and their observable moments

Let $p>5$ be good ordinary and split; at the marked place $\pi$ is nonunit and at the opposite place $\rho=\bar\pi$ is nonunit. In the opposite ordinary coordinate let $\mu_H,\mu_L$ be the integral measures of the genuine transposition. Let $\mathcal A^u$ be the opposite additive measure in the stationary-phase comparison, equation (10) there, for a unit index $u$. Its restriction to $\mathbf Z_p^\times$ comes just from the summand with every input frequency a unit. For this summand the output consists of the points $5s$ with $s^5=u\prod_{i=0}^4x_i$, counted once per solution. Write $g=(5,p-1)$ and take representatives $u_i$ of $\mathbf Z_p^\times/(\mathbf Z_p^\times)^5$. For every integer $d$ as above,
$$
 \frac{1}{g\,5^{5d}}\sum_{i=1}^g u_i^{-d}
       \int_{\mathbf Z_p^\times}x^{5d}\,d\mathcal A^{u_i}(x)
   =\left(\int_{\mathbf Z_p^\times} x^d\,d\mu_H\right)
       \left(\int_{\mathbf Z_p^\times} x^d\,d\mu_L\right)^4 .        \tag{6}
$$
Indeed exactly one $u_i\prod x_j$ is a fifth power and in that coset there are exactly $g$ roots. At $p\equiv1\bmod5$ the whole coset sum is necessary for this equality. It accounts for every fifth-root character without assigning a nonzero value to any single coset.

Each full moment is its Taylor coefficient multiplied by $d!$ and the $d$th power of the same Igusa differential unit. The ratio of the right side of (6) to the product of its full moments equals
$$
  \left(1-\frac{\chi(\rho)^{-1}}{p\bar\rho}\rho^{d+1}\right)
  \left(1-\frac1p\rho^{d+1}\right)^4 .                              \tag{7}
$$
This is exactly the opposite comparison (7), using the moving completed zeta in $H$ before differentiation. To carry (7) to the radial direction, form in the monoid of fractional ideals the finite operator
$$
      \mathcal E_\rho
        =\left(1-\frac{\chi(\rho)^{-1}}{p\bar\rho}[(\rho)^{-1}]\right)
           \left(1-p^{-1}[(\rho)^{-1}]\right)^4,\qquad b_\rho=\mathcal E_\rho b .
$$
Each bracket translates the ideal indices multiplicatively. The angular evaluation of $(\rho)^{-1}$ is $\rho^{d+1}$, whereas its radial evaluation is $p^w$. Thus the same coefficients determining the normalized right side of (6), in every positive allowed degree, have the radial series
$$
 \mathscr B_\rho(w)=\mathscr B(w)
      \left(1-\frac{\chi(\rho)^{-1}}{\bar\rho}p^{w-1}\right)(1-p^{w-1})^4 .
                                                                         \tag{8}
$$
In particular $\mathscr B_\rho$ has an exact double zero at one and
$$
  \mathscr B_\rho''(1)
       = L''(E,1)\,r^4
         \left(1-\frac{\chi(\rho)^{-1}}{\bar\rho}\right)(\log p)^4
             \ne0.                                                    \tag{9}
$$
The individual $H$ multiplier has modulus bounded below by $1-p^{-1/2}$ there. All four $L$ multipliers vanish simply. The sign and the order in (9) use the four unit restrictions before taking the derivative.

One can read (9) by a uniformly controlled sum of the actual fractional-ideal coefficients. Define $W(y)=\frac12\int_y^\infty e^{-t}\log^2(t/y)\,dt$ for $y>0$. For every $X\ge1$ and good split $p>5$,
$$
 \sum_{\mathfrak a}\frac{b_\rho(\mathfrak a)}{N\mathfrak a}
              W(N\mathfrak a/X)
       =\tfrac12\mathscr B_\rho''(1)+O_{\eta_0}(X^{-\eta_0}).         \tag{10}
$$
There are only six shifts of the old support, with norms as small as $p^{-5}$; the series is absolutely convergent for each $X,p$. Its Mellin integral is $\mathscr B_\rho(1+s) X^s\Gamma(1+s)/s^3$. Shift to $\Re s=-\eta_0$, with $0<\eta_0<1$. At zero the double zero in (8) leaves exactly the residue in (10). On the shifted line $|p^s|=p^{-\eta_0}$, so all the changing Euler polynomials are bounded independently of $p$. All other factors in the integral are fixed. Horizontal integrals may first be removed at fixed $p$ by exponential gamma decay. This proves the uniform error. In particular even at $X=1$ the leading term as $p$ varies grows in magnitude as a fixed positive multiple of $(\log p)^4$.

The link to the arithmetic Fourier coefficient here is (6), an identity of moments for its opposite stationary-phase measure on the units. The radial evaluation in (8) uses a different character on the very same fractional ideals. In particular its archimedean logarithm and its weight in (10) are different from the marked ordinary augmentation parameter. To turn (9) into finiteness for infinitely many study primes requires a comparison controlling this difference for the native coefficients; the nonzero two-variable radial reading alone does not establish that implication.
