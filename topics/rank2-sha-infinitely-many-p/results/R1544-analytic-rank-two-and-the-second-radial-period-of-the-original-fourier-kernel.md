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


## 补证：同一完整旧角色的有限阶比较分布及其精确高度

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-finite-order-distribution-with-the-original-marked-character-and-the-spectral-test-distinguishing-the-native-five-factors.md)。以下保留全部证明正文。

# A finite-order distribution with the original marked character, its exact height, and the spectral test distinguishing the native five factors

Use the curve, differential, lattice $\Lambda=\Omega\mathcal O_K$, area $A=A_\Lambda$, primitive $\chi$, and $w_B=\chi(b)/6$ at $B=\Omega b/90$ of [the native fivefold comparison](../notes/2026-12-09-the-exact-double-pole-of-the-five-native-fourier-factors-and-the-double-zero-on-their-unit-coordinates.md). Write $Z(z)=\zeta(z)-\bar z/A$ and $G(z)=\sum_B w_B Z(z+B)$. The following comparison retains this whole character and recovers this specific $G$ by differentiation.

Set $\Theta(z,w)=\sigma(z+w)/(\sigma(z)\sigma(w))$. For $z$ outside the lattice define
$$
 F_b^{\,c}(z)=[w^{b-1}]e^{-w\bar z/A}\Theta(z,w),\qquad
 T(z)=\partial_z^2\sum_B w_B F_4^{\,c}(z+B).                        \tag{1}
$$
The weight-two correction in the reduced theta function is zero for this hexagonal lattice. These are periodic completed values, with $\partial_z$ the Wirtinger derivative. In particular $F_1^{\,c}=Z$ and
$$
 (-A\partial_{\bar z})^3T=\partial_z^2G,\qquad T(vz)=vT(z)
                            \quad(v\in\mu_6).                        \tag{2}
$$
The differential identity holds on the complement of the old marks. Under $v$ the kernel $\Theta(vz,vw)$ gains $v^{-1}$, while the completion is invariant upon changing the two variables together. The two derivatives and $\chi(v)=v$ give (2). The poles and residues of the fixed $G$ are recovered from $\partial_z^2G$; its additive constant is fixed by $G(0)=0$. They give the same nonzero second radial period in [the original analytic rank certificate](../notes/2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md).

For every $\rho\in\mathcal O_K$ prime to $90$ the distribution relation of Bannai–Furusho–Kobayashi, Proposition 3.10, gives
$$
 \sum_{P\in E[\rho]}T(z+P)
     =\chi(\rho)^{-1}(\rho/\bar\rho)^3 T(\rho z).                    \tag{3}
$$
Indeed their factor before differentiation for $b=4$ is $\rho\bar\rho^{-3}$. Two holomorphic derivatives supply $\rho^2$, and multiplication by $\rho$ permutes the complete old marks. The local completed and translated conventions are related by their Definition 3.3; one takes the two derivatives in the germ with the translate fixed. See [the primary paper, §§3.1–3.2](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).

The function $T$ is bounded on the punctured complex torus. Around a pole $z=0$ of the untranslated kernel write $\Theta(z,w)=1/z+R(z,w)$, where $R$ has a $1/w$ term and a jointly holomorphic remainder. The only contribution to $F_4^{\,c}$ that is singular before the two derivatives is $-\bar z^3/(6 A^3 z)$. Its two holomorphic derivatives have bounded absolute value as well. Translation and summation give the assertion at every marked pole. Values at the finitely many punctures are immaterial as distributions.

## What the original sieve and the trace characterize

Index complex Fourier characters by $a\in\mathcal O_K$ using a fixed generator of the dual lattice, so $e_a(\rho z)=e_{\bar\rho a}(z)$. The primitive old translation sum in (1) kills frequencies with $(a,90)\ne1$, including zero. To check primitivity for this pairing, on the $90$-grid the Fourier argument is obtained from $a$ by conjugation and a fixed unit after choosing a generator of the inverse different. The additive pairing is perfect with the marked dual lattice. At any nonprimitive frequency the local kernel of the additive phase contains an old-unit subgroup on which the primitive multiplicative character is nontrivial. At primitive frequencies the Gauss transform is nonzero. This is the same primitive DFT underlying the original function.

Let $V$ be any distribution on $E(\mathbf C)$ with this Fourier support and satisfying (3) for all such $\rho$. Its coefficients satisfy
$$
      \widehat V(\bar\rho a)
          =\chi(\rho)^{-1}\rho^2\bar\rho^{-4}\widehat V(a).          \tag{4}
$$
Translation on the left supplies the factor $N\rho$ on the surviving frequencies. Scalar pullback on the right renumbers them by $\bar\rho$. Since $\mathcal O_K$ is principal, (4) from $a=1$ fixes every allowed coefficient. In fact this argument works in distributions of arbitrary finite order, and on the compact torus Fourier coefficients determine the distribution. The nonzero $T$ in (1) realizes the line, by (2) and the marked poles of $G$. This is a uniqueness theorem for an actual single complex distribution satisfying all the isogeny equations at once.

## The algebraic values and both ordinary places

Take a sufficiently large split prime $p=\rho\bar\rho$ with $5\nmid p-1$, opposite connected ideal $(\rho)$ and marked ideal $(\bar\rho)$. Fix primitive $Q_m\in E[\rho^m]$ with $[\rho]Q_{m+1}=Q_m$. For $u\bmod p^m$ a unit let $s^5=u\bmod p^m$, with unique root $s$. Set
$$
 X_m(u)=\chi(\rho)^m(\bar\rho/\rho)^{3m}T([s]Q_m).                  \tag{5}
$$
These values are algebraic. The trace of $X_{m+1}$ over the $p$ unit lifts of $u$ is $X_m(u)$ by (3), since the lifted fifth roots constitute one full $\rho$-division fiber. Over $K$ the Galois argument of $X_m(u)$ changes by the fifth power of the scalar on $E[\rho^m]$. To check descent, the connection functions $L_i=[w^{i-1}]\exp(-\zeta(z)w)\Theta(z,w)$ are rational on the curve, by Proposition 3.7 of the cited paper. One has
$$
       F_4^{\,c}(z)=\sum_{i=0}^4 L_i(z) Z(z)^{4-i}/(4-i)! .         \tag{6}
$$
At torsion $S$ of order $M_S$ the value $Z(S)$ belongs to its coordinate field: take an integer $n>1$ congruent to one modulo $M_S$ and use $(1-n)Z(S)=n^{-1}D\log\psi_n(S)$, with $\psi_n$ the division function in the fixed differential. Equations (6) and $\partial_z Z=-\wp$ give the same assertion for its derivatives. Galois acts on the old $B$ through $\ker\eta$ and hence fixes their weights. In particular all the claimed reindexings use actual algebraic values.

There is a fixed finite set of bad primes outside of which the following estimates hold. At the opposite place $T$ has an integral germ on the connected origin disc reading the values in (5). In each summand $(6)$ use the old translated ordinary $Z$-germ and the rational connection functions at $B$. The ordinary sigma divided by its formal parameter is an integral unit, and its $Z$-pole cancels in translation to the nonzero prime-to-$p$ mark by the zeta addition formula. The invariant derivative preserves the integer ring. Translation to actual formal $p$-power points agrees by the division identity above, or Bannai–Furusho–Kobayashi Lemma 3.12 and Corollary 3.13. These assertions are also the translated ordinary sigma calculation in [the opposite comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md).

This integral germ is nonzero. Its holomorphic additive expansion is obtained by holding the antiholomorphic coordinate at zero in all of (1), including the fixed old translates. Before the two derivatives its principal part at a lift $s=\Omega x/90$ is
$$
                       \frac{r_s\bar s^3}{6A^3(z-s)},
                     \qquad r_s=-\chi(x)/6 .                         \tag{7}
$$
Translation of $\Theta$ to that lift multiplies the residue by $\exp(w\bar s/A)$ after including the fixed mark's exponential. On the edges of expanding fundamental-lattice parallelograms kept away from the old marks this holomorphic representative before the derivatives is $O(1+|z|^4)$ by the completion formula (6). Therefore for each $j\ge7$, $j\equiv1\bmod6$, Cauchy's formula yields
$$
 [z^j]T^{\rm hol}(z)
       =-\frac{(j+1)(j+2)}{6A^3}
           \sum_s\frac{r_s\bar s^3}{s^{j+3}}\ne0.                   \tag{8}
