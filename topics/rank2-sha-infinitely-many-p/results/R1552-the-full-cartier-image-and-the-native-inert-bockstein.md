# R1552 — The full Cartier image and the original inert first Bockstein

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md)。以下保留全部证明正文。

# The full Cartier image of the marked unary theta form and its canonical isogeny through the first divided coefficient

On $E_t:y^2=x^3+tx+1$ set $\omega=dx/(2y)$, $v=-4t^3/27$, $W=(1-v)^{-1}$ and $F(t)=t^3f(v)$ with $f(0)=1$. Here $F$ is the algebraic factor of weight $1/2$ belonging to the entire spherical degree-90 section for the curve with coefficient 225. We use the heat normalization, Jacobi polynomial and two-digit formula of [the original single marked angle](../notes/2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md). In particular the heat coefficient of $s^j$ is $S^{(2j)}(0)/j!$. Let $\kappa=\operatorname{KS}(\omega^2)$ with the Kodaira–Spencer convention giving $dq/q$ in the standard Tate frame. It is a nonzero rational constant times $W\,dt$. Indeed the period Wronskian is a constant times $W$, and in the Néron basis at $t=0$ the coefficient of $x\omega$ in $\nabla_{\partial_t}\omega$ is $1/6$. Only the common $\kappa$ occurs on the two sides below.

Let $p>11$ be sufficiently large and inert in $\mathbf Q(\sqrt{-3})$. Write
$$
 H(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}\bmod p,\qquad
 H=d_p\,t J_m(v),\qquad m=\lfloor p/12\rfloor .
$$
Here $d_p\ne0$ and $J_m(0)=1$. Roots and half-powers of modular forms are taken on the finite marked cover with compatible choices at the Tate cusp and on the quadratic Hasse cover. We first identify the entire characteristic-$p$ differential after applying Cartier.

## The old coefficients and the canonical trace

In the notation of [the two Hermite angles, (3)](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) the Fourier vector at a compatible Tate parameter $q_N$ is
$$
             T(q_N)=\sum_{\ell\in\mathbf Z} c_\ell q_N^{b_0\ell^2},
             \quad c_{\ell+90}=c_\ell=c_{-\ell},\quad b_0=N/180 .
$$
Enlarge the fixed prime-to-$p$ level so $b_0$ is an integer. The second symmetry follows from $S(-z)=S(z)$ by extracting the individual Fourier coefficients before putting $z=0$. Choose the common scalar so that this theta form evaluated in the Néron frame is $F$. This is an algebraic normalization. Indeed the theta coordinates are projectively algebraic by the marked finite theta structure. On the level curve the ratio of the corresponding theta series to $\eta$ is an algebraic modular function over a number field by its Fourier expansion. The value in the Néron frame is the product of that ratio with a 24th root of the algebraic discriminant, up to the fixed rational discriminant convention. Thus the nonzero coefficient of $t^3$ at the prescribed algebraic lift is algebraic and fixes the remaining scalar. One may trivialize the half-weight line on this same cover using the discriminant root. These constructions retain the finite multiplier. They give integral sections and integral expansions on the smooth marked locus away from fixed denominators after excluding finitely many primes.

Fix a finite Galois number field containing the homogeneous theta coordinates with this scalar, the old markings, level roots of unity, and the fixed initial branch data. There is a positive-density set of marked rational primes whose arithmetic Frobenius on that field is complex conjugation; enlarge the field by $K$ and $\mu_N$ first. On this set $p\equiv-1\bmod N$ and the unramified Frobenius $\sigma$ at the mark satisfies $\sigma^2=1$ on these coefficients. We state the formulas with this set understood. More generally one retains the transformed coefficients
$$
                      c'_\ell=\sigma^{-2}c_{p\ell}.
$$
The associated theta section is denoted $F'$. On the specified set $F'=F$, as the complete Fourier vectors agree. Choose the Frobenius lift semilinearly on constants; on the Tate level it carries $q_N$ to $q_N^p$. The prime-to-$p$ markings are carried through the isogeny, including $\zeta_N\mapsto\zeta_N^p$. In particular the target branch is the Frobenius transport of the prescribed center. All identities below are interpreted on these marked components.

On the ordinary formal locus let $I$ be the quotient by the canonical subgroup of order $p$ and let $\Phi$ be the corresponding lift of the base Frobenius. Use the same algebraic gauge $\omega'$ on the target, and put
$$
                       I^*\omega'=p\,\mu\,\omega .
