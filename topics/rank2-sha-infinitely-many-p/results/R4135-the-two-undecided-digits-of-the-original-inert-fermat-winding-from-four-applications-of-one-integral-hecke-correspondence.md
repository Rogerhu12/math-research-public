# R4135 — The two undecided digits of the original inert Fermat winding from four applications of one integral Hecke correspondence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-two-undecided-digits-of-the-original-inert-fermat-winding-from-four-applications-of-one-integral-hecke-correspondence.md)。以下保留全部证明正文。

# The two undecided digits of the original inert Fermat winding from four applications of one integral Hecke correspondence

Take $q=19$ or $37$ and let $D,\nu,\eta=\bar\nu$ denote the conductor-$27$ Fermat character over $K=\mathbf Q(\omega)$, the rank-two mark of $F_q$ and its rank-zero companion. Use the physical place, frame and Rubin quotient $\mathcal R=\mu_\nu/\mu_\eta$ of the [CM-neighbor derivative formula](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). For a sufficiently large inert $p$ put
$$
 n=p-1,\quad h=(p-1)/2,\quad k=h+1,\quad
 \chi=(\cdot/p),\quad f=\theta(D^p\bar\nu).
$$
We use the coefficient system $\operatorname{Sym}^n$ on the fixed modular curve of level $N=\operatorname{cond} F_q$, where $f_0=\theta(D\nu)$ is the weight-two form of $F_q$. The conductor of the finite character of $D^p\bar\nu$ equals that of the conjugate of $D\nu$: on finite units the finite character of $D^p$ is the conjugate of that of $D$ since $p\equiv-1\bmod6$. The induced $f$ is new, of weight $p+1$, with trivial nebentype and rational coefficients. At good primes its system reduces to that of $f_0$ by Frobenius conjugation on $K$ and conjugation of ideals in the Fourier sum. At $p$ both eigenvalues vanish exactly.

We give a quotient of specified integral intersections modulo $p^4$. Its denominator is a unit and its valuation truncated at four is the truncated valuation of $\mathcal R(\rho^{-k})$ at the original place. A numerator nonzero modulo $p^4$ proves finiteness of the full usual $p$-primary of $F_q$. The two undecided digits of the anchored winding are in positions $p^2,p^3$.

## Fixed anchors and the primitive comparison

Choose primitive quadratic characters $\kappa$ even and $\kappa_-$ odd, of conductors $m,m_-$ prime to $N$, such that
$$
 L(f_0\otimes\kappa,1)L(f_0\otimes\kappa_-,1)\ne0.
