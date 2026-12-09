# Two fixed single-disk series for the original first moments and their common native formal group

Let \(K=\mathbf Q(i)\), \(S=\{2,3,73,137\}\), \(a=\chi_{137}\circ N,\ c=\chi_{73}\circ N,\ \theta=\delta_{-3}^{-1},\ e=\lambda\theta\) for \(\lambda=a,c\). We use the rational quaternionic vector \(v\) of R195 for \(E':y^2=x^3+3x\), with its actual simultaneous right invariance by \(j_S\) and the nonzero products of the old toric functionals at \(\theta,a\theta,c\theta\). We use the original \(12\)-unit order of discriminant three, the full old unit torus \(H\), the same \(w_{e,s}(x)=w_e(xs)\) and the actual first and second coefficients \(A_{\lambda,s,t},B_{\lambda,s,t}\) in R201 (2). At \(p=\pi\bar\pi\) choose the primary generator \(\pi\) at the selected embedding, and set \(\gamma=\pi\bmod M,\ \alpha=\bar\pi\theta(\bar{\mathfrak p}),\ \beta=p/\alpha,\ \ell=\log(1+p)\). Write \(D_\lambda=\Theta_\lambda'(0)\) in the orientation of R195, \(\epsilon_{\rm loc}=-1,\ d_a=1,\ d_c=-1\). All assertions for ordinary \(p\) are for sufficiently large split rational primes, at either choice of embedding, unless a narrower set is explicitly given. The original implication from \(D_\lambda\ne0\) to finiteness of the usual primary group of \(E_{137}\) or \(E_{219}\), respectively, is R195 (1)–(2), with the ordinary range in R192–193.

**Recovering each full original derivative from a single unshifted rational sequence.** The order and full compact level can be enlarged at the fixed old places as in R196. Define on its definite weight-two function space
\[
 v_s(g)=\frac1{12}\sum_{u\in\mathcal O^\times}v(s^{-1}u g).
\]
Here finite functions use the class-number-one coordinate in the old compact group; the summation projects a left compact translate to the actual left equivariance condition. In particular \(v_1=v\). Let \(P\) be the rational good-Hecke projector there to the full \(\pi'=\mathrm{JL}(E')\)-packet. At weight two the Hecke algebra is semisimple and good eigenvalues distinguish the packets, so it comes from a polynomial in finitely many good operators. Its denominators are fixed once. For the character \(g=e\) or \(e^{-1}\) let \(L_{g,\nu}\) be the product of the local old toric forms on this packet with finite vertical character \(\nu\), normalized by the same unitary induced models and the same fixed spherical vectors as in R195. Set
\[
 R_{g,s}(T)=L_{g,\nu}(P v_s)/L_{g,\nu}(v),\qquad
 \rho_{g,s}=R_{g,s}(0).
\]
The definition denotes the germ around the trivial character and uses no division by a zero central value. In detail the nonsplit compact old factors are fixed, since an unramified pro-\(p\) character of a nonsplit projective torus is trivial. Each split old form on the fixed old space is a finite Laurent polynomial in the unramified character \(X=(1+T)^{b_l}\) plus two geometric tails with denominators \(1-rX^{\pm1}\), \(|r|_\infty=l^{-1/2}\), by integrating on the open flag orbit, as in R195 (6)–(7). They have fixed algebraic coefficients. Their denominator at \(X=1\) is nonzero. The product on \(v\), extended linearly when \(v\) is not pure, is nonzero there by the actual choice of \(v\); for \(g=e^{-1}\) conjugate the torus by the same \(j_S\), which fixes \(v\). Thus the quotients are integral bounded series outside a fixed finite set and \(\rho_{g,s}\) is in one fixed number field, independent of the study prime. In particular \(\rho_{g,1}=1\). Global multiplicity one factors the toric integration functional on the old vectors as the local product times a scalar *common to all of them*, including when the scalar is zero. Apply this after the same ordinary regularization at \(p\), cross multiply at every sufficiently deep finite character and use Weierstrass preparation. It gives
\[
 \Theta_g(Pv_s)=R_{g,s}(T)\Theta_g(v).
\]
The mass of the latter series is zero for each original target and its inverse. Its first derivative is \(D_\lambda\) for \(e\), \(-D_\lambda\) for \(e^{-1}\), by R195 (4) for the actual \(j_S\)-invariant \(v\). No such invariance is assumed for \(v_s\).

