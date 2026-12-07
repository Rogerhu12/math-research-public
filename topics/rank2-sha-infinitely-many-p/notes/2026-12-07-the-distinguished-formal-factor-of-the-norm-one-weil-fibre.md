# The exact formal branch of the norm-one Weil fibre

Let $E:y^2=x^3+B$ be a fixed rational $j=0$ CM model, $K=\mathbf Q(\omega)$ and let $p>3$ be a sufficiently large good inert prime. Set $N=p^m$, $m\ge1$. We fix the Néron frame and the Weil orientation $e_N(P,\omega P)$. In the notation of the [cyclotomic norm-fibre note](2026-12-07-cyclotomic-norm-fibres-in-the-complete-e24-residue-pairing.md), the entire rank-$d_m$ fibre is exactly one local factor of a rational function defined over $K$, where $d_m=(p+1)p^{m-1}$.

For a CM endomorphism $\alpha$ of odd norm write $\Psi_\alpha$ for the division function with divisor $[\alpha]^*[O]-\mathrm N(\alpha)[O]$ and normalized leading term $\alpha z^{1-\mathrm N(\alpha)}$ in the Néron parameter. Put
$$
      C_N(X)=\omega^2\frac{\Psi_{N-\bar\omega}(X)}
                             {\Psi_{N-\omega}(X)} .
$$
The two norms are equal to $N^2+N+1$ and the leading constants are $p$-units. At a primitive $N$-point $P$ one has
$$
                       C_N(P)=e_N(P,\omega P).                          \tag{1}
$$
For completeness, in the complex reduced sigma frame $\Psi_\alpha(z)=\sigma(\alpha z)/\sigma(z)^{\mathrm N(\alpha)}$. For the equianharmonic lattice the quasi-period satisfies $\eta(\lambda)=\pi\bar\lambda/\mathrm{area}(\Lambda)$, so this quotient is elliptic for the two odd-norm endomorphisms used here. For $Nz=\lambda\in\Lambda$ use sigma quasi-periodicity at $\lambda$ and $\sigma(\epsilon z)=\epsilon\sigma(z)$ for $\epsilon\in\mu_6$. The prefactor $\omega^2$ cancels $\bar\omega/\omega$ and the remaining exponential is
$$
 \exp\!\left(\eta(\lambda)(\omega-\bar\omega)\lambda/N\right).
$$
In an oriented basis $(\Omega,\omega\Omega)$ this is $\exp(2\pi i\,\mathrm N(\lambda/\Omega)/N)$, exactly the orientation in (1). These analytic computations give the equality of algebraic values.

Let $t=-x/y$ at $O$. The function $C_N$ is an integral unit power series in $t$. Indeed both kernels $E[N-\omega]$ and $E[N-\bar\omega]$ have orders prime to $p$, so their nonzero sections avoid the origin even on reduction. On the good local formal model their common origin order cancels; their quotient's constant is the unit $\omega^2(N-\bar\omega)/(N-\omega)$. This constant is $1$ modulo $p$. The following is an equality of exact orders:
$$
       \operatorname{ord}_{t=0}(\overline{C_N(t)}-1)=d_m .             \tag{2}
$$
For its proof take an $\mathcal O_K/N$-generator $P_m$. The height-two formal group gives
$$
   v_p(t(P_m))=\frac1{(p^2-1)p^{2m-2}}=\frac1{e_L},
   \qquad
   v_p(C_N(P_m)-1)=\frac1{(p-1)p^{m-1}}=\frac1{e_C},
$$
the second equality following from (1) since the Weil pairing there is primitive. The coefficients of $C_N(t)-1$ belong to the unramified local base, hence have integral valuations. Terms of index at least $e_L$ all have valuation at least $1$ at $P_m$. Among smaller indices, the fractional parts of the term valuations are distinct. Thus the valuation below one is exactly $i/e_L$ for the first unit coefficient of index $i$. It follows that $i=e_L/e_C=d_m$, proving (2). This argument also fixes the multiplicity independently of the complementary zeros of the rational function.

After adjoining $\zeta=e_N(P_m,\omega P_m)$, reduction of $C_N(t)-\zeta$ still has initial order $d_m$. Weierstrass preparation gives exactly $d_m$ zeros on the open unit disc, counted with multiplicity. All $d_m$ distinct points of the norm-one Weil fibre are already there by (1). Every other zero of $C_N-\zeta$ specializes away from $O$. The function is even, and $1/x$ is an integral parameter of the quotient by $[-1]$ at $O$, with leading term $t^2$. In this parameter $s=1/x$ the monic distinguished polynomial has roots precisely $1/x(Y)$ for the opposite pairs in the Weil fibre, and has degree $d_m/2$. Reversing it and making it monic in $x$ gives exactly the polynomial $F_{m,\zeta}$ used in the globally normalized two-unit formula.

In particular one can extract the selected factor by Hensel factorization at the fixed residue point, without replacing it by the full polynomial $\Psi_{N-\bar\omega}-\omega^{-2}\zeta\Psi_{N-\omega}$. The other local factors still contribute to that full polynomial evaluated at a tame mark. The argument does not give them value one or erase their higher $p$-digits in the native pairing.
