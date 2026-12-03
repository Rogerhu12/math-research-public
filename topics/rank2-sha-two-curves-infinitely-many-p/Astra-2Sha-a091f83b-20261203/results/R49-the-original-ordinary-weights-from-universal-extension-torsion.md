# R49. The original ordinary weights at every depth from one algebraic function on the universal vectorial extension

**已证明（中间进展）。**

Let $E=E_1:y^2=x^3-x$, $K=\mathbf Q(i)$, $D_E=d/\omega$, $\omega=dx/(2y)$. We use the usual coordinate $U$ on the universal vectorial extension $E^\natural$, as in [the fixed horizontal Taylor calculation](../../Astra-ShaPair-4ec5e805-20261203/results/R23-original-normal-coefficients-from-fixed-horizontal-taylor-functions.md). At a nonzero torsion point $W$ of $E$, write $U(W)$ for its value on the unique torsion lift. Let $p=\pi\bar\pi$ be sufficiently large and split, use primary generators, and work at $\bar\pi$, where $E[\pi^m]$ is the étale line. Then for every primitive $W\in E[\pi^m]$ and integer $r$ prime to $p$,
$$
 \boxed{\quad v_{\bar\pi}(U(W))=-m,\qquad
            \frac{U([r]W)}{U(W)}\equiv r\pmod {p^m}.\quad}             \tag{1}
$$
Valuations are normalized by $v_{\bar\pi}(p)=1$, in the unramified field of $W$. We give the resulting frame-free all-depth trace for the original two curves, including the dual étale line that supplies the formal Fourier weight. In a matched Cartier frame, these same evaluations give the *inverse Igusa period* with an explicit error modulus.

### The fixed function and the étale congruence

For clarity, write the square period lattice as $\Lambda$, its area as $A$, and $c=\pi_{\mathbf R}/A$ with $\pi_{\mathbf R}=3.14159\ldots$. The quasi-periods of the Weierstrass zeta function are $\eta(\lambda)=c\bar\lambda$. Indeed square symmetry gives $\eta(i\lambda)=-i\eta(\lambda)$, and the Legendre relation fixes $c$. The analytic description of the extension is $\mathbf C^2/\{(\lambda,\eta(\lambda))\}$, with rational coordinate $U=\zeta(z)-w$ over $E-\{O\}$. The group law in this coordinate adds $(y(P)-y(Q))/(x(P)-x(Q))$ to the two fiber coordinates by the zeta addition theorem, and $U-1/t$ is the regular fiber coordinate near $O$, $t=-x/y$. For a torsion point represented by $z$, its unique torsion lift has $w=c\bar z$. Thus
$$
                         U(W)=\zeta(z)-c\bar z .
$$
On $E(\mathbf C)-\{O\}$ this is a real-analytic function. The rational coordinate belongs to the algebraic extension $E^\natural$. At each nonzero torsion point its value belongs to the algebraic field of that point: for $n>1$, $n\equiv1\bmod\operatorname{ord}(W)$, the standard division function $\psi_n$ satisfies
$$
 D_E\log\psi_n(P)=nU([n]P)-n^2U(P),\qquad
 U(W)=-\frac{D_E\log\psi_n(W)}{n(n-1)}.                              \tag{2}
$$
The first identity follows by differentiating $\sigma(nz)/\sigma(z)^{n^2}$, which equals $\psi_n$ up to a nonzero constant. The conjugate-linear correction cancels. In particular these torsion values and the formulas derived using them commute with field automorphisms.

Here is a special-fiber proof of the exact valuation. On the ordinary geometric special fiber take the separable $\pi$-division function
$$
   \psi_\pi^{\rm sp}(Z)=\prod_{\{A,-A\}\subset E[\pi]-\{O\}}
                      (x(Z)-x(A)),\qquad u=D_E\log\psi_\pi^{\rm sp}.
$$
The product runs over the unordered pairs once. The divisor of $\psi_\pi^{\rm sp}$ has order $1$ at each nonzero kernel point and order $-(p-1)$ at $O$. They are all $1$ in the residue field. Thus $u$ has the same simple principal part, in translated parameters for $\omega$, at all kernel points, and no other poles. For nonzero $T\in E[\pi]$, the difference $u(Z+T)-u(Z)=k_T$ is constant. It is nonzero: otherwise $u$ descends through the étale quotient by $\langle T\rangle$ to a function having exactly one simple pole on an elliptic curve, which is impossible. This is an explicit additive coordinate for the proper unramified degree-$p$ isogeny torsor.

For every positive integer $r$ prime to $p$, the composition law for division divisors gives, on the special fiber,
$$
              r u([r]Z)-r^2u(Z)=\pi\,D_E\log\psi_r([\pi]Z).            \tag{3}
