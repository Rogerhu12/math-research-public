# The second original mixed reading as a global two-point residue

Use the two curves \(y^2=x^3-Dx,\ D=d^2,\ d=137,219\), the differential \(\omega=dz=dx/(2y)\), and the full original corrected Kronecker row of R302. Take a sufficiently large good inert prime \(p\) with \(q=p^2\). All reductions below take place in one perfect residue field containing the old labels. Write \(\Lambda=\Omega_d\mathbf Z[i]\), \(f=8d\), \(Q_c=\Omega_dc/f\bmod\Lambda\), \(a_Q=\bar\varepsilon_d(c)/(4f)\) at the primitive classes and zero elsewhere. We use the fixed étale covering \(E'=\mathbf C/(f\Lambda)\to E=\mathbf C/\Lambda\), which is multiplication by \(f\) under the scaling isomorphism, with differential \(dY\) pulled back from \(E\). Its deck group is \(\Gamma=\Lambda/f\Lambda\). Let \(t_0\) be a chosen lift of \(T=(0,0)\) to the complex uniformizing plane, retaining \(2t_0\in\Gamma\) on the cover. We also use these prime-to-\(p\) labels in the special fiber.

Put \(\mathcal A=\Omega_d^2/\pi,\ e_Q=\zeta(Q)-\bar Q/\mathcal A\). The fixed meromorphic functions
\[
 \phi_Q(Y)=e^{-\bar Q Y/\mathcal A}\,
 \frac{\sigma(Q+Y)}{\sigma(Q)\sigma(Y)},\qquad
 \chi_Q(\lambda)=\exp((\bar\lambda Q-\bar Q\lambda)/\mathcal A)
\]
satisfy \(\phi_Q(Y+\lambda)=\chi_Q(\lambda)\phi_Q(Y)\) for \(\lambda\in\Gamma\). They have simple poles of residues \(\chi_Q(\lambda)\) at the deck orbit of zero and simple zeros over \(-Q\). They are rational on this fixed cover over the old algebraic field after finite enlargement. For example the divisor is the difference of the two full deck orbits, and the residue-one normalization selects the function over the field of the labeled points and differential. The fixed divisors, functions and normalized jets used at bounded order thus have good integral reduction after finitely many exclusions. Nonzero old torsion functions evaluated off their divisors are units outside a fixed finite set.

The following construction gives the full original second mixed coefficient from a single residue on the base \(E\) for each old character. It also proves that every character in the original packet contributes a nonzero highest polar coefficient to the global Cartier image at every such \(p\). The order of this pole grows with \(p\). The residue involves lower polar coefficients as well.

## The exchange of the two actual variables

Use \(\Theta_{Q,0}(z,Y)=e^{-\bar QY/\mathcal A}\sigma(Q+z+Y)/(\sigma(Q+z)\sigma(Y))\) and \(\Theta_a=\sum a_Q\Theta_{Q,0}\). On \(E[f]\) write
\[
 e_f(Q,R)=\exp(f(Q\bar R-\bar Q R)/\mathcal A),\qquad
 \hat a_R=f^{-2}\sum_Q a_Q e_f(-Q,R).
\]
Then \(\Theta_a(z,Y)=f\Theta_{\hat a}(Y/f,fz)\). In fact the \(e_f(Q,R)\)-sum of translates has the same poles, residues and quasiperiods in \(z\) as \(f\Theta_{0,R}(fz,Y/f)\). Translation by \(\delta\in f^{-1}\Lambda\) multiplies both by \(\exp(\bar\delta Y/\mathcal A)e_f(-\delta,R)\). At \(z=0\) both residues are one. The difference is a holomorphic section of a nontrivial degree-zero line for generic \(Y\), hence zero. Meromorphic continuation, symmetry of the unmarked kernel and finite Fourier inversion prove the formula. The earlier R57.24 treats the finite Fourier transform of the completed weight-one values.

Let \(c_0=(2+2i)d,\ b=f/c_0=2(1-i)\). The character \(\bar\varepsilon_d\) on units is the product of the Gaussian unit representative modulo \(2+2i\) and \((N(c)/d)\). This follows from the primary-generator prescription and quadratic reciprocity since unit norms are \(1\bmod4\). Each factor is primitive at its primes: the dyadic unit generator has order four, and at each odd prime of \(d\) the residue norm is surjective or the two split coordinates give primitive Legendre factors. Inflation from \(c_0\) introduces no additional nonunit supports since all primes of \(f\) already divide \(c_0\). Therefore \(\hat a_R\) is supported at indices \(R=Q_{\bar b v}\) with \(v\) a unit modulo \(\bar c_0\). At these indices it is
\[
 \hat a_{Q_{\bar b v}}=\frac{Nb}{f^2}\tau_{c_0}\frac{\bar\varepsilon_d(v)}{4f},
 \qquad
 \tau_{c_0}=\sum_{c\bmod c_0}\bar\varepsilon_d(c)
                   e^{-2\pi i\operatorname{Im}(c/c_0)} .
\]
Indeed the Fourier pairing on Gaussian residues has phase \(\exp(2\pi i\operatorname{Im}(c\bar r/f))\); the kernel of reduction modulo \(c_0\) imposes \(\bar b\mid r\). At units the change \(c\mapsto c\bar v\) contributes \(\varepsilon_d(\bar v)=\bar\varepsilon_d(v)\). At nonunits the primitive additive Gauss sum vanishes by translation or unit reindexing at the missing prime.

Here \(\tau_{c_0}=c_0\) for both \(d\). The dyadic four-unit sum is \(2+2i\), using \(1/(2+2i)=(1-i)/4\). At an odd prime \(\ell\mid d\), \(\sum_x(\frac{x^2+y^2}{\ell})\) is \(\ell-1\) for \(y=0\) and \(-1\) otherwise, by counting \((u-x)(u+x)=y^2\). Its Fourier sum in \(y\) at any nonzero frequency is \(\ell\). The odd CRT product is \(d\); the remaining dyadic/odd multiplier from \(c=dx+(2+2i)y\) is \(u_2(d)(8/d)=+1\) for each target, where \(u_2\) denotes the Gaussian unit representative.

Summing the original translates over the fibers of \([\bar b]\) gives \(\Theta_a(z,Y)=\bar b\sum_{v\bmod\bar c_0}\bar\varepsilon_d(v)\Theta_{\Omega_d v/\bar c_0,0}(\bar b z,Y/b)/(4f)\). The distribution identity follows by the same pole and quasiperiod argument, with residue one and the full set of lifts. Consequently, setting
\[
 U=1/(f\bar b),\qquad V=fb,\qquad UV=-i,
\]
one has exactly \(\Theta_a(z,Y)=\Theta_a(UY,Vz)\), with the constant \(\tau_{c_0}/c_0=1\). For \(K_a=Y\Theta_a\exp(-u_\sigma(z^pY+zY^p)/p)\) as in R302, the exchange multiplies \(YK_a(UY,Vz)/(Vz)\) by \(\exp(\alpha z^pY+\beta zY^p)\), where \(\alpha=u_\sigma(UV^p-1)/p,\ \beta=u_\sigma(U^pV-1)/p\) are integral. Indeed \(b^p=\bar b\bmod p\), and \(f\in\mathbf Z_p^\times\). It follows at the original weights that
\[
 K_{p,2}=UV^pK_{1,p+1}+\alpha K_{0,1},\qquad
 K_{2p,3}=(UV^p)^2K_{2,2p+1}+\alpha UV^p K_{1,p+1}+\alpha^2 K_{0,1}/2 .
\]
The original rank-two central value gives \(K_{0,1}=0\) in characteristic zero, and R302 gives the integrality and reduction \(K_{p,2}=0\bmod p\). Thus \(K_{1,p+1}=0\bmod p\) and, with the actual signs,
\[
                   K_{2p,3}=K_{2,2p+1}\pmod p .                 \tag{1}
\]

## A rational primitive with its full half-period translation

Write \(r\) for the R299 rational primitive on the special fiber of \(E\); \(dr=\omega\), and its sole pole at \(T\) has principal part \(u^{-1}t^{-p}\) in \(t=r(P)\) after translation to the origin, for the unit \(u\in\mathbf F_p^\times\) of R302. Put \(L_T=y/x,\ x_T(P)=x(P+T)\), and \(C\) for Cartier. R299 gives \(C(-x_T\omega)=u\omega\), while \(C(r^{p-1}dr)=dr\). The differential
\[
                      (-x_T-u r^{p-1})\omega
\]
therefore has a primitive in \(k(E)\), by the function-field Cartier exact sequence over a perfect field. One can see the exactness directly by expanding the coefficient in the \(p\)-basis \(1,r,\ldots,r^{p-1}\): the last coefficient is zero and all preceding terms can be integrated. We construct such a primitive \(H\) with only a pole at \(T\), of exact order \(M=p(p-1)-1\), satisfying
\[
 H(P+T)-H(P)=-L_T(P)-u\,W_p(r(P),w(P)),\quad
 w=-L_T^p/u,\quad W_p(X,A)=((X+A)^p-X^p-A^p)/p\pmod p.        \tag{2}
\]
The division defining \(W_p\) is first made over \(\mathbf Z[X,A]\).

Away from \(T\) the polar parts of any primitive have only \(p\)-multiple exponents. Subtract the \(p\)-th power of a rational function with the indicated rooted principal parts and poles allowed at \(T\); Riemann--Roch gives this approximation. At \(T\), any remaining pole of order \(>M\) must have \(p\)-multiple order by the differential. Its order divided by \(p\) is at least two, and a function of that pole order supported at \(T\) exists on an elliptic curve. Subtract such \(p\)-th powers successively. The differential has pole order \(p(p-1)\) with nonzero highest coefficient, so the resulting order is exactly \(M\). Project onto the \(i^{-1}\) character under \([i]\), dividing only by four. The projection has this same differential and leading pole and vanishes at \(O\).

The R299 translation gives \(r(P+T)=r(P)+w(P)\); it also follows by taking the \(p\)-th root of the zero-differential difference and matching the simple poles of \(L_T\), with the constant fixed by the quartic action. Also \(L_T(P+T)=-L_T(P)\) and \(d L_T=(x-x_T)\omega\). Differentiating (2) shows that its discrepancy is \(G^p\). It is anti-invariant for translation by \(T\), since \(W_p(X+A,-A)=-W_p(X,A)\). The root \(G\) is of quartic type \(i\), so \(G\omega\) has zero residue at both \(O,T\), the only possible poles. At \(O\) the Witt term has pole order at most \(M\), since its most singular term has the shape \(r w^{p-1}\) and \(w\) has order \(-p\). Translation gives the same bound at \(T\), so \(G\) has pole order at most \(p-2\). Choose \(J\) with only a pole at \(T\) reproducing the principal part of \(G\) there. This single-principal-part problem has precisely the residue-against-\(\omega\) obstruction just checked. Take its type \(i\) part. Then \(J(P+T)-J(P)+G(P)\) is constant and anti-invariant, hence zero. Adding \(J^p\) to \(H\), with discrepancy defined as left side minus right side, gives (2) and preserves the highest pole.

Locally \(r=z\) on reduction through degree \(2p\) by R299/R302. The rational \(H\) agrees through that degree with the integral regularization \(H_T=\zeta(T+z)-\zeta(T)-hz^p/p\) of R302 up to \(c r^p\): their derivatives agree to the needed order by \(h=u\bmod p\), their constants vanish, and quartic type excludes \(r^{2p}\). Thus \(\Psi=H-L_T\) agrees with \(\zeta_c=\zeta(z)-u_\sigma z^p/p\) through this degree up to a multiple of \(r^p\), including R302's integral phase \((u_\sigma-h)/p\). Here \(L_T\) is interpreted using the same local parameter in the two expansions. Equivalently compare the regular terms \(H,H_T\) first and subtract the same actual rational \(L_T\). The comparison with the additive parameter for a simple pole is legitimate through the degrees used: \(r=z+O(z^{3p})\) at this precision as follows from \(Z=r+\Phi^p,\ \Phi=O(r^3)\), \(l_H(Z)=Z+O(Z^q)\). 

## The two-point residue of the complete jet

For \(Q\) of primitive support put \(s_Q=(y-y_Q)/(x-x_Q)\) on \(E\), and pull back \(r,H,L_T,x,s_Q\) to \(E'\). Define
\[
 f_Q=\phi_Q\big((\Psi^2+x)+2\Psi s_Q+2x_Q\big),\qquad
 g_Q=C(r^{p-1}f_Q\omega)/\omega,\qquad Q'=[p^{-1}\bmod f]Q .
\]
For \(p\) good these have deck characters \(\chi_Q,\chi_{Q'}\), respectively. In fact \(\partial_Y\phi_Q=(e_Q+s_Q)\phi_Q\), and \(\partial_z\log\Theta_{Q,0}(z,Y)|_{z=0}=\zeta(Y)+s_Q\). Also \(s_Q^2=x(Y)+x_Q+x(Y+Q)\) by the chord law. It follows before reduction that twice the corrected second \(z\)-jet divided by \(Y\) is the \(a\)-sum of the displayed \(f_Q\) with \(\Psi=\zeta_c\). Equivalently, with \(F=Y\sum a_Q\phi_Q,\ E_0=Y\sum a_Qe_Q\phi_Q,\ X_0=Y\sum a_Q x_Q\phi_Q\),
\[
 [z^2]K=\big((\zeta_c^2+x)/2-\zeta_c/Y\big)F
                  +\zeta_c(F'-E_0)+X_0 .
\]
All coefficients here use ordinary Taylor coefficients. In particular \(F=YB_a(UY)\) by the exact exchange.

Replacing \(\zeta_c\) by \(\Psi\) in the requested coefficient changes it by a multiple of \(2K_{1,p+1}\) and a multiple of \(K_{0,1}\), which vanish modulo \(p\). Indeed these are the coefficient of degree \(p\) in \(\sum a_Q(\zeta_c+s_Q)\phi_Q\) and the constant in \(\sum a_Q\phi_Q\). The full weighted functions are regular there; individually \((\zeta_c+s_Q)\phi_Q\) is regular as well because the residues of \(\zeta_c,s_Q\) at zero cancel. This removal concerns the whole original row. It asserts no such cancellation on one label.

At \(-Q\) the simple pole of \(s_Q\) is canceled by the simple zero of \(\phi_Q\). At the deck orbit of \(O\) the bracket in \(f_Q\) is regular and vanishes at \(O\): locally \(\Psi=1/r+O(r^3)\), \(s_Q=-1/r-x_Qr+O(r^2)\), \(x=r^{-2}+O(r^2)\). The same holds after a deck translation. Thus throughout \(E'\) the only possible poles of \(r^{p-1} f_Q\) and \(g_Q\) lie over \(T\). By Cartier coefficient extraction,
\[
 (2K_{2,2p+1})^{1/p}=\sum_Q a_Q^{1/p}[r^2]g_Q .
\]
The invariant product \(g_Q\phi_{-Q'}''\omega\) descends to the base \(E\) and has only the two possible poles \(O,T\). Primes on \(\phi\) denote derivatives with respect to the invariant differential. At \(O,\ \phi_{-Q'}''=2r^{-3}+O(1)\) with neither a double nor a simple term. The base residue is the residue at any lift, since the cover is étale with differential pulled back. Hence the exact answer is
\[
 \boxed{\quad (2K_{2p,3})^{1/p}=
        -\tfrac12\sum_Q a_Q^{1/p}\operatorname{Res}_{T}
                        (g_Q\phi_{-Q'}''\omega).\quad}             \tag{3}
\]
This retains all the polar coefficients entering the residue at the single base point \(T\). With R302 it reads the original \(D_2\).

## Nonvanishing of the highest polar term

We identify a surviving term of the global Cartier image independently of the unknown residue (3). First \(C(\phi_Q\omega)=\phi_{Q'}\omega\): the simple residues agree, the difference is holomorphic, and its nontrivial deck character excludes a holomorphic differential. For \(h_1=C(r\phi_Q\omega)/\omega\) the only possible poles are simple at \(t_0+\lambda\). At these lifts \(r(t_0+\lambda+P)=u^{-1}t^{-p}+t+O(t^{3p})\), \(t=r(P)\), using \(L_T=-1/t+O(t^3)\). Thus the residue of \(h_1\omega\) at \(t_0+\lambda\) is \(u^{-1}\chi_{Q'}(\lambda)\phi_{Q'}(t_0)\) by the preceding Cartier identity. Matching poles and deck character gives
\[
 h_1(P)=\frac{\phi_{Q'}(t_0)}{u\chi_{Q'}(2t_0)}\phi_{Q'}(P+t_0),
 \qquad ([t^{p-2}]\phi_Q(t))^{1/p}=h_1(O)=x_{Q'}/u .
\]
For the last identity use \(\phi_Q\phi_{-Q}=x-x_Q\) and \(\phi_{-Q}(t_0)=-\phi_Q(-t_0)\).

Next \(h_2=C(r^2\phi_Q(P+t_0)\omega)/\omega\) has poles only over \(T\). At \(t_0+\lambda\) its triple, double and simple principal coefficients, divided by \(\chi_{Q'}(2t_0+\lambda)\), are
\[
          u^{-2},\qquad u^{-2}e_{Q'},\qquad
          u^{-2}(e_{Q'}^2+3x_{Q'})/2.
\]
Indeed \(r^2=u^{-2}t^{-2p}+2u^{-1}t^{1-p}+\cdots\). The first term reads the pole, constant and linear coefficient of \(C(\phi_Q\omega)/\omega=\phi_{Q'}\); the linear coefficient is \((e_{Q'}^2-x_{Q'})/2\). The second term contributes \(2u^{-1}h_1(O)\) to the simple pole. Comparing the three principal terms with
\(u^{-2}(\phi_{Q'}''/2-e_{Q'}\phi_{Q'}'+(e_{Q'}^2+3x_{Q'})\phi_{Q'}/2)(P+t_0)\)
fixes the whole function by the nontrivial deck character. The elementary Lamé identity \((\partial-e_Q)^2\phi_Q=(2x+x_Q)\phi_Q\) follows from \(s_Q'=x-x(P+Q)\) and the chord identity. Hence
\[
 h_2(P)=u^{-2}(x(P+t_0)+2x_{Q'})\phi_{Q'}(P+t_0),\qquad
 \big([t^{p-3}]\phi_Q(t_0+t)\big)^{1/p}
                        =2u^{-2}x_{Q'}\phi_{Q'}(t_0).            \tag{4}
\]
In these expressions \(\phi_Q(t)\) denotes expansion using the parameter \(t=r(P)\); up to degree \(2p\) the local identifications above apply.

At \(t_0+\lambda\), \(H\) starts with \(-u t^{1-p(p-1)}\). No other term can appear at distance \(1,\ldots,p-3\): the next input in \(r^{p-1}\) is at distance \(p+1\), and the first possible \(p\)-power pole is at distance \(p-1\). The \(x_T\) term in its differential has just a double pole. Consequently \(r^{p-1}(\Psi^2+x+2\Psi s_Q+2x_Q)\) starts with \(u^2t^{2-3p(p-1)}\) with the same gap through distance \(p-3\). Here \(s_Q\) is regular at \(T\) for these \(Q\), and \(L_T\) has just a simple pole. The first exponent congruent to \(-1\bmod p\) in \(r^{p-1}f_Q\) is reached at distance \(p-3\). Formula (4) gives the actual coefficient in \(g_Q\):
\[
       [t^{-3(p-1)}]g_Q(t_0+\lambda+t)
                   = 2\chi_{Q'}(\lambda)x_{Q'}\phi_{Q'}(t_0).   \tag{5}
\]
It is nonzero for every primitive \(Q\), since \(Q'\) is not two-torsion and \(t_0\) avoids the divisor of \(\phi_{Q'}\). In the weighted sum the distinct nontrivial characters \(Q'\) have nonzero coefficients \(2a_Q^{1/p}x_{Q'}\phi_{Q'}(t_0)\). Finite Fourier inversion on \(\Gamma\) (of order \(f^2\) prime to \(p\)) proves that for each original \(d\) at least one lift over \(T\) has pole of exact order \(3(p-1)\) in \(\sum a_Q^{1/p}g_Q\). Thus a bounded order of poles on the fixed covering cannot describe these actual global Cartier images.

Equation (3) pairs their complete principal parts with the indicated dual elliptic functions. The existence of the highest pole in (5) supplies no nonvanishing of that residue by itself. An independent nonzero complete residue for infinitely many study primes remains to be proved.

## Registered sources and verification

The complete actual normalization and first mixed vanishing are [R302](R57-three-hundred-second-supplement-the-second-original-honda-coefficient-and-its-kronecker-coordinate.md), mathematical commit aaf026f2211cba2aee2224bbe593f97ec90fb2aa. The rational additive primitive and strict-coordinate comparison are [R299](R57-two-hundred-ninety-ninth-supplement-the-first-original-index-return-and-its-honda-correction.md), mathematical/main commit d1b4af34ab3dde3cac1392236e61c919a191b2e1. The finite transform of completed weight-one values already occurs in [R57 Supplement 24](R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md). The full bivariate exchange and complete second-reading residue above retain the original old characters and differential.

Root read the whole 16,516-byte mathematical draft (SHA256 72681f42505e51801f6e3b80c6ca90dbadf6481fae4efe07d3c0d7d824b7e5ee). global_review independently checked the entire same draft, the rational-primitive construction, the exact half-period Witt translation, the residue factors and the highest-pole calculation. Every lower polar coefficient remains in equation (3). No nonzero value of that full residue, no infinite supply of study primes, and neither original usual-Sha goal follows from the highest-pole argument.
