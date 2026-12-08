# An interval of primitive CM Petersson periods with one physical second digit

We work at every sufficiently large prime \(p\) inert in \(K=\mathbf Q(\sqrt{-3})\). Keep both complete quaternion arrays \(W\), their fixed tame norms and the first coefficient \(\Lambda_p=-12(p+1)\delta\tau_p M_{ij,p}\) of [the unique CM projection](2026-12-08-the-unique-classical-cm-lift-and-the-two-surviving-quaternionic-harmonics-in-the-physical-supersingular-moments.md). Let \(e=p+1\), and let \(\varphi\) be the CM character of \(E:y^2=x^3+75\), of infinity type \((1,0)\); \(f_0=\theta(\varphi)\). For every **integer** \(1\le t\le p-3\) put
\[
   \Psi_t=\theta(\varphi^{1+te}),\quad 
   X_t=\sum W(x,y)x^{te}q^{Nx+Ny},\qquad
   Y_t=\sum W(x,y)y^{te}q^{Nx+Ny}.
\]
Use \(X_t^c,Y_t^c\) for the same harmonics with the variable alone conjugated. All forms have weight \(te+2\). We can and do choose a common fine level \(\Gamma_1(N)\) supported on \(2,3,5\). This is a legitimate simultaneous level for the two rows: their fixed congruence functions have modulus \(M\) supported on those three primes, the Eisenstein lattice has discriminant \(3\), and the finite quadratic module of \(M\mathcal O_K\) has level dividing \(4\cdot3M^2\). A further multiple supported on these primes handles all the old degeneracies and the primitive level of \(f_0\). Harmonic degree changes the archimedean weight while the finite discriminant-module action is unchanged. The coefficients over the old field \(L\), at the specified place, have the same fixed denominators as before. 

Take the Petersson form linear in its first argument. With all cusp forms at that common level, set
\[
  a_{p,t} =
   \begin{cases}
    \langle Y_t,\Psi_t\rangle/\langle\Psi_t,\Psi_t\rangle,
                                  &(i,j)=(225,25),\\
    \langle X_t,\Psi_t\rangle/\langle\Psi_t,\Psi_t\rangle,
                                  &(i,j)=(-1800,-200).
   \end{cases}
\]
Write \(\epsilon_{ij}=1,-1\), respectively. These are algebraic coefficients with their prescribed embedding at the physical prime. Our result is the simultaneous congruence
\[
   a_{p,t}\in p\mathcal O_{L,\mathfrak p},\qquad
   \boxed{\quad
        \epsilon_{ij}\,{t+1\over t}\,{a_{p,t}\over p}
                    \equiv\Lambda_p\pmod p
                 \quad(1\le t\le p-3).\quad}                         \tag{1}
\]
There is no inversion of an old Gram matrix in this formula. The interval provides distinct characteristic-zero central periods all carrying the same arithmetic residue. If the full original signed first derivative vanishes, every one of these actual periods belongs to \(p^2\mathcal O_{L,\mathfrak p}\). Conversely any failure of this simultaneous divisibility proves finiteness of the whole usual \(p\)-primary group for the indicated rank-two curve. This is the same sufficient condition \(\Lambda_p\ne0\), expressed by every member of the interval.

## Unique classical oldspace throughout the interval

Let \(\mathfrak m_t\) be the good-prime system of \(\bar\rho_E\bar\varepsilon^t\). Over the residual field let \(D=X^pY-XY^p\); multiplication by \(D\) shifts the determinant twist by one. For \(u=1,\ldots,t\), the quotient of \(\operatorname{Sym}^{ue}\) by \(D\operatorname{Sym}^{(u-1)e}\) is the space \(I_{ue}\) of functions on the nonzero vectors of \(\mathbf F_p^2\) that scale by the \(ue\)-th power. Indeed the evaluation kernel is the ideal of the \(p+1\) rational lines, namely the product of their distinct linear equations \(D\); the quotient and the function space each have dimension \(p+1\). Iteration leaves the bottom factor \(\det^t\) and the \(t\) quotients \(\det^{t-u}I_{ue}\). 

Write \(s\) for the residue of \(ue\equiv2u\bmod p-1\) in \([0,p-2]\). On the finite general linear group the two constituents of \(I_{ue}=I_s\) are
\[
                  \operatorname{Sym}^s,\qquad
                  \det^s\operatorname{Sym}^{p-1-s}.
\]
For detail, evaluate \(\operatorname{Sym}^s\) injectively and pair \(I_s\) with \(I_{-s}\) by the sum of the products of values on representatives of projective points. This is a perfect invariant pairing, independent of the representatives. The orthogonal complement to \(\operatorname{Sym}^s\) contains \(\operatorname{Sym}^{p-1-s}\): every homogeneous monomial of degree \(p-1\) sums to zero on \(\mathbf P^1(\mathbf F_p)\) (the infinity term cancels the finite \((p-1)\)-st power sum). Dimensions agree; dualizing gives the indicated determinant twist. This proof includes \(s=0\), when the constituents are trivial and Steinberg. Equivalently these are the coefficient exact sequences of Ash--Stevens, Lemma 3.2. https://math.bu.edu/people/ghs/papers/Mod_fms_char_ell.pdf

