# Two critical values on one supersingular Gaussian eigenform detect the original plus quadratic coefficient

**已证明。** 对每个充分大的 $p\equiv3\bmod 8$，原 $E_{137}$ 正号二阶剩余有两个临界 $L$ 值的精确表达式。两者来自同一权 $p+1$ 的 Gaussian 本征形式，用同一个真正号周期。分子整除 $p^2$ 源于各条中央路径的一个整多项式。在 $(137/p)=+1$ 子列该分子在特征零中严格非零。其估价恰为二时原通常 $\Sha[p^\infty]$ 有限；在无穷多个 $p$ 证明这个估价仍为待解问题。

Use the full Steinberg-symbol comparison for $f=\theta(\psi_1)$ and $F=\theta(\psi_1^p)$ at level 32, and put $d=137$, $h=(p-1)/2$, $n=2h$, $m=dp$. Keep the oriented path $D_{a,M}$ from $\infty$ to $a/M$. Use the plus half-sum with $J=\mathrm{diag}(-1,1)$ acting on both paths and polynomials. For a character $\chi$ at modulus $M$ satisfying $\chi(-1)=(-1)^j$ put
$$
 S_j(M,\chi)=\sum_{a\in(\mathbf Z/M)^\times}
      \chi(a)\Phi_F^+(D_{a,M},(MX-aY)^jY^{n-j}).
$$
On this sum the half-sum leaves the holomorphic symbol itself. Our analytic convention for that symbol is integration against $2\pi iF(z)\,dz$, evaluating the polynomial at $(z,1)$, followed by division by its real signed period $\Omega_F^+$.

### The real signed period with exact residual calibration

One can take $\Omega_F^+=-4L(F,1)$, including its sign. In the preceding Steinberg comparison the residual value at $D_{0,1},Y^n$ is $\sum_{b\bmod p}\phi^+(D_{b,p})=-\phi^+(D_{0,1})=-1/4$ by $T_p f=0$. Therefore the primitive comparison symbol can be rescaled to have this value *exactly*, by a rational $p$-unit congruent to one. Its value on that path is $L(F,1)/\Omega_F^+$, which proves the claim, as well as the nonvanishing of $L(F,1)$. Equivalently, the right endpoint $L(F,p)$ has absolutely convergent nonzero Euler product, and the functional equation gives $L(F,1)\ne0$. The root sign of $F$ is $+1$ for the primes in question: the tame $d=1$ minus calibration in the Steinberg comparison gives a nonzero central value of $F$ at every sufficiently large $p\equiv3\bmod8$, using the pure 2-Selmer calculation for $E_p$ alone. This use of $d=1$ has no condition on $(137/p)$. The coprime quadratic twist by $\chi_d$ has the same sign since $\chi_d(-32)=1$. Thus $L(F,1)>0$, $L(F\otimes\chi_d,1)>0$. These last inequalities also follow by the functional equations from the strictly positive right endpoint products. For any good prime the two complex conjugate unitary Satake roots give a positive Euler factor there, and the dyadic local factor is one.

### An integral square on each of the real conductor-$dp$ paths

Write $\lambda_p(u)=(u^{p-1}-1)/(p(p-1))\bmod p$ for $p$-adic units. It gives the logarithm of the principal unit in $C_2$ modulo $p$ for the generator $1+p$. For each original path take the actual degree-$p-1$ coefficient polynomial
$$
 B_a(X,Y)=\left\{\,\frac{(mX-aY)^h-(-1)^h\chi_{-p}(a)Y^h}{p}\,\right\}^2 .
$$
Every coefficient inside braces is integral: $m=dp$ and $a^h\equiv\chi_{-p}(a)\bmod p$. In particular it is legitimate to evaluate $B_a$ in the actual primitive $p$-integral symbol before reducing. Under any integer translation changing the representative $a$, the path and polynomial transform together. Put
$$
 U_p=\sum_{a\in(\mathbf Z/m)^\times}\chi_d(a)
          \Phi_F^+(D_{a,m},B_a)\in\mathbf Z_p\cap\mathbf Q .
$$
At the infinity kernel $(1,0)$ the value is $(m^h/p)^2=0\bmod p$ for $p\ge7$. At the other $p$ kernels $(-b,1)$ set $u=a+mb$. On this fiber $\chi_{-p}(a)=\chi_{-p}(u)$. Squaring $u^h/\chi_{-p}(u)$ gives $u^{p-1}$, so
$$
 (u^h/\chi_{-p}(u)-1)/p=h\lambda_p(u)\pmod p,\qquad
 B_a(-b,1)=h^2\lambda_p(u)^2\pmod p.