$$
Fix the choices separately for each curve. Existence follows from [Friedberg and Hoffstein](https://annals.math.princeton.edu/1995/142-2/p04) with prescribed local quadratic characters. The conductor is $27q^2$ and the root number is $+1$. In either parity the unramified quadratic character at $3$ can be prescribed to take the value $\kappa(3)=\kappa(-1)$, and likewise for $\kappa_-$, giving root number $+1$.

In the relative Manin homology write
$$
 B_d(\lambda)=\sum_{a\in(\mathbf Z/d)^\times}\lambda(a)
       \{a/d,\infty\}\otimes(dX-aY)^hY^h .
$$
The polynomial in the homology convention evaluates at $(z,1)$ in the modular-symbol integral. Put
$$
 B=B_p(\chi),\quad U=B_{pm}(\chi\kappa),\quad
 V=\sum_{b\in(\mathbf Z/m_-)^\times}
       \kappa_-(b)\{b/m_-,\infty\}\otimes Y^n .                    \tag{1}
$$
Use the plus projections for $B,U$ and minus for $V$, with real involution $z\mapsto-\bar z$. Choose primitive integral eigensymbols $\Phi,\Phi^-$ of $f$ in the two signs. All $\binom n j$ are $p$-units, so the polynomial and moment conventions give the same lattice. The Fourier formula for the additive twist, applied to $d^h\int_{a/d}^{i\infty}(z-a/d)^h f(z)\,dz$, gives
$$
 \frac{\Phi(B)}{\Phi(U)}=
 m^{-h}\frac{\tau(\chi)}{\tau(\chi\kappa)}
           \frac{L(f\otimes\chi,k)}{L(f\otimes\chi\kappa,k)}.      \tag{2}
$$
The Gauss quotient is $1/(\chi(m)\kappa(p)\tau(\kappa))$, a $p$-unit. Both additive formulas use the same high period. We prove below that $\Phi(U)$ is a unit for the primitive Manin normalization.

For the transfer to the specified place, $\theta_p^k=\chi\circ N_{K/\mathbf Q}$ and conjugating ideals takes $\bar D^p\nu$ to $D^p\bar\nu$. Include the fixed quadratic mark $\kappa\circ N_{K/\mathbf Q}$ in the common old frame of the linked derivative formula. Multiply the old lattice coefficient by $\kappa(N\alpha)$ and extend by zero at its conductor. This leaves the unit action on the kernel and the transported pair of horizontal eigenvectors on every actual $p$-neighbor the same. The fixed old algebraic Hodge section has integral expansion away from finitely many primes at the same smooth CM point. Its normalized old constant is a fixed nonzero multiple of the algebraic $L(f_0\otimes\kappa,1)$. Formula (4) of the derivative calculation at $l=k$, $j=k-1$, therefore gives the same valuation $k/(p+1)$ for the projected divided jet as for $\eta$. The horizontal scale and the CM period cancel in the ratio of the two primitive row evaluations. At extra old primes where a primitive row is unramified the reciprocal Euler root modulo $p$ is the fixed $\epsilon(\lambda)\alpha((\lambda))/\bar\lambda$, of complex absolute value $1/\sqrt{N\lambda}$, with the quadratic mark included when present. All these factors are units for sufficiently large $p$. The twist at $p$ is primitive on both rows. We obtain
$$
 v_p(\mathcal R(\rho^{-k}))=v_p(\Phi(B)/\Phi(U)).                    \tag{3}
$$
This includes infinite valuation. Equation (3) retains the chosen $\kappa$ in the numerical ratio (2) and compares its valuation with that of the native quotient. Since $v_p(\rho(\gamma)^{-k}-1)=1$, the original order at least two forces valuation at least two, and order at least four forces valuation at least four. The original even-order finiteness criterion gives the stated sufficient test.

## The residual line in each parity

On weight-two level $N$ choose a rational good Hecke polynomial $P_0$ projecting to $f_0$ on cusp forms. The level is its conductor, so its parabolic cohomology occurs once in each sign. Strong multiplicity one and rationality separate the eigenvalues from the finitely many other systems. Exclude the finitely many primes in the coefficients and the integral splitting of this fixed projector. Use the same good correspondences on weight $p+1$ level $N$ and put
$$
                   P=P_0(1-T_p^2).
$$
On $f$ it has eigenvalue $P_0(f)\equiv1\bmod p$. Reduction of $P$ on parabolic cohomology in each sign is the rank-one projector onto the residual $f$-line.

Indeed, write a cohomological symbol as $\xi\mapsto P_\xi(X,Y)=\sum_j\binom n j I_j(\xi)X^jY^{n-j}$. In characteristic $p$ evaluation on $\mathbf P^1(\mathbf F_p)$ identifies this representation with the sum-zero permutation summand. The $p$ monomials have zero sum, including the endpoints after the contribution at infinity, and evaluation is injective. The constants split off since $p+1$ is a unit. By Shapiro the sum-zero summand is the kernel of the forgetful trace $\alpha_*$ from weight-two level $Np$ to $N$. The map on symbols is $\iota(\Phi)(\xi)=P_\xi(0,1)$, and the decomposition respects parabolic classes by restriction to all cusps. Good $T_s$ commute with this map. Also $T_p$ reduces to $U_p$: the high terms are $P_{p\xi}(X,pY)$ and $P_{(\xi+i)/p}(pX,Y-iX)$, $0\le i<p$. At $(0,1)$ the first disappears modulo $p$.

A parabolic class with trivial coefficients at level $Np$ in characteristic $p$ lifts integrally there by cohomology of the compact modular curve, with elliptic stabilizer orders invertible. On the characteristic-zero new-at-$p$ summand $U_p^2=1$ by the weight-two Steinberg relation. Hence on an integral lift $P_0(1-U_p^2)$ lands in the intersection of the integral lattice with the characteristic-zero sum of the two degeneracy copies of $f_0$. The two integral degeneracies $\alpha^*,\beta^*$ are jointly saturated in that sum. Their push-pull matrix has diagonal $p+1$, off-diagonal $a_p(f_0)=0$, and hence unit determinant. The two pushforwards recover the integral old coordinates. This works in the presence of congruences with newforms at level $Np$. On the old pair $U_p^2=-p$, and $\alpha_*=0$ modulo $p$ leaves just $\beta^*$. The image thus has dimension at most one per sign and the operator is the identity on that line modulo $p$. The primitive $f$ eigensymbol supplies the nonzero image. For primitive weight-two symbols $\phi_0^\pm$ there are units $c_\pm\bmod p$ with
$$
          \iota(\overline{\Phi^\pm})(\xi)
                   =c_\pm\phi_0^\pm(p\xi)\pmod p.                    \tag{4}
$$

Here are integral details. The level-$N$ group maps onto $\operatorname{SL}_2(\mathbf F_p)$ and its residual Steinberg representation has neither invariants nor coinvariants. At each cusp the successive nonzero steps of a unipotent on degree $n$ have factors $1,\ldots,n$ times the width, all $p$-units. Its invariants and coinvariants have the expected ranks and commute with reduction. On the surface with boundary the cochain sequences and Poincare--Lefschetz duality now give reduction of parabolic cohomology and its dual lattice: ordinary $H^1$ is torsion-free since there are no residual invariants, $H_c^2$ has no $p$-part by coinvariants, and boundary $H^1$ is free by the cusp calculation. Thus the boundary exact sequence reduces exactly on the image of compactly supported in ordinary cohomology. Elliptic stabilizers have orders invertible here. The invariant coefficient pairing is perfect by the binomial-unit observation. Duality and saturation of the parabolic image give a perfect parabolic intersection pairing, with the two real signs pairing against one another.

For the two anchors, $\chi(a)a^h\equiv1\bmod p$ gives
$$
 \Phi(U)\equiv(-1)^h c_+(p-1)\sum_b\kappa(b)\phi_0^+\{b/m,\infty\},
 \qquad
 \Phi^-(V)\equiv c_-\kappa_-(p)
       \sum_b\kappa_-(b)\phi_0^-\{b/m_-,\infty\}\pmod p.            \tag{5}
$$
Indeed the first multiplicity is $p-1$ by the Chinese remainder theorem. Both fixed weight-two quadratic windings are units away from a fixed finite set by their low nonvanishings and the additive twist formula. The same calculation for $B$ gives the zero $\phi_0^+\{0,\infty\}$.

## The signed intersections

Fix a good prime $\ell\equiv1\bmod N$ and set $E=T_\ell-(1+\ell^{n+1})$. It sends (1) into parabolic homology: $\ell$ fixes all cusp characters and the two boundary terms give $1+\ell^{n+1}$. Its eigenvalue on the distinguished line reduces to the nonzero fixed integer $a_\ell(f_0)-1-\ell$ by Hasse. Exclude its prime divisors. Write $(\, ,\,)$ for parabolic intersection with the invariant coefficient pairing. For every $J\ge1$ we have
$$
 \boxed{\displaystyle
 \frac{(P^J E B,E V)}{(P^J E U,E V)}
       \equiv \frac{\Phi(B)}{\Phi(U)}\pmod {p^J},\qquad
                  (P^J E U,E V)\in\mathbf Z_p^\times .}             \tag{6}
$$
The homology operators are dual to the cohomological normalization. They are self-adjoint for parabolic intersection: the adjugate of the good-prime double coset has the same double coset and the coefficient pairing supplies its determinant power.

The residual unit line and its complement lift by the coprime-factor decomposition of the characteristic polynomial of $P$ over $\mathbf Z_p$. On the complement the entire matrix of $P$ is zero modulo $p$, so $P^J$ kills it modulo $p^J$. The lifted unit line in each sign is the $f$ eigenline since it has rank one and contains the primitive $f$ eigensymbol. Its pairing with the opposite unit line is perfect by self-adjointness, orthogonality and integral duality. Equation (5) shows that $EU$ and $EV$ project to generators of the two lines. In the numerator and denominator evaluation of the first line by $\Phi$ supplies the same units from $E$ and $P^J$. This proves (6).

For $J=4$, residues of the following actual quotient modulo $p^2$ give the two undecided digits of (2):
$$
            \frac{(P^4 E B,E V)/p^2}{(P^4 E U,E V)} .
$$
The initial divisibility of the numerator follows from (3) and (6). Each transverse crossing pairs transported integral binary forms. For example $(pX-aY)^hY^h$ against $(cX+dY)^n$ gives $(pd+ac)^h(-c)^h$ with $[X,Y]=1$, multiplied by the oriented crossing sign. After $E$ one can equivalently use the parabolic cellular pairing. Finally the usual recurrence $T_pT_{p^i}=T_{p^{i+1}}+p^{n+1}T_{p^{i-1}}$ for $i\ge1$ gives
$$
                (1-T_p^2)^4\equiv
                \sum_{a=0}^4(-1)^a\binom4a T_{p^{2a}}\pmod {p^4}.
$$
The fixed good correspondences, the two quadratic windings, and these five Hecke indices specify the test without an unknown high eigensymbol or a moving congruence index. Whether its signed numerator survives modulo $p^4$ for infinitely many inert primes remains open.