Here are the finite-precision equations used to separate the two endpoints. Put \(p-1\mid t,\ h=1+v_p(t),\ s'=\bar\gamma\bar s\) in the old projective torus, and
\[
 C_{\lambda,p}=\frac{24\epsilon_{\rm loc}\alpha^2}{d_\lambda(\alpha-\beta)E_{\lambda,p}},
 \qquad E_{\lambda,p}=1-j_{\lambda,+}/\alpha ,
\]
where \(j_{a,+}=e(\bar{\mathfrak p})^{-1},\ j_{c,+}=e(\mathfrak p)^{-1}\). The latter and \(C_{\lambda,p}\) are units as in R201. Write \(\widetilde A_s=A_{\lambda,s,t}/(t\ell),\ \widetilde B_s=B_{\lambda,s,t}/(t\ell)\); all of these are integral by the single-depletion test in R201. Then
\[
 \alpha\widetilde A_s+\widetilde B_{\gamma s}
     \equiv C_{\lambda,p}\rho_{e,s}D_\lambda,\qquad
 \widetilde A_s+\alpha\widetilde B_{\gamma s}
     \equiv C_{\lambda,p}\rho_{e^{-1},s'}D_\lambda\pmod {p^h}.       \tag{1}
\]
For the first equality, repeat R201 (4)–(9) with its *entire* first physical weight shifted by \(s\), so the second weight uses \(\gamma s\). In the weight-two endpoint of its rank-one norm shell the slope depends only on the image line. Thus averaging all twelve right generators replaces \(w_e(xus)\) there by the toric weight of \(v_s\); the missing-first-column generators are reattached before doing this average by the same \(y\mapsto y\pi\) calculation as in R201 (4). On a term with central content \(p^j,\ j<r\), this is done on its residual primitive shell after the \(p^j\) signed lifts, and for \(j\ge r\) the full centered slope sum is zero. Equivalently the entire raw norm-\(n\) Hecke value after the average is \(T_n v_s\); its selected full packet is \(T_nP v_s\). No right invariance of the polynomial \(E_1^t\) is invoked. The two log-to-power Euler computations of R201 concern the two physical charts *before* the weight-two specialization, and only multiply the corresponding old unit arguments, so remain valid for these new labels. At the original moduli the unregularized weight-two old Hilbert comparison is tested by the same full isotypic projector; the finite (a_1 P) factor equals the operation of the good Brandt projector on the vector. An arbitrary \(v_s\) may have a non-real raw first coordinate sum but the centered sum-to-ordinary formula (1) of R201 is linear and its target mass is zero. In its finite factor \(A=\alpha\bar\pi^t\) one has \(\bar\pi^{t}\equiv1\bmod p^h,\ A-\beta\pi^t\equiv\alpha\bmod p^h\); the terms \(R_t=(\pi/\bar\pi)^t\) have valuation \(t\ge2h\). The finite factor at the shifted center is the displayed constant modulo \(p^h\), just as obtained in R201 (10) at the unshifted center.

For the second congruence use the inverse character at \(s'\) and its opposite end. In the \(a\) case its original two terms are \(3^{-t}\bar B_{\lambda,s',t},\bar A_{\lambda,\gamma s',t}\); in the \(c\) case they are \(\bar B_{\lambda,s',t},3^t\bar A_{\lambda,\gamma s',t}\). This is the two actual column identity of R201 (12) before application of the period functional. Conjugating coefficients replaces the old residue by its conjugate and \(\gamma\bar\gamma=p\) is central. Since every term has already been divided integrally by \(t\ell\), the factors \(3^{\pm t}\equiv1\bmod p^h\) may be removed at this stage. The derivative sign and \(d_\lambda\) both reverse on the opposite end and the displayed \(E_{\lambda,p}\) is unchanged. This proves (1). The determinant \(\alpha^2-1\) is a unit: \(\alpha\bmod p=a_p(E')\) is even, its absolute value is at most \(2\sqrt p<p-1\), and cannot be either sign modulo \(p\). It follows that
\[
 \widetilde A_s\equiv C_{\lambda,p}
 \frac{\alpha\rho_{e,s}-\rho_{e^{-1},s'}}{\alpha^2-1}D_\lambda
                      \pmod{p^h}.                                    \tag{2}
\]
At \(s=1\), the numerator of this finite factor is \(\alpha-\rho_{e^{-1},\bar\gamma}\). It is a nonzero algebraic number at every sufficiently large \(p\), because \(\rho\) runs through a fixed finite set and \(|\alpha|_\infty=\sqrt p\). Its valuation need not be zero. In particular \(D_\lambda=0\) if and only if \(v_\pi(A_{\lambda,1,(p-1)p^j})-1-j\longrightarrow+\infty\). Under this vanishing (1) moreover gives \(v_\pi A_{\lambda,s,t},v_\pi B_{\lambda,s,t}\ge2h\) for *every* actual old \(s\). All assertions here are for the individual original one-sided \(D_\lambda\), not a choice of auxiliary right Fourier character.

**Nonzero sections at the two specified unshifted disks.** We prove this for the actual \(v\); a choice of different right toric vectors is unnecessary. Restrict here to \(8\mid t\), which suffices to prove that each original series is nonzero. Apply the compact Brandt calculation R196 (2) with the representation \(\operatorname{Sym}^t(\mathbf C^2)\), the very same unitary norm-normalized matrix with first column \((X,-\sqrt3\bar Y)^t/\sqrt{Nx}\) (here the superscript on the column means transpose), and unit vectors \(H^\pm=e_{1,2}^t\). On chart one the *right* vector is \(H^+\) in both cases. The left vector is \(H^+\) for \(a\) and \(H^-\) for \(c\). The scalar on their respective polynomials is \(k_a(t)=1,\ k_c(t)=(-\sqrt3)^{-t}\). Thus for an individual compact type \(\tau\) and any old character \(\mu\) the actual coefficient is
\[
 Z_{\lambda,s,t}(z_\tau,\mu)=
 \frac{12|H|k_\lambda(t)}{\dim\tau}
 \langle W_{t,\tau}e_\mu z_\tau,H^{d_\lambda}\rangle
 \langle H^+,W_{t,\tau}\tau(s)\xi_\tau\rangle.                        \tag{3}
\]
In this display the two indicated bra–ket conventions are the linear-in-the-first-argument conventions of R196. Here \(e_\mu=|H|^{-1}\sum\mu(h)\tau(h)\), \(\xi_\tau=W_{0,\tau}^*(1)\), and a common isometric adelic inclusion at weight \(t+2\) induces all \(W_{t,\tau}\) by evaluation at the identity. In particular \(\|\xi_\tau\|^2=\dim\tau\); the twelve actual generators, not an approximate mass, give the displayed factor. Indeed applying the complete good Hecke idempotent in the Hom between \(\tau\) and \(\operatorname{Sym}^t\) projects to the line generated by \(W_{t,\tau}\); its Hilbert–Schmidt norm squared is \(\dim\tau\) by compact orthogonality and isometry. The identity Hecke coefficient averages over all twelve norm-one units as in R196. Summing (3) over \(\tau\) at \(s=1,z=v,\mu=e\) gives *exactly* \(A_{\lambda,1,t}\). Factors \(k_c(t)\) will occur on both sides of every comparison.

For clarity this compact realization belongs to \(\mathrm{AI}(\psi_1\theta z^t)\). Its unitary inducing character differs from that of \(E'\) by \((z/\bar z)^{t/2}\) on principal ideals, trivial on Gaussian units and at \(1+i\) for \(8\mid t\). At 3 it is unramified and trivial on the rational uniformizer. At 2 the compact type is multiplicity-free by Hansen's theorem for a supercuspidal of conductor exponent five as in R196; the computation for this very \(E'\) is in the local appendix there. At 3 the two conjugate quartic residue lines occur once. At \(l=73,137\) the representation here is unramified principal series. In its normalized compact model the fixed principal-level-\(l^n\) space \(V_n\) is the permutation representation on \(\mathbf P^1(\mathbf Z/l^n)\) (level zero means constants). Its commuting algebra has dimension \(n+1\) by the lower-left-coordinate valuation in Borel double cosets. From \(V_{n-1}\subsetneq V_n\) it follows inductively that each new complement is irreducible with multiplicity one. These identifications use the same compact inner product for all \(t\); arbitrary decomposition of \(v\) into restricted tensors causes no difficulty.

For the left functional in (3), the archimedean toric character must cancel the actual weight \(+t\) or \(-t\) on the Gaussian circle. More explicitly, the full adelic scalar is \(\langle\rho_t(g_\infty)^{-1}F_t(g_f),H^\pm\rangle\), so on \(u_\infty\) it has weight \(u^{\mp t}\). The compensating idele character has archimedean value \(u^{\pm t}\), that is, ideal character \(\mu\zeta_t^{\mp1}\). In ideal conventions, let \(\zeta_t((z))=(z/\bar z)^{t/2}\), so that the unitarized inducing Hecke character is \(\psi^u\zeta_t\), where \(\psi^u=\psi/N^{1/2}\). On passage to the conjugate ideal in the second Hecke factor the possible pairs have exponents \(1+\delta,1-\delta\) in \(\zeta_t\), with \(\delta=+1\) or \(-1\) for the two left lines. With \(H^+\) and \(\mu=a\theta\) the *moving* factor is \(\psi_1\theta\mu^{-1}\zeta_t^2=\psi_1a\zeta_t^2\), and the fixed one is \(\psi_1\theta\mu=\psi_1a\kappa\). With \(H^-\) and \(\mu=c\theta\) the moving factor is \(\psi_1\theta\mu\zeta_t^2=\psi_1c\kappa\zeta_t^2\), and the fixed one is \(\psi_1\theta\mu^{-1}=\psi_1c\). These are also exactly the surviving pure-end signs in the original R201 fixed triple calculation: the opposite sign would contain a *fixed* \(E_{137}\) or \(E_{219}\). The reference \(\mu_0=\theta\) is used at the *same* archimedean sign in each row; its fixed and moving base characters are \(\psi_1,\psi_1\kappa\) in one order or the other. Thus the four fixed central factors are among \(E_1,E_3,E_{73},E_{411}\) and are nonzero by R195's explicit Tunnell counts. The moving factors have fixed conductor and unbounded infinity type. Their root numbers remain positive for \(8\mid t\): the finite quotient on the conjugation-stable conductor times the different contributes only a power of the Gaussian eighth-root phase, trivial at these weights, and the infinity epsilon ratio is one. Greenberg's bounded-conductor critical-value theorem (Invent. Math. 79 (1985), Th. 1, pp. 79–81) gives nonvanishing simultaneously for all sufficiently large such \(t\). The same signed archimedean test is a genuine line, the division and dyadic toric spaces are unchanged, and at split places local toric Hom exists. Waldspurger therefore makes the global scalars \(C_{\lambda,e}(t),C_{\lambda,\theta}(t)\) of the left functionals nonzero. More explicitly restriction of the associated global toric integral to each fixed compact vector is \(C_{\lambda,\mu}(t)L_{\lambda,\mu,t}(z)\), with a single scalar for the whole old space by adelic local uniqueness. At \(t=0\) the reference scalar is nonzero, irrespective of the vanishing of the target scalar.

Choose compatible algebraic local normalizations at the fixed bad places. At 2 and 3 the reference character and the target agree locally for the reason in R195 and the varying powers are trivial there at these exponents. Drop a type only when the common local form on it vanishes. At a split \(l\in\{73,137\}\) the reference character is unramified. Its local form at \(t=0\) is nonzero on **every** \(V_n\ominus V_{n-1}\) and on \(V_0\). The spherical value is nonzero. On \(V_1\), the \(l+1\) neighbor translates of the spherical vector have constant plus Steinberg span. If the form killed the latter all values on them would coincide. One of them is a horizontal torus translate of the spherical vector, hence the common value has the spherical value's absolute size. But the sum has eigenvalue \(a_l(E')\) in the same spherical model, with \(|a_l(E')|\le2\sqrt l<l+1\). This excludes equality. For \(n\ge2\) use the difference of indicators of the two nested boxes at a closed flag, with coefficients \(1,-1/l\); this has zero mean on the parent box. Its toric integral is proportional to \(r^{n-1}(r-1/l)/(1-r)\), \(|r|_\infty=l^{-1/2}\); both unit characters match there. Thus in each retained type one may choose a fixed algebraic \(u_\tau\) such that \(L_{\lambda,\theta,0}(u_\tau)\ne0\). The two signed rows may use separate such choices.

At the split old places the archimedean adjustment of the toric character also changes its value on a uniformizer. The local integral on the open flag is still a fixed Laurent rational function of \(z_l(t)=(\lambda_l/\bar\lambda_l)^{t/2}\) for a Gaussian prime above \(l\). This includes both the changing inducing characters and the changing toric uniformizer values, possibly with exponent zero or \(\pm2\); the two annular tails have absolute ratio \(l^{-1/2}\). No weight-dependent local scalar is pulled out separately for each \(\tau\). Outside finitely many old denominators and when \(2(p-1)\mid t\), these rational functions are congruent to their values at zero modulo \(p\). In particular
\[
 r_\tau(t)=L_{\lambda,e,t}(v_\tau)/L_{\lambda,\theta,t}(u_\tau)
                      \equiv r_\tau(0)\pmod p .
\]
At those same indices all denominators are nonzero. Equating the two type factorizations in (3) gives, with a *common nonzero* \(C_{\lambda,e}(t)/C_{\lambda,\theta}(t)\),
\[
 A_{\lambda,1,t}=\frac{C_{\lambda,e}(t)}{C_{\lambda,\theta}(t)}
                 \sum_\tau r_\tau(t) Z_{\lambda,1,t}(u_\tau,\theta). \tag{4}
\]
The unknown right factors have not been declared nonzero individually. We show next that the displayed sum does not vanish on a fixed progression of weights, using the same integral two-slot calculation as for the target.

**The two actual two-variable theta measures.** Only here write \(\pi_{\rm c}\) for the circle constant. Use the arithmetic period \(\Omega_B\) from the ray of the adjoint denominator G in R201 (11) and the Néron real period \(\Omega\) of \(E_1:y^2=x^3-x\). Their ratio is algebraic by the CM-curve and rational-differential comparison in R179. Define for \(4\mid t\)
\[
 b_t=\frac{(t+1)!\pi_{\rm c}^t}{\Omega_B^{2t+2}}
 L_{\mathfrak f}(\varphi_t^{-1},0),\qquad
 \varphi_t((z))=\bar\varepsilon(z)^2 z^{t+2}\bar z^{-t},\qquad
 b_t/b_0=(\pi_{\rm c}/\Omega_B^2)^t G^{(t)}(0)/G(0).
\]
Here \(\varepsilon\) has the same old deletions as R201 (11), and \(\varepsilon^2\) is real. These are the full adjoint norm factors, with \(b_0\ne0\), by differentiating the same four-associate cell sum. The integral full-ray measure in Bannai–Kobayashi, Duke Mathematical Journal 153 (2010), Theorem 3.11, with exponents \(k=t+2,l=t\), compares \(b_t\) to \(b_0\) as in R179. For \(p-1\mid t\) the avatars on units differ by \((z/\bar z)^t\equiv1\bmod p\). The two Euler corrections at positive \(t\) are units, and at zero they are \(1-\delta\pi/\bar\pi,\ 1-\delta/\bar\pi^2\), with \(\delta=\theta(\bar{\mathfrak p})^2=\pm1\). If the second vanished modulo \(\pi\), then \(\bar\pi\equiv e_0\pmod\pi\) for some \(e_0\in\mu_4\), since the two square roots of either sign lie there. But \(N(\bar\pi-e_0)-p=1-2\Re(\bar\pi\bar e_0)\) is a nonzero odd integer of absolute value smaller than \(p\) for large \(p\). The CM formal period is a unit. This proves \(v_\pi b_t=0\) whenever \(p-1\mid t\); no choice of a \(p\)-dependent old period is made.

On the first actual ball of R178 the upper triangular matrix has diagonal \(i(1+u)/(3(1-u)),i\), off-diagonal \(2v/(3(1-u))\). On a fixed Gaussian congruence pair \(x,y\) of a coherent line \(d'\in\{1,3\}\) the summand of R201's numerator is
\[
 \frac{\lambda_j}{1-u}\sum_{x,y} \exp[-\pi_{\rm c}(A Nx+A'Ny)]
 \exp\!\left(\frac{-2\pi_{\rm c}A Nx\,u+2\pi_{\rm c}i B\bar x y\,v}{1-u}\right),
 \quad A=B=2d'/3,\quad A'=2d' .
\]
The algebraic values of \(\lambda_j/(\pi_{\rm c}i)\) use the full residue normalization of R178, including old test and both triangular directions. This applies also to any fixed algebraic congruence test in (4). Use the four reduced unary elliptic sections with variables \(z_1=s_++s_-,z_2=i(s_+-s_-),z_3=w,z_4=iw\), as in R182/R196. Their needed quadratic factor on the product is \(\exp(2\pi_{\rm c}s_+s_-/A)\). For the pure \(u\)-axis differentiate the generating function of Laguerre polynomials:
\[
 \partial_u^n\!\left[(1-u)^{-1}e^{-2\pi_{\rm c}A Nx\,u/(1-u)}\right]_{u=0}
   =n! L_n(2\pi_{\rm c}A Nx)
   =\left(\frac A{2\pi_{\rm c}}\right)^n
      \partial_+^n\partial_-^n
       \exp(2\pi_{\rm c}i(xs_++\bar x s_-)+2\pi_{\rm c}s_+s_-/A)\big|_0 .
\]
This last equality follows by expanding the two linear exponentials and the quadratic one; pairing \(k\) copies of each linear term gives \(\binom nk (-2\pi_{\rm c}A Nx)^k/k!\). For the \(v\)-axis derivative set \(u=0\): the polynomial \((2\pi_{\rm c}iB\bar x y)^n\) is obtained as \((B/(2\pi_{\rm c}i))^n\partial_-^n\partial_w^n\) of the same section with \(s_+=0\). In particular these are the two *actual* directions of each restriction, not a distribution with a third unspecified exponent.

Choose the fixed integral isogeny dilation \(H_0\) of R196 for all these rational progressions. Pullback of the polarizations in the two selected directions gives even symmetric degrees \(2H_0^2/A,2H_0^2/A\) or \(2H_0^2/A,2H_0^2/A'\); evaluate the unused section slots at zero. Their Néron-normalized tensor \(T_{\lambda,j}\) and coefficient \(c_{\lambda,j}=b_0\lambda_j u_j/(C_S G(0))\) are algebraic over one fixed number field. Here \(u_j\) is the unary theta scale of R196, \(u_j\pi_{\rm c}^2/\Omega^2\) algebraic, \(C_S=816/(851\pi_{\rm c})\); the factors are fixed before varying \(n,p\). Outside a fixed finite set each reduced germ on \(\widehat E_1^2\) is integral at ordinary Gaussian places: the reference even symmetric section with unit origin has integral reduced expansion by Bannai–Kobayashi Proposition 2.14; every other fixed section divided by it is a rational function regular at the origin, integral on the same arithmetic neighborhood after finitely many exclusions. Pullback, evaluation of inactive variables and finite linear combinations preserve this integrality. No ordinarity of the separate modular form \(\pi'\) is being used to assert integrality of these sections.

Let \(d'_{a,j}=d'_j,\ d'_{c,j}=d'_j/i\), and \(\kappa_*=(\Omega/\Omega_B)^2/(3H_0^2)\). Define
\[
 h_{\lambda,n}={\bf1}_{4\mid n}\sum_j c_{\lambda,j}(d'_{\lambda,j})^n
            D_1^nD_2^nT_{\lambda,j}(0),\qquad
 H_\lambda(Z)=\sum_{n\ge0}h_{\lambda,n}Z^n/n!.
\]
The two \(D\)'s are invariant Néron derivatives for the selected section slots as above. The actual fixed rational sequences, without their second-chart companions, now satisfy
\[
       \kappa_*^t h_{\lambda,t}=b_t A_{\lambda,1,t}\qquad(4\mid t).           \tag{5}
\]
This includes the central degree: \(h_{\lambda,0}=0\) for the two targets, since the degree-zero Brandt coefficient is \(12|H|\) times the global \(e\)-toric period of \(v\) at its vanishing central value. Alternatively use (3) at \(t=0\), \(\|\xi_\tau\|^2=\dim\tau\). For any fixed algebraic reference input replace the right side by \(b_t Z_{\lambda,1,t}\). The \(n!\)'s are undivided derivatives on both sides of the original norm formula; the extra \(n!\) in the \(u\)-calculation is already contained in the Laguerre derivative. The fourth-characteristic projection defining \(H_\lambda\) makes (5) independent of values of the automorphic projector at unsupported weight indices. R176/R201 on the *same de Rham sections and denominator*, and the fixed period comparison for \(b_t\), give one integer \(D_0\) and \(C\) such that \(D_0^{C(n+1)}h_{\lambda,n}\) is integral at every place and \(|h_{\lambda,n}|_\infty\le C^{n+1}n!\) at each of the finitely many complex embeddings. Indeed the numerators are repeated derivatives by fixed algebraic vector fields in the CM frames; the period change replacing the denominator by \(b_t\) is a single fixed scalar and fixed algebraic scalar to the \(t\)-th power. One cannot justify this all-place assertion just from an ordinary Fourier expansion at \(p\).

Over the completed maximal unramified integer ring \(W_p\) let \(\Omega_p\) be the unit with \(D_\times=\Omega_p D\) for the integral formal trivialization of \(E_1\). The two-slot germ defines a bounded measure \(\mu_j\) on \(\mathbf Z_p^2\), its multiplicative logarithmic moments being \(\Omega_p^{2n}D_1^nD_2^nT_j(0)\). Project the fixed coefficients by linearity and take the one-variable measure
\[
 \nu_\lambda=\frac14\sum_{\epsilon\in\mu_4}\sum_j c_{\lambda,j}
   \big((x_1,x_2)\mapsto \epsilon d'_{\lambda,j}x_1x_2\big)_*\mu_j,\qquad
 \int y^n d\nu_\lambda(y)=\Omega_p^{2n}h_{\lambda,n}.                        \tag{6}
\]
All actual scalars in the pushforwards belong to \(K\), hence to \(\mathbf Z_p^\times\) at every sufficiently large split prime. The \(c_{\lambda,j}\) are coefficients, not exponents. The generally larger-field scalar \(\kappa_*\) was removed *before* defining this measure; it is only a unit in the comparison (5). Thus no splitting in the old coefficient field is being imposed. Write \(N_{\lambda,p}(z)=\int_{\mathbf Z_p^\times}\langle y\rangle^z\,d\nu_\lambda(y)\). Along \(t=(p-1)p^j\) the nonunit integral is divisible by \(p^t\), so (2), (5), (6), and the unit status of \(\kappa_*,\Omega_p,b_t\) give
\[
 N_{\lambda,p}(0)=0,\qquad
 N_{\lambda,p}'(0)=0\quad\Longleftrightarrow\quad D_\lambda=0 .              \tag{7}
\]
Indeed \(N(t)/t\to N'(0)\), and \(v_\pi(\widetilde A_1)\) tends to \(+\infty\) exactly when \(D_\lambda=0\). This proof makes no assertion that an arbitrary unramified unit tends to 1 when raised to these powers. In particular it retains the original weight variable, without increasing the order by a convolution.

To finish the nonvanishing claimed in (4), apply the same construction to each fixed reference tensor and restrict both variables to units at \(t=0\). R182 (4)–(8) expresses its constant, in the fixed scale of (5), as
\[
 P_{\lambda,\tau,\mathfrak t}(1/\bar\pi)
 =\sum_j c_{\lambda,\tau,j}\operatorname{ev}_0
       \big[(1-\bar\pi^{-1}M_{\mathfrak t,j,1})\otimes
            (1-\bar\pi^{-1}M_{\mathfrak t,j,2})\big]T_{\lambda,\tau,j}.
\]
The genuine tables including old translation lifts are finite and the same \(\bar\pi\) belongs to the square \(E_1\), not \(E'\). For \(p-1\mid t\), integrating (6) at unit inputs, modulo \(p\) all the \(y^t\) equal one. Equations (5)–(6) therefore give
\(\Omega_p^{2t}b_t\kappa_*^{-t}Z_{\lambda,1,t}(u_\tau,\theta)
 \equiv P_{\lambda,\tau,\mathfrak t}(1/\bar\pi)\bmod p\).
Crucially this prefactor is common to *every* reference input and every \(\tau\); there is no separate Teichmüller factor being discarded. Put \(P_{\lambda,\mathfrak t}=\sum_\tau r_\tau(0)P_{\lambda,\tau,\mathfrak t}\). For every table its constant is
\[
       12|H|b_0 C_{\lambda,\theta}(0) L_{\lambda,e,0}(v)\ne0.                \tag{8}
\]
This follows from (3) at \(t=0,s=1\), the definition of \(r_\tau(0)\), and precisely the original choice of the R195 local test on \(v\). Thus it also covers a non-pure \(v\). For each finite table clear fixed denominators in the field norm of \(X^{\deg P}P(1/X)\), a nonzero integer polynomial. At any place over \(\pi\), a vanishing value modulo \(\pi\) forces \(p\) to divide this polynomial at \(2\Re\pi\). For \(X/2<p\le X\) the \(O(\sqrt X)\) possibilities for \(\Re\pi\) with a nonzero integer evaluation each have \(O(1)\) such prime divisors. The finitely many integer zeros contribute \(O(\sqrt X)\) distinct \(p\) by the sum-of-two-squares representation. Summing the dyadic intervals discards \(O(\sqrt X)\) of the split primes up to \(X\). Take one remaining prime, both rows simultaneously, and \(8(p-1)\mid t\) sufficiently large. The rightmost sum of (4) is then a unit times a unit and its left global scalar is nonzero. Thus \(A_{a,1,t}A_{c,1,t}\ne0\) along one fixed positive arithmetic progression for all large weights. In particular both functions in (5) are genuinely nonzero. This use of a high-weight theorem does not conclude that either of their original \(p\)-adic first moments is nonzero.

**One integral formal group in the fixed native coordinate.** Normalize the CM weight-three cusp form \(g=\operatorname{AI}_K(\psi_1^2)=\sum B_n X^n\) in the classical nome \(X\), and put
\[
 {\mathfrak l}(X)=\sum_{n\ge1}B_nX^n/n,\quad
 {\mathcal G}(X,Y)={\mathfrak l}^{-1}({\mathfrak l}(X)+{\mathfrak l}(Y)),\quad
 [b]_{\mathcal G}(X)={\mathfrak l}^{-1}(b{\mathfrak l}(X)),\quad
 f_{\lambda,u}(X)=H_\lambda(u{\mathfrak l}(X)).
\]
Here \(u\) is a positive rational integer, with \(u=1\) giving fixed universal input, and \(b\ge2\) is an integer dilation. The CM ideal sum is integral: coefficients are Gaussian integers stable under conjugation; \(B_1=1,\ |B_n|\le n\,d(n)\). The nebentype of \(g\) is \(\chi_{-4}\), because the square of the finite character of \(\psi_1\) is trivial on rational units. At an odd inert prime \(p\), \(B_p=0\) and the Euler polynomial is \(1-p^2 X^2\), so \(B_{p^{2j}}=p^{2j}, B_{p^{2j+1}}=0\). Multiplicativity away from \(p\) gives \(\mathfrak l\in X\mathbf Z_p[[X]]\) with unit linear coefficient. Thus \(\mathcal G\) and its integer dilations are integral at these places, strictly isomorphic to the additive formal group; this does not make \(h_{\lambda,n}/n!\) integral there.

At a good split \(p\) the corresponding polynomial is \((1-\pi^2 X)(1-\bar\pi^2 X)\). Consequently
\[
 {\mathfrak l}(X)-(\bar\pi^2/p){\mathfrak l}(X^p)\in X\mathbf Z_p[[X]]
\]
at the chosen embedding: the numerator of its \(p^j m\) coefficient for \((m,p)=1\) is \(B_m\pi^{2j}\) before division by \(p^j m\). This alone gives no integral assertion on \(\mathfrak l\) itself. The precise twist for the measures in (6) is
\[
        \sigma(\Omega_p^{-1})=\bar\pi\,\Omega_p^{-1},\qquad
        \eta_{2,p}(X)=\exp(\Omega_p^{-2}{\mathfrak l}(X))-1
                                  \in X W_p[[X]],                           \tag{9}
\]
with invertible linear term, where \(\sigma\) acts by arithmetic Witt Frobenius. Here is a normalization check not requiring a choice of a complex period or a finite residue field for \(\Omega_p\). The weight-two modular parametrization from \(X_0(32)\) to \(E_1\) pulls back its Néron differential to \(c\sum a_n(E_1)q^n\,dq/q\), with a fixed nonzero \(c\in\mathbf Q\); translate the image of the rational cusp to zero. Away from finitely many primes the local formal map at this cusp is integral with unit linear coefficient by spreading the fixed curve, the \(q\)-parameter, the map and its differential over \(\mathbf Z[1/S_0]\). Thus the integral Igusa isomorphism applied to it is
\(\exp(c\Omega_p^{-1}\sum a_n(E_1)q^n/n)-1\).
For \(H\in X\operatorname{Frac}(W_p)[[X]]\), the formal Dwork criterion is
\(\exp H\in1+XW_p[[X]]\) if and only if \(H(X)-\sigma H(X^p)/p\in XW_p[[X]]\).
Indeed for integral \(F=\exp H\), \(F^p/\sigma F(X^p)\in1+pXW_p[[X]]\) by reduction, and its logarithm is in \(pXW_p[[X]]\). Conversely the displayed hypothesis makes that quotient integral and congruent to one modulo \(p\); assume all coefficients of \(F\) below \(n\) integral, and apply the quotient identity at \(X^n\) to its truncation below \(n\). The latter satisfies the freshman's-dream congruence, so \(p[X^n]F\in pW_p\) and induction applies. For the modular parametrization this shows
\[
 \Omega_p^{-1}a_{p^j}(E_1)-\sigma(\Omega_p^{-1})a_{p^{j-1}}(E_1)
                                            \in p^j W_p .
\]
The elliptic recurrence gives \(a_{p^j}-\bar\pi a_{p^{j-1}}=\pi^j\); all \(a_{p^{j-1}}\) are units. Taking all \(j\) proves the first assertion of (9). Any change of Igusa generator by \(\mathbf Z_p^\times\) preserves the identity. Applying the same criterion using the weight-three recurrence proves the rest. In particular \(\eta_{2,p}\) identifies \(\mathcal G\) with \(\widehat{\mathbf G}_m\) over \(W_p\), and rationality of each coefficient descends the integrality of \(\mathcal G\) and \([b]_{\mathcal G}\) to \(\mathbf Z_p\).

As full germs, not only at selected indices, equations (6) and (9) give
\[
 f_{\lambda,u}(X)=\int_{\mathbf Z_p}(1+\eta_{2,p}(X))^{u y}\,d\nu_\lambda(y).
                                                                           \tag{10}
\]
Indeed expanding in the formal logarithm yields the \(n\)-th coefficient \(h_{\lambda,n}u^n/n!\). The bounded integral measure implies every coefficient in \(X\) is integral. For \(p\nmid u\) the unit mass is unchanged by \(u\); its first log moment is unchanged as well since the mass is zero. For \(p\mid u\) we do not claim the primitive-divisibility improvement. Equations (7) and (10) thus identify the original target condition with the vanishing of the first log moment of the unit part of this actual native source.

**Five native blocks and a precise finite-depth shell estimate.** Write \(\Delta_b=[b]_{\mathcal G}^*-1\) and choose its characteristic-zero inverses with zero constant,
\[
 Y_{\lambda,j,b,u}(X)=
       \sum_{n\ge1}\frac{h_{\lambda,n}\,u^n{\mathfrak l}(X)^n}
                              {n!(b^n-1)^j},\quad j=1,2.
\]
Use the five blocks \(X^a\) and \(X^aY_{\lambda,j,b,u}\), \(0\le a\le L\). The letter \(a\) in this last exponent is an integer shift, independent of the toric character denoted by the same letter. At good ordinary \(p\nmid u\) for which \(b\) is a generator modulo \(p^2\), the first primitive has integral coefficients through any \(J<(p-1)^2\) unconditionally; the second has the same integrality if \(D_\lambda=0\). No theorem on the density of such primes for fixed \(b\) is used. We give the shell argument since a unit condition alone does not assert conditions on every shell \(p^k\mathbf Z_p^\times\).

In the multiplicative coordinate of (9), the Amice transform of a bounded measure on \(\mathbf Z_p^\times\) intertwines \(\Delta_b\) with multiplication by \([b]-1\) on the multiplicative group algebra \(W_p[[\mathbf Z_p^\times]]\). Decompose by the tame characters. On any nontrivial one this is a unit for our generator. On the trivial one it is the weight variable times a unit because \(\langle b\rangle\) generates \(1+p\mathbf Z_p\). Zero mass thus gives a first integral primitive, and zero mass plus zero first log moment gives a second. Their additive Amice transforms on \(\mathbf Z_p\) are integral and one may subtract a constant to center them. The remaining input is the integral measure supported on \(p\mathbf Z_p\), with zero mass since both total and unit masses are zero. It is a \(p\)-pushforward of an integral centered measure.

To treat this remainder introduce the strict unit-linear coordinate
\[
 w(T)=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}\epsilon^{-1}
            ((1+T)^\epsilon-1).
\]
Then \(w([\epsilon]T)=\epsilon w(T)\), and in the \(w\) coordinate \([p](w)=pw+O(w^p)\) integrally by equivariance and its derivative. The triangular operator \(\Delta_b\) preserves each tame degree class. In a nontrivial class its diagonal \(b^n-1\) is a unit. In the trivial class put \(W=w^{p-1}\) and truncate at \(m=\lfloor J/(p-1)\rfloor\le p-2\). On centered series the \(k\)-th diagonal entry is \(b^{(p-1)k}-1\), of valuation one for \(1\le k\le m\). An integral lower triangular matrix with these diagonals has inverse entry at row \(k\), column \(i\) of valuation at least \(-(k-i+1)\). Taking its \(j\)-th inverse power bounds the row \(k\) on any integral centered input below by \(-(k+j-1)\). This follows from successive forward substitution, or from the combined jumps in a product of triangular matrices. The operators \([p]\) and \(\Delta_b\) commute. In substituting \([p](w)\) into \(w^{(p-1)k}\), at most \(m-k\) factors from \(O(w^p)\) contribute to degrees through \(J\). Thus every such coefficient has valuation at least \((p-1)k-(m-k)=pk-m\ge k+j-1\) for \(j=1,2,\ m\le p-2\). The expressed inverse of the entire nonunit input is consequently integral through \(J\). Inverting the unit-linear coordinate changes preserves that precision. This proves the finite-depth assertion, including every lower shell at once.

For contrast, at every odd inert prime outside the fixed bad set the coefficients of \(f_{\lambda,u}\) up to \(J\) have valuation at least \(-v_p(J!)\) by the integrality of \(\mathfrak l\) and all \(h_{\lambda,n}\); at the other ordinary primes \(f_{\lambda,u}\) is integral without any generator hypothesis. At all good places \(\Delta_b\) is triangular with integral entries and diagonal \(b^n-1\). A coarse but simultaneous local denominator for \(Y_{\lambda,j,b,u}\) in rows through \(J\) is therefore
\[
 p^{\,j\sum_{k\le J}v_p(b^k-1)+{\bf1}_{p\ {\rm inert}}v_p(J!)}.
\]
At the finitely many remaining places, composition and inversion of unit-linear series preserve integral *divided-power* jets. Explicitly the coefficients of \(X^n/n!\) in \({\mathfrak l}\) are \((n-1)! B_n\in\mathbf Z\). The exponential Bell polynomials for composition have integer coefficients. Thus for all places one can use the single denominator
\[
           C_0^{\,O(J+1)} J!\cdot
                    \operatorname{lcm}_{1\le n\le J}(b^n-1)^j                 \tag{11}
\]
for all coefficients of a single primitive up to \(J\). This last bound uses its formula in \(\mathfrak l\), not iterated native triangular division. At each place one may take the stronger of the two bounds and the precise generator improvement. There is no extra \(u\)-denominator for integral \(u\). These are costs for the new five blocks, not a transfer from the old nine Robert-function blocks.

**A nonzero native minor at linearly many rows for every given dilation.** The common \(u\) below is an auxiliary arithmetic scale. It is picked after \(b,L\) to preserve both the chosen prime supply and the same two underlying measures. The following proof also explains where a linear zero estimate is actually used.

In the original complex embedding set \(s_0=\pi_{\rm c}/(\kappa_*\Omega_B^2)=3\pi_{\rm c}H_0^2/\Omega^2>0\). Directly from (5) and the formula for \(G^{(n)}(0)\), one has the full identity
\[
 H_\lambda(Z)=\frac1{4 C_S\Omega_B^2}\frac14\sum_{\zeta^4=1}
                   {\cal F}_{\lambda,1,1}(\zeta s_0 Z).
\]
The two disks of R201 (11) have radii \(1,\sqrt3\) in their literal ball variables: they are the planes \(Nz-NX\), \(Nz-3NY\). The special unitary group of each plane, extended by the identity on its perpendicular line, acts rationally on the original six-space. Its integral arithmetic subgroup preserving both the full lattice and the old congruence tests is a finite-covolume lattice in the disk group. In the convergence half-plane reindexing the complete null-cone series gives the weight-one transformation using the same \(j(g,w)\) as in R174, with \((1-|gw|^2/r^2)=(1-|w|^2/r^2)/|j(g,w)|^2\); the metric quotient is invariant. This passes to the entire residue including the frame factor. The rational rotations \(w\mapsto\zeta w\) conjugate these arithmetic groups to commensurable ones and \(j(r_\zeta g r_\zeta^{-1},r_\zeta w)=j(g,w)\) since the rotating compact scalar's automorphy factors cancel. Thus the four summands have the *same* weight-one multiplier on a finite-index intersection (shrink to remove any finite characters). Both averages are nonzero by (4)–(8). The orbit of a nonzero value can approach every boundary point since a finite-covolume disk lattice has full boundary limit set. Its weight-one transform tends to infinity along each such sequence. Hence the two \(H_\lambda\) have natural boundaries of radii \(R=1/s_0,\sqrt3R\).

In the additive argument define
\[
 V_{\lambda,j,b}(Z)=\sum_n\frac{h_{\lambda,n}Z^n}{n!(b^n-1)^j}
    =\sum_{k\ge j}\binom{k-1}{j-1} H_\lambda(Z/b^k).
\]
Normal convergence of the tail \(k>j\) follows on larger disks because \(H_\lambda(0)=0\). Thus for every integer \(b\ge2\) the four functions have exact, pairwise distinct natural boundaries of radii \(bR,b\sqrt3R,b^2R,b^2\sqrt3R\). In particular they are linearly independent over the constants. In fact, ordering by decreasing radius, a minimal algebraic relation over the earlier germs and \(\mathbf C(Z)\) would permit continuation of the next one at a point of its circle avoiding coefficient poles, the leading-coefficient zeros and the discriminant zeros. This is impossible. Only the constant-linear conclusion is required below.

There is a fixed \(D_1\) such that at any integer \(b\ge2\) one can find four distinct positive orders \(n_1,\ldots,n_4\le D_1\) giving independent coefficient rows for the four \(V\)'s. Indeed pick a nonsingular four-row minor at \(b=2\); its entries are rational functions of \(b\) over a fixed number field. It fails at only finitely many other integers \(b\). At each exception constant independence supplies a finite set, and one takes the maximum. By ordinary column echelon operations at the *chosen* \(b\) we may take the four successive pivot orders all at most \(D_1\). Composing a resulting column with \(u{\mathfrak l}(X)\) and dividing it by \(u^{n_i}\) has, at \(u=0\), a nonzero constant multiple of \(\mathfrak l(X)^{n_i}\). These changes serve only to prove a symbolic rank inequality; their denominators are not used to change the arithmetic lattice or the scale in the final determinant.

For each fixed \(D\) there is a constant \(C_D\) such that
\[
 \operatorname{ord}_{X=0}P(X,\mathfrak l(X))\le C_D(\deg_XP+1)
                 \quad(0\ne P\in\mathbf C[X,Y],\quad\deg_Y P\le D).        \tag{12}
\]
We give the reduction to a published multiplicity bound. Write \(\partial=X\,d/dX\), so \(\partial\mathfrak l=g(X)\), with the *actual* above weight-three cusp form \(g\). For an irreducible factor \(P\) of positive \(Y\)-degree take
\[
    R(X,Z)=\mathrm{Res}_Y(P,\, X P_X+ZP_Y).
\]
It is not zero: in the product over the \(Y\)-roots of \(P\) the coefficient of the highest power of \(Z\) is nonzero by separability (a nonzero extra leading coefficient of \(P\) is harmless). Its \(Z\)-degree is bounded by \(D\) and its \(X\)-degree is \(O_D(\deg_XP+1)\). The Bézout expression for this polynomial and the fact that \(\partial\) does not decrease order at zero give \(\operatorname{ord} R(X,g(X))\ge\operatorname{ord} P(X,\mathfrak l(X))\).

Pass to a congruence subgroup with trivial nebentype and take the product \(\prod_\delta R(X,g|_3\delta)\) over its finitely many right slash translates. Here \(X\) in the polynomial is held fixed. The symmetric polynomials in the translated forms are holomorphic homogeneous modular forms of full level, hence polynomials in \(E_4,E_6\); odd-weight invariants vanish. Thus the product evaluates a polynomial \(Q(X,E_4,E_6)\) of \(X\)-degree \(O_D(\deg_XP+1)\), and degree in the two modular forms bounded in terms of \(D\) and the fixed level alone. Each \(g|_3\delta\) is nonzero, cuspidal, and transcendental over \(\mathbf C(X)\). For the last assertion a nonzero algebraic Puiseux branch at any root of unity can decay only to finite order; a holomorphic cusp form approaching a rational cusp along a vertical path decays exponentially in the inverse imaginary part times at most a power. This applies to each of the translated forms and contradicts such algebraicity. Consequently every factor is nonzero, and every factor has nonnegative order at the chosen cusp, allowing fractional powers on individual translated components. The product is nonzero and has order at least that of its identity factor. Now apply Yu. V. Nesterenko, *Modular functions and transcendence questions*, Sbornik: Mathematics 187 (1996), Theorem 3, pp. 1321–1322: for a nonzero polynomial in the nome and \(E_2,E_4,E_6\) the zero multiplicity is at most an absolute constant times \((\deg_X+1)(\deg_{\rm forms}+1)^3\). This proves (12) for irreducible factors. Pure \(X\) factors have order bounded by their degree; summing over factors with multiplicity costs at most \(D\) extra additive constants from the positive-\(Y\)-degree factors. This also proves the required linear independence of the specialized powers of \(\mathfrak l\). [Nesterenko, original English translation](https://www.mathnet.ru/links/82f49d74fd381e770ad3f3697c2c6460/sm158_eng.pdf)

Apply (12) with \(D=D_1\) to the \(5(L+1)\) columns \(X^a\) and \(X^a\mathfrak l^{n_i}\). The matrix of coefficients in consecutive rows \(0,\ldots,J\), \(J=\lceil C_{D_1}(L+1)\rceil\), has full column rank, since any linear relation through the window would violate (12). By the \(u=0\) pivot comparison the original columns \(X^aY_{\lambda,j,b,u}\) and \(X^a\) consequently have full rank over \(\mathbf C(u)\) in these same rows. Pick a full minor with original entries, of size \(N=5(L+1)\). As a polynomial in \(u\) its degree is at most \(NJ\), since row \(r\) sees only \(n\le r-a\). Thus some integer \(u\in[1,NJ+1]\) makes this actual minor nonzero. Alternatively choose \(u\in\mathbf Z[i]\) from a square Gaussian grid with more than \(NJ\) elements; then \(0<|u|\ll L+1\). Equation (10) and its local proof apply to Gaussian integer \(u\) at the split embeddings in exactly the same way; its algebraic conjugates have the same complex size and it has no denominator. Only the finitely many prime divisors of \(N_{K/\mathbf Q}u\) must be removed from the indicated study-prime gain. If \(|u|\ll L+1\), then \(\sum_{p\mid Nu}\log p/p=O(\log\log(L+3))\): split at \(\log(Nu+3)\), using the classical Chebyshev bound on the lower range and \(\sum_{p\mid Nu}\log p\le\log Nu\) on the upper one. There is no need to assume that the integer \(b_X\) selected by the earlier weighted-generator argument is outside the roots of a separate \(L\)-dependent minor in \(b\). This construction first accepts that \(b\) and then pays for \(u\).

**The all-place estimate on this same nonzero minor.** In particular the original target implies a five-block coefficientwise divisibility result on a genuine minor with a linear row window. To state the costs explicitly, if \(I=\{r_1,\ldots,r_N\}\) are its selected rows, \(0\le r_1<\cdots<r_N\le J\), and \(a_c\) are its \(N\) integer column shifts, put
\[
 {\mathscr D}=\frac{\prod_{i=1}^N r_i!}{\prod_c a_c!}
        \det\left([X^{r_i-a_c}]Y_c(X)\right),\qquad
 Q_{b,J}=\operatorname{lcm}_{1\le n\le J}(b^n-1),
\]
where \(Y_c=1\) on the polynomial columns. Negative subscripts are zero. Every nonzero determinant term pairs \(r_i\ge a_{\sigma(i)}\). Consequently \(W_p(I)=\sum_i v_p(r_i!)-\sum_c v_p(a_c!)\ge0\). Outside the fixed bad set, in the divided-power row and column normalization, \((r!/a!)[X^{r-a}]Y_c\) has finite denominator dividing \(Q_{b,J}^j\), by the divided-power proof of (11) and integrality of \(\binom ra\). The fixed bad set adds a common divisor \(C_1^{C N(J+1)}\). Thus
\[
          {\mathscr I}=C_1^{C N(J+1)}Q_{b,J}^{6(L+1)}{\mathscr D}
\]
is a nonzero algebraic integer, with positive integers \(C_1,C\) chosen once; the total inverse degree over the four blocks is \(6(L+1)\). This construction uses no coefficient of the symbolic compact-row transformations that certified rank.

At every split study prime where \(b\) generates modulo \(p^2\), \(J<(p-1)^2\), and both original \(D_\lambda\) vanish, the unnormalized native determinant is integral and hence \(v_\pi{\mathscr D}\ge W_p(I)\). This implication even allows \(p\mid Nu\): the scaled primitive is \(Y_{\lambda,j,b,1}([u]_{\mathcal G}(X))\), and over any such split completion the substitution by \([u]_{\mathcal G}\) is integral by (9) for every \(u\in\mathbf Z[i]\). At places where \(u\) is a unit the full measure comparison is reversible. These assertions also apply to each place of the coefficient field over the indicated Gaussian embedding: conjugate the fixed algebraic section coefficients/old generators in (6) and use (5); the period-normalized \(b_t\) is a unit at all such conjugates, and the physical \(A_{\lambda,1,t}\) is rational. Under the hypothesis on the usual primary groups both Gaussian orientations satisfy the same vanishing implication. In the product formula each finite-place weight is divided by the degree of the common coefficient field.

At every complex embedding there is a common small disk on which the conjugate coefficient functions \(H_\lambda\) have bounded Taylor coefficients \(\ll C_2^n\), by the arithmetic CM-frame construction, and \(\mathfrak l\) has positive radius and unit derivative. Equivalently choose \(|X|=c/(1+|u|)\), \(c>0\) fixed so that \(|u\mathfrak l(X)|\) stays strictly inside these disks. For \(b\ge2\) the denominator bound on the series defining \(V_{\lambda,j,b}\) then gives
\(\left|[X^{r-a}]Y_{\lambda,j,b,u}\right|
 \le C_3(C_3(1+|u|))^{r-a}/(b^4-1)^j\);
the degree-four factor uses the original fourth-projection and zero constant. At the Gaussian choice \(|u|\ll L+1\) we obtain for the same determinant
\[
 \log|{\mathscr I}|_\infty\le
 6(L+1)\log Q_{b,J}
 +\sum_i\log(r_i!)-\sum_c\log(a_c!)
 +\Big(\sum_i r_i-\sum_c a_c\Big)\log(C_3(1+|u|))
 -6(L+1)\log(b^4-1)
 +O(NJ+N\log N).
\]
This upper bound includes the arithmetic clearing constant. In fact the cost of this particular common clearing has explicit leading order:
\[
 \log Q_{b,J}=\left(\sum_{m\le J}\phi(m)\right)\log b+O(J/b)
 =\left(3J^2/\pi_{\rm c}^2+O(J\log(2J))\right)\log b+O(J/b).
\]
Indeed \(Q_{b,J}=\prod_{m\le J}\Phi_m(b)\). At an odd prime \(l\nmid b\) the contributing cyclotomic indices are \(\operatorname{ord}_l(b)\) and its successive multiples by powers of \(l\), by the binomial lifting lemma. Their valuations total exactly the largest valuation of \(b^n-1\) in the range. At 2 with \(b\) odd the contributing indices are 1 and the powers of 2, with their valuations handled the same way by factoring the difference of two squares. Möbius inversion in \(\log\Phi_m(b)\) bounds the error by \(\sum_{k\ge1}(J/k)|\log(1-b^{-k})|=O(J/b)\); the estimate for the totient sum follows from \(\phi(m)=m\sum_{d\mid m}\mu(d)/d\). This is a lower bound on the size of the chosen *clearing factor*, not on the unavoidable denominator of the determinant. One has \(\log Q_{b,J}\le J(J+1)\log b/2\); the resulting general numerator cost can be of order \(L^3\log b\) under this bound. The ordinary determinant gain at the good generator primes includes
\(6(L+1)v_p(Q_{b,J})+W_p(I)\). Primes with \(p>J+1\) which are generators modulo \(p\) do not divide \(Q_{b,J}\); also \(W_p(I)=0\) for \(p>J\). Even summing the explicit good-prime gains without any sign restriction gives at most \(O(LJ\log(J+2))\): if \(b\) generates modulo \(p^2\), \(v_p(Q_{b,J})\le1+\log_p(J/(p-1))\) for \(p-1\le J\), and the factorial sum over all \(p\) is at most \(N\log(J!)\). The displayed general bound therefore supplies no net contradiction. In particular one cannot subtract an extra factor \(b^{-j(r-a)}\) per determinant entry: in the native coordinate a term of a small *fixed* degree \(n\) in \(\mathfrak l\) can contribute to every large \(X\)-row. Replacing the native columns \(X^aY_c(X)\) by \(\mathfrak l(X)^aY_c(X)\) changes the actual shifted columns and their finite-place costs. The linear zero estimate, reduced number of primitive blocks, and the positive primewise gain are compatible with simultaneous vanishing of the two original first moments at all but finitely many primes under the present bounds. The remaining requirement is a sharper common-denominator or determinant estimate, or a separate nonvanishing input on those first moments.


## Independent review

The root read the complete frozen 50,488-byte proof at blob 779cecafeecd173b4b6f0a294ad8f5e7b0be8d15. The global reviewer independently read the same final text and recomputed its Git blob hash. The review checked the inverse-character old-label equation before solving the two endpoints, the distinction between the nonzero local functional and the vanishing original central period, and the actual sign at infinity in the higher-weight nonvanishing argument. The ordinary comparison uses the fixed two-slot section and removes the generally larger-field scale before the pushforward on Z_p; no extra totally split ray is inserted.

The Dwork comparison was checked in the same native coordinate at all ordinary places. The inert CM recurrence makes the native logarithm integral but leaves the true factorial denominator of the section coefficients. The shell proof treats the complete nonunit measure, with its stated finite precision. The rank proof uses constant pivots, a resultant with the genuine weight-three modular form, and the full-level norm before applying the multiplicity theorem. Its changes of columns at u=0 certify rank only and introduce no unrecorded change of the arithmetic minor.

For the external multiplicity input, the root read Nesterenko's original Theorem 3 and its proof in the retrieved original translation, and checked the exact bound against [E. Zorin, Journal de Théorie des Nombres de Bordeaux 24 (2012), Theorem 1.2, pp. 774–775](https://www.numdam.org/article/JTNB_2012__24_3_773_0.pdf#page=3). The bound allows complex polynomial coefficients and is linear in the nome degree when the modular-form degrees are fixed. No multiplicity assertion for an unspecified period function is substituted.

The final budget was read for the same original native shifted columns. In particular the exact cyclotomic lcm, its leading size, the Gaussian scale and all fixed clearing factors remain in the estimate. That clearing factor is an upper-bound device, not a lower bound on the unavoidable denominator of the actual determinant. This result proves neither original first-moment nonvanishing at infinitely many study primes nor either target for the usual Tate–Shafarevich groups.
