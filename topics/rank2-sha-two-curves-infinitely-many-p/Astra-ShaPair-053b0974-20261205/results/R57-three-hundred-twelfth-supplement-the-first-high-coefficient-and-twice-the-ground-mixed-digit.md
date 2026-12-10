# The first high coefficient equals twice the ground mixed digit

**R57 Supplement 312. Exact comparison and an additional necessary congruence for an infinite usual primary group. G1 and G2 remain open.** This continues [R309](R57-three-hundred-ninth-supplement-the-first-division-orbit-of-the-fixed-sequence-and-its-pure-cubic-specialization.md), called the first-division theorem below. Root and independent review checked the 15271-byte first comparison (SHA256 5abce99594cbf5766d03f96e73da3c4bb5e7c1e1a6db341151e3f88b7fcd0b0a). The pure-line comparison below is included with its existing priorities, followed by a criterion using the two fixed coefficient sequences. The initial residue is shared; the extra necessary congruence uses a higher digit and only assumes positive divisible excess. 

For \(d=137,219\), retain the fixed sequence \(S_n\), \(f=8d\), the original marked curves, periods and study embeddings of R303, R305 and the theorem on the first division orbit. For every sufficiently large \(p\equiv3\bmod4\), in the original unramified coefficient field one has
\[
 \boxed{\quad p^{2p}S_{(p^3+1)/4}\equiv 2 S_{(p+1)/4}\pmod p.\quad}                 \tag{1}
\]
Both sides are integral. The right side is also \(4K_{2p,3}\bmod p\). This compares the two readings on the original marked input. The factor two comes from the linear correction to the second jet at the primitive \(p\)-division points.

Put \(q=p^2,\ N=q-1,\ \mathcal O=\mathbf Z_{p^2}\). Use \(t\) for the strict Honda parameter, \(\ell=t+\sum_{i\ge1}(-p)^{-i}t^{q^i}\), \(D_H=\ell'^{-1}\partial_t\). Write \(z=b\ell(t)\), so the original Néron differential is \(b\,d\ell\). Choose the integral Lubin–Tate comparison over \(\mathcal O\), hence \(b\in\mathcal O^\times\); any simultaneous change of this comparison will cancel. Let \(t_1\) be the coordinate of the point \(P_\star=-\Omega/p\) of \(E[p]\), and write \(t_1^N=p\tau\), as in the first-division theorem. Let \(P_0=f\Omega/p\) on the cover \(E'=\mathbf C/(f\Omega\mathbf Z[i])\); the coordinate of its image on \(E\) is \(t_0=\omega(-f)t_1\). Here \(\omega\) is the Teichmüller character on \(\mathbf F_q^\times\). Put \(n_h=(p^{2h+1}+1)/4\).

## The finite Fourier readings of the first two jets

