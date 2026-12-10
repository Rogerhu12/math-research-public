# R1594 — Successive Hasse coordinates of the actual ordinary section

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-hasse-derivative-generates-every-ordinary-etale-division-layer-of-the-original-theta-section.md)。以下保留全部证明正文。

# One Hasse derivative generates each ordinary étale division layer of the original theta section

Work on the original curve for the unary section, $E_1:y^2=x^3+1$. Write $K=\mathbf Q(\sqrt{-3})$, $t=-x/y$ and $\omega=dz=dx/(2y)$. The target section in the reduced sigma frame is $C_{\rm hol}=\sigma^{90}R_C$, with $R_C\in K(E_1)$ and $C_{\rm hol}=35z^6+\cdots$. Use the physical reference $V=a_{5625}/a_{5625}(0)=\sigma^{90}R_V$, defined over its fixed old field. In particular $V(0)=1$. Fix a sufficiently large ordinary split prime $p=a\pi$ of $K$, with $v_\pi(a)=0$, and a place over $\pi$ of the coefficient field. Exclude primes of bad reduction of these fixed data. Let $\phi=[a]$ on the special fibre, $k=\overline{\mathbf F}_p$ and $K_0=k(E_1)$. The linear coefficient of $[a]$ is the unit $a$ and $\phi$ is a separable isogeny of degree $p$.