$$
The absolute sum has the convergent Hecke Euler product of the generator-independent ideal character after normalization, since individual terms have size $O(|s|^{-j})$. The fixed germ has a first nonzero coefficient of degree $j_0>0$ by (2) and rotation, algebraic in the local curve coordinate by (6). For all sufficiently large ordinary primes that coefficient is a unit. Consequently the opposite valuation of (5) is exactly $-3m+j_0/\varphi(p^m)$ for sufficiently large $m$ with $v_p(p)=1$.

At the marked place the étale point $P=[s]Q_m$ reduces to order $p^m$, so it avoids every old point after reduction. In $T(P)$ use $Z(P+B)=Z(P)+Z(B)+\text{rational addition term}$. The coefficient of $Z(P)^4$ in the undifferentiated sum is zero because $L_0=1$ and $\sum w_B=0$. Differentiation preserves the degree bound three in $Z(P)$, since $\partial_z Z(P)$ is rational. All its rational coefficients are integral at $P$ outside fixed exceptional primes. For $n=1+90p^m$ the division identity gives $v_p Z(P)\ge-m$: $n$ is a unit and both $P,[n]P=P$ reduce away from the identity, so $D\log\psi_n(P)$ is integral. For this last assertion, on the good smooth integral model the horizontal zeros and poles of the division function are the kernel of $[n]$ and the zero section; a local vertical scalar has zero logarithmic derivative. Thus the factor $(\bar\rho/\rho)^{3m}$ in (5) pays for the entire marked denominator. This argument does not assume that the unscaled étale value of $Z$ has bounded height.

At a fixed finite place away from $p$ pass to a good model after a fixed field extension if necessary; the curve has potential good reduction everywhere. The prime-to-residue-characteristic point $P$ retains its order and avoids the finitely many sections where the rational coefficients have poles. Their values have a uniform lower valuation there, and are integral away from a fixed set. For $Z(P)$ one can choose $n=1+t\,90p^m$ locally, such that $n$ is a unit and $v(n-1)$ is bounded by a fixed constant independent of $p,m$. The same division logarithmic derivative has a uniform lower valuation in the fixed original differential. Division functions in good coordinates differ by the change of differential and a constant, or equivalently one can compute the logarithmic derivative as that of their divisors on the good model. This gives fixed bounds at the exceptional places. Finally the multiplier in (5) has complex modulus one and the archimedean function $T$ is bounded, also after conjugation. It follows in the usual absolute Weil height that
$$
               h_{\rm abs}([1:X_m(u)])
                         =\tfrac32 m\log p+O(1).                     \tag{9}
$$
The constant may be taken uniform for sufficiently large $p,m$. Thus even a distribution on the original primitive character from which the original $G$ can be recovered has a trace-compatible family at the lower height scale.

## The discriminating Fourier data of the genuine product

Formula (8) at $j=5d$, $d\equiv5\bmod6$, compares the same angular degrees as the stationary-phase fifth-root observation. In that formula $\bar x^3/x^{5d+3}=N(x)^2\bar x/x^{5(d+1)}$. After the displayed derivative, sign and lattice factors have been removed, its ideal array for the character $\mathfrak n=(n)\mapsto n^{-(d+1)}$ is supported on exact fifth powers:
$$
       b_1(\mathfrak a^5)=N\mathfrak a^2\,\bar\psi(\mathfrak a),
              \qquad \sum b_1(\mathfrak n)N\mathfrak n^{-w}
                        =L(E,5w-2).                                 \tag{10}
$$
At $w=1$ the latter is regular and nonzero, by absolute convergence at $3$. The actual five-factor array instead has the double pole proved in [the native radial comparison](../notes/2026-12-09-the-exact-double-pole-of-the-five-native-fourier-factors-and-the-double-zero-on-their-unit-coordinates.md). The angular degree, primitive character, isogeny trace, and recovery of the rank-two first source do not suppress this difference. A deduction from low heights via (4) would require the arithmetic arrays at varying primes to define one finite-order complex distribution with these very support and full trace properties, together with an identification of its angular data. Local trace identities within individual division towers alone establish neither of these requirements.


## 补证：原坏条件在全部混合 Fourier 层上的联合整性测度

完整补证原稿见 [来源笔记](../notes/2026-12-09-integral-interpolation-of-every-mixed-fourier-coefficient-from-the-native-condition-at-one-ordinary-prime.md)。以下保留全部证明正文。

# Integral interpolation of every mixed Fourier coefficient from the native condition at one ordinary prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\Lambda=\Omega\mathcal O_K$. Take the original conductor-$90$ function $G$, $D=d/dz$ in the Néron differential, and $J=-y/x$ from [the single native Fourier coefficient](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Put $f=DG$, retain $\chi=\eta^{-1}$, and set $J(O)=0$ in finite sums. This is its constant Laurent term; away from $O$ the values used below are the actual values of the rational function. The poles of $J$ are confined to $E[\delta]$ where $\delta^2=-3$, and those of $G$ lie on the original old grid.

Choose any collection $\mathcal S$ of good rational split primes larger than the fixed exceptions of the ordinary criterion. Choose one prime element $\pi_\ell$ of norm $\ell$ over each $\ell\in\mathcal S$, in the original CM Frobenius normalization. For $N$ with prime factors in $\mathcal S$ put $\lambda_N=\prod\pi_\ell^{v_\ell(N)}$. The additive group $E[\lambda_N]$ is cyclic of order $N$. Choose compatible generators $P_N$ of these groups and primitive $N$-th roots $\zeta_N$, requiring $[N'/N]P_{N'}=P_N$ and $\zeta_{N'}^{N'/N}=\zeta_N$ when $N\mid N'$. Such systems exist by CRT and the surjective maps on primitive generators. Set
$$
 \beta_{g,N}(a)=N^{-1}\sum_{b\bmod N}\zeta_N^{-ab}g([b]P_N),\qquad
 R_N(u)=\sum_{\substack{a_0,\ldots,a_4\bmod N\\ \prod a_i=u}}
                \beta_{f,N}(a_0)\prod_{i=1}^4\beta_{J,N}(a_i).
                                                                    \tag{1}
