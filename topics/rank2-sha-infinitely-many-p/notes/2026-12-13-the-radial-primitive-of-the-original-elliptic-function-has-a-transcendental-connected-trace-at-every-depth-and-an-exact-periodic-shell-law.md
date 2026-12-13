# The radial primitive of the original elliptic function has a transcendental connected trace at every depth and an exact periodic shell law

On $E:y^2=x^3+225$ let $s=x^{-3}$, $t=-x/y$ and write the original conductor-ninety function as $G=R(s)$ with $R(0)=0$. Define its fixed radial primitive by
$$
          H(s)=\int_0^s R(v)\frac{dv}{v},\qquad
                       \partial H(s(X))=\frac{6}{t(X)}G(X).            \tag{1}
$$
For every sufficiently large ordinary $p$ choose the connected Frobenius generator $a$ and its marked embedding. The series in (1) converges at each nonzero point of each $E[a^n]$. The actual trace sum
$$
                   H_n=\sum_{T\in(E[a^n]\setminus0)/\mu_6}H(s(T))
$$
is transcendental for every $n\ge1$. Denote by $\sigma$ the chosen arithmetic Frobenius on one fixed old normal field, put $h=\operatorname{ord}(\sigma)$, and set $H_0=0$. There is a fixed-in-$n$ transcendental $p$-adic logarithmic form $B_p$ such that
$$
       H_n=(p^n-1)B_p\quad (h\mid n),\qquad
       H_n-H_{n-h}=p^{n-h}(p^h-1)B_p\quad(n\ge h).                    \tag{2}
$$
On the positive-density set splitting completely in that fixed old field, each successive primitive-layer sum is therefore $p^{n-1}(p-1)B_p$. The test concerns the primitive in the actual quotient coordinate $s$; (1) records the remaining parameter factor relative to the original invariant derivative.

## The actual kernel sum and a fixed old unit tensor

Use $G(z)=\sum_P r_P E_1^*(z+P)$, with translation labels $P$ and poles at $-P$. Choose one representative per six-unit orbit of old primitive points and put
$$
                  B_P=x(P)^3,\qquad C_P=-6r_P\,y(P)/x(P).
$$
These are independent of the representative. The quotient coordinate $s$ is unramified at these exact-order-ninety poles. Its derivative at the pole $-P$ is $6y(P)x(P)^{-4}$, so the partial fraction coefficient of $1/(1-B_Ps)$ is $C_P$. The points above $s=\infty$ have $x=0$ and are regular for the original $G$. There are no further poles. Thus
$$
              R(s)=\sum_P C_P\left(\frac1{1-B_Ps}-1\right),
              \qquad H(s)=-\sum_P C_P\log(1-B_Ps).                    \tag{3}
$$
This also proves convergence at every connected torsion point at the marked place, since the $B_P$ are integral there and $v_p(s(T))>0$. The differential in (1) follows from $\partial\log s=-6y/x$.

For $U=(0,15)$, the true connected division polynomial factors as
$$
        \frac{\Psi_{a^n}(P)}{\Psi_{a^n}(U)}
               =\prod_{T\in(E[a^n]\setminus0)/\mu_6}
                                      (1-B_Ps(T)).
$$
Indeed grouping the $\{\pm1\}$ pairs in its polynomial product into three pairs gives precisely the displayed linear factor in $s(T)$. Use the fixed old numbers $W_P=s_P/s_U$ of the [division-polynomial identity](2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md), where $s_P$ in this one notation denotes the reduced sigma value, not $x(P)^{-3}$. The logarithm of the ratio of polynomials is $\log_p(\sigma^n W_P)-p^n\log_p W_P$. One way to see this at every depth is that the reduced-sigma expression gives $s_{a^nP}/s_{a^n U}$ divided by $W_P^{p^n}$ up to an old root of unity. The Frobenius $\sigma$ acts on old torsion as $a$; applying the fixed odd integer division-polynomial identity for $W_P$ identifies its Galois translates modulo roots of unity with the reduced sigma ratios at the translated torsion labels. Local logarithms kill those roots. All the numbers are local units for large $p$. We conclude
$$
             H_n=-\sum_P C_P\log_p(\sigma^n W_P)
                         +p^n B_p,\qquad B_p=\sum_P C_P\log_p W_P .      \tag{4}
$$

## A primitive component for the radial residues

We prove the nonvanishing of the actual tensor $\sum_P C_P\otimes W_P$ over $\overline{\mathbf Q}$ in the multiplicative group of the old normal field tensored with $\mathbf Q$. The proof of the [old logarithmic nonvanishing theorem](2026-12-13-the-fixed-old-fermat-term-of-the-original-four-digit-formula-is-transcendental-and-the-complete-division-polynomial-convolution-has-a-simple-zero.md) gives two ingredients: the logarithms of the reduced old sigma values have a nonzero coefficient at every primitive finite ray character of modulus $90$, and their Galois translates over $K$ realize every multiplicative translation of the primitive labels modulo $\mu_6$, up to a constant. Here $U$ is rational, so that constant from dividing by $s_U$ is the same for every translate. A primitive Fourier projection annihilates it. It suffices to prove that the array $C_P$ has a nonzero primitive coefficient.

Let $h_3=1+90/\sqrt{-3}$ and let $r_{P_b}$ be a constant times the old primitive multiplicative character $t_0(b)$ on the residue labels. Translation by either nonzero point of $E[\sqrt{-3}]$ corresponds, as an unordered pair of translations, to multiplication by $h_3,h_3^{-1}$. Indeed for any unit $b$ modulo $90$ its action mod $\sqrt{-3}$ is either $1$ or $-1$. Since $x$ has divisor $(U)+(-U)-2(O)$, the logarithmic derivative gives the exact identity
$$
       2y(P)/x(P)=E_1^*(P+U)+E_1^*(P-U)-2E_1^*(P).
$$
The difference of the two sides as functions of $P$ is a holomorphic constant which vanishes by oddness. For the row $r_PE_1^*(P)$, passage to $2r_Py(P)/x(P)$ thus has multiplier
$$
                 t_0(h_3)^{-1}\chi(h_3)
                   +t_0(h_3)\chi(h_3)^{-1}-2
$$
in a character slot with translate eigenvalue $\chi(h_3)$. It is enough to find a primitive slot with nonzero original coefficient and $\chi(h_3)\ne t_0(h_3)$.

In the dimensionless Eisenstein lattice fix either nontrivial cube-root eigenvalue $\xi$ distinct from $t_0(h_3)$. Apply the unnormalized three-term projector onto $\xi$ for the $h_3$ action, and the two differences at $1+45\omega,1+36$ used in the preceding theorem, where $\omega=(-1+\sqrt{-3})/2$. At $1/90$ this probes twelve primitive labels. The initial one has scaled zeta magnitude $>89$ after dividing out the common residue magnitude. The other eleven occur at the original point plus sums of a subset of $\omega/2,2/5$ and a choice among $0,\pm i/\sqrt3$. Their distances before adding $1/90$ are at least $1/5$: the sums with $-i/\sqrt3$ are checked in the preceding note, and for the additional sums with $+i/\sqrt3$ the distances after including $\omega/2$, $2/5$, or both are respectively at least $1/\sqrt{12}$, $1/\sqrt{12}$, $1/\sqrt{12}$ by checking the nearest lattice neighbors. The two labels with only the nonzero three-primary shift have distance $1/\sqrt3$ before translation. In the hexagonal cell the bound from the same Laurent expansion is
$$
              |E_1^*(z)|\le 1/|z|+2\pi/3+
                              10(1/\sqrt3)^5/(1-1/27).
$$
Consequently the two three-primary-only entries have magnitudes $<5$ and the other nine $<8.2$. Even their sum is $<89$. All twelve projector coefficients have absolute value one. The resulting array is nonzero by the strict triangle inequality. Its surviving characters are primitive at $2,\sqrt{-3},5$ and have the specified three-primary eigenvalue. The multiplier above is nonzero in those slots. This proves the required primitive support of $C_P$ and then, by Green Fourier nonvanishing, the asserted nonzero multiplicative tensor.

On the fixed rational space generated by all Galois conjugates of the old units modulo torsion, $\sigma^n-p^n$ is invertible for all $n\ge1$. The transformed tensor in (4) therefore stays nonzero. The $p$-adic logarithms of a multiplicatively independent basis of these local units are independent over the rationals, and together with $1$ over the algebraic numbers by [Fuchs and Pham, Theorem 2.1](https://web.math.pmf.unizg.hr/glasnik/vol_51/no2_04.html). This proves transcendence of $B_p$ and of every $H_n$. Formula (2) follows directly from (4) and $\sigma^h=1$.
