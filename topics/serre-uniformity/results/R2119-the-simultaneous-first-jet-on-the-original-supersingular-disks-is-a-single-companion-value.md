# The simultaneous first jet on the original supersingular disks is a single companion value

**Proved.** Let $p>37$, $p\equiv2\bmod 3$, $M=\mathbf Q(\zeta_3)$, $k=\overline{\mathbf F}_p$. Use $Y_p,\Phi_p,B_0$ of [the common cubic fiber](R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md), and $\psi=\psi_{A_1}$ with $A_1:y^2=x^3+1$. Choose the faithful $\theta$ and the residue embedding so that $\theta(a)$ reduces to $a/\bar a$ on $(O_M/p)^\times$, $\bar a=a^p$. This is in the required half since $\theta(\zeta_3)=\zeta_3^{-1}$. Let $\omega$ be the nonzero differential of $f_\theta=\operatorname{AI}_M(\psi\Xi_\theta)$ on $Y_p$ retained by that quotient. Thus, with $\tau$ the deck transformation $z=j^{1/3}\mapsto\zeta_3 z$, we have
$$
             \tau^*\omega=\zeta_3\omega,\qquad
             T_\ell\omega=a_\ell(f_\theta)\omega
                    \quad(\ell\nmid 3p).
$$
Here $T_\ell$ sums the degree-$\ell$ isogenies with transported markings. The deck transformation may be inverted by this correspondence when $\ell\equiv -1\bmod 3$; then $a_\ell=0$. The realization is the one-dimensional invariant line at both level primes described in [the CM-fiber separation theorem, §3](R2119-simultaneous-separation-of-small-discriminant-cm-fibers-for-the-actual-positive-cubic-point.md).

We use every supersingular elliptic curve $C/k$, a nonzero invariant differential $\eta$ on it, and a partition $P$ of the four cyclic subgroups of order three into two unordered pairs. We retain this level data, including at $j=0$. The marking $P$ selects a cube root $s$ of the modular discriminant in the differential frame, with $z=E_4/s$ and $s^3=\Delta$; this description also works when $E_4=0$. At the standard Tate cusp $s=\eta_{\rm Ded}^8$ begins with $q^{1/3}$. The identification follows from the cubic-root construction on full level three, extending over $E_4=0$ by the unit $s$. A chosen determinant component of $X(3)$ suffices for all geometric arguments.

Put $r=p-2$ and define on this marked level
$$
 h=h_p=\left(\operatorname{AI}_M(\psi^r)\right)(u/3),
        \qquad q=\exp(2\pi i u),
$$
viewed modulo $p$ in weight $p-1$, normalized with first term $q^{1/3}$. Write $\mathcal A$ for the Hasse invariant, and $\mathcal B$ for its Kodaira–Spencer derivative at the supersingular points, in weight $p+1$.

Below we construct a single scalar normalization of $\omega$ giving integral expansions on all the central supersingular disks with their canonical nonsplit markings. Let $c(C,\eta,P)$ denote the constant coefficient of the reduced differential in the scaled Hasse coordinate $t$ on each disk. Then there is one $\lambda\in k$, possibly zero, such that **simultaneously**
$$
          \mathcal B(C,\eta)^{p-1} c(C,\eta,P)^p
                       =\lambda\,h(C,\eta,P).                     \tag{1}
$$
Moreover the following is a sufficient condition to exclude the entire actual coefficient-prime disk in the positive small-support case:
$$
 \begin{gathered}
    \text{some }c(C,\eta,P)\ne0,\qquad
                 h(C_0,\eta_0,P_0)\ne0\quad(j(C_0)=0)\\
    \Longrightarrow\quad
       v_p J>0,\ \Phi_p(P')=0\ \text{are impossible for the actual
       non-CM point of the common-fiber theorem.}                    \tag{2}
 \end{gathered}
$$
The two separate nonvanishing requirements in (2) are not asserted. In particular normalizing so *some coefficient* on some disk is a unit is not a proof that *some constant coefficient* is a unit.

## 1. Central disks and isogenies

Use full tame level three to make the universal deformation a scheme, then descend with the stated marking. The Hasse invariant has simple zeros at all supersingular points in this fine parameter. For instance one can pass étale-locally to the Legendre chart. With $m=(p-1)/2$ its Hasse polynomial there is, up to sign, $\sum_i\binom mi^2 x^i$, by the coefficient of $X^{p-1}$ in $(X(X-1)(X-x))^m$. It is nonzero at 0 and 1 (Vandermonde at 1), and the equation
$$
 x(1-x)F''+(1-2x)F'-\tfrac14 F=0
$$
modulo $p$ follows from the coefficient ratios. A double root off 0 and 1 would give zero successive Taylor coefficients up to its degree $<p$. Changing the differential scales $\mathcal A$ with weight $p-1$. Under a degree-$\ell$ isogeny $u:C\to C'$ with $\ell\ne p$ and $u^*\eta'=\eta$, its values agree, by functoriality of the Verschiebung description of Hasse.

At a simple zero define $\mathcal B$ by $d\mathcal A=\mathcal B\,{\rm KS}(\eta^2)$ in the chosen frame. This is intrinsic there, since the term differentiating the frame is zero. Thus $\mathcal B$ never vanishes there and has weight $p+1$. With frames as above,
$$
                      \mathcal B(C',\eta')=\ell\,\mathcal B(C,\eta).
                                                                    \tag{3}
$$
Indeed the pullback of $\mathrm{KS}(\eta'^2)$ on the isogeny correspondence is $\mathrm{KS}(\eta^2)/\ell$: the Gauss–Manin connection commutes with the isogeny, and the cup pairing of two pulled back classes is multiplied by its degree. Differentiating the Hasse equality at the zero now gives (3).

Over the complete unramified base at a geometric point lift the differential and use any lift $a$ of the framed Hasse invariant as a parameter; take $a=0$ as center. Write $\pi^{p^2-1}=p$, $s_*=\pi^{p(p-1)}$, $a=s_*t$. On the open disk $v(t)>0$ use the full $p$-marking by scaled formal-group labels of [the coefficient-prime disk theorem, §§1–2](R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md). We spell out the boundary scaling. For a formal parameter $X$ with linear differential $\eta$ at the origin, $[p](\pi Y)/(p\pi)$ is restricted in $Y$ over the power series ring in $t$ and reduces to
$$
                      Y+u_0 tY^p+u_1Y^{p^2},\qquad u_0u_1\ne0 .
$$
Indeed nonmultiples of $p$ above degree one have coefficients divisible by $p$ by the invariant-differential identity. Below degree $p^2$ all coefficients are in $(p,a)$ by height two, and the coefficient of $X^p$ mod $p$ is the Hasse invariant in the normalized coordinate (Verschiebung after relative Frobenius). Its scaling is exactly $s_*\pi^{p-1}=p$. The coefficient of $X^{p^2}$ at the center is a unit. Higher valuations increase as in the cited disk proof.

Over the completed local ring at $t=0$ the roots are labeled by the roots at the closed point, by Hensel since the derivative is one in reduction. The labels form a line over $\mathbf F_{p^2}$; its scalar group gives a canonical nonsplit normalizer marking. A prime-to-$p$ isogeny on the marked disk acts on the labels by its nonzero linear term, because terms of higher degree gain $\pi$. Thus the marked disk maps to the same kind of marked disk on the quotient curve. In the normalized frames $t'$ on the image reduces identically to $t$: the two unscaled parameters agree modulo $p$ in the unramified family, and $v(s_*)<1$. Similarly a change $\eta\mapsto b\eta$ gives $t'\equiv b^{1-p}t$ over the residue field (the varying unit reduces to its central value after scaling). The same argument handles a different integral lift. All statements concern the reduced power series on the disks, not merely their values at the centers.

There is a common scalar multiple of $\omega$ integral on all the disks with some unit coefficient. Indeed there are finitely many supersingular curves and level-three labels up to isomorphism before choosing differential frames. Choose one frame per curve and work over one finite extension. Each map to $A_1$ in the Hom realization extends over the two-dimensional regular local disk by the extension argument of §3 of the cited disk proof. Its invariant differential has integral series. For their finite algebraic linear combination the coefficient valuations are thus uniformly bounded below and discrete. The generic disk map is nonconstant (the underlying elliptic parameter varies), so some coefficient is nonzero. Use the smallest valuation over these series for the normalization. Changes of frames as above and their inverses preserve integrality. In particular the resulting first coefficients are well-defined and satisfy
$$
 \begin{split}
 c(C,b\eta,P)&=b^{p-1}c(C,\eta,P),\\
 c(C,\eta,\tau P)&=\zeta_3 c(C,\eta,P),\\
 \sum_{U\subset C,\ |U|=\ell} c(C/U,\eta_U,P_U)&=
                             \bar a_\ell(f_\theta)c(C,\eta,P).
 \end{split}                                                     \tag{4}
$$
Here bars on eigenvalues mean residue. The last equality uses the transported partitions, normalized differentials, and the identity of the reduced parameters, so no isogeny tangent multiplier is missing.

## 2. Lifting the simultaneous coefficient system

Set $F=\mathcal B^{p-1} c^p$. Its weight is $(p+1)(p-1)+p(1-p)=p-1$, and its deck eigenvalue is $\zeta_3^{-1}$. By (3)–(4) it satisfies on the supersingular set
$$
              T_\ell F=\ell^{-1}\bar a_\ell(f_\theta)^p F ,
                   \qquad T_\ell=\ell^{-1}\sum_{|U|=\ell},
                             \quad \ell\nmid 3p,                 \tag{5}
$$
where the second convention is now for modular forms in the normalized frames, not differentials.

On one fixed determinant component of the compact full level three curve the Hodge line bundle $\mathcal L$ gives the exact sequence
$$
 0\longrightarrow\mathcal O\xrightarrow{\mathcal A}\mathcal L^{p-1}
       \longrightarrow\mathcal L^{p-1}|_{\mathrm{SS}}\longrightarrow0 .
$$
The curve has genus zero: its geometric group over the $j$-line is $\mathrm{PSL}_2(\mathbf F_3)$ of order twelve, with branch indices $2,3,3$ over $1728,0,\infty$ by the stabilizers and cusp width. These are tame, and Riemann–Hurwitz gives the claim. Thus restriction of sections is onto and its kernel is the Hasse line. Projecting to the nontrivial partition character by the order-twelve group preserves surjectivity there and kills the kernel. This gives a unique lift $\widetilde F$ of that character. It is cuspidal: translation on the width-three cusp has nontrivial eigenvalue, and the other cusps are conjugate. The same lifting applies to the inverse character. The Hecke correspondence respects restriction and sends the character to itself or its inverse according to $\ell\bmod3$, so (5) holds for $\widetilde F$ also. One may use the determinant change at three carrying the chosen partition to itself, since the full arithmetic partition is transported by the isogeny.

In the standard expansion $\sum_{n\ge1} b_n q^{n/3}$ of this lift only $n\equiv1\bmod3$ occur: $s$ transforms by $\zeta_3$ under translation by one while $z$ transforms by $\zeta_3^{-1}$. In either partition character the expansion of $T_\ell$ for weight $w$ has coefficients
$$
                      b_{\ell n}+\ell^{w-1}b_{n/\ell}.             \tag{6}
$$
Indeed in the Tate frame $(\zeta_3,q^{1/3})$ the standard partition is fixed by diagonal units (they preserve the pair of coordinate lines). The multiplicative quotient has parameter $q^\ell$ with the differential rescaled by $\ell^{-1}$, and the other quotients have parameters $\zeta_\ell^j q^{1/\ell}$ with the same differential and the compatible cube roots $\zeta_\ell^{j/3}q^{1/(3\ell)}$ where $1/3$ in the exponent of $\zeta_\ell$ is modulo $\ell$. These choices transport the original partition, giving (6) by summation. The standard partition can equivalently be characterized by the cube root with rational leading coefficient: the diagonal involution at three acts on these expansions by cyclotomic conjugation.

Equations (5)–(6) imply that $b_1$ determines all coefficients with $(n,p)=1$ by successive removal of prime factors different from three and $p$. A form with $b_1=0$ and this system therefore vanishes: its order at the width-three cusp would be at least $p$, but $\deg\mathcal L^{p-1}=p-1$. Indeed the discriminant of weight twelve has order three at each of the four cusps and no other zeros.

## 3. The companion in weight $p-1$

For $r=p-2\equiv3\bmod6$, $\psi^r$ has conductor $(\sqrt{-3})$: the primary generator of the reference character has its two-part killed by $3\mid r$, while the residual sign at three persists. The CM theta newform has level nine and trivial nebentype. In the width-three chart it is
$$
 h(u)=\tfrac16\sum_{\alpha\in O_M}
            \epsilon_3(\alpha)\,\alpha^r q^{N\alpha/3},
$$
where $\epsilon_3$ is the nontrivial sign on $(O_M/\sqrt{-3})^\times$, extended by zero. This follows by taking the six generators of each ideal and using $r\equiv3\bmod6$. Its coefficients are rational integers, and the leading coefficient is one.

To see its full partition character, it is modular on $\Gamma(3)$ by the level-nine substitution. The even weight removes $-I$. On translation by one it has character $\zeta_3$ by the norm residues. On inversion its span is stable: the displayed theta sum is the odd linear combination of the two nonzero cosets of the dual quotient of the $A_2$ lattice (substitute $\alpha=\sqrt{-3}\,\beta$). In Poisson summation the harmonic homogeneous polynomial of degree $r$ Fourier-transforms with the same polynomial, up to scalar and the weight factor, and finite Fourier transform on the three classes keeps the one-dimensional odd subspace. Thus its special-linear orbit is a line, necessarily the stated partition character since the abelianization of $\mathrm{PSL}_2(\mathbf F_3)$ has order three. This also gives integral expansion at each cusp at $p$ and the reduction in the chosen frame. In particular all conjugate cusp expansions differ only by roots of unity and the usual change of parameter. One may use the compact smooth full-level model for reduction: an integral expansion on its connected smooth special fiber rules out a vertical denominator by the expansion principle.

For a split rational prime $\ell\nmid 3p$ write $\alpha=\psi(\mathfrak l)$, $\alpha\bar\alpha=\ell$ (at two the prime is inert). Reduction gives
$$
 \bar a_\ell(f_\theta)
     =\alpha^2/\bar\alpha+\bar\alpha^2/\alpha
     =(\alpha^3+\bar\alpha^3)/\ell\ \in\mathbf F_p ,
 \qquad
 \alpha^{p-2}+\bar\alpha^{p-2}
     =(\alpha^3+\bar\alpha^3)/\ell^2 .
$$
Both eigenvalues are zero at inert primes, including two by the prime-to-level ideal formula. Hence $h$ satisfies exactly (5) by (6). The uniqueness just proved gives $\widetilde F=\lambda h$, proving (1). In particular $h$ itself does not vanish identically on the supersingular set, by injectivity in the nontrivial character.

## 4. The sharp inner radius for the actual coefficient-prime point

Assume both conditions on the left of (2). Equation (1) shows $c(C_0,\eta_0,P_0)\ne0$ for every choice above $j=0$: the scalar $\lambda$ is nonzero, and differential changes and the deck action preserve nonvanishing. Use now the parameter $x$ in $y^2=X^3+xX+1$. The scaled coordinate $T=x/s_*$ is interchangeable with $t$ at this supersingular point, since Hasse has a simple zero in $x$ and the reduced change after scaling has nonzero linear coefficient. The marking at the center is the distinguished necklace of $B_0$.

For an actual point with $v_p J>0$, [the coefficient-prime disk theorem, §1](R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md) proves $v(x_*)=v_p J/3\ge1$. Therefore $T_*=x_*/s_*$ has
$$
                     v(T_*)\ge 1/(p+1).
$$
On this open disk the analytic marking is the actual one by the same inertia argument as in §2 of that theorem: the coordinates of the torsion divided by $\pi$ reduce to the central label, and the projective inertia over the cubic-or-smaller parameter field has order at least $(p+1)/3$. Its centralizer determines the torus uniquely. The three choices of partition give the three possible roots of $J$. The parameter substitution $T\mapsto\zeta_3 T$ on one marked disk realizes the cubic deck action after mapping to $Y_p$: the curves are related by a constant cubic change of coordinates acting by a scalar on the central labels, and
$$
                   z=x\big(6912/(4x^3+27)\big)^{1/3}
$$
changes by $\zeta_3$ for the analytic choice of the unit root. The necklace is unchanged under the coordinate isomorphism.

It follows that the normalized differential on this disk is $\sum_{n\ge1} d_n T^{n-1}dT$ with $d_1$ a unit, all $d_n$ integral and $n\equiv1\bmod3$ for each nonzero term. Its primitive from zero has a strictly dominant first term at $T_*\ne0$. In fact the indices prime to $p$ are immediate. The one dangerous index $n=p$ is absent. For $p\mid n$ with $n\ge2p$ one has $(n-1)/(p+1)>v_p(n)$, first at $2p$ for valuation one and then already at $p^a$ for each valuation $a\ge2$.

But $\Phi_p(P')=0$ makes this same primitive zero. Indeed $\omega$ is a scalar combination of the pullbacks by the true maps to $A_1$ defining the quotient. Each difference from the center lies in the formal group on this disk, by the extension used in §1. Its logarithm is the analytic primitive of that pullback with zero constant term. Each difference is zero (torsion would suffice) under the stated hypothesis; hence the corresponding combination of logarithms vanishes. This contradicts strict dominance and proves (2), since $J\ne0$ for the non-CM input.

In particular any actual positive small-support point in this disk forces either the simultaneous loss of **all** first jets of the normalized system or vanishing of the indicated weight-$p-1$ companion at the invariant-zero supersingular curve. The proof uses neither a choice of a favorable necklace for the input nor a claim that a nonzero characteristic-zero toric period is a $p$-adic unit.