$$
Orthogonality gives exact pushforward of $\beta_{g,N'}$ to $\beta_{g,N}$, on the entire residue ring. Multiplication commutes with reduction, so (1) is an exact projective system on all residue classes. This uses no auxiliary Euler inversion. Changing either generator at a fixed level reindexes every factor by a unit and the final index by its fifth power; in particular integrality of all indices is independent of the generators.

Fix $p\in\mathcal S$, use the place at $\pi_p$, and write $h_p$ for the original trivial-tame order in that marking. Then
$$
 h_p\ge4\quad\Longrightarrow\quad
       R_N(u)\ \text{is integral at the marked place for every }N,u.
                                                                    \tag{2}
$$
All primes in $\mathcal S$ satisfying the fixed hypothesis enjoy (2) simultaneously on this same system. Thus (1) defines a bounded $\mathbf C_p$-valued measure on $\prod_{\ell\in\mathcal S}\mathbf Z_\ell$ for each such marked embedding. There is no coprimality requirement between $p$ and any of the integers $\ell-1$. The number, depths, ray classes and mutual residue orders of the auxiliary primes need not be bounded.

## The native products with fewer polar factors

At $N=p^m$, denote the arrays of $f,J$ by $D_m,J_m$ respectively, and multiply arrays by convolution for multiplication of residues. At $p$ each finite smoothed array is the original Amice specialization. For $0\le j\le4$ one has
$$
                  h_p\ge4\quad\Longrightarrow\quad
                  D_m J_m^j\text{ is integral on all }\mathbf Z/p^m .
                                                                    \tag{3}
$$
Here the zeroth convolution power is the point mass at the multiplicative identity. On units the pseudomeasure of $J$ has one simple polar factor in a single tame branch. This is the pole at the inverse cyclotomic character after the multiplication-by-$x$ operation in (5) of the single-coefficient comparison. On this same branch $D_m$ comes from a measure with zero of order $h_p$, and its other branches are bounded integral. More explicitly, before multiplying by $x$ the product is the unit measure of $G$ times the $j$-th power of the genuine Bernoulli–Hurwitz pseudomeasure, up to the one Igusa unit from $D$. Its denominator divides $(Y-1)^j$ in the trivial branch, its numerator is integral, and an integral power series vanishing to order at least $j$ has an integral quotient by that distinguished power. The finite specialization agrees by the unique finite inverse of $1-c[c]$ applied to each smoothing $J-cJ\circ[c]$. This proves (3) on units for every $j$. A reindexing of the $p$-tower generators permutes the units in each product.

For nonunit classes one needs the true isogeny laws. For $\theta$ prime to $90$, the unweighted sum over $E[\theta]$ of $g(z+T)$ is $\kappa_g(\theta)g(\theta z)$, where
$$
             \kappa_f(\theta)=\chi(\theta)^{-1}\theta^2,\qquad
             \kappa_J(\theta)=\theta.                               \tag{4}
$$
For $G$ sum the completed zeta translates and permute their entire character, then differentiate. For $J$ use $J(z)=\tfrac32 Z(z)-\tfrac{\delta}{2}Z(\delta z)$ and the same distribution for $Z$. At a grid point meeting $O$ use the additive constant term on both sides; the symmetric kernel and oddness give the finite identity there also.

Write $\pi=\pi_p$. Separating the last $p$ lifts in $\beta_{g,p^m}(p a)$ gives
$$
 \beta_{g,p^m}(p a)=\frac{\kappa_g(\pi)}p\,
        \beta_{g,p^{m-1}}(\bar\pi\,a).
                                                                    \tag{5}
$$
Indeed $[\pi]P_{p^m}=[\bar\pi]^{-1}P_{p^{m-1}}$, and changing the point variable in the finite Fourier sum changes the index by $\bar\pi$. Here and below CM units in a $p$-level index use the chosen embedding into $\mathbf Z_p$. The two factors $\kappa_g(\pi)/p$ have marked valuations one for $f$ and zero for $J$. For output $p^t u\ne0$ fix the valuations $t_i$ of the inputs. They sum to $t<m$. Apply (5) in each factor and push the resulting unit variables from modulus $p^{m-t_i}$ to $p^{m-t}$. The result is a reindexed unit coefficient of $D_{m-t}J_{m-t}^j$ times integral factors. Summing over the finitely many valuation lists proves integrality on every nonzero cell. The total mass is zero since $DG(O)=0$ and $J(O)=0$. Subtracting the nonzero cells therefore gives the zero cell as well.

## Every auxiliary coordinate before unit restriction

Let $N=p^m Q$, $(p,Q)=1$, and suppose first $m>0$. Write the point variable uniquely as $b=b_p Q+b_Qp^m$ with $b_p\bmod p^m$, $b_Q\bmod Q$. Thus $[b]P_N=[b_p]P_{p^m}+[b_Q]P_Q$ and the Fourier phases separate with the coherent primitive roots. Fixing an auxiliary Fourier index $a\bmod Q$ gives a $p$-array. For $f$ call it $D_a$, and for $J$ write it as
$$
                J_a=Q^{-1}J_m+B_a.                                  \tag{6}
$$
All $D_a$ and $B_a$ are finite specializations of bounded integral $p$-adic measures. For $D_a$ this follows from translations by every $[b_Q]P_Q$, including zero: these translates of the formal origin disc avoid the marked $90$-division poles after good reduction. For $B_a$ precisely the term $b_Q=0$ was removed in (6). Every other $[b_Q]P_Q$ reduces to its exact prime-to-$p$ order dividing $Q$, coprime to $90$. Its translate avoids *all* of $E[\delta]$. The translated rational functions are consequently integral on the whole formal disc, and composing with the integral Igusa coordinate gives bounded integral Amice measures. These statements about finite arrays also hold for an arbitrary compatible point/root pair by a common unit change of the $p$-indices. Neither the factor $1/Q$ nor any finite Fourier phase costs $p$-adic precision. A nontrivial multiplicative character of the auxiliary unit group kills the $Q^{-1}J_m$ term in each of the four factors independently.

For a divisor $e\mid Q$ one has a particularly useful formula for the sum of $D_a$ over multiples of $e$. For $d\mid Q$ let $\lambda_d=\prod_{\ell\mid d}\pi_\ell^{v_\ell(d)}$, and let $[\lambda_d]$ denote multiplicative pushforward on $p$-indices. Then
$$
             \sum_{a\bmod Q,\ e\mid a}D_a
                       =e^{-1}\kappa_f(\lambda_e)[\lambda_e]D_m .
                                                                    \tag{7}
$$
The auxiliary Fourier sum first imposes $b_Q\equiv0\bmod Q/e$; these points traverse precisely $E[\lambda_e]$. Formula (4) gives (7), including its index change. By inclusion-exclusion, summing $D_a$ with $\gcd(a,Q)=d$ is an integral linear combination of the operators in (7) applied to $D_m$. The coefficients $1/e$ are $p$-units. Operators in (7) commute with multiplicative convolution in the precise sense $([\lambda]D_m)J_m^j=[\lambda](D_mJ_m^j)$.

Fix *any* output auxiliary residue $y\bmod Q$ and expand the four factors (6) in (1). The term using only the $B_a$ is integral. In a term with $j\ge1$ factors $Q^{-1}J_m$, sum one of their unused auxiliary indices $w$ last. For each fixed list of the other four auxiliary indices with product $c$, the number of choices is
$$
                   \#\{w\bmod Q: cw=y\}
                    =d\,\mathbf 1_{d\mid y},\qquad d=\gcd(c,Q).
                                                                    \tag{8}
$$
It is an ordinary integer. With the other three nondistinguished indices fixed, its dependence on the first-slot index $a_0$ is only through $\gcd(a_0,Q)$. Sum $D_{a_0}$ on each such stratum by (7). The $p$-factor now consists of a reindexing of (3) convolved with bounded $B_a$'s and multiplied by integers and $Q^{-j}$. This is integral at *every* $p$-index. Equations (6)–(8) prove (2), including zero divisors of the auxiliary residue ring. For $m=0$ the whole Fourier sum has unit denominator at $p$ and each evaluation at a prime-to-$p$ point is already integral, with the old anchor convention. This also proves the claimed uniform bound as $m,Q$ vary.

## The precise auxiliary Euler factors and the surviving pole

Write $U_Q=(\mathbf Z/Q)^\times$, $h=|U_Q|$. At a unit output $y$ every input auxiliary index is a unit. The term with $j\ge1$ factors $Q^{-1}J_m$ equals
$$
   {4\choose j}Q^{-j}h^{\,j-1}
       \big(E_f(Q)D_m\big)\,J_m^j
                   \left(\sum_{a\in U_Q}B_a\right)^{4-j},\qquad
   E_g(Q)=\prod_{\ell\mid Q}
       \left(1-\frac{\kappa_g(\pi_\ell)}{\ell}[\pi_\ell]\right).
                                                                    \tag{9}
$$
One free unit variable is solved uniquely in the product constraint and the remaining $j-1$ constant variables are unrestricted. The sum of the first-slot columns is (7) with ordinary Möbius inclusion-exclusion. Hence (9) is independent of $y$. With all unit outputs summed the exact formula is
$$
       \sum_{y\in U_Q}R_{p^m Q}(\,\cdot\,,y)
                    = E_f(Q) E_J(Q)^4\,D_m J_m^4 .                 \tag{10}
$$
To see this, remove the product constraint and apply (4) and the same inclusion-exclusion in all five slots. Keeping *all* auxiliary residues instead of the unit group gives $D_mJ_m^4$ with no factor, in agreement with (1). Although projecting back from multiplicative characters would divide by $h$, (8) and (9) never make that division, even when $p\mid h$.

For fixed $Q$ and unit $y$, boundedness on the marked $p$-unit rows of this single slice as $m$ tends to infinity is equivalent to $h_p\ge4$. Indeed differences between any two slices are bounded integral by (9), without any condition on $h_p$, since only the all-$B$ term depends on $y$. Sum them using (10). At the possible polar character $x\mapsto x^{-1}$ the factors in $E_f(Q)E_J(Q)^4$ are
$$
         1-\chi(\pi_\ell)^{-1}/\bar\pi_\ell,\qquad
                      (1-1/\ell)^4 .
$$
All are nonzero. Thus (10) has exactly the same pole order as the native row, including when some factors have positive $p$-valuation. Division by the *fixed* $h$ here tests boundedness, not integrality. The finite-quotient pole computation in the single-coefficient comparison proves unboundedness for a genuine pole. Equivalently a bounded compatible system on the $p$-units would define a measure whose product by the smoothing denominator agrees with that pseudomeasure; uniqueness over the fraction field then precludes a pole. This proves the equivalence and keeps (2) in its stronger integral form in the vanishing case.

This is a joint arithmetic distribution on the profinite product of the selected local index rings. The proof controls every mixed coordinate at each original marked prime under its own native hypothesis. A complex distribution on the elliptic torus with those isogeny recurrences would require an additional archimedean limiting and compatibility argument. The finite proof above imposes no uniform variation bound for that complex limit and does not give infinitude of the primes with finite usual primary group.


## 补证：原表的低加性频率与固定域代数测试

完整补证原稿见 [来源笔记](../notes/2026-12-09-low-additive-frequencies-of-the-native-fivefold-multiplication-table-and-algebraic-tests-in-a-fixed-number-field.md)。以下保留全部证明正文。

# Genuine low additive frequencies of the fivefold multiplication table and fixed-field algebraic tests for them

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\Lambda=\Omega\mathcal O$, $A=\operatorname{area}(\Lambda)/\pi$, and $M=90$. Use the original $G,DG,J$, the raw multiplicative convolution $R_m$ of their five additive transforms (one $DG$, four $J$), and the primitive finite character $\chi$ as in [the native denominator comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md). For a large good split rational prime $p=\pi\rho$, the marked place is $(\pi)$ and $\rho=\bar\pi$. Set $N=p^m$, $U_N=(\mathbf Z/N)^\times$, $\epsilon_p=(5/p)$, and
$$
 C_p^{\rm ax}=\epsilon_p\chi(\pi)(\rho/\pi)^3,\qquad
 e_a(z)=\exp(2\pi i\,\operatorname{Tr}_{\mathbf C/\mathbf R}(\bar a z/(\Omega\delta))).
$$
The trace here is $w\mapsto w+\bar w$. The characters $e_a$, $a\in\mathcal O$, are the full dual lattice. Take $Q_m=\Omega/\rho^m$ on the transposed line, **after** the $[M]^{-1}$ in the opposite comparison. This choice is allowed in the original finite pairing. Namely choose the original $P_m$ coherently under $[p]$ and define the root by pairing $P_m$ with $[M]Q_m$ with the original minus sign. The resulting primitive roots are coherent since $[\rho]Q_m=Q_{m-1}$ and the norm is $p$. Define the finite measure and its Fourier coefficients
$$
 \mathcal D_{p,m}=\frac{(C_p^{\rm ax})^m}{N}
      \sum_{s\in U_N}R_m(s^5)\,\delta_{[s]Q_m},\qquad
 \Gamma_{p,m}(k)=\int\overline{e_k(z)}\,d\mathcal D_{p,m}(z).
                                                                    \tag{1}
$$
Here fifth powers retain their multiplicities. The normalizer has complex modulus one.

## All genuine frequencies, including those of lower conductor

Uniformly in $p,m,k$, one has
$$
                 |\Gamma_{p,m}(k)|\ll (1+\log N)^5.                  \tag{2}
$$
For $m\ge2$ one has the exact recurrence
$$
 \Gamma_{p,m}(\pi k)=(C_p^{\rm ax}/p)\Gamma_{p,m-1}(k),\qquad
             \Gamma_{p,m}(0)=0 .                                    \tag{3}
$$
Indeed $e_{\pi k}(z)=e_k(\rho z)$. For each unit modulo $p^{m-1}$ the fifth powers of its $p$ lifts range once over the lifts of its fifth power. Raw pushforward is exact. For the zero frequency, $DG$ and $J$ are odd and there are five factors, so $s$ and $-s$ cancel. This argument also applies when $k$ annihilates $E[\rho^m]$.

For $\pi\nmid k$ the inner additive character in multiplicative inversion is primitive. In fact writing $e_k(Q_m)=\exp(2\pi i l_m(k)/N)$ gives
$$
 l_m(k)=(\bar k\pi^m-k\rho^m)/\delta,\qquad
        l_m(k)\equiv k l_m(1)\pmod{\pi^m},\quad p\nmid l_m(1).
$$
Identify $\mathbf Z/p^m$ with $\mathcal O/\pi^m$ in this congruence. The sum over $s$ for the multiplicative character $\vartheta$ is a Gauss sum for $\bar\vartheta^5$ with this additive character. At $m\ge2$ it vanishes unless $\vartheta$ has conductor $N$, and otherwise has modulus $\sqrt N$. Indeed fifth powers preserve primitivity on the last wild layer. At $m=1$ the exceptional trivial Gauss sum has modulus one, still within the same bound. Multiplicative inversion supplies $1/\varphi(N)$ and (1) supplies $1/N$.

We use the original multiplicative transforms, with the Fourier denominators included. For primitive $\vartheta$ the double-pole lattice count gives $\max|\Theta_{DG,N}|\ll\sqrt N(1+\log N)$. The fourth moment of the single-pole transform has the slightly more precise bound
$$
        \sum_{\operatorname{cond}\vartheta=N}|\Theta_{J,N}(\vartheta)|^4
                             \ll N(1+\log N)^4.                        \tag{4}
$$
For clarity, in the unfolding in equations (13)–(15) of the opposite comparison the old congruences and the quotient by the six units give finitely many Hecke angular/old types. Each surviving coefficient of the resulting primitive central $L$-values is bounded uniformly. For each type use the two smoothed sums for the square of a central value. Their ideal coefficients are bounded by $\tau_K(\mathfrak a)/\sqrt{\mathrm N\mathfrak a}$ and their weights by $O_B((1+\mathrm N\mathfrak a/N)^{-B})$ for arbitrary $B$. Use the two sums separately since the dual phase depends on the character. In the disk of norm at most $2^jN$ each residue class modulo $\pi^m$ has $O(1+2^j)$ generators from a fixed list of one generator per ideal. By orthogonality and Cauchy–Schwarz inside a class, the square root of the normalized mean square on the block of norms between $2^{j-1}N$ and $2^j N$ is
$$
 \ll_B (1+2^j)^{1/2-B}(1+\log(2^jN))^2 \quad(j\ge1).
$$
The entire first disk of norm at most $N$ contributes $O((1+\log N)^2)$. Here $\sum_{\mathrm N\mathfrak a\le X}\tau_K(\mathfrak a)^2/\mathrm N\mathfrak a\ll(1+\log X)^4$: coefficientwise $\tau_K^2\le d_{4,K}$ and one can use $\zeta_K(1+1/\log X)^4$. Summing the block bounds in the mean-square norm proves (4). This uses the same original central Hecke values and approximate functional equation as the cited comparison. Inserting the bounds and the Gauss sum in (1) proves (2) in the primitive case. Equation (3) gives all other cases. The native height-gap estimate for the same coefficients, (5), also gives the averaged bound
$$
 \frac1N\sum_{k\bmod\pi^m}|\Gamma_{p,m}(k)|^2
       \ll_\varepsilon N^{-4\Delta+\varepsilon},\qquad
             \Delta=(1-2\theta)/16
$$
by additive Parseval and the at most five preimages of the fifth-power map. It does not give this power saving for a prescribed $k$.

## A coefficient computed with the order of limits specified

Write $H,L$ for the two *completed* functions in the finite transposition, equations (4),(5) of the opposite comparison. For the chosen $Q_m$ formula (1) uses
$$
 (C_p^{\rm ax})^mR_m(s^5)
   =\frac{\epsilon_p^m}{N^2}
      \sum_{\prod u_i=s^5} H(u_0Q_m)\prod_{i=1}^4 L(u_iQ_m).
                                                                    \tag{5}
$$
All $u_i$ here are units. With normalized complex Haar measure there are fixed nonzero constants $c_H,c_L$ such that, for $a\ne0$,
$$
 \widehat H(a)=c_H\frac{\chi(a)}{a^2},\qquad
 \widehat L(a)=\frac{c_L}{a}
      \left(\mathbf1_{M\mid a}-\frac13\mathbf1_{M/\bar\delta\mid a}\right).
                                                                    \tag{6}
$$
Both constant coefficients vanish by rotation. To check the first identity, $\partial_{\bar z}H=-cM G/A$, with the sign $c=\pm1$ of the complete old Fourier transform. The identity holds distributionally since $H$ is locally bounded at each puncture and the small-circle boundary term goes to zero. The simple poles of $G$ give the primitive old Gauss transform of its residues upon taking $\partial_{\bar z}G$. The Fourier multiplier of this derivative is a fixed nonzero constant times $a$. At $(a,M)=1$ the marked argument $\bar a$ contributes $\chi(\bar a)^{-1}=\chi(a)$; at the other frequencies primitivity gives zero. The second formula follows from $L=\frac32(Z(Mz)-\delta^{-1}Z((M/\delta)z))$, $\widehat Z(a)=\mathrm{constant}/a$ and the pullback of characters. The $-1/3$ is the factor at the actual ramified old prime.

First truncate both Fourier series to a finite set of nonzero frequencies, then take $m\to\infty$, and finally let the truncation exhaust $\mathcal O\setminus\{0\}$. The result at every fixed $k\ne0$, with $t=v_\pi(k)$, is
$$
 \Gamma_p^{\rm reg}(k)=(1-p^{-1})(\epsilon_p p^2)^t
      \sum_{\substack{\prod_{i=0}^4 a_i=(k/5)^5\\
                          v_\pi(a_i)=t\ \text{for all }i}}
               \widehat H(a_0)\prod_{i=1}^4\widehat L(a_i).
                                                                    \tag{7}
$$
The empty sum is zero. Indeed for any fixed five additive characters the inner sum in (5) is the five-variable Kloosterman sum of the opposite comparison, with frequencies $l_m(a_i)$. Once $m$ exceeds all their marked valuations by at least two, this sum vanishes unless these valuations are all equal, say $t'$. After division by $p^{t'}$ in the frequencies, lifting four independent unit variables contributes $p^{4t'}$. The primitive formula at level $m-t'$ contributes $\epsilon_p^{m-t'}p^{2(m-t')}$ times the sum over fifth roots of additive phases. This formula uses $p>5$; the four-variable Hessian determinant is $5$ times a fourth power up to squares. Including the outer $\epsilon_p^m/N^2$ leaves $(\epsilon_p p^2)^{t'}$. On writing $u_i$ with product $s^5$, the roots are all $s$ times the roots obtained with product one. Averaging their phases against $\overline{e_k(sQ_m)}$ is a normalized Ramanujan sum. It is zero eventually unless $t'=t$ and the phase $5$ times a root agrees with $l_m(k)/p^t$ in the limit. Dividing out the unit $l_m(1)$ makes this the equality $\prod a_i=(k/5)^5$ in $K_\pi$. The factors and $k/5$ belong to $K$, so it is an equality of algebraic numbers. If it holds, one root agrees exactly through all the required digits and the average is $1-1/p$. The other roots differ already in their unit residues. For a fixed $k$ the exact product has only finitely many factorizations in nonzero Eisenstein integers, including all unit choices. This proves the stated ordered limit.

The coefficient in (7) can be nonzero and depends on the selected tower in more than a common scalar. Put $k_0=5M$. Then $\prod a_i=M^5$, so the valuation choice $t=0$ is automatic for $p>5$. Write $a_i=(M/\bar\delta)z_i$ in the four $L$ slots. At $2$ and $5$ the exponent left to distribute among the $z_i$ is one at each prime; $a_0$ is a unit at both. At $\delta$ the exponent is eight, and the signed distribution factor is
$$
 [X^8]\left(\frac{X-1/3}{1-X}\right)^4=\frac{16}{27}.
$$
There are no other primes left for $a_0$, which is therefore a global unit. The units contribute with a common phase since $\chi(v)=v$, and there are $6^4$ compatible choices for any factorization by ideals. Thus $\Gamma_p^{\rm reg}(k_0)\ne0$. At $k=\pi k_0$, within the same tower the quotient of (7) by its value at $k_0$ is $C_p^{\rm ax}/p$, also the ratio in the exact recurrence (3). At another sufficiently large split prime $\ell\ne p$ both frequencies are primitive. In its (7) the quotient is instead
$$
           \pi^{-5}\sum_{i=0}^5\binom{8-i}{3}(\chi(\pi)/\pi)^i.
                                                                    \tag{8}
$$
This time the exponent of $\pi$ in $a_0$ can be any $i=0,\ldots,5$, with the other $5-i$ freely distributed among the four $L$ slots. All old factors from $k_0$ are preserved since the product fixes their common phase. After multiplication by $\pi^5$ the within-tower quotient has absolute value $p^{3/2}$, while the expression from (8) stays bounded as $p$ grows. Consequently no choice of nonzero scalar for each tower makes these two-frequency ratios agree for all towers.

For the *raw* arrays, heat summation of the Fourier series at each fixed $m$ recovers (5), because the sampled points of positive $p$-power order avoid all punctures. Formula (7) takes the tower limit before removing the cutoff. Condition (2) on the actual atomic measures is a frequency bound of polylogarithmic size; it has not justified interchanging these limits. In particular (8) describes the corresponding regularized coefficients, not an incompatibility theorem for limits of (1).

## Approximation by traces in a fixed number field

There is a way to test a prescribed low frequency arithmetically without adjoining the growing cyclotomic field to the value of the sum. Fix $k\ne0$. Choose an integer $d>2|k|$ prime to the study prime, and put $F_d=K(E[d],\mu_d)$. For an integer $b\ge3$ define
$$
 F_b^c(z)=[w^{b-1}]
     e^{-w\bar z/A}\frac{\sigma(z+w)}{\sigma(z)\sigma(w)},\qquad
 T_{b,a,d}(z)=\frac1{d^2}\sum_{B\in E[d]}
                         \overline{e_a(B)}\,F_b^c(z+B).
$$
The first function has a continuous value at the origin: the possibly singular term there is $(-\bar z/A)^{b-1}/((b-1)!\,z)$, which tends to zero, while the remainder has an ordinary limit. Differentiating the completed kernel gives $-A\partial_{\bar z}F_b^c=F_{b-1}^c$ for $b\ge2$. For $b=2$ the germ is bounded on the punctured disk, enough to discard the small-circle boundary term when using its distributional derivative. Since $F_1^c=Z$, this proves
$$
                       \widehat F_b^c(a')=c_b/(a')^b
                                   \qquad(a'\ne0)
$$
with $c_b\ne0$ independent of $a'$. Absolute convergence for $b\ge3$ identifies this Fourier expansion with the continuous function. Any constant term is killed by the $d$-projection for $a=\pm k$. The surviving frequencies are $a'\equiv a\bmod d\mathcal O$. In that coset $a$ is uniquely shortest, and there exists $0<\theta_{k,d}<1$ such that
$$
 \sum_{\substack{a'\equiv a\bmod d\\a'\ne a}}|a/a'|^b
                            \ll_{k,d}\theta_{k,d}^{\,b}.
$$
One may use the maximal ratio raised to $b-3$ and sum the cubes. Therefore $T_{b,a,d}(0)\ne0$ for all sufficiently large $b$, and the function $T^*_{b,a,d}=T_{b,a,d}/T_{b,a,d}(0)$ differs from $e_a$ by an absolutely summable Fourier series of norm $O_{k,d}(\theta_{k,d}^{\,b})$.

All values of $F_b^c$ at torsion are algebraic in their coordinate fields over $K$, with the original differential. Away from the origin use the rational connection functions $L_i$ and the completed torsion value $Z(S)$ in the expansion $\sum_{i=0}^b L_i(S)Z(S)^{b-i}/(b-i)!$; see [Bannai–Furusho–Kobayashi, Proposition 3.7](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf) and the division identity in [the original-character distribution](../notes/2026-12-09-a-finite-order-distribution-with-the-original-marked-character-and-the-spectral-test-distinguishing-the-native-five-factors.md). At the origin the continuous value is the $w^{b-1}$ coefficient of $\zeta(w)$: expand $\Theta(z,w)=1/z+\zeta(w)+O(z)$ first in $z$ and use the estimate for the singular term above. This Laurent series has coefficients in $K$ for the chosen algebraic uniformization. All $e_a(B)$ for $B\in E[d]$ are $d$-th roots of unity. Thus the normalizing value belongs to the *fixed* field $F_d$. Galois over $F_d$ acts on $T^*_{b,a,d}(S)$ by moving $S$.

It follows that the following approximation uses an algebraic number in $F_d$ for every $m,p$, with compatible complex marking:
$$
 \begin{split}
 Y_{p,m,b}
    &=\frac{(C_p^{\rm ax})^m}{N}
           \sum_{s\in U_N} R_m(s^5)\,T^*_{b,-k,d}([s]Q_m)
                                                \in F_d,\\
 |\Gamma_{p,m}(k)-Y_{p,m,b}|
    &\ll_{k,d}(1+\log N)^5\,\theta_{k,d}^{\,b}.                      \tag{9}
 \end{split}
$$
For the field assertion, the scalar by which an automorphism over $F_d$ acts on $E[\rho^m]$ reindexes $s$ in both entries of the summand. The original $R_m(s^5)$ transforms by its *fifth* power. All prefactors in (9) are in $K$. For the inequality expand the difference of the two tests in its absolutely convergent Fourier series and apply (2) at every frequency. In particular taking $b$ a sufficiently large fixed multiple of $\log(2+\log N)$ makes the error tend to zero.

The normalizing value also has controlled arithmetic cost in $b$. For fixed $a,d$ there is a bound $h(T_{b,a,d}(0))\ll_d b^2\log(2b)$ in absolute logarithmic height. Here is an elementary denominator estimate. Put $t=x^{-1/2}$ with $t=z+O(z^2)$. In this coordinate $z(t)=\int_0^t (1+225t^6)^{-1/2}dt$. Also $d\zeta/dt=-t^{-2}(1+225t^6)^{-1/2}$, with Laurent leading term $1/t$ and zero constant. Up to degree $b+O(1)$ their coefficients have a common denominator dividing a power of $2$ of exponent $O(b)$ times $(b+O(1))!$. Inverting a series with leading term $t$ to this degree and composing the Laurent series gives a common denominator of logarithm $O(b^2\log(2b))$: for a coefficient of degree $j$ the powers of the common denominator cost at most $O(j)$, by the formal inverse coefficient formula. More precisely this estimate also applies to products of several such coefficients whose degrees have sum at most $b+O(1)$, since their required denominator powers are bounded by a constant times the sum of their positive degrees. For a fixed nonzero $B\in E[d]$ the coefficient of $w^b$ sought is that of the exponential of the integral of
$$
 Z(B)+\zeta(B+w)-\zeta(B)-\zeta(w)+1/w .
$$
Indeed this is the logarithmic derivative of $w e^{-w\bar B/A}\Theta(B,w)$. The positive Taylor coefficients of $\zeta(B+w)-\zeta(B)$ are derivatives of $-x$ divided by factorials. Using $Dx=2y$, $Dy=3x^2$ introduces only fixed denominators from $x(B),y(B)$ to an exponent linear in the total degree, in addition to the factorials. Integration and exponentiation up to order $b$ add at most $O(b\log(2b))$ to the logarithmic denominator bound by clearing factorials in each product. The same bound for the torsion origin follows from the Laurent calculation alone. There are only finitely many old conjugate marks. At each archimedean embedding their Taylor coefficients are $O_d(C_d^b)$ by Cauchy's estimate in a fixed disk, treating the origin by its regular Laurent part. Clearing the fixed Fourier denominator $d^2$ proves the height bound. In particular if $p$ grows and $b=O(\log\log p)$, every nonzero such normalizing value is a unit at all primes above $p$ once $p$ is large: both numerator and denominator ideals have norm at most $\exp(O_d(b^2\log(2b)))$, since the number field is fixed.

At an independent marked place, the corresponding mixed test retains the integrality from the full residue array. Fix $p\ne q$, $p,q\nmid d$ good split, a level $p^m$, an index $u\bmod p^m$ (possibly nonunit), and a primitive transposed $q^n$-point $Q_n^{(q)}$. In the mixed system of [integral interpolation](../notes/2026-12-09-integral-interpolation-of-every-mixed-fourier-coefficient-from-the-native-condition-at-one-ordinary-prime.md), form
$$
 \frac{(C_q^{\rm ax})^n}{q^n}\sum_{s\in U_{q^n}}
       R_{p^m q^n}(u,s^5)\,T^*_{b,-k,d}([s]Q_n^{(q)}).             \tag{10}
$$
CRT notation retains the fixed $p$ index. Choose the transposed generators compatibly with the raw additive pairings, including their unit changes from CRT. Galois on the two opposite torsion lines acts by the same respective scalars on the raw indices to the fifth power. Thus (10) belongs to $F_d(E[\bar\pi_p^{\,m}])$, independently of $q,n$. At a marked place above $p$ with $h_p\ge4$, the valuations in (10) are bounded below independently of $q,n$ for fixed $b,d$. They are nonnegative away from the primes dividing fixed denominators of the test and its normalization. In fact the raw terms are all integral by the mixed interpolation. The arguments $[s]Q_n^{(q)}+B$ are nonzero torsion of order prime to $p$, with nonzero reductions. The curve has good reduction. The rational connection coefficients have poles only at the identity and coefficients in a fixed number field independently of $q,n$. The completed torsion $Z$ at a nonzero such point is $p$-integral: take an integer $l\equiv1$ modulo its order with $l,l-1$ both $p$-units. The division identity expresses $(1-l)Z$ as $D\log\psi_l/l$, which is integral since both the point and its $l$-multiple reduce off the identity and $l$ is a unit. Finally $q$ and $C_q^{\rm ax}$ are units at the independently chosen $p$. This argument pays the fixed test normalization at $p$ and does not imply integrality of (9) at its own moving prime.

## Fixed degree of the completed zeta in arbitrarily fine tests

One can keep both $F_d$ and $b$ fixed as the accuracy increases. Take $d\ge3$ and first target the frequency $1$. For each nonzero ideal $\mathfrak u$ prime to $d$, choose a generator $u$. With $\mu_K$ the ideal Möbius function, put
$
 V_X(z)=
   \sum_{\substack{(u,d)=1\\ |u|\le X}}^{\rm ideals}
       \frac{\mu_K((u))}{u^b}\,
                   T_{b,u^{-1}\bmod d,d}([\bar u]z).
                                                                    \tag{11}
$
The residue index in the old projector may be represented by any lift in $\mathcal O$. From the actual Fourier expansion the full coefficient of $V_X$ at $a$ is zero unless $a\equiv1\bmod d$, and otherwise equals
$
                  \frac{c_b}{a^b}\sum_{\substack{\mathfrak u\mid(a)\\
                                                  \mathrm N\mathfrak u\le X^2}}
                                                   \mu_K(\mathfrak u).
$
In particular (11) is independent of the choices of generators. For $0<|a|\le X$ only $a=1$ survives: the full divisor sum vanishes away from units, and for $d\ge3$ the only unit congruent to one is one. The divisor bound and a two-dimensional lattice count bound the complete tail in Fourier $\ell^1$ by $O_{b,d,\varepsilon}(X^{2-b+\varepsilon})$. Thus $V_X(0)\to c_b\ne0$. Normalize by $V_X(0)$ and precompose by $[-\bar k]$ for the test approximating $\bar e_k$. Its error in (9) is now
$
                     O_{b,d,\varepsilon}((1+\log N)^5 X^{2-b+\varepsilon}).
                                                                    \tag{12}
$
The normalized test has its values at torsion in exactly the same coordinate-field sense as (9). In (11) the old normalizing values at zero range over a fixed finite set in $F_d$. A common denominator for the coefficients of (11), including those fixed values, has logarithm $O_{b,d}(X^2\log(2X))$ by multiplying the norms of the ideals to the power $b$. At all complex conjugates the unnormalized value at zero is bounded independently of $X$, since $\sum |u|^{-b}<\infty$. Hence $h(V_X(0))\ll_{b,d}X^2\log(2X)$ as well. For example $b=16$ and $X=(1+\log N)^{2/5}$ give an error tending to zero in (12), with all these logarithmic costs $o(\log N)$. Constants in this choice can depend on fixed $k,d$. The actual degree of every term in its moving completed $Z$ is at most $b-1$ after taking the old projector.

Here are explicit finite-place costs for this version of (9). Fix $k\ne0$, $b,d$ as above and take $p$ outside their fixed bad set. Take $m$ large enough that $|k|X<\sqrt N$, or take $N=p$ with $p$ sufficiently large. At the marked place under $h_p\ge4$, an individual value of $T_{b,u^{-1}\bmod d,d}$ in the sum has valuation $\ge-(b-1)m$. Indeed its input $S=[-\bar u\bar k s]Q_m$ is nonzero, of order dividing $p^m$ on the étale line; it and its translates by the $d$-torsion have nonzero reduction. The rational connection functions in that formula are integral there for fixed $b$ and large $p$. The division identity with $l=1+dp^m$ gives $v_p Z(S)\ge-m$. Addition writes $Z(S+B)=Z(S)+Z(B)$ plus an integral rational slope for $B\ne0$. In the old projected sum the coefficient of $Z(S)^b$ is $\sum_{B\in E[d]}\overline{e_{u^{-1}}(B)}/(b!d^2)=0$. This proves the stated cost. The raw factor on all units is integral, while $(C_p^{\rm ax})^m/N$ has valuation $-4m$. Writing $Y^X_{p,m}$ for (9) with the normalized test (11), we obtain
$
            v_{\mathfrak p}(Y^X_{p,m})
                \ \ge\ -(b+3)m-O_{b,d}(X^2\log(2X)/\log p).          \tag{13}
$
This is a lower bound on the valuation; cancellation could improve it. The field containing $V_X(0)$ has fixed degree, which is essential in paying its inverse by the height estimate.

At the opposite place the valuation bound is stronger and is independent of the marked vanishing hypothesis:
$
      v_{\bar{\mathfrak p}}(Y^X_{p,m})
                  \ \ge\ -1-O_{b,d}(X^2\log(2X)/\log p).             \tag{14}
$
First $(C_p^{\rm ax})^m R_m(s^5)$ is integral by the native opposite-place bound for $m\ge2$. At fixed $b$ the value of $T_{b,a,d}$ at a point of the connected $p$-power line is integral for all large $p$. For the nonzero old translates use the ordinary sigma germ in the fixed differential and the rational connection formula as above. At the unshifted origin use the coefficient in the second variable of the ordinary theta quotient. In more detail let $t$ be an integral formal parameter, $\Sigma(t)$ the ordinary sigma with $\Sigma(t)/t$ an integral unit, and $t_w=\exp_{\widehat E}(w)$ the parameter of additive logarithm $w$. Then
$
              \frac{\Sigma(t+_{\widehat E}t_w)}
                   {\Sigma(t)\Sigma(t_w)}
$
has coefficients up to order $w^{b-1}$ in $t^{-1}\mathcal O^{\rm nr}[[t]]$ for $p>b+2$. Indeed the fixed-order changes of parameter there use only the first $b+2$ coefficients in characteristic zero, with factorials prime to large $p$. The pole in $t$ has coefficient independent of $w$, by setting $t=0$ in the numerator before division by $\Sigma(t)$. Thus for $b\ge2$ the indicated coefficient is integral in the entire formal disc. Its values at formal torsion agree with $F_b^c$ by the ordinary translated comparison for $Z$ and the rational connection coefficients. This also gives its value by continuation at the identity. All old places in these fixed data have been excluded. Consequently all terms of the unnormalized (11) are integral after the displayed common denominator is cleared.

For the average over $s$, pass to the completed maximal unramified base at $\bar{\mathfrak p}$. The ordinary connected formal group identifies there with the multiplicative group. The primitive connected $p^m$-torsion field is totally ramified of degree $e=\varphi(p^m)$, and inertia acts on the summands in (9) by the same index $s$ in both slots. The sum over units is the full trace, also when a summand has smaller orbit. The cyclotomic different exponent is $me-p^{m-1}$, so the trace of the integer ring is contained in $p^{m-1}$ of the unramified base. This follows equivalently by duality with the inverse different and the integrality of the normalized valuation on the base. After division by $p^m$ only the one unit of valuation in (14) is lost. Clearing the test coefficients and normalization in the fixed field gives the displayed general estimate. In particular when $m=1$, $p\to\infty$ and $X=(1+\log p)^{2/5}$, these arithmetic denominators are eventually prime to $p$, since their norms are $\exp(o(\log p))$.

The normalized fixed-field tests therefore approximate (1) at the stated accuracy, with explicit separate costs at its two places. The independently marked integrality of (10) can be used with them as well, after paying the fixed list of denominators appearing in each finite (11). Equations (2) and (9) concern the unmodified arithmetic array. Equations (7) and (8) give the exact coefficients for the stated regularization. A common limit of the raw arrays at all CM primes, or a comparison forcing finiteness of the usual primary group for infinitely many study primes, has not been deduced.


## 补证：同一个完整理想层表中的两普通方向

完整补证原稿见 [来源笔记](../notes/2026-12-09-both-ordinary-directions-in-the-same-fourier-table-and-the-full-slope-three-bound-on-the-etale-direction.md)。以下保留全部证明正文。

# Both ordinary directions in the same finite Fourier table, with the full slope-three bound on the étale direction

Let $E:y^2=x^3+225$ with $\Lambda=\Omega\mathcal O$ for $K=\mathbf Q(\delta)$, $\delta^2=-3$ and $\mathcal O=\mathcal O_K$. Keep $f=DG$ from the primitive conductor-$90$ character, the four copies of $J=-y/x$, and the original differential. Use $J(O)=0$, its constant Laurent coefficient. At a sufficiently large ordinary prime $p=\pi\rho$ write $\mathfrak p=(\pi)$ for the marked place and $\rho=\bar\pi$. In this embedding $E[\pi^\infty]$ is connected and $E[\rho^\infty]$ is étale. Write $h_p$ for the order of the original trivial-tame measure at its origin.

Take integral ideals prime to $90$, choosing once and for all generators of the prime ideals and multiplying them, with the same Frobenius normalization at the marked prime. For a resulting element $\lambda$ write $A_\lambda=\mathcal O/(\lambda)$, $P_\lambda=\Omega/\lambda$, $n_\lambda=\mathrm N(\lambda)$. We use
$$
 \epsilon_\lambda(x)=\exp(2\pi i\,\operatorname{Tr}_{K/\mathbf Q}
                                      (x/(\delta\lambda))),\qquad
 B_{g,\lambda}(a)=\frac1{n_\lambda}\sum_{b\in A_\lambda}
                 \epsilon_\lambda(-ab)\,g([b]P_\lambda).
$$
The inverse different $\delta^{-1}\mathcal O$ makes this a perfect additive pairing, also when the rational prime below a factor is inert. Define on the full finite ring
$$
 R_\lambda(z)=\sum_{\substack{a_0,\ldots,a_4\in A_\lambda\\
                                     a_0a_1a_2a_3a_4=z}}
                     B_{f,\lambda}(a_0)\prod_{i=1}^4 B_{J,\lambda}(a_i).
                                                                    \tag{1}
$$
These are algebraic numbers. Restriction of the index to a divisor of $\lambda$ gives exact pushforward, by finite Fourier orthogonality and compatibility of $P_\lambda$ and $\epsilon_\lambda$ under division by a CM factor. This applies jointly to all ideals. On one split prime ideal the ring is cyclic additively; its additive pairing only changes the primitive root from an initially chosen one. In (1), changing this root or the chosen point reindexes via a fifth power and preserves all indexwise bounds.

For $\lambda=\pi^m\rho^n\lambda'$ with $(\lambda',p)=1$, at every index and every $m\ge0$ one has
$$
 h_p\ge4\quad\Longrightarrow\quad
 v_{\mathfrak p}R_\lambda(z)\ \ge\
 \begin{cases}
 0 & n=0,\\
 -5 & n=1,\\
 -3n & n\ge2 .
 \end{cases}                                                       \tag{2}
$$
The bounds are uniform in the entire prime-to-$p$ ideal $\lambda'$. In particular the two mutually conjugate prime ideals over a given rational study prime may both occur to unbounded depth in this single system. The slope three cannot be decreased uniformly: taking $m=0,\lambda'=1$ recovers exactly the raw opposite-column comparison for the conjugate marking, with maximum negative valuation $3n+O_p(1)$ on at least one unit coset. This sharpness uses the [opposite-place measure and its nonzero positive moment](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md) and its [uniform fifth-power reindexing](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md); it is independent of finiteness of the usual primary group.

## The auxiliary ideals of residue characteristic different from the study prime

The unweighted CM traces of the two inputs are
$$
 \sum_{T\in E[\gamma]}g(z+T)=\kappa_g(\gamma)g([\gamma]z),\qquad
        \kappa_f(\gamma)=\chi(\gamma)^{-1}\gamma^2,\quad
        \kappa_J(\gamma)=\gamma .                                   \tag{3}
$$
Here $\chi$ is the inverse finite part of the primitive Hecke character. These formulas, including the constant-term convention at $O$, and the following crucial consequence at the original connected place were proved in [integral interpolation](../notes/2026-12-09-integral-interpolation-of-every-mixed-fourier-coefficient-from-the-native-condition-at-one-ordinary-prime.md), (3)–(5):
$$
           h_p\ge4\quad\Longrightarrow\quad
                   B_{f,\pi^m}*B_{J,\pi^m}^{*j}
                    \text{ integral at every index},\quad 0\le j\le4.
                                                                    \tag{4}
$$
The product here is multiplicative convolution of the additive Fourier arrays. For $m=0$ each array has its specified scalar value at $O$.

Write $A'=A_{\lambda'}$, $D=B_{f,\pi^m}$, $J_m=B_{J,\pi^m}$. Chinese remaindering gives independent point indices and additive phases on every local ideal factor. More explicitly for coprime $\lambda_1,\lambda_2$ write the point index as $b=\lambda_2b_1+\lambda_1b_2$, so the two points are $[b_i]P_{\lambda_i}$ and the two phases have the same reduced Fourier index $a_i=a\bmod\lambda_i$. The same argument applies by iteration. For a fixed index $a\in A'$ the connected column corresponding to any nonzero prime-to-$p$ shift of the old function is bounded integral provided that its reduction does not meet a pole. The bound follows by expanding the rational function on the formal disc in the integral Igusa parameter and taking its finite Fourier specialization. The $f$ shifts at all these points avoid its old poles. For $J$ the only exceptional shift is zero, contributing $J_m/n_{\lambda'}$ independently of $a$. This holds for $A'$ a product of arbitrary prime-ideal power rings, since the nonzero shifts have order prime to $90p$.