In this section the packet can also be taken with the primitive dyadic finite character \(\varepsilon_1\) in place of \(\varepsilon_d\), on the same curve \(E_d\), with the same \(f,b,P_\star\) and \(P_0\). In that case keep all the same unit classes modulo \(f\). In either case \(a_Q=\bar\varepsilon(c)/(4f)\) on the full primitive support, \(Q=c\Omega/f\), and \(B_a=\sum a_Q L_Q\) on \(E\), \(L_Q=e_Q+s_Q\), in R303 notation. Thus \(B_a\,dz=\sum a_Q\,d\log\phi_Q\) on \(E'\), and \(B_a(O)=\sum a_Qe_Q\). Denote by \(D_z=b^{-1}D_H\) Néron differentiation. At a nonzero \(p\)-division point of the cover define
\[
 f_j(P)=\left.\partial_z^j(e^{-\bar Pz/\mathcal A}\Theta_a(z,P))\right|_{z=0},
 \qquad F_j=N^{-1}t_0^{-jp}\sum_{a\in\mathbf F_q^\times}
                       \omega(a)^{-jp} f_j([a]P_0),\quad j=0,1,2 .
\]
The \(p\)-adic evaluations are taken using R303 and the multiplication comparison of the first-division theorem; the formal \(\zeta\)-primitive evaluated there equals \(e_P\). In particular for \(A=\sum a_Q\phi_Q,\ U_1=\sum a_Qs_Q\phi_Q,\ U_2=\sum a_Qx_Q\phi_Q\),
\[
 f_0=A,\quad f_1=\zeta A+U_1,\quad
 f_2=(\zeta^2+x)A+2\zeta U_1+2U_2 .
\]
For \(j=1,2\) put
\[
 \nu_j(B_a)=N^{-1}t_1^{-(N-j)}
       \sum_{a\in\mathbf F_q^\times}\omega(a)^j(D_z^j B_a)([a]P_\star).
\]
With \(G_j=\sum_{c\ne0}\omega(c)^{-j}\exp(2\pi i\operatorname{Im}(c)/p)\) on \(\mathbf F_q\) and \(g_j=G_j/t_1^{j(p+1)}\), the exact comparison is
\[
                         F_j=-\tau g_j\,\nu_j(B_a)/p^j.                       \tag{2}
\]

For a verification including all the signs, write \(L_j=L_{fp}(\bar\psi^{\,j+1}(\omega^j\circ\psi),j+1)\), where \(\psi((x))=\varepsilon(x)x\) in the ideal sum. Bannai–Kobayashi Theorem 1.17, with the phase \(\langle Q,P\rangle\) from the two marked slots, gives the numerator in \(F_j\) as \((-1)^jj! f^jG_j L_j/\Omega^{j+1}\). The inverse first-division orientation in \(\nu_j\) uses the CRT class \(\gamma=pc-fa+fp k\). There \(\bar\varepsilon(c)=\bar\varepsilon(p)^{-1}\bar\varepsilon(\gamma)\) and \(\omega(a)^j=\omega(-f)^{-j}\omega(\gamma)^j\). The old factor \(\bar\varepsilon(p)=-1\) for both packets. Consequently its numerator is \((-1)^j j!f^j p^{j+1}\bar\varepsilon(p)^{-1}\omega(-f)^{-j}L_j/\Omega^{j+1}\). Four generators of an ideal give the exact old multiplier \(\bar\varepsilon(\gamma)\omega(\gamma)^j\) in both sums. For \(j=1\) the weight-two expression is the analytically continued Eisenstein–Kronecker sum; reindex the finite classes first in the half-plane of absolute convergence. Its holomorphic derivative is \(-x\) in the square-lattice frame. Taking the ratio of the two scalar factors, or comparing their multiples of \(L_j\) if it vanishes, gives (2) since \(\omega(-f)^{p-1}=1\).

In (3) and throughout this supplement \(R_c\) denotes \(R_{c,f}\) of R309, i.e. the full \(8d\) marking, not an unrecorded change of modulus between readings. One can take the Robert logarithmic normalization before the optional twelfth power; if using that power, divide the logarithmic rows by 12 throughout. In the notation of R309 (choosing \(f_{\min}=(2+2i)d\)) it is the minimal function evaluated at \([b_0]Y\), up to a constant. In particular the differentiated norm identity is unchanged (the prime-to-\(p\) endomorphism permutes \(E[p]\)), and \(\Lambda_{j+1}\) changes from the minimal system by \(b_0^{j+1}\omega(b_0)^{-j}\). The common system here thus retains the original valuation bounds. This normalization is used only for the target packet.

For the actual smoothing integer \(c\equiv1\bmod f\), its contribution is
\[
 \Lambda_{j+1}(R_c)= f b^{j+1}M_j\,\nu_j(B_a),\qquad
 M_j=c^2-c^{j+1}\omega(c)^{-j}.                                              \tag{3}
\]
We use the standard Robert normalization of R280; an overall fixed nonzero scalar in the logarithm multiplies both sides simultaneously. In fact the unsmoothed first logarithm is the sum over \(\ker\varepsilon\) of the first translated Eisenstein rows, before taking the difference with the \(c\)-multiple. Its quartic weight-zero projection is \(fB_a\): there are four associates and \(\bar\varepsilon(\mu)=\mu\) for \(\mu\in\mu_4\). After \(j\) derivatives the angular summation keeps exactly this quartic input. The second smoothing term is evaluated at \([c]P\), hence contributes the inverse \(\omega(c)^j\) factor. In particular \(M_1\equiv M_2\equiv c^2-c\bmod p\), a unit with the fixed exclusions. The tester \(\Lambda_{j+1}\) uses \(D_H^{j+1}\log\) and the normalization \(N^{-1}t_1^{-(N-j)}\), exactly as in (6) of the first-division theorem.

## Integral regularization on this division orbit

Put \(\kappa=u_\sigma b^p\), with \(u_\sigma\) exactly as in R302. In the \(t\)-coordinate put \(R(t)=\zeta(z(t))-\kappa t^p/p\). All its Laurent coefficients of degree below \(3q\) are integral, including the simple leading pole with unit coefficient. Indeed its derivative before the subtraction is \(-x b\ell'\), integral away from its double pole. On the special fiber \(C(-x\,dz)=u\,dz\) and \(u_\sigma\equiv u\) by R302–303. Since \(dz=b\,dt\bmod p\), the coefficient of \(t^{jp-1}\) in this derivative reduces to zero for \(j\ne1\), and to \(u_\sigma b^p\) for \(j=1\). Dividing by the exponent in the primitive costs at most one digit when \(p\parallel jp\); this is canceled except at \(p\), where the displayed subtraction cancels it. Of the positive multiples of \(q\) below \(3q\), neither \(q\) nor \(2q\) has the required exponent \(3\bmod4\) of \(\zeta\). At indices \(l\ge3q\) the raw coefficients have valuations at least \(-\lfloor\log_p l\rfloor\). Thus the contribution of that tail at a first-division point has valuation at least \(\inf_{l\ge3q}(l/N-\lfloor\log_p l\rfloor)\ge1\). To see this bound, use \(l\ge3q\) when the floor is two and \(l\ge p^a\) when it is \(a\ge3\). Multiplying by an integral Laurent factor of pole order at most two and dividing by \(t_0^{2p}\) still leaves strictly positive valuation for the sufficiently large primes considered here.

The regularized first and second jets are obtained by replacing \(\zeta\) by \(R\) in \(f_1,f_2\). They are regular at zero before evaluation, since these are the coefficients of the actual translated kernel multiplied by the indicated exponential in the variable of differentiation. Equivalently the simple poles of \(\zeta+s_Q\) cancel before summing. The \(A,U_1,U_2\) and \(x\) factors have integral Laurent expansions; \(A\) is regular, \(U_1\) has at most a double pole, and the products carrying the tail just estimated have pole order at most two. Removing that tail first therefore suffices. In the remaining integral series the finite Fourier projections of weights \(p\) and \(2p\) select the respective lowest powers \(t^p,t^{2p}\); each further term is multiplied by \(t_0^N\in p\mathcal O\). In degree at most \(2p\), substitution \(z=b\ell(t)\) is \(z=bt\) and the regularizing term equals \(u_\sigma z^p/p\) in this window. This proves, on the original packet,
\[
 F_2-2\kappa F_1/p+\kappa^2 F_0/p^2\equiv
                 2b^{2p}K_{2,2p+1}=2b^{2p}K_{2p,3}\pmod{\mathfrak m}.         \tag{4}
\]
The reductions are in the maximal ideal of the finite extension containing the division points. The final equality is the original phase exchange R303(1). For both packets the analogous regularized expression \(F_1-\kappa F_0/p\) is integral. Also \(F_0\equiv B_a(O)\bmod\mathfrak m\).

For the original packet, \(F_0=0\) exactly. Indeed \(A(Y)=B_a(UY)\) by R303 with \(U=1/(f\bar b_0)\), \(b_0=2(1-i)\). On our finite orbit \(UY=a\Omega/(\bar b_0p)\), which may be replaced with the \(p\)-torsion value \(t a\Omega/p\) with \(t\bar b_0\equiv1\bmod p\): the difference is \(\bar b_0\)-torsion, and its translation preserves all the old weights, since \(f/\bar b_0\) generates the primitive conductor ideal. The complete distribution of the first completed Kronecker function under \([p]\) gives \(\sum_{P\in E[p]}B_a(P)=p\sum a_Q e_{pQ}\). This distribution follows by comparing poles and quasiperiods, or by grouping the analytically continued lattice sum. The last old sum is a scalar times \(B_a(O)\) by permutation of the marked units, and \(B_a(O)=0\) for both rank-two target curves. Removing the value at zero gives the assertion.

The phase \(\kappa\) can now be calibrated on the *same* curve, without changing the study basis. Take \(a^\star\) formed with \(\varepsilon=\varepsilon_1\), still on \(E_d\) and on the full \((8d)\)-unit support. Its \(B^\star(O)\) is nonzero: the ideal-sum formula gives \(L_f(\bar\psi_1,1)/\Omega_d\), the rank-zero \(E_1\) value with the finite additional bad factors at the primes of \(d\) removed. Those factors are nonzero, as their roots have absolute value \((N\mathfrak q)^{-1/2}<1\). For the rank-zero value one may use the original unconditioned Tunnell central-value formula at \(n=1\). This fixed algebraic number lies in \(K(\sqrt d)\), since \(\Omega_1/\Omega_d=\sqrt d\) in the positive real frames and \(L_f(\bar\psi_1,1)/\Omega_1\in K\). It is a unit outside a fixed finite set and has residue in \(\mathbf F_q\). The shared \(P_\star,P_0,b\) and \(G_j\) have not been changed.

At that donor \(\nu_1(B^\star)\equiv-B^\star(O)/b\bmod\mathfrak m\). In fact the lowest surviving derivative term is \(N[t^N]B^\star/b\); on the fixed cover \(C^2(B^\star dz)=B^\star dz\), by the logarithmic differential formula and \(a_Q^\star\in K\). At zero this gives \([t^N]B^\star=b^{q-1}B^\star(O)^q=B^\star(O)\bmod p\). Consequently \(pF_1^\star\equiv g_1 B^\star(O)/b\) by (2), since \(\tau\equiv1\). Its regularization also gives \(pF_1^\star\equiv\kappa F_0^\star=\kappa B^\star(O)\). The unit donor cancels, proving
\[
            g_1\equiv b\kappa,\qquad g_2/g_1^2\equiv-1/2\pmod{\mathfrak m}.     \tag{5}
\]
For the second formula the additive Gauss expansion of the first-division theorem has leading \(N\beta(\zeta_p-1)\) at \(j=1\) and \(N\beta^2(\zeta_p-1)^2/2\) at \(j=2\), with the same \(\beta\in\mathbf F_q^\times\). Thus the ratio is \(1/(2N)\equiv-1/2\); every \(g_j\) used here is a unit.

## The rank-two zero and the value at the neighboring weight

For the original norm-compatible \(G=R_c\), use \(\mathcal S_G(W)\), its products \(R_m(W)\), and \(C_m=[t^{Nm}]G'/G\) of the first-division theorem. Here \(C_0=\mathcal S_G(0)=\mathcal S_G'(0)=0\): the first two equalities follow from the ground central value, and the derivative vanishing follows from the existing all-depth pure-line inequality and rank two. On the closed unit disc, the pure-line formula gives
\[
 \mathcal S_G(W)/p^2\equiv W^2\{C_3/2+pC_4(1-W/6)\}\pmod {p^2}.               \tag{6}
\]
For details the \(l>0\) terms from \(E^{-(1+NW)}\) are zero modulo \(p^4\) by the bounds for the pure-line formula (A1) below; for \(l=0,\ m\ge5\) use \(m-1-v_p((m-1)!)\ge4\). The \(m=2\) term modulo \(p^2\) and the zero derivative first give \(C_2\equiv0\bmod p\). The correction from replacing \(R_2=(1-W)/(1-qW)\) by \(1-W\) then vanishes modulo \(p^4\). The \(m=3,4\) terms reduce to the respective polynomials \((1-W)(1-W/2)\) and \((1-W)(1-W/2)(1-W/3)\), with coefficients \(p^2 C_3,p^3 C_4\). Removing the constant and linear terms using their exact vanishing proves (6).

At \(W_j=j/N,\ j=1,2\), the same single-pole residue as in the first-division theorem gives
\[
 \Lambda_{j+1}(G)=-(W_j)_j\,\mathcal S_G(W_j)/(N\tau),\qquad
 (W)_j=W(W+1)\cdots(W+j-1).
\]
Indeed \(qW_j=W_j+j\); the telescoped \(R_n\) is \(\prod_{r=1}^j(n-r-W_j)/((-1)^j(W_j)_j)\). The residue of \(p^{-1}t'^{-W_j-1}U(t')^{-j-1}C(pt')\,dt'\) at \(t'=\tau\) is \(-\tau^{-W_j}(W_j)_j\mathcal S_G(W_j)/j!\). In the local branch \(t'=t^N/p\) the change of variable in each rotated summand contributes \(\omega(a)^j\), giving \(N\tau^{1-W_j}\Lambda_{j+1}(G)/j!\). This proves the formula for both testers with exactly the same smoothing. Since \(W_1\equiv-1,W_2\equiv-2\), (3),(6) consequently give
\[
       \nu_1(B_a),\nu_2(B_a)\in p^2\mathcal O,\qquad
       \nu_2(B_a)/p^2\equiv -8\,\nu_1(B_a)/(b p^2)\pmod p .                  \tag{7}
\]
In particular \(F_1\in p\mathcal O_{\overline K_p}\) and \(F_2\in\mathcal O_{\overline K_p}\) by (2). Substitute (2),(5),(7) in (4), retaining \(F_0=0\). Explicitly \(F_2\equiv-4g_1^2\nu_1/(b p^2)\) and \(2\kappa F_1/p\equiv-2g_1^2\nu_1/(b p^2)\), giving
\[
                    2b^{2p} K_{2p,3}\equiv F_2/2\pmod{\mathfrak m}.
\]
Finally \(\mathcal T=-N w_0^2 t_0^{2p}F_2\) in the first-division theorem. Since \(k_1-k_0=2pM,\ 4k_0=2p+2,\ w_0=b t_0+O(t_0^5)\), we have \((p/w_0^N)^{2p}\equiv1\bmod\mathfrak m\). The \(h=1\) error of that theorem has valuation greater than \(2/(p-1)\). It follows that \(p^{2p}S_{n_1}\equiv -N b^{-2p}F_2\equiv b^{-2p}F_2\) in the residue field. Together with R305's \(S_{n_0}\equiv 2K_{2p,3}\) this yields (1). The two entries of (1) lie in the unramified field, so reduction modulo its maximal ideal is reduction modulo \(p\).

At precision four, (6) shows that \(e_d(p)=v(\Lambda_3(R_c))-2\ge2\) is exactly \(3 C_3+8p C_4\equiv0\bmod p^2\). By the first-division theorem this is equivalent to \(p^{2(p^3+p)}S_{(p^5+1)/4}\in p^2\mathcal O\). If \(s_d(p)\ge4\), both genuine critical testers at \(W_1,W_2\) have valuation at least four: for \(W_1\) use the same integral Kummer comparison, since \(\rho_1=\psi^2(\omega^{-1}\circ\psi)\) has residual character \(\bar\psi_p\), and (6) of the first-division theorem with \(D^2\log G\) reduces to \(N[t^N]G'/G=-\delta_1(G)\); the old and new prime hypotheses are as for the cubic tester. If its global endpoint value is zero the valuation condition holds automatically. Evaluating (6) at the two points gives \(C_4\equiv0\bmod p\) and \(C_3\equiv0\bmod p^2\).

A single \(W_2\) test does not imply both congruences on the full norm-compatible local module. For example take the primitive local \(G_*\) of R280 with \(\mathcal S_{G_*}(W_i)\) units, and act in the additive group-ring notation for the unit module by \(([v]-v)^2([v]-v^3)\) with \(v=1+p\). For arbitrary \(W\), \([v]\) multiplies the pure reader by \(v^{1+NW}\), first at its interpolated positive integral weights by the group action and then on the disc by identity of analytic functions. This actual local input has the central double zero, vanishes exactly at \(W_2\), and has valuation precisely three at \(W_1\). It makes no assertion about additional relations specific to the global \(R_c\). Here and below the finite local test \(G_*\) can be the primitive norm-compatible unit used in R280: in the strict coordinate its \(C_0\) is a unit. The reductions of the two readers are \(-C_0\) and \(2C_0\) by Cartier twice after scalar extension. The comparison (1) supplies no independent nonvanishing of its common residue on an infinite set of study primes.

## The complete pure-weight reader and the fifth-precision comparison

Let \(q=p^2,\ N=q-1,\ \pi=-p,\ O=\mathbf Z_{p^2}\), and use one actual complete smoothed Robert unit \(G=R_c\), one strict Honda parameter \(Z\), and the same primitive first-division point \(t_1\) in both readings. An unramified scalar extension is harmless. The all-depth input for \(d=137\) is mother R1082, *One complete supersingular critical value bounds the full usual Selmer group at every prescribed integral depth*, (1), blob \(\mathtt{dbda48dc9d1cb211ed9105cc30cf6d645c62c836}\). For \(d=219\) it is 4ec5e805 R2, *E219 integral usual Selmer bound at every depth*, blob \(\mathtt{faf2508a1b5eccd4f5758a9c18445946842d1311}\). Mother R1082 also gives the arithmetic-point expansion (blob \(\mathtt{ef9de31571b381ab68193bb349ed149dbd06df38}\)) and its primitive Mellin moment (blob \(\mathtt{b051c896f22d3149f949eace38dadd1f5d47a1a9}\)). We identify the normalization of these inputs on R309's two first-division readings.

Write \(\lambda(Z)=\sum_{a\ge0}(-p)^{-a}Z^{q^a}=ZU(t)\), \(t=Z^N/p\),
\[
 U(t)=1-t+\sum_{a\ge2}(-1)^ap^{S_a-a}t^{S_a},
 \qquad S_a=(q^a-1)/N .
\]
There is one simple unit root \(\tau\in1+p^{q-1}O\), with \(t_1^N=p\tau\). Set \(U=(1-t/\tau)E\), \(E(0)=1\). Indeed Hensel gives \(\tau\), and for \(l\ge1\), \([t^l]E=-\sum_{s>l}[t^s]U\,\tau^{s-l}\) has valuation at least \(\max(q-1,l/2)\). Thus \(E\) is an invertible restricted series. Put \(C_m=[Z^{Nm}]G'/G\), \(e_l(W)=[t^l]E(t)^{-(1+NW)}\), and
\[
 R_0=q,\qquad R_n(W)=\prod_{s=1}^{n-1}\frac{1-W/s}{1-qW/s}\quad(n\ge1),
 \qquad
 S(W)=\sum_{m,l\ge0}p^{m-1} C_m\tau^{m+l}e_l(W)R_{m+l}(W).
 \tag{A1}
\]
Each inverse factor with \(q\mid s\) cancels the numerator at \(s/q\). Each remaining denominator is an analytic unit on the entire closed disc since \(q/s\in pO\). Thus \(v_{\rm Gauss}(R_n)\ge-v_p((n-1)!)\) for \(n\ge1\). For \(l>0\), a product of \(b\) positive-degree entries of \(E-1\) contributing to degree \(l\) has valuation at least \(\max(l/2,b(q-1))\), and the binomial in \(W\) loses at most \(v_p(b!)\). In particular \(v_{\rm Gauss}(e_l)\ge\max(l/3,q-2)\). For \(p\ge7\), these estimates after the factorial cost tend to infinity with \(m+l\) and give nonnegative valuations throughout. At \(m=l=0\), \(R_0/p=p\). This proves \(S\in O\langle W\rangle\).

For each positive integer \(j\) define \(k=1+Nj,\ B_j=\binom{qj-1}{j-1}\), and \(L_j=p^{j-1}[z^{k-1}]d\log G/dz\), \(z=\lambda(Z)\). Then
\[
 B_j\tau^{-j}S(j)=(1-\pi^k/q)L_j .                         \tag{A2}
\]
Here the full good Euler factor and the first-division normalization are explicit. To verify (A2), let \(I=p^{-1}t^{-j-1}U^{-k}\sum_m C_m(pt)^m\,dt\). Its residue at zero is \(L_j\), by the substitution \(t=Z^N/p\) and Teichmüller projection. For each monomial indexed by \(n=m+l\) in \(E^{-k}\sum_m C_m(pt)^m\), the residue at zero, apart from the factor \(p^{-1}\tau^{n-j}\), is \(\binom{qj-n}{j-n}\) for \(0\le n\le j\), zero otherwise. The negative residue at \(\tau\) is \((-1)^{k-1}\binom{n-j-1}{k-1}\), with the same factor. For \(1\le n\le j\), \(B_jR_n(j)=\binom{qj-n}{j-n}\); at \(n=0\) this binomial is \(qB_j\). For \(j<n\le qj\) the ratio is zero. For \(n>qj\), after cancelling the numerator zero at \(j\) and denominator zero at \(qj\), falling factorials give \(B_jR_n(j)=q^{-1}(-1)^{k-1}\binom{n-j-1}{k-1}\). These identities give the left side of (A2) as \((1-1/q)\operatorname{Res}_0 I-q^{-1}\operatorname{Res}_\tau I\). Pullback at the \(N\) nonzero division points gives \(\operatorname{Res}_\tau I=p^{j-1}\sum_{P\ne0}D^k\log G(P)/(k-1)!\), where \(D=d/dz\). Differentiating the full norm identity \(\prod_{P\in E[p]}G(Z+_{\widehat E}P)=G([\pi]Z)\) proves \(\operatorname{Res}_\tau I=(\pi^k-1)L_j\). All series residues converge after clearing the fixed pole orders.

At \(j=p^{h-1}\) Lucas' theorem makes \(B_j\) a unit, and \(1-\pi^k/q\) is a unit. The two cited integral theorems bound \(\log_p|\operatorname{Sel}_{p^h}(E_d/\mathbf Q)|\) by \(v_p(L_j/B_j)\), which equals \(v_p S(j)\) by (A2). This comparison uses the full marked critical value. Equivalently, in either choice of complete primitive marking its ratio to \(p^{j-1}\Omega_d^{-k}L_{\mathfrak f}(\bar\psi_d^{\,k},k)\) is a product of the fixed Néron frame to an integral power, the conductor to an integral power and a smoothing multiplier \(c^2-c^k\), all study units. R280 pays this full distribution on each original curve. At \(j=1\) the value is nonzero by absolute convergence, so \(S\) has finite order \(t\) at zero. For all sufficiently large \(h\), \(v_p S(p^{h-1})=(h-1)t+v_p([W^t]S)\). The Kummer sequence bounds the finite-level length below by \(h\) times the usual Selmer corank. Consequently \(t\) is at least that corank. In particular \(S(0)=S'(0)=0\) by rank two; if the original usual \(\Sha[p^\infty]\) is infinite, parity and cofiniteness as in R280 give \(t\ge4\).

For each of \(j=1,2\), set \(W_j=j/N\) and use the complete local moment
\[
 \Lambda_{j+1}=\frac{t_1^{-(N-j)}}N
    \sum_{a\in\mathbf F_q^\times}\omega(a)^j D^{j+1}\log G(\omega(a)t_1).
\]
One obtains \(\Lambda_{j+1}=-(W_j)_jS(W_j)/(N\tau)\), where \((W)_j=W(W+1)\cdots(W+j-1)\). Indeed \(qW_j=W_j+j\) makes \(R_n(W_j)=(n-1-W_j)^{\underline j}/((-1)^j(W_j)_j)\), also at \(n=0\). The pole of order \(j+1\) at \(\tau\) in \(p^{-1}t^{-W_j-1}U^{-j-1}\sum_m C_m(pt)^m\,dt\) gives residue \(-\tau^{-W_j}(W_j)_j S(W_j)/j!\). Taking \(t^{W_j}=\tau^{W_j}(Z/t_1)^j\) near \(t_1\), the pullback gives \(N\tau^{1-W_j}\Lambda_{j+1}/j!\). This is R309 (8) for \(j=2\) and the identical first-derivative computation for \(j=1\).

Finally, for \(p\ge 11\), the terms of (A1) with \(l>0\) have Gauss valuation at least five. For \(l\le 3(q-2)\) use \(q-2-(m+l-1)/(p-1)+m-1\), and beyond this cutoff use \(l/3-(m+l-1)/(p-1)+m-1\). Among the terms with \(l=0\), \(m\ge6\) also have valuation at least five since \(m-1-v_p((m-1)!)\ge5\). In \(m\le5\) all \(s\) are units, and every degree beyond \(m-1\) costs an extra \(q=p^2\) from the denominators. Thus
\[
 S(W)\bmod p^5\ \text{has degree at most four},\qquad
 [W^4]S\equiv p^4 C_5/24\pmod {p^5}.
\]
Likewise modulo \(p^3\) only \(m\le3\) survive, and the exact double zero at zero gives \(S(W)\equiv p^2 C_3 W^2/2\bmod p^3\). At a prime with infinite usual primary group the exact order at least four gives \(S(W)\equiv p^4 C_5 W^4/24\bmod p^5\). Evaluating at \(W_1,W_2\) consequently proves
\[
 \Sha(E_d/\mathbf Q)[p^\infty]\ {\rm infinite}
 \ \Longrightarrow\
 \Lambda_3-16(2+4/N)\Lambda_2\in p^5O
 \ \Longleftrightarrow\ 
 \Lambda_3+32\Lambda_2\in p^5O
\]
where the equivalence is in the indicated range \(\Lambda_2,\Lambda_3\in p^4O\). If both moments have valuation four and this congruence fails, the whole original primary group is finite. It may still have nonzero finite \(p\)-torsion. This criterion uses the same unit and primitive first-division frame in both moments. No supply of primes failing it has been established.

## The companion sequence and a test that allows finite nontrivial torsion

Keep the full fixed \(J(s)=\sum j_i s^i\) of R305, i.e. \(J=w f_1/(\sqrt\Delta F)\) in the parameter \(s=w^4\) of R309. The letter \(j_i\) here is a coefficient, not a weight. For \(h\ge1\) put
\[
 m_h=p(1+q+\cdots+q^{h-1}),\quad
 A_h=p^{2m_h}S_{n_h},\qquad B_h=p^{m_h}j_{n_h}.
\]
These \(B_h\) are unrelated to the binomial \(B_j\) of (A2). Both rows are from the fixed functions of R305. The companion satisfies
\[
 \min(2h,v_p B_h)=\min(2h,v_p\Lambda_2-1).
 \tag{B1}
\]
Moreover \(v_p\Lambda_2\) is finite. In particular, a necessary condition for **infinite** usual \(\Sha(E_d/\mathbf Q)[p^\infty]\) is
\[
 A_2\in p^2O,\qquad B_2\in p^3O,\qquad
 \boxed{\quad A_2/p^2\equiv16u_\sigma B_2/p^3\bmod p.\quad}
 \tag{B2}
\]
In its last congruence \(u_\sigma\) may be replaced by \(p Z_{(p+1)/4}\) of R305: the only first polar coefficient of the Laurent zeta in \(w\) is the coefficient of \(w^p\) at that index, and its product by \(p\) reduces to the original \(u_\sigma\) by Cartier and \(dw/dz(0)=1\). Equivalently (B2) reads \(p A_2-16u_\sigma B_2\in p^4O\) in the indicated range. Thus even when the two endpoint valuations are both four, a failure of the ratio in (B2) proves finiteness of the whole usual Tate–Shafarevich primary group; it does not conclude that the finite group is trivial.

**Proof of (B1).** On R309's boundary \(v(s)=1/(2M)\), \(M=N/4\), \(J\) has Gauss valuation at least \(-1\) by the estimates on \(Z,F\) there. At the same \(M\) poles its principal parts have coefficients \(-4w_a f_1(P_a)\) in front of \(1/(1-s/s_a)\) by R309 (2). Since \(A=O(w^4), U_1=O(w^3)\), these coefficients have valuation at least \(-1+(p+5)/N\). Their subtraction leaves analytic error at \(s_0^{n_h}j_{n_h}\) of valuation at least \(n_h/(2M)-1\). In the principal terms the factor \((w_0/w_a)^{p^{2h+1}+1}\) can be replaced by \((w_0/w_a)\omega(a)^{-p}\), with difference of valuation at least \(2h+4p/N\), by R309's estimate on \(\xi_a\). Sum over all \(N\) indices with multiplicity adjustment \(1/4\); for all sufficiently large \(p\) this gives
\[
 v\left(s_0^{n_h}j_{n_h}+N w_0 t_0^p F_1\right)
     \ge 2h-1+5/(p-1).
\]
Indeed \(n_h/(2M)>p^{2h-1}/2\). The second term has valuation \(1/(p-1)+v(\Lambda_2)-1\) by (2),(3),(5). The first has valuation \(1/(p-1)+v(B_h)\), because \(n_h/M=m_h+1/(p-1)\). The two valuations after subtracting \(1/(p-1)\) are integers or infinity. This proves (B1), as well as integrality by (7).

**The nonzero quadratic endpoint.** Put \(\xi(\mathfrak a)=\bar\psi(\mathfrak a)^2\omega(\psi(\mathfrak a))/N\mathfrak a\) on ideals away from \(fp\), with the complex finite character in the designated embedding. Then \(L_1\) of (2) is \(L_{fp}(1,\xi)\). For \(\sigma>1\) the nonnegative trigonometric polynomial \(3+4\cos x+\cos 2x=2(1+\cos x)^2\) applied to every prime power in the Euler logarithms gives
\[
 \zeta_{K,fp}(\sigma)^3 |L_{fp}(\sigma,\xi)|^4
                            |L_{fp}(\sigma,\xi^2)|\ \ge 1.
\]
For clarity, the two character series are holomorphic at one. For \(r=1,2\), write the Gaussian generator sum as one quarter of a sum of \(\bar z^{2r}/|z|^{2s+2r}\) with a bounded periodic multiplier supported on the classes prime to \(fp\). Indeed the multiplier is \(\bar\varepsilon(z)^{2r}\omega(\psi((z)))^r\). The Mellin transform of the corresponding harmonic Gaussian sum with factor \(e^{-\pi t |z|^2}\) gives that series times \(\Gamma(s+r)/\pi^{s+r}\), with the same factor one quarter. It decays exponentially at infinity. At zero apply Poisson summation separately on each residue lattice: the zero frequency vanishes by angular integration, and each remaining frequency is a polynomial in \(1/t\) and the frequency times the dual Gaussian, giving exponential decay in \(1/t\) up to powers of \(t\). This proves the asserted holomorphy. The zeta factor has a simple pole at one by the same Gaussian summation with constant weight, or by the Gaussian lattice point count. A zero at one in the first \(L\)-factor would therefore force the displayed product to tend to zero. Equations (2),(3) now give the nonzero \(\Lambda_2\), without a nonvanishing hypothesis.

**Proof of (B2).** Under the infinitude assumption, the pure order is at least four, so \(\Lambda_2,\Lambda_3\in p^4O\) and \(\Lambda_3+32\Lambda_2\in p^5O\) by (A1)–(A2) and the subsequent calculation. The two valuation assertions follow from (B1) and R309 (1). Both shell errors, after removing \(1/(p-1)\) and \(2/(p-1)\) respectively, have valuation strictly greater than \(3\) and \(2\) at \(h=2\). In the common residue field their leading comparisons are thus
\[
 B_2/p^3\equiv -N b^{-p}F_1/p^3,\qquad
 A_2/p^2\equiv -N b^{-2p}F_2/p^2 .
\]
The unit from \(p/w_0^N\) reduces to one because \(b^N\equiv1\), \(t_0^N=p\tau\), and \(w_0/t_0\equiv b\). By (3) the endpoint congruence gives \(\nu_2/p^4\equiv -32 b^{-1}\nu_1/p^4\), since \(M_1\equiv M_2\). In (2) apply \(g_2/g_1\equiv-b\kappa/2\). This gives \(F_2/p^2\equiv16\kappa F_1/p^3\); multiplying by the indicated units proves (B2), including when either leading residue vanishes. No division by a possibly zero target residue has been used.

The two estimates apply at the same index \((p^5+1)/4\) of the complete fixed sequences. The hypothesis in (B2) is positive divisible excess, not just the presence of residual torsion. Neither the individual nonzero endpoints nor the formal local example establishes a failure of (B2) on infinitely many study primes.