For a small factor \(\det^j\operatorname{Sym}^v\), \(0\le v\le p-1\), the inertial exponents of an irreducible-at-\(p\) eigenform in this factor have the unordered pair \(j e+v+1,\ j e+p(v+1)\bmod p^2-1\). In the second exponent \(pje\equiv je\). For \(0\le v\le p-3\) this is the Deligne--Fontaine description at weight \(v+2\) used in the first note, and ordinary forms have only niveau-one semisimple characters. Comparison to \(te+1,te+p\), first modulo \(e\), forces \(v+1\equiv1\) or \(p\bmod e\). Thus no \(1\le v\le p-3\) factor can contribute. The possible \(s\) are even; neither small factor ever has \(v=p-2\). If a small factor is trivial or Steinberg, it comes from \(s=0\), hence \(u=(p-1)/2\) in the indicated interval and its twist \(j=t-u\) differs from \(t\) by the nontrivial quadratic power of \(\bar\varepsilon\).

Here is a direct check treating both factors at this weight endpoint. Before that twist \(I_0\) is the permutation representation on \(\mathbf P^1(\mathbf F_p)\). Shapiro identifies its group cohomology with weight-two cohomology at \(\Gamma_1(N)\cap\Gamma_0(p)\); the good Hecke operators have the same normalization. The trivial-coefficient integral cohomology of this torsion-free open curve is torsion free and commutes with reduction. Its Eisenstein spectra are reducible. Its cuspidal forms are \(p\)-old, with niveau-one or supersingular exponents \(\{1,p\}\) for the latter, or \(p\)-new of weight two with trivial \(p\)-nebentype, hence unramified twists of Steinberg at \(p\). The latter have ordinary residual local semisimplification (the two characters of a semistable weight-two extension, up to an unramified factor). In contrast the target \(\bar\rho_E\bar\varepsilon^{(p-1)/2}\) has niveau-two exponents \(1+(p^2-1)/2,p+(p^2-1)/2\), different from the old supersingular pair. This rules out the entire \(I_0\) quotient, without a weight-\(p+1\) filtration assumption.

For all the other small symmetric powers positive and strictly below \(p-1\), there is no torsion in the integral \(H^1\) at \(p\): reduction invariants under \(\mathrm{SL}_2(\mathbf F_p)\) vanish. Ordinary \(H^1\) commutes with reduction since the group is free. Thus the characteristic-zero classifications just used apply to their residual Hecke constituents. The cohomology exact sequences and localization bound the residual dimension of the entire high space by the single remaining bottom factor \(\det^t\). With its twist removed this gives just the fixed weight-two packet of \(E\), including both cohomological signs and all divisors \(d\mid N/N_0\), as in the first note. The corresponding characteristic-zero dimension bound is attained by the oldforms \(V_d\Psi_t\) and their antiholomorphic copies: \(e\) is a multiple of 6, so \(\varphi^{1+te}\) preserves the conductor and the finite characters on ramified units, has trivial nebentype, and
\[
                    \Psi_t\equiv\vartheta^t f_0\bmod p.
\]
The equality follows on all coefficients from ideal norms and the same Euler exclusions, with both series zero modulo \(p\) at indices divisible by \(p\). Consequently the integral good-Hecke idempotent \(P_t\) is precisely the characteristic-zero projection to this one full classical oldspace, uniformly for the whole interval. The finite exclusions depend only on the original weight-two space and tame data. For
\[
             B_t=(Y_t-Y_t^c-X_t+X_t^c)/p,\qquad
                    P_t B_t=\sum_{d\mid N/N_0}c_{d,t}V_d\Psi_t
\]
all the \(c_{d,t}\) are integral by the leading-index triangularity. The characteristic-zero four-factor table of the first note applies with \(e\) replaced by \(te\), with the low exponents still equal to one. Thus \(P_tB_t=2P_tY_t/p\) in the first row and \(-2P_tX_t/p\) in the second. The other pair vanishes exactly at all old degeneracies.

## The moment of the same full quaternionic table

