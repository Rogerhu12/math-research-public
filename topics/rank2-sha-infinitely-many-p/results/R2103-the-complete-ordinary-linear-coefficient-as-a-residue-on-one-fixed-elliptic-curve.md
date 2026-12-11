# R2103 — The complete ordinary linear coefficient as a residue on one fixed elliptic curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-complete-ordinary-linear-coefficient-as-a-residue-on-one-fixed-elliptic-curve.md)。以下保留全部证明正文。

# The complete ordinary linear coefficient as a residue on one fixed elliptic curve

Use $K=\mathbf Q(\sqrt{-3})$, $M=720$, $B:y^2=x^3+D,\ D=2025$, and $\omega=dx/(2y)$. Keep the integral table, the physical direction embedding at $(\pi)$, the powers $\mathcal H_d$, the series $H_p$, and the ordinary normalization $\Lambda_p^*$ of [the uniform weight-two projection](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md). Here $\pi\equiv1\bmod M,\ p=\pi\bar\pi$. Enlarge the fixed tame level to $N$ as below and restrict to sufficiently large primes also satisfying $p\equiv1\bmod N$. This still allows a fixed positive-density ray by taking $\pi\equiv1\bmod MN$. Write
$$
   V=\bar\pi,\qquad a=a_p(B)=\pi+V,\qquad u=V,\quad v=\pi
$$
in the direction completion. The unit root $u$ is the same rational $p$-adic number as in the uniform projection. The old character is trivial at this generator, and $[\pi]$ is the lift of Frobenius on $B$. Indeed it is the degree-$p$ root of the good Frobenius polynomial acting by zero on the reduced differential. We have $a\ne0,\pm1\bmod p$ by $a\equiv2\bmod720$ and the Hasse bound. In particular
$$
                 \#B(\mathbf F_{p^2})=(p+1)^2-a^2
$$
is a $p$-unit.

The aim here is a fixed-weight differential test for the first derivative itself. At precision $p^{k+1}$ it uses poles of order $p^k+O(k+1)$ over the supersingular locus. The first test is on **simple poles**, with an explicit polynomial of pole order $p$ on $B$. No application of $U_p$ to the growing Fourier series is required.

## The fixed map and its nonzero scale

Let $f_B=\sum a_m(B)q^m$ be the rational newform, and
$$
       F=\sum_{m\equiv1\bmod M}a_m(B)q^m,\qquad
       F_p=(1-vV_p)F,\quad V_p G(q)=G(q^p).
$$
Take $X=X_1(N)$ at a fixed sufficiently divisible tame level for the harmonic forms in the uniform projection, $F$, and the modular parametrization
$$
           Y:X\longrightarrow X_0(24300)\longrightarrow B,\qquad
           Y^*\omega=c_B f_B\,dq/q,\quad c_B\in\mathbf Q^\times .
$$
For the first arrow use the standard forgetting map. Increase $N$ to include the levels of all the twists modulo $M$ of $f_B$ and assume $N\ge5$. In particular,
$$
                  Y_*(F\,dq/q)=c\,\omega,\qquad
               c=\frac{2\deg Y}{\varphi(M)c_B}\ne0.             \tag{1}
$$
Indeed $F$ is the average of the twists by the characters modulo $M$. Only the trivial character and $\chi_{-3}$ can preserve the good eigenvalues. A character preserving them is one on all split primes away from the level, since the split Hecke value is nonzero by the two distinct prime ideals. Dirichlet's theorem then gives the two possibilities. Both twists give $f_B$ itself, as the bad Euler factors at $2,3,5$ are one and the odd inert coefficients vanish. The other twists are orthogonal to $f_B$ by Hecke orthogonality, also at the enlarged level. For instance at a split prime where the character differs from one the good eigenvalues differ, and good Hecke operators are normal on the full space with unitary diamonds. Pushforward of differentials is adjoint to pullback for the Petersson pairing, which proves (1).

## A bounded primitive on the required residue disks

At the origin $O$ use $t=-x/y$. Take the odd primitive
$$
                dZ=x\omega,\qquad Z(t)=-1/t+O(t).
$$
At a disk with center $T$ a prime-to-$p$ torsion lift, take its translate by the law
$$
       Z(P+Q)=Z(P)+Z(Q)-m(P,Q),\qquad
                   m(P,Q)=\frac{y_P-y_Q}{x_P-x_Q}.               \tag{2}
