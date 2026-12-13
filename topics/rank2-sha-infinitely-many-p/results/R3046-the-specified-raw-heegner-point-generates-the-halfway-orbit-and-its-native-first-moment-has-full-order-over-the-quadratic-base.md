# R3046 — The specified raw Heegner point generates the halfway orbit and its native first moment has full order over the quadratic base

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-specified-raw-heegner-point-generates-the-halfway-orbit-and-its-native-first-moment-has-full-order-over-the-quadratic-base.md)。以下保留全部证明正文。

# The specified raw Heegner point generates the halfway orbit and its native first moment has full order over the quadratic base

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\psi=\psi_A$ and $\kappa=\psi/\bar\psi$. Take the [joint Chebotarev set of density $1/64$](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md), omitting finitely many primes. Put $s=(p-1)/2$, $k=1+s$, $\theta=[\kappa\bmod p]$. Use the actual raw point $X_b$ of the [direct all-split construction](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md). Its new field is $L_b=K(\kappa\bmod p^b)$, with group $\Delta\times\Gamma_b$ and $|\Gamma_b|=p^{b-1}$. On the entire connected $\theta^k$ component the $\Gamma_b$-orbit of this particular point generates the full integral Mordell–Weil lattice at every $b$. Its bottom local elliptic logarithm at $\pi$ has valuation exactly
$$
                           \frac{k}{p-1}=\frac12+\frac1{p-1}.            \tag{1}
$$

Write $H=\ker(\theta^s)\subset\Delta$ and $F=K(\sqrt p)$. Thus $\operatorname{Gal}(L_b/F)=H\times\Gamma_b$. At every wild depth the ordinary integer point
$$
                 \sum_{a\in H\times\Gamma_b}[a]_{p^b}
                                     \sigma_{a^{-1}}X_b                 \tag{2}
$$
has order exactly $p^b$ modulo $[p^b]A(L_b)$, and in $A(K^{\rm ab})/[p^b]A(K^{\rm ab})$. Here the coefficients and automorphisms are the restrictions of the original $\kappa\bmod p^b$ integer numerator. The same specified raw points and the same index-two base field work at all depths. This identifies the generator left open in the [integral halfway localization theorem](../notes/2026-12-13-the-prescribed-halfway-conjugate-has-zero-entire-usual-sha-and-is-the-full-local-point-lattice-through-every-wild-layer.md).

## The absolute square in one fixed de Rham frame

Use the real old test of [the two-differential comparison](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md). Write $J(w)=\sum J_mw^m$ for its primitive in the algebraic horizontal coordinate on the fixed connected component. The real structure gives $\overline{J_m}=\pm J_m$ with a fixed sign. Choose a fixed CM period generator $\Omega$ for the original differential and put
$$
 B_j=j!\left(\frac{2\pi}{\sqrt3}\right)^j
                \frac{L(\bar\psi^{2j+1},j+1)}{\Omega^{2j+1}} .
$$
We need $j\equiv0,1\bmod6$, with primitive old Euler conventions. Each $B_j$ is algebraic by the algebraicity of the critical Eisenstein–Kronecker values. Equivalently these are the usual algebraic parts in Katz interpolation for $\psi\kappa^j$; the fixed prime-to-$p$ lattice or conductor scales in either residue class are a fixed factor times a fixed factor to the $j$th power. Conjugating all ideals interchanges the two conjugate powers of $\psi$ without changing the complete $L$-value.

There are fixed $C,D\in\overline{\mathbf Q}^{\times}$ such that for every $n\ge0$ divisible by six,
$$
          \big((n+1)!\,J_{n+1}\big)^2
                          =C D^n B_n B_{n+1}.                            \tag{3}
$$
We verify the precise factorials because both critical factors will be used at the moving half order. Start in the analytic unit disk centered at the CM point. In the Bergman realization of the weight-two holomorphic discrete series with measure $dx\,dy/\pi$, the unit angle-$n$ monomial is $\sqrt{n+1}\,z^n$. Under the disk translation taking zero to $w$, the lowest unit vector has coherent-state expansion
$$
      (1-|w|^2)(1-\bar w z)^{-2}
        =(1-|w|^2)\sum_{n\ge0}\sqrt{n+1}\,\bar w^n
                                      \big(\sqrt{n+1}\,z^n\big).