Use the two units $h_C=C_{\rm hol}/(35t^6)$ and $h_V=V$. Both have constant term one in $t$. The ordinary sigma theorem gives $\sigma(t)/t$ integral and a unit. To match the algebraic frame, the differential of the second kind for ordinary sigma has a possible added scalar multiple of the invariant differential. Equivariance under the order-three automorphism of $E_1$ puts these two differentials in distinct eigenspaces, so this scalar is zero in the present short model. Thus the ordinary sigma here is the reduced formal sigma with leading coefficient one. The same normalization is used in the [ordinary integrality calculation](../notes/2026-12-10-all-differentially-finite-ordinary-trace-germs-for-the-original-degree-ninety-section.md). [Mazur–Stein–Tate, Theorem 1.3](https://doi.org/10.4171/DMS/4/17).

## The two Frobenius factors of the actual section

Write $h=\sigma^{d}R$ with $d=90$ and with $R=R_C/(35t^6)$ or $R=R_V$. Put $\mathfrak D=d[O]+\operatorname{div}(R)$. This divisor has degree $d$ and coefficient zero at $O$. For $N\ge1$ there is an exact rational function
$$
 B_N(P)=\frac{h([a^N]P)}{h(P)^{p^N}}
 =\psi_{a^N}(P)^d\frac{R([a^N]P)}{R(P)^{p^N}},
 \qquad
 \psi_b(z)=\frac{\sigma(bz)}{\sigma(z)^{b\bar b}}.
 \tag{1}
$$
In particular $B_N(O)=1$. The sigma multiplier cancels: $\eta_\lambda=\bar\lambda/A_\Lambda$ for the hexagonal lattice, and the sign multiplier of sigma takes the value $-1$ on each nonzero residue of the lattice modulo twice the lattice. Multiplication by $a^N$ is invertible there and $p^N$ is odd. The resulting elliptic division function has divisor $[a^N]^*[O]-p^N[O]$ and leading coefficient $a^N$ in $t$. These conditions descend it to $K$. Its reduction is the division function of the separable isogeny. Indeed the kernel is finite étale, its nonzero points do not meet the zero section, and the leading coefficient is a unit. After extending unramifiedly to split the kernel these conditions leave no vertical divisor. In the special fibre (1) is nonzero and has divisor
$$
                    \phi^{N,*}\mathfrak D-p^N\mathfrak D.             \tag{2}
$$
Here and below the fixed divisor is reduced at the chosen good prime.

The series $\bar h$ in the Néron parameter is transcendental over $K_0$. If it were algebraic, let $Y$ be the projective smooth curve with function field $K_0(\bar h)\subset k((t))$ and projection $j:Y\to E_1$. Substitution by $\phi$ is injective and preserves this extension by $\bar h\circ\phi=\bar B_1\bar h^p$. It induces a finite map $\Phi:Y\to Y$ with $j\Phi=\phi j$. Comparison of degrees and inseparable degrees gives $\deg\Phi=p$ and $\Phi$ separable, even if $j$ has an inseparable factor. A genus-zero source cannot dominate an elliptic curve, by Lüroth's theorem. Riemann–Hurwitz for $\Phi$ now gives genus one and $\Phi$ étale. By (2) the divisor $D'=\operatorname{div}_Y(\bar h)-j^*\mathfrak D$ satisfies $\Phi^*D'=pD'$. The inverse image of any nonempty finite support has $p$ times as many geometric points. This contradicts the equality of supports, since $\deg D'=-d\deg j\ne0$.

There is a concrete first example already for $\zeta=D_z\log\sigma$. Its reduction satisfies
$$
 a\,\bar\zeta(\phi P)=D_z\log\bar\psi_a(P),
 \qquad
 \bar\zeta^p-\operatorname{Ha}\bar\zeta=D_z^{p-2}x,
 \tag{3}
$$
where $D_z=d/\omega$ and $\operatorname{Ha}$ is defined by $D_z^p=\operatorname{Ha}D_z$. The first identity follows from (1) for the sigma function. Its right side has exactly the $p$ simple poles of $\ker\phi$, including $O$ since $1-p\equiv1$. A rational solution $\bar\zeta$ on the target would have a single simple pole at $O$, which is impossible. The second identity uses $(D_z+y)^p=D_z^p+D_z^{p-1}y+y^p$, applied with $y=D_z\log\sigma$, together with $D_z\bar\zeta=-x$. The identity between the derivations extends to the Laurent completion by continuity.

## A single generator and its Artin–Schreier equation

Let $L_N/K_0$ be the extension of function fields belonging to $\phi^N:E_1\to E_1$, embedded into $k((t))$ by the inverse branch at $O$. Write $L_0=K_0$; these fields form a tower. Its geometric Galois group at level $N$ consists of translations by $\ker\phi^N(k)\simeq\mathbf Z/p^N$. For the separating target parameter $t$ define the Hasse derivatives by expansion in $t+X$. They extend uniquely over a separable extension and commute with every deck transformation. Define the original normalized coefficients
$$
                    U_i(h)=\frac{\partial_t^{(i)}\bar h}{\bar h}.
$$
For $i<p^N$, $U_i(h)\in L_N$. In fact in the inverse branch (1) reads $\bar h=\widetilde B_N\,(\bar h\circ\phi^{-N})^{p^N}$ with $\widetilde B_N=\bar B_N\circ\phi^{-N}$, so $U_i(h)=\partial_t^{(i)}\widetilde B_N/\widetilde B_N$ in this range. We claim the sharp equality
$$
                    K_0\big(U_{p^{N-1}}(h)\big)=L_N
                    \quad(N\ge1).                                    \tag{4}
$$

For a point $D$ of exact order $p$ in the deck group let $b_D=\tau_D^*\bar B_N/\bar B_N$ on the source curve. Its divisor is $p^N(\mathfrak D-\tau_D^*\mathfrak D)$. The degree-zero divisor in parentheses has class $\pm dD$ in $\mathrm{Pic}^0(E_1)$, of order $p$ since $p\nmid90$. Hence $b_D=A_D^{p^{N-1}}$, where $A_D$ has divisor $p(\mathfrak D-\tau_D^*\mathfrak D)$; constants are absorbed over $k$. This $A_D$ cannot be a $p$th power, because the unmultiplied divisor is not principal. Its logarithmic differential is everywhere regular: at a zero or pole its possible simple pole has residue its order, divisible by $p$. It is nonzero by the separability criterion for a rational function on a smooth curve over the perfect field $k$. Thus $d\log A_D=c_D\omega$ with $c_D\ne0$.

Put $j=p^{N-1}$. The Hasse product rule applied to $\tau_D^*\bar B_N=b_D\bar B_N$ gives zero difference in each $U_i$ with $i<j$ and
$$
              \tau_D^*U_j-U_j=
                 \left(c_D a^{-N}\frac{\omega}{dt}\right)^j           \tag{5}
$$
at $i=j$. Here the differential on the right is on the target and $\phi^{N,*}\omega=a^N\omega$ on the source. Every nontrivial subgroup of a cyclic group of order $p^N$ contains its order-$p$ subgroup. Equation (5) therefore proves (4). Moreover $U_i\in L_{N-1}$ for $i<j$. For $\widehat U_j=(dt/\omega)^j U_j$ and $\kappa_D=(c_Da^{-N})^j$, the element $\widehat U_j^p-\kappa_D^{p-1}\widehat U_j$ belongs to $L_{N-1}$. It gives an Artin–Schreier presentation of this last degree-$p$ step.

For the two physical sections the leading increment (5) is the same. Indeed $r=h_C/h_V$ is rational, and exactly
$$
 U_j(h_C)-U_j(h_V)=
       \sum_{i=1}^j\frac{\partial_t^{(i)}r}{r}\,U_{j-i}(h_V)
                        \ \in L_{N-1}.                               \tag{6}
$$
The presence of a new field generator in each individual section therefore has to be distinguished from its contribution to a target–reference difference.

## The actual first ordinary logarithmic digit

In mixed characteristic write $\widetilde B_N(t)=B_N([a^N]^{-1}t)$ for the integral inverse formal branch. For any $m<p^N$ the coefficients through degree $m$ of $h$ and $\widetilde B_N$ agree modulo $p^{N-\lfloor\log_p m\rfloor}$ for $m\ge1$. In fact their ratio is the $p^N$th power of an integral unit series with constant term one. In the binomial expansion its terms through this degree have $\binom{p^N}{i}$ divisible by $p^{N-v_p(i)}$. This supplies mixed-characteristic precision in the same algebraic parameter used in (4).

Let $\mathcal L(t)=z(t)/t$, $\omega=\omega_t\,dt$, and $H_n(C)=D_z^n C_{\rm hol}(0)$. Changing the coefficient residue from $z$ to $t$, and using $m=p-7$, $N=2$, gives for $p>7$
$$
 \frac{H_{p-1}(C)}{35(p-1)!}
   =[t^{p-7}]\omega_t\,\mathcal L^{-p}h_C
   \equiv[t^{p-7}]\omega_t\,\widetilde B_2(t)
                           (1-p\log\mathcal L(t))\pmod {p^2}.        \tag{7}
$$
All the coefficients of $\mathcal L$ and its formal logarithm needed here are integral, since the indices in the integration and logarithm are below $p$. Equivalently the degree-$p^2$ factor in (7) is $\widetilde B_1(t)\bigl(1+p\log(B_1([a^2]^{-1}t))\bigr)$ in this same truncation. Both rational division evaluations and the last parameter correction in (7) use the given section.

To identify the digit, let $\nu_C$ be the original ordinary unit measure in the Igusa coordinate $z=\Omega\log(1+T)$, $\Omega$ a unit. It has zero mass and moments $(1-\kappa_C(\pi/a)^n)\Omega^n H_n(C)$ with $\kappa_C$ a unit. Write $M_C=\int\log\langle x\rangle/\log(1+p)\,d\nu_C(x)$. The elementary unit identity $x^{p-1}\equiv1+(p-1)p\log\langle x\rangle/\log(1+p)\pmod {p^2}$ gives
$$
 (p-1)pM_C\equiv
       (1-\kappa_C(\pi/a)^{p-1})\Omega^{p-1}H_{p-1}(C)
                                                      \pmod {p^2}.    \tag{8}
$$
Consequently the right coefficient of (7) has valuation one exactly when the original target logarithmic tangent is a unit. A zero tangent forces that coefficient to vanish modulo $p^2$. In the marking where the original reference mass is a unit the same test detects a unit derivative of the bounded ratio, because the target mass is zero. Equations (7) and (8) give the return from the genuine division tower to the selected scalar. Establishing this valuation for infinitely many ordinary primes remains open. [Original Euler and residue comparison](../notes/2026-12-10-the-independent-period-translates-of-the-original-euler-primitive-and-its-exact-ordinary-residue-transform.md).
