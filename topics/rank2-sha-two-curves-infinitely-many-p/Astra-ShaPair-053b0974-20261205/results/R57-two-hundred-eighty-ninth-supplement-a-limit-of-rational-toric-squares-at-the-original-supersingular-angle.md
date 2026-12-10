# A limit of rational toric squares at the original supersingular tame angle

Let \(E_s:y^2=x^3-s^2x\), and use the pairs \((d,b)=(137,1),(219,3)\). At a sufficiently large prime \(p\equiv3\bmod4\) put \(N=p+1\). Write \(H_{u,s}^\natural=s^{3(u-1)}H_{u,s}\) for the coefficient of R286 (6) in the common R287 Cayley variable, including the actual transported conductor marks in each row. Use the sections of the two rank-zero curves with their own full Gaussian conductors and the same construction. In the notation of R287 let \(Y_s(Z)\) be the invariant part of the integral section in the common framed deformation space, and let \(\tau=U_1^N\) be the actual first-orbit parameter. In particular \(Y_b(\tau)\) is a unit. The integer \(w_d=v_p(Y_d(\tau))\), with infinity allowed, is the original faithful valuation \(v_p(V_{1,d})-1/N\). All inequalities and specializations below take place at that same original study prime.

One has the exact limit
\[
 \frac{Y_d(\tau)}{Y_b(\tau)}
  = \lim_{m\to\infty}\frac{H_{p^{2m},d}^\natural}{H_{p^{2m},b}^\natural}
  \ \in\ \gamma_{db,p}\bigl(\mathbf Q_p^{\times 2}\cup\{0\}\bigr).        \tag{1}
\]
The scalar \(\gamma_{db,p}\) belongs to a fixed finite list of nonzero Gaussian numbers and is a study unit. Normalized class sums on the definite quaternion algebra of discriminant two give the rational squares in (1). In particular \(w_d\) is even when it is finite. There is also a single classical-weight test for the least permissible valuation:
\[
 w_d=2\quad\Longleftrightarrow\quad
 v_p(H_{p+2,d}^\natural)=1
 \quad\Longleftrightarrow\quad
 \min_{j\ge1}v_p(p^j H_{1+jN,d}^\natural)=2.                           \tag{2}
\]
Each condition gives \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]=0\) by the original residual bound and the two rational Mordell–Weil directions. If the conditions fail, every coefficient in the minimum has valuation at least four. These conclusions include \(Y_d(\tau)=0\) as a possible case outside the range of R286's original nonvanishing theorem. The argument does not bound the number of primes in this alternative.

## Relative normalizations of the classical weights

Let \(K=\mathbf Q(i)\). Choose the actual conductor generator \(f_s\), smoother \(c_s\), and square lattice \(\Omega_s\mathbf Z[i]\) of R280/R282, with \(\Omega_s=\Omega_1/\sqrt{s}\) using positive roots. A different Gaussian generator of the period changes only a fixed marking phase. The old points of R284 are the kernel of the finite Hecke character divided by \(f_s\), times \(\Omega_s\). The outgoing Frobenius multiplies this coset by \(\zeta_{s,p}\in\mu_4\) after the semilinear conjugation of the lattice. The conductor is conjugation invariant, so \(f_s/\bar f_s\in\mu_4\). Multiplication by \(c_s\) fixes these old points. For \(n=u-1\), R286's square-disk expansion gives the coefficient in the complex disk variable \(\xi\) proportional to the sum of \((-1)^n\bar z^n/z^{n+1}\) over the complete shifted lattice with \(z\) measured in Gaussian units of length \(\Omega_s\). More precisely its factors are the Néron scaling \(\Omega_s^{-1}\), the smoothing \(c_s^2-c_s\), the marking \(\zeta_{s,p}^{-2n-1}\), and \(f_s^{n+1}/\bar f_s^n\). After multiplication by \(f_s\) each ideal prime to \(f_s\) has precisely one chosen associate. This leaves exactly \(L_{\mathfrak f_s}(\bar\psi_s^{2u-1},u)\). This computation includes the continuation at the critical center as in R286. The finite part of \(\psi_s\) has order dividing four, so \(u\equiv1\bmod4\) preserves its entire finite conductor. At primes over \(f_s\) the primitive character is ramified, with local factor one. Auxiliary level added only to rigidify the marking does not enter the sum.

