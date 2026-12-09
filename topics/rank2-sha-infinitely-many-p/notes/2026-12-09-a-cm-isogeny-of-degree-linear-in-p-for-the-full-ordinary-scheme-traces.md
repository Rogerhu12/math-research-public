# A CM isogeny of degree linear in p for the full ordinary scheme traces

Let $E:y^2=x^3+c$, $c=225$, $M=90$, and keep the ordinary marking, differential $\nu$, four fixed functions $F_s$ and finite étale coordinate algebra $A$ from [the two complete Teichmüller scheme traces](2026-12-09-two-full-scheme-traces-on-the-ordinary-etale-kernel-for-the-second-and-third-teichmuller-coefficients.md). Put $p=\pi\bar\pi$, $a_p=\pi+\bar\pi$, with $\pi$ a uniformizer at the marking. Work at sufficiently large good ordinary primes. Denote by $Z$ the reduced Weierstrass zeta function of the original CM lattice. At the fixed old simple poles $B$ the residues against $\nu$ of $F_s$ are $r_BZ(B)^s$, and $F_0=F$. All four are regular at the origin, with $F(O)=0$.

For an Eisenstein integer $b$ of odd norm let $\psi_b$ be a division function with divisor $[b]^*[O]-N(b)[O]$, and let $J_b=d\log\psi_b/\nu$. The divisor is principal since its finite kernel has odd order. The logarithmically differentiated equianharmonic sigma quotient gives
$$
               J_b(z)=b Z(bz)-N(b)Z(z).
$$
For completeness the quotient $\sigma(bz)/\sigma(z)^{N(b)}$ has constant translation multipliers: the terms linear in $z$ cancel by CM and $G_2^*=0$. Its logarithmic derivative is elliptic, with the displayed residues and oddness, hence agrees with that of the algebraic division function. Its possible constant difference is zero by oddness. This suffices without fixing a scalar of the quotient.

Choose $k\in\{90,180\}$ such that $\alpha=1+k\bar\pi$ is a unit at the marking. At most one of the two choices can fail for $p>5$. Then $(\alpha,90\bar\pi)=1$ and $N(\alpha)$ is prime to $p$. It is odd and
$$
          N(\alpha)=1+k a_p+k^2p=O(p).
$$
The fixed implied constant is uniform in $p$. Define the rational function
$$
                H(z)=\frac{\bar\pi}{k\alpha}J_\alpha(z).
$$
It is integral away from its pole divisor at the marked good prime. Indeed $[\alpha]$ is étale there on the smooth model and the normalized logarithmic derivative of its division function is integral at sections disjoint from the kernel. The scalar is a local unit. The element $\alpha$ is one on the old $M$-torsion and on $E[\bar\pi]$. Hence on all the nonzero points of both groups one has the exact characteristic-zero equality
$$
                          H(y)=-p Z(y).                              \tag{1}
$$
On $A$ the old $K_p=J_{p+1}$ is $(p+1)H$. Therefore $H$ is a unit in $A$ and $W_H=(H^{p-1}/a_p-1)/p$ is integral there. The reduction of $W_H-W_p$ is a constant, since $(p+1)^{1-p}$ is one modulo $p$ and $K_p^{p-1}/a_p$ is one modulo $p$. After the two lower moments have vanished, such a common shift preserves the quadratic test and, on its zero locus, the cubic test. Reduction of $H^{-s}$ on $A$ agrees with the reduction of $K_p^{-s}$.

## A trace identity for all four old functions

With the unnormalized function-field trace for $[\alpha]$, for $s,j\ge0$, $s+j\le3$, one has in characteristic zero
$$
               \alpha^{-1}\operatorname{Tr}_{[\alpha]}(H^jF_s)
                            =(-p)^jF_{s+j}.                           \tag{2}
$$
First $\operatorname{Tr}_{[\alpha]}F=\alpha F$. Indeed the individual terms $\Psi_B(Mz)$ defining $F$ have nontrivial characters under translations by $E[M]$. Trace preserves each such character since $\alpha=1\bmod M$. Its trace has the same poles and residues as $\alpha\Psi_B(Mz)$: the pole supporting the origin in the output has just one pole in its fiber, and translation gives all the others. The difference is a regular function in a nontrivial character. Consequently $\sum_{S\in E[\alpha]}F(S)=\alpha F(O)=0$.

For the other entries of (2), the old poles are mapped identically and their residues, after division by $\alpha$, are $r_B Z(B)^s H(B)^j$. These agree with the right side by (1). The only other possible pole in the trace is $O$, of order at most $j$. The function has character $v^{-(s+j)}$ under each $v\in\mu_6$. For $s>0$, $s+j\le3$ rules out every negative exponent in that range. For $s=0$ and $j>0$ only order $j$ is possible. The nonzero points in $E[\alpha]$ all have the same simple-pole residue for $H\nu$. The possible different residue at $O$ contributes nothing to this leading term because $F(O)=0$. Its coefficient is therefore zero by the preceding kernel sum. All remaining cases of (2) have nontrivial character, so equality of principal parts gives equality of functions. This calculation retains the original old character and the complete pole divisor of $F$.

## A single return kernel contains every required residue

For $j=2,3$ form the characteristic-zero function
$$
 g_j=\frac{H^{p-1}}{a_p}
       \sum_{s=0}^j{j\choose s}
        \left(\frac{1-H^{p-1}/a_p}{p}\right)^{j-s}
                  F_sH^{-s}.                                        \tag{3}
