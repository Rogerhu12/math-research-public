# R47 — The full wild–tame coefficient as one horizontal trace on the fixed old pole set

Keep R46's genuine ordinary primes $p=\pi\bar\pi$, inert auxiliary primes $q=3\bmod4$, $q=1\bmod p$, and the actual functions $g_d$ for $d=137,219$. Let $m=p-1$, $\alpha=\bar\pi\bmod\pi$, $C_u=[\Omega u/q]$, $L(u)=\lambda_q(Nu)$ on all $u\in\mathbf F_{q^2}^\times$, and
$$
               K_{d,p}=\bar U_p D^{p-2}\bar g_d\in\mathbf F_p(E),
               \qquad U_p=(D^p-a_pD)/p!,\quad
               a_p=p+1-\#E(\mathbf F_p).
$$
The operator is the actual reduction on the smooth regular locus of R41 and may equally be applied at the generic point. The bars denote the arithmetic reduction at $\pi$. In the same orientation and once-per-$\pm$ period convention as R46, the mixed coefficient of the original $\Theta_{d,p^2q}$ is
$$
       [\Theta_{d,p^2q}]_{\ell,\lambda_q}
          =\frac{\Omega_d}{4P_d^+q}(1-\epsilon/\bar\pi)
              \sum_{u\in\mathbf F_{q^2}^\times}L(u)K_{d,p}(C_u),
              \qquad \epsilon=(p/d).                                  \tag{1}
$$
The set of geometric poles of $K_{d,p}$ is exactly the fixed old simple-pole set of $g_d$, and their orders in $K_{d,p}$ are all exactly $2p-1$. Thus this evaluation needs only tame $q$-division points and a differential operator over $\mathbf F_p$ on a fixed-pole source. The whole $q$-logarithmic sum still has to be shown nonzero.

For the calculation write $R_1(Z)=\sum_u L(u)g_d(Z+C_u)$, with integral lifts of the weights when computing characteristic-zero moments. On the ordinary formal disk let $\mu$ be its bounded additive measure in the Igusa coordinate, normalized by $d\log(1+T)=b\,\omega$. The formal period $b$ is an unramified unit. For every positive integer $j$, invariance of the differential gives the exact formula
$$
                      M_j=\int x^j\,d\mu=b^{-j}D^jR_1(O).
$$
We have $B=b^m\equiv\alpha\bmod p$. For instance over the unramified ring the invariant derivation in the multiplicative coordinate is $b(1+T)d/dT$. In characteristic $p$ its $p$th power is $b^{p-1}D$ on all functions, and on the actual ordinary elliptic curve it is $\alpha D$. This proves the period congruence.

By R46, both the primitive mass $\int_{\mathbf Z_p^\times}1\,d\mu$ and the untwisted zeroth horizontal $q$-log row vanish modulo $p$. It follows that $M_m=0\bmod p$, since $x^m$ reduces to $1$ on units and to $0$ on nonunits. Only the primitive-mass assertion is needed in the finite-difference calculation below.

For a unit $x$ the integer weight $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$ reduces modulo $p$ to $(x^{2m}-x^m)/(pm)$. Indeed $x^m\equiv1\bmod p$, and the logarithm of its principal-unit part agrees with $x^m-1$ through the first $p$-digit. On nonunits the displayed quotient is zero modulo $p$ as $m\ge4$. Therefore
$$
 I_1:=\int_{\mathbf Z_p^\times}\ell(x)d\mu
      \equiv\frac{M_{2m}-M_m}{pm}
      =\frac{p!}{pm B^2}\,(U_pD^{p-2}R_1)(O)
       +\frac{a_p-B}{pm B^2}\,(D^m R_1)(O)\pmod p .
$$
This is an integral identity before reduction: $U_p$ preserves the integral regular locus, $a_p-B\in p\mathcal O$, and $D^mR_1=B M_m\in p\mathcal O$. The second term is therefore zero modulo $p$. Wilson's formula gives $(p-1)!/m=1\bmod p$, whence
$$
       I_1=\alpha^{-2}\sum_u L(u)K_{d,p}(C_u)\pmod p .
$$
Translation commutes with $D,U_p$ by their definitions. On the other hand R46 (8), including its exact old Gauss sign, proves $I_1=-A_{11}/(q\bar\pi^2)$ for the full etale double sum entering R46 (1). Thus $A_{11}=-\sum_u L(u)K_{d,p}(C_u)$ in the residue field since $q=1\bmod p$. Substitution proves (1), with no wild orbit or Gauss denominator left implicit.

To verify the precise pole statement work at each true old pole $P$ of $g_d$. Choose the translated integral parameter $t$ with $Dt(P)=1$. The original principal part of $\bar g_d$ begins with $r_Pt^{-1}$, $r_P\ne0$, outside the fixed excluded primes. Differentiating $p-2$ times gives leading term $(-1)^{p-2}(p-2)!\,r_P t^{-(p-1)}$. By R41 $\bar U_p=\Delta_p^Z+cD$ with $Z=t+O(t^2)$ a translating parameter. If a function has pole order $j$, taking the order-$p$ translation coefficient has order at most $j+p$ and its coefficient at that top order is its original leading coefficient times $\binom{-j}{p}$. This follows from the formal group law $t(P'+Q(Z))=t(P')+Z+$ terms of total degree at least two after setting the punctured local variable at $P$. Counting total degrees in $t,Z$ shows higher terms cannot contribute to $t^{-j-p}Z^p$. For $j=p-1$ this binomial coefficient is $-\binom{2p-2}{p}=-1\bmod p$. The adjustment $cD$ has strictly smaller order. Thus every listed pole survives with exact order $2p-1$. At a regular point all positive Hasse translations preserve regularity. Finally the model, $g_d$, and the integral operator $U_p$ are defined over $\mathbf Q_p$ (with their coefficients reducing to $\mathbf F_p$), proving the asserted rationality over the prime field.

Formula (1) retains the entire tame unit orbit, including the complete norm-one fibers. For any fixed ordinary $p$ the values of this nonzero rational function on individual primitive points can vanish for only finitely many different $q$. This observation, as in the fixed-kernel warning in mother R1081, is weaker than nonvanishing of the displayed weighted trace.