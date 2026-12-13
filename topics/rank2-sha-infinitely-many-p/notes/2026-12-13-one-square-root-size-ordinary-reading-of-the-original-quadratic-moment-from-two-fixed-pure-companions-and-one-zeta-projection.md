# One square-root-size ordinary reading of the original quadratic moment from two fixed pure companions and one zeta projection

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\Lambda=\Omega\mathcal O_K$, $f=90$, and $p=\pi\lambda$ be a sufficiently large ordinary prime with $\lambda=\bar\pi$. Use the genuine first opposite point $V=T_1$ on $E[\lambda]$, $e=p-1$, and the character $\theta$ of $\mathbf F_p^\times$ tautological at the chosen prime over $\pi$. Put $E_j=E_1^*([j]V)$ and let $G_0=G,G_1,G_2$ be the three fixed old functions in the [original second-moment formula](2026-12-13-the-native-quadratic-moment-uses-one-etale-point-three-fixed-old-functions-and-cm-division-polynomials-of-linear-degree.md). Form the algebraic numbers
$$
 \begin{aligned}
 Z&=e^{-1}\sum_{j\ne0}\theta(j)^{-1}E_j,\\
 P_r(W)&=\sum_{l=0}^r {r\choose l}(-1)^l E_1^*(W)^{r-l}G_l(W),
 &S_r&=\sum_{j\ne0}\theta(j)^{-r}P_r([j]V),\qquad r=1,2,\\
 B&=S_2-2ZS_1 .
 \end{aligned}                                                       \tag{1}
$$
Then $B$ is integral at the marked embedding and recovers the genuine quadratic logarithmic moment of the original trivial tame measure:
$$
                     \overline L_2=c\kappa^2\widetilde B.             \tag{2}
$$
Here $c=t(\lambda)/\lambda$ and $\kappa=-\lambda/c_T$ in the full étale residue algebra, with $c_T$ the nonzero translation constant for $[p]T_2$. The right side is invariant under the full first-layer diamond group. Uniformly in **every** archimedean embedding there are fixed positive constants such that
$$
 c_1\sqrt p\ \le |S_2|,\ |B|\le c_2\sqrt p,\qquad
        |B-S_2|\ll p^{1/4}\log p .                                  \tag{3}
$$
Both lower bounds and both upper bounds are meant in (3). The individual $S_2$ is also integral at the marked embedding, and it is a unit there if and only if $\overline L_2\ne0$. Thus its unit condition is sufficient for finiteness of the entire usual primary. The first-order comparison and the short Eisenstein lifts in the [single derivative construction](2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md) and the [three-column interpolation](2026-12-13-exact-eisenstein-lengths-for-the-original-first-derivative-with-simultaneous-short-teichmuller-lifts-on-a-positive-density-ray.md) concern different characteristic-zero readings. Here the old companions are fixed and the estimate is for the specified root of unity and all its conjugates.

## The characteristic-zero primitive of the carry

Work above the chosen Teichmüller prime in the product over all first-layer division primes. Its special fiber has the full group $D=\mathbf F_p^\times$ acting by $\sigma_j V=[j]V$. Cyclotomic coefficients of order $e$ are kept fixed in this action. The [absolute opposite zeta index](2026-12-13-the-exact-weil-pairing-and-the-absolute-opposite-zeta-index-from-the-same-division-quotient-that-recovers-the-native-unit-measure.md) gives $\widetilde{\pi E_j}=j d$ for an invertible $d$ transforming as $\sigma_jd=jd$. Thus $\widetilde{\pi Z}=d$ and all $E_j-\theta(j)Z$ are integral. The available [trace-zero carry primitive](2026-12-13-one-cm-division-logarithmic-derivative-of-quarter-power-degree-computes-the-native-quadratic-moment-without-any-fermat-quotients.md) is in fact
$$
                    \eta=\kappa\,\widetilde{E_1-Z}.                  \tag{4}
$$
Indeed $\sigma_j Z=\theta(j)Z$ and $\sigma_j\kappa=\kappa/j$, so the right side has trace zero by the very definition of $Z$. For an integral CM lift $a$ with $\bar a\bmod\pi=u$ and $p\nmid Na$, the difference under $\sigma_u-1$ is the reduction of $\theta(u)^{-1}E_u-E_1$, multiplied by $\kappa$. The division formula gives
$$
 \theta(u)^{-1}E_u-E_1
   =(Na)^{-1}\partial\log\Psi_a(V)
                  +(\theta(u)^{-1}-\bar a^{-1})E_u .
$$
After multiplication by $\kappa$ the reduction of the last term is a base scalar: the coefficient is divisible by $\pi$, and $\kappa d$ is invariant. The difference is therefore exactly the trace-zero part of $\kappa(Na)^{-1}\partial\log\Psi_a(V)$. Taking a generator $u$ and using uniqueness proves (4). Substitution in the genuine trace $\overline L_2=c\operatorname{Tr}(\eta^2G-2\eta\kappa G_1+\kappa^2G_2)$ proves (2). In expanding the square the only additional term is $Z^2\sum_jG([j]V)=0$ by exact distribution and $G(O)=0$. This calculation proves integrality of the **combined** expression prior to any separate estimates for its summands.

## The genuine second Fourier transform

Write $A=\mathrm{area}(\mathbf C/\Lambda)/\pi_{\rm real}$, $P=T_b=\Omega b/f$ and $r_P=t(b)/f$, extending the old primitive mark by zero. For $r=1,2$,
$$
              P_r(W)=\sum_P r_P
              \big(E_1^*(W)-E_1^*(-P)\big)^r E_1^*(W+P).
$$
At $-P$ the only principal part, in holomorphic and antiholomorphic local coordinates, is $(-1)^r r_P(\bar z/A)^r/z$. Indeed the holomorphic part of the difference vanishes at $z=0$, and all cross terms containing a factor $z$ are regular. The apparent pole at $O$ disappears since $G_l$ vanishes to order $\ge6-l$ there, by the unit type and $G(O)=0$. The mean of $P_r$ vanishes by its nontrivial six-unit type. In particular $P_2$ is continuous and has the following absolutely convergent Fourier series, with $\langle W,w\rangle=\exp((W\bar w-\bar Ww)/A)$:
$$
          P_2(W)=2\sum_{0\ne d\in\mathcal O_K}
                  \frac{t(d)}{(\Omega d)^3}\langle W,\Omega d\rangle. \tag{5}
$$
In fact $\partial_{\bar z}^3$ of the pure principal part contributes $2\pi_{\rm real}r_P A^{-2}\delta_{-P}$. With normalized Haar measure the coefficient is $2r_P/A^3$ times the phase. The Fourier multiplier of $\partial_{\bar z}^3$ is $-(w/A)^3$. The old Gauss identity $\sum_P r_P\langle P,\Omega d\rangle=-t(d)$ in the [symplectic Fourier normalization](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) gives (5).

Choose $U=\Omega/\pi$ on the connected line in a complex embedding and $\zeta=\langle V,\Omega\rangle$. This is a primitive $p$th root and $\langle V,\Omega d\rangle=\zeta^{d\bmod\pi}$. Indeed the pairing in $d$ is trivial on $\pi\mathcal O_K$ and is nontrivial on the quotient by lattice duality. For a nontrivial character $\chi$ write $\tau_\zeta(\chi)=\sum_j\chi(j)\zeta^j$. From (5) one obtains
$$
 S_{2,\chi}:=\sum_{j\ne0}\chi(j)P_2([j]V)
  =\frac{2\tau_\zeta(\chi)}{\Omega^3}
       \sum_{(d,f\pi)=1}\frac{t(d)\chi^{-1}(d\bmod\pi)}{d^3}.        \tag{6}
$$
For $\chi=\theta^{-2}$ the summand is unchanged by the six units: at the marked place $\theta(u\bmod\pi)=u$ on $\mu_6$. The sum is six times the Euler product of a unitary Hecke character at $3/2$, omitting primes of $f\pi$. Since $K$ has class number one this follows directly by taking the numerator $t(d)\chi^{-1}(d)(|d|/d)^3$ as the character on $(d)$. Its product lies between $\prod_{\mathfrak l}(1+N\mathfrak l^{-3/2})^{-1}$ and $\zeta_K(3/2)$ in absolute value. Every embedding fixing $K$ only changes the primitive generator, character, and the fixed old labels through a CM scalar. The last action changes the primitive residue character by a fixed scalar of absolute value one. The six-unit compensation remains exact since these embeddings fix the six units. At the conjugate embeddings take complex conjugates. These statements about the torsion values hold algebraically: the completed zeta at a torsion point is algebraic and Galois equivariant by the chord addition formula, or the division formula with an integral CM scalar fixing that point and unequal to one. This proves both bounds for $S_2$.

