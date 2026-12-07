# The two original minus-seven central period rows as single unary theta coefficients

Put $\delta=\sqrt{-7}$ with positive imaginary part, $K=\mathbf Q(\delta)$, $f=2024$. Write $\epsilon=0,1$ for the [original quadratic twists](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) by $506,-506$. Define
$$
 \chi_\epsilon(m)=\left(\frac{(-1)^\epsilon2}{m}\right)
 \left(\frac{m}{11}\right)\left(\frac{m}{23}\right),\qquad
 F_\epsilon(z)=\sum_{m\in\mathbf Z}\chi_\epsilon(m)m^\epsilon e^{2\pi i m^2z},
 \qquad w=\epsilon+\tfrac12.                                      \tag{1}
$$
Extend the character by zero off the units modulo $f$. Put $b=33151307$, $\tau=(b+\delta)/(8f^2)$. Its quadratic equation $4f^2\tau^2-b\tau+(b^2+7)/(16f^2)=0$ is primitive of discriminant $-7$.

For the complete weight-one mass $M$ of the indicated signed divisor let $\mathcal R_n$ be its covariant $n$th derivative at zero divided by $n!$. For every sufficiently large inert prime, take $n=p+1$ on the positive twist and $n=p$ on the negative one. With $j=(n-\epsilon)/2$ one has
$$
 v_p(\mathcal R_n)=2v_p([u^j]F_{\epsilon,\mathrm{alg}}(u))-1.        \tag{2}
$$
Here the unary form is expanded in the square-root Honda Hodge frame on the genuine marked deformation at $\tau$. The [Honda period calculation](2026-12-07-the-honda-period-rows-and-an-exact-first-shell-root-of-the-original-normal-mass.md) identifies the valuation on the left with that of $m_{p+1,+}$ or $m_{p,-}$, since $m_{0,+}=0$. Valuation at zero means infinity. Below we prove a characteristic-zero identity in *every* positive-sign weight and a Fricke identity which removes the restriction to a single Frobenius conjugacy class.

## The split dyadic conductor

