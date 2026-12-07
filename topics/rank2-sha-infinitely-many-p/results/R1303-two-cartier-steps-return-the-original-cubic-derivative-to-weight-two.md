# R1303. Two Cartier steps return the original cubic derivative to weight two

The [source proof](../notes/2026-12-07-two-cartier-steps-and-a-fixed-weight-two-test-for-the-original-cubic-derivative.md) gives the full construction below.

Keep the original dyadic test, the tame modular curve $X=X_0(N)$, the fixed Gram row $h_*=\sum s_i h_i$, $m=p+1$ and the integral weight $p^2+1$ theta $P=\bar P_0$ of the [single highest-pole formula](../notes/2026-12-07-the-native-cubic-derivative-in-a-single-supersingular-hasse-pole.md). The degree of the harmonic in $P_0$ is $p^2-1$, divisible by $24$. Its finite Weil transformation under the tame group is therefore the same as for the original product of trivial central nebentype. More explicitly each primitive theta slot at tame level has its original finite inducing character and the nebentype of its induction. Replacing its infinity monomial by $b^{p^2-1}$ or $\bar b^{p^2-1}$ preserves the unit law and the Dirichlet part on rationals, since a rational generator has the same $d$-th power in either embedding. The two nebentypes multiply to one, and the same finite old dilations preserve $\Gamma_0(N)$ for a fixed enlarged $N$. The fixed tame $U_2^2$ is applied before reduction. Thus $P$ itself is a scalar-valued form on $X$, including after extension of the constant field. We use fine tame covers to perform local calculations and descend the identities. Globally the supersingular *points* that matter below belong to $X_0(N)(\mathbf F_{p^2})$.

For a series $f=\sum a_n q^n$ in characteristic $p$ write $U f=\sum a_{pn}q^n$, keeping its external coefficients fixed. The difference
$$
                          G_p=U^2 P-U^4 P                                  \tag{1}
$$
is a cusp form of weight **two** on the original fixed tame curve over the residue field. If $P_A$ denotes the fixed rational projector to the classical $A$-old subspace of that weight and level, then for all sufficiently large $p\equiv5,23\bmod24$,
$$
            [q]P_A G_p
                =12 k_{\rm old}(L_\gamma/p)\, Q'_A(1)\pmod p .             \tag{2}
$$
In particular a fixed number of Fourier coefficients, independent of $p$, suffice in this weight space. The input to each coefficient still comprises the true two lattice sums in (1).

## Removing the supersingular residues

Work first with scalar coefficients in $\mathbf F_p$. This causes no loss: decompose $P$ in an $\mathbf F_p$-basis of the external residue field by base change on $X$. All maps and the desired linear functional are then extended linearly. This convention differs on individual external constants from absolute inverse-semilinear Cartier. For the rational components the sums over all supersingular points are in $\mathbf F_p$ and their $p$-th roots equal themselves.

Write $H$ for the Hasse invariant. The previous [twisted Cartier calculation](../notes/2026-12-07-cartier-and-a-single-level-one-cusp-for-the-native-supersingular-pairing.md) constructs a holomorphic form $R=H C_{\omega^{p-1}}(P/H)$ of weight $2p$, with Tate expansion $U P$. The weight-two differential
$$
              \beta_R=\operatorname{KS}(R/H^2)
$$
has at most double poles at the supersingular points and is regular at the cusps. Thus $\Gamma=C(\beta_R)$ has at most simple poles there. Its Tate expansion is $(U^2P)dq/q$. The residue of $C$ at each geometric point with local parameter is the inverse $p$-power of the original residue. Every supersingular point on $X_0(N)$ is defined over $\mathbf F_{p^2}$, since on an appropriate model of the represented supersingular curve its square Frobenius equals $[-p]$ and preserves its cyclic subgroup. In particular each simple residue of $\Gamma$ belongs to $\mathbf F_{p^2}$ for the rational coefficient components. If an elliptic point requires a tame orbifold chart, take its invariant differential trace on the coarse curve. This divides the stack residue by the finite ramification index, which is prime to $p$, and preserves the same rationality. Cartier commutes with this trace. The two simple residues of $\Gamma$ and $C^2\Gamma$ at each such point coincide. As both have at worst simple poles, their difference is globally regular. Taking its Tate expansion proves (1). At another cusp regularity follows since all the differentials used above are regular there (in a cusp parameter a regular differential has no residue or pole after Cartier).