$$
Indeed $\psi_\pi^{\rm sp}([r]Z)\psi_r(Z)^p$ and $\psi_r([\pi]Z)\psi_\pi^{\rm sp}(Z)^{r^2}$ have identical divisors, so their ratio is constant. The $p$-th power contributes no logarithmic derivative. The differential multiplier at $[\pi]$ is the local unit $\pi\bmod\bar\pi$. This also proves (3) for even $r$.

Use $r=1+p^m$ and choose an étale lift $A_0$ of the reduction of $W$ under $[\pi]$ of exact order $p^{m+1}$. Then $[r]A_0=A_0+T$ with $T=[p^m]A_0$ nonzero in $E[\pi]$. Formula (3) gives $\pi D_E\log\psi_r(W)\equiv k_T\ne0$. Reduction here is legitimate: multiplication by $r$ is étale, and the reduction of $W$ is outside its kernel and different from $O$. Dividing by $r(r-1)$ in (2) yields valuation $-m$. For any $p$-unit integer $r$, $D_E\log\psi_r(W)$ is integral for the same reason. Applying the first identity (2) now proves the ratio congruence (1); negative $r$ follow by oddness of $U$.

### Recovery of the ordinary Igusa period

Fix the polarization convention
$$
 e_N(P,Q)=\exp\{cN(z_P\bar z_Q-\bar z_Pz_Q)\}
$$
for the complex Weil pairing, carried to the algebraic torsion. Its inverse as a convention interchanges the signs below. Let $\iota$ be the integral Igusa isomorphism in [R46](R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md), $\iota^*\omega=\Omega_\iota\,d\log(1+t)$, and take $N=p^m,\ B_m=\iota(\zeta_N-1)$. Choose the actual dual frame $W_m^\vee\in E[\pi^m]$ by $e_N(B_m,W_m^\vee)=\zeta_N$. Then
$$
                  p^m U(W_m^\vee)\equiv-\Omega_\iota^{-1}\pmod {p^m}.
                                                                         \tag{4}
$$
The congruence takes place in the completed unramified integers. Its limit for $m\to\infty$ fixes the unit, including its normalization.

Put $\phi=\bar\pi^m$ and $W=[\phi]W_m^\vee$. Write $w$ for a complex representative of $W$. The function
$$
        g(Z)=\exp(c\phi\bar w z)\frac{\sigma(\phi z-w)}{\sigma(\phi z)}
$$
is elliptic in $z$: its multiplier at a lattice period $\lambda$ is $\exp(c(\overline{\bar\phi w}\lambda-\bar\lambda\,\bar\phi w))=1$, as $\bar\phi w\in\Lambda$. It has divisor $[\phi]^*([W]-[O])$, and the associated rational function is algebraic up to scalar by this divisor and normalization at a specified regular point. The same sigma transformation gives $g(Z+B)/g(Z)=e_N(B,W_m^\vee)$ for every $B\in E[\bar\pi^m]$; in the calculation one may take $w=\phi z_{W_m^\vee}$. Its logarithmic derivative is exactly
$$
       D_E\log g(Z)=\phi\left(
       \frac{y([\phi]Z)+y(W)}{x([\phi]Z)-x(W)}-U(W)\right).
$$
This follows directly from the displayed expression and the zeta addition formula. Take $C=(0,0)$; $[\phi]$ fixes this point since its primary generator acts trivially on the kernel of $[1+i]$. The rational slope in parentheses before subtracting $U(W)$ is integral at $C$ as the two reductions have coprime orders $2,p^m$. Hence $D_E\log g(C)\equiv-\bar\pi^m U(W)\bmod p^m$.

The function $g(C+P)/g(C)$ is an integral formal unit near $P=0$: the horizontal divisor avoids the reduction of $C$, while any vertical divisor is a multiple of the irreducible good special fiber and cancels on normalizing. On the full finite flat formal kernel, after $\iota$ it equals $1+t$, since these two integral functions agree at all the generic-fiber $\mu_N$-points and its coordinate ring is torsion free. Thus the derivative in $t$ at zero is $1\bmod N$, by reduction modulo $((1+t)^N-1)$. This gives $\Omega_\iota D_E\log g(C)\equiv1\bmod N$. Finally $[\bar\pi^m]$ on the étale $\pi^m$-line is the integer scalar congruent to $\pi^m$ modulo $p^m$ in the $\bar\pi$-adic embedding (the two Gaussian embeddings are conjugate). Apply (1) to obtain $\bar\pi^m U(W)\equiv p^m U(W_m^\vee)\bmod p^m$. Together these prove (4).

