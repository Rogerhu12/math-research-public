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

## 补证：Fixed coefficients for the original angle and its oriented square at every inert prime

完整补证原稿见 [来源笔记](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md)。以下保留全部证明正文。

# Fixed coefficients for the complete marked angle and its oriented Eisenstein square at every good inert prime

Keep $E_1:y^2=x^3+1$, its spherical degree-90 section $S$ for $E_{225}$, and $u_n=S^{(n)}(0)$. The invariant $N_p(0)$ is the integral endpoint of [the complete section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). We give a unit test for it at every sufficiently large inert prime using one coefficient of a fixed germ, and an independent formula for its square using the six oriented Eisenstein terms. The second formula removes all half-weights. The proofs use the true interpolation at the positive integers $1,2$.

Use $x=-4/27$, $v=xt^3$, $W=(1-v)^{-1}$, the two normalized periods
$$
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v),\qquad U=A/B,\qquad H=W/B^2 .
$$
The Wronskian reads $(1-3\vartheta)U=H$, where $\vartheta=v\,d/dv$. Put $r=p+1$, $k=r/6$, $h=r/3$, and $b=b_{90}=90p[z^{p+1}]\log(\sigma(z)/z)$. All these primes have $p=6k-1$. By the restricted series for the unfiltered original angle, $N_p(a)\equiv N_p(0)\bmod p$ at every integral $a$. Indeed after the constant $w_r^S$ its summand with index $l\ge2$ has the factor $(p/b)^{l-1}w^S_{lr}$ and therefore positive valuation by the coefficient bound in the cited source. Exactly,
$$
     N_p(1)=[z^r]S,\qquad N_p(2)=p b^{-1}[z^{2r}]S .                 \tag{1}
$$
The tests below read the reduction of this same value. In particular a nonzero test proves finiteness of the entire usual $p$-primary group, whereas reduction to zero does not determine the full characteristic-zero endpoint.

## A single fixed coefficient

Let $F(t)=t^3 f(v)$ be the original half-weight function, $f(0)=1$, and define
$$
              \mathcal H(v)=f(v)\,W(v)\frac{\sqrt{A(v)}}{B(v)^2}
                              \quad(\sqrt A(0)=1).
$$
This is a fixed rational-coefficient analytic germ on the marked branch. Its algebraic factor $F$ comes from the entire theta vector of the section. Then
$$
 N_p(0)\equiv
     -\frac{1050}{b}\,1080^{p-2}x^{h-1}
              [v^{h-1}]\mathcal H(v)\pmod p .                         \tag{2}
$$
The displayed factor is a unit for all the indicated primes.

Indeed the heat normalization and change of residue in [the single-angle source, (1)–(3)](../notes/2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md) give
$$
 u_{2j}=4200\,1080^{j-3}j!\,x^{j/3-1}
    [v^{j/3-1}]\,f W B^{-3/2} U^{j-1/2}
                           \quad(3\mid j).
$$
At $j=r$, the index is $h-1$. The coefficients of $B$ are integral through this degree: the first possible $p$-factor in $(4/3)_i$ occurs at $i=(2p-1)/3$. Those of $A$ are integral here too, since the first possible $p$-factor in $(2/3)_i$ is at $i=h$. The constant terms of the two periods are one. Hence $U^{p+1/2}\equiv U^{1/2}$ throughout this coefficient window, proving the formula for $u_{2r}/p$ using $r!/p\equiv-1$. Finally $(2r)!/p^2\equiv4$ by separating the two complete blocks of units and the factors $p,2p,2p+1,2p+2$. Equation (1) gives (2). In particular the endpoint, which required division by $p$ at the initial heat index $r/2$, becomes an integral test before the first denominator of $A$ at heat index $r$.

## A formula with the original six terms and integer powers of the periods

Use $F_2(t)=t^6 f_2(v)$ and its [oriented sum of six functions from the original Eisenstein values, (5)](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). Define $G=f_2W/B$ and $C_*=35^2\,6!(-540)^{-6}$. For a series $S$ write $S_i=[v^i]S$. In the full range $0\le i\le 2h-2$ the coefficients $G_i,H_i$ are integral: the last index precedes $(2p-1)/3$ and all old rational-coefficient algebraic series here have good integral expansions away from a fixed finite set. Thus the only possible nonintegral coefficient of $U$ in this range is $U_h=-H_h/p$, by its Wronskian. Define a polynomial $V$ by
$$
 V_i=H_i/(1-3i)\ (0\le i\le2h-2,\ i\ne h),\qquad V_h=0,
 \qquad c_p=-H_h .
$$
In particular $U=V+(c_p/p)v^h$ through this full range as a characteristic-zero coefficient identity. Put
$$
 {\cal D}_p=[v^{2h-2}]G V^2+2c_p[v^{h-2}]G U\log U,\qquad
 T_1=-\frac{1}{C_*(-540)^r x^{h-2}}.
$$
There is an equality in the residue field
$$
                         {\cal D}_p=2c_pT_1\,N_p(0)^2 .                \tag{3}
$$
Every term on the left is evaluated directly modulo $p$. The denominator in the deleted coefficient never appears in this evaluation. The logarithm uses only the short interval below $h$ and can equivalently use $V$ there.

For the proof write $d_p=[t][X^{p-1}](X^3+tX+1)^{(p-1)/2}$. The global Cartier identity (5a) of [the Jacobi-period calculation](../notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md), at the constant output coefficient in $t$, gives $H_h=d_p^2x^{-h}\bmod p$. Indeed the Hasse polynomial is $d_p t J_m(v)$ and $J_m\equiv B$ through index $h$: the first parameter numerator divisible by $p$ in the hypergeometric series terminates its coefficients modulo $p$, before its denominator first encounters $p$. Equivalently use the first-variation formula for $B$ or the coefficient ratio in that source. For clarity the numerator with this first zero corresponds to the rising parameter having numerator $5$ when $p\equiv5\bmod12$, and to that having numerator $11$ when $p\equiv11\bmod12$. Both give $m=\lfloor p/12\rfloor$. Thus $c_p$ is a unit.

The scalar $b$ also has an elementary comparison with $d_p$. In $s=w^6$, $w=x_E^{-1/2}$ for the elliptic coordinate $x_E$, write $D=(1+s)^{-1/2}$, $z=wV_E(s)$, $w\zeta=H_E(s)$, and $\sigma=wL_E(s)$ as in (3) of the complete section. Then $H_{E,i}=-D_i/(6i-1)$ and $6\vartheta\log L_E=DH_E-1$. Up to degree $k$ the only nonintegral contribution to $\log L_E$ is $-D_k/(6kp)$ in that last degree, while $V_E$ and $\log V_E$ are integral there. Replacing $w$ by the inverse function of $z=wV_E(w^6)$ preserves that first divided coefficient modulo integral terms. Consequently
$$
 b=-90D_k=-90\binom{(p-1)/2}{k}=-540d_p\pmod p .
$$
For the last equality the multinomial coefficient of $tX$ once, $X^3$ exactly $2k-1$ times, and 1 exactly $k-1$ times is $d_p=k\binom{(p-1)/2}{k}$, and $6k=1\bmod p$.

From [the joint Hermite formula, (1) and (6)](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) one has
$$
 u_n^2=C_*(-540)^n\,n!\,x^{n/3-2}
                       [v^{n/3-2}]G U^n \qquad(6\mid n,\ n\ge6).
$$
Let $L=[v^{h-2}]G U\log U$ and $g_1=[v^{h-2}]G V$. At $n=r$ equation (1) gives
$$
               g_1\in p\mathcal O,\qquad
                  g_1/p=T_1 N_p(0)^2-L\pmod p.                       \tag{4}
$$
This uses $U^{p+1}\equiv U(1+p\log U)\bmod p^2$ through degree $h-2<p$ where the inputs are integral. At $n=2r$ the coefficient is
$$
 [v^{2h-2}]G V^{2r}+(2r)c_p\, [v^{h-2}]G V^{2r-1}/p .
$$
Higher powers of the exceptional coefficient have degree at least $2h$. In the first summand reduction gives $G V^2$ in its whole window $2h-2<p$. In the second, $V^{2r-1}\equiv V(1+2p\log V)\bmod p^2$ through $h-2$. Substitution of (4) and the $a=2$ formula of (1) therefore gives
$$
 T_2 b^2N_p(0)^2=[v^{2h-2}]G V^2+2c_p(T_1 N_p(0)^2+L),\qquad
 T_2=4/(C_*(-540)^{2r}x^{2h-2}).
