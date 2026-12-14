# The full connected residue sum has exact valuation at every depth on one positive-density set of study primes

Keep the original $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, $D=2f^2$, $\delta=\sqrt{-3}$, and the genuine $G$ with old residues $r_P$. Write $\mathcal P$ for the primitive $f$-division points. Put $a=1+f/\delta$. At every $P\in\mathcal P$, $aP-P$ is a nonzero member of $E[\delta]=\{O,\pm(0,15)\}$.

There is a fixed list of integers of $K$, chosen independently of any study prime, which supplements the [six connected division factors](2026-12-14-a-connected-kernel-with-one-unit-logarithm-on-the-entire-first-layer-and-a-fixed-old-remainder-after-one-common-scaling.md). On one positive-density set of split study primes the resulting rational kernel $K_b$ has pole divisor exactly $eE[\pi^b]$, $e=p-1$, and reads the *original* $L_p=\partial^eG(O)/e!$ at $O$ modulo $\pi^b$. For every $b\ge1$ simultaneously,
$$
 \boxed{\displaystyle
  v_\pi\!\left(\sum_{T\in E[\pi^b]}
      \frac1e\operatorname{Res}_T(\partial G)K_b\,dz\right)
       =be+b-1.}                                                       \tag{1}
$$
The same kernel retains a single marked-unit logarithmic coefficient for the original critical value on the first shell. Equation (1) determines the exact precision of the full residue sum for this kernel. It still allows cancellation between the term at $O$ and the other connected residues.

## Distinct fixed ratios at every primitive old orbit

Use $d_P$ from the six-factor construction. Thus $\log|d_P|=-\log\|\sigma(P)\|$, $d_P^{2D}$ belongs to the old torsion field, and for $\beta\equiv1\bmod D$ one has $\Psi_\beta(P)=d_P^{N\beta-1}$. We claim that for any multiple $l>0$ of $2D$ the elements
$$
                        B_P=(d_P/d_{aP})^l
$$
are pairwise distinct on $\mathcal P/\mu_6$. They are independent of all lifts, are constant on each six-unit orbit, and their arithmetic Galois translates give the full translates by $H=(\mathcal O_K/f)^\times/\mu_6$. Indeed $d_P^{2D}$ is a product of integer powers of $\Psi_{1+D}(P)$ and $\Psi_{1+2D}(P)$, is equivariant under the old Galois action, and is invariant under scaling $P$ by a sixth root. The CM reciprocity law on Weber coordinates supplies every class of $H$, since $K$ has class number one.

For every primitive ray character $\chi$ of conductor $f$ the Fourier coefficient of $\log|d_P|$ on $H$ is nonzero. This is the second Kronecker limit formula on the lattice $\Omega\mathcal O_K$: up to an additive constant and a fixed nonzero real multiple, $\log\|\sigma(P)\|$ is the logarithm of the absolute value of the Siegel invariant. The complex embedding can also be checked from the sigma product and the Gaussian factor in its norm. The primitive coefficient is a nonzero multiple of $L'(0,\chi)$, which is nonzero. Multiplication by $a$ generates the final order-three inertia at $\delta^4$, so every such character has $\chi(a)\ne1$. Consequently $\log|B_P|$ retains every primitive character.

The primitive characters generate the full dual of $H$. In $H$ the two order-three subgroups given by the factor at $2$ and the final inertia at $\delta^4$ form a direct product. The factor at $5$ has order $24$ in $H$. These orders and the direct product follow from the Chinese remainder theorem since the six global units inject into the factor at $5$, and a global unit trivial at $2$ and $9$ is one. For an arbitrary character $\xi$, choose $\chi$ with both $\chi$ and $\chi\xi$ nontrivial on each of the two order-three groups. At least $1/9$ of all characters meet these two conditions, by surjectivity of character restriction to the direct product. Removing characters for which either restriction to the factor at $5$ is trivial costs at most $2/24<1/9$. Thus $\xi$ is the quotient of two primitive characters. If two distinct classes gave the same algebraic $B_P$, all their translates would have the same logarithmic absolute value. Fourier transformation and the generation just proved would make those classes equal. This proves the claim.