### A frame-free original Fourier trace

For $p$ split in $K$ with $\chi_{137}(p)\ne\chi_{219}(p)$, use the fixed $f=137^{-1}D_E\log R_{137}+219^{-1}D_E\log R_{219}$ on $E$, $H_m=\sigma_c^m f$ with coefficient-only Frobenius as in R46, $m=h+1,\ N=p^m$, and let $A_m$ denote the set of all primitive étale $\pi^m$-division points. For $W,S\in A_m$ and a function $H$ equal to a linear combination of the two fixed rational functions, put
$$
 \begin{split}
 L(W)&=\frac{\log_p U(W)}{\log_p(1+p)},\\
 T_{m,H}(W,S)&=\frac1N\sum_{B\in E[\bar\pi^m]}
                    H(W+[\pi^{-m}]B)\, e_N(B,S)^{-1}.                 \tag{5}
 \end{split}
$$
Here $\log_p p=0$ and the logarithm kills the unramified Teichmüller units. By (1), $p^mU(W)$ is an unramified unit, so $L(W)$ is integral. Formula (5)'s second quantity is also integral in an unramified field. Indeed the function on the formal kernel is regular above the étale point $W$, which reduces outside the tame poles, and the finite flat kernel is diagonalizable over an unramified field containing its étale dual. Its Fourier coefficients are its integral coordinates in the character basis. Equivalently these are exactly the residue-ball masses in R46 (4). The reciprocal endomorphism in (5) means the inverse of $[\pi^m]$ on the formal kernel.

The following expression gives the *same* $C_h$ modulo $p^h$ as R46 (5):
$$
 \boxed{\begin{split}
 C_h=(p-1)\pi^{-m}\bigg(&\sum_{W\in A_m}
       L(W)^2 (H_m-\pi^{-1}H_{m+1})(W)\\
       &+\sum_{W,S\in A_m}L(W)L(S)\,T_{m,H_m}(W,S)\bigg)
                           \pmod{p^h}.                                 \tag{6}
 \end{split}}
$$
In particular this one trace has a nonzero digit precisely when at least one of the two original usual $p$-primary groups is finite. No full tower, tame translate, or arbitrary test vector has been substituted for either original class.

For proof select the common original coordinate $Q_m$ and its Igusa Fourier dual $W_m^\vee$ as in R46 and (4). From (1),
$$
 L([v]Q_m)-L(Q_m)=\ell(v)\pmod{p^h},\qquad
 L([x]W_m^\vee)-L(W_m^\vee)=\ell(x)\pmod{p^h},
$$
where $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$; division by its denominator loses precisely one digit. The second relation applies to the Fourier-transform index, not to a point on the connected line. With $B=jB_m$ the factor in R46 (4) is exactly $e_N(B,[x]W_m^\vee)^{-1}$.

It remains to remove the two constants: this uses the *original* vanishing up to total degree one. In the pure sum of R46, the sums with opposite weight $1$ and $\ell(v)$ vanish modulo $p^h$ for each original $d$. Indeed the full class at $Y=0$ starts in $X^2$, and a constant or linear array on the full opposite quotient is annihilated by its second backward difference. Applying the same CW homomorphism gives the claimed vanishing, including the coefficientwise Euler combination in (6). For the mixed sum let its opposite and primitive formal weights be either $1$ or $\ell$. The pairs $(1,1),(\ell,1),(1,\ell)$ all give zero modulo $p^h$. For the first two, apply the respective opposite weight and take the constant coefficient of R46's formal primitive Mellin map; $I^2$ and the indicated finite differences give zero. For the last pair the full norm on the opposite quotient specializes to $X=0$, on which the class is in $Y^2$; hence its primitive formal linear coefficient vanishes. This proves that both weights can be shifted by their separate constants in the mixed sum, and that $2\binom{\ell(v)+2}{2}$ can be replaced by $L([v]Q_m)^2$ in the pure sum. The d-dependent factors and the common frame in (6) are precisely those of R46. This proves (6) for all $h$, in the same unramified quadratic sign ring. Formula (4) also describes the unit relating the dual frame to the original Igusa differential.

### Reduction of the first digit to the order-$p$ étale line

This last calculation explains exactly what pole bounds do control. Write $m=2$, $W=[\pi]Q_2$, $T=[p]Q_2=\operatorname{Fr}_p(W)$ on the special fiber (the $Q_2$ in this paragraph is the actual primitive compatible étale generator). In R46's formulas a unit is $v=r+ps,\ 1\le r<p,\ s\bmod p$, and
$$
 \ell(v)\equiv \frac{u([v]Q_2)}{r k_T}
       +\ell(r)-\frac{\pi D_E\log\psi_r(W)}{r^2 k_T}
       -\frac{u(Q_2)}{k_T}\pmod p .                                   \tag{7}