Use [Rodríguez Villegas and Yang, Duke Math. J. 98 (1999), Lemma 2.1 and Theorem 2.4](https://frvillegas.github.io/pdf/frv-S0012-7094-99-09817-4.pdf#page=14). Use the general Theorem 2.4, since the later odd-conductor specialization does not cover the present twists. The Hecke character $\psi$ is the canonical elliptic character twisted by $\chi_\epsilon\circ N$. All of $2,11,23$ split in $K$; the conductor of the quadratic character on $\mathbf Q$ is $f$ and the dyadic exponent is three. Lemma 2.1 gives positive sign for $n\equiv\epsilon\bmod2$ in the $(2n+1)$st power.

Take the norm $\alpha=4/7=N(2/\delta)$ in their local sign and conductor conditions, with the sole ideal class represented by $\mathcal O_K$. At a split place the two epsilon factors multiply to the character at $-1$, canceled by the character at $\delta=(x,-x)$. At an inert finite place the character is unramified and both the different and $2\delta$ are units; Lemma 2.1 gives one. At infinity $i^{2n+1}$ cancels the character at $\delta$; the global sign gives the remaining factor one at $7$. The conductor condition follows from $\alpha/4=1/7$. The additive-conductor integers are $n_2=-2$ and $n_v=0$ elsewhere. At $7$ the multiplier $\delta\alpha/4=-1/\delta$ cancels the inverse-different conductor. Thus their (2.1) gives $\mathfrak l=(4f)$. The integer $b$ squares to $-7$ modulo $16f^2$ and equals $3,2,4$ modulo $8,11,23$ respectively. Use the corresponding local square roots in their (2.2).

Put $x=m/(4f)$ in their (2.3). Its supports at $2,11,23$ require $m$ to be a unit. The three additive Gauss coefficients are $mx_\ell^3/(7f)$, with remaining units after removing the conductor equal respectively to $1,8,1$ times $m$ modulo $8,11,23$. Indeed $3^3/(7\cdot253)=1\bmod8$, $2^3/(7\cdot184)=8\bmod11$, and $4^3/(7\cdot88)=1\bmod23$. With the minus sign of the finite additive characters, the normalized dyadic Gauss factors are $1,-i$ for $\chi_8,\chi_{-8}$, times their respective values at $m$; this follows by summing the four odd residues. At the two odd primes the factors are $+i,-i$ times the Legendre symbols in (1). The constant phase drops out of the absolute square. The archimedean lattice change contributes $(4f)^{-n}$ and takes their CM argument $-\delta^2\alpha(b+\delta)/2$ to $\tau$.

Write $\delta_w=(2\pi i)^{-1}(\partial_z+w/(z-\bar z))$, raising the weight by two at each iteration. The normalized individual Hermite polynomials have exponential generating series $\exp(mt-t^2/(16\pi\operatorname{Im}z))$. Applying $\delta_{n+1/2}$ to the index-$n$ term times its Fourier exponential gives the index-$n+2$ term, and the starting terms are $1,m$. Thus the resulting Hermite theta of index $n=2j+\epsilon$ is precisely $\delta_w^jF_\epsilon$. In Theorem 2.4, $s=t=1$, $|\Delta^3\alpha^2|=112$, and $N\mathfrak l=4f$. Their constant before lattice rescaling is $\sqrt2\pi\,112^{(2n+1)/4}(4\pi)^n/(4f\sqrt7\,n!)$. Including $(4f)^{-2n}$ gives
$$
 L(\psi^{2n+1},n+1)=
 \frac{\pi^{n+1}7^{(2n+1)/4}}{\sqrt{14}\,f^{2n+1}n!}
       |(\delta_w^j F_\epsilon)(\tau)|^2.                            \tag{3}
$$

## The original divisor and algebraic periods

Choose a period $\Omega$ generating the lattice of an algebraic rational invariant differential of the original curve over $\mathcal O_K$. Thus $\bar\Omega/\Omega=\pm1$. At $\tau$ choose an algebraic differential with lattice $\Omega_\tau(\mathbf Z+\tau\mathbf Z)$. The ratio $\Omega_\tau/\Omega$ is algebraic: the unscaled lattices are commensurable over $K$, and the isogeny between the algebraic CM curves scales their algebraic differentials algebraically. Fix a square-root frame and set
$$
          Z_j=(2\pi i/\Omega_\tau)^{w+2j}(\delta_w^jF_\epsilon)(\tau).
$$
All $Z_j$ lie in one fixed number field. For details, take a fixed fine level trivializing the quotient multiplier of $F_\epsilon/\vartheta^{2w}$, where $\vartheta=\sum_m e^{2\pi i m^2z}$. Its square $\vartheta^2$ is an algebraic weight-one form by the Fourier expansion, and its value at $\tau$ is nonzero by Jacobi's product. The quotient is an algebraic modular function there. Adjoin the fixed square root, the level coordinates and CM marking. Algebraic Gauss–Manin raising at the complementary CM line computes the Maass–Shimura derivatives; on the square-root frame take half of the logarithmic connection on its square. The horizontal jets at this algebraic point involve only field operations and rational Taylor coefficients of the connection. Thus the field works simultaneously for all $j$. The initial algebraic germs and CM splitting are integral away from a fixed finite set.

Use the actual function $\Phi$ of divisor $\sum_v\chi(v)[vT]$, $T=\Omega/(f\delta)$, where $\chi(v)=(\frac{v\bmod\delta}{7})\chi_\epsilon(Nv)$. Its logarithmic differential is the sum of $\chi(v)E_1^*(z-vT)\,dz$. Indeed the residues agree and the periods are imaginary. For the latter fact the real part of the completed zeta expression is the differential of the logarithm of the norm of the reduced theta section, with the curvature contribution canceled by $\sum_v\chi(v)=0$. A holomorphic differential on a compact complex torus with imaginary periods is zero.

Set $A_\Lambda=\operatorname{area}(\mathbf C/\Omega\mathcal O_K)/\pi=|\Omega|^2\sqrt7/(2\pi)$. [Tsuji, Theorem 1.4 and Proposition 1.7](https://swc-math.github.io/notes/files/DLSTsuji1.pdf#page=3) with $(k,j')=(n+1,n)$ give exactly $n!A_\Lambda^{-n}$ times the analytically continued lattice sum of $\bar z^n/z^{n+1}$ in the $dz$ frame. One may apply the theorem with the $5$-smoothing first: its factor on the complete signed array is $25-5\chi(5)\ne0$ since $k-j'=1$. Dividing removes the smoothing also in this small weight difference. The sign from $-vT$ is minus in every weight. Summing over all residue classes gives all $\beta\in\mathcal O_K$ prime to $(f\delta)$; each principal ideal occurs twice with the same summand because $\chi(-1)=-1$. The resulting ideal sum is $L(\bar\psi^{2n+1},n+1)=L(\psi^{2n+1},n+1)$ by conjugating ideals. This gives in the indicated frame
$$
 \mathcal R_n=-2 A_\Lambda^{-n}\frac{\bar T^n}{T^{n+1}}L(\bar\psi^{2n+1},n+1)
 =-2f\delta\,(-1)^n(2\pi/\sqrt7)^n\Omega^{-2n-1}L(\bar\psi^{2n+1},n+1).
$$
Combining with (3) yields the exact identity
$$
 n!\mathcal R_n=
 -\frac{\delta\,7^{1/4}}{\sqrt{14}}\frac{|\Omega_\tau|}{\Omega}
 \left(-\frac{|\Omega_\tau|^2}{2f^2\Omega^2}\right)^n Z_j\bar Z_j.  \tag{4}
$$
The fixed period ratios in (4) are algebraic by the period comparison above. Changing to the normalized Honda horizontal frame multiplies the central raised value by a unit times a unit to its $n$th power at good large primes, since the Hodge and complementary lines at the CM point agree integrally. In particular at any unramified place having Frobenius complex conjugation the valuation of a nonzero $n!\mathcal R_n$ is even, including for arbitrarily large $n$.

## Fricke comparison at every large inert prime

There is a stronger assertion which removes the Frobenius-class restriction. Put $N=4f^2$, $C=(b^2+7)/(4N)=16767191$, $r=1138$, $s=1125$. Then
$$
 Nr^2-brs+Cs^2=1,\qquad
 \gamma=\begin{pmatrix}Cs-br&-r\\ Nr&s\end{pmatrix}\in\Gamma_0(N),
 \qquad \gamma(-1/(N\tau))=-\bar\tau.                               \tag{5}
$$
Indeed $N\tau\bar\tau=C$ and $N(\tau+\bar\tau)=b$. Consequently $J=2f(s\tau-r)\in K$ has absolute value one.

For the Fourier kernel $e^{-2\pi ixy}$, the transform of $x^\epsilon e^{-\pi A x^2}$ is $A^{-1/2}(-iy/A)^\epsilon e^{-\pi y^2/A}$. Take $A=i/(2f^2z)$, split into residue classes modulo $f$, and use the primitive quadratic Gauss sums $i^\epsilon\sqrt f\,\chi_\epsilon(m)$. Poisson summation gives $F_\epsilon(-1/(Nz))=(-2ifz)^wF_\epsilon(z)$ exactly. The unary-theta multiplier of $\gamma$ on $(Nrz+s)^w$ is $-1$ for both weights: $s\equiv1\bmod4$, $\chi_\epsilon(s)=1$ since $s$ has squareclass $5$, and $(Nr/s)=(13/1125)=-1$. This uses the usual theta multiplier with nebentypus $\chi_\epsilon(\cdot)(-1/\cdot)^\epsilon$. The square roots compose with the displayed branches since $\tau,s-r/\tau$ and their product have positive imaginary parts. Each successive raising adds the factor $J^2$. The real Fourier coefficients and the real polynomials in $1/\operatorname{Im}z$ give
$$
 \overline{(\delta_w^j F_\epsilon)(\tau)}
       =-(-i)^w J^w J^{2j}(\delta_w^j F_\epsilon)(\tau).
$$
Hence for $t=2\pi i/\Omega_\tau$,
$$
 \bar Z_j=\xi_\epsilon V^j Z_j,\qquad
 \xi_\epsilon=-(-i)^wJ^w\overline{t^w}/t^w,\qquad
 V=(J\Omega_\tau/\bar\Omega_\tau)^2.                                \tag{6}
$$
These are nonzero algebraic constants independent of $j$, since the square of the half-weight phase is algebraic. Enlarge the fixed normal field by the constants and exclude its finitely many ramified primes and the divisors of those constants. Equations (4) and (6) prove that $v_p(n!\mathcal R_n)$ is even whenever that value is nonzero, at every remaining place in every positive-sign weight.

For $j<p$, the Honda periods $A=1+O(u^{p+1})$, $\tau_{\rm per}=u+O(u^{p+2})$ give $[\tau_{\rm per}^j]A^w F_{\epsilon,\mathrm{alg}}=[u^j]F_{\epsilon,\mathrm{alg}}$. Here $j!$ is a unit, whereas $v_p(n!)=1$ for $n=p,p+1$. This proves (2).

The [fixed normal contact orders](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md) of the two masses are $2,3$. Applying (4) to $n=\epsilon,\epsilon+2$ shows that each $F_\epsilon$ has a simple zero at $\tau$. Its value is zero and its first covariant derivative is nonzero. Under an infinite usual primary group, (2) forces the two indicated coefficients into $p^2,p^3$ respectively on the positive and negative curves. An infinite supply of violations remains unproved.