$$
The residual symbol comparison therefore yields exactly
$$
 U_p=h^2\sum_{u\in(\mathbf Z/dp^2)^\times}
             \chi_d(u)\lambda_p(u)^2\phi^+(D_{u,dp^2})\pmod p .
$$
To extract the binomial coefficient, the constant and linear moments vanish by the rank-two signed Selmer comparison, with the period and sign of Pollack–Rubin (10). More explicitly the complete twist identity at $t=2$ in the preceding result is $\Theta_2^{(d)}=[d]_2\Theta_2(E_d)$, and reduction of the latter agrees with $-L^+_{E_d}$ up to the norm $T^{p-1}$. Since its first two coefficients vanish, multiplication by $[d]_2$ has no effect in degree two. The identity $\lambda^2=2\binom{\lambda}{2}+\lambda$ gives
$$
 U_p=-2h^2[T^2] L^+_{E_d}\pmod p .
$$
This step uses every tame and wild label in the low symbol and only the conductor-$dp$ paths in the high symbol.

### Two critical values and their signs

In characteristic zero the same square gives
$$
 p^2 U_p=S_n(m,\chi_d)+S_0(m,\chi_d)
             -2(-1)^h S_h(m,\chi_d\chi_{-p}),
$$
where the first two characters are imprimitive at $p$. To compare with *primitive* critical values, write $s=j+1$ and set $C_F(j)=i^j j!/((2\pi)^j\Omega_F^+)$. For primitive $\chi$ of conductor $M$ one has
$$
 S_j(M,\chi)=C_F(j) M^j\tau(\chi)L(F,\bar\chi,s).
$$
Indeed on the vertical path $z=a/M+iy$ the factor $(Mz-a)^j$ is $(iMy)^j$. Mellin integration and the primitive finite Fourier transform give the formula (equivalently Mellin continuation from the region of convergence). For $\chi_d$ used at $m=dp$ the additive sum in the $\ell$th Fourier coefficient is $\tau(\chi_d)\chi_d(p)\chi_d(\ell)(p\,1_{p\mid\ell}-1)$. The $p$-Euler polynomial of $F\otimes\chi_d$ is $1+p^{p-2s}$ because $a_p(F)=0$. The partial Dirichlet series on multiples of $p$ is therefore $-p^{p-2s}L(F,\chi_d,s)$. Together with the scale $m^j/d^j=p^j$, these facts give
$$
 S_j(dp,\chi_d)=-\chi_d(p)(p^j+p^{n-j})S_j(d,\chi_d).
$$
In particular both endpoints have the same factor. The functional equation of weight $p+1$, level $32d^2$, sign $+1$ gives
$$
 S_n(d,\chi_d)=i^n32^{-h} S_0(d,\chi_d)=-32^{-h}S_0(d,\chi_d).
$$
Consequently the full numerator has just two terms:
$$
 p^2U_p=-\chi_d(p)(1+p^{p-1})(1-32^{-h})S_0(d,\chi_d)
                   +2 S_h(dp,\chi_d\chi_{-p}).
$$
The first one is explicit in an absolutely convergent ratio,
$$
 S_0(d,\chi_d)=-\frac{\sqrt d\,d^{p-1}}4
                \frac{L(F,\chi_d,p)}{L(F,p)}<0 .
$$
For the second use the positive-frequency Gauss sum $\tau(\chi_{-dp})=i\sqrt{dp}$. As $h=1\bmod4$ and $\Omega_F^+<0$, one has
$$
 S_h(dp,\chi_d\chi_{-p})
 =-\frac{(dp)^h h!\sqrt{dp}}{(2\pi)^h\Omega_F^+}
       L(F,\chi_{-dp},h+1)\ \ge 0 .
$$
The last sign is the nonnegativity of the central value of a cuspidal $\mathrm{GL}_2$ representation with trivial central character in unitary normalization. On the positive-density ray $\chi_d(p)=+1$, the first term in $p^2U_p$ is strictly positive, and the second is nonnegative. Thus the rational numerator there is strictly positive. On every ray in the statement its $p$-adic valuation is at least two, and it has valuation exactly two if and only if the original plus quadratic coefficient is a unit. Its strict real positivity does not bound that valuation from above.

Sources: [the full supersingular Steinberg-symbol comparison](R1082-the-supersingular-steinberg-symbol-of-the-full-wild-circle-and-the-original-plus-second-coefficient.md); [Pollack–Rubin, §7, (10), Theorem 7.3, and Lemma 8.3](https://arxiv.org/pdf/math/0509604); [Lapid–Rallis, *On the nonnegativity of L(1/2, π) for SO(2n+1)*, Annals of Mathematics 157 (2003), Theorem 1 and the $\mathrm{GL}_2$ case on p. 892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf).