$$
Here $m$ uses the tangent at a double argument. For constants on torsion set $Z(O)=0$ separately and use slope zero for an identity entry or a vertical chord. These conventions for constants do not remove the pole of the meromorphic germ at $O$.

We justify the normalization and integrality. For a torsion point $P$ of order dividing $n$ prime to $p$, choose $f_{P,n}$ with divisor $n([P]-[O])$. For $P\ne O$ put $Z(P)$ equal to $1/n$ times the coefficient of $t$ after factoring the leading term from its expansion at $O$. Powers show independence of $n$. The chord function divided by the vertical line at $P+Q$ has divisor $[P]+[Q]-[P+Q]-[O]$ and normalized linear coefficient $m(P,Q)$. A vertical chord has linear coefficient zero. This gives (2) on torsion. All these constants are integral: summing the addition law over multiples of $P$ expresses its value using division by its order and integral slopes. Reduction is injective on the prime-to-$p$ group. The tangent for a two-torsion point uses the vertical convention. Equivalently the slope is regular on pairs staying away from the three polar loci $P=O,\ Q=O,\ P+Q=O$.

The formal law (2) holds for the germ at $O$. Differentiation in $P$ uses $d_P m(P,Q)=(x_P-x_{P+Q})\omega_P$, directly by the chord formula. The integration constant follows by expansion at $P=O$. The slope has the corresponding cocycle identity, by the chord divisors with a common normalization, or by this formal law and rational continuation. Thus (2) defines consistent meromorphic translated germs, including on sums of two disks. In particular there is no new constant on moving between them.

For $\alpha=\pi,V$, let $D_\alpha$ be the product of $x-x(T)$ over the nonzero kernel modulo sign, and put
$$
       J_\alpha=\frac1\alpha\,\frac{d\log D_\alpha}{\omega}.
$$
On these germs one has
$$
                     Z([\alpha]P)=\bar\alpha Z(P)-J_\alpha(P).
                                                                    \tag{3}
$$
Indeed $d J_\alpha=(\bar\alpha x-\alpha x\circ[\alpha])\omega$. To see this compare the double poles in the local invariant parameters at the kernel. At a nonzero kernel point $J_\alpha$ has leading coefficient $1/\alpha$ at its simple pole, and at $O$ it has $-(p-1)/\alpha$. After subtraction the holomorphic difference vanishes by the cubic rotation: the displayed differential and $dJ_\alpha$ have character inverse to the character on $\omega$. Oddness gives (3) at $O$. Substitution of the two-variable law there proves the corresponding rational identity for $J_\alpha$ and the slopes everywhere. Thus any discrepancy on prime-to-$p$ torsion is additive and zero, and the law transports (3) to the translated germs.

Use (3) first with $\alpha=V$. Its kernel is étale, so the Laurent expansion of $J_V$ at $O$ is integral, by the unit leading coefficient of the monic kernel polynomial there. The linear term of the parameter of $[V]$ is $Vt$, with $V$ a unit. Comparing the $t^j$ coefficients of the primitive for $j\ge1$ requires dividing only by $V^j-\pi$, a unit. The leading simple pole under substitution has integral Laurent coefficients as well. This proves
$$
                         Z(t)\in-1/t+\mathbf Z_p[[t]] .
$$
The translated Taylor coefficients at every nonzero prime-to-$p$ torsion center are integral by (2), since the inverse of $x(t)-x(T)$ after removing its leading term is integral. The poles in the two terms at $t=0$ cancel.

## The bounded residue functional

Remove from the special fiber of $X$ the finite set $S$ of supersingular points, cusps and reductions of $Y^{-1}(O)$. Use all geometric points, extending scalars unramified as necessary. They are defined over $\mathbf F_{p^2}$ for the supersingular points: a supersingular curve can be represented with square Frobenius equal to $[-p]$, and the full prime-to-$p$ marking here is then fixed up to sign since $p\equiv1\bmod N$. Cusps at this level are rational over $\mathbf F_p$ by the same congruence. Thus their images under $Y$, and also the origin, have prime-to-$p$ order. They have unique prime-to-$p$ torsion lifts. Enlarge the finite exclusions so that the fixed divisor $Y^{-1}(O)$ has distinct reductions for distinct geometric support points and all the fixed maps have good models.