## Taking the actual Gram component

Trace $\beta_R$ along all the true maps $[m]\pi_i$, with coefficient $s_i/m$ (and the cover-degree normalization when used). All supersingular points map to $O\in A$. At the target the differential has at most a double pole at $O$: for example the local dualizing trace of a form with pole at most two cannot increase its pole order. It follows from Riemann–Roch, or from the affine coordinates $x,y$, that the resulting differential is
$$
                     a\,\omega_A+b\,x\omega_A .
$$
At an unramified supersingular branch its coefficient of $z^{-2}dz$, $z=x^{-1/2}$ as in the highest-pole note, is $m h_i R/(D H)^2$, using $d(z\circ[m]\pi_i)=m h_i\operatorname{KS}(\xi^2)$ in a Hodge frame $\xi$. At a ramified branch multiplication by $z$ makes the input regular in the special fibre; its contribution has no double pole. Summing gives $b=e^{-1}\sum_{x\in X'_{\rm ss}}R(x)h_*(x)/(DH(x))^2=S^{1/p}=S$ on the rational components, in the notation of the preceding calculation.

Cartier commutes with differential traces. One proof for finite separable maps uses residue duality on local fields: the identity $\operatorname{Res}(g^p\alpha)=(\operatorname{Res}(g C\alpha))^p$, followed by the residue-field trace, characterizes both compositions and proves their equality. The maps here are separable in the special fibre for sufficiently large $p$: $m=p+1$ is a unit and the degrees of the fixed $\pi_i$ are prime to $p$. The full Gram trace of $\Gamma$ is consequently $C(a\omega_A+b x\omega_A)$. The elliptic curve is supersingular, so $C\omega_A=0$. With $l=(p+1)/6$ the ordinary formula for Cartier on a Weierstrass equation gives
$$
 C(x\omega_A)=\kappa_p\omega_A,\qquad
 \kappa_p=[x^{p-2}](x^3-72)^{(p-1)/2}
          =\binom{(p-1)/2}{l}(-72)^l
          =\binom{2l}{l}18^l\quad\bmod p.                                \tag{3}
$$
Indeed write $x\omega_A=(2y)^{-p}x(x^3-72)^{(p-1)/2}dx$ in characteristic $p$; the only possible extracted exponent is $p-1$. The last identity uses $(p-1)/2=-1/2$ in $\mathbf F_p$. Thus the trace of $\Gamma$ equals exactly $\binom{2l}{l}18^l\,S\omega_A$. The trace of $C^2\Gamma$ vanishes, since its target is the second Cartier iterate of this holomorphic differential on the supersingular $A$.

On globally regular weight-two forms the normalized Gram trace is the fixed functional $[q]P_A$. Indeed $[m]_*/m$ acts as the identity on regular differentials of $A$. In characteristic zero the functional $\sum_i s_i\pi_{i,*}$ reads $[q]$ on each of the $h_i$ by the Gram equations and annihilates the other eigensystems. Both the rational Hecke projector and the maps have integral models after excluding finitely many primes. The module of global regular differentials for a proper smooth curve commutes with reduction ($H^1(\Omega^1)$ is the base via duality), so equality of the functionals persists on the entire mod-$p$ weight-two cusp space. Combining the trace just computed with (3) and formula (6) of the highest-pole note proves (2) including its scalar. No assumption of a second unrelated regulator or of a lower bound for a special value is required.

The functionals in (1)–(2) are defined on one weight-two space of fixed dimension. Its Sturm bound may be taken as $\lfloor [\mathrm{SL}_2(\mathbf Z):\Gamma_0(N)]/6\rfloor$. The coefficients they use, $a_{p^2n}(P)-a_{p^4n}(P)$, involve lattice vectors of growing norm and true Fermat quotients in the original angular slot. A proof that this fixed projection has nonzero value for infinitely many $p$ remains open.
