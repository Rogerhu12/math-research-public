# The first term of a norm-one value at every true pole in the odd gluing

Keep $p,f,n=fp,r,\mu,\lambda,u,A_\pm$ and the canonical set $\mathcal D$ of three even marks from [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md). Set
$$
                  b_r=\frac{r+\mu^2-f\mu}{2f},\qquad
                  z_*=\frac f2-\mu .
$$
Here $b_r$ is integral by $r\equiv-\mu^2\bmod f$ and parity, and $b_r\asymp\sqrt p$ for large $p$. Use the algebraic weight-eight forms $s_m$ of [the individual evaluation construction, §1](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). Normalize them by the elliptic discriminant squared and the graph isogeny as there. More precisely, for an elliptic differential $\omega$ let $\eta_\pm$ satisfy $\pi_\pm^*\eta_\pm=\omega_1\wedge\omega_2\wedge\omega_3$, and set
$$
        D_{\pm,m}=\frac{s_m(A_\pm)/\eta_\pm^{8}}
                              {(\Delta_E/\omega^{12})^2},\qquad
        V_\pm=\prod_{m\in\mathcal D} D_{\pm,m},\quad
        W_r=V_+/V_- .
$$

**Theorem (proved).** If $j(E)$ is nonintegral then these products are nonzero. Whenever nonzero, also for integral sources, $W_r\in K^\times$ has norm one and height $O(h(j(E))+\log p)$. At every true pole $q$, write $Q$ for the Tate parameter, $T=Q^{1/p}$ and $d=-v_q(j(E))/p\ge1$. In the Tate basis $(\zeta_p,T)$ use $\alpha=u_{11}$ and $\gamma=u_{21}$. Then
$$
    W_r=1+16\,\zeta_p^{\alpha b_r/\gamma}
       \left(\zeta_p^{z_* /(f\gamma)}-\zeta_p^{-z_* /(f\gamma)}\right)
              T^{b_r}\pmod{v_q>b_r d}.                            \tag{1}
$$
Exponents of $p$-th roots are computed in $\mathbf F_p$. In particular $v_q(W_r-1)=b_r d$ at every such pole. In the whole family a given $b_r$ occurs at most $(f-1)/2$ times when one choice is used per $r$.

## 1. Descent and Fourier expressions

The normalized individual values are algebraic, scaling the differential cancels, and the three factors are permuted over $K$. Conjugation interchanges $V_+$ and $V_-$ by the construction. In the angular differential frame the comparison of $s_m$ with $\theta_m^{16}$ is a common constant. This follows from the analytic comparison in the individual evaluation construction and the transitivity on even marks, as in [the swapped-ratio proof, §2](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md). The angular matrix has determinant $\pm f$ in both cases. Hence $W_r$ is exactly the quotient of the two products of sixteenth powers. This argument uses the differential normalization, since the numerator and denominator here evaluate two possibly different polarized varieties.

The formal series comparison at a true pole is the same algebraic Fourier comparison as in §2 of the swapped-ratio proof. One can work on the full elliptic level $8fp$, with the scalar graph at $f$ constant and the $p$-graph specified in the Tate basis. The two quotients are algebraic on this same marked family. The complex identities after clearing the common Hodge factors are identities of formal series with algebraic coefficients by Fourier uniqueness. The Tate coordinates and the displayed series converge at the pole over a finite extension. Equivalently one may first clear denominators in a Weierstrass chart with the torsion basis as in that proof. Off the zeros of the chart denominators the equality then follows from the convergent identity, and it extends at regular points by continuity. For the individual $D_{\pm,m}$ one uses the same comparison with the discriminant and the fixed frame factor, so a nonzero leading theta term also proves nonvanishing of the individual evaluations.