For a bounded differential $\eta$ on the $p$-adic formal completion of this open curve put
$$
       L_Y(\eta)=-\sum_{z\in S}\operatorname{Res}_z
                                       \big((Z\circ Y)\eta\big). \tag{4}
$$
Throughout, a differential on the completion is a compatible family of algebraic differentials modulo powers of $p$. The residues use the Laurent expansions at the punctures modulo each precision. Concretely, choose a parameter at a smooth lift of the puncture. The expansion belongs to the $p$-adic completion of the Laurent series ring over the unramified integers, with a finite negative part at each finite precision. Changes of center in the same disk preserve the residue, as follows by substitution, expanding modulo each precision. One may prove this first in characteristic zero by the exact differential rule and the logarithmic residue of the parameter, then reduce. In the disk of a point in $Y^{-1}(O)$ use that point as center. The pole of $Z\circ Y$ there has order its ramification index with integral Laurent coefficients. Elsewhere among the removed points it has integral Taylor coefficients. Thus (4) is bounded by the integral lattice. Any globally defined bounded differential on the open curve has total residue zero. For this last fact one can lift at each precision to a characteristic-zero meromorphic differential with poles only at chosen lifts of the punctures. A sufficiently large effective multiple of their sum permits the lift by the vanishing of $H^1$ for differentials with positive pole allowance on the proper smooth curve. The residue theorem upstairs proves the assertion. The same assertions apply after tensoring with $\mathbf Q_p$.

On a holomorphic differential $G\,dq/q$ the value of (4) is the scalar of its pushforward to $B$. Indeed the only contributing points are over $O$ and the leading term there is $-1/t$. Equivalently use residue and trace at $O$. For $G=F$ the result is $c$.

## Frobenius trace and exact eigenvalue

The canonical quotient $\Phi$ on the ordinary formal curve is a lift of Frobenius. Over each $p$-power thickening, the identity component of the ordinary $p$-torsion is the unique subgroup lifting the connected component on the special fiber, by lifting the open and closed component of the finite locally free group. It has rank $p$, and quotient with the induced marking gives the map. It preserves the indicated open since the reduced map is Frobenius. It is finite locally free of degree $p$ there, by lifting the finite free bases locally modulo $p$ on the smooth curve. At the standard Tate cusp it sends $q$ to $q^p$, since the subgroup is $\mu_p$ and $p\equiv1\bmod N$. Consequently its trace on differentials
$$
                       U=\Phi_*
$$
has series $\sum c_{pn}q^n\,dq/q$ on an input $\sum c_n q^n\,dq/q$. In this formula the factor $1/p$ comes from $d\log q^p$, and the sum is over all $p$ conjugate roots.

Here are details of the trace at punctures, including the use of $\Phi$ without a morphism on the missing disks. Work over the $p$-adic completion of the Laurent ring at each puncture. On a pair of source and target punctures matched by Frobenius a target parameter pulls back to $\phi(t)\equiv t^p\bmod p$ with compatible choices of parameters. The two completed Laurent rings are related by this substitution. Indeed on the special fiber it is Frobenius between the local function fields, and the lift on the open curve extends to the expansions at every finite precision by substitution. More explicitly one may choose parameters which are rational functions étale at the indicated points. After inverting nonzero reductions in the function ring and completing, any such rational parameter maps to its indicated Laurent series. A function with nonzero reduction is invertible in the completed Laurent ring. The chosen local branch over the target parameter is preserved by the unique étale lift at finite precision. This gives the claimed substitution for functions and for their differentials. The trace base change is the same one: the basis $1,t,\ldots,t^{p-1}$ modulo $p$ remains a basis after completed scalar extension, by the purely inseparable degree $p$ on the residue Laurent fields. The scalar trace on differentials is taken after division by $\phi'$. It makes sense over the fraction completion with $p$ inverted because $d\Phi$ is nonzero generically, as seen at the Tate cusp.

For this trace the exact residue law is
$$
           \operatorname{Res}_{s}\operatorname{Tr}_\phi(\eta)
                              =\operatorname{Res}_{t}\eta ,
                              \qquad s=\phi(t).                   \tag{5}
