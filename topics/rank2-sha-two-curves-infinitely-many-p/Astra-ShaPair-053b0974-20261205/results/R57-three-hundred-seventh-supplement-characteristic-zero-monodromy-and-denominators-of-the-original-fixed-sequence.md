# Nonvanishing in characteristic zero, monodromy and denominators of the entire fixed sequence

For each of the two original curves use the characteristic-zero series of the preceding Witt polynomial calculation. Thus \(s=w^4,\ z=wF(s),\ w=x^{-1/2},\ Z(s)=w\zeta(z),\ \Delta=1-Ds\) with the initial branches at the fixed lift of \(O\). Let \(U_i\), for \(i=0,1,2\), denote respectively \(\sum a_Q\phi_Q,\sum a_Qs_Q\phi_Q,\sum a_Qx_Q\phi_Q\). They are meromorphic on the fixed old cover, with poles confined to lifts of \(O\); the possible pole of \(s_Q\) above \(-Q\) is canceled in each term. Write \(J=\sum j_i s^i,\ H_*=\sum h_i s^i,\ J\log F=\sum l_i s^i\) with the definitions of the preceding calculation. Equivalently
\[
 J=\frac{w^2}{z\sqrt{\Delta}}(U_0\zeta+U_1),\qquad
 H_*=\frac{w^3}{z\sqrt{\Delta}}\{U_0(\zeta^2+x)+2U_1\zeta+2U_2\}.
\]
Set \(S_n=h_{2n}-2Z_n(j_n+(4n-1)l_n)\), \(Z_n=[s^n]Z\). At every sufficiently large inert prime \(p=4n-1\) this fixed coefficient represents the actual \(2K_{2p,3}\bmod p\). We prove the following statements separately for the two sequences.

* \(S_n\ne0\) in characteristic zero for every sufficiently large integer \(n\).
* Its ordinary generating function satisfies no nonzero linear differential equation over \(\mathbb C(t)\).
* If \(L_N\) is the least positive rational integer clearing the algebraic denominators of \(S_1,\ldots,S_N\) in a fixed field containing all their coefficients, then
\[
                  \log L_N=4N\log N+O(N).
\]
The lower bound in the last statement follows from exact valuations at ordinary primes. The upper bound also uses the different valuation growth of the formal logarithm at inert primes. Neither it nor the first statement provides an upper bound for \(v_p S_{(p+1)/4}\) at an inert study prime.

## The local reflection of the full target