For every $\gamma\mid\lambda'$ summing the $f$ columns on the index ideal $(\gamma)\subset A'$ gives
$$
        (\mathrm N\gamma)^{-1}\kappa_f(\gamma)[\gamma]D.             \tag{5}
$$
Indeed the point sum is over $E[\gamma]$ by orthogonality, and then (3) applies. Here $[\gamma]$ is multiplicative pushforward on the connected index. On local ideal valuation strata use inclusion-exclusion in (5). A constant auxiliary factor in any slot lets us sum its index $w$ last. The constraint $cw=y'$ has, on $\mathcal O/\mathfrak l^e$, exactly $(\mathrm N\mathfrak l)^t$ solutions if $y'\in\mathfrak l^t$ and zero otherwise, where $t=\min(e,v_{\mathfrak l}(c))$. On $A'$ multiply these ordinary integers. With the other indices fixed, this count depends on the $f$ index only through its local valuations. Thus in the factors containing $J_m$ the $f$ column can be summed by (5), after which (4) applies. All other factors are integral. This proves the first line of (2) and allows an arbitrary prime-to-$p$ ideal, including higher residue degrees and both primes over another split rational prime.

## The Kloosterman sum for the second direction at the study prime

Now put $N=p^n$ with $n\ge1$. First take a unit in the $\rho$ index. Expand the finite transforms in this direction in their original **point** coordinates $b_i\bmod N$. Keep every connected index and every $A'$ index, as well as the product constraint on each. The scalar from summing the five étale Fourier indices is $N^{-5}$ times
$$
 {\rm Kl}(y;b)=
  \sum_{\substack{x_i\in(\mathbf Z/N)^\times\\\prod x_i=y}}
               e_N(-\textstyle\sum_i b_ix_i),\qquad p\nmid y,         \tag{6}
