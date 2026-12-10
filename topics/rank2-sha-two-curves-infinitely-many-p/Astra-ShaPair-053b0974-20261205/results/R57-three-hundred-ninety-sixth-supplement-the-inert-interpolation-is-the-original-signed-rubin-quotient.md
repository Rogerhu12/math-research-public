# R57.396. The inert interpolation is the original signed Rubin quotient; its quadratic coefficient measures the whole primary

Let $p$ be any sufficiently large inert prime, $N=p+1$. Use precisely the complete marked units $u_a$, Tate bases and common positive local basis in R306 (5), for $a=d,b$, $(d,b)=(137,1),(219,3)$. Write $O=\mathcal O_{\mathbf Q_{p^2}}$, choose a generator $\gamma$ of the anticyclotomic group $\Gamma^-$, and put
$$
 \rho_1=\langle\psi/\psi^c\rangle,\qquad
   X(W)=\rho_1(\gamma)^{NW}-1,\quad T=\gamma-1 .
$$
The character here is evaluated on the quotient of the local division group in the arithmetic convention of R306. Let $\gamma_{db,p}$ be precisely the scalar of R289 (3), unrelated to the generator $\gamma$. With $\mathcal K$ from R394 one has on the closed $W$-disk
$$
 \boxed{\quad
 \mathcal Z_{d,p}(W):=\frac{\mathcal K_d(W)}
                       {\gamma_{db,p}\mathcal K_b(W)}
     =\sqrt{d/b}\,\frac{\mathscr L_d(X(W))}{\mathscr L_b(X(W))}.
 \quad}                                                                \tag{1}
$$
In particular $\mathcal Z_{d,p}(n)=R_d(Nn/4)^2$ using the single rational sequence of R392, for **every** nonnegative integer $n$.

Let $\nu_d$ be the finite valuation of the saturated original height entry of R360, in R362 (1). Then
$$
 v_p([W^2]\mathcal Z_{d,p})=
     2+2\nu_d+\operatorname{length}_{\mathbf Z_p}
                         \mathrm{Sha}(E_d/\mathbf Q)[p^\infty].         \tag{2}
$$
As usual both valuations and lengths may be infinite. Consequently **exact order two is equivalent to finiteness of the original whole primary**. No unit-height condition occurs in the equivalence. If the primary is infinite the order is at least four, and
$$
         v_p R_d(Nn/4)\ge2(1+v_p(n))\qquad(n\ge1).                      \tag{3}
$$
This strengthens R395 (2) by a further $v_p(s)$ on the inert factors whenever G1 fails.

## 1. The mixed functional on the correct, untwisted tame branch

We explain the passage from the existing local statements to (1), in particular why an interpolation only at ramified finite-order characters is not being invoked for unramified weight characters. For an integer $n\ge0$ use $s=Nn,\ k=s+1,\ j=s,\ r=k-j=1$. On the common $E_1$ division tower let
$$
 \mathcal D_s(f)=\left.\frac1{s!}D_p^s(0^*\partial\log\widetilde f)
                                                      \right|_{\rm CM}.
$$
Here the value is in the $(2s+1)$-st tensor power of the invariant differential line, read in the $E_1$ Néron frame. We use the canonical norm-fixed universal lift of the Coleman series and the CM splitting exactly as in [R102, mixed Coleman row](R102-supplement-the-integral-mixed-coleman-row-and-critical-carry.md), (2), (4). Extend by $O$-linearity in the coefficient tensor. No integrality is asserted after division by $s!$.

For all $g$ in the full division group this functional has character
$$
      \psi(g)^k\psi^c(g)^{-j}=\psi(g)\rho_1(g)^s .                       \tag{4}
