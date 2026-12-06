# The original supersingular first angular coefficient as a four-digit elliptic torsion sum

**Proved intermediate result.** The infinitude target remains open.

Take $d=137,219$, $N=32d^2,\ F=4d,\ \mathcal O=\mathbf Z[i]$. Let $\Omega>0$ generate the real period lattice of $E_1:y^2=x^3-x$ for $dx/(2y)$, so its complex lattice is $\Lambda=\Omega\mathcal O$. Use the actual positive modular-symbol period $\Omega_d^+$ of R102 throughout. Define $s_d(r)=\operatorname{Re}(2\pi i\int_{i\infty}^r f_d(z)\,dz)/\Omega_d^+$, with the Birch normalization of that result. Write $\psi_d((v))=\varepsilon_d(v)v$ for the Grössencharacter of $f_d$. The finite character takes values in $\mu_4$, is defined on $(\mathcal O/F)^\times$, and its conductor has precisely the primes over $2d$. An odd inert rational prime $p$ below is sufficiently large depending only on these fixed data. Set $D=d/dz,\ x=\wp_\Lambda$ and
$$
 K_p=-D^{p-2}x=D^{p-1}\zeta_\Lambda=(p-1)!\sum_{\lambda\in\Lambda}(z+\lambda)^{-p}.
$$
For $(m,N)=1$ define $c_m(t)=(e^{2\pi it/m}+e^{-2\pi it/m})/2$ and
$$
 C_m(B)=\sum_{v\bmod Fm\mathcal O,\ (v,F)=1}
 \overline{\varepsilon_d(v)}^{\,p}c_m(Bv\bar v)\,K_p(\Omega v/(Fm)).
 \tag{1}
$$
All $p^3$-division points on both Gaussian coordinates occur when $m=p^3$. For an invertible $a\bmod p^2$, choose any one integral representative prime to $p$, and take $B=-(Na)^{-1}\bmod p^3$. The actual formula is
$$
 C_{p^3}(B)/\sqrt d\in\mathbf Q,\qquad
 p^{-3}C_{p^3}(B)\equiv
 -\left(4F\Omega_d^+/\Omega\right)^p s_d(a/p^2)\pmod p.
 \tag{2}
$$
The congruence is in the ring of integers at a place above $p$. Equivalently it specifies the original integral sum modulo $p^4$. In particular the first inert plus digit $a_d^+=[T^2]L_d^+(T)$ is given by
$$
 \sum_{a\bmod p^2}^{*} J_1(a)^2\,p^{-3}C_{p^3}(-(Na)^{-1})
 \equiv 2\left(4F\Omega_d^+/\Omega\right)^p a_d^+\pmod p,
 \tag{3}
$$
with the same lifts and logarithm as R102. Here $J_1$ is the exponent of $1+p$ after removing the Teichmüller part. The prefactor is a $p$-unit. This formula keeps the complete additive twists that enter the signed second coefficient. An untwisted highest critical value supplies one different sum.

## 1. Integral modular symbols and the relative Fricke transform

Let $g=\operatorname{AI}_{\mathbf Q(i)}^{\mathbf Q}\psi_d^p$. Its new level is $N$, since raising the finite $\mu_4$-character to the odd power $p$ preserves its conductor. Its weight is $p+1$, its coefficients are rational, and its nebentypus is trivial by restriction of the character to rational integers. Inertness gives $a_p(g)=0$. Modulo $p$, the $p$-th power of the CM character is the conjugate CM character. Induction gives the residual representation of $E_d[p]$, of Serre weight two. Its restriction at $p$ is irreducible over the algebraic closure of the residue field: the two distinct characters of inertia of niveau two are interchanged by Frobenius. This also implies global irreducibility.

Apply Pollack–Weston, *Mazur–Tate elements of nonordinary modular forms*, Duke Math. J. 156 (2011), §§2.1–2.2, Theorem 5.1, Lemma 5.4 and the eigensymbol identity in §5.3. Their hypothesis $2<k<p^2+1$ holds. On plus symbols their map evaluates the homogeneous polynomial at $(0,1)$. Its nonzero reduction is a nonzero scalar times the old weight-two normalized eigensymbol acted on by $\mathrm{diag}(p,1)$. Indeed at fixed tame level there are only finitely many weight-two systems. For each different system use one good Hecke eigenvalue distinguished from that of $f_d$, removing the finitely many primes in its norm. The exact new level of $f_d$ leaves a single copy at this tame level. Projective ratio also removes the periods used to normalize integral plus symbols.