[H. Oukhaba, *Index formulas for ramified elliptic units*, equation (2.4)](https://doi.org/10.1023/A:1023667807218).

There is also no zero coefficient in the following fixed sum. With $H_P=(a-1)P=\pm(0,15)$, the completed zeta addition formula and $E_1^*(H_P)=0$ give
$$
            E_1^*(aP)-E_1^*(P)=\frac{y(P)-y(H_P)}{x(P)}\ne0 .
$$
The numerator could vanish only at $x(P)=0$, excluded by primitivity. Under $P\mapsto\zeta P$ the difference scales by $\zeta^{-1}$ and $r_P$ scales by $\zeta$. Hence on each six-unit orbit the weighted coefficient is constant and nonzero. Since the $B_P$ are nonzero and distinct on $H$, Vandermonde gives a fixed integer $1\le t\le |H|$ such that
$$
            J_t=\sum_{P\in\mathcal P} r_P B_P^t
                         (E_1^*(aP)-E_1^*(P))\ne0.                    \tag{2}
$$

## A fixed additional block and a uniform local unit

To specify $l$ before applying (2), take a finite list of elements $k_i$ all congruent to $\kappa=a-1\bmod D$, with $\sum k_i=0$. One choice consists of $D-1$ copies of $\kappa$ and one copy of $(1-D)\kappa$. Repeat the whole list $2D^2$ times, so its length $l$ is divisible by $2D$ and $L=\sum_i Nk_i$ by $D^2$. Choose $t$ by (2) for this $l$.

Use completely split rational primes in a fixed normal field containing the $D^2$-ray class field of $K$, the whole old field, and the finitely many $d_P$. This gives positive density and generators $\pi\equiv1\bmod D^2$ at both markings. Discard the finitely many exceptional primes for the fixed nonzero algebraic numbers, including $J_t$. Add $t$ copies of each $m_i=1+\pi k_i$ to the six original directions $m_\zeta=1+D\zeta\pi$. Give the latter nonnegative weights $c_\zeta$ satisfying
$$
    \sum c_\zeta=(e-tL)/D^2,\qquad \sum c_\zeta\zeta=\delta\bar\pi .
$$
The positive construction by zero-sum pairs and triples applies, since $t,L$ are fixed. Over the combined multiset of all multipliers $m$ one has
$$
          \sum_m(Nm-1)=pe,\qquad \sum_m(m-1)=D\delta p .
$$
The multipliers are all odd: $\kappa=f/\delta$ is even. Put $C=\prod_m m^{-1}$, $q=p^b$, $\alpha=\pi^b$ and
$$
        K_b=\frac{\alpha^e}{\Psi_\alpha^e}
                       \prod_m(\Psi_m/m)^{q/p}.
$$
All multipliers are one modulo $\pi$. The divisor, origin congruence and first-shell computation from the six-factor construction apply unchanged, with $\log_p C/p\equiv-D\delta\bmod\pi$. More explicitly the first depth variation, after subtraction of the positive-order algebraic jets in that construction for this multiset, is $(\log_p C/p)(\pi^p-1)L_p$.

For $m\equiv a\bmod D$, sigma quasi-periodicity gives
$\Psi_m(P)/d_P^{Nm-1}=\Psi_a(P)/d_P^{Na-1}$. The sign is one for the period $(m-a)z_P\in2\Lambda$, and the remaining phase is one since $D=2f^2$ divides $m-a$. The $2D$th power of the common ratio equals $(d_P/d_{aP})^{2D}$. To check the last assertion commute $a$ with $n=1+D,1+2D$ in the division identities, using $nP=P$, and take the gcd of the two exponents $n^2-1$. Thus the complete fixed list contributes $B_P$ in addition to its ordinary norm powers. The resulting exact old values are
$$
                   K_b(P)=\alpha^e C^{q/p}d_P^e B_P^{tq/p}.
$$
At the extra multipliers $mP=aP$, and over a single extra list $\sum_i m_i=l$. Logarithmic differentiation therefore gives
$$
 \partial\log K_b(P)=(D\delta q-e\alpha)E_1^*(P)
              +t l(q/p)\big(E_1^*(aP)-E_1^*(P)\big).
$$
The total kernel residue equals $e^{-1}\sum_P r_PK_b(P)\partial\log K_b(P)$. Divide this sum by $\alpha^e C^{q/p}p^{b-1}$. In the common residue field all $d_P^e$ reduce to one and $B_P^{t p^{b-1}}$ reduces to $B_P^t$. The first derivative term vanishes after this division, since $q$ and $\alpha$ have valuation $b$. The remaining residue is $(tl/e)J_t$, nonzero by (2) for every retained prime. This proves (1).