In the character basis of the odd gluing, take the summation coordinates $(k,y,x)$ with $x,y\in\mathbf Z$, $z=f k+z_1y$ in original coordinates. For $[0,0]$ and $[0,e_0]$ take $k\in\mathbf Z$ with the extra sign $1,(-1)^k$ respectively. For $[e_0,0]$ take $k\in\mathbf Z+1/2$ without a sign. Apart from that sign the terms are
$$
          T^{(B[x,y]+z^2)/(2f)}
          \zeta_p^{(\alpha(r y^2+z^2)\ \pm 2yz)/(2f\gamma)}.        \tag{2}
$$
Here $B=\operatorname{adj}(M)$. This follows from (3)–(5) of the odd gluing, with entries of $C_\pm$ divisible by eight so the half-indices give the claimed $p$-th roots. Fractional powers of $T$ are taken compatibly on the same chart.

## 2. The first binary contribution

For each mark the full series on the vertical axis $x=y=0$ is identical for the two signs. In the integral-$k$ cases it starts with one. In the half-integral case it starts with
$$
                   2 T^{f/8}\zeta_p^{\alpha f/(8\gamma)} .
$$
The only shortest nonzero binary vectors are $(0,\pm1)$ of length squared $r$. All others have cost at least $\min(4r,n/r)=4r$ in $B$ by the range of $r$.

For $y=1$ and $x=0$ the possible $z$ are congruent to $-\mu$ modulo $f$ for integral $k$, and to $f/2-\mu$ modulo $f$ for half-integral $k$. The unique smallest absolute representatives are respectively $-\mu,z_*$. The opposite binary vector gives the opposite representatives with identical terms. Thus the integral-$k$ series have first binary cost $(r+\mu^2)/(2f)=b_r+\mu/2>b_r$ relative to their vertical terms. For the half-integral mark the first relative cost is
$$
                     (r+z_*^2)/(2f)-f/8=b_r .
$$
Its two opposite terms divided by the leading vertical term give
$$
                 T^{b_r}\zeta_p^{\alpha b_r/\gamma\ \pm z_* /(f\gamma)}.
$$
All higher vertical terms disappear upon taking the quotient of the full vertical series, and using them to divide this first correction only changes terms of strictly larger cost. This proves (1) after taking the sixteenth powers. The leading vertical coefficients and the displayed difference are units since $q\ge2p-1$ and $2z_*=f-2\mu$ is nonzero modulo $p$. The multiplicity bound follows by solving for $r$ once $b_r,\mu$ are fixed.

## 3. Uniform heights

At potentially good finite places $v(D_{\pm,m})\ge-Cv(2)$ by the individual evaluation construction. The same argument applies because both isogenies and the maps factoring $[fp]$ extend on good models. At a true pole the angular frame factors are units for sufficiently large $p$ since $q\ge2p-1>f$. The leading terms just computed give $v(D_{\pm,m})\ge-2(-v_q(j(E)))$, the negative term coming from the squared discriminant. These bounds may also be read using the fixed absolute comparison factors in [the pairwise height proof, §1](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md), since only finitely many choices of $f$ occur.

At each complex embedding take the elliptic fundamental domain, with $L=p^{-1}\log|Q|^{-1}\gg p^{-1}$. The theta series is $O((1+L^{-1/2})^3)$ in absolute value by a Gaussian sum. To see uniformity despite the original shear, complete the square in $y$ to get $B[x,y]=r(y-nb x/r)^2+(n/r)x^2$. Sum first over $k$ with any real shift $z_1 y/f$, then over $y$ with the indicated shift, then over $x$. This gives the bound since $f$ is bounded and $r,n/r\ge1$. As the elliptic discriminant in this frame is comparable in absolute value to $|Q|$, we obtain
$$
              \log^+|D_{\pm,m}|\le 2\log^+|j(E)|+O(\log p).
$$
Summing gives $h(D_{\pm,m})\le 2h(j(E))+O(\log p)$ and proves the stated bound on $W_r$. At a potentially good prime $q\nmid 2fp$, a nonzero valuation of $W_r$ requires a vanishing even characteristic on at least one of the two geometric reductions, by the same evaluation construction.
