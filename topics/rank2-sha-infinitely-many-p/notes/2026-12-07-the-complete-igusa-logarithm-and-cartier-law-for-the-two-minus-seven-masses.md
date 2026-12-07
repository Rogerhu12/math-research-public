# An Igusa divisor formula for the two complete marked masses

For either twist $E_{\pm506}$ from [the complete conductor calculation](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md), let $p$ be a sufficiently large good prime inert in $K=\mathbf Q(\sqrt{-7})$. Enlarge the fixed prime-to-$p$ level to a full level defining all its old markings, and pass to one geometric component of its modular curve in characteristic $p$. Continue the original signed divisor along these markings. Write $\Phi$ for the associated relative function, rigidified by $\Phi(O)=1$. Indeed, the weighted sum of its marked sections of the elliptic group is zero by the original divisor identity on the constant full level module. The relative degree-zero line bundle is consequently pulled back from the base. Rigidification along the disjoint origin trivializes this factor. Put $f=(d_{\rm rel}\log\Phi)|_O$, a section of the Hodge line.

On the Igusa curve above this component let $a$ denote the canonical Hodge section, $a^{p-1}=\mathrm{Ha}$, and put
$$
 F=f/a,\qquad \eta=\mathrm{KS}(a^2).
$$
Use the Kodaira–Spencer normalization sending $(dz/z)^2$ on a Tate curve of period $q$ to $dq/q$. Choose the generator $P$ of the étale kernel of $V:E^{(p)}\longrightarrow E$ paired with the multiplicative Igusa structure so that it is represented by $q$ on the Tate curve of period $q^p$ at the corresponding standard Igusa cusp. This fixes the sign of the pairing and of the formula below. Here $E^{(p)}$ is the relative Frobenius twist with **all** marked sections Frobenius-transformed; $\Phi^{(p)}$ is the corresponding base change of the complete function. On the ordinary Igusa curve one has the following equality of meromorphic differentials:
$$
 (F+F^p)\eta=-\sum_{k\in\mathbf F_p^\times} k^{-1}
       d\log\!\left(\Phi^{(p)}([k]P)\right).                              \tag{1}
$$
In particular the Cartier operator $\mathcal C$ on this curve satisfies
$$
                  \mathcal C(F\eta)=F^p\eta,\qquad
                  \mathcal C^2(F\eta)=F\eta.                              \tag{2}
$$
These statements apply to all the indicated inert primes; there is no condition that $p^2$ fix every individual old mark.

## Differential on the original marked orbit

Write $g^{(p)}=d_{\rm rel}\log\Phi^{(p)}/a^{(p)}$. The canonical Igusa differential satisfies $V^*a=a^{(p)}$: this holds on the Tate cusp since $V$ is induced there by the identity on the multiplicative coordinate, and hence holds generically. Because $V\mathrm{Fr}=[p]$, the pushforward of the divisor of $\Phi^{(p)}$ is the old divisor relabeled by $v\mapsto pv$. On the primitive signed array this permutes the marks with scalar $\varepsilon(p)=-1$. Thus $\mathrm{Norm}_V\Phi^{(p)}$ equals $\Phi^{-1}$ times a function of the base. Its relative logarithmic derivative is independent of this factor. At the origin the separable norm identity now gives
$$
 \sum_{k\in\mathbf F_p}g^{(p)}([k]P)=-F,\qquad g^{(p)}(O)=F^p.             \tag{3}
$$
Every value sampled at $[k]P$ is finite and, for the functions in (1), invertible, since the support of $\Phi^{(p)}$ consists of nonzero prime-to-$p$ torsion.

For the absolute derivative of an individual value work in the same Tate chart. Before evaluating at $z=q^k$, the function on $E^{(p)}$ has period $q^p$ and all its base coefficients are $p$-th powers in the full cusp field; this includes the Frobenius twist of its rigidification and its labels. Therefore
$$
 d\log\Phi^{(p)}([k]P)=k g^{(p)}([k]P)\,dq/q.
