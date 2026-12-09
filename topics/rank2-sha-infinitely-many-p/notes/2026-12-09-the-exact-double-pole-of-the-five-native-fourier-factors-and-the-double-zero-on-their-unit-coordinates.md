# The exact double pole of the five native Fourier factors and the double zero on their unit coordinates

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $M=90$, $\Lambda=\Omega\mathcal O_K$ and $A_\Lambda=\mathrm{area}(\Lambda)/\pi$. Use $\chi=\eta^{-1}$, the inverse finite part of the primitive CM character of this curve, extended by zero on the nonunits modulo $90$. Thus $\bar\psi((x))=\chi(x)\bar x$ and $\chi(v)=v$ for $v\in\mu_6$. In particular the value of $\bar\psi$ is independent of the generator. We use the two genuinely transposed functions $H,L$ of [the opposite ordinary comparison](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), equations (4) and (5). The original finite coefficient has one $H$ factor and four $L$ factors. All coefficients and normalizations below retain these multiplicities.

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
Complex conjugation permutes the ideals and takes $\bar\psi$ to $\psi$. This gives the original rational $L(E,w)$, including its bad factors. The unique ideal over three has norm three. The class number formula gives $\operatorname{res}_{1}\zeta_K=\pi/(3\sqrt3)$; put $r=(2/3)\operatorname{res}_{1}\zeta_K$. By [the original strict central certificate](2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md), $L(E,1)=L'(E,1)=0$ and $L''(E,1)>0$. Consequently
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