Set \(r=p-1-t,\ h=t+2,\ w=h(p-1)+2,\ n=te\). In particular \(2\le r<p\). For each old congruence class use the same holomorphic unary harmonic theta of degree \(n\) or 0 as in the norm-shell note, and form the integral Rankin--Cohen combination
\[
 S_t=\sum_{\alpha,\beta}W(\alpha,\beta)
 \big([\theta_{\alpha,n},\theta_{\beta,0}]_r
             -(-1)^t[\theta_{\alpha,0},\theta_{\beta,n}]_r\big)
                     \quad\text{of weight }w .
\]
Here \(\alpha,\beta\) run over the full classes modulo \(M\) and the unaries are summed over all lifts \(x,y\). For \(a=Nx,\ b=Ny,\ m=a+b\), let \(K_+,K_-\) be the integral bracket kernels in that order for high or low first coordinate. With \(k_1=n+1\) or 1 the coefficient of \(m^j a^{r-j}\) in either kernel is
\[
       (-1)^{r-j}{k_1+r-1\choose j}{(t+2)(p-1)-j\choose r-j}.
\]
This is Vandermonde after expanding \(b=m-a\). At \(j<r\) the final binomial has exactly one factor \(p\), since its top minus bottom is \((t+1)p-1\) and \(0<r-j<p\), with \(t+1<p\). At \(j=r\) the first binomials are respectively \(\binom{(t+1)p-1}{r}\equiv(-1)^r=(-1)^t\) and 1. The initial scalar \(C_0=\binom{(t+2)(p-1)}{r}\) satisfies
\[
                       C_0/p\equiv {t+1\over p-1-t}\equiv-1\bmod p.
\]
Indeed \((t+2)(p-1)=(t+1)p+(p-2-t)\), whereas the complementary factorial is \(((t+1)p-1)!\); removing \(p\) and the complete \(p\)-blocks gives exactly the displayed quotient. These computations are uniform, including \(t=p-3\).

The right unit \(j\) takes \((x,y)\) to \((-\bar y,\bar x)\) preserving \(W\). Since \(K_+(b,a)=(-1)^rK_-(a,b)\) and \(n\) is even, averaging the expression for \(S_t\) gives the \(p\)-integrality of \(S_{1,t}=S_t/p\) and the Tate identity
\[
                 2 S_{1,t}\equiv(-1)^{t+1}\vartheta^r B_t\bmod p.   \tag{2}
\]
Indeed its two divided input harmonics are \((x^n-\bar x^n)/p\), \((y^n-\bar y^n)/p\), integral because their reductions are \(a^t,b^t\). The weight-\(w\) geometric lift of (2) is furnished by \(S_{1,t}\) itself.

Define \(H_t=p^{-2}T_{p,w}S_t\). If \(p\mid m\), the \(j=0\) sum contains the factor \(C_0(x^n-(-1)^t y^n)\), in \(p^2\) since \(b=-a\bmod p\). At \(j=1\) there is \(p\mid m\) and a factor \(p\) in each last binomial. All \(j\ge2\) terms contain \(m^2\). The characteristic-zero \(p^{w-1}V_p\langle p\rangle\) term presents no denominator after dividing. The \(q\)-expansion principle therefore proves integrality of \(H_t\).

At \(p^2\mid m\) only \(j=0\) survives after division by \(p^2\) and reduction. For a primitive pair use the actual label \(y/x=\lambda u_k\bmod p^2\), \(\lambda^e=-1,\ u_k\equiv1+p\delta\tau_p k\). Then
\[
 {a^r(x^{te}-(-1)^t y^{te})\over p}
       \equiv -te\delta\tau_p k,\qquad a^rx^{te}\equiv a^{p-1}=1\bmod p .
\]
Nonprimitive pairs contribute zero to the divided leading expression. The sign of the bracket and \(C_0/p\) contribute \((-1)^{t+1}\). All subsequent ideal and descendant counts are the **same ones** as in the full norm-shell theorem: each primitive norm-\(p^{2+s}m_0\) ideal has twelve generators, one distance-two ancestor with the indicated \(k\), and all prime-to-\(p\) integral ideal factors. These produce \(T_{m_0}f^B_{75}\). For \(s=1\) the balanced sum of \(k\) at each parent is zero modulo \(p\); \(s\ge2\) gives the factor \(p\) by the original \(T_p f^B_{75}=0\) recurrence. Thus the complete Fourier expansion is
\[
                         U H_t\equiv(-1)^{t+1}t\,\Lambda_p f_0
                                  \pmod p .                         \tag{3}
\]
The three old Euler factors of \(f_0\) are 1 as detailed below, so the tame-depleted form occurring in the sphere count equals \(f_0\).

## Transferring the full scalar and removing the tame Gram matrix

Use the same map \(b\), differential and Lang trace as in (6) of the first note. For weight \(w\) divide by \(\mathcal A^h\) and apply KS. To take the linear projected scalar, apply absolute Cartier to this meromorphic differential, take its trace by \(b'\), compare to \((\deg b'/c_b)\omega_{75}\), and undo the inverse coefficient Frobenius. For (3) this gives its indicated physical scalar since the full Cartier expansion is (3) with the coefficient Frobenius undone in the final scalar. The effect of a good Hecke polynomial on this particular output equals its value at the good-prime scalar system. Equivalently this follows just by commuting the good operators with \(U\) on the full \(q\)-expansion in (3), whose remaining form is \(f_0\). No bound on all poles of \(H_t/\mathcal A^h\) is needed.

