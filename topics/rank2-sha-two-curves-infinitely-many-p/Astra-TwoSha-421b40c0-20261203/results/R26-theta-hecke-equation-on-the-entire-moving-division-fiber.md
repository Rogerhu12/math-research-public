# R26 — The unramified theta Hecke equation on the entire moving first-division fiber

**已证明；中间进展。** Work at a sufficiently large inert $p$ on either reference chart of the fixed weight-one theta section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Set $M=p+1$, and write $A=-b^2$, $z(t)=-27t^2/(4A^3)$ in the primitive family $y^2=x^3+Ax+t$. Use $B,U$ and the exact first-division roots and scalar of [R17](R17-actual-first-division-period-roots-and-entrywise-quadrature.md). In the source chart the square-CM period coordinate is $X_s(t)=tU(t)/B(t)$ and the basepoint is the original marked source. In the target chart centered at the unramified Frobenius of that marked source use
$$
                   v(t)=B(t)/(tU(t)).
$$
At the $M$ actual first-division points $t_C$ on the target one has $v(t_C)=0$ and $\lambda_C=L_p t_CU(t_C)$ with the same unramified unit $L_p$. Distinguish the two marked charts even though the underlying equations and the periods have identical rational coefficients.

Let $t_C(t)$ be the analytic target parameter of the deformation of the actual isogeny with source parameter $t$, $t_C(0)=t_C$. Write $\lambda_C(t)$ for the multiplier between the two primitive frames. Then, as analytic germs,
$$
   v(t_C(t))=-\frac{L_p^2}{p}X_s(t),\qquad
   \lambda_C(t)B(t)=L_p\,t_C(t)U(t_C(t)).                         \tag{1}
$$
In particular the first formula has exactly the same scalar on every moving quotient. Let $\tau_C(w)$ be the inverse branch of $v$ at $t_C$ with $\tau_C(0)=t_C$. For the **target-marked** scalar theta section $F_\theta$ put $S(t)=tU(t)F_\theta(t)$. Its genuine unramified Hecke relation gives
$$
        \boxed{\qquad \sum_C S(\tau_C(w))=0 \qquad}                \tag{2}
$$
on the entire open disk $|p|^{1/M}|w|<1$, with the branches interpreted on any smaller closed geometric disk. In particular (2) gives the exact arithmetic traces
$$
  \sum_C (\mathcal D^j S)(t_C)=0\quad(j\ge0),\qquad
      \mathcal D=-(1-z(t))\,t^2U(t)^2\frac{d}{dt}.                \tag{3}
$$
These are ordinary unweighted traces, not the distinguished $1/s_C$ Fourier component of the arithmetic criterion.

### Source and target at a moving isogeny

After restricting to a small characteristic-zero analytic neighborhood of the source, each cyclic kernel $C$ lifts uniquely as an étale section of the scheme of $p$-lines. The quotient and its prime-to-$p$ level are transported along this section. This gives $t_C(t)$ and $\lambda_C(t)$; the algebraic marked correspondence is étale over the source in characteristic zero. Choose a nonreal Gaussian $\alpha\equiv1$ both at the full tame marking and modulo $p$, with $\gamma=\bar\alpha/\alpha$ of infinite order (for example $1+ipK_0$ for a positive integer $K_0$ divisible by the marking level). At the source take the prime-to-$p$ branch $A_s$ corresponding to $[\alpha]$. At the canonical target take $A_t$ corresponding to $[\bar\alpha]$, the conjugate action under the relative Frobenius of the reduced first isogeny. The mother isogeny square identifies the latter at each actual quotient with the branch induced by $[\alpha]$ on that quotient. The same square holds as an identity of germs:
$$
                 A_t(t_C(t))=t_C(A_s(t)).
$$
Indeed the two coprime finite kernels deform the composite quotient by their sum, their images lift uniquely on the respective étale torsion, and $\alpha C=C$ by the congruence modulo $p$. The congruence at the full tame level identifies the markings. The target normalized parameter uses the unique fourth-root rescaling reducing to the chosen chart at the marked origin, exactly as for the actual nodes.

The characteristic-zero period identities for the Gaussian branches give $X_s(A_s)=\gamma^{-1}X_s$ and $v(A_t)=\gamma^{-1}v$. The second identity is first cleared of its formal denominators, then evaluated near $t_C$ where $tU(t)$ is nonzero. Consequently $v(t_C(t))$ is an analytic zero at the source center with eigenvalue $\gamma^{-1}$. Expanding it in the characteristic-zero coordinate $X_s$ shows it equals $d_C X_s$ for one scalar $d_C$, since $\gamma$ has infinite order.