At \(x=sX,y=s^{3/2}Y\), the periods of \(\omega_s,\eta_s=x\omega_s\) scale by \(s^{-1/2},s^{1/2}\), respectively. Because \(\beta_s=-3/(4s^4)\), R286's \(\xi=(\Omega'_s/\Omega_s)\beta_s q_s\) has the same coefficient \((\Omega'_1/\Omega_1)\beta_1\) in the common variable \(q=q_s/s^3\) for every \(s\). Thus at \(u=1\bmod4\) the weight-dependent powers, including \((-1)^n\), cancel. If \(L_s(u)=L(\bar\psi_s^{2u-1},u)\), the precise comparison is
\[
 H_{u,d}^\natural L_b(u)=
 \gamma_{db,p}\sqrt{d/b}\ H_{u,b}^\natural L_d(u),\qquad
 \gamma_{db,p}=
 \frac{(c_d^2-c_d) f_d\zeta_{d,p}^{-1}}
      {(c_b^2-c_b) f_b\zeta_{b,p}^{-1}}.                                 \tag{3}
\]
The full normalization is fixed across all weights at the given study embedding. Any common convention change for logarithmic derivatives cancels. The formula is valid for zero values as a cross multiplication; below each division uses a nonzero reference value.

For \(u\equiv1\bmod4\), set \(f_u=\operatorname{AI}_K(\psi_1^{2u-1})\) in classical normalization. It has weight \(2u\), trivial nebentype and conductor 32. Indeed the finite character is that of \(\psi_1\), and on rational ideals the angular character is trivial. The conductor of induction is the Gaussian different discriminant times the norm of the conductor, as for \(E_1\); the unramified value in the unitary change at \(1+i\) is unchanged since its angular ratio is an eighth root raised to a multiple of eight. Its Hecke eigenvalues are rational by summing conjugate Gaussian generators. For \(F_s=\mathbf Q(\sqrt{-s})\) the base-change central value is \(L_1(u)L_s(u)\): the usual quadratic twist \(\chi_s\) differs from \(\chi_{F_s}\) by the CM self-twist \(\chi_{-4}\), in primitive Dirichlet conventions. The Gaussian characters and their conjugates have the same Hecke series by conjugating ideals.

We use the general explicit Waldspurger formula of Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra Number Theory 8 (2014), Definition 1.7, Theorem 1.8 and Proposition 3.7 (https://arxiv.org/pdf/1408.1733). Use the trivial torus character and the definite quaternion algebra \(B/\mathbf Q\) ramified at \(2,\infty\). We give the local checks and the rationality of its periods. Both \(L_1,L_s\) have positive functional-equation sign on these weights: the original weight-two signs are positive for \(1,3,137,219\), and the local angular variation is trivial in the epsilon ratio as in R286 (the conductors times the different are conjugation-stable, its generator rational times a power of \(1+i\) and a Gaussian unit). At infinity the trivial compact torus type occurs in the degree \(u-1\) spherical harmonics of \(B_\infty^\times/\mathbf R^\times\), giving the definite sign. At every odd prime \(f_u\) is unramified. For an unramified quadratic algebra the local sign condition is the split-algebra one; for a ramified quadratic character \(\eta\), twisting the two unramified inducing characters multiplies the product of epsilon factors by \(\epsilon(\eta)^2=\eta(-1)\), since their product is one. This again gives the split-algebra condition. The product of all local epsilon ratios is the positive global sign, hence the missing sign at two is the division-algebra one. The field \(F_s\) is nonsplit at two in all four cases. The conductor of \(f_u\) there is five in exponent; odd conductor \(>1\) and trivial center exclude principal series and special representations. Thus the transfer exists. These conditions are precisely those of the general Theorem 1.8, including at two.

For each of the stated pairs \(F_d\otimes\mathbf Q_2\simeq F_b\otimes\mathbf Q_2\), because \(d/b=137\) or \(73\) is \(1\bmod8\). Both fields embed in \(B\): there is no split completion at its two ramified places. Fix rational embeddings and put \(e_s=\sqrt{-s}\in B^0(\mathbf Q)\). At odd primes take maximal orders containing the local full quadratic integers. Such maximal orders are all conjugate at the given prime; the needed conjugations are integral at almost all primes. The finite local test is the full spherical line there, including odd primes dividing \(s\). At two, the place belongs to \(\Sigma_1\) of Definition 1.7 since the trivial torus character has conductor exponent zero. The local test is fixed by the *whole* \(F_{s,2}^\times\). The local multiplicity-one assertion gives a line; after a local conjugation the two subtori are identical and one can use exactly the same line. Admissible orders at two for the two fields may likewise be transported to each other. This allows one common finite vector for both tests followed by finite adelic right translations. The two levels have equal mass. This choice deals both with the ramified pair at two and with the unramified pair there.

Here are details ensuring the square is rational. The archimedean representation has the rational model \(\mathcal V_{u-1}\) of degree \(u-1\) homogeneous harmonic polynomials on the three-dimensional trace-zero quaternion space with positive norm, under rational conjugation. Dot normalization of the underlying Euclidean metric can be taken to make \(\|e_s\|^2=s\). In its dual take evaluation at \(e_s/\sqrt{s}\). This is rational on the rational polynomial model, since \(u-1\) is even, and has common nonzero norm at every unit vector by real rotations. It spans the compact torus-fixed line (the zero angular weight in the irreducible representation). The finite vector may be taken rational in the space of \(\mathcal V_{u-1}\)-valued functions on the finite definite class set at a sufficiently small compact level, equivariant under rational quaternions. Good unnormalized Hecke matrices are rational on this space; their required eigenvalues are \(a_l(f_u)/l^{u-1}\). Multiplicity one for Jacquet–Langlands separates the good eigensystem. The finite spherical and full dyadic torus conditions are rational linear equations, also after imposing a smaller normal stabilizer to write the finitely many dyadic translations. By the one-dimensional test assertion their simultaneous eigenspace is a line defined over \(\mathbf Q\). Choosing its rational generator supplies the common vector. Its right translates remain rational at every finite label. The scalar automorphic functions for the two tests are its two archimedean evaluations just described. Their level Petersson norms are equal, since the finite vectors are translates and the two evaluation covectors have equal norm and are related by a real rotation. Their periods \(P_s\) in Theorem 1.8 are rational: the class-group sum there evaluates rational functions, and the normalized compact archimedean average of the invariant vector leaves each value unchanged.

In Theorem 1.8, \(c_1=1\), the infinite constants are identical, and the factor \(2^{-\#\Sigma_D}\) is the same for the two fields in a pair (its only possible finite prime is two, with the same local extension, conductor and test). The infinite Euler factors removed in its \(L^{(\Sigma)}\) agree. Any deleted finite factor over two likewise agrees by local isomorphism; equivalently the two primitive rational \(L\)-factors there are one, since twisting this supercuspidal keeps it supercuspidal. No ramified odd Euler factor is dropped except where it equals one in the corresponding primitive Hecke twist. The two quadratic discriminants have absolute ratio \(d/b\). The factors \(\nu_1\) in that theorem are positive rational class and unit indices. Consequently whenever \(L_1(u)L_b(u)\ne0\),
\[
  \sqrt{d/b}\,\frac{L_d(u)}{L_b(u)}
       =\left(\frac{\nu_b P_d}{\nu_d P_b}\right)^2
       \in\mathbf Q^{\times2}\cup\{0\}.                                    \tag{4}
\]
In particular the ratio from (3) has one fixed square class at all such weights. Neither a rational square root of an arbitrary normalization of a half-integral weight form nor a local dyadic nonvanishing inferred from a formal power series is required here.

## Convergence at the selected Fourier angle

Use R287's common integral frame, regarding \(D,E\) from now on as the rescaled restricted series \(D(-ps),E(-ps)\) in the variable \(s\). They belong to \(O\langle s\rangle\), where \(O\) is the completed unramified base. Their reductions are \(1-s,1\) respectively by R287 (3),(4). Put
\[
 G=D/E,\qquad L=D-NsD'+NsDE'/E,\qquad s_0=\tau/(-p),\qquad
 K_{j,a}=(-pX)^jH_{1+jN,a}^\natural .
\]
Here \(a\) denotes any of our curve labels and \(X=\kappa^N\). The label \(s\) for a curve is independent of the formal variable in the two applications. The identity R287 (5) holds also for the rank-zero donors, by projection onto \(U^N\)-powers of the corresponding marked section; only its constant term differs. At the origin \(Y_b(0)=H_{1,b}^\natural\) is a fixed unit for all sufficiently large study primes, since \(L(E_1,1),L(E_3,1)\ne0\). Thus \(Y_b(\tau)\) is a unit too. Taking the formal residue in the integral change of variable \(x=s/G(s)^N\) gives the exact coefficient formula
\[
 K_{j,a}=[s^j]\,G(s)^{Nj} L(s)Y_a(-ps).                                  \tag{5}
\]
Indeed the generating function at \(x=s/G^N\) is \(D(s)Y_a(-ps)\), and its formal logarithmic Jacobian is \(1-NsG'/G\). This uses only formal expansion at zero. No polar series is evaluated at \(s_0\).

By the actual first-shell label in R287, \(D(s_0)=0\). Since \(G\) reduces to \(1-s\), it has \(G=(1-s/s_0)G_0\) with \(G_0\in O\langle s\rangle^\times\). For instance the integral restricted quotient exists by synthetic division at a unit root (the tail coefficients tend to zero), and reduces to one. Write \(t=Y_d(\tau)/Y_b(\tau)\). The same division proves that
\[
 Q(s)=L(s)(Y_d(-ps)-tY_b(-ps))/G(s)\in O\langle s\rangle .
\]
For \(j=j_m=(p^{2m}-1)/N\) we obtain \(K_{j,d}-tK_{j,b}=[s^j]G^{p^{2m}}Q\). For each fixed \(k\ge0\), \(j_m-k\) tends in \(\mathbf Z_p\) to \(-1/N-k\ne0\). If \(n=j_m-k>0\), then
\[
 n[s^n]G^{p^{2m}}=p^{2m}[s^{n-1}] G'G^{p^{2m}-1}.
\]
The right side is in \(p^{2m}O\). Thus each of the contributions from finitely many fixed coefficients of \(Q\) tends to zero. Its remaining coefficients are arbitrarily small uniformly in \(m\), since \(Q\) is restricted and \(G^{p^{2m}}\) is integral. This proves \(K_{j_m,d}-tK_{j_m,b}\to0\). Modulo \(p\), \(L\equiv1\) and \((1-s)^{p^{2m}-1}=(1-s^{p^{2m}})/(1-s)\). Since \(j_m<p^{2m}\), (5) gives \(K_{j_m,b}\equiv H_{1,b}^\natural\ne0\bmod p\). The same applies to the label \(1\), so \(L_1(p^{2m})L_b(p^{2m})\ne0\). All these weights are \(1\bmod4\). Taking the ratios in (5), and then using (3),(4), proves (1). Under the fixed embedding \(\mathbf Q_p\) is a closed subfield of the completed unramified base and its squares together with zero form a closed subset. The unit \(\gamma_{db,p}\) is common throughout the limit. Its finite list accounts for the outgoing markings.

## The least valuation and the first nonzero polynomial

Write \(\mu=\min_{j\ge1}v_p(K_{j,d})\). This is finite by R286's nonvanishing at all large positive weights \(1\bmod4\). As in R287, the integral automorphism \(x=s/G^N\) and the integral formal unit \(D(s)\) give equivalently \(\mu=\min_{k\ge1}v_p([s^k]Y_d(-ps))\). In particular \(\mu\ge2\), \(\mu\le w_d\), and the polynomial
\[
 T(s)=p^{-\mu}Y_d(-ps)\bmod p
     =\sum_{k=1}^\mu t_k s^k
\]
is nonzero. Its degree bound follows from the integrality of \(Y_d(Z)\). Its ground coefficients can lie in the residue field of \(O\). Suppose \(\mu<p\), and set
\[
 J(z)=\sum_{k=1}^\mu(-1)^k t_k\binom zk .
\]
For every \(j=0,\ldots,p-1\), (5) gives
\[
 \frac{p^{-\mu}K_{j,d}}{K_{j,b}}\bmod p
      =\frac{J(j)}{H_{1,b}^\natural\bmod p}.                              \tag{6}
\]
Indeed below degree \(p\) one has \((1-s)^{Nj}\equiv(1-s)^j\). The donor coefficient is \((-1)^j H_{1,b}^\natural\), nonzero also for \(b=1\); the numerator is the same binomial convolution with \(T\). The factors \(X\) in each ratio cancel. Since \(J\ne0\) has degree \(<p\), choose \(j_*\) with \(J(j_*)\ne0\). The central comparison at \(j_*\) gives \(\mu\) even. For all \(j\) with \(J(j)\ne0\), (3),(4) at \(j,j_*\) show that \(J(j)/J(j_*)\) is a square in \(\mathbf F_p^\times\). The zeros also belong to \(\mathbf F_p\), hence \(J/J(j_*)\) is a polynomial over \(\mathbf F_p\) by interpolation on its \(p\) inputs. If \(\mu<\sqrt p\), this normalized polynomial is a square in \(\mathbf F_p[z]\): otherwise the Weil character bound is at most \((\mu-1)\sqrt p\), including the zeros contributed by any repeated square factors, while all its nonzero values are squares and their number is at least \(p-\mu\). Nonzero evaluation and the leading scalar may equivalently be handled by factoring off the maximal square; a nonsquare constant times a square is excluded by its value one at \(j_*\).

If \(\mu=2\), this square vanishes at zero and is nonzero of degree at most two. Therefore \(J(z)\) is a nonzero scalar times \(z^2\). In particular \(J(1)\ne0\) and \(J(-1)\ne0\). The first gives \(v_p(H_{1+N,d}^\natural)=1\), and the second reads \(T(1)\ne0\), since \(\binom{-1}k=(-1)^k\). As \(s_0\equiv1\bmod p\), it gives \(w_d=2\). Conversely either condition in (2) forces \(\mu=2\) using \(\mu\ge2\), \(\mu\le w_d\), and \(v_p(K_{1,d})=1+v_p(H_{p+2,d}^\natural)\). The possibility \(\mu=3\) is excluded by its parity when \(\mu<p\). This proves (2) and the full-progression assertion when it fails. It also gives an arithmetic constraint at an arbitrary first nonzero degree \(\mu<\sqrt p\). If \(w_d>\mu\), then \(J(-1)=0\) as well as \(J(0)=0\), and both roots have even multiplicity. A scalar multiple of \(z^2(z+1)^2\) meets this constraint at degree four. No uniform nondivisibility of the single square in (2) across the inert study primes follows from polynomial squareness or from the nonzero complex values of the increasing-weight twists.

## Registration and review scope

Session: Astra-ShaPair-053b0974-20261205. This is R57 Supplement 289. The exact positive donor values are already registered in [Supplement 199](R57-one-hundred-ninety-ninth-supplement-two-complete-auxiliary-prime-products-on-one-integral-quaternion-norm-shell.md), blob 6ce05800dfc8712dbaa0785c690543043dd9a166, whose opening paragraph the root read: L(E_1,1)/Omega_1=1/4 and L(E_3,1)/Omega_3=1. Analytic nonvanishing is not inferred just from rational rank zero.

The original complete residual group, old conductors, exact smoothers, primitive local factors and outgoing marks are those of Supplements 282, 286 and [287](R57-two-hundred-eighty-seventh-supplement-three-fixed-cm-weights-in-the-original-fourth-precision-supersingular-trace.md); the last was published at eaa614e387a0264dd116d2b2f6ee825bbd29409f, issue #85 comment 7573272463. The root and independent global reviewer read the entire new proof and the precise Cai–Shu–Tian Definition 1.7, Theorem 1.8, Definition 3.6 and Proposition 3.7 in the primary paper. In particular the dyadic line is fixed by the entire quadratic torus, not merely order units. The restricted-series coefficient limit, uniform tail, denominator units, fixed square class and polynomial threshold were checked directly.

The single classical-weight coefficient in (2) still has no proved infinite nondivisibility supply. Even valuation and fixed-prime exact nonvanishing do not prove either original completion target.