$$
For a proof put $\phi_z(t)=t^p+z(\phi(t)-t^p)$ with a formal auxiliary $z$. For $f$ in the source Laurent ring the trace of $f$ itself is a restricted series in $z$, by lifting the basis $1,\ldots,t^{p-1}$ over the restricted coefficient ring, where the substitution still reduces to $t^p$. We show coefficientwise that
$$
      \operatorname{Res}_s\operatorname{Tr}_{\phi_z}(f)\,ds
            =\operatorname{Res}_t f\,\phi_z'(t)\,dt.
$$
At zero this follows on monomials, or directly from the basis. Differentiating the trace at fixed $s$ gives the trace of $-f'\partial_z\phi_z/\phi_z'$. Indeed in formal powers of $z$ with $p$ inverted the extension at zero is separable, and the derivation at fixed $s$ extends by this rule for $t$. One may also differentiate multiplication matrices in the basis, where the basis variation contributes a commutator of trace zero. The inverse of $\phi_z'$ is used only as a formal series at zero. Induction on the coefficient degree now gives the derivative of the right side by the identity
$$
       -\operatorname{Res}_t f'\partial_z\phi_z\,dt
                  =\operatorname{Res}_t f\,\partial_z\phi_z'\,dt .
$$
Indeed the order-$j$ assertion for constant $f$ through degree $j$ applies to any formal input through the same degree by linearity. The two restricted series agree at $z=1$. Taking $f=\eta/d\phi$ by linearity after inverting $p$ proves (5).

For any differential in use below $U\eta$ is itself bounded on the indicated open. One can check this directly for our series, as done in the next section. Computing its generic trace on a smaller open where the normalized differential of $\Phi$ is a unit then suffices. Equality of bounded differentials there follows from their expansions at the Tate puncture by the $q$-expansion principle, or by injectivity on the geometrically integral special fiber and induction modulo $p^j$. The trace identity in the other Laurent rings follows by the same generic base change. This avoids an extension assumption on the omitted disks.

We claim
$$
                         L_Y(U\eta)=uL_Y(\eta).                    \tag{6}
$$
By (5) the left side uses the multiplier $Z\circ Y\circ\Phi$ on source punctures. On the open set put $P=[\pi]Y$, $Q=Y\circ\Phi-P$. The second argument reduces everywhere to $O$. Its formal parameter belongs to $p$ times the completed function ring. By (2) and (3), the difference
$$
        Z\circ Y\circ\Phi-u Z\circ Y
                  =-J_\pi\circ Y+Z(Q)-m(P,Q)                    \tag{7}
$$
is the expansion of a **single global function** on the open formal curve with bounded denominators. In fact $\ker[\pi]$ reduces to $O$, so $J_\pi\circ Y$ has no pole there after allowing a constant denominator. For the last two terms, $P$ reduces away from $O$ and the common principal part $-1/t_Q$ cancels before substitution. The remaining integral power series may be evaluated at $t_Q\in p\mathcal O$, including identically zero. On the punctured Laurent rings the same calculations are valid: the germ at a translated center is expanded using a parameter small in the disk, and expansions modulo each precision use only finitely many negative powers. When substituting a Laurent series reducing to a positive-order series, convergence here is coefficientwise at each precision, since the negative powers of the substituted variable occur only with factors of $p$. Identities (2)–(3) near poles are used after clearing the local denominators of the simple poles and the chord, before Laurent substitution. For example at $O$ in (3) one clears the parameter of the image and the denominator of $J_\pi$ first. Their nonzero reductions after scalar normalization are then invertible on the puncture. This uses the integral Taylor series of the regular parts and avoids expanding an inverse at zero beyond its radius. Thus the addition law is valid at the punctures as well. Multiplying (7) by $\eta$ and using the total residue theorem proves (6).

## The entire derivative at integral precision

Let $A=E_{p-1}$ be the normalized Hasse lift. For $k\ge0$ set $d_k=(p-1)p^k$ and use the genuine meromorphic differentials on $X$
$$
       \eta_k=\frac{\mathcal H_{d_k}}
                 {d_k\log_p(1+p)\,A^{p^k}}\,\frac{dq}q .          \tag{8}
