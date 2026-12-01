# The supersingular minus quadratic coefficient from the full Fricke-paired array of endpoint values

**已证明。** 对每个充分大的 $p\equiv3\bmod8$，原 $E_{137}$ 负号 $p$ 进 $L$ 函数至次数 $p$ 的全部剩余系数，由同一个权 $p+1$ 的 Gaussian 模形式在导子 $137p^2$ 的端点值恢复。全部 $137$ 属标记和野分歧标记保留。Fricke 对合使中央临界值在每一对标记上精确抵消。相应端点差逐对整除 $p^2$。其一阶加权和读原负号二次系数，给通常 $\Sha[p^\infty]$ 有限的另一充分条件。指定加权和在无穷多个研究素数为单位仍待证明。

Let $d=137$, $N=32$, $M=dp^2$, $h=(p-1)/2$, $n=2h$, and $F=\theta(\psi_1^p)$. Work throughout with the fixed real signed symbol $\Phi_F^+$ of [the full Steinberg comparison](R1082-the-supersingular-steinberg-symbol-of-the-full-wild-circle-and-the-original-plus-second-coefficient.md). Its exact period is $\Omega_F^+=-4L(F,1)$ by [the critical-pair formula](R1082-two-critical-values-on-one-supersingular-gaussian-eigenform-detect-the-original-plus-quadratic-coefficient.md). Write $\phi^+$ for the real symbol of $E_1$, divided by its least positive real period $\beta$, and $D_{a,m}$ for the path from $\infty$ to $a/m$. We use $T=[1+p]-1$. For $u\in\mathbf Z_p^\times$ set
$$
 e(u)=\log\langle u\rangle/\log(1+p),\qquad
 A=(1+p)^h .
$$
Take an integer $k$ with $2k\equiv e(N)\bmod p^2$. For $a$ prime to $dp$, let $r(a)$ be the unique integer in $[-h,h]$ congruent to $e(a)+k\bmod p$. For $u$ prime to $dp$ define the second digit $s(u)\in\mathbf F_p$ by
$$
 e(u)+k\equiv r(u)+p\,s(u)\pmod {p^2}.
$$
The first digit factors through the units modulo $p^2$, the pair through the units modulo $p^3$. No choice of representative of a cusp changes these labels.

## The high endpoint rows and the division

Define the rational numbers
$$
 Y_r=\sum_{\substack{a\bmod M,\ (a,M)=1\\r(a)=r}}
       \chi_d(a)\Phi_F^+(D_{a,M},Y^n),\qquad
 C_r=\sum_{\substack{a\bmod M,\ (a,M)=1\\r(a)=r}}
       \chi_d(a)\chi_{-p}(a)\Phi_F^+(D_{a,M},(MX-aY)^hY^h).
$$
Capital $Y$ inside the symbol is the second polynomial variable. These sums are integral at $p$. Put
$$
 B_r=\frac{A^{-r}Y_{-r}-A^rY_r}{p^2}.
$$
We claim that every $B_r$ is integral at $p$ and, in $\mathbf F_p$,
$$
 B_r=2h\,U_r,\qquad
 U_r=\sum_{\substack{u\bmod dp^3,\ (u,dp)=1\\r(u)=r}}
     \chi_d(u)s(u)\phi^+(D_{u,dp^3}).
 \tag{1}
$$

On each path in row $r$ use the degree-$n$ polynomial
$$
 P_{a,r}=
 \frac{(-1)^h\chi_{-p}(a)(MX-aY)^hY^h-A^{r-k}Y^n}{p^2}.
$$
The nonconstant terms of $(MX-aY)^h$ have a factor $M$. Its constant term after the indicated sign and character is $a^h/\chi_{-p}(a)$. This equals $A^{e(a)}$ in $\mathbf Z_p$ since $\omega(a)^h=\chi_{-p}(a)$, where $\omega$ is the Teichmüller lift. Thus all coefficients belong to $\mathbf Z_{(p)}$. In particular even the possible negative powers of $A$ have denominator prime to $p$. Changing $a$ by $M$ translates the polynomial with its path.

The evaluation at the infinity kernel $(1,0)$ is zero. At $(-b,1)$ put $u=a+Mb$. The numerator has value $A^{e(u)}-A^{r-k}$. Since $e(u)=r-k+ps(u)\bmod p^2$, division by $p^2$ gives $h s(u)\bmod p$. The $p$ finite kernels in the Steinberg formula carry the path to $D_{u,dp^3}$, and $u$ runs over every lift. Applied to the integral polynomial before reduction this proves
$$
 \frac{(-1)^h C_r-A^{r-k}Y_r}{p^2}=hU_r\bmod p .
 \tag{2}
$$

We next verify two exact symmetries with the orientations and periods in this comparison. For $m=M$ or $dp^3$ and units $a\bmod m$ take $a'$ with $Naa'\equiv-1\bmod m$. The matrix
$$
 g=\begin{pmatrix}Na'&(-Naa'-1)/m\\Nm&-Na\end{pmatrix}
$$
has determinant $N$ and lies in $\Gamma_0(N)W_N$, since multiplication by $W_N^{-1}$ for $W_N=\left(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\right)$ gives the integral determinant-one matrix with rows $((Naa'+1)/m,a')$ and $(Na,m)$. It reverses the indicated pair of cusp paths and satisfies $mgz-a'=-1/(N(mz-a))$. If the even-weight form has weight $2h+2$ and Fricke sign $w_N$, changing variable gives
$$
 I_{a',h}=-w_N(-1)^h I_{a,h},\qquad
 I_{a,j}=2\pi i\int_{\infty}^{a/m}F(z)(mz-a)^j\,dz .
$$
The factor $N^h$ from the transformed differential cancels $N^{-h}$ from the polynomial, and reversal contributes the preceding minus sign. On $F$ the root number is $+1$ as established by the nonzero central calibration at $d=1$, so $w_N=(-1)^{h+1}$. On $E_1$ the analogous formula with $h=0$ has $w_N=-1$ since $L(E_1,1)\ne0$. In both cases the central integral is unchanged. Negating $a$ preserves its row and commutes with $a\mapsto a'$; summing therefore gives the same identities using the plus sign on paths and polynomials. The tame factor $\chi_d(-N)=1$ and the ramified factor $\chi_{-p}(-N)=1$ since $p=3\bmod8$. Hence $C_{-r}=C_r$ in characteristic zero. For the lower curve, $e(u')+k=-(e(u)+k)\bmod p^2$, so both centered digits change sign and $U_{-r}=-U_r$. Subtracting (2) in rows $r,-r$ and using $A^k=1\bmod p$ gives (1).

## Reconstruction of the signed measure

Let $\Theta_3^{(d)}$ be the full low modular symbol element at $dp^3$ in the indicated generator, as in the Steinberg comparison. Its exact Artin translation is $\chi_d(p)^3[d]\Theta_3(E_d)$, where $[d]=(1+T)^{e(d)}$. Pollack–Rubin, §7 (11), at every order-$p^2$ character gives equality of $\Theta_3(E_d)$ with $\Phi_p(1+T)L^-_{E_d}(T)$ at that character; the sign $(-1)^{2/2+1}$ is positive. Their difference in the integral group ring is divisible by the monic $\Phi_{p^2}(1+T)$, by division and evaluation at a primitive root. This factor reduces to $T^{p^2-p}$. Also $T^2$ divides $L^-_{E_d}$ in $\mathbf Z_p[[T]]$. Indeed exactly as in the plus comparison the two rational points restrict to the minus condition (the ground local points satisfy both signs), global restriction is injective, and the order of the characteristic power series is at least the rank of the coinvariants. The main conjecture is Pollack–Rubin, Theorem 7.3.

Modulo $p,T^{2p}$, let $\mathcal A=(1+T)^k\Theta_3^{(d)}$. It is divisible by $T^{p+1}$. Its image in $\mathbf F_p[C_p]$ vanishes. Since the $p$ powers $(1+T)^r$ for $-h\le r\le h$ form a basis there, the low mass in every row separately vanishes:
$$
 \sum_{r(u)=r}\chi_d(u)\phi^+(D_{u,dp^3})=0\bmod p .
$$
Use the same (signed, possibly negative) representative $r$ throughout the expansion. The identity $(1+T)^{ps}=1+sT^p\bmod(p,T^{2p})$ and the vanishing of every row mass yield $\mathcal A=T^p\sum_r(1+T)^rU_r\bmod(p,T^{2p})$. Since $p^2-p\ge2p$, division by $T^{p-1}$ gives the entire endpoint identity
$$
 \boxed{\quad L^-_{E_d}(T)=
 \frac{\chi_d(p)}{2h}\,
 (1+T)^{-k-e(d)}T\sum_{r=-h}^h (1+T)^r B_r
 \pmod{p,T^{p+1}}.\quad}
 \tag{3}
$$
Here the $k$ in the exponent is the chosen integer half-logarithm. In particular $B_{-r}=-B_r$ exactly, and
$$
 [T^2] L^-_{E_{137}}=
       \frac{\chi_{137}(p)}{2h}\sum_{r=-h}^h r B_r \pmod p .
 \tag{4}
$$
Every factor in this congruence is on the fixed 32 level with all $137$ labels. A nonzero residue forces the usual Selmer corank to be exactly two by the same signed main conjecture and restriction, and implies the finiteness of the whole usual $\Sha(E_{137}/\mathbf Q)[p^\infty]$.

## Endpoint values on all primitive lower characters

Write $\eta(1+p)=\zeta_p$, trivial on Teichmüller units. The finite Fourier inversion uses all $p$ characters, with their exact common denominator:
$$
 Y_r=\frac1p\sum_{j=0}^{p-1}\zeta_p^{-j(r-k)}
              S_0(M,\chi_d\eta^j).
$$
For $j\ne0$, $\xi=\chi_d\eta^j$ is primitive modulo $M$ and
$$
 S_0(M,\xi)=\tau(\xi)L(F,\bar\xi,1)/\Omega_F^+
           =-N^h\bar\xi(-N)\,
    \frac{i^n n!M^n\tau(\bar\xi)L(F,\xi,p)}{(2\pi)^n\Omega_F^+}.
$$
For the second equality the same matrix $g$ exchanges the $0$ and $n$ integrals, with $I_{a',n}=-w_N N^{-h}I_{a,0}$; in this ray $w_N=1$. These right endpoint Euler products converge absolutely and are nonzero. The remaining, imprimitive, term is
$$
 S_0(dp^2,\chi_d)=-(p-1)p^{p-1} S_0(d,\chi_d).
$$
Indeed the additive transform at $p^2$ is zero unless the Fourier index is divisible by $p$, is $-p$ at valuation one, and is $p(p-1)$ at valuation at least two. The first nonzero case has zero Hecke coefficient since $a_p(F)=0$, and $a_{p^2m}(F)=-p^p a_m(F)$ for every $m$ by the same recurrence. The tame character on $p^2$ is one. This proves the expression via Mellin integration and continuation. Formula (3) takes the indicated integral differences of the complete Fourier inverses. Nonvanishing of the individual products does not determine the valuation of (4).

Sources: [Pollack–Rubin, *The main conjecture for CM elliptic curves at supersingular primes*, Annals of Mathematics 159 (2004), §7, (11) and Theorem 7.3](https://arxiv.org/pdf/math/0509604).