$$
where the choice of primitive $e_N$ incorporates the inverse-different factor. For $b\ne0$ in the point ring, the entire connected disc at $[b]P_{\rho^n}+[c]P_{\lambda'}$ avoids all the old poles of both inputs for every $c\in A'$. Indeed the first summand reduces with its exact nontrivial $p$-power order. It cannot cancel prime-to-$p$ old or auxiliary points. Every such Fourier column in $A'$ is therefore integral, its Fourier denominator being a $p$-unit.

Suppose first that each of the four $J$ slots has $b_i\ne0$. The $f$ slot is integral whether or not $b_0=0$. For $n\ge2$ the scalar (6) is divisible by $p^{2n}$ in the cyclotomic integer ring. To see this, if all five $b_i$ are multiples of $p^{n-1}$, the sum is $p^{4(n-1)}$ times the level-one sum, which suffices. Otherwise let $t<n-1$ be their minimum valuation. The sum is $p^{4t}$ times the sum at level $n-t$ with at least one unit input. At the last digits the critical equations in the four freely varying units force all $b_ix_i$ equal modulo $p$, hence all $b_i/p^t$ must be units for a nonzero reduced sum. With unit inputs and level $n-t\ge2$, the five-variable stationary formula gives a factor $p^{2(n-t)}$ times a signed integral sum of phases. For even levels this is the sum over the lifted stationary points; at odd levels the nonsingular four-variable finite Gaussian has determinant $5$ up to unit squares and contributes $p^2$ times a sign. This is precisely the prime-power sum used in the cited opposite comparison, with a unit change of the additive character. For $n=1$ integrality of (6) suffices. These terms of (1) therefore have the denominators in (2).

It remains essential to handle unshifted $J$ inputs, since they are the singular connected columns. Partition the $b_i$ in the four $J$ slots by the *exact* set of indices at which $b_i=0$. Pick one such index $i$. Eliminating $x_i$ from (6) gives the separate Ramanujan sums
$$
            {\rm Kl}(y;b)=\prod_{j\ne i} c_N(b_j),\qquad
            c_N(b)=p^{n-1}\big(p\mathbf1_{b=0}
                                     -\mathbf1_{p^{n-1}\mid b}\big).
                                                                    \tag{7}
$$
There is no remaining $y$-dependent phase. Keep the $f$ point input unrestricted. After removing the four factors $p^{n-1}$, its weighted $b_0$ sum is the difference of $p$ times the unshifted $f$ column and the sum of the $f$ columns over the whole $E[\rho]$. By (3) this difference, as a family of $A'$ columns, is
$$
          pD_a-\kappa_f(\rho)[\rho]D_{\rho^{-1}a}.                  \tag{8}
$$
Here $D_a$ denotes the unshifted (in the étale $p$-point variable) connected $f$ column at $a\in A'$. To check the index, in $f(\rho z+[\rho c]P_{\lambda'})$ replace $c$ by $\rho^{-1}c'$ in the phase at $a$. The factor $[\rho]$ on the connected Fourier index is by pushforward; $\rho$ is a unit there. The old labels in $\kappa_f(\rho)$ remain in (8).