Expanding the connected genuine derivative in its absolutely convergent lattice sum gives a second expression for the sum in (6). Namely
$$
  D_{2,\chi^{-1}}=\sum_j\chi^{-1}(j)\partial^2G([j]U)
      =\frac{2 f^2\pi^3\chi(f)}{\Omega^3t(\pi)}
                \sum_{(d,f\pi)=1}\frac{t(d)\chi^{-1}(d)}{d^3}.       \tag{7}
$$
Here $d=fj+\pi b+f\pi n$ for $b$ the old label and $n\in\mathcal O_K$. The connected formal marking at the study place has $\partial=\iota(1+s)d/ds$ with $\iota$ an unramified unit. Its root $1+s(U)$ may differ from $\zeta$ by an invertible power. The exact finite transform of the actual Amice measure gives
$$
   D_{2,\chi^{-1}}=
       \iota^2\tau_{1+s(U)}(\chi^{-1})
          \int_{\mathbf Z_p^\times}\chi(x)x^2\,d\nu_G(x).
$$
The two Gauss factors in (6) and this formula multiply to $p$ times a root of unity. It follows, for every nontrivial $\chi$ with the unit compensation, that
$$
        v_\pi(S_{2,\chi})=
          v_\pi\left(\int_{\mathbf Z_p^\times}\chi(x)x^2\,d\nu_G(x)\right)-2. \tag{8}
$$
At the tautological character this integral is $\int(1+p)^{2z}\,d\nu_G$ on the units, $z=\log_{1+p}\langle x\rangle$. Expanding around zero, with $L_0=L_1=0$, gives $2\log(1+p)^2 L_2\bmod p^3$ for $p>5$; the integral error is divisible by $p^3$ since $z\in\mathbf Z_p$. This proves the unit assertion and the separate marked integrality for $S_2$.

## Uniform savings in the zeta row

The first companion is the [fixed first Fourier companion](2026-12-13-the-native-moving-inverse-angle-is-a-forward-angle-of-the-actual-moving-derivative-with-an-exact-phase-and-a-characteristic-zero-trace-correction.md) divided by $f$. Its exact opposite Fourier relation expresses $S_1$ as a constant of absolute size $1/(f\sqrt p)$ times the connected character sum of $\partial G$. The latter has absolute value $O(p\log p)$ by dyadic counting around a fixed finite set of double poles. These poles have order dividing $f$ and are at distance $\gg p^{-1/2}$ from the grid, by multiplying their difference from a grid point by $f\pi$. Thus $|S_1|\ll\sqrt p\log p$, also at every conjugate.

For $E_1^*$ itself, take a smooth radial probability bump of radius $r=p^{-1/4}$ on the fixed complex torus. Convolution agrees with $E_1^*$ outside the disk of radius $r$ around $O$, since the function is harmonic there. The smoothed value in the disk is $O(1/r)$, by the simple pole. The nonzero grid points are $\gg p^{-1/2}$ from the origin, with $O(1+pR^2)$ in a disk of radius $R$. Dyadic summation bounds the total absolute change at the nonzero grid points by $O(pr+\sqrt p)$. The Fourier coefficients of $E_1^*$ are $O(1/|w|)$ for $w\ne0$ by its first distributional derivative. The $\ell^1$ norm after smoothing is therefore $O(1/r)$. Each additive Fourier mode summed against a nontrivial multiplicative character has magnitude at most $\sqrt p$; the zero mode contributes zero. We obtain $|\sum_j\theta(j)^{-1}E_j|\ll pr+\sqrt p+\sqrt p/r\ll p^{3/4}$. This bound is uniform for all conjugates and gives $|Z|\ll p^{-1/4}$. The lower bound for $B$ now follows from that for $S_2$ and the strict lower order of $2ZS_1$. Although neither algebraic reading vanishes in characteristic zero at any sufficiently large ordinary prime, their marked residual unit condition remains to be proved at infinitely many primes.
