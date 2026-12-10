# Many nonzero first ordinary logarithmic derivatives in the actual residue field

Take the original section $S=C=s_{225}$, or the original reference $S=V=a_{5625}/a_{5625}(0)$, with $S=\sigma^dR$, $d=90$. Fix a sufficiently large good ordinary prime $p=\pi\bar\pi$ in the conventions of the [single-isogeny logarithmic digit](2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). Use $\kappa=\eta_{\pi,S}/\bar\pi$ and the associated physical measure on the units. For $u\in\mathbf F_p^\times$ let
$$
        m(u)=\int_{x\bmod p=u}
             \frac{\log\langle x\rangle}{\log(1+p)}\,d\nu_{\pi,S}(x)
                                   \pmod p.                           \tag{1}
$$
All functions, linear independence and Fourier coefficients below are over $k=\overline{\mathbf F}_p$. In particular the Mellin coefficients of (1) are reductions of the first logarithmic derivatives for the actual Teichmüller twists of this measure.

For each fixed $\epsilon>0$ there is $c_{S,\epsilon}>0$ such that for any collection of nonzero Eisenstein integers $\alpha$ of distinct norms
$$
                    N\alpha\le
                c_{S,\epsilon}\frac{p^{1/3}}{(\log p)^{49/6+\epsilon}},
                                                                         \tag{2}
$$
the mass functions $s([\alpha]P)$ and first derivative functions $m([\alpha]P)^p$ for all these $\alpha$ are jointly linearly independent. Here $P=[u]A$ for the actual opposite generator specified below, $s(P)=S_{\bar\pi}(P)\bmod\pi$, and $m(P)$ denotes (1) with this indexing. In particular every $m^p+c s$ for $c\in k$ has
$$
                 \gg_{S,\epsilon} p^{1/3}/(\log p)^{55/6+\epsilon}   \tag{3}
$$
nonzero tame Mellin coefficients. This includes the original first derivatives themselves, since the Fourier characters take values in the prime field and raising to the $p$th power preserves their zeros. The six original rotations are retained.

## A formula on each individual residue class

Use $P_2=Q'_2$, $A=[\bar\pi]P_2$, $T=[p]P_2$, $c_T=B(T)\bmod p$ and $J=D\log\psi_{\bar\pi}$ in the conventions of the single-isogeny formula. On each nonzero point of the opposite $p$-kernel put
$$
           b(P)=\frac{\bar\pi B(P)^{1-p}-1}{p}\pmod p,\qquad
                 B(P)=\frac{D^2\psi_{\bar\pi}(P)}{2D\psi_{\bar\pi}(P)} .
$$
This quotient is integral before reduction and $B(P)$ is a unit. The formula without summing over $u$ is
$$
 \frac{m(P)^p}{\kappa^p}
    =s(P)\left(b(P)+c-\frac{D\log R(P)}{d B(P)}\right),\qquad
                    c=-b(A)-J(P_2)/c_T.                              \tag{4}
$$
As throughout, a product with $D\log R$ is evaluated after canceling the old zero of $R$. The same $c$ applies on the entire punctured kernel.

Here are the individual constants. Take an integer $n_u$ congruent to the Teichmüller lift of $u$ modulo $p^2$. Equations (5)–(9) of the linked source use the true $p$ children with the digit $i$ and, before summation over $u$, give
$$
 -\frac{m(P)^p c_T}{\kappa^p}
    =s(P)\left(J(P_2)+\bar\pi\frac{D\log\psi_{n_u}(A)}{n_u^2}
                           +\frac{\bar\pi}{d u}D\log R(P)\right).
$$
This uses only the trace and its derivative and therefore also holds for the reference, without imposing zero total mass. In the middle term the exact division identity is $(B(A)-n_u^{-1}B(P))/p$, and $n_u^{-1}=B(A)^p/B(P)^p\bmod p^2$. Also $c_T=B(A)^p=\bar\pi B(A)\bmod p$, with $B(P)=uB(A)\bmod p$. Substituting these equalities in the integral difference gives (4), including $-b(A)$. Passing from $s(P)$ to the reduction of the actual residue-class mass introduces only the fixed factor and generator change of the opposite-ray identity, which preserve linear independence and the support count.

For $p\nmid N\alpha$ define
$$
 q_\alpha=\frac{\bar\alpha^{1-p}-1}{p}\bmod\pi,\qquad
 H_\alpha=\frac{D\log(\psi_\alpha^d R\circ[\alpha])}{dN\alpha}.
$$
The scalar $q_\alpha$ is well defined since $K_\pi=\mathbf Q_p$, and $q_{\alpha\beta}=q_\alpha+q_\beta$. In characteristic zero, $B(P)=-p\zeta_{\bar\pi}(P)$ at the opposite division zeros, and the CM sigma division identity gives
$$
     B([\alpha]P)=\bar\alpha B(P)
                          -\frac p\alpha D\log\psi_\alpha(P).
$$
Taking the first quotient by $p$ gives
$$
 b([\alpha]P)=b(P)+q_\alpha-\frac{D\log\psi_\alpha(P)}{(N\alpha)B(P)}.
$$
In particular
$$
 \frac{m([\alpha]P)^p}{\kappa^p}
   = f_\alpha(\widetilde P)
           \left(b(P)+c+q_\alpha-H_\alpha(P)/B(P)\right),            \tag{5}