Write an integral good-prime Hecke polynomial realizing \(P_t\) modulo \(p\) on \(B_t\). On \(S_{1,t}\) use \(T_{\ell,te+2}\mapsto\ell^t T_{\ell,w}\), by (2), \(r\equiv-t\bmod p-1\) and \(w=te+2+2r\). On the shell output (3) this polynomial acts as one modulo \(p\). After the replacement, (2) and (3) still determine the same projected scalar; the input on the special fibre is now
\[
   {(-1)^{t+1}\over2}\mathcal A^h\sum_{d\mid N/N_0}
                                    d^{-t}\bar c_{d,t} V_df_0 .
\]
Indeed \(V_d\Psi_t\equiv d^{-t}\vartheta^t(V_df_0)\) and \(\vartheta^{r+t}=\vartheta^{p-1}\) fixes the reduction of each such oldform by \(U(V_df_0)=-pV_p(V_df_0)\). Any two chosen integral lifts differ by \(pC\); after the divided \(p\)-operator their difference is \(T_{p,w}C\). Its mod \(p\) filtration is at most \(p+(w-1)/p<2p\) since \(t\le p-3\), and is congruent to 2 modulo \(p-1\) when nonzero. It is thus at most \(p+1\). After division by \(\mathcal A^h\) the resulting differential has at most simple supersingular poles. The Lang map sends all to \(O\); the pushed differential is holomorphic and Cartier kills it on \(E\). This proves independence of lifts throughout the growing interval.

Use the integral lift \(E_{p-1}^h g\) for each old direction \(g=V_df_0\). Since \(Ug=-pV_pg\), its divided \(T_p\) is integral, and at the Tate cusp the Cartier of the corresponding differential has expansion
\[
           -g+hY(g),\qquad Y(g)=U^2\big(((E_{p-1}-1)/p)\,g\big)\bmod p
\]
in the usual differential convention. The node calculation at \(h=2,3\) in the double-pole theorem already proved \(b'_*Y(g)=b'_*{\rm KS}(g)\), independently of \(h\), with precisely these frames. Consequently the scalar on input \(\mathcal A^h g\) is \((h-1)r_d\), with \(r_d\) as in the preceding note. Applying this to (3) gives
\[
           {t+1\over 2t}\sum_{d\mid N/N_0}
                      d^{-t}r_d\bar c_{d,t}=\Lambda_p .             \tag{4}
\]

Finally the minimal discriminant valuations of the given integral model of \(E\) at \(2,3,5\) are \(4,5,4\), respectively, by \(\Delta=-432\cdot75^2\) and minimality (each valuation is less than 12). Its integral \(j=0\) gives potentially good reduction, and these three primes are all additive, with local standard \(L\)-factor one. The same holds for \(\Psi_t\) since the finite ideal conductor of \(\varphi^{1+te}\) remains that of \(\varphi\). In particular all ideals at these three rational primes are excluded in the CM series (2 and 5 inert, 3 ramified); otherwise the local standard Euler series of \(f_0\) would be nonconstant. For either primitive eigenform \(G=f_0,\Psi_t\), at every common multiple of its original level supported on these primes one has
\[
                     \langle V_d G,G\rangle=0 \qquad(d>1).
\]
This follows directly from the oldform trace formula: for \(\ell\mid\mathrm{level}(G)\) the scalar product of two translates with unequal \(\ell\)-exponents has the factor \(a_{\ell^{|i-j|}}(G)=0\). All positive divisors except 1 have such a prime. The formula on \(\Gamma_0(N)\) applies equally on \(\Gamma_1(N)\) for the trivial-character forms, after a common index multiplier. See Schulze-Pillot and Yenirce, Theorem 6 and its prime-power specialization. https://arxiv.org/abs/1602.01803

The trace \(b_*\) is adjoint to pullback on holomorphic differentials. Therefore \(r_1=1,\ r_d=0\) for \(d>1\) exactly, in characteristic zero, and the coefficient \(c_{1,t}\) of the complete projection of \(B_t\) is simply \(\langle B_t,\Psi_t\rangle/\langle\Psi_t,\Psi_t\rangle\). The characteristic-zero elimination gives \(c_{1,t}=2\epsilon_{ij}a_{p,t}/p\). Substitution into (4) proves (1). Each surviving period still uses its whole original old \(W\), including all the relative phases of its true Fourier constituents; the oldspace orthogonality concerns the output \(\Psi_t\). The original infinitude question requires a proof that their common residue is nonzero for infinitely many physical primes.