$$
The unit $\mu$ reduces to $H^{-1}$: the dual differential multiplier is $\mu^{-1}$ and reduces to the multiplier of Verschiebung in these two Frobenius-related frames. We take the square roots compatible with the specified Hasse cover. Equivalently the pullback of an étale square root on the ordinary target is lifted uniquely with its chosen Frobenius reduction; $\mu^{1/2}$ is chosen in the source by this reduction. The canonical subgroup and the two local branches used here are those of [Deligne–Rapoport, Chapter V](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf).

With $\Phi_*$ the trace of differentials for this degree-$p$ map, there is an exact identity in characteristic zero on the ordinary formal locus:
$$
        \Phi_*\big(\mu^{3/2} F\,\kappa\big)
                   =\mu^{1/2}\,\Phi^*F'\,\kappa .                    \tag{1}
$$
On the right $\mu$ is the canonical multiplier on the target, for its next canonical isogeny. To verify the identity let $g$ be the coefficient of the algebraic source differential in the Tate frame $du/u$. Thus $F=g^{-1/2}T$, $\kappa=g^2\,dq/q$, and $\mu=\Phi^*g/g$ because the multiplicative isogeny is $u\mapsto u^p$. The input in (1) becomes $(\Phi^*g)^{3/2}T\,dq/q$. The trace sends $q_N^{pn}dq/q$ to $q_N^n\,dq/q$ and kills the other exponents; scalars undergo $\sigma^{-1}$. This follows by summing the $p$ inverse branches with their differential factor $1/p$. Since $p\nmid b_0$, the surviving indices are exactly the multiples of $p$ in $\ell$. Hence $\Phi_*(T\,dq/q)=(\Phi^*T')\,dq/q$. Multiplication by $g^{3/2}$ gives the right side of (1). This calculation in a Tate Laurent expansion proves the rigid identity on the component. An integral differential zero in the expansion is zero by successive reduction modulo $p$ and injectivity at a smooth cusp of the component; denominators at the boundaries are handled on its function field. The roots in this calculation are fixed together in a Tate Laurent parameter of prime-to-$p$ width. This use of cusp expansions is on the ordinary tube and does not evaluate a canonical subgroup at a characteristic-zero supersingular point.

In the special fibre, with $C$ the coefficient-semilinear Cartier operator, (1) gives
$$
          C\left(\frac{F\,\kappa}{H^{3/2}}\right)
                    =\frac{(F')^p\,\kappa}{\sqrt H}.                 \tag{2}
$$
For an independent verification trivialize the Hodge line by the canonical Igusa section $\mathfrak a=h\omega$, $h^{p-1}=H$. Its Fourier expansion is one in the Tate frame. Then $\operatorname{KS}(\mathfrak a^2)=h^2\kappa$ and the input is $h^{-3p/2}(h^{-1/2}F)\operatorname{KS}(\mathfrak a^2)$. At the cusp, Cartier takes the unary theta factor times $dq/q$ to the $p$th power of the transformed unary theta factor times $dq/q$, by the same exponent calculation. Pulling the scalar through Cartier gives (2) as meromorphic forms, including regular terms. The section and cusp test are [Gross, Propositions 5.2 and 5.5 and the differential comparison in 5.7–5.9](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf#page=17). The finite étale changes on the ordinary open commute with Cartier. They also commute with (1): the relative Frobenius square for an étale cover is cartesian modulo $p$ and lifts by formal étaleness. This applies after adjoining $w$ below, with its branch points removed.

Write $t=t_0w^2$ with $t_0^3=-27/4$ and $v=w^6$. At the original branch the input of (2) equals a nonzero constant times $\omega_0=w^4 f(v)\,dw/((1-v)J_m(v)^{3/2})$. On the chosen Frobenius set the output is a nonzero constant times $w^{6p} f(v)^p\,dw/((1-v)\sqrt{J_m(v)})$. Thus the global Cartier image has exact order $6p$ here. More precisely, with $M=(p-5)/6$ and a nonzero scalar $\epsilon_p$ independent of $s$,
$$
 \left([v^{M+ps}]\frac{f(v)}{(1-v)J_m(v)^{3/2}}\right)^{1/p}
        =\epsilon_p [v^{s-p}]\frac{f(v)^p}{(1-v)\sqrt{J_m(v)}}
                    \quad(s\ge0) .                                  \tag{3}
$$
Negative indices mean zero. This gives $p$ consecutive zeros in this Cartier column and a unit at $s=p$. The order concerns the original finite vector on an actual positive-density set of study primes, independently of the order of the signed arithmetic series.

## The divided coefficient on the punctured supersingular disk

For the rest of the proof take the fixed Frobenius set above. Work in the $p$-adic completion of the integral Laurent ring at the marked branch. All pole orders in a reduction modulo $p^s$ refer to this Laurent expansion; no canonical subgroup at $w=0$ is needed. Lift $d_p$ to a unit and use the polynomial and truncation from the single-angle source:
$$
 H_L=d_p\,t b(v),\quad b=J_m+2ec\,\partial_\beta J_m^\beta|_0,\quad
 E=ec/p,\quad q_1=(Q-1)/p .
$$
Here $d=3m+1$, $e=7/4+4d(d+2)$ and $c=-1/[24(d+1)]$. The full physical differential is $\Omega_p=w^4 f(v)Q(v)\,dw/((1-v)b(v)^{3/2})$. Define its uncorrected reduction $R_0(v)=f(v)/((1-v)J_m(v)^{3/2})$. In particular $\omega_0=w^4 R_0(v)\,dw$. We shall compute the extra digit that remains after (3). Put
$$
  h_t=(\Phi(t)-t^p)/p,\qquad h_w=(\Phi(w)-w^p)/p,\qquad
  u=(\mu H_L-1)/p ,
$$
taking their reductions in the indicated Laurent fields when they occur in characteristic $p$.

At a supersingular point of the modular curve with a rigid prime-to-$p$ marking the completed cyclic $p$-isogeny ring is $W(k)[[x,y]]/(xy-p)$. On $y=0$ the source projection is separable of degree one and the target projection is Frobenius. On $x=0$ these roles are interchanged; see [Katz–Mazur, the crossings theorem and its cyclic application, Chapter 13](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=204). In particular there is no coarse-curve automorphism quotient here. On the first ordinary branch substitute $y=p/x$. The source parameter $t$ modulo $p^2$ is a series in $x$ with regular correction: its linear coefficient in $y$ without a factor of $x$ is zero modulo $p$, since its restriction to $x=0$ is a $p$th power. Terms with $xy$ are regular. Its separable parameter on $y=0$ has invertible linear term, so the inverse change in this computation also has regular correction. The target coordinate may retain a linear term in $y$, and therefore $h_t$ has at most a simple pole in $t$. The two differential multipliers of the isogeny and its dual multiply to $p$. They vanish modulo the respective Frobenius components; hence they are $y$ and $x$ times units, respectively. Consequently $\mu^{-1}$ is $x$ times a unit. After substituting $y=p/x$, this shows that $u$ has at most a simple pole. These assertions use the smooth $t$-coordinate on the full marking; its versality at $t=0$ follows also from the nonzero Kodaira–Spencer coefficient.

Let $\Phi_0(w)=w^p$, acting by the same $\sigma$ on constants. The first variation of the trace of an integral Laurent differential $\eta$ is
$$
     \Phi_*\eta-(\Phi_0)_*\eta
                 \equiv-p\,d\big(C(h_w\bar\eta)/dw\big)\pmod{p^2}.    \tag{4}
$$
Indeed test the constant-term residue pairing against each target monomial $\xi^n$, $n\in\mathbf Z$. Pulling this monomial back through $\Phi$ gives $w^{pn}+p n w^{p(n-1)}h_w\bmod p^2$. Residue duality for the trace and integration by parts give (4), with the inverse Frobenius on coefficients. This residue identity holds on the completed Laurent ring by continuity, or at each finite precision by lifting monomials and using the change of variable for residues on an annulus. The operator here is the full trace of differentials; the differential of the inverse branch already contributes $1/p$ at the Tate cusp.

The right side of (1) has zero constant coefficient in the $w$-coordinate modulo $p^2$. In fact $F'(t)=t^3$ times a regular unit at the transported center. Its value at $\Phi(t)$ has terms of order at least $3p$ in $t$ at precision one and at least $2p-1$ in the next correction. The factor $\mu^{1/2}$ is $H_L^{-1/2}(1+pu/2)$ there, and $\kappa$ is a unit times $w\,dw$. These bounds suffice even at the puncture. Since $Q-(\mu H_L)^{3/2}\equiv p(q_1-3u/2)\bmod p^2$, formula (4) at the constant coefficient yields
$$
 \frac{[w^{p-1}]\Omega_p}{p}
       =[w^{p-1}](q_1-3u/2)\,\omega_0+
                         [w^{2p-1}]h_w\omega_0\quad\bmod p .          \tag{5}
$$
Coefficient extraction on forms includes division by $dw$. The constant converting $F\kappa/H_L^{3/2}$ to the corresponding $w$-differential cancels before reduction. Directly, pairing (1) with $1/w$ uses $1/\Phi(w)=w^{-p}-p h_w w^{-2p}\bmod p^2$ and gives the same positive sign in the last term.

## Canonical changes of the Hodge frame and of the coordinate

The Hodge multiplier error in (5) is determined to all the required degrees by a rational differential equation. Primes on functions in this paragraph mean $d/dt$. Since $\Phi^*\kappa=p\mu^2\kappa$, the coordinate error satisfies
$$
                    h_t'=\frac{W^{1-p}}{H^2}-t^{p-1}.                \tag{6}
$$
To compute $u'$, write $\ell=g'/g$ in the Tate frame used for (1). This is the logarithmic derivative of the period on the multiplicative cycle: in complex uniformization that cycle has period $2\pi i\,g$, with a fixed normalization of the invariant differential. Thus $\ell$ satisfies the Riccati equation attached to $((4t^3+27)y')'+(7/4)t y=0$. It is a function on the completed ordinary base at the required precision. More explicitly the identity $\ell=-\mu'/\mu+\Phi'(t)\Phi^*\ell$ recovers it by iteration since $\Phi'(t)$ is divisible by $p$ there. The initial Tate expansion of $\ell$ is integral on the ordinary generic function field: use $d/dt=(q\,dt/dq)^{-1}q\,d/dq$; $q\,dt/dq$ has nonzero reduction by separability of the Tate parameter and the nonzero Kodaira–Spencer form. The iteration therefore gives its expansion modulo every $p^n$ without an analytic continuation of an additive elliptic logarithm. At each precision the resulting functions are meromorphic on the special fibre after restriction to its ordinary generic point. In particular $\ell\equiv H'/H\bmod p$.

Set $r=H_L'/H_L+ec\,(\log(1-v))'$. Its Riccati residual is divisible by $p^2$ as a rational function integral at the generic point. To see this globally, at $\lambda_0=-4d(d+2)$ the exact polynomial solution is $k=tJ_m(v)$, and its exact parameter derivative at $\lambda_0$ is $2ct\,\partial_\beta J_m^\beta|_0+ck\log(1-v)$. These are the inhomogeneous differential identities (3), (6) and (7c) of [the Jacobi calculation](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md). Substitution of $t b(v)(1-v)^{ec}$ in the differential operator and division by this same expression only involves rational logarithmic derivatives. Its constant and first-order residuals in $e$ vanish and the denominator polynomials are units at the ordinary generic point. Thus the linearized Riccati equation for $L_1=(\ell-r)/p\bmod p$ gives $(H^2 L_1/W)'=0$. Over a perfect constant field the kernel of $d/dt$ on the separable function field consists of $p$th powers. Consequently $L_1=G^p W/H^2$ there.

Taking the logarithmic derivative in $\mu H_L=1+pu$ and using $\mu'/\mu=\Phi'(t)\Phi^*\ell-\ell$ gives
$$
      du+E\,d\log(1-v)=B^p\,\frac{W\,dt}{H^2}
$$
for some meromorphic $B$: the term from $\Phi^*\ell$ is $(H'/(HW))^p W/H^2$, and the other term is $-L_1$. Applying Cartier determines $B$ itself, since $C(W\,dt/H^2)=W\,dt$ globally by (5a) of the Jacobi calculation. As $E\bmod p\in\mathbf F_p$ one obtains $B=-E v'$. In particular
$$
            u'= E Wv'-E(v')^p W/H^2.                                \tag{7}
$$
The second term starts in order $2p-2$ at zero because $v'$ has order two and $H$ has order one. The possible simple pole of $u$ is therefore absent. Up to degree $(p+1)/2<p$ its only undetermined term is a constant, and $u=-E\log(1-v)+\mathrm{constant}$ on this window. The constant gives zero in (5) by (3). Hence the explicit cusp-log term in $q_1$ cancels the frame correction.

We finish the genuine coordinate correction. As in (4)–(5) of the Jacobi calculation, put $a=P+kL$ with the polynomial $P$ of degree less than $d$ in $t$ and
$$
   L'=\gamma^{-2}\,t/(t^3+27/4),\qquad
   W\,dt/k^2=-d(P/k)-dL,\qquad \gamma=(-1)^m m!/(4/3)_m.
$$
Thus a rational primitive for (6) consists of $-d_p^{-2}W^{-p}P/k$ plus a polynomial primitive of $-d_p^{-2}W^{-p}L'-t^{p-1}$. The latter integrand is a polynomial of degree at most $3p-2$ with powers from $1+3\mathbf Z$ apart from the explicitly subtracted monomial. The only possible integrability obstruction is degree $p-1$; its coefficient vanishes because (6) is known to have the meromorphic primitive $h_t$. This also follows from the Cartier identity for $W\,dt/H^2$. Choose zero coefficient on $p$th powers in the polynomial primitive. Two such rational or Laurent primitives differ by a $p$th power. Both have at most simple pole at the center, so their difference is a regular $p$th power there.

Let $K_0=(p-1)/2$ and write
$$
   V_*(v)=\frac{a(v)}{J_m(v)}
        =\frac{P(v)}{J_m(v)}
                   -\frac{v}{\gamma^2}\sum_{i\ge0}\frac{v^i}{3i+2}.
$$
Here $P(v)$ denotes the invariant polynomial $P(t)$ in the $v$-coordinate. Let $V_\flat$ denote its expansion through degree $K_0$ with the summand of the sum having $3i+2=p$ omitted before reduction. This is the only such nonunit denominator through $K_0$. Through the required $t$-degrees $W^{-p}=1+O(t^{3p})$, and the explicit primitive above agrees with $-d_p^{-2}t^{-1}V_\flat(v)$ up to a regular $p$th power and terms of order greater than $3K_0-1$. The suppressed primitive coefficient corresponds precisely to the $t^p$ term. In passing to $w$, the coordinate identity $t=t_0w^2$ gives $h_w=h_t/(2\sigma(t_0)w^p)$ up to a scalar times $w^p$. Each regular $p$th-power ambiguity divided by $w^p$ contributes zero to $[w^{2p-1}]h_w\omega_0$: after Cartier it multiplies the order-$6p$ image (3) by a function with at most a simple pole. The scalar times $w^p$ also contributes zero by (3).

Substitution in (5) now gives the full one-digit formula over the residue field:
$$
 \boxed{\displaystyle
  \frac{[w^{p-1}]\Omega_p}{p}\equiv
  \frac12[v^M]R_0(v)\log V_*(v)
  -\frac{[v^{K_0}]R_0(v)V_\flat(v)}
         {2d_p^2(-27/4)^{(p+1)/3}}\pmod p .}                        \tag{8}
$$
Only the short Taylor logarithm through $M$ occurs in the first term. For the second term use $[w^{3p-1}]w^4t^{-1}=t_0^{-1}[w^{3p-3}]$ as a coefficient shift on the remaining series and $t_0\sigma(t_0)=(-27/4)^{(p+1)/3}\bmod p$. In the normalization of the original signed derivative $N_p(0)\bmod p$ is (8) multiplied by the nonzero scalar $-4200\cdot1080^{(p+1)/2-3}((p+1)/2)!\,(-4/27)^M$. All old coefficients in $R_0$ belong to the same marked function $f$. Formula (8) uses the single Padé row $P/J_m$ and its complementary cusp integral. It requires only characteristic-$p$ operations after omitting the specified summand.

The orders in (3) alone impose no extra vanishing in (8). Multiple heat indices $a(p+1)$ give different residue numerators: replacing $a=1$ by $a=1+pb$ introduces the further factor $(A/B)^{bp(p+1)/2}$, with period denominators outside the original low window. Therefore coincidence of indices with a later coefficient in (3) does not identify that coefficient with another divided heat value. In the exact restricted interpolation of the degree-fourteen section the nonconstant coefficients of $N_p(X)$ are already in $p\mathcal O$, giving $N_p(1+pb)\equiv N_p(1)\bmod p^2$. Establishing nonvanishing of (8) for infinitely many prime indices, or nonvanishing of the full endpoint at higher precision for infinitely many primes, remains open.