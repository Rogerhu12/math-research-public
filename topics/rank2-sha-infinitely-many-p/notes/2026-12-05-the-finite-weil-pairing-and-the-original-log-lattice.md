# The finite Weil pairing determines the period factor in the original fourth digit

Use R1138 and R1140 on $E:y^2=x^3+17$ and embed $K$ at the split prime $\mathfrak p=(\pi)$, with $\pi\bar\pi=p$. The formal trivialization has $\eta^*d\log(1+X)=b\omega$. For $\phi=[\pi^m]$, $Q_m\in E[\bar\pi^m]$ is the unique point whose normalized Weil function $K_{\phi,Q_m}$ transforms under $E[\pi^m]$ by $1+\eta$. Put $Z=E_1^*$ and $\ell_m(u)=-p^m Z(u)$. Then
$$
 \ell_m(Q_m)\equiv\bar\pi^m b\pmod {p^m W},\qquad
 \ell_m(Q_m/f)\equiv\bar\pi^m b/\bar f\pmod {p^m W}. \tag{1}
$$
Here $W$ is the completed unramified coefficient ring. Consequently all period and higher-division factors in R1140(B) cancel:
$$
 D_\omega^{p-2}S(O)=D_\omega^{p-1}g(O)
 \equiv \delta\,\frac{\bar f^{p-1}}{\bar\pi^p}\,T_p \pmod{p^4 W}. \tag{2}
$$
The two algebraic quantities in (2) belong to the fixed field $K$; the original derivative is rational. The sign is exactly the already defined sign of R1138.

For (1) choose a nonzero two-torsion point $B$. Over $W$ it specializes to a nonzero prime-to-$p$ point; $\phi B$ and $Q_m$ are distinct even up to sign. For $Q=Q_m$ the normalized Weil function in the additive coordinate is
$$
 K_{\phi,Q}(z)=\pi^m e^{\eta_\Lambda(Q)\pi^m z}
       \frac{\sigma(\pi^m z-Q)}{\sigma(\pi^m z)\sigma(-Q)} .
$$
Its multiplier at a period $\lambda$ is one by the Legendre relation and $\bar\pi^m Q=0$ in the torus; the divisor and Laurent normalization are those of R1138. Thus
$$
 D_\omega\log K_{\phi,Q}(B)
   =\pi^m\bigl(Z(\phi B-Q)-Z(\phi B)\bigr)
   \equiv-\pi^m Z(Q)=\ell_m(Q)/\bar\pi^m\pmod {p^m}.
$$
The congruence uses the Weierstrass addition formula: the difference plus $Z(Q)$ is $(y(\phi B)+y(Q))/(x(\phi B)-x(Q))$, integral since both point reductions are nonzero and not equal or opposite. This argument needs no prior period-to-division comparison.

Now $V(t)=K_{\phi,Q}(B+t)/K_{\phi,Q}(B)$, where $t$ denotes a point of the formal group, is an integral invertible power series. Indeed its global divisor before translation is $\phi^*([Q]-[O])$. After reduction its support lies over $Q$ and $O$ under the purely inseparable Frobenius power; it avoids $B$. In the smooth local model at $B$, removing any vertical power of a uniformizer gives a unit, and division by the value at $B$ cancels that same vertical factor. For every geometric $h\in E[\pi^m]$ one has $V(h)=1+\eta(h)$ by the choice of $Q_m$. Weierstrass preparation gives the distinguished equation of the finite flat formal kernel as $[\pi^m](t)$ up to an integral power-series unit. Weierstrass division leaves a polynomial remainder of degree $<p^m$; it vanishes at all the $p^m$ distinct generic points and hence is zero. Therefore $V-(1+\eta)\in[\pi^m](t)W[[t]]$. Differentiating at zero gives $D\log K_{\phi,Q}(B)-b\in\pi^mW$. This proves the first statement of (1), as well as integrality of its left-hand side. On the opposite kernel the scalar $f$ acts as $\bar f\bmod p^m$ in the selected copy of $\mathbb Z/p^m$. For a prime-to-$p$ integer $a$, the integral division logarithmic derivative $R_a(Q)=aZ(aQ)-a^2Z(Q)$ gives $\ell_m(aQ)\equiv a\ell_m(Q)\bmod p^m$. Choosing $a\bar f\equiv1$ gives the second statement. Substitution in R1140(B) with $e=p-1$ and $v'=\bar\pi^3$ yields (2).

## Unramified and ramified integral lines