$$
Here torsion point notation on the right denotes reduction. Indeed $\ell(v)=\ell(r)+s/r$ modulo $p$, $u([v]Q_2)=u([r]Q_2)+s k_T$, and (3) at $Q_2$ proves the formula. Its last constant drops from the original pure and mixed sums by the preceding vanishing. For each $r$, the sum over $s$ is now an isogeny trace of a polynomial of degree at most two in $u$, evaluated at $[r]W$. Concretely for any of the rational integrands $g$ occurring there it is a linear combination, with the displayed $r,W,k_T,\ell(r)$ coefficients, of
$$
                            [\pi]_*(u^j g)([r]W),\qquad 0\le j\le2 .
$$
Thus no lift of $W$ to order $p^2$ is required.

For the mixed formal weight, reduction of $\int_{\mathbf Z_p^\times}\ell(x)\,d\mu_{d,v,2}$ is itself computed on the formal jet of order at most $2p-2$ of $f_d$ at $[v]Q_2$. Write $z=1+t$, $\mathcal D=z\,d/dz$, and let $P_p(T)$ be the interpolation polynomial of degree at most $p-1$ over $\mathbf F_p$ with $P_p(0)=0$ and $P_p(r)=\ell(r)\bmod p$ for $1\le r<p$. On $z^x$ the operator $\mathcal D$ acts by $x\bmod p$, while $z^p\partial_z^{[p]}$ (the divided Hasse derivative) acts by $\binom{x}{p}$, the next base-$p$ digit. Therefore
$$
                 P_p(\mathcal D)+\mathcal D^{p-2} z^p\partial_z^{[p]}
$$
acts on $z^x$ by the reduced primitive logarithmic weight for all $x\in\mathbf Z_p$, with value zero on multiples of $p$. Applied at $z=1$ to $f_d(P+[\pi^{-2}]\iota(z-1))$, it gives a rational function $g(P)$ over the unramified residue field. Its coefficients use just this finite Igusa jet. The jet itself can be descended to the residue field of the order-$p$ frame. To see this, use $t=z-1$ and work modulo $t^{2p-1}$. The changes $\varphi_b(z)=z(1+bt^p)$ for any residue scalar $b$ compose by adding $b$ to this order. A change of actual Igusa lift fixing the order-$p$ frame is $z\mapsto z^{1+pa}$, which has this form to the required order with $b=a\bmod p$. Permit all $b$ in the algebraic closure and choose the unique one for which the coefficient of $t^p$ in a fixed rational formal parameter of $\iota(\varphi_b(z)-1)$ is zero. This coefficient varies by $b$ times the nonzero linear coefficient. The normalized jet is fixed by Frobenius over the field of the order-$p$ frame: any Frobenius conjugate of the initial Igusa lift differs by a change fixing its order-$p$ frame and hence belongs to the same family of truncated jets. On a character $z^x$, substitution by $\varphi_b$ adds $b xz^x t^p$ to the required order. Since $t^p=z^p-1$ in characteristic $p$, the primitive logarithmic functional on that correction is $b x(\ell(x+p)-\ell(x))=b$ on units and zero on nonunits (the weights there are defined to be zero). Its contribution to the outer sum is the already-zero $(\ell,1)$ moment. Thus the normalized jet over the order-$p$ frame gives the same original answer. The nonzero order-$p$ étale points have Frobenius orbits of degrees dividing $p-1$; no choice of a geometric order-$p^2$ point enters the resulting first digit.

If $g=f_d$, all $[\pi]_*(u^jg)$ have poles supported on the images of the fixed tame poles and at $O$. The degree of their pole divisor is at most $\deg(\operatorname{poles} f_d)+j$: the isogeny is étale, the source poles at the kernel all map to $O$, and their order at each of those points is at most $j$. The argument bounds the *maximum* order over each image, hence bounds the pole order of the trace there. For the formal jet $g$, its poles at tame marks may have higher orders owing to the actual Hasse derivatives. Moreover the outer sum in $r$ still uses different coefficients in (7). Vanishing of this one sum has not furnished zeros of any fixed bounded-degree function at all $[r]W$. In the all-depth formula (6) every logarithm is taken on an algebraic value of a single fixed function on $E^\natural$, but the algebraic torsion points and the number of summands vary with $m$ and $p$. Neither the exact coordinate congruence (1) nor the passage to (6) proves the required infinite set of nonzero original traces.