$$
They have weight two before the factor $dq/q$. The uniform projection proves the congruence of their expansions to $H_p\,dq/q$ modulo $p^{k+1}$, since $A^{p^k}\equiv1\bmod p^{k+1}$ in the expansion. They are integral on the formal ordinary open: the divisibility of the classical numerator by $p^{k+1}$ holds by its expansion and the integral $q$-expansion principle. One can check the latter by taking the least vertical denominator on the smooth model at $p$. A nonzero reduction of the cleared section cannot have zero formal expansion at the cusp on the geometrically integral fiber. The same applies to differences of the meromorphic expressions on the open, clearing their Hasse powers. Hence the limit $\eta_H$ is a bounded differential there, with $\eta_H\equiv\eta_k\bmod p^{k+1}$.

For fixed $j$ the same construction with the classical numerator replaced by $T_p^j\mathcal H_{d_k}$ gives $U^j\eta_H$. Indeed the second Hecke term has multiplier $p^{d_k+1}$ and the diamond is trivial on the chosen ray. These expansions agree with $U^jH_p$ modulo $p^{k+1}$ after the indicated division, and the same integral argument applies. At weight two both $F$ and $V_pF=(aF-UF)/p$ define bounded differentials. For $UF$ this follows also from the generic trace: on the noncuspidal ordinary open the trace map is integral on differentials, as seen from the finite flat trace on dualizing sheaves. Alternatively $V_pF$ is $\Phi^*(F\,dq/q)/p$ as a differential, integral since $\Phi$ reduces to Frobenius. The $q$-expansions identify the two descriptions.

Now the exact congruence (1) of the uniform projection holds on this open modulo the same power by the expansion principle. By (1), (6) and $UF=aF-pV_pF$ we have $L_Y(F_p\,dq/q)=c(1-v/u)$. Applying (6) repeatedly to the congruence and dividing out the unit $u^k$ proves
$$
 \boxed{\displaystyle
       6u^2 c(1-v/u)\Lambda_p^*=(u^2-1)L_Y(\eta_H)
                  \equiv(u^2-1)L_Y(\eta_k)\pmod{p^{k+1}} .}       \tag{9}
$$
The equality follows by taking the limit. All factors multiplying $\Lambda_p^*$ and $L_Y$ are units after the fixed exclusions.

The right side uses the actual meromorphic differentials (8). The poles away from the fixed origin fiber can be calculated by expansions centered at the lifted simple zeros of $A$, of order at most $p^k$ for (8). Hasse has simple zeros on the fine modular curve. If a disk also contains a point of $Y^{-1}(O)$, use that point as center. In its parameter a translated factor $(t-\epsilon)^{-p^k}$ with $\epsilon\in p\mathcal O$ has negative depth at most $p^k+k$ modulo $p^{k+1}$. This follows by the integral binomial expansion. The fixed ramification orders of $Y$ cost at most a constant extra depth. Thus one can compute (9) using local Laurent data of the stated orders.

## The first test on $B(\mathbf F_{p^2})$

All the following calculations are in characteristic $p$. Form the weight-two differential
$$
      \eta=Y_*\left(
          \frac{-\mathcal H_{p-1}/p}{\mathrm{Ha}}\frac{dq}{q}
                     \bmod p\right) ,
$$
where the numerator is divided in the integral lattice before reduction and $\mathrm{Ha}$ is Hasse. Its preimage expression is exactly the reduction of (8) at $k=0$, since $d_0\log_p(1+p)/p\equiv-1\bmod p$ here. The differential $\eta$ on $B$ has at most simple poles supported on $B(\mathbf F_{p^2})$. Indeed the only possible poles upstairs are simple and supersingular. At a point over a given image take compatible parameters $w=t^e$ after unramified scalar extension and a change of the source parameter, where $e$ is the local ramification index. This is tame since $p>\deg Y$. The trace sends $t^j\,dt/t$ to zero unless $e\mid j$, in which case it sends it to $w^{j/e}\,dw/w$. It preserves the simple pole bound and adds the residues, including at branch points. This formula also proves that Cartier commutes with the trace: retaining indices divisible by $p$, dividing them by $p$ and taking $p$-th roots of coefficients commutes with the above rule since $(e,p)=1$. In particular
$$
           (\mathrm{Cart}^2-1)\eta
                          =6a^2 c\,\Lambda_p^*\,\omega\bmod p,  \tag{10}