$$
One may use the complex-conjugate realization to obtain holomorphic $w$ throughout. Evaluating the fixed automorphic vector at the CM lifts and taking the fixed old toric sum are linear operations. The $1-|w|^2$ is the common differential-frame factor for the lowest weight, since the derivative at zero of the disk translation has that absolute value (take the positive tangent). Thus the coefficient of $w^n$ in the old holomorphic differential is $\sqrt{n+1}$ times the old evaluation of the unit angle-$n$ vector. Since the differential coefficient is $(n+1)J_{n+1}^{\rm disk}$, the latter evaluation is $\sqrt{n+1}\,J_{n+1}^{\rm disk}$ up to a single fixed normalization. The infinite compact torus average with its matching character is this evaluation times its fixed volume; the finite torus sum is the same as above by class number one and the old stabilizers.

Apply [Cai–Shu–Tian, Waldspurger formula (2.1) and normalized factors (2.3)–(2.4)](https://arxiv.org/pdf/1408.1733#page=14) to that unit vector, the fixed finite vector and the torus character of angular order $n+1$ in the same orientation as the two-differential comparison. At infinity the matrix coefficient on the compact torus, multiplied by its inverse character, is identically one. In the normalized local integral its inverse central archimedean Euler factor cancels the archimedean factor of the completed global central value. The remaining archimedean constants and the norm of the vector are independent of $n$. At good finite places spherical local factors are one after normalization. At the old places the torus character on the full local torus modulo rationals is unchanged for $6\mid n$, including the ramified uniformizer at three. Their normalized local factors are fixed and nonzero. The finite central factors are exactly $L(\bar\psi^{2n+1},n+1)$ and $L(\bar\psi^{2n+3},n+2)$, as in the cited two-differential calculation. This proves that $(n+1)|J_{n+1}^{\rm disk}|^2$ is a fixed nonzero constant times their product. Replacing the disk coordinate by the algebraic one rescales coefficients by a fixed scalar to the $(n+1)$st power. The real structure permits the square in (3). Finally $((n+1)!)^2/(n+1)=n!(n+1)!$, exactly the two factorials in $B_nB_{n+1}$. The powers of $\Omega$ and $2\pi/\sqrt3$ are fixed factors times fixed factors to the $n$th power. This gives (3) initially with complex nonzero constants.

By [the nonzero-angular-progression theorem](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md), there are two different such $n$ at which the projected differential coefficient is nonzero. The old real vector used here has the nonzero toric functional specified in the two-differential comparison. Taking the quotient in (3) at these two indices shows that a nonzero integral power of $D$ is algebraic; hence so are $D$ and $C$. They are units above all sufficiently large primes. This proves the absolute normalization without dividing by a reference angular value at the half character.

## Two Katz readings at the moving half order

Write $\chi=\theta^s$ and $\xi=\psi\kappa=\psi^2/\bar\psi$. The latter has infinity type $(2,-1)$ and finite primitive conductor $\sqrt{-3}$, since it is $\psi^3/N$ in the ideal convention. At the connected embedding $\psi(\mathfrak p)=\pi$ has valuation one and $\bar\psi(\mathfrak p)=\alpha$ is a unit. Compare the pairs
$$
     \psi\kappa^s,\ \psi\chi,\qquad
     \xi\kappa^s,\ \xi\chi .
$$
Their $p$-adic avatars agree modulo $p$ on each pair because $\kappa^s\equiv\chi\bmod p$. In the same bounded integral two-variable Katz measure the evaluations within a pair are consequently congruent modulo $p$. One may use the common fixed old modulus $90$ and fixed good CM lattice. For the $\psi$ branch its old primes are precisely the bad primes. On the $\xi$ branch the additional Euler omissions at $2,5$ are $p$-units: these are inert rational uniformizers, the unitary torus character is trivial on rational scalars, and the elliptic cubic power has value $-\ell^3$, giving $\xi((\ell))=-\ell$. The removed central factors there are $1+1/\ell$, constant in these twists. This treatment also avoids any requirement that a small primitive old modulus separate the roots of unity.

For the two unramified-at-$p$ positive-weight arguments, the ordinary interpolation of the Katz measure gives respectively $B_s,B_{s+1}$ multiplied by $p$-units. In detail at $j=s,s+1$ the type is $(j+1,-j)$, giving the displayed factorial, archimedean factor and CM period in $B_j$. The ordinary period is a unit. Restoring both Euler factors at $p$ gives $(1-\pi^j/\alpha^{j+1})^2$, a unit at both positive indices. The primitive conductor choices cost fixed prime-to-$p$ factors or their powers. See the [single-place Katz comparison](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md) and [Bannai–Kobayashi, Theorem 3.11](https://arxiv.org/pdf/math/0610163#page=44).

For the ramified arguments the same theorem with $(k,l)=(1,0),(2,1)$ gives the primitive central values of $A^{(p)}$ and $f\otimes\chi_p$, respectively. The finite character is the norm pullback of $\chi_p$, so removing that pullback from the ramified coefficient leaves respectively $\psi,\xi$. The local multipliers are
$$
                \frac{\pi}{p}\,\tau_p,\qquad
                \frac{\pi^2}{\alpha p}\,\tau_p
$$
up to $p$-units, where $\tau_p$ is the primitive quadratic Gauss sum up to a unit. Their valuations are $1/2$ and $3/2$. The remaining archimedean and algebraic normalizations are respectively $1/\Omega$ and $(2\pi/\sqrt3)/\Omega^3$, up to fixed units and the ordinary period powers. In the first case the result is a $p$-unit by the original quadratic unit formula. In the second case compare to the fixed $d=1$ or $13$ of the joint central-unit theorem: $d^{3/2}(2\pi/\sqrt3)L(f\otimes\chi_d,2)/\Omega^3$ is nonzero algebraic by the same critical CM algebraicity, hence a unit outside fixed primes. The joint theorem gives a $p$-unit for the ratio with the moving $p^{3/2}$ normalization. Therefore both ramified evaluations are units. The congruences imply that $B_s$ and $B_{s+1}$ are both units. Equation (3) and $s+1<p$ now give
$$
                              v_p(J_{s+1})=0.                            \tag{4}
$$

## The actual graph at the half angle

Use the ordinary Serre–Tate chart over the completed unramified integers. In the tame linearized integral parameter $v$ the horizontal period coordinate is a unit times $\log q_{\rm ST}$, and is a unit times $v$ through degree $p-1$: it transforms with character one under the Teichmüller units so its next possible degree is $p$. The first scale is integral invertible at good primes by the Kodaira–Spencer and CM frames. Equivalently one obtains this horizontal coordinate by writing the ordinary Hodge line in its horizontal CM basis in the Serre–Tate extension, with connection differential a unit times $dq_{\rm ST}/q_{\rm ST}$. Thus (4) gives a unit coefficient in degree $k$ in the primitive written in $v$. On the actual graph the tame neighbors have parameters $v_t=[t]_{\rm Teich}v_1$, $v_p(v_1)=1/(p-1)$, after absorbing the fixed-at-this-prime graph multiplier into $v_1$. The [all-split graph and old trace](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md) give the same old projected primitive at this exponent because $k\equiv1\bmod6$. Translations from the chosen base divisor disappear on the nontrivial tame projection.

Integration of the integral old differential bounds the coefficient in degree $j$ below by $-v_p(j)$ in valuation. The character $\theta^k$ keeps precisely $j=k+h(p-1)$, $h\ge0$. At $h=1$ the integer $j$ is prime to $p$; for $h\ge2$ it satisfies $j<p^h$, giving $v_p(j)<h$. Therefore every retained term after the first has strictly larger valuation than $k/(p-1)$, also with this moving $k$. This proves (1). The formal point in this tame component is primitive locally: after removing reduction (which has trivial tame action), every nonzero such projected point has formal parameter valuation at least $k/(p-1)$ by equivariance on the successive quotients of the tame valuation filtration for the character $\theta^k$. Every such point is already in the formal logarithm isometry range since $k>1$. Thus (1) attains the minimum local logarithm valuation, which a $p$-multiple cannot attain. In particular the specified bottom raw point is globally primitive.

On this nontrivial tame character the iterated wild trace of $X_b$ is $a_p^{b-1}X_1$ modulo $p$ by the parent-and-children Hecke relation. Restriction preserves the bottom primitivity since there is no $p$-torsion upstairs. The nonzero wild norm in the residual orbit implies that the orbit map from $\mathbf F_p[\Gamma_b]$ is injective, since this norm spans its simple socle. Here and in this rank calculation the projection is taken in the same connected CM coefficient at $\pi$ as in (1). The global point rank in that component is exactly $p^{b-1}$, so reduction and Nakayama prove that the raw orbit generates the whole lattice. Since $\theta^k|H=\theta|H$, applying $e_{\theta^k}$ to (2) modulo $p$ yields $|H|$ times this nonzero norm. Thus (2) has the asserted exact order. The injection into the absolute abelian point quotient follows by the common scalar $-1$ on division torsion as in the all-split integer theorem.

The full original field-group numerator is the further weighted sum over the remaining order-two quotient. This last sum discards the halfway component detected here. Its nonvanishing at infinitely many primes is still required for finiteness of the original usual primary.