To compute $d_C$ with the primitive frame use Kodaira–Spencer naturality. In this fixed Weierstrass chart $\operatorname{KS}(\omega^{\otimes2})$ is a fixed nonzero constant times $dt/(1-z(t))$. Indeed the pairing of $\omega$ and its Gauss–Manin derivative is the period Wronskian in a horizontal basis, and the two independent primitive periods $B,tU$ have Wronskian $1/(1-z)$. The same constant occurs at source and target because both underlying charts and differentials are the same rational family. Pullback by a degree-$p$ isogeny multiplies the alternating cohomology pairing by $p$ and sends $\omega_t$ to $\lambda_C(t)\omega_s$. The term from differentiating $\lambda_C(t)$ pairs $\omega_s$ with itself and vanishes. Thus
$$
 \frac{t_C'(t)}{1-z(t_C(t))}
      =\frac{\lambda_C(t)^2}{p(1-z(t))}.
$$
Together with $X_s'=1/((1-z)B^2)$ and $v'=-1/((1-z)t^2U^2)$ this gives
$$
 d_C=-\frac{1}{p}
 \left(\frac{\lambda_C(t)B(t)}{t_C(t)U(t_C(t))}\right)^2 .
$$
At $t=0$ the ratio is the exact $L_p$ of R17. On the disk of germs the quotient of this ratio by $L_p$ has square one and value one at the center. This proves both equalities in (1).

### Unramified Hecke action on the correct full-level component

The R23 theta is a finite-adelic vector in the automorphic induction of a character of $\mathbf Q(i)$. At $p$ its level is hyperspecial. Since inert Frobenius is outside the index-two inducing subgroup and the character is unramified there, its Satake trace is zero. Both the spherical double coset of $\operatorname{diag}(p,1)$ and that of $\operatorname{diag}(p^{-1},1)$ act by zero: the inverse Satake trace is the first trace divided by the nonzero determinant. Thus the corresponding unramified Hecke equation is an identity of the fixed full-level modular section, independently of the uniform normalization of the spherical generator.

In its geometric outgoing form the operator on a weight-one section is $(1/p)\sum_C\lambda_C(t) F_\theta(t_C(t))$ in the source frame (using the usual classical $T_p$ normalization for outgoing cyclic quotients). To identify its component, on the union of all full-level components the $p$-adic superlattices of index $p$ give exactly these $p+1$ quotients. The representative is the identity at every prime other than $p$, so the prime-to-$p$ full Tate label is the image of the original label under the quotient map. Its Weil pairing is the original one to the $p$-th power: the target is the determinant-$p$ component with precisely this transported marking. If one uses the opposite spherical representative, it differs by reversal and a common central diamond, and acts by zero as well. The weight factor in the outgoing formula follows directly by putting the differential $\omega_t/\lambda_C(t)$ on the quotient so its pullback is the source differential. All actual target points reduce to the Frobenius of the marked source and therefore use the same local germ of the adelic section at that marked canonical target. No point is independently moved to the source's symplectic component. This is why the zero Hecke equation applies to this specific unweighted sum. If the entire marked algebraic vector and its coefficients are simultaneously conjugated, the statement is unchanged: $T_p$ is algebraic and commutes with that conjugation. Concretely the dihedral representation has rational traces $0$ at inert primes and $\theta(\mathfrak p)+\theta(\mathfrak p)^{-1}\in\{-2,0,2\}$ at split primes; $\theta$ and $\theta^{-1}$ induce the same representation. Moving only the marked point instead uses the same original full-level section on its other component, where the identical Hecke equation already holds.

Now multiply the zero equation by $B(t)$ and use (1). Since $w=-L_p^2 X_s(t)/p$ is a nonzero scalar times a parameter, (2) follows at $w=0$ as an analytic identity of germs. For its continuation, the $M$ branches solve $B(\tau)=w\tau U(\tau)$. On the scaled disk $\tau=ey$, $e^M=p$, the reduction of the left side minus the right side for $|ew|<1$ is the same separable polynomial $1-D_b^2 y^M$ as at $w=0$. More explicitly on each closed disk $|w|\le R<|e|^{-1}$, use Hensel lifting over its integral Tate algebra at each of the distinct residue roots. The derivative in $y$ is a unit, the error relative to a lifted root has norm strictly less than one, and the usual Newton iteration converges uniformly. The resulting branches agree with $\tau_C$ at zero and on nested disks by uniqueness. The analytic identity theorem then proves (2) there. Differentiation and the Wronskian give (3).

### What is forced by the fixed fourfold symmetry

When the marked theta Taylor spectrum has only indices $4\mid m$ in $F_\theta=q\sum_m\kappa_{\theta,m}X^m$ (proved for the actual section in [R25](R25-order-four-theta-germs-and-full-hadamard-squares.md)), the integral $\mu_4$ action from [R24](R24-exact-integral-angular-coordinates-and-original-multiplication-matrix.md) satisfies $S(A_\zeta(t))=\zeta S(t)$. Here $A_\zeta$ scales $X$ by $\zeta$, while $tU$ scales by $\zeta B(A_\zeta)/B$. Since $v(A_\zeta)=\zeta^{-1}v$ and these maps permute the actual nodes, the trace $T(w)=\sum_C S(\tau_C(w))$ then obeys $T(\zeta^{-1}w)=\zeta T(w)$. This symmetry alone kills all Taylor degrees except $j\equiv3\bmod4$. Equation (2) also kills every degree in that remaining class.

For clarity the remaining class can genuinely occur for a general integral analytic fourfold-equivariant test on this disk. Take $g(t)=t^{4M-3}$ and project its fourfold character by $S_*(t)=4^{-1}\sum_{\zeta^4=1}\zeta^{-1}g(A_\zeta(t))$. Then $S_*(A_\zeta)=\zeta S_*$. Its trace's cubic coefficient equals that for $g$, by the preceding branch permutation and $3+1\equiv0\bmod4$. For $k=4M-3$ the sum $\sum_C\mathcal D^3(t^k)(t_C)$ has valuation exactly $4$. Indeed after $t=ey$, $e^{-1}\mathcal D=-(1-z(ey))y^2 U(ey)^2\partial_y$ reduces to $-y^2\partial_y$, so after division by $e^{k+3}=p^4$ the sum reduces to $-k(k+1)(k+2) M D_b^{-4M}$, a unit for the primes here. This example tests the finite symmetry on analytic functions; it makes no assertion that $S_*$ is a globally automorphic theta section.

The nontrivial identities (2)–(3) concern the unweighted trace on complete fibers. A bound on a nontrivial angular character of the corresponding fiber traces, or an identity controlling products of their entries in a fixed global matrix, requires additional arithmetic information.