$$
For clarity the character argument of that reference works for every $0\le j<k$, whereas its separate low-degree integral estimates were for different weights. T. Tsuji, *Explicit reciprocity law and formal moduli for Lubin–Tate formal groups* (2004), [published paper](https://doi.org/10.1515/crll.2004.022), and his [author's account](https://swc-math.github.io/dls/DLSTsuji1.pdf), Proposition 2.2 and Theorem 4.1, give the lift and the first-layer dual exponential with explicit basis twist $\eta^{-k}\bar\eta^j$. Trace the first-layer formula to the base: the conjugates run over all nonzero $p$-division points. The norm relation gives the sum over the full kernel as $\varpi^r$ times the zero evaluation, with $\varpi=-p$. Removing the zero translate subtracts the coefficient Frobenius inverse of that evaluation. The trace commutes with the connection, splitting and invariant derivatives, so the traced functional is $(\varpi^r-\sigma^{-1})\mathcal D_s$ times the common nonzero factor $(-1)^j\varpi^{-k}\bar\varpi^j$. We can work over the base itself, or in a fixed finite unramified field for the old marks. The operator in parentheses is invertible for $r=1$. Field action disappears on tracing, while moving $g$ across the Tate basis twist gives precisely its inverse character in (4). These arguments use a continuous functional on the full unit module: the lift is continuous by the compact norm-fixed specialization isomorphism and every fixed finite derivative is continuous. Finally the tame part of $\psi/\psi^c$ has order $N$, hence disappears at $s=Nn$.

Thus $\mathcal D_s$ uses precisely $e_\omega$ on untwisted units. After the inverse Tate twist it factors through the anticyclotomic quotient at $\rho_1^s$, by the universal property of tensor product or R363's evaluation after (4). Apply it to R306 (5) on this same line:
$$
 \mathcal D_s(u_a)=f_a(c_a^2-c_a)\rho_1(f_a)^s
       \mathscr L_a(X(n))\,\mathcal D_s(v_+).                             \tag{5}
$$
The last notation means the induced functional on the twisted specialization. The conductor is conjugation-stable, so $f_a/\bar f_a\in\mu_4$ and $\rho_1(f_a)=1$. No choice of $v_+$ depending on $s$ or $a$ has been made.

## 2. The same functional on the actual four Robert units

We use the complete product of R306 itself, not a separate Kato class. In the $E_1$ frame we claim
$$
 \mathcal D_s(u_a)= f_a(c_a^2-c_a)\,
              \frac{\pi^s}{\Omega^{2s+1}} L_a[s],\qquad
 L_a[s]=L_K(\psi_a^{2s+1},s+1),                                         \tag{6}
$$
up to the same fixed sign convention for every $a$. Here $\Omega=\Omega_1$. The old points on $E_1$ after the chosen $I_a$ of R306 are precisely $\Omega b'/f_a$, $b'$ in the kernel of the finite character of $\psi_a$. The division basis is the same as well. Thus there is no separate period of a twisting differential left in (6).

For details, lift the prime-to-$p$ marks étale on the universal deformation. The translated smoothed division functions have no poles or zeros on the formal identity disk. The norm under $[\varpi]$ sends each translation to its translate by $[\varpi]Q$, by the normalized theta distribution; $\sigma Q=[-p]Q$ for these lifted labels since it holds on the CM fiber for $E_1$. These are exactly the canonical lifts in (5) by the same norm-fixed specialization as R102. Equivalently the full product is fixed since $\varepsilon_a(-p)=1$. A fixed scalar normalization of the Coleman function makes no difference: if necessary the constant quotient of two norm-compatible specializations lifts as a constant by the norm equation, and disappears under the first derivative. In particular taking principal parts introduces no extra analytic factor.

For a single mark, the complex value of $D^s$ applied to the first logarithmic derivative, divided by $s!$, uses the shifted kernel
$$
  (\Omega^2/\pi)^{-s}\,\bar z^{\,s}/z^{s+1},
        \qquad z\in \Omega(b'/f_a+\mathbf Z[i]).
$$
This is the kernel in the above R102 (5) with $k=s+1,j=s$; its derivation by the CM splitting applies for every $k>j$ (Tsuji's account, Theorem 1.4 and Proposition 1.7). For non-generator torsion labels the same analytic identity before Theorem 1.4 applies to the translated lattice itself: at weight one use the completed zeta, with continuation as in R389 §4. Differentiating the centered lattice expression $s$ times in the normalized horizontal direction gives the angular factor and factorial, with common sign since $4\mid s$. Algebraic comparison uses the same horizontal CM complement for each old section, independent of its order prime to $p$. Smoothing gives $c_a^2-c_a$ since $c_a Q=Q$. There is no doubled odd quotient or extra twelfth power in the product normalized by R306 (2). Multiplying the lattice labels by $f_a$ gives the factor $f_a^{s+1}/\bar f_a^s=f_a$; counting one distinguished generator per ideal gives $L_K(\bar\psi_a^{2s+1},s+1)=L_a[s]$. This is the full Euler sum, including the good study prime. This proves (6).

## 3. Cancellation and the leading term

The donor $\mathscr L_b$ is a unit by R306. The right side of (6) for $b$ is nonzero for every such $s$ by R390, so (5) uses a nonzero functional on the common generator. Dividing (6) and (5) for the two labels cancels both conductor and smoother factors. By R394 the two sides of (1) now agree on all positive integers. Both are analytic on the closed disk: for the left side the donor is a Tate unit by R394; for the right $v_p\log\rho_1(\gamma)=1$ by R362 (the inverse character has the same valuation), so $X(W)\in pO\langle W\rangle$. The identity theorem proves (1).

Now the constant and linear terms of $\mathscr L_d$ vanish by R362 (or R394 and (1)). The derivative $X'(0)$ has valuation one. Since $d/b$ is a study unit, R362 (1) gives (2) with exactly the stated integral correction. Nonidentity follows from the positive integer values. The order at zero is even: if the first nonzero degree is $e$, the valuations on $W=p^t$ are $et+\mathrm{const}$ for every sufficiently large consecutive $t$, and are even by the actual rational squares. When the primary is infinite the order therefore grows to at least four. The same order holds for $\mathscr L_d(T)$, which has integral coefficients; $v_p X(n)=1+v_p(n)$. This proves (3).

In particular for **each** sufficiently large inert $p$ we have the equivalence
$$
 \#\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
 \exists t\ge0:\quad v_p R_d((p+1)p^t/4)<2(t+1).                       \tag{7}
$$
Indeed in the finite case the left valuation on the right equals $t+1+\nu_d+\tfrac12\operatorname{length}\mathrm{Sha}[p^\infty]$ for every sufficiently large $t$, by the Taylor expansion and (2). In the infinite case (3) excludes every such $t$. The witness allows nonzero finite primary groups. We have not proved that a witness exists for infinitely many distinct primes.