Write $\Xi_g(r)=\operatorname{Re}(2\pi i\int_{i\infty}^r g(z)dz)$. Choose a fixed cusp $b_0/h$, $(h,2\cdot137\cdot219)=1$, such that $s_d(b_0/h)\ne0$ simultaneously. To see existence take the common congruence subgroup $\Gamma_0(\mathrm{lcm}(N_{137},N_{219}))$. The real periods of each nonzero differential give a nonzero homomorphism on it: an exact real harmonic form on the compact modular curve would vanish. A group is not the union of two proper kernels, so choose $\gamma$ outside both. The cusp $\gamma 0$ has denominator prime to both levels and its symbol is the corresponding nonzero period, as $s_d(0)=0$. For each $p$, take $pb_p=b_0\bmod h$. After removing the fixed numerator and denominator primes of the two symbols at $b_0/h$, the weight-two comparator at $pb_p/h$ is a unit. Evaluating the eigensymbol identity on cusp divisors now gives
$$
 \frac{\Xi_g(r)}{\Xi_g(b_p/h)}\equiv
 \frac{s_d(pr)}{s_d(b_0/h)}\pmod p.                                      \tag{4}
$$
Both quotients are rational and $p$-integral. A simultaneous reversal of symbol orientation leaves these ratios unchanged. Source: https://arxiv.org/pdf/0906.1741#page=21