$$
This also holds for a cusp parameter $x$ of width $N$ since $dq/q=N\,dx/x$. Identities of rational differentials are determined in this completed field. Each geometric component can use its own full old basis at a cusp. Equation (3) gives (1). The $\mathbf F_p$ coefficients of the absolute logarithmic derivatives are fixed by Cartier. Also $\mathcal C\eta=\eta$ by its Tate expansion. Applying Cartier to (1) and using $\mathcal C(F^p\eta)=F\eta$ proves (2). For the Igusa scheme, the canonical section, its Tate normalization and its simple supersingular zeros see [Gross, *A tameness criterion for Galois representations associated to modular forms*, §5, Proposition 5.2](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf).

## A high supersingular coefficient fixed exactly by the native contact

At the supersingular reduction of either marked canonical CM point, choose any Hodge frame $e$ on the base and write
$$
 U=\mathrm{Ha}/e^{p-1},\qquad f=m(U)e,\qquad
 J(U)=\mathrm{KS}(e^2)/dU .
$$
The Hasse invariant has a simple zero, so $U$ is a uniformizer and $J(0)\ne0$. Upstairs $t=a/e$ is a uniformizer, $U=t^{p-1}$. Then
$$
 F\eta=(p-1)t^{p-1}m(t^{p-1})J(t^{p-1})\,dt,\qquad
 F^p\eta=(p-1)m(t^{p-1})^p J(t^{p-1})\,dt .
$$
Extraction of the coefficients at exponents equal to $p-1\bmod p$ gives the full identity
$$
 \sum_{n\ge0}\big([U^{pn}](Jm)\big)^{1/p}U^n=J(U)m(U)^p.                  \tag{4}
$$
The roots are taken in the perfect residue field. The order of the original $m$ is $r=2$ for $+506$ and $r=3$ for $-506$, over all sufficiently large inert residues, by [the two original contact orders](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md). Comparing the first nonzero term on the right of (4) yields
$$
 \begin{split}
 [U^{pn}](Jm)&=0\quad(0\le n<pr),\\
 [U^{p^2r}](Jm)&=J(0)^p\,([U^r]m)^{p^2}\ne0 .                            \tag{5}
 \end{split}
$$
This furnishes the indicated high unit in an arbitrary Hasse coordinate and Hodge frame. It also identifies the initial order of the whole sum in (1): at that point it is $(r+1)(p-1)$ relative to $dt$, because $F^p\eta$ has higher order.

In the particular tame eigenframe of [the two native residue classes](2026-12-07-two-residue-classes-of-the-actual-normal-mass-from-the-full-wild-selmer-bound.md), $J$ is invariant under the framing subgroup $\mu_{p^2-1}$. To check this, write $c$ for the Hodge eigencharacter, equal to the tautological character on the special cotangent line after fixing the CM embedding (or its conjugate if every action is inverted). In these conventions the Hasse parameter has character $c^{1-p}$. A change of framing by the CM unit induces a similitude on the universal polarized height-two group, with multiplier $c^{p+1}$. Naturality of the Hodge filtration and its Gauss–Manin connection gives character $c^2/c^{p+1}=c^{1-p}$ on $\mathrm{KS}(e^2)$: in a polarized frame the formula is the pairing of $e$ with $\nabla e$, and the alternating pairing scales by the multiplier. Equivalently each such identity can first be checked for the actual prime-to-$p$ isogenies inducing this change and then on every finite infinitesimal quotient by continuity. Indeed choose CM endomorphisms congruent to $1$ on the old level and convergent to the chosen unit $p$-adically. The prime-to-$p$ kernels lift uniquely on each elliptic deformation. Their quotient maps induce the corresponding change of special framing in the Serre–Tate functor, with multiplier the actual norm, which tends to $c^{p+1}$. Hence $J(U)$ belongs to $k[[U^{p+1}]]^\times$.

Writing $m$ as a sum of series with indices in fixed residue classes modulo $p+1$, (4) restricts to each original class: both sides transport it to its negative since $p\equiv-1\bmod p+1$. In particular (5) remains in the class $r$ and [the full first-wild Selmer determinant](2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) constrains other classes. A relation between this unit and the original usual Selmer coordinate is still needed.