Write $\sigma$ for the Witt Frobenius of $W$. One has $\sigma b=\bar\pi b$. In fact $\sigma\eta\circ\eta^{-1}$ is a multiplicative formal-group automorphism, hence $[c]$ for $c\in\mathbb Z_p^\times$. After reduction, using $[\pi](t)=t^p$ on the special fibre,
$$
 \overline{\sigma\eta}(t^p)=\overline{\eta(t)}^p
  =[p]_{\widehat{\mathbb G}_m}\overline\eta(t)
  =[\bar\pi]_{\widehat{\mathbb G}_m}\overline\eta(t^p).
$$
Reduction of $\mathbb Z_p=\operatorname{End}(\widehat{\mathbb G}_m)$ into characteristic $p$ is injective (a nonzero scalar $p^j c'$ has first term a unit times $t^{p^j}$). This proves the assertion. Correspondingly $\sigma\mu^\times$ is the dilation $x\mapsto x/\bar\pi$ of $\mu^\times$, either by the Amice transform or by all its integral moments.

Let $T\in E[\pi]$, $\tau=\sum_{a\ne0}\omega_p(a)^{-1}\zeta_p^a$ and $\mathscr L=\sum_{a\ne0}\omega_p(a)^{-1}\log_p U(aT)$ as in R1142. Write $M$ for its fixed division normalization. Then $\mathcal M(-1)=b\mathscr L/(M\tau)$. Hence $(\mathscr L/\tau)^\sigma=[\bar\pi\bmod p]^{-1}\mathscr L/\tau$. Indeed $\mathcal M(-1)^\sigma=\langle\bar\pi\rangle\mathcal M(-1)$. Take $u=\bar\pi^3 Q_4/f$, $\lambda_0=[\ell_1(u)\bmod p]$. From R1140's $\ell_4(Q_4/f)\equiv\bar\pi^3\ell_1(u)\bmod p$ and (1),
$$
 \lambda_0=[\bar\pi b/\bar f\bmod p],\qquad
 \lambda_0^\sigma=[\bar\pi\bmod p]\lambda_0 .
$$
Therefore $L_p=\lambda_0\mathscr L/\tau\in\mathbb Q_p$ exactly. Write $b_0=b\bmod p$ and factor $b=[b_0](1+p\beta)$ with $\beta\in W$. The binomial theorem gives $b^p\equiv[b_0]^p\pmod{p^2W}$. Separately, reducing $\sigma b=\bar\pi b$ modulo $p$ gives $b_0^p=(\bar\pi\bmod p)b_0$. Since $\lambda_0=[(\bar\pi\bmod p)b_0/(\bar f\bmod p)]$, multiplicativity of Teichmüller lifts now gives
$$
 b^p/\lambda_0\equiv [b_0^p]/\lambda_0=[\bar f\bmod p]\pmod{p^2W}.
$$

The double zero in R1140 ensures $L_p,T_p\in p^2\mathbb Z_p$ locally. Combining (2) with
$\mathcal M(e)=b^{-e}(1-\pi^p/p)D_\omega^e g(O)\equiv e^2\mathcal M(-1)\bmod p^4$ gives the finite two-digit lattice comparison
$$
 \frac{T_p}{p^2}\equiv
 \frac{e^2\bar\pi^p [\bar f\bmod p]}
 {\delta M\bar f^e(1-\pi^p/p)}
 \frac{L_p}{p^2}\pmod {p^2\mathbb Z_p}.
$$
Every factor in the scalar is explicit and a unit in the selected copy of $\mathbb Z_p$. There is no additional index in the two remaining digits. At the ramified side $v_p(\tau)=1/(p-1)$; the nonzero value $\mathscr L$ puts $\tau/\lambda_0$ in the one-dimensional tame $\omega_p$-eigenline of the prime-order Lubin–Tate field. The projected log of the whole unit filtration $1+\mathfrak m^2$ in that line is $p(\tau/\lambda_0)\mathbb Z_p$, as $\log$ and $\exp$ agree integrally above the threshold $1/(p-1)$. The original rank bound puts $\mathscr L$ in $p^2(\tau/\lambda_0)\mathbb Z_p$. The two further powers needed in the original bad fourth-digit test agree precisely with those measured by $T_p/p^2$. The remaining horizontal question is whether $v_{\mathfrak p}(T_p)<4$ for infinitely many split primes.

## References

- [R1138, The original fourth digit as a self-dual étale torsion sum](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md), for the normalized Weil functions, their characters and the sign $\delta$.
- [R1140, The entire original fourth digit on prime-order torsion](../results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md), for the definition of the fixed-field sum $T_p$ and its comparison (B).
- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for $\mathcal M(-1)$, the normalization $M$ and the four-digit Mellin congruence.
- K. Bannai and S. Kobayashi, *Algebraic theta functions and $p$-adic interpolation of Eisenstein–Kronecker numbers*, Duke Math. J. 153 (2010), §§1 and 3, [arXiv:math/0610163](https://arxiv.org/abs/math/0610163).