$$
where $f_\alpha=f\circ\Phi_\alpha$ on the punctured dual line of the [physical finite-field support theorem](2026-12-10-a-uniform-power-lower-bound-for-the-finite-field-mellin-support-of-the-true-first-ordinary-ray.md). Its value is precisely $s([\alpha]P)$. Formula (5) keeps the moving division-logarithm contribution and the term at the old zero in one rational expression.

## A small dilation with nonzero first quotient

For every $\delta>0$ there exists a positive rational prime $\beta\le(\log p)^{2+\delta}$ with $q_\beta\ne0$ for all sufficiently large $p$. Indeed put $Z=(\log p)^{2+\delta}$ and $k_0=\lfloor2\log p/\log Z\rfloor$. If all primes up to $Z$ had zero first quotient, every product of $k_0$ distinct such primes would be a Teichmüller unit modulo $p^2$. These are distinct positive integers less than $p^2$, and there are at most $p-1$ such classes. By the elementary prime lower bound $\pi(Z)\gg Z/\log Z$ and $\binom{n}{k}\ge(n/k)^k$, the logarithm of their count is at least
$$
       \left(\frac{2(1+\delta)}{2+\delta}+o(1)\right)\log p>\log p ,
$$
a contradiction. This uses a dilation chosen for each prime and imposes no fixed-base non-Wieferich hypothesis.

## Eliminating the moving digits on the ruled surface

Suppose there were a joint linear relation of the proposed masses and moments. Absorbing the unit $\kappa^p$, write $a_\alpha$ for the moment coefficients and $b_\alpha$ for the mass coefficients. If all $a_\alpha$ vanish, the cited finite-field support theorem applies directly. Otherwise evaluate the relation on each $[\beta^j]P$, for $j=0,1,2$. Form three rows of rational functions on the same fixed ruled surface. In row $j$ write $\gamma=\alpha\beta^j$ inside each sum and put
$$
   L_j=\sum_\alpha a_\alpha f_\gamma,\quad
   K_j=\sum_\alpha(a_\alpha q_\gamma+b_\alpha)f_\gamma,\quad
   T_j=\sum_\alpha a_\alpha f_\gamma H_\gamma .
$$
Equation (5) shows that at every lifted kernel point the rows $(L_j,K_j,T_j)$ annihilate the common nonzero vector $(b(P)+c,1,-1/B(P))$. Thus their determinant vanishes there.

This determinant is nonzero as a rational function. First suppose the largest norm among all nonzero coefficients occurs at $\alpha_0$ with $a_{\alpha_0}\ne0$. The highest fiber term of each row at the generic point of $E$ is a common nonzero multiple of
$$
           \left(1,q_{\alpha_0}+j q_\beta+b_{\alpha_0}/a_{\alpha_0},
                               H_{\alpha_0\beta^j}\right).
$$
Its determinant is, up to sign, $q_\beta(H_{\alpha_0}-2H_{\alpha_0\beta}+H_{\alpha_0\beta^2})$. The last rational function $H_{\alpha_0\beta^2}$ has a simple pole absent from both previous functions. Indeed the divisor of $\psi_\gamma^d R\circ[\gamma]$ is $[\gamma]^*\Sigma_S-d(N\gamma)[O]$, with $\Sigma_S$ the effective zero divisor of $S$. The $\beta^4N\alpha_0|\operatorname{supp}\Sigma_S|$ distinct preimages contributing to the last support outnumber the preceding two supports and $O$. All maps here are étale, and at any such new point the residue is a nonzero old multiplicity divided by $dN\gamma$, a unit denominator. This proves the assertion.

If the largest mass norm is $N\alpha_b$ strictly greater than the largest moment norm $N\alpha_a$, the highest fiber degree assigns the middle column to row $j=2$, since $N(\beta)^j(N\alpha_b-N\alpha_a)$ is strictly increasing. The first and third columns in rows $0,1$ then give a nonzero leading coefficient proportional to $H_{\alpha_a\beta}-H_{\alpha_a}$. The same preimage count supplies a new pole. These alternatives exhaust all joint relations with a moment term.

Let $D_0=\max_\alpha N\alpha$. The poles of $L_j,K_j$ occur only at fiber infinity and their orders are at most $\beta^{2j}D_0$. The same infinity bound holds for $T_j$, with at most one further vertical pole of order one over $O$: at each other pole of $H_\gamma$, the section $f_\gamma$ vanishes to at least the required order. Thus the determinant has total infinity order at most $(1+\beta^2+\beta^4)D_0$ and at most a simple vertical pole at $O$. Its zero closure off the boundary has fixed-polarization degree
$$
                              D\ll_S \beta^4 D_0 .
$$
The point bound (6) of the finite-field support theorem applies to *any* such curve containing the $p-1$ actual rigidified lifts. It gives $p\ll D^3\sqrt{\log(2D)}$. Choosing $\delta<\epsilon/4$ above and then the constant in (2) small enough contradicts this inequality. This proves joint independence. Distinct split rational primes below the norm cutoff yield the count (3) by multiplicity-one of the characters of the finite cyclic group.

For the numerator, summing (1) over $u$ is exactly the native first digit. The theorem proves that many Teichmüller twists have nonzero first digit in the reduction for each large ordinary prime. The original native digit is the single trivial-character coefficient; selecting it among the nonzero coefficients remains a separate arithmetic question.