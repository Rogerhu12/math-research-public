# The horizontal square root of the two Gaussian tame Hessians and the complete two-place trace

Write \(K=\mathbf Q(i)\), \(F=\mathbf Q(\sqrt{-3})\), and use precisely the two original R199 rows on the class-number-one quaternion order of discriminant three. Thus \(S=\{2,3,73,137\}\), \(\pi'\) is the representation of \(E':y^2=x^3+3x\), and the old complex weight on an integral quaternion \(\gamma\) of norm prime to \(S\) is
\[
 L_\lambda(\gamma)=\sum_{t\in U}(\theta\lambda)(t)v(\gamma_S^{-1}t),
 \qquad \theta=\delta_{-3}^{-1},\quad
 \lambda=\chi_{137}\circ N_K \ \text{or}\ \chi_{73}\circ N_K .
\]
Give it value zero otherwise. The norm-one order has twelve units and generator sums are divided by twelve. Actual torus sums contain the complete \(U\) before the projective-unit quotient. The integer weight is \(F_\lambda=\operatorname{Im}L_\lambda\), the common donor is \(A_0\), and the pairs of original target and rank-zero donor are \((d,b)=(137,411)\) and \((219,73)\), respectively. In particular the normalized central value of each \(E_b\) is 4 and the one for \(E_d\) is zero. The study prime \(p>3\) is sufficiently large, split or inert in \(K\), and \(m=p^e\), \(e\ge1\). All fixed denominators and the old data are excluded as in R199. The auxiliary rational primes \(v\) below are prime to \(pS\), \(v=1\bmod12\), \(m\mid v-1\), with chosen Gaussian primes \((\varpi_v)\) and angular maps \(J_v:\mathbf F_v^\times\to C_m\), each on the first-over-second unit coordinate. The actual complete one-prime value is \(B_{\lambda,v}\) in R199. Simultaneous inversion of the chosen angular coordinates in the formulas for the period and the Eisenstein–Kronecker arrays is allowed. No relation between the choices of generators of the different cyclic quotients is needed.

## Full open stars and all partial augmentations

For any nonempty finite set \(T\) of these primes put \(M_T=\prod_{v\in T}v\), and use the entire product group ring in variables \(X_v\). Define
\[
 P_T(\mathbf X)=
 \sum_{\substack{\mathfrak a=\gamma\mathcal O\\ N\mathfrak a=M_T\\
                     \text{every image open}}}
       L_\lambda(\gamma)\prod_{v\in T} X_v^{J_v(u_v(\gamma))}.
 \tag{1}
\]
At \(v\) take the first-over-second slope of the image of the rank-one reduction. The local-to-global right-ideal correspondence identifies these ideals with the tuples of lines: at \(v\in T\) impose image containment in a chosen line, elsewhere take the maximal order. Every ideal is principal, right units do not change any image and do not change \(L_\lambda\). In adelic coordinates (1) is exactly the finite toric period with the open neighbor matrix at each \(v\), using the same \(v,U\) and \(\theta\lambda\) as for a single prime. This follows by left multiplication of the resulting adele by \(\gamma^{-1}\) and compact invariance at the good places, including the unit factors in the chosen open matrices. Each new local open sum contributes \(v-1\) relative to compact probability, without dividing by \(|C_m|\). Set \(P_\varnothing=L_\lambda(1)=0\).

Let \(c_v=(\theta\lambda)((\varpi_v)_S)\), using the fixed old Gaussian unit ideles. Then \(c_{\bar v}=\bar c_v=c_v^{-1}\): on \(\varpi_v\bar\varpi_v=v\) the product is the central character on the rational unit idele at these old places, hence trivial. At every \(w\ne v\), let the \(w\)-coordinate of \(g_v\) be \(J_w(\varpi_v/\bar\varpi_v)\); give its own \(v\)-coordinate zero. Write \([g_v]\) for the corresponding group-like element, on whichever finite set of indices is in use. Define the integral horizontal Euler element
\[
 {\cal E}_v=a_v(f')-c_v[g_v]-\bar c_v[g_v]^{-1}.
\]
For \(v\in T\) the exact partial augmentation is
\[
                 P_T|_{X_v=1}= {\cal E}_v|_{T\setminus\{v\}}\ P_{T\setminus\{v\}} .
 \tag{2}
\]
To prove it first include the two missing horizontal lines at \(v\). Fix a right ideal of norm \(M_T/v\), with generator \(\beta\). The generators \(\beta\alpha\) on this fiber, with \(N\alpha=v\), have the fixed image at the other places because \(\alpha\) is invertible there. Their good Hecke sum reads \(a_v(f')L_\lambda(\beta)\), since their old argument in the finite function is \(\alpha_S^{-1}\beta_S^{-1}t\). Now take the two horizontal lines instead by their norm-\(v\) Gaussian generators on the left. They give \(\varpi_v\beta,\bar\varpi_v\beta\) as \(\beta\) runs through the other right ideals. Left Gaussian equivariance multiplies the two old weights by \(c_v,\bar c_v\). The other images undergo the actual diagonal Gaussian rescalings \(\varpi_v/\bar\varpi_v\) and its inverse. Subtraction proves (2) in every bin.

Let \(\delta_v=\chi_b(v)=\chi_d(v)\), as \((3/v)=1\). Write \(\vartheta_v=\theta((\varpi_v))\), the finite character in the ideal convention. It is \(\pm1\) because \(\theta^2((\varpi_v))=\chi_{-3}(v)=1\). The primary Gaussian generator gives
\[
 a_v(f')=\vartheta_v(\varpi_v+\bar\varpi_v),\qquad
 c_v=\vartheta_v\delta_v,\qquad
 n_v=(1-\delta_v\varpi_v)(1-\delta_v\bar\varpi_v).
\]
Indeed the old-unit value of \(\theta\) is the inverse of its ideal value, which is the same sign here; for \(\lambda\) it is the indicated rational sign. The \(E_1\) type-one character at a primary Gaussian prime has value \(\varpi_v\). The integer \(n_v\) counts \(E_b(\mathbf F_v)\) and \(E_d(\mathbf F_v)\). Thus
\[
 e_v:={\cal E}_v(1)=\vartheta_v\delta_v(v-1-n_v)
              \equiv-\vartheta_v\delta_v n_v\pmod m.                         \tag{3}
\]
There is no unverified choice of local square root in (3).

The reflection on the original complete compact sum is \((u_v)_v\mapsto(-3/u_v)_v\) by the same rational \(j\) at every place and its true invariance on the old vector. Hence \(H_T=(\prod_{v\in T}X_v^{-h_v})P_T\), \(2h_v=J_v(-3)\), has real value at each unitary character tuple. By (2) its mass is zero and so centering leaves its first derivatives unchanged. In the truncated augmentation ring the entire degree-one part is
\[
          [H_T]_1=i\sum_{v\in T}J_v(B_{\lambda,v})
                            \prod_{w\in T\setminus\{v\}}e_w\,t_v,
                       \qquad t_v=X_v-1 .                                  \tag{4}
\]
In differentiating (2) all derivatives of removed Euler factors multiply the zero mass of the one remaining original period. Its linear coefficient is exactly \(iJ_v(B_{\lambda,v})\) in the chosen unramified study coefficient ring by R199. Thus (4) concerns the actual tame periods, including characters of lower than maximal order.

## The entire quadratic tensor

Let \(K_{\mu,T}\) be the genuine Gaussian CM two-puncture array at each rational prime of \(T\), with the full product of the \(T\)-ratio groups and the same fixed period as in R199. The fixed twists are \(\mu=\lambda,\lambda\kappa\), \(\kappa=\theta^2\). These arrays are integral at both kinds of study prime: take the same smoothed norm-compatible Robert classes over the finite product of the local ray quotients, apply the semilocal Gaussian reciprocity row and remove its study and smoothing units. The construction and its integral normalizations are as in R15, R79, R199, and R205; replacing one pair of independent auxiliary ray coordinates by finitely many disjoint pairs commutes with their corestrictions. At a character ramified at every auxiliary place their central values are the primitive ones with the fixed Betti normalization. At augmentation each donor contributes its two deleted Euler factors at each prime, so that \(K_{b,T}(1)=4\prod_{v\in T} n_v/v\); the target \(K_{d,T}(1)\) is zero. Index these last two by their curves, independent of which of \(\lambda,\lambda\kappa\) occurs first.

Take any tuple with every \(\nu_v\ne1\), including nontrivial lower orders. Its local \(q\)-analogues in R199 are disjoint conductor-one unit shells. Their squared normalized factors are \(v/(v-1)^2\); the raw compact sum supplies \((v-1)^2\) in the absolute square. The unramified parts contributed at one place by the operations at the others have unit complex absolute value in the unique Gauss shell, exactly as for the split old Legendre star in R199. At the active old star \(73\) or \(137\), the original factor cancels against the fixed period ratio. At the nonsplit old places an unramified odd-order anticyclotomic character has trivial projective value; elsewhere the normalized spherical factors are one. Thus the positive absolute constant for the complete pair squared is \(4A_0^2 M_T\). The reflection just proved removes the absolute value after centering. Consequently
\[
 H_T^2-4A_0^2 M_T K_{\lambda\kappa,T}(\mathbf X)\,
                          K_{\lambda,T}(\mathbf X^{-1})
                  \in \sum_{v\in T}(\mathcal N_v),\qquad
           \mathcal N_v=\sum_{j=0}^{m-1}X_v^j.                              \tag{5}
\]
This is integral support on the exceptional character axes. To see it, quotient by the indicated ideals; the quotient is the tensor product of the monic polynomial quotients by \((X_v^m-1)/(X_v-1)\). It is free over the coefficient ring, and in characteristic zero its geometric points are precisely the tuples just tested. Hence the class vanishes already integrally, without a norm-line projector or a division by \(p\). This does not assert the naive primitive equality at a tuple with a trivial entry.

At \(p>3\), the three coefficients of \(1,t_v,t_v^2\) in \(\mathcal N_v\) are \(m,\binom m2,\binom m3\), all divisible by \(m\). Therefore (5) is exact modulo \(m\) through total degree two. Assume \(p\nmid \prod_{v\in T}n_v\); no further genericity of residual eigenvalues is needed for the following identity. The donor is now a unit. The target constant and linear terms vanish by (5). Inverting every target coordinate, if this is its placement in (5), acts identically on its homogeneous quadratic part. With \(C_T=\prod_{v\in T}n_v\), equations (3)–(5) give the full answer
\[
 [K_{d,T}]_2
      =-\frac{C_T}{16A_0^2}
               \left(\sum_{v\in T}
                    \frac{\vartheta_v\delta_v}{n_v}
                      J_v(B_{\lambda,v})\,t_v\right)^2
      \quad\bmod p^e.                                                        \tag{6}
\]
The coefficient of \(t_vt_w\) for a pair of distinct primes has the factor \(2\) coming from the ordinary square. For \(T=\{q,r\}\) it is \(-\vartheta_q\vartheta_r\delta_q\delta_r\,J_q(B_{\lambda,q})J_r(B_{\lambda,r})/(8A_0^2)\). For any \(T\), (6) includes every diagonal and every mixed coordinate, and hence also every one-parameter specialization. In particular over \(\mathbf F_p\) the presence of a nonzero homogeneous degree-two term for *any finite product* of the indicated auxiliary groups implies a nonzero original first digit at one prime of the product. If all the original first digits vanish, the full multivariable target has augmentation order at least three at this stage; reduction of (5) in fact puts it in the fourth power at \(p>5\), since the full integral period starts in degree two, the donor is invertible, and each \(\mathcal N_v\bmod p=t_v^{p^e-1}\). No lower bound for the actual order of either complete period follows from the rank of this quadratic expression alone.

One may keep all primitive local branches simultaneously as a compatible measure. Take any sequence of orderly primes in the preceding sense, with any choices of finite cyclic \(p\)-quotients (orders may vary). Regard \(g_v\) as an element of the product group with its own coordinate zero. For a finite \(T\) put
\(\widetilde P_T=P_T\prod_{v\in T}({\cal E}_v|_T)^{-1}\).
These inverses exist over the unramified study integers in the finite \(p\)-group ring by (3). By (2) the entire family is compatible under deletion of coordinates and defines an element of the completed horizontal group algebra. Its mass is zero and its coordinate in each one-variable first augmentation quotient is \(iJ_v(B_{\lambda,v})/e_v\). Allowing all finite subsets is literal; assertions about its order refer to the inverse-limit augmentation filtration, so no Noetherian hypothesis for an infinite product is being used. The fixed-order first derivatives are the actual ones in (4). In particular knowing that this measure is nonzero somewhere on its finite-order character space does not put it outside the second augmentation step.

## Two independent traces to the fixed rational level

The following stronger characteristic-zero identity retains the unramified axes themselves. Here \(q,r\) are distinct sufficiently large primes on the old principal \(F\)-ray of R205; each has an \(F\)-generator of norm that prime congruent to one at all fixed old quaternion kernels. Its conjugate has the same old property. The cyclic quotient orders \(m_q,m_r\), prime to six, can differ in this scattering identity. Take chosen roots of \(-3\) in each local field and the input columns \(w_{v,\pm}=(\pm s_v,1)^t\) for \(v=q,r\). Write \(f_v(a,b)=X_v^{J_v(a/b)}\) when both entries are nonzero modulo \(v\), zero otherwise. Define four actual raw theta series, before either trace,
\[
 A^{\epsilon,\eta}(\tau)=
  \frac1{12}\sum_{\gamma\in\mathcal O_B} L_\lambda(\gamma)\,
          f_q(M_\gamma w_{q,\epsilon})f_r(M_\gamma w_{r,\eta})
               \exp(2\pi i N\gamma\,\tau).
\]
At a single active place write \(A_v\) for R205's one-column series; its two orientations agree. With both active, only \(A^{\epsilon,\eta}=A^{-\epsilon,-\eta}\) follows directly from the old simultaneous involution. We keep both mixed series. Let \(\tau_q\) flip the first sign and \(\tau_r\) flip the second; put \(S_v=1+U_v\tau_v\), with \(U_v\) the coefficient selector \(a_n(U_v A)=a_{nv}(A)\). \(\mathcal N_v\) acts in its own cyclic variable. Then
\[
 S_q S_r A^{++}
   =P_{\{q,r\}} f'^{[S]}
       - \frac{q-1}{m_q}\mathcal N_q P_{\{r\}} V_q f'^{[S]}
       - \frac{r-1}{m_r}\mathcal N_r P_{\{q\}} V_r f'^{[S]},               \tag{7}
\]
where \(V_v f(\tau)=f(v\tau)\). In particular the terms at full norm support replace the erroneous uncorrected four-term equality on the two axes.

In fact R205's full \(\mathrm{SL}_2(\mathbf Z_v)/\Gamma_0(v)\) local trace is \(S_v\) plus the correction \(c'_v(q_v-U_v)\mathcal N_v\) on the series with that place made bare, where \(q_v=v\) and \(c'_v=(v-1)/(m_v v)\). Applying the local Fourier transform and changing lattice by \(\gamma=Yg_v\), where \(g_v\in F\) kills the opposite input line modulo \(v\), preserves the *entire other test*: its two eigenvalues at the other prime are units, and multiplication on that other input column scales its two entries by the same unit. At the old places its congruence retains \(L_\lambda\). Consequently the unnormalized traces really commute and their composite gives a form of fixed level,
\[
 S_qS_r A^{++}
   +c'_q(q-U_q)\mathcal N_q (1+U_r)A_r
   +c'_r(r-U_r)\mathcal N_r (1+U_q)A_q .                                  \tag{8}
\]
The double norm correction multiplies the all-index zero bare series of R205. The one-place factors in (8) are exactly \(P_{\{r\}} f'^{[S]}\) and \(P_{\{q\}} f'^{[S]}\).

Here is the coefficient check at every \(n\) prime to \(Sqr\). With the complete image tests on all integral ideals of norm \(nqr\) one gets \(a_n(f')P_{\{q,r\}}\): keep its norm-\(qr\) containing ideal fixed and apply the norm-\(n\) good Hecke operator to the residual ideal. In computing the contribution from \(U_qU_r A^{--}\), the omitted contributions among these image-line bins are those with one or both of the two chosen columns zero. The \(q\)-kernel condition means precisely \(\gamma=\alpha g_q\) for an integral \(\alpha\) of norm \(nr\), by integral divisibility at \(q\) and invertibility elsewhere. After this removal the image at \(q\) is \(\alpha w_{q,+}\). At \(r\) the test remains literally the \(w_{r,-}\)-column of \(\alpha\) since \(g_q\) acts through an eigenvalue on that vector. The same statements hold in the other direction. The double-zero subset consists of all \(\gamma=\alpha g_q g_r\) with \(N\alpha=n\), as the local conditions are coprime and \(g_q,g_r\) commute in \(F\). In it the two full images become the two positive columns of \(\alpha\). Equivalently, partition the complete image test into four disjoint sectors according as the selected column vanishes at neither, only \(q\), only \(r\), or both. The four contributions after these substitutions are precisely the coefficients of \(U_qU_r A^{--}, U_r A^{+-}, U_q A^{-+}, A^{++}\), where the undeleted other variable is still the open-column test. All substitutions use the same division by twelve in the element sums; degenerating to an axis changes only the indicated test. Thus \(a_n(S_qS_r A^{++})=a_n(f')P_{\{q,r\}}\).

At \(n\) prime to \(Sqr\), the remaining terms of (8) contribute
\[
 a_n(f')\big\{c'_q(q-a_q(f'))\mathcal N_q P_{\{r\}}
             +c'_r(r-a_r(f'))\mathcal N_r P_{\{q\}}\big\},
\]
by the prime-to-\(qr\) Hecke recursion. All terms at the \(S\)-deleted indices and at zero vanish. Both traces together removed the two levels before comparison: for \(\min(q,r)\) larger than the valence bound at the single fixed old principal level, the equality of (8) with this total scalar times \(f'^{[S]}\) is therefore valid in every coefficient. Finally \(U_v f'^{[S]}=a_v(f') f'^{[S]}-vV_v f'^{[S]}\) at the two good primes. Substituting this into (8) gives exactly (7). The argument leaves every \(q^i r^j\) coefficient in the characteristic-zero identity and does not presume independence of the two column orientations.

The fixed line on the right and the compatible complete stars on the left allow a class of auxiliary products of any length to serve as a test for a *single* surviving auxiliary digit via (6). For \(q,r\) this comparison also pays the two characteristic-zero norm-line terms explicitly via (7). No infinite set of study primes with a nonzero original first digit, nor a lower bound for the small moments in R205, has been deduced. The horizontal Dirichlet-character results of Kriz–Nordentoft concern rational cyclotomic twists; in odd order their higher-rank input requires an initial nonzero Kurihara derivative (their §1.1.1, Theorems 1.1 and 1.4). These are different from unconditional nonvanishing of the above Gaussian antidiagonal first variation. See [Kriz–Nordentoft, Horizontal p-adic L-functions](https://arxiv.org/pdf/2310.20678).

For an independent finite check of the new two-place overlap, the accompanying script enumerates the full integral norm-\(n\cdot61\cdot241\) order for \(n=1,5\), using two distinct input lines and all \(5\times5\) angular bins. It verifies each of the four disjoint sectors separately against its divided shell. The total element counts are 180048 and 1080288. The four open-sector counts are respectively \((169428,2700,660,12)\) and \((1015992,16584,4152,72)\). It also counts the reductions of the three actual elliptic curves in each instance of (3). For both rows the pairs \((n_v,e_v)\) are \((72,-12)\) at 61 and \((212,28)\) at 241. The finite tests concern the local divisibilities and true sign normalization; they do not require the two sample primes to be in the old principal \(F\)-ray. The characteristic-zero Hecke assertion on that ray was proved above.

## Root verification

The root read the complete actual package 67889127a443681fb2434e5fe9834e499b3175d9, including its 19,156-byte proof and 3,440-byte integer script. Partial augmentation (2) retains the other image slopes and the true two horizontal old values. The exceptional-character quotient in (5) is free over the integral coefficient ring; no division by a p-power character count is used. Its degree-two truncation gives (6), including the mixed coefficient 2 and all diagonal entries. The commuting local traces retain both norm-line corrections, and the double-kernel stratum uses the same division by twelve. The supplied one-time exact checker verifies all 25 bins in each of the four sectors; these finite counts certify the substitutions and signs, not the desired infinite set. No repeated run was needed for the unchanged script.

The root read the primary introduction and Theorems 1.1 and 1.4 of Kriz--Nordentoft, arXiv:2310.20678v3. Its higher-rank odd-order assertion assumes an initial nonzero Kurihara derivative and uses rational cyclotomic twists. It does not prove nonvanishing of the original Gaussian antidiagonal first digit in (6).