$$
This expression is polynomial in $H$ with coefficients in the fixed functions, since $p-1\ge j$. In particular the moving zero divisor of $H$ introduces no poles. On $A$ all terms are integral, and the factor in front is one modulo $p$. Thus testing both $\operatorname{Tr}_A g_j$ modulo $p$ gives exactly the simultaneous test in (2)–(3) of the linked comparison.

Apply the residue theorem to $g_j\,d\log\psi_{\bar\pi}$. At the nonzero points of $E[\bar\pi]$ its residues sum to $\operatorname{Tr}_A g_j$. At an old pole $B$, the residue of $g_j\nu$ is exactly
$$
         r_B\frac{H(B)^{p-1}}{a_p}
          \left(-\frac{H(B)^{p-1}}{p a_p}\right)^j.                 \tag{4}
$$
In fact $Z(B)=-H(B)/p$, and the binomial sum in (3) evaluates to the indicated power. If $H(B)=0$ this same identity holds polynomially, using the positive exponents $p-1-s$. Since $Z(B)$ is integral outside a fixed finite set, (4) has valuation at least $(j+1)(p-1)-j$. The additional factor $J_{\bar\pi}(B)$ is integral: $B$ has order prime to $p$, and the primitive divisor of the separable isogeny at this place is disjoint from its reduction. All other poles are in $E[\alpha]$, including the origin. We obtain
$$
 \operatorname{Tr}_A g_j\equiv
         -\sum_{S\in E[\alpha]}
             \operatorname{res}_S(g_j\,d\log\psi_{\bar\pi})
                                       \pmod p .                     \tag{5}
$$
The sum on the right is integral as a whole by the exact residue theorem and (4). Its individual residues are taken in characteristic zero before reduction of the sum. The whole kernel has $O(p)$ geometric points. The precision-$p$ reduction of the original test is still applied after the complete weighted trace. In particular the high powers and the explicit divisions by $p$ in (3) must be retained.

## The second-kind Frobenius term

Write $\varphi=[\pi]$, the canonical Frobenius lift of this ordinary CM reduction; its reduction on $E/\mathbf F_p$ is the $p$-power Frobenius under the chosen convention for $\psi$. On the formal completion of the open curve with $O$ removed the rational function $\Phi_\pi=J_\pi/p$ is integral. To check the division, normalize $\psi_\pi$ by a scalar to have zero vertical valuation. Its whole horizontal divisor meets the special fiber only at $O$ since the kernel of $[\pi]$ is connected. It is a unit on the formal completion in question. Its reduction is a unit on the affine elliptic curve minus one point and therefore constant by the degree of a principal divisor. Thus $d\log\psi_\pi$ is divisible by $p$ on this open formal scheme.

Differentiation gives $d\Phi_\pi=x\nu-\bar\pi^{-1}\varphi^*(x\nu)$. Its reduction is the unique odd primitive of $x\nu$ with pole order at most $p$ at $O$. The degree bound follows by extending the disjoint generic function and its poles using the relative effective divisor $[\pi]^*[O]$: its special fiber is $p[O]$, and the now integral rational function times this divisor has no other horizontal or vertical poles. A difference of two such primitives would be in $k(E)^p\cap L(p[O])=k$, and oddness kills the constant. Explicitly, with $b=(p-1)/6$, this reduction is the following finite polynomial:
$$
 R_p=\sum_{i=0}^{b-1}d_i x^{3i+2}y,\qquad
 d_0=(4c)^{-1},\qquad
 d_{i+1}=-\frac{6i+7}{(6i+10)c}d_i
                        \quad(0\le i<b-1).                          \tag{6}
$$
Indeed differentiation of $x^l y$ gives $((2l+3)x^{l+2}+2lc x^{l-1})\nu$. The lowest term gives $x\nu$, the consecutive terms cancel, and the last coefficient of the higher power is $6b+1=p$.

The division identities give a global characteristic-zero relation
$$
 H(\varphi z)-\bar\pi H(z)
       =\frac{\bar\pi^2}{k}
                (\Phi_\pi(\alpha z)-\bar\alpha\Phi_\pi(z)).         \tag{7}
$$
This follows by substituting $H(z)=(\bar\pi/k)(Z(\alpha z)-\bar\alpha Z(z))$ and $Z(\pi z)-\bar\pi Z(z)=J_\pi(z)/\pi$. In particular on $A$, where $\alpha z=z$, one has $H(\varphi z)=\bar\pi H(z)-p\bar\pi\Phi_\pi(z)$. Let $\delta_\varphi H=(H^p-H\circ\varphi)/p$ on this finite étale algebra. It is integral since $H$ and $\varphi$ are defined over the marked $\mathbf Q_p$ and the reduction of $\varphi$ is Frobenius. Substitution in (1) of the linked trace formula yields the exact expression on $A$
$$
        W_H=\frac{\delta_\varphi H}{a_p H}
                 -\frac1{a_p\bar\pi}
                 -\frac{\bar\pi\Phi_\pi}{a_p H}.                     \tag{8}
$$
In (8) the reduction of the last numerator is the explicit primitive (6). Equation (7) also gives a relation on the special-fiber function field,
$$
          \bar H^{\,p}-(\bar\pi\bmod p)\bar H
               =\frac{(\bar\pi\bmod p)^2}{k}
                            (R_p\circ[\alpha]-R_p),
$$
where $\bar\alpha\equiv1\bmod\mathfrak p$. Recovering $\delta_\varphi H$ requires the lift in (7), since this last equation alone has only residue-field precision. Neither (2) nor (5) evaluates that next digit across primes. Nonvanishing of one of the original traces for infinitely many ordinary primes remains open.
