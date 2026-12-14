# R4348 — The actual inert Rubin quotient is one common old Betti functional on two entirely good-level Hecke rows at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-actual-inert-rubin-quotient-is-one-common-old-betti-functional-on-two-entirely-good-level-hecke-rows-at-every-precision.md)。以下保留全部证明正文。

# The actual inert Rubin quotient is one common old Betti functional on two entirely good-level Hecke rows at every precision

Keep the [primitive Rankin trace](../notes/2026-12-14-the-primitive-depth-two-rankin-trace-of-the-actual-rubin-high-angle-and-its-unit-companion-has-a-single-integral-outer-norm-shell.md), with $r=i(p+1)/3$, $i=1,2$, $p\equiv2,5\bmod9$ noncubic modulo both $19$ and $37$, and $q\in\{19,37\}$. Write $\nu,\eta=\bar\nu$ for the actual and reference old characters for this $q$. Both weights $r$ are even for $p>3$. The fixed old level $N$ can be taken the same in both rows. There is a single algebraic linear functional $\ell_g$ on the rational structure of the old cusp-form space of weight $r+1$, integral and primitive on its coefficient lattice at the marked $p$, such that
$$
       v_p\big(\mathcal R(\rho^{-r})\big)=
           v_p\big(\ell_g(p^r W_\nu)\big)-
           v_p\big(\ell_g(p^r W_\eta)\big).                          \tag{1}
$$
The second entry is nonzero. A zero numerator gives infinite valuation. This is the genuine bounded inverse Rubin reading of the original rank-two row. The normalization of $\ell_g$ is common to the two entries even when the packet has several old copies.

Both inputs to $\ell_g$ can be obtained to any precision on the good old level. Write $U_{p^2}$ for $q$-expansion extraction $a_n\mapsto a_{p^2n}$, and $\vartheta=q\,d/dq$ with the Fourier variable distinguished from the old prime. For any $j\ge1$ take $t>0$ such that
$$
                   t\equiv1\bmod3,\qquad p^{j-1}\mid t,
           \qquad M=(p-1)r t,\qquad l=r-1+M.
$$
For $1\le j\le r-1$ the complete two old-level Fourier expansions satisfy
$$
        p^rW_\alpha \equiv
             -\,U_{p^2}\big(\theta(D^{l}\bar\alpha)E_N\big)
                   \pmod {p^j},\qquad \alpha=\nu,\eta.              \tag{2}
$$
Here both factors on the right are honest holomorphic forms of level prime to $p$. At every $j$, including $j>r-1$, there is an additional explicit good-level row given below. Each $U_{p^2}$ in (2) can also be written $T_p^2$ modulo $p^j$ at the indicated classical weight. The weight on the right is $l+2=r+1+M$, congruent to the target weight modulo $(p-1)p^{j-1}$.

## Common primitive projection and old Euler factors

Use the two Rankin identities at $s=r$ with the same base form $g=\theta(D^r)$ and the same $\epsilon_K$ Eisenstein row. The Gamma, Dirichlet, level-trace, and Petersson norm factors cancel in the quotient. At the active old prime $q$ both inducing characters of $h$ are ramified and the two local Dirichlet series are one. At the ramified old prime $3$, the two old colors restrict identically: $q\equiv1\bmod9$ is a cube in $\mathbf Q_3^\times$, by the principal-unit logarithm. At the other prime of $\{19,37\}$ the two local representations have good reduction. The single-index Satake correction depends only on the determinants, which are identical in the two rows. The extra removal of old good Euler factors to pass to the depleted Rubin ratio costs $p$-units: the reciprocal roots of the high character at its center reduce to the fixed old-marked reciprocal roots of absolute complex value $1/\sqrt{N\mathfrak l}$, as computed in [equation (1) and the old Euler-factor calculation of the first-orbit comparison](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). If a low factor is depleted as well, its possible old phases range over a fixed finite set of cube roots of unity with the same strict absolute-value bound. At $p$ every local central factor is one.

The two low factors are the rank-zero $L(D\alpha\bar\kappa_p^i,1)$ and have unit algebraic normalizations by the [simultaneous eight-twist theorem](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md). Their raw ratio is also a $p$-unit: the exponent of $p$ in the twisting parameter is the same $i$ in both models and their real period ratio is a fixed power of $q^{1/3}$. This proves (1) with $\ell_g(F)=\langle g,F\rangle_N/\langle g,g\rangle_N$, up to a common rescaling.

To see precisely why this is an algebraic functional, use the classical oldform decomposition at $N$. Distinct primitive automorphic systems are Petersson orthogonal. In the oldspace of this one primitive $g$, the pairings of old degeneracies with the fixed vector $g$, divided by its norm, are algebraic. Indeed pulling one degeneracy back along the other produces the usual finite double coset of the two degeneracy maps (equivalently pull back, then trace). It acts on the underlying new line by an algebraic Hecke eigenvalue; normalizing the integral and the degeneracy convention introduces only rational index and algebraic determinant factors. This calculation also treats linear dependences by choosing an actual basis of oldforms. Normalize the resulting linear functional on the full algebraic space by a scalar so its value ideal on the finite free old coefficient lattice is the coefficient DVR. This scaling cancels from (1). Its existence does not require a congruence-unit assumption for $g$.

## Replacement by old holomorphic forms

In the principal-ideal coordinates of the Rankin trace the old factor of the first summation variable at old units is
$$
                         c_\alpha(x)=\epsilon(x)^{-r-1}\bar\alpha((x)).