For $(A,m)=1$ set $B=-(NA)^{-1}\bmod m$, and take $A'$ so $A'm-BNA=1$. With $W_N=\left(\begin{smallmatrix}0&-1\\N&0\end{smallmatrix}\right)$, the matrix $\left(\begin{smallmatrix}A'&B\\NA&m\end{smallmatrix}\right)W_N$ carries $\infty,A/m$ to $B/m,\infty$, respectively. Substitution in the integral defining $\Xi_g$ gives a nonzero real constant depending only on $g,N$, times
$$
 m^{p-1}(p-1)!\sum_{n\ge1} a_n(g)c_m(Bn)n^{-p}.
$$
Indeed the inverse change of variable contributes a fixed real constant times $(mz-B)^{p-1}dz$; along the vertical at $B/m$, its Fourier integral gives $(p-1)!/(2\pi n)^p$ times a fixed phase, real after the exterior $2\pi i$ factor since $p-1$ is even. Expanding over Gaussian generators, using $a_n(g)$ real and $1/4$ for associates, yields
$$
 C_m(B)=4(p-1)!(Fm/\Omega)^p\sum_{n\ge1}a_n(g)c_m(Bn)n^{-p}.
$$
The ideal series converges absolutely for $p>2$. Thus with $B_h(b_p)=-(Nb_p)^{-1}\bmod h$ there is the exact equality
$$
 \frac{\Xi_g(A/m)}{\Xi_g(b_p/h)}
 =\frac{C_m(B)/m}{C_h(B_h(b_p))/h}.                                      \tag{5}
$$
The sole factor $1/m$ comes from $m^{p-1}/m^p$.

## 2. The fixed tame denominator

Every point $T=\Omega v/(Fh)$ used in (1) is a fixed nonidentity prime-to-$p$ torsion point. Put $U(T)=\zeta_\Lambda(T)-(\pi/\mathrm{area}(\Lambda))\bar T$, which is periodic for the square lattice. Let $t=1+Fh$ and exclude the primes dividing $t(t-1)$. The division function $\sigma(tz)/\sigma(z)^{t^2}$ is elliptic (the quasi-period exponential cancels and the remaining signs cancel), rational up to a constant by its division divisor. Its logarithmic derivative is
$$
 h_t=t\zeta_\Lambda(tz)-t^2\zeta_\Lambda(z).
$$
At $T$, the equality $tT=T$ on the elliptic curve and the square-lattice quasi-period formula give $h_t(T)=t(1-t)U(T)$. The function and its division logarithmic derivative have good reduction at these points outside finitely many fixed primes. In supersingular characteristic $p$, $D^p=0$ on the function field, because the restricted $p$-power of the invariant derivation is its Hasse invariant times $D$. For $h=Df/f$, conjugating $D$ by $f$ and using $(D+h)^p=D^p+D^{p-1}h+h^p$ gives $D^{p-1}h=-h^p$. On the other hand, over characteristic zero $D^{p-1}h_t(T)=(t^p-t^2)K_p(T)$. Reduction and division by $t(1-t)$ prove
$$
                         K_p(T)\equiv-U(T)^p\pmod p.                       \tag{6}
$$
These are ordinary congruences at a fixed field of tame torsion, unramified at all sufficiently large primes under consideration.

Let $B_0=-(Nb_0)^{-1}\bmod h$. Then $B_h(b_p)=pB_0\bmod h$, so the cosine and the old coefficient in (1) undergo the same Frobenius in (6). The finite heat-kernel identity is
$$
 \sum_{v\bmod Fh,\ (v,F)=1}\overline{\varepsilon_d(v)}
       c_h(B_0Nv)U(\Omega v/(Fh))
       =4Fh (\Omega_d^+/\Omega)s_d(b_0/h).                                 \tag{7}
$$
Here the sum is over the Gaussian ring. For details, regularize the lattice reciprocal sum by $\exp(-\delta|T+\lambda|^2)$. If $\Theta_\delta(T)=\sum_{\lambda\in\Lambda}\exp(-\delta|T+\lambda|^2)$, Poisson summation gives $\Theta_\delta=\pi/(\delta\,\mathrm{area}(\Lambda))+O(\delta^{-1}e^{-c/\delta})$, with an exponentially small error after any fixed derivative, upon decreasing $c$. The $\delta$-derivative of the regularized reciprocal sum is $\partial_T\Theta_\delta/\delta$, so the limit exists locally away from poles. Its $\bar T$-derivative is $-\pi/\mathrm{area}(\Lambda)$, and the limit is odd and periodic with the prescribed simple pole. It equals $U$. Summing over the finitely many old cosets and grouping Gaussian generators by norm therefore gives $4Fh/\Omega$ times the Abel value $\sum a_n(f_d)c_h(B_0n)/n$. The weight-two Fricke eigenvalue $-1$ and reversal of path identify that real value with $\Omega_d^+s_d(b_0/h)$. This uses the positive root number of each actual $f_d$.

Equation (7) and (6) give
$$
 C_h(B_h(b_p))\equiv-[4Fh(\Omega_d^+/\Omega)s_d(b_0/h)]^p\pmod p.
$$
It is a unit for every sufficiently large inert $p$: $\Omega_d^+/\Omega$ is a fixed nonzero algebraic number by the quadratic twist, with the fixed choice of period on both sides. Use (4) and (5), and $h^{p-1}\equiv1,\ s_d(b_0/h)^p\equiv s_d(b_0/h)$, to obtain (2). Summation and the original R102 sign $\sum J_1^2s_d=-2a_d^+\bmod p$ give (3). One can change the lift of each residue individually by (4). Averaging over the $p$ lifts and dividing by $p$ would require an additional digit.

## 3. Descent and the nonprimitive part

Each term of (1) is algebraic. For any good prime ideal $\mathfrak a$ of $\mathbf Q(i)$ away from $Fm$, arithmetic Frobenius acts on $E_1[Fm]$ by the CM scalar $w=\psi_1(\mathfrak a)$ and on $\mu_m$ by $Nw$. Consequently the norm inside the cosine and the torsion translate both undergo $v\mapsto wv$. It acts on $C_m(B)$ by $\overline{\varepsilon_d(w)}^{-p}$. Since $(w)=\mathfrak a,\ \psi_1(\mathfrak a)=w$, one has $\varepsilon_1(w)=1$. The actual twist $\psi_d=\psi_1(\chi_d\circ N)$ gives $\varepsilon_d(w)=\chi_d(N\mathfrak a)$, the character of $\sqrt d$ over $\mathbf Q(i)$. Hence $C_m(B)/\sqrt d\in\mathbf Q(i)$ by Frobenius density. Complex conjugation fixes $C_m(B)$, by conjugating $v$ in the real square lattice and $\varepsilon_d(\bar v)=\overline{\varepsilon_d(v)}$, so $C_m(B)/\sqrt d$ is rational. This argument works independently of the moving weight and of the modulus. At each prime other than 2 the Weierstrass model is smooth. The points in (1) have nonzero prime-to-residue-characteristic component, since the fixed old order contains prime divisors over both $2$ and $d$. The function $x$ and its invariant derivatives are integral away from the zero section. Thus $C_m(B)$ is integral away from 2.

In (1) for $m=p^3$, terms with $v=pw$ contribute exactly $\overline{\varepsilon_d(p)}^p p^p C_p(B)=-p^p C_p(B)$. Indeed $w$ ranges modulo $Fp^2$, its cosine depends only on $w\bmod p$, and summing its $p^2$ lifts above a given $w\bmod Fp$ uses $\sum_{S\in E[p]}K_p(Q+S)=p^p K_p([p]Q)$, directly by the absolutely convergent lattice series. Finally $\psi_d((p))=-p$ at an inert good prime. This part vanishes modulo $p^4$. The full primitive norm shell keeps its quadratic cosine and the original old weight. The remaining nonvanishing question is whether the signed sum in (3) is a unit for infinitely many inert $p$, or whether higher precision provides a nonzero leading coefficient sufficiently often.

### Earlier high-weight comparison

For the original 137 row and $p\equiv3\pmod8$, the preceding full Steinberg comparison already takes the plus second coefficient to weight $p+1$. A divided square on the conductor-$137p$ paths gives it as a combination of two critical values with one signed period, with a strictly positive characteristic-zero numerator on $(137/p)=1$. The present four-digit construction keeps each additive cusp separately and transports both original rows, for all sufficiently large inert primes, to the full height-two torsion scheme and the common angular functional. See [the earlier two-critical-value formula and its proof](https://github.com/Rogerhu12/math-research-public/blob/2b8e64a4ef38d294786f79d7478f30664b5b6cb0/topics/rank2-sha-infinitely-many-p/results/R1082-two-critical-values-on-one-supersingular-gaussian-eigenform-detect-the-original-plus-quadratic-coefficient.md).