$$
by the first $q$-congruence of the uniform projection. At the chosen cusp all the coefficients are in $\mathbf F_p$, so Cartier acts there as $U$.

Let $r_P$ be the residue at $P\ne O$ and $c_0$ the constant coefficient of $\eta/dt$ at $O$, even if there is a simple pole there. Define the polynomial function $g$ on $B-\{O\}$ by
$$
      g=y\sum_{\substack{2\le j\le(p-3)/2\\j\equiv2\bmod3}} b_j x^j,
                          \qquad dg=x\omega .                   \tag{11}
$$
It exists uniquely: $d(yx^j)/\omega=(2j+3)x^{j+2}+2Djx^{j-1}$. Start with $b_2=(4D)^{-1}$, cancel the higher powers successively and use $2j+3=0$ at the last index. The leading coefficient is $-1/a$. Indeed $g=-b_{(p-3)/2}t^{-p}-t^{-1}+O(t)$, since $dg=x\omega$ and $g$ is odd. The residue of $g\omega$ is zero at its only pole, and $[t^{p-1}](\omega/dt)=a$ by $\mathrm{Cart}(\omega)=a\omega$. For the latter equality one may use the coefficient of $x^{p-1}$ in $(x^3+D)^{(p-1)/2}$, by writing $\omega=(x^3+D)^{(p-1)/2}dx/(2y^p)$; this is $a\bmod p$ by summing the quadratic character over $\mathbf F_p$.

The first derivative now satisfies
$$
 \boxed{\displaystyle
  6c\,\Lambda_p^*=(1-a^{-2})c_0
       -\sum_{P\ne O}(r_P+a^{-1}r_P^p)g(P)\quad\text{in }\mathbf F_p .} \tag{12}
$$
Only the actual image residues occur. To see this, the constant at $O$ in $\mathrm{Cart}\,\eta$ equals the coefficient of $t^{p-1}$ in $\eta/dt$, as $\eta$ is rational over $\mathbf F_p$. Multiplying by $g$ and summing residues gives
$$
      a^{-1}c_0(\mathrm{Cart}\,\eta)-c_0(\eta)
                                     =-\sum_{P\ne O}r_Pg(P).
$$
Cartier preserves the simple-pole bound and changes each $r_P$ to $r_P^{1/p}=r_P^p$. Apply the last equality also to $\mathrm{Cart}\,\eta$, multiply by $a^{-1}$ and add. Equation (10) proves (12).

For direct agreement with (9), write $Z(P)$ also for the reduction of the constant on a nonzero torsion center over $P\in B(\mathbf F_{p^2})$. It satisfies
$$
        g(P)=Z(P)-a^{-1}Z(P)^p,\qquad
        Z(P)=\frac{g(P)+a^{-1}g(P)^p}{1-a^{-2}} .
$$
In fact the rational identity
$$
           g(P)+g(Q)-g(P+Q)=m(P,Q)-a^{-1}m(P,Q)^p
$$
follows by differentiation and the principal parts at $P=O,-Q$. For fixed generic $Q$ the derivative of the discrepancy vanishes, hence it is a $p$-th power over an algebraic closure. Its order-$p$ pole coefficients cancel at both points by the computed leading term and the two opposite simple pole coefficients of $m$. It is constant, and symmetry and oddness give zero. Extend the identity to finite-group constants by the same vertical and identity conventions, with $g(O)=0$ for this purpose. Comparison with (2) gives an additive discrepancy on a group of order prime to $p$. Thus the last identities hold. The reduction of (4) is $c_0-\sum_{P\ne O}r_PZ(P)$ by trace of residues, and $g(P)^p=g(\mathrm{Fr}\,P)$, $r_{\mathrm{Fr}\,P}=r_P^p$, exactly as in (12).

The all-precision comparison (9) has no remaining ordinary projection or choice of a moving Hecke functional. Its right side is a sum on one fixed open curve with one fixed map to $B$, and (12) replaces the first calculation at index $p^2$ by an evaluation of one degree-$p$ primitive on the residue support. The formula still requires a nonzero sum at some precision to give an upper bound on the valuation at a study prime.