$$
It is extended with its original primitivity conditions. In fact the original $D^{r-1}$ contributes $\epsilon^{r-1}$, and separating the local residue function of $\kappa_p^i$ contributes $\epsilon^{-2r}$. The residue function is denoted by $\xi$, so $\xi(x)$ is the Teichmüller lift of $[x]^{(p-1)r}$ on units and is zero on nonunits. The local trace over $p$ on the first variable $X/p$ therefore evaluates the old factor as $c_\alpha(X/p)=-c_\alpha(X)$. Here $\epsilon(p)=-1$ for the inert rational prime and $\alpha((p))=1$ since this anticyclotomic cubic character is trivial on a conjugation-invariant ideal. Also
$$
              l\equiv-r-1\bmod6,\qquad
        x^{r-1}\xi(x)\equiv x^l\pmod {p^j}
               \quad (x\in\mathcal O_{K,p}^\times).                \tag{3}
$$
For the second assertion apply $p$-adic logarithms to the principal-unit factor and use $t\equiv1\bmod3$ on the cubic Teichmüller factor. On nonunits $x^l$ is already zero modulo $p^j$. When the Fourier norm is $p^2 n$ and the first variable is a unit, the second is automatically a unit. Thus one can sum over *all* integral representations of $p^2n$ by $NX+dNY$, where the old $d$ is prime to $p$. Inserting (3) gives the right hand side of (2). The primitivity convention for old ideals is independent of $t$ and unchanged by replacing the weight: the old finite character $\epsilon^l\bar\alpha$ is exactly $\epsilon^{-r-1}\bar\alpha$. In particular the old $3$-part stays ramified, since $l$ is odd. In going from a sum on elements to the theta series we divide by the same fixed six units in both rows.

In detail write $E_N(z)=\sum_d c_d E_3(dz)$ as in the Rankin trace, with rational old coefficients, and use the integral Fourier conventions
$$
        \Theta_b^{(0)}(z)=
            \sum_{y\in\mathcal O_K} y^b e^{2\pi i Nyz}
                \quad(6\mid b),\qquad
                    \Theta_0^{(0)}=E_3.
$$
For $j>r-1$ add to the right of (2) the following expression modulo $p^j$; it may also be added when $j\le r-1$, since then it vanishes:
$$
 p^{r-1}(p+1)\sum_d c_d
   \sum_{\substack{0\le b\le M\\p+1\mid b}}
    {M\choose b}d^b\,\widehat{-d^{-1}}^{\,b/(p+1)}
       \theta(D^{l-b}\bar\alpha)(z)\,
                       \Theta_b^{(0)}(dz).                           \tag{4}
$$
The hat is the canonical $(p-1)$-st root of unity lifting the indicated residue. To check (4), in the inner-shell sum of the Rankin trace lift $v$ by the Teichmüller lift of its residue. The character $\xi(x+d\bar v y)$ may be replaced by $(x+d\bar v y)^M$ modulo $p^j$, on zero as well as on nonzero residue arguments. Average the binomial expansion over $Nv=-d^{-1}$ in the residue field. The sum of $\bar v^b$ is zero unless $p+1\mid b$, in which case it equals $(p+1)\widehat{-d^{-1}}^{\,b/(p+1)}$. Each surviving $b$ is a multiple of six and leaves the first old unit character unchanged. The integral-shell old factor is $c_\alpha(x)$, without the minus sign from $X/p$. This gives (4), including $b=0$ and $y=0$. All products have the same weight $l+2$.

The Hecke formula $T_p=U_p+\epsilon_K(p)p^{l+1}V_p$ on weight $l+2$ gives $T_p^2\equiv U_{p^2}\bmod p^j$ in the full Fourier expansion. If a common weight realization is wanted, multiply the low-weight left hand side by the normalized Eisenstein lift of the Hasse invariant of weight $p-1$ to the power $M/(p-1)$. Its Fourier expansion is $1\bmod p^j$ since the exponent is divisible by $p^{j-1}$. This equality of expansions compares true integral old forms. It does not silently replace the primitive functional in (1) by a characteristic-zero functional in the larger weight. For example, to use (2) and (4) with the original functional, first recover the coefficient-lattice element modulo $p^j$ in the original weight from its Fourier expansion. A finite set of Fourier coefficient tests suffices: the $p$-integral lattice is defined by all these tests, and their span in its finite free dual is finitely generated and equals the dual by biduality over the DVR.

For a simpler mod-$p$ expression one can move the inverse Fourier derivative onto the fixed Eisenstein row. In characteristic $p$, at $j=t=1$ one has
$$
  \vartheta\,\theta(D^{pr-1}\bar\alpha)
       =\theta(D^{r+1}\alpha)
$$
on Fourier expansions, by multiplying the residue weight $\bar X^r/X$ by $NX$ and conjugating ideals. The coefficients supported at multiples of $p$ vanish on both sides. In a product whose index is a multiple of $p^2$, the other index is the negative of the first modulo $p$. The nonzero first index is invertible. Consequently
$$
  p^rW_\alpha\equiv
       U_{p^2}\big(\theta(D^{r+1}\alpha)\,
                                 \vartheta^{p-2}E_N\big)\pmod p.     \tag{5}
$$
The minus from this summation by parts cancels the outer-shell sign in (2).

Thus if the original central order is at least four, the actual two primitive old functionals in (1) differ in valuation by at least four at both cubic weights. The first row can be computed with one old Hecke operator squared and one holomorphic product for the entire range (2). There is as yet no upper bound placing the reference functional in this range, nor a proof that the specified original functional avoids four additional powers of $p$ infinitely often. These are arithmetic projection questions on the common old level.