Put \(\alpha=1/D\) and \(\tau=\alpha^2\). On the closed \(\alpha\)-disk the initial \(F\) has no zero. Indeed its integral expression is \(\int_0^1(1-Ds x^4)^{-1/2}dx\); the principal integrand has positive real part away from the endpoint branch, with an integrable singularity there. The initial \(w,z,\zeta,U_i\) introduce no finite singular point in this disk apart from the choice of \(w=s^{1/4}\) at \(0\) and \(\alpha\) itself. At \(0\) all three stated series are holomorphic. To check the pole claim, an old lift of \(O\) projects under \(s=x^{-2}\) to 0. A nonzero \(z\) projecting to the original point \(O\) also has \(s=0\). The remaining ramification of the algebraic inverse of \(s\) away from zero and infinity lies over \(\alpha\). At \(\alpha\), the actual local coordinate is \(v=(1-Ds)^{1/2}\), the point is a nonzero two-torsion point, and \(z_0=z(\alpha)\ne0\). A small loop in \(s\) acts in the additive parameter by \(z\mapsto z'=2z_0-z\). All three of \(J,H_*,J\log F\) have convergent Laurent series in \(v\), with at most a simple pole. In particular the possible apparent pole in \(B_*/\sqrt\Delta\) has already canceled since \(B_*=yU_1=-w^{-3}\sqrt\Delta U_1\). A slit neighborhood of the closed disk suffices for all ensuing coefficient asymptotics.

Write \(K(z)=H_*(s(z))\). The reflected difference \(K(z)-K(z')\), continued as a germ in \(t=s^2\), has infinitely many linearly independent analytic continuations over \(\mathbb C\). Choose periods \(\lambda\) in a fixed finite-index period lattice preserving the old functions, \(w\) and \(\sqrt\Delta\). Write \(\eta_\lambda=\zeta(z+\lambda)-\zeta(z)\) and \(\nu=\eta_\lambda/\lambda\). The Legendre relation gives infinitely many distinct such slopes: the two fundamental period/quasiperiod vectors are linearly independent over \(\mathbb C\). The elliptic function \(U_0\) is nonzero as its summands have distinct deck characters and some \(a_Q\ne0\). Consequently
\[
 R_\nu(z)=U_0\{(\zeta(z)-\nu z)^2+x\}
              +2U_1(\zeta(z)-\nu z)+2U_2
\]
can vanish identically for at most two complex slopes. Choose another slope, then replace \(\lambda\) by a positive multiple to have \(2z_0\notin\lambda\mathbb Z\). Let \(c(z)=w^3/\sqrt\Delta\). Polynomial division gives
\[
 K(z+k\lambda)=P(z,k)+c(z)R_\nu(z)/(z+k\lambda),
\]
where \(P(z,k)\) is affine in the integer \(k\). For the reflected term the analogous expression uses \(z'\) and \(-k\). These are simultaneous analytic continuations: paths from \(z\) to \(z+k\lambda\) avoiding the discrete ramification and pole loci project to loops for \(t\), and their reflected paths go from \(z'\) to \(z'-k\lambda\).

If their differences spanned a finite-dimensional space, there would be arbitrarily large finite linear relations also annihilating the two affine terms, by imposing zero sum and zero first moment on their coefficients. After division by \(c(z)R_\nu(z)\) the relations involve two families of rational fractions in \(z\), with fixed, nonzero meromorphic multiplier \(c(z')R_\nu(z')/(c(z)R_\nu(z))\) on the second. If this multiplier is not rational, both families in each relation must separately vanish. If it is rational, remove the finitely many shifts hitting its zeros and poles. The two sets of simple poles \(-k\lambda\) and \(2z_0-k\lambda\) are disjoint; taking residues in the remaining rational relation kills each coefficient. This proves the asserted infinite dimension and in particular that the principal \(H_*\) has some nonzero odd Puiseux coefficient at \(\alpha\).

For coefficient nonvanishing it is enough to use these local expansions. Singularity transfer on the slit disk gives \(h_{2n}/D^{2n}\) a complete asymptotic expansion in decreasing half-integer nonintegral powers of \(n\); its first coefficient is nonzero since the odd part just exhibited is nonzero. The nonanalytic Puiseux powers of \(Z,J,J\log F\) at \(\alpha\) likewise have half-integer nonintegral exponents. Their two coefficient products \(Z_nj_n/D^{2n}\) and \((4n-1)Z_nl_n/D^{2n}\) therefore have expansions in integral powers of \(n\), allowing an identically zero expansion. The largest exponent with nonzero coefficient in the combined expansion cannot cancel across these two classes. There is only one dominant singularity for the source coefficient asymptotics, so \(S_n\sim c D^{2n}n^\beta\) for some nonzero complex \(c\) and real \(\beta\). This proves the first conclusion. The transfer used here is the Hankel-contour coefficient theorem of Flajolet–Odlyzko, *Singularity Analysis of Generating Functions*, SIAM J. Discrete Math. **3** (1990), 216–240, DOI 10.1137/0403019.

For the linear differential assertion write \(\odot\) for termwise multiplication of series and \(M\) for a small positive loop around \(\tau\). The full generating function, including its harmless constant, is
\[
 \tfrac12(H_*(\sqrt t)+H_*(-\sqrt t))-2 Z\odot J
 -2(4t\partial_t-1)(Z\odot(J\log F)).
\]
The local contributions of both complete Hadamard terms satisfy \((M-1)^2=0\). Here is an integral verification. For \(C=J,J\log F\),
\[
 (4t\partial_t-1)(Z\odot C)(t)
   =-\frac1\pi\int_0^{Dt}\frac{C(v)\,dv}{\sqrt{v(Dt-v)}},
\]
by the elementary beta integral for \(\binom{2n}{n}/4^n\). Put \(\delta=1-D^2t\). Split the real path at a fixed point just short of \(\alpha\); the first part extends holomorphically in small \(\delta\). With \(x=1-Dv\), the remaining integral is a constant times
\(\int_\delta^\epsilon (A(x)+x^{-1/2}B(x))(x-\delta)^{-1/2}dx\), where \(A,B\) are holomorphic through \(|x|\le2\epsilon\) and the factor \(1/\sqrt{v}\) has been absorbed. The substitution \(y=\sqrt{x-\delta}\) makes the \(A\)-part holomorphic in \(\delta\). For the coefficient of \(x^j\) in \(B\) the integral is \(I_j=\int_\delta^\epsilon x^{j-1/2}(x-\delta)^{-1/2}dx\). Direct integration gives
\[
 I_0=2\log(\sqrt\epsilon+\sqrt{\epsilon-\delta})-\log\delta,\qquad
 I_j=\epsilon^{j-1/2}\sqrt{\epsilon-\delta}/j+
                     (1-1/(2j))\,\delta I_{j-1}\quad(j\ge1).
\]
The recurrence follows on differentiating \(x^{j-1/2}\sqrt{x-\delta}\). On \(|\delta|<\epsilon/2\) it bounds the holomorphic parts by \(O(\epsilon^j)\) and the logarithmic multipliers by \(|\delta|^j\) times a fixed constant. Thus the series with the \(B\)-coefficients converges normally in both parts. This proves that the principal Abel transforms on the right are holomorphic plus holomorphic times \(\log\delta\). The first-order operator on the left is ordinary at \(\tau\); its local primitives have the same form, by integrating the analytic multiplier of \(\log\delta\) from zero before integration by parts. This proves the desired double variation by an explicit contour germ; no assumption about the monodromy of global continuations of the Hadamard factors is required. The negative-square-root branch of \(H_*\) is regular at \(\tau\); the positive-square-root branch undergoes the reflection just considered. Therefore \((M-1)^2\) of the displayed complete series is exactly \(K(z)-K(z')\) near the branch, up to the choice of orientation of this difference. A function satisfying a linear differential equation of finite order over \(\mathbb C(t)\) has all its continuations in one finite-dimensional solution space at any common regular point. The infinite family above gives the contradiction.

## Exact ordinary valuations

All the underlying old algebraic germs at \(s=0\), including the three products with the initial powers of \(x,y\), have coefficients integral away from a fixed finite set after multiplication by a fixed good unit at the other primes. One can equally use their smooth integral defining cover at the chosen branch or Eisenstein's denominator theorem for algebraic series. Fix a sufficiently large rational prime \(\ell\equiv5\bmod8\) and one place over it. Put \(m=(\ell-1)/4\), an odd integer, and normalize \(v(\ell)=1\). The series \(Z\) is integral. If \(\ell^a\mid 4k-1\), the residue of \(k\) modulo \(\ell^a\) equals \((3\ell^a+1)/4\). Its lowest digit is \((3\ell+1)/4\) and its remaining \(a-1\) digits are \(3(\ell-1)/4\). Doubling these digits gives at least \(a\) carries, so \(\binom{2k}{k}\) cancels the denominator. Thus the two numerators \(N_H=F H_*\) and \(N_J=FJ\) are integral at \(\ell\). Write \(e=\operatorname{ord}_s N_H\); this is finite by the reflected difference argument, and its leading coefficient is a unit outside a fixed finite set.

Adjoin an element \(\varpi\) of valuation \(1/m\). If the coefficient of \(s^i\) in \(F\) has denominator divisible by \(\ell^a\), then \(i\ge(\ell^a-1)/4\ge a m\). The latter inequality is strict for \(a>1\). The coefficient at \(i=m\) has valuation exactly \(-1\), since \(2m<\ell\). In the integral series ring this proves
\[
 F(\varpi t)\equiv1+b t^m,\qquad
 \varpi^{-e}H_*(\varpi t)\equiv c\,t^e/(1+b t^m)
                  \pmod{\mathfrak m},
\]
with \(b,c\) units. Consequently \(v(h_{2n})=-(2n-e)/m\) whenever \(2n\ge e,\ 2n\equiv e\bmod m\). For the other components \(v(j_n)\ge-n/m\). Expanding \(\log F(\varpi t)\) as \(\log(1+(F(\varpi t)-1))\), whose inner argument has zero constant term, gives \(v(l_n)\ge -n/m-\lfloor\log_\ell n\rfloor\). This estimate concerns the actual formal logarithm and permits all divisors in its expansion. Thus
\[
 v(S_n)=-\frac{2n-e}{m}\quad\hbox{if}\quad
 2n\equiv e\bmod m,\qquad (n-e)/m>\lfloor\log_\ell n\rfloor .
\]
This is independent of the place over each allowable \(\ell\). For example, for any finite collection with \((m,2e-1)=1\), the Chinese remainder theorem and Dirichlet's theorem supply unbounded study prime indices \(p=4n-1\) realizing all these auxiliary ordinary valuations: take \(p\equiv 2e-1\bmod\operatorname{lcm}(m)\), \(p\equiv3\bmod4\).

For the remaining sufficiently large split primes \(\ell\equiv1\bmod8\), \(m=(\ell-1)/4\) is even. All preceding integrality and initial-form calculations apply. If \(e\) is even, choose even \(2n\equiv e\bmod m\), obtaining the same exact value. If \(e\) is odd, choose \(b=\varpi^m F_m\) exactly and compute the even part one uniformizer deeper. Write \(c=N_{H,e}\), \(c'=N_{H,e+1}\); these coefficients are fixed and \(c\) is a unit. Uniformly as a coefficientwise congruence,
\[
 F(\varpi t)=1+b t^m+\varpi F_1 t\pmod{\varpi^2}.
\]
Indeed a negative coefficient valuation reaching weighted degree \(0\) or \(1\) can only use \(i=m\): all \(i\) with \(\ell\mid 4i+1\) lie in its single residue class, and \(i\ge(\ell^a-1)/4>am+1\) if \(a\ge2\). The \(i=1\) coefficient is \(F_1=D/10\), a unit after the fixed exclusions. Writing \(B(t)=1+b t^m\), the leading term \(\varpi^e c t^e/B(t)\) is purely odd. The even part divided by \(\varpi^{e+1}\) reduces to
\[
 t^{e+1}\{c'/B(t)-cF_1/B(t)^2\}.
\]
At \(2n=e+1+km\) this reads \((-b)^k(c'-(k+1)cF_1)\). At most one congruence class of \(k\bmod\ell\) is excluded. For all other \(k\) beyond the same strict separation from the logarithmic remainder, \(v(S_n)=-k\). This covers both congruence classes of ordinary primes even when the leading coefficient has odd index. For the lower bound on the rational common denominator one may fix one place over each rational prime.

For each split \(\ell\le N/2\) outside the fixed exclusions choose \(N-O(m)<n\le N\) in its respective class. For the odd \(e\), even \(m\) case use the largest two possible consecutive \(k\)'s; the loss in \(n\) is at most \(m\). The strict inequality separating the logarithmic remainder is uniform: if \(\ell>\sqrt N\), the log is at most two and \(N/m\ge8\); if \(\ell\le\sqrt N\), then \(N/m\gg\sqrt N\). Therefore
\[
 \log L_N\ \ge\
 \sum_{\substack{\ell\le N/2\\\ell\equiv1\ (4)}}'
        \big(8N/(\ell-1)-O(1)\big)\log\ell
               =4N\log N+O(N).
\]
Here \(\sum_{\ell\le x,\ \ell\equiv1\ (4)}\log\ell/(\ell-1)=\tfrac12\log x+O(1)\) follows by partial summation from the fixed-modulus prime number theorem with its classical error term.

For the upper bound put \(M_\ell=(\ell-1)/4\) at split primes and \(M_\ell=(\ell^2-1)/4\) at inert primes. At any sufficiently large good \(\ell\) we have
\[
                       v_\ell(F_i)\ge -i/M_\ell .
\]
The split case was proved above. At an inert \(\ell\), if \(a=v_\ell(4i+1)\ge1\) then \(i\bmod\ell=(3\ell-1)/4\), and doubling the units digit produces a carry. Thus at \(a=1\) the binomial cancels the denominator. For \(a\ge2\) the loss is at most \(a-1\), and \(4i\ge\ell^a-1\ge(a-1)(\ell^2-1)\). In a ramified extension choose \(v(\varpi)=1/M_\ell\). The rescaled \(F(\varpi t)\) and its reciprocal are integral. All old algebraic germs in the definitions of \(J,H_*\) are integral at good \(\ell\), and \(Z_i\) for \(i\le2N\) loses at most \(\lfloor\log_\ell(8N+1)\rfloor\) digits. The number of \(Z\) factors in any term is at most two. The formal logarithm of \(F(\varpi t)\) loses at most a further \(\lfloor\log_\ell(2N)\rfloor\) digits in these degrees. Consequently, at every place above such \(\ell\),
\[
 -v(S_n)\le 2N/M_\ell+C\lfloor\log_\ell(8N+1)\rfloor,\qquad 1\le n\le N
\]
for an absolute \(C\). At \(\ell>8N+1\) every actual coefficient used in degrees at most \(2N\) is integral by its defining series. For the finitely many excluded primes a fixed exponential rescaling makes the old algebraic germ coefficients integral, and the explicit \(F,Z,\log F\) lose at most \(O(N)\) digits by formal inversion and the logarithm formula. Summing the split bound to \(8N+1\) gives \(4N\log N+O(N)\). The inert sum is \(O(N)\) by convergence of \(\sum_\ell\log\ell/(\ell^2-1)\); the logarithmic losses contribute \(O(N)\) by \(\pi(8N+1)\log(8N+1)=O(N)\). This proves the matching upper bound, including simultaneous denominators at all coefficient embeddings. A fixed rational rescaling of the argument changes the budget by \(O(N)\). The specified original reading still requires a nonzero reduction at the moving inert prime \(4n-1\).

## Exact leading asymptotic for the same complete sequence

Use the normalization of *The Witt polynomial parts and a fixed sequence for the original second mixed digit*. For each original row \(d=137,219\), let \(D=d^2\) and let the fixed coefficients \(h_n,j_n,l_n,Z_n\) be those of that manuscript. Then the **complete** sequence satisfies
\[
 S_n=h_{2n}-2Z_n\bigl(j_n+(4n-1)l_n\bigr)
     =D^{2n}\left(\frac{C_d}{\sqrt n}+O_d(1/n)\right),\qquad C_d\ne0.
\]
In particular its reduction at the study prime \(p=4n-1\) has a nonzero characteristic-zero representative for every sufficiently large \(n\). Its reduction can still vanish. The constant below uses the real complex embedding of the chosen CM period and the actual marked old lift.

### An old toric sum at a specified division point

Write \(f=8d\), \(b=2(1-i)\), \(U=(f\bar b)^{-1}\), \(z_0=\Omega_d/2\), \(w_0=d^{-1/2}\), and \(\alpha=D^{-1}\). On the real inverse-integral branch \(w=x^{-1/2}\), \(w(z_0)=w_0\) and \(s=w^4=\alpha\). Indeed the first positive square-lattice half period has \(x=d,y=0\). For \(Q_c=\Omega_dc/f\), \(c\in(\mathbb Z[i]/f)^\times\), put \(a_c=\overline{\varepsilon(c)}/(4f)\), where \(\psi_d((c))=\varepsilon(c)c\). Keep the actual weighted Kronecker sum. Its finite Fourier exchange in R303 gives
\[
 A_*(z_0)=\sum_c a_c\phi_{Q_c}(z_0)=B_a(Uz_0).
\]
There is no free phase in this normalization. On the original curve \(B_a(P)=\sum_c a_c(\zeta(P+Q_c)-\bar Q_c/\mathcal A)\), with \(\mathcal A=\Omega_d^2/\pi\). The simple poles at the distinct \(-Q_c\) have nonzero residues \(a_c\), and there are exactly \(\Phi(f)=|(\mathbb Z[i]/f)^\times|\) of them. Since \(\sum_c a_c=0\), \(B_a\) is elliptic. At a torsion point away from those poles it equals \(\sum_c a_c E^*(P+Q_c)\), where \(E^*(P)=\zeta(P)-\bar P/\mathcal A\).

Take \(P=Uz_0=\Omega_d/(2f\bar b)\). It is primitive of exact Gaussian modulus \(\mathfrak m=(2f\bar b)\). For each \(h\in(\mathbb Z[i]/\mathfrak m)^\times\) with \(\varepsilon(h)=1\), choose a representative coprime to the conductor. CM reciprocity at the ideal generated by that representative sends \(P\) to \([h]P\), or gives the inverse action with the reciprocal Artin convention. The same automorphism acts as \([h]\) on the \(f\)-torsion. The full marking weights are fixed by reindexing since \(a_{hc}=a_c\). At torsion, \(E^*\) is Galois-equivariant over \(K=\mathbb Q(i)\). Concretely, for \(R\) of order \(m>2\), iterate the addition formula from \(R\) to \((m-1)R=-R\), using the tangent for \(R+R\); all subsequent chords up to and including \((m-2)R+R\) are defined. This gives \(mE^*(R)\) as a rational expression in coordinates over \(K\). At nonzero points of order two \(E^*=0\) by oddness. Thus \(B_a(P)=0\) would force \(B_a([h]P)=0\) for all such \(h\). The Gaussian units map bijectively to \(\mu_4\) under \(\varepsilon\), so their kernel upstairs has size \(\Phi(\mathfrak m)/4\). The two moduli have identical prime support; \(N(2\bar b)=32\), hence this size is \(8\Phi(f)\). All points \([h]P\) are distinct and avoid the old poles by their exact order. The number of zeros of a nonzero elliptic function, counted with multiplicity, equals the total pole order. It follows that
\[
 A_0:=A_*(z_0)\ne0.
\]

### The dominant singularity

Let \(F_0=z_0/w_0\), \(\zeta_0=\zeta(z_0)\), \(S_0=\sum_Qa_Qs_Q(z_0)\phi_Q(z_0)\), and \(X_0=\sum_Qa_Qx_Q\phi_Q(z_0)\), retaining the chosen lift. The three numbers \(A_0,S_0,X_0\) are algebraic. Indeed the \(\phi_Q\) have finite-order deck character and are the normalized algebraic functions on \(\mathbb C/(f\Lambda)\) of R303; evaluation at the specified half period on this cover is evaluation at a torsion point. Equivalently \(\phi_Q^f\) is the normalized rational function on \(E\) with divisor \(f[-Q]-f[O]\), whose leading Laurent coefficient at \(O\) is one in the algebraic parameter. There is no pole at \(z_0\) in any of the above values.

Now \(Z(z_0)=w_0\zeta_0\), \(B_*/\sqrt{1-Ds}=-w^{-3}\sum a_Qs_Q\phi_Q\), and \(C_*=w^{-2}\sum a_Q x_Q\phi_Q\). In the formula for \(H_*\), its numerator at \(\alpha\) is
\[
 N_0=A_0(w_0^2\zeta_0^2+1)+2w_0^2\zeta_0 S_0+2w_0^2 X_0 .
\]
This is a quadratic polynomial in \(\zeta_0\) with algebraic coefficients and nonzero leading coefficient. At this half period \(E^*(z_0)=0\) by oddness, so \(\zeta_0=\pi/(2\Omega_d)\). Chudnovsky's algebraic independence of the nonzero period of an algebraic CM elliptic curve and \(\pi\) gives transcendence of \(\zeta_0\). In particular \(N_0\ne0\). See G. V. Chudnovsky, *Algebraic independence of values of exponential and elliptic functions*, ICM Helsinki 1978, vol. 1, §2A, Corollary 2, p.343, https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1978.1/ICM1978.1.ocr.pdf#page=343 .

Put \(\Delta=1-Ds\). On the principal branch \(F(s)=\int_0^1(1-Dsu^4)^{-1/2}du\) has positive real part for \(|s|\le\alpha\), including its integrable limit at \(\alpha\). The four germs \(H_*,J,J\log F,Z\) have no other singularity on that circle. In fact the nonzero finite branch values of \(s=1/x^2\) on the square elliptic curve consist just of \(\alpha\); the old cover is étale, and the pole of \(s_Q\) over \(-Q\) cancels against the zero of \(\phi_Q\). The lifts of \(O\), at which the \(\phi_Q\) can have poles, lie over \(s=0\), where the specified principal germs are regular by the old coefficient formulas. These observations and compactness give analytic extension to a slightly larger disk indented at \(\alpha\). The local expansions in \(\sqrt{\Delta}\) converge there. The leading term of \(H_*\) is \((N_0/F_0)\Delta^{-1/2}\), whereas \(J\) and \(J\log F\) have at worst an inverse square root and \(Z\) has a finite limit. Singularity analysis gives
\[
 h_{2n}=\frac{N_0D^{2n}}{F_0\sqrt{2\pi n}}+O(D^{2n}n^{-3/2}),\quad
 j_n,l_n=O(D^n n^{-1/2}),\quad Z_n=O(D^n n^{-3/2}).
\]
For the last bound one can also use the exact central-binomial formula for \(Z_n\). Analytic terms at the branch value make no contribution to these algebraic orders; the transfer formula follows from P. Flajolet and A. Odlyzko, *Singularity analysis of generating functions*, SIAM J. Discrete Math. 3 (1990), 216–240, https://doi.org/10.1137/0403019 . Substitution proves the theorem with \(C_d=N_0/(F_0\sqrt{2\pi})\). The old residue result gives \(2K_{2p,3}\equiv S_n\bmod p\) at \(p=4n-1\). An estimate of the \(p\)-adic valuation of this nonzero algebraic number is still required to prove nonvanishing of the digit for infinitely many study primes.

## Source, review and the remaining original quantifier

The fixed sequence is exactly the one in [R305](R57-three-hundred-fifth-supplement-the-witt-polynomial-parts-and-a-fixed-sequence-for-the-original-second-mixed-digit.md), mathematical commit 4ca6e88d552ce8c21d855b55e2603dba2dddc2ce. The complete finite Fourier exchange and its fixed phase are from [R303](R57-three-hundred-third-supplement-the-second-original-mixed-reading-as-a-global-two-point-residue.md), mathematical/main commit f1e48fd75a79d6d7c450b8f892213fb329a0c8cd. These previously registered conclusions are used as stated.

Root read the complete 15,708-byte monodromy and denominator proof (SHA256 477a4642b54e75aebdae65e536f820bd136986e4b1d2e5dfc5f8b0fa6c44c77c), checking the full Hadamard contribution by the explicit Abel integral, the even and odd initial-form cases at both classes of ordinary primes, the inert square-sized slope and the uniform error in the common-denominator sum. Root also read the complete 6,513-byte sharp-asymptotic proof (SHA256 e64fb0239b1c4bdedcfa25f3cb270ac22837250be7cb39ac162b174f30f5d6fd), checking the actual old Galois orbit, algebraicity on the cover, the quadratic leading numerator and the remaining coefficient estimates. original_cycle, literature_audit and global_review supplied and cross-checked these arguments. For the accepted transcendence input, root read Chudnovsky's ICM 1978 primary text, §2A, specifically Theorem 1 and Corollary 2 at printed p.343; no later unaccepted transcendence claim is used.

All conclusions concern this actual complete characteristic-zero sequence, rather than a separately chosen numerator or a dropped correction. They do not assert that its integral value at the moving inert study prime is a unit. R305 supplies a congruence, not an exact characteristic-zero equality with a central Taylor derivative of the original Rubin function. A nonzero finite difference of a nonzero analytic function does not bound its order at the center: for example a multiple of Z^4 has nonzero second forward difference and zero second Taylor coefficient. Thus neither eventual nonzero characteristic-zero coefficients nor the exact ordinary-prime denominator asymptotic proves finiteness of any new original usual primary group. The infinite-prime nonzero reduction, or the independent original central-order bound in R306, remains to be proved.