If a slot with $b_i=0$ is expanded in its $A'$ point index, it gives $J_m/n_{\lambda'}$ plus a bounded integral column. All slots with $b_i\ne0$ are bounded as already proved. If at least one $J_m$ is used, sum its constant $A'$ index last. The count preceding (5) and (8) reduce the $f$ factor to an integral combination of translates of $D$. The unit substitution $a\mapsto\rho^{-1}a$ preserves all those valuation strata. Thus (4) applies to the *actual* $j$ singular factors in every term. Without a $J_m$ all columns were already integral. We have shown that after the scalar $p^{4(n-1)}$ in (7) no further integrality is lost. Including $N^{-5}$ gives lower bound $-n-4$, which is at least $-3n$ for $n\ge2$, and equals $-5$ for $n=1$. This proves (2) for every unit $y$, independently of the chosen $A'$ output.

## Nonunits and sharpness in the two independent depths

For $y=p^s y_0\ne0$, $s<n$, partition by the five exact valuations $t_i$ of the étale Fourier inputs; their sum is $s$. Removing $p^{t_i}$ from an index amounts to tracing its point input over $E[\rho^{t_i}]$. This multiplies the normalized column by $(\kappa_g(\rho)/p)^{t_i}$, and moves the other point variables by $[\rho^{t_i}]$. In detail the remaining étale point generator is $[\rho^{t_i}]P_{\rho^n}=P_{\rho^{n-t_i}}$. The residual additive character for $p^{t_i}a$ consequently introduces the unit $\pi^{t_i}$ multiplying $a$ in the smaller étale index, since $p^{t_i}=\rho^{t_i}\pi^{t_i}$. The changes on the connected and auxiliary indices are likewise multiplications by units. In a multiplicative convolution these changes only reindex the output by the product of the slot scalars. Push all the unit étale inputs from depth $n-t_i$ to depth $n-s$ to impose their product constraint. Pushforward on units is exact between these positive depths, since all lifts of a unit are units. Each list is therefore a reindexed unit coefficient already bounded above, times the indicated scalar of valuation $-s$. For $n-s\ge2$ the loss is at most $s+3(n-s)\le3n$, and for $n-s=1$ it is $s+5=n+4\le3n$ if $n\ge2$. The remaining zero output follows by subtraction: the sum over all étale indices is exactly the $n=0$ table with the other outputs specified. This proves (2) as claimed.

The native fourth-order condition can still be recovered by uniform boundedness in $m$ at any **fixed** étale depth, when the other auxiliary levels are fixed. For instance with $\lambda'=1$, summing all unit étale outputs gives exactly
$$
 \left(1-\frac{\kappa_f(\rho)}p[\rho]\right)
 \left(1-\frac{\kappa_J(\rho)}p[\rho]\right)^4 (D*J_m^{*4}).        \tag{9}
$$
At the only possible pole, the inverse first-power character, the two Euler terms evaluate to $1-\chi(\rho)^{-1}/\pi$ and $1-1/p$. Both are nonzero. Thus if $h_p<4$, the family of sums (9) is unbounded in the connected depth $m$. Since there are only finitely many outputs at fixed $n$, they cannot all be bounded. Equivalently one may sum all étale indices to recover the original table with no Euler operator. This argument does not confuse the negative valuation of an Euler factor with a zero.

Under the fourth-order condition, formula (2) controls the same algebraic table in *every* prime-to-old ideal direction, including both primes above the study prime. It permits étale growth of exactly the slope already present for the opposite pure tower. Extending it to an archimedean distribution that identifies the native unsmoothed low coefficients is a further assertion.