$$
The constants calculated above give $T_2b^2/(c_pT_1)=4$: use $(-540)^r=540^2\bmod p$. This proves (3); hence the two true indices do not cancel the scale of the signed square. Equation (4) also shows that an arbitrary *integral* change of $V_h$ has zero effect on (3), since its change in the high coefficient is a multiple of $g_1$.

## Frobenius on the two old theta generators

The entire Cartier image and the divided calculation in [the canonical isogeny formula (1)–(8)](../notes/2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md) also apply to every sufficiently large inert prime, with a common unit allowed on the transformed theta series. Here are the signs and the finite-level extension needed for this assertion.

The two standard symmetric Heisenberg lifts $U_0,V_0$ on $\mathcal O_{E_1}(90[O])$ can be obtained from the ordered half-period basis in $E_1[180]$. For each generator choose a symmetric lift of its half point to the theta group of the squared line and take its square followed by the canonical transfer to the original line. The two choices of symmetric lift differ by $-1$ and give the same result. Replacing both half points by their multiples by the same odd integer $a$ takes the two resulting generators to $U_0^a,V_0^a$: taking that power of either half lift is a symmetric lift of the new half point and transfer commutes with it. This construction is algebraic and commutes with Galois; the symmetric line here is a ninetieth power and is totally symmetric. See [Mumford, Section 3 and Remark 3 on p. 319](https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf), [Robert, Theorem 1.1 and its squared-lift proof](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/notes/2013-04-theta-sym.pdf), and [Le Fourn, Section 8A and (8-11), for the standard analytic translation law](https://msp.org/ant/2019/13-1/ant-v13-n1-s.pdf#page=201). In that law the standard period basis gives exactly shift and diagonal character on the Fourier basis: translation by $1/90$ multiplies the $\ell$th series by the $\ell$th power of $\exp(2\pi i/90)$ and the normalized $\tau_0/90$-translation shifts its index by one. The normalization of the reduced theta by its Gaussian simply conjugates these two operators.

Write $a=-p$. At every good inert prime Frobenius squared on the old $180$-torsion is multiplication by $a$. This follows from $a_p(E_1)=0$ and the characteristic polynomial on the prime-to-$p$ Tate module; alternatively the cube map on $\mathbf F_p$ is bijective and gives the trace zero directly. Thus $\sigma^2$ takes the two actual lifted operators to their $a$th powers and sends the $90$th root $\zeta$ to $\zeta^{a^2}$. In a basis with $V_0e_j=\zeta^j e_j$ and $U_0e_j=e_{j+1}$ the simple eigenspaces imply $\sigma^2e_j=\lambda_j e_{aj}$. The shift makes all $\lambda_j$ equal. The section $S$ is defined over $\mathbf Q$: in the algebraic frame of the divisor $90[O]$ it is $P_{225}(x_E^3)$ times the canonical section. Hence $\sigma^2c_j$ is a common nonzero multiple of $c_{aj}=c_{pj}$ by evenness. This statement is independent of the common normalization of the coordinates. All these possible constants are units after removing finitely many primes: the old coordinates and all their Galois conjugates lie in one fixed number field, and only finitely many nonzero coordinate ratios occur.

Consequently the transformed Fourier vector $c'_j=\sigma^{-2}c_{pj}$ is projectively the original one at every such $p$. The transported normalized branch $F'$ is a nonzero unit times $F$, so the exact order $6p$ of the complete first Cartier image at the center and the vanishing of the constant term of the canonical trace through the next digit hold there. The common scalar drops out of the divided coefficient because that target constant is zero. No assertion of infinitude for the nonzero values in (2) or (3) follows from the projective invariance.

There is also a fixed coefficient version of the single-angle formula (8) there. Put $M=k-1$, $K_0=3k-1$ and $G_0=fW/B^{3/2}$. Through degree $K_0$ one has $B=J_m\bmod p$, since $K_0<(2p-1)/3$. The reduced complementary ratio with its resonant summand removed has coefficients $H_i/(1-3i)$ for every $i\ne h$ in this window, by differentiating the ratio as in that proof (the omitted primitive only changes the equation in degree $h$). Its coefficient at $h$ does not affect $[v^{K_0}]G_0 V$ since $K_0-h=M$ and $[v^M]G_0=0\bmod p$ by the first Cartier formula. Its short logarithm is simply $\log U$. In particular the two terms of the original undoubled formula can be evaluated with fixed $G_0,H,U$ and the one removed index. Equation (2) gives a single fixed coefficient at the intermediate index $h-1$ for the same unit test. What is still needed is a cross-prime nonvanishing result for this specific marked function or a corresponding higher-precision result.

## 补证：Infinite monodromy span and nonzero Hankel minors of the fixed inert kernels

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md)。以下保留全部证明正文。

# Infinite monodromy span of the two fixed inert coefficient kernels

We use the actual fixed functions of [the original inert coefficient formulas](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Put
$$
v=-4t^3/27,\quad W=(1-v)^{-1},\quad
A={}_2F_1(1/12,7/12;2/3;v),\quad
B={}_2F_1(5/12,11/12;4/3;v),\quad K=tB.
$$
The two functions $f(v),f_2(v)$ are the original nonzero algebraic old-level factors, with value one at zero. Consider the fixed germs
$$
\mathcal H(v)=f(v)W(v)\frac{\sqrt{A(v)}}{B(v)^2},
\qquad
\mathcal J(v)=f_2(v)W(v)\frac{A(v)^2}{B(v)^3}.                 \tag{1}
$$
The first germ reads the actual $N_p(0)\bmod p$ at index $(p-2)/3$, up to its already specified unit. The second is the fixed expression underlying the $G V^2$ term of the oriented-square formula before its exceptional coefficient is removed. We do not replace that formula by the uncorrected coefficient of $\mathcal J$.

**Proved.** Each germ in (1) has an infinite-dimensional space of analytic continuations over $\mathbf C$, even after passing to any fixed finite algebraic cover of the base. Neither is D-finite: neither satisfies a nonzero linear differential equation with coefficients algebraic over $\mathbf C(v)$. In particular their ordinary coefficient Hankel matrices have infinite rank. For each integer $r\ge1$ and for either coefficient sequence $(a_n)$ there are indices $0\le i_1<\cdots<i_r$ for which
$$
                  \det(a_{i_\alpha+j})_
                    {1\le\alpha\le r,\ 0\le j<r}\ne0.                \tag{2}
$$
This supplies genuine nonzero minors for the fixed native kernel. It does not give the bounds on their row indices, denominator cost, or bad-prime rank loss that a determinant proof of cross-prime nonvanishing would also require.

## Monodromy of the two actual periods

Both $A$ and $K$ solve
$$
 ((4t^3+27)y')'+\tfrac74 t y=0,                                  \tag{3}
$$
and their Wronskian is a nonzero constant times $(4t^3+27)^{-1}$. This is the same equation as in the original Jacobi calculation. We give the needed monodromy argument directly.

At each of the three roots $\tau$ of $D(t)=4t^3+27$, a normalized analytic solution $y_0(\tau)=1$ exists. Substitution of its power series in (3) determines each subsequent coefficient: the coefficient multiplying the new term of degree $n$ is $D'(\tau)n^2$, which is nonzero. A second local solution is
$$
                         y_0(t)\int\frac{dt}{D(t)y_0(t)^2}.
$$
The integrand has a simple pole with nonzero residue. Thus the local monodromy is a nonidentity unipotent matrix. It has determinant one, also directly from the rational Wronskian.

At infinity a trial solution $t^a$ gives the indicial equation
$$
                4a(a-1)+12a+\tfrac74=0.
$$
Its roots are $-1/4$ and $-7/4$. Their difference is not an integer, so the two Frobenius solutions give local monodromy eigenvalues $i$ and $-i$, in either orientation of the loop. In particular this monodromy has no fixed vector.

The three finite local unipotents cannot all fix the same line: their product would then fix that line pointwise, whereas its inverse is the monodromy at infinity. Two of them therefore have different fixed lines. The Zariski closure of the monodromy group is $\mathrm{SL}_2(\mathbf C)$. Indeed a nonidentity unipotent has its full one-parameter unipotent group as the Zariski closure of its powers. Two such groups with different fixed lines generate $\mathrm{SL}_2$: after putting the first nilpotent in the upper triangular form, the second has a nonzero lower left entry, and these two nilpotents and their commutators span its three-dimensional Lie algebra. The determinant is already one.

The algebraic factors in (1), as well as coefficients of a proposed algebraic differential equation, become single valued on a finite cover. Restricting to its monodromy subgroup preserves this Zariski closure. A finite-index subgroup of a group dense in the connected algebraic group $\mathrm{SL}_2$ is still Zariski dense; otherwise finitely many translates of its proper closed closure would cover $\mathrm{SL}_2$.

## Independent branches from their distinct poles

Choose an ordinary complex base point $t_*$ close to, but different from, zero, where $A,K$ and the algebraic factors are nonzero. The period ratio
$$
                              z=A/K
$$
is nonconstant, as its derivative is a nonzero Wronskian divided by $K^2$. It is a local coordinate near such a point. Write a monodromy matrix in the period basis as
$$
           \begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad ad-bc=1.
$$
After the algebraic factors have been made single valued, a branch of the first germ, considered as a function of $t$, is
$$
        R_1(t) K(t)^{-3/2}
                    \frac{\sqrt{az+b}}{(cz+d)^2},
       \qquad R_1(t)=t^2 f(v)W(v),                                \tag{4}
$$
up to the harmless sign of the square root. A branch of the second is
$$
        R_2(t) K(t)^{-1}
                    \frac{(az+b)^2}{(cz+d)^3},
       \qquad R_2(t)=t^3 f_2(v)W(v).                              \tag{5}
$$
For any finite selection of monodromy paths, the paths can avoid the isolated zeros and poles involved; changing a square-root lift only changes a nonzero scalar sign.

There are infinitely many different projective rows $[c:d]$ in this subgroup. A finite orbit would be a finite subset of $\mathbf P^1$ preserved by its Zariski closure, which is impossible for $\mathrm{SL}_2$. Choose as many matrices as desired with distinct finite points $z_j=-d_j/c_j$.

The corresponding functions in (4) are linearly independent over $\mathbf C$. After removing their common nonzero factor, any proposed linear relation is a relation between algebraic functions of the local coordinate $z$. Continue this finite set of algebraic functions toward $z_j$. The $j$th one has a pole of order exactly two, because
$$
                 a_jz_j+b_j=-1/c_j\ne0.
$$
The other functions have no pole there. One of their square roots may have a branch zero there, which is bounded and cannot cancel a pole. Multiplication by $(z-z_j)^2$ and passage to the limit forces the $j$th scalar coefficient to be zero. Doing this for every $j$ proves independence. The same proof applies to (5), with poles of order three and no square-root issue.

Consequently the branches span spaces of arbitrarily large dimension. If one of the germs satisfied an equation of order $q$ with algebraic coefficients, pass to the finite cover making those coefficients and its old factor single valued. Away from the finite singular set, continuations of one solution all lie in the $q$-dimensional local solution space. Equations (4)–(5) contradict that assertion. This also proves the claim over the $v$ coordinate: an equation there would pull back by the algebraic change $v=-4t^3/27$ to such an equation in $t$.

## The actual coefficient matrices and the remaining arithmetic issue

A rational power series satisfies a nonzero linear differential equation; thus the two germs are nonrational. More directly, finite rank of a Hankel coefficient matrix forces rationality. If its first $r+1$ columns satisfy
$$
       (a_{i+r})_{i\ge0}=\sum_{j<r}d_j(a_{i+j})_{i\ge0},
$$
then $a_{i+r}=\sum_{j<r}d_ja_{i+j}$ for every $i\ge0$. Multiplying the power series by the polynomial with coefficients given by this recurrence leaves a polynomial of degree less than $r$. The generating series is rational. Any finite column relation can be solved for its last nonzero column, so nonrationality says that every initial finite collection of columns is independent. Choosing finitely many coordinate rows that detect this independence proves (2).

For any fixed disk $|v|\le R$ on which the original branch is holomorphic, let $C_R$ bound its absolute value. Cauchy's inequality and the determinant expansion give the valid bound
$$
 \left|\det(a_{i_\alpha+j})_{\alpha,j}\right|
       \le r!\,C_R^r
          R^{-\sum_\alpha i_\alpha-r(r-1)/2}.                       \tag{6}
$$
No bound on the necessary row positions was assumed. The original arithmetic unit test is still the specific coefficient $a_{(p-2)/3}$ of $\mathcal H$, and the square formula still retains its one resonant deletion and short logarithm. Neither nonrationality nor (2) says that these coefficients are nonzero modulo infinitely many inert primes. Conversely, the vanishing of that one coefficient has not been shown to give a rank loss for a whole matrix in (2). These are the precise additional steps needed to turn the new fixed-kernel formulation into a determinant argument. In particular the mere fact that the kernel is fixed does not identify its coefficient with the Frobenius trace of a fixed finite-rank linear differential equation.


## 补证：The actual first two-input iterated period and its tame trace

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-first-two-input-iterated-period-and-the-tame-trace-of-the-original-unary-theta-section.md)。以下保留全部证明正文。

# The first two-input iterated period and the tame trace of the original unary theta section

Let $S(z)=\sigma(z)^{90}P_{225}(x(z)^3)$ be the spherical degree-90 section on $E_1:y^2=x^3+1$, in its fixed Néron variable. Write $s_i=[z^i]S$, $u_i=i!s_i$. The order at the origin is six, $s_6=35$, and $s_i=0$ unless $6\mid i$. Use the joint Hermite series $Y(Z)=A(t)F_2(t)=\sum y_iZ^i$. With $C_*=35^2\,6!(-540)^{-6}$ its exact normalization is
$$
 y_i=C_*^{-1}(-540)^{-i}\frac{u_i^2}{i!}.
 \tag{1}
$$
Here $F_2$ includes the six oriented Eisenstein terms, each with the full orbit of 648 conductor-90 points, and the degree-three isogeny transporting the original ternary mark. Formula (1) follows from [the joint Hermite identity](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) and its [six-term calibration](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). It fixes $y_6=1$.

Take a sufficiently large good inert prime $p$, put $r=p+1$ and reduce in the specified unramified ring. The coefficients $s_i,y_i$ for $0\le i<p$ are integral by integrality of the original Hurwitz derivatives and (1). The coefficient $s_r=N_p(1)$ is integral by [the positive-integer interpolation of the marked angle](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). In particular $y_r=C_*^{-1}(-540)^{-r}r!s_r^2$ is always divisible by $p$.

## Two fixed differentials and their iterated primitives

Set $v=-4t^3/27$, $W=(1-v)^{-1}$, $K=tB(t)$, and $Z=K/A$, with $A$ and $B$ the normalized period solutions in the cited joint identity. The Wronskian gives $dZ=W\,dt/A^2$. Use the two letters
$$
 \alpha=\frac{dZ}{Z^2}=\frac{W\,dt}{K^2},
 \qquad
 \beta=Y\frac{dZ}{Z}=\frac{F_2W\,dt}{K}.
 \tag{2}
$$
Thus both differentials in $t$ use only $K$ among the two period solutions. Write $I_{\ell w}=\int\ell\,I_w$ with $I_\varnothing=1$. Integration in $Z$ takes the Laurent primitive with zero constant whenever there is no residue. For words of length at most six this convention needs no logarithms. A suffix consisting of $a$ copies of $\alpha$ has primitive $(-1)^a Z^{-a}/a!$. A suffix containing at least one $\beta$ has positive order, since its lowest exponent is at least six times the number of $\beta$ letters minus the number of $\alpha$ letters. The shuffle identity holds through this length: a product of primitives has no missing constant, by the same bound, and the pure polar case is explicit.

For $j\le5$ the exact one-input formulas are
$$
 I_{\alpha^j\beta}(Z)=\sum_{6\mid i,\ i>0}
 \frac{y_iZ^{i-j}}{i(i-1)\cdots(i-j)},\qquad
 P(Z)=I_\beta(Z)=\sum_{6\mid i,\ i>0}\frac{y_i}{i}Z^i .
 \tag{3}
$$
At degree $p$, a word of length at most six can contribute only when it contains precisely one $\alpha$. All exponents are congruent modulo six to minus the number of such letters, and $p\equiv5\bmod 6$. For a word with one $\alpha$ and $a+b$ letters $\beta$ put
$$
 L_{a,b}=p[Z^p]I_{\beta^a\alpha\beta^b}\pmod p,\qquad 1\le a+b\le5.
$$
These residues are integral before reduction, and
$$
 L_{a,b}=(-1)^a\binom{a+b}{a}L_{0,a+b},\qquad
 L_{0,h}=\frac{1}{h!}[Z^r]P(Z)^h\pmod p .
 \tag{4}
$$
The second identity follows by integrating $\alpha P^h/h!$. Apply shuffle to $I_\beta I_{\beta^{a-1}\alpha\beta^b}$. Its right side is $aI_{\beta^a\alpha\beta^b}+(b+1)I_{\beta^{a-1}\alpha\beta^{b+1}}$. Multiplying the coefficient of its left side at degree $p$ by $p$ gives zero modulo $p$. Indeed a factor containing both letters has integral coefficients at all positive degrees below $p$. The suffix before the unique $\alpha$ is $P^j/j!$, integral up to degree $p+1$, since $y_p=0$ and $p+1$ is a unit. All subsequent integrations contributing to a degree below $p$ have positive denominator below $p$, except for the single polar primitive $-1/Z$ when $\alpha$ ends the word. Its product with $P$ also has integral coefficient at degree $p$. The resulting recurrence proves (4). In particular $L_{0,1}=y_r/r\equiv0$ at every such prime, and its next digit before reduction reads $s_r^2$ up to a unit.

## Reduction of the first new word

For $h=2$ formula (4) yields
$$
 2p[Z^p]I_{\alpha\beta\beta}
 \equiv C_*^{-2}(-540)^{-r}
     \sum_{\substack{0<i<r\\6\mid i}}(s_i s_{r-i})^2\pmod p.
 \tag{5}
$$
Let $j=r-i$ with $i,j>0$ divisible by six. Both lie between $6$ and $p-5$. Wilson's theorem gives
$$
 (p-1)!\equiv j!(-1)^{i-2}(i-2)!\equiv-1,\qquad
 i!j!\equiv-i(i-1)\equiv ij\pmod p .
$$
Consequently $y_i y_j/(ij)$ reduces to the corresponding summand in (5). In characteristic zero define the fixed series $D(X)=\sum s_i^2 X^i$. The sum on the right is the reduction of $[X^r]D(X)^2$.

Set $B_p(T)=[z^r]S(z)S(Tz)$ and let $\mathscr T=\mu_{p+1}\subset\mathbf F_{p^2}^{\times}$. All coefficients of $B_p$ are rational and $p$-integral. Orthogonality gives
$$
 [X^r]D(X)^2
  =\frac1r\sum_{\xi^r=1}B_p(\xi)B_p(\xi^{-1})
  \equiv \frac1r\sum_{\tau\in\mathscr T}
      N_{\mathbf F_{p^2}/\mathbf F_p}\!\big(B_p(\tau)\big)\pmod p .
 \tag{6}
$$
The first equality uses complex roots of unity. There are no distinct exponents congruent modulo $r$ in this polynomial: its support is contained in $[6,r-6]$. The finite-field equality uses $\tau^p=\tau^{-1}$. The norm is taken at each element and then summed, so cancellation is possible.

The trivial Fourier coefficient of $B_p$ is zero identically, before any Selmer hypothesis. For $\eta_i(\tau)=\tau^i$, the diagonal projector in (6) pairs the $\eta_i$ component with its inverse in the other factor. Every potential contribution has $i=6,12,\ldots,r-6$, hence $\eta_i\ne1$. Projecting onto the trivial character in each factor separately annihilates this same tensor. Both projectors are integral at $p$ since $r$ is a unit.

In the [complete first Hamilton shell](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md), equations (6), (10) and (12) average the first argument over the tame circle before reading its divided Hermite coefficient against the second-slot section. Its balanced conductor-seven variations recover the original order-$r$ coefficient with the calibrated reference section. Tensoring two copies of this projected identity supplies the separate trivial projectors. Applying any linear map after those projectors still loses the nontrivial component pairs in (6). A deduction of (5)'s vanishing from the original bad-prime hypothesis would require information about these components or their sum. Formulas (4)–(6) identify this additional period for the original marked input. The infinitude of primes with finite usual primary group remains open.


## 补证：Linear row bounds for the actual nonzero Hankel minors

完整补证原稿见 [来源笔记](../notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md)。以下保留全部证明正文。

# Linear row bounds for nonzero Hankel minors of the actual inert kernels

Retain the fixed functions of [the monodromy proof](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md):
\[
 v=-4t^3/27,\quad A={}_2F_1(1/12,7/12;2/3;v),\quad
 K=t\,{}_2F_1(5/12,11/12;4/3;v),\quad W=(1-v)^{-1},
\]
\[
 {\cal H}=fW\sqrt A/B^2,\qquad {\cal J}=f_2WA^2/B^3,\qquad B=K/t.
\]
The algebraic factors are the original marked factors, not new inputs. The cited proof establishes that every nonzero algebraic multiple of \(\sqrt A/K^2\), and every nonzero algebraic multiple of \(A^2/K^3\), has infinite-dimensional monodromy span after any finite algebraic cover. We use this stronger form, proved there by distinct poles of the continued branches.

**Result.** For either of these two actual coefficient sequences \((a_n)\), there are constants \(C_1,C_0>0\), depending only on its fixed marked kernel, such that for every \(r\ge1\) the matrix
\[
       (a_{i+j})_{0\le i<\lceil C_1r+C_0\rceil,\ 0\le j<r}
                                                               \tag{1}
\]
has rank \(r\) over \(\mathbf Q\). Hence an actual nonzero \(r\) by \(r\) minor can be chosen with all its row indices bounded linearly in \(r\). The constants below are explicit in an algebraic equation for the fixed old factor; no prime-dependent input enters them.

This supplies the row bound left open in the monodromy proof. It supplies neither a bad-prime rank identity for (1) nor the arithmetic denominator estimate required to conclude infinitude.

## A multiplicity bound at an ordinary point

Let \(\mathbf g\) be any analytic solution near zero of
\[
                         \mathbf g'=C(t)\mathbf g
\]
in dimension \(m\), where \(C(t)\) has rational-function coefficients regular at zero. Choose a polynomial \(q\) with \(q(0)\ne0\), such that \(qC\) is polynomial, and an integer
\[
             c\ge\max(0,\deg q-1,\deg(qC)).
\]
Here the last degree is the maximum of its entry degrees. If the polynomial row \(\mathbf P\) has entries of degree at most \(N\), and \(L=\mathbf P\mathbf g\) is not zero, then
\[
                \operatorname{ord}_0 L
                   \le mN+\frac{c\,m(m-1)}2+m-1.                    \tag{2}
\]
No linear independence hypothesis on the components of \(\mathbf g\) is needed.

Put \(\nabla\mathbf P=\mathbf P'+\mathbf PC\). Let \(\ell\) be the dimension over \(\mathbf C(t)\) of the row span generated by all \(\nabla^j\mathbf P\). Its first \(\ell\) rows are independent. Indeed, the first dependence expresses the next row in the span of its predecessors, and differentiating with \(\nabla\) keeps that span stable. Thus all subsequent rows belong to it. In particular \(1\le\ell\le m\).

The polynomial rows
\[
                       R_j=q^j\nabla^j\mathbf P,\quad 0\le j<\ell
\]
have degrees at most \(N+jc\). This follows by induction from
\[
 R_{j+1}=qR_j'-j q'R_j+R_j(qC).
\]
Consequently some nonzero \(\ell\)-row minor has order at zero at most
\[
                   \ell N+\frac{c\,\ell(\ell-1)}2.                  \tag{3}
\]
Multiplication by these powers of \(q\), which is a local unit, does not change the minimum order of the nonzero minors.

For completeness we relate this minimum to the order of the particular scalar solution \(L\). Let \(Y\) be an analytic fundamental matrix with \(Y(0)\) invertible and write \(\mathbf g=Yb\), for a constant vector \(b\). Form the \(\ell\) by \(m\) matrix with rows \((\nabla^j\mathbf P)Y\). Differentiation of these rows stays in their rational-function span. Its row space in the constant coordinates therefore is a fixed \(\ell\)-dimensional space: the derivatives of its Grassmann coordinates are scalar multiples with the same scalar, so every ratio of nonzero Grassmann coordinates is constant. This assertion can first be made on a punctured disk avoiding zeros of a chosen minor.

Since \(L\ne0\), the functional given by \(b\) on that constant row space is nonzero. Complete \(b\) by constant columns to obtain an \(\ell\) by \(\ell\) nonzero determinant. Its first column is \(L,L',\ldots,L^{(\ell-1)}\). If \(k=\operatorname{ord}_0L\ge\ell-1\), this determinant has order at least \(k-\ell+1\). All the nonzero row minors of the flattened matrix are nonzero constant multiples of this determinant. Their minimum order is therefore at least \(k-\ell+1\). On the other hand multiplication on the right by the analytic invertible \(Y\) preserves that minimum order: apply \(Y\) and \(Y^{-1}\) to the exterior powers. Combining with (3) gives
\[
                k\le\ell N+\frac{c\,\ell(\ell-1)}2+\ell-1.
\]
If \(k<\ell-1\), the same inequality already holds. Increasing \(\ell\) to \(m\) proves (2).

## The fixed ordinary systems used here

Both \(A\) and \(K\) satisfy
\[
                 ((4t^3+27)y')'+\frac74t y=0.                       \tag{4}
\]
The four-component vector \(A,A',K,K'\) is consequently a solution of a rational first-order system ordinary at zero. Take \(q=4(4t^3+27)\). Then the entries of \(qC\) have degree at most three. The same is true of the induced system on all monomials of total degree at most \(D\) in these four components. Its dimension can be taken to be
\[
                         m_D=\binom{D+4}{4},                       \tag{5}
\]
including the constant monomial, and \(c=3\) works. Algebraic relations or repeated components in that vector do not matter, by (2).

We next remove the old algebraic factor by an actual field norm. This step is why a finite ordinary system can bound rational contact with these kernels even though the kernels themselves are not D-finite.

### The half-weight kernel

Set
\[
                         F=t^4 f(v)^2W(v)^2 .
\]
It is a fixed nonzero algebraic function over \(\mathbf Q(t)\), of some degree \(d\). For polynomials \(P,Q\) of degrees at most \(N\), not both zero, let
\[
                         L=P-Q{\cal H}.
\]
It is nonzero by the monodromy result. In the algebraic field generated by \(F\) form
\[
       {\cal N}=\prod_{\lambda=1}^{d}
           \big(P^2K^4-Q^2F_\lambda A\big),                         \tag{6}
\]
where the product uses the conjugates of \(F\). The expression is a polynomial of total degree at most \(4d\) in \(A,K\), with rational functions of \(t\) as its coefficients. After multiplying by one fixed polynomial that clears the coefficients of the minimal polynomial of \(F\), the degrees of these coefficient polynomials are at most
\[
                              2dN+b_2.                            \tag{7}
\]
The nonnegative constant \(b_2\) is fixed independently of \(P,Q,N\).

No factor in (6) is identically zero. For \(Q=0\) this is immediate. Otherwise such an identity would make a nonzero algebraic multiple of \(\sqrt A/K^2\) rational, contradicting the cited branch argument. The choice \(P=0\) also gives no zero factor. Thus the norm is a nonzero analytic expression after the fixed clearing polynomial has been applied.

For the original branch of \(F\), the corresponding factor is
\[
                   K^4(P-Q{\cal H})(P+Q{\cal H}).
\]
It has order at least \(\operatorname{ord}_0L+4\). Every other factor has a pole order bounded by the pole order of its fixed conjugate \(F_\lambda\); the polynomials \(P,Q\) add no poles. After a finite local cover this is an ordinary valuation calculation with Puiseux series. Therefore there is a fixed nonnegative integer \(b_1\) such that the cleared norm satisfies
\[
                 \operatorname{ord}_0(\hbox{cleared }{\cal N})
                           \ge \operatorname{ord}_0 L-b_1.          \tag{8}
\]
The clearing polynomial can only increase this order. Its coefficients are polynomial and \(A,K\) are analytic, so the cleared expression is analytic at zero.

Apply (2), (5), (7) and (8) with \(D=4d\), \(m=m_{4d}\). We obtain
\[
 \operatorname{ord}_0(P-Q{\cal H})\le a_{\cal H}N+b_{\cal H},\quad
 a_{\cal H}=2dm,\quad
 b_{\cal H}=mb_2+\frac{3m(m-1)}2+m-1+b_1.                            \tag{9}
\]
The bound is deliberately conservative, but it is uniform and linear.

### The integer-weight kernel

For \({\cal J}\), put \(F=t^3 f_2(v)W(v)\), let its algebraic degree be \(d\), and replace (6) by
\[
                          \prod_{\lambda=1}^{d}
                           (PK^3-QF_\lambda A^2).                 \tag{10}
\]
This is a polynomial of degree at most \(3d\) in \(A,K\); its cleared coefficient degrees are at most \(dN+b_2\). The chosen factor is \(K^3(P-Q{\cal J})\), and the other pole orders are fixed. Nonidentity follows from the monodromy of \(A^2/K^3\) after fixing the algebraic factors. With \(m=m_{3d}\) one obtains
\[
 \operatorname{ord}_0(P-Q{\cal J})\le a_{\cal J}N+b_{\cal J},\quad
 a_{\cal J}=dm,\quad
 b_{\cal J}=mb_2+\frac{3m(m-1)}2+m-1+b_1.                            \tag{11}
\]
The constants in (9) and (11) refer to the \(t\)-coordinate.

## Passage to the actual coefficient matrices

Let \({\cal F}(v)=\sum_{n\ge0}a_nv^n\) be either kernel, with contact constants \(a,b\) as above. If the first \(L\) rows of its first \(r\) Hankel columns were dependent, there would be scalars \(c_j\), not all zero, with
\[
                \sum_{j=0}^{r-1}c_ja_{i+j}=0
                         \quad(0\le i<L).
\]
Set \(Q(v)=\sum_{j=0}^{r-1}c_jv^{r-1-j}\), and take \(P(v)\) to be the terms of \(Q(v){\cal F}(v)\) of degrees below \(r-1\). Then
\[
          \deg Q\le r-1,\quad \deg P\le r-2,\quad
          \operatorname{ord}_v(Q{\cal F}-P)\ge L+r-1.              \tag{12}
\]
For \(r=1\), the truncation \(P\) is zero. Substituting \(v=-4t^3/27\) multiplies the order by three and makes both polynomial degrees at most \(3(r-1)\). Thus (9) or (11) and (12) imply
\[
                         L\le(a-1)(r-1)+b/3 .
\]
In particular one can take
\[
                       L_r=\lceil ar+b/3+1\rceil                 \tag{13}
\]
in (1). All coefficients are rational, so rank over \(\mathbf C\) and rank over \(\mathbf Q\) agree. This proves the assertion.

For any fixed disk on which the kernel is analytic, the Cauchy determinant bound of the preceding note now applies to a nonzero minor with \(i_\alpha<L_r\). In particular the sum of selected row indices is \(O(r^2)\), with constants fixed before the study prime. The arithmetic question is still whether the original bad-prime condition forces a sufficiently large rank loss of this same rational matrix, and at what denominator cost. A single coefficient at \((p-2)/3\) vanishing modulo \(p\) has not been promoted to that matrix identity.


## 补证：A radius-four chart preserving the actual inert coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md)。以下保留全部证明正文。

# Slit continuation of the marked theta kernels and a radius-four transform preserving the inert test

Take the two original marked germs
$$
 \mathcal H(v)=f(v)W\sqrt{A(v)}/B(v)^2,\qquad
 \mathcal J(v)=f_2(v)W A(v)^2/B(v)^3,\qquad W=(1-v)^{-1},
$$
where $v=-4t^3/27$ and
$$
 A={}_2F_1(1/12,7/12;2/3;v),\qquad B={}_2F_1(5/12,11/12;4/3;v).
$$
Use the actual degree-90 unary section of the curve with coefficient 225 and its six-term joint Hermite section. The two algebraic factors $f,f_2$ are on the branches with $f(0)=f_2(0)=1$. Define
$$
 q(w)=\frac{w}{(1+w/4)^2},\qquad
 \mathcal K(w)=(1-w/4)(1+w/4)^{-7/3}\mathcal H(q(w)).               \tag{1}
$$
The three germs $\mathcal H(q(w)),\mathcal J(q(w)),\mathcal K(w)$ are single-valued and holomorphic throughout $|w|<4$. At every sufficiently large inert prime $p$, the index $n=(p-2)/3$ satisfies
$$
 [w^n]\mathcal K(w)\equiv [v^n]\mathcal H(v)\pmod p.                \tag{2}
$$
Thus the unit test for $N_p(0)$ in [the original fixed-coefficient formula (2)](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md) uses the same index and scalar after (1).

## Continuation of the prescribed old sections

Write $D=\mathbf C\setminus[1,\infty)$. In Euler's integral for the Gauss function both triples $(a,b;c)$ above satisfy $c>b>0$ and $0<a<1/2$. The positive beta-density on $0<x<1$ is multiplied by $(1-vx)^{-a}$, taking the branch at zero. Its argument has absolute value less than $\pi a<\pi/2$ on $D$. Its real part is positive, so neither integral vanishes. Both are holomorphic throughout $D$ by compact uniform convergence. All the indicated powers have a holomorphic branch there normalized at zero.

The inverse image $D_t$ of $D$ under $t\mapsto-4t^3/27$ is the plane with three outward radial slits. It is star-shaped with respect to zero. The family $Y^2=X^3+tX+1$ is smooth there and the original ordered symplectic cycles extend throughout $D_t$. Their holomorphic period ratio has positive imaginary part everywhere. Put $Z=tB/A$, and let $u$ be the Cayley coordinate of this ratio centered at $\tau_0=(-1+\sqrt{-3})/2$. Then $\tau(u)=(\tau_0-\bar\tau_0u)/(1-u)$ lies in the upper half-plane and $|u|<1$. The period identities of the [single-angle formula (1)–(2)](../notes/2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md) and the [joint-angle formula (3a)](../notes/2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) give $u=c_1 Z$ with their fixed scalar $c_1$. The equality extends from the original marking to $D_t$ by the identity theorem.

In the first formula $\sqrt A\,t^3 f(v)$ is a fixed scalar times $(1-u)^{-1/2}T(\tau(u))$, where $T$ is the sum of the 90 residue-class theta series with the original coefficients. The series converges normally on compact subsets of the upper half-plane. Nonvanishing of $A$ and $1-u$ now gives the specified holomorphic continuation of $t^3 f(v)$. In the second formula $A t^6 f_2(v)$ is a fixed scalar times the full Mehler sum. It has the factor $(1-u^2)^{-1/2}$ and the double lattice sum with quadratic exponents involving $\tau(u)$ and $\tau(-u)$. Both parameters are in the upper half-plane for every $t\in D_t$, giving Gaussian bounds on compact sets. The parity restriction on the two indices and both old theta coefficients are retained. This proves slit holomorphy of $t^6 f_2(v)$ upstairs even at smooth fibers where an auxiliary short-model rescaling in the six-term isogeny description could be singular.

Each function is invariant under $t\mapsto e^{2\pi i/3}t$ by its Taylor expansion at zero and the identity theorem on $D_t$. Dividing by $t^3$ and $t^6$, respectively, yields invariant holomorphic functions with removable singularity at zero. They descend to $D$, including the branch point of the cubic coordinate. Together with the period integrals this gives the claimed slit continuation of the two original kernels.

## The same native coefficient in the conformal chart

For $|w|<4$ the function $q$ is the conformal map onto $D$ with $q(0)=0$, $q'(0)=1$. Indeed with $z=w/4$ one has $1-q=((1-z)/(1+z))^2$, the square of a right-half-plane coordinate. This proves the holomorphy assertion for all three transformed germs. Changing $v=q(w)$ in the coefficient residue gives, for any $n\ge0$,
$$
 [v^n]\mathcal H(v)=[w^n]\mathcal H(q(w))(1-w/4)(1+w/4)^{2n-1}.
                                                                    \tag{3}
$$
For the indicated index the last exponent equals $2p/3-7/3$. The additional factor $((1+w/4)^{2/3})^p$ is congruent to one modulo $(p,w^p)$ in the integral series ring. All coefficients of $\mathcal H$ through $n$ are $p$-integral, by the period windows and good reduction of the old level in the original fixed-coefficient proof. The same is true after composition with $q$, and $n<p$. Removing this factor proves (2). The formula for the oriented square continues to use its specified deletion of a resonant coefficient and logarithmic correction.

## Nonzero minors and their complex sizes

Let $a_j$ be the coefficients of any of the three transformed series. For $0<R<4$ there is a finite $M_R$ such that $|a_j|\le M_R R^{-j}$. For increasing nonnegative row indices $i_1,\ldots,i_m$, Hadamard's inequality gives
$$
 \left|\det(a_{i_k+j})_{1\le k\le m,\,0\le j<m}\right|
 \le m^{m/2} M_R^m R^{-\sum i_k-m(m-1)/2}.                         \tag{4}
$$
There are nonzero such minors among the first $O(m)$ rows and the first $m$ columns. To check the [linear multiplicity argument](../notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md) after this change, first note that composition with a finite rational map preserves transcendence over the algebraic functions, by its local algebraic inverse. The nonzero algebraic multiplier in (1) also preserves it, using the [infinite-monodromy proof](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md). Work in the original $t$ coordinate at the ordinary point of the period differential equation. Adjoin $w$ with $q(w)=-4t^3/27$, and the fixed cube root in (1). A Padé difference of degree at most $m$ in the $w$ coordinate, after clearing the fixed period denominators and removing any period half-power by squaring, is polynomial of bounded degree in the two periods. Taking the norm over these algebraic extensions and the old level raises the polynomial coefficient degrees in $t$ only to $O(m)$. The pole order at zero of each conjugate of $w$ is bounded independently of $m$, so its degree-$m$ evaluations can cost only $O(m)$ in the order estimate. Each old conjugate multiplies the same period ratio by an algebraic function, and changes of the branch of $w$ or its radical give algebraic coefficients. Thus transcendence excludes any identically vanishing factor for a nontrivial Padé difference. The number of period monomials is bounded independently of $m$. The cited ordinary-connection lemma on fixed symmetric powers bounds the order by $O(m)$ in $t$, hence also in $w$, since $w$ has order three in $t$ on the initial branch. Applying the linear multiplicity argument to the first $m$ columns gives the stated row range.

Taking $R$ arbitrarily close to four in (4) gives exponential decay with leading constant $\log 4$ against the sum of the row and column indices. Equation (2) transfers the individual bad-prime vanishing to this chart. A determinant argument for infinitude would additionally require an arithmetic denominator estimate and a bad-prime rank estimate for the matrix.


## 补证：Fixed row excess and an unchanged Hankel determinant bound

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md)。以下保留全部证明正文。

# The real jump and a fixed row excess for the original inert kernels, with an unscaled Hankel bound

Write $F(v)=\sum_{n\ge0}a_nv^n$ for either of the two original kernels $\mathcal H,\mathcal J$ in [the slit continuation](../notes/2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md). That proof retains the degree-90 theta coefficients and all six marked Eisenstein terms, respectively. Both germs have real rational Taylor coefficients. We show that there is a fixed integer $d=d_F$ such that for **every** $m\ge1$ the first $m$ columns of the original Hankel matrix have full rank among the rows numbered $0,\ldots,m+d-1$. Any $m$-row minor there, evaluated in the original rational coefficient lattice, satisfies for fixed $1<R<4$
$$
 \log|\det(a_{i_k+j})_{1\le k\le m,\ 0\le j<m}|
       \le -m(m-1)\log R+O_{F,R,d}(m\log(m+1)).
 \tag{1}
$$
Here zero minors satisfy the upper bound as well. In particular a nonzero minor with this inequality exists at every matrix size. The earlier [linear bound](../notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md) uses an ordinary differential connection. For these two real germs the boundary values give the fixed excess $d$ and the archimedean estimate on the **same rational minors**.

## Periods on both sides of the slit

On the smooth family $E_t:Y^2=X^3+tX+1$ put $v=-4t^3/27$, $K=tB$, with $A,B$ the two hypergeometric series of the slit proof. On any continued marking, the periods for initial cycles $v_0\in\Lambda_1$ are
$$
 v_0 A(t)-\bar v_0 K(t)/(6A_{\Lambda_1}),
$$
as in [the six marked Eisenstein terms](../notes/2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). Continuation transports a positively oriented symplectic basis. Thus the real-linear map in this display has strictly positive determinant, proportional to the area of the actual period lattice. In particular $|A|^2-|K/(6A_{\Lambda_1})|^2>0$. If $K=0$, the two periods are simultaneously a complex multiple of the initial equianharmonic ones. This gives $j(E_t)=0$, hence $t=0$ on the smooth finite family. Thus on every sheet over $v\notin\{0,1,\infty\}$ both $A$ and $B$ are nonzero. The old theta factors extend holomorphically along every such path, by their formulas in the periods and the normally convergent unary and joint theta sums. In particular the two boundary values $F_\pm(t)$ on the open real cut $1<t<\infty$ are real analytic as functions of $t$, with $F_-=\overline{F_+}$.

Both ends have moderate growth in a slit annulus, including the two boundary banks. At $1$, the zero-balanced Gauss equations give period solutions of the form $g+h\log u$ with $g,h$ holomorphic in $u=1-v$. At infinity, the two exponents differ by $1/2$ for both periods, so there are convergent Puiseux expansions after a fixed root substitution. These are the Frobenius expansions of the two regular-singular hypergeometric equations. The two old factors are algebraic, so likewise have convergent Puiseux expansions at both ends. Nonzero factors in a denominator have a leading power times a leading logarithmic power, bounding the inverse by a fixed power of the inverse distance. These bounds are uniform on each of the bounded argument intervals of the slit and suffice also after taking the specified square root of $A$.

More precisely the real jump $\operatorname{Im}F_+(t)$ has finitely many zeros in $1<t<\infty$ unless it vanishes identically. Locally on a bank at an endpoint take a positive small real root parameter $s$, absorbing the Puiseux denominators of all algebraic factors. After clearing denominators, the difference of the two bank values for $\mathcal J$ is a finite polynomial in $\log s$ with convergent meromorphic coefficients in $s$. Such a nonzero expression has a fixed nonzero leading term: take the smallest power of $s$ and then the largest power of $\log s$ at that order. Thus it has no zeros sufficiently close to zero. For $\mathcal H$, write the same difference after clearing denominators as $b_+\sqrt{A_+}-b_-\sqrt{A_-}$. The difference $b_+^2 A_+-b_-^2 A_-$ has the preceding finite log-polynomial description. If it is identically zero, the two nonzero terms have constant ratio $+1$ or $-1$ on a sufficiently short real interval. The factors $b_\pm$ have the same finite leading-term property, and the square-root branches are continuous there. Thus on this interval the jump either vanishes identically or has no zeros. Isolated zeros on a compact subinterval are finite by real analyticity.

The jump cannot vanish identically. Otherwise the upper and lower continuations coincide along the cut and give a single-valued holomorphic function off $1$ in the finite plane. Moderate growth at $1$ and infinity gives meromorphic continuation to the sphere, hence rationality. This contradicts the [infinite-monodromy proof](../notes/2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md) for the actual marked function. In particular there is a real open subinterval where the jump has a nonzero fixed sign.

## A signed moment formula for the original coefficients

Let $\Lambda(x^n)=a_n$ and extend linearly to real polynomials. Define $\rho(x)=\operatorname{Im}F_+(1/x)/\pi$ for $0<x<1$. Choose fixed nonnegative integers $a,b$ large enough for the endpoint growth just proved, and put $g_0(x)=x^a(1-x)^b$. Then for every polynomial $Q$
$$
 \Lambda(g_0 Q)=\int_0^1 g_0(x)Q(x)\rho(x)\,\frac{dx}{x}.           \tag{2}
$$
Indeed the coefficient functional is the contour integral of $F(v)g_0(1/v)Q(1/v)\,dv/v$ around zero, divided by $2\pi i$. Deform to the two banks: the factor at $1/v=1$ kills the small-circle boundary at the finite endpoint, and its zero at $1/v=0$ kills the large-circle boundary. The powers $a,b$ are independent of $Q$, which is bounded at these endpoint arguments. The bank difference gives (2), including its sign. Thus endpoint poles or nonintegrable bank singularities of the unmodified germ introduce no unaccounted terms.

Choose a real polynomial $g_1$ whose simple roots in $(0,1)$ are precisely the sign-changing zeros of $\rho$, and choose its sign so that $g_1\rho\ge0$. Set $g=g_0g_1$, $d=\deg g$. For every nonzero real polynomial $P$ we have $\Lambda(gP^2)>0$: the integrand is nonnegative and strictly positive on some open interval. The use of this real polynomial only proves rank; the selected minors themselves still have their original rational entries. A dependence of the first $m$ columns on the first $m+d$ rows would give a nonzero polynomial $P$ of degree $<m$ orthogonal under $\Lambda(PQ)$ to every $Q$ of degree $<m+d$. Taking $Q=gP$ contradicts the strict inequality. This proves the fixed row excess.

## The same minors with no coordinate denominator

The two-variable kernel of the original Hankel matrix is
$$
 K_F(x,y)=\frac{xF(x)-yF(y)}{x-y}.
$$
Write $q(w)=w/(1+w/4)^2$. This is single-valued and injective on $|w|<4$ with image the original slit. The composed kernel $K_F(q(u),q(v))$ is holomorphic on the entire bidisk of radius four: the only possible coincidence of the two arguments is $u=v$, where the divided difference is regular. Its coefficient tensor is $L H L^{\mathsf t}$ with $H=(a_{i+j})$ and $L_{ij}=[u^i]q(u)^j$. This lower triangular matrix has diagonal one. In particular its first square determinants equal those of $H$ exactly.

For nonprincipal row sets as above let $C=LHL^{\mathsf t}$ and take the first $m$ columns. The column change has determinant one. On the row side invert $L$ and apply Cauchy–Binet within the first $m+d$ rows. Write $q^{-1}(u)=uV(u)$ with $V$ analytic and $V(0)=1$. For $j\le i<m+d$, Cauchy's inequality on a circle of radius $1/(c(m+d))$, with $c$ fixed sufficiently large, gives
$$
 |(L^{-1})_{ij}|=|[u^{i-j}]V(u)^j|\le C_0(c(m+d))^{i-j}
$$
for a fixed $C_0$. In any nonzero Leibniz term of an $m$-row minor of this row change the sum of nonnegative index differences is at most $dm$, the difference between the largest and smallest possible sums of $m$ distinct indices in the rectangle. Thus each minor costs $\exp(O_d(m\log(m+1)))$ and there are only $\binom{m+d}{d}$ intermediate row sets. Finally Cauchy's estimate on the bidisk of radius $R<4$ and Hadamard's inequality give $|\det C_{I,J}|\le m^{m/2}M_R^m R^{-m(m-1)}$ for the first $m$ columns and any $m$ increasing rows, where $M_R$ is finite. Combining these estimates proves (1). No $2$-adic denominator from $q$ has been assigned to the original rational matrix. While the true nonzero minors now have a fixed excess of rows and a common archimedean saving, the bad-prime rank bound for these same entries is still an independent arithmetic question.


## Dividing the native sequence by the two linear factors

The conclusions about rank and the unscaled estimate (1) also hold for the rational coefficient sequence $b_n=a_n/(3n+2)^2$ of either original kernel. Let $F_0=F$ and $(3v\partial_v+2)F_j=F_{j-1}$ for $j=1,2$, taking the solution holomorphic at zero. On the slit these solutions may equivalently be defined by
$$
 F_j(v)=\int_0^1 t\,F_{j-1}(t^3v)\,dt .
$$
Compact uniform convergence gives the single-valued holomorphic solutions and the exact coefficient divisors. At any point of the open cut each bank extends holomorphically through its own neighborhood by the regular ordinary differential equation. Taking an antiderivative at $1$ or infinity preserves moderate sectorial growth, including the possible additional logarithm. On $u>1$ the real jumps $J_j(u)=\operatorname{Im}F_{j,+}(u)$ satisfy
$$
 \frac{d}{du}\big(u^{2/3}J_j(u)\big)
              =\tfrac13 u^{-1/3}J_{j-1}(u).
$$
Since $J_0$ has finitely many zeros, Rolle's theorem gives the same conclusion successively for $J_1,J_2$. Neither divided germ is rational: applying its Euler differential operator back to a rational function would make $F$ rational. Their jumps are nonzero as well. The signed moment argument now applies with fixed endpoint powers and sign polynomial appropriate to each divided germ, and the very same bidisk composition proves (1) for their rational minors.

For example, take the original $\mathcal H$ and an inert $p$, with $n_0=(p-2)/3$ and $h=n_0+1$. In $0\le n<2h-1$, the coefficients $a_n$ have at most one $p$ in their denominators. Indeed $A$ has only the denominator resonance starting at $h$ in this window, its coefficients have valuation at least $-1$, and $B$ is integral with unit constant in this window. In taking $\sqrt A$, a product with two factors of negative valuation would have degree at least $2h$, and binomial coefficients of exponent $1/2$ are $p$-integral. The other fixed factors are integral outside finitely many primes. The same argument gives integrality of $a_n$ for $n<h$. Within that range of matrix entries $p^2 b_n\bmod p$ is supported at $n=n_0$, where it equals $a_{n_0}\bmod p$. There is no second multiple of $p$ among the values $3n+2$ in this window. If $0\le i,j<m$ and $2m-2<2h-1$, the rank of the matrix $(p^2b_{i+j})\bmod p$ is therefore either zero, or exactly the number of pairs $(i,j)$ with $i+j=n_0$, according as this native coefficient vanishes or is a unit. The same statement with its actual pair count holds in any allowed rectangle. The original bad-prime hypothesis forces the zero case by the native coefficient test. This comparison saves an entire anti-diagonal of leading denominator terms of the divided matrix relative to its own unconditional bound. It gives no automatic improvement relative to the undivided matrix: the archimedean bound has the same leading constant, and at $n_0$ the divided coefficient may still have a simple denominator even when $a_{n_0}$ is divisible by $p$.


## 补证：Finite algebraic Landen charts and the exact dyadic comparison

完整补证原稿见 [来源笔记](../notes/2026-12-09-algebraic-landen-charts-for-the-marked-inert-test-and-the-dyadic-cost-of-the-radius-eight-chart.md)。以下保留全部证明正文。

# Algebraic Landen charts for the marked inert test and the dyadic cost of the radius-eight chart

Let $F=\mathcal H$ be the marked unary coefficient kernel of the degree-90 section for $E_{225}$. Write $a_i=[v^i]F$. For all sufficiently large inert primes, the original unit test reads $a_{(p-2)/3}\bmod p$. This paper gives algebraic coefficient charts of every fixed radius strictly below sixteen, retaining that index and its arithmetic normalization. We also compute the dyadic cost of the radius-eight substitution, and an archimedean estimate for the actual matrix in the preceding radius-four coefficient chart.

Set $L_0(Q)=16Q$. Successively choose the square root with leading term $4Q$ and put
$$
 S_j(Q)^2=L_j(Q^2),\qquad L_{j+1}(Q)=\frac{4S_j(Q)}{(1+S_j(Q))^2},
 \qquad v_j(w)=L_j(w/16).
$$
Then $v_j(0)=0$, $v'_j(0)=1$. On the disk of radius $R_j=16^{1-2^{-j}}$, the only zero of $v_j$ is the simple zero at the origin, and it avoids $1,\infty$. Indeed $L_0$ has these properties on $|Q|<1/16$. If $L_j$ has them on $|Q|<r$, then $L_j(Q^2)/(16Q^2)$ is a nonvanishing holomorphic unit on $|Q|<\sqrt r$. Its normalized square root exists on this disk, and $S_j$ avoids $1,-1$ there. The identity $1-L_{j+1}=((1-S_j)/(1+S_j))^2$ proves the induction. All changes of variable are fixed algebraic functions at each finite stage.

The [period-area argument](../notes/2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md) proves that both original periods $A,B$ are nonzero on every continued sheet over $v\notin\{0,1,\infty\}$. The old factors there are holomorphic by the two original marked theta sums. Pulling back by $v_j$ gives holomorphic single-valued kernels on $|w|<R_j$: a generator of the punctured disk maps to a loop about zero on which the specified Taylor germ is single-valued. There are no other excluded points. This applies to both original kernels $\mathcal H,\mathcal J$.

Writing $P_j(w)=v_j(w)/w$, form the fixed corrected series
$$
 K_j(w)=\frac{w v_j'(w)}{v_j(w)} P_j(w)^{2/3}\,\mathcal H(v_j(w)).
 \tag{1}
$$
Its branch is normalized by $P_j(0)=1$. For every fixed $j$ it is holomorphic on this same disk. All the algebraic coordinate units and their rational powers in (1) are integral at $p>3$ in the formal series ring: the normalized square-root recursions use denominators that are powers of two, and $2/3\in\mathbf Z_p$. Changing variables in the coefficient residue at $n=(p-2)/3$ yields
$$
 [v^n]\mathcal H(v)=[w^n] K_j(w)P_j(w)^{-p/3}\equiv [w^n]K_j(w)\pmod p .
 \tag{2}
$$
The Frobenius of the unit $P_j^{-1/3}$ is one through degree $p-1$ modulo $p$. The coefficients of $\mathcal H$ in this window through $n$ are integral by the [original marked coefficient proof](../notes/2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). Thus the same scalar reads the original $N_p(0)$ modulo $p$ in every chart. At each fixed stage the finite algebraic coordinate extension and the factor in (1) preserve the $O_j(m)$ row bound for nonzero Hankel minors, by the algebraic norm and ordinary-connection argument of [the first conformal chart](../notes/2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md).

## The first two charts and their denominators

Here $v_1=w/(1+w/4)^2$. With $s=w/8$ one has
$$
 v_2=w\frac{1+s^2}{(1+s)^4},\qquad
 K_2=(1-s)^3(1+s)^{-11/3}(1+s^2)^{-1/3}\mathcal H(v_2).
$$
For every $n$, exactly
$$
 [w^n]K_2=\sum_{i=0}^n 8^{i-n}a_i
    [s^{n-i}](1-s)^3(1+s)^{-11/3-4i}(1+s^2)^{i-1/3}.
 \tag{3}
$$
Each bracket is $2$-integral. Its reduction is the coefficient in $(1+s)^{-4/3-2i}$, by the binomial identities over $\mathbf Z_2$ and Frobenius in the residue field. For fixed $i$ the exponent is a nonintegral rational in $\mathbf Z_2$, hence its binary expansion has infinitely many ones. The binomial series modulo two equals the product of $(1+s^{2^h})$ over its nonzero binary digits, by truncating the exponent modulo successive powers of two. Therefore the bracket is odd for infinitely many $n-i=2^h$. The individual dyadic loss $3(n-i)$ in (3) is attained at those indices. Cancellation between different input coefficients is a separate question.

In particular the valid bound for the full sum is
$$
 v_2([w^n]K_2)\ \ge\ \min_{0\le i\le n}\big(v_2(a_i)-3(n-i)\big).
$$
If an original lower bound is $-Li-C$ this gives $-\max(L,3)n-C$, with no addition of two slopes. The analogous formula for $K_1$ uses $4^{i-n}$ and the bracket from $(1-s)(1+s)^{-7/3-2i}$ with $s=w/4$. Thus its maximum compares $L$ with $2$. An archimedean improvement for the transformed coefficient matrix must be compared with these actual bounds, not counted by itself as an arithmetic gain.

## A second unchanged determinant

The first corrected kernel $K_1$ extends to the plane with the two real cuts $(-\infty,-4]$ and $[4,\infty)$. The only finite preimage of $v=0$ is the regular origin, the only preimage of $v=1$ is $w=4$, and the finite pole of $v_1$ is $w=-4$. The domain with these cuts is simply connected and the normalized multiplier in (1) is holomorphic there. At infinity the period solutions after this algebraic substitution again have only real rational Frobenius exponents and finite logarithms; the algebraic factors have Puiseux expansions. The same is true at both finite endpoints. The real-jump and signed-moment proof cited above therefore applies to the two cuts, with measure on $[-1/4,1/4]$ after inversion. One chooses endpoint zeros of the fixed regularizing polynomial at $-1/4,0,1/4$. On each open interval of this compact set the density has finite sign variation or vanishes identically, and at least one interval has nonzero density by transcendence. A single sign polynomial can match both intervals, inserting a sign change at zero when necessary. Thus every $m$ admits a nonzero minor among the first $m+d$ rows of the matrix of $K_1$ for fixed $d$. The same applies to the coefficients divided by $(3n+2)^2$: on either open cut the Euler equation expresses the derivative of the real jump times $|w|^{2/3}$ as the preceding jump times a nonvanishing real factor, so Rolle's theorem preserves finite sign variation. Applying the Euler differential operator twice preserves rationality, which excludes a rational divided function.

The map $g(u)=u/(1+u^2/64)$ is conformal from $|u|<8$ onto the two-cut domain. For instance its inverse at zero is $2w/(1+\sqrt{1-w^2/16})$; the boundary circle maps to the two cuts and the other inverse root has product $64$ with the first. We have $v_2=v_1\circ g$. For the Hankel matrix of $K_1$, or its twice-divided sequence, composing its bivariate divided-difference kernel in each variable with $g$ is a unit lower triangular change in each index. The same Cauchy–Binet estimate as in the real-jump proof gives for every $1<R<8$ and the first $m+d$ rows
$$
 \log|\det H_{I,\,0:\,m-1}|\le -m(m-1)\log R+O_{R,d}(m\log(m+1)).
$$
This is an estimate on the rational entries in the first chart, with no additional dyadic denominator from the second chart. The dyadic comparison for the first chart remains in force. One must distinguish this statement from applying $v_2$ in both variables of the original matrix: $v_2$ is not injective on its full radius-eight disk, and equality of its arguments on different sheets need not give a removable divided difference. These analytic and arithmetic estimates leave open the required global balance of denominators and prime-rank savings.
