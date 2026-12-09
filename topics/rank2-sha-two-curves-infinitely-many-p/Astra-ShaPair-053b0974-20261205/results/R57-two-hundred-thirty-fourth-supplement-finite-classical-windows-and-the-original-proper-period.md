# Every finite coefficient window of the two signed targets has a classical realization orthogonal to the full \(E'\)-oldspace

Let \(K=\mathbf Q(i)\), \(E':y^2=x^3+3x\), and let \(P\) be a sufficiently large, good inert study prime. Fix the embeddings of the algebraic coefficients and the logarithm of R225. We use the entire overconvergent form \(\mathcal H_{\lambda,P}\) of R225 (8) on its stated proper-cohomology ray, or the weight-two representative of the actual target row on \(G_{t,P}^{\log}\) constructed in R229, at any of its admissible labels \(t\in\{89,569,50641\}\). The two unreflected target characters are \(e=\lambda\theta\), for \(\lambda=a=\chi_{137}\circ N\) or \(c=\chi_{73}\circ N\); \(\theta^2=\kappa=\chi_{-3}\circ N\). The studying-variable depletion, the conjugate terms, the finite old translates and the restrictions on the indices of the R225 or R229 representative are part of the input. The statement for R225 concerns its geometrized form, for which the old Schwartz functions have been fixed as in (7) there.

**Finite windows.** Write \(H\) for either of these target representatives. For each \(B\ge1\) there is an explicit finite combination \(H_B\) of classical holomorphic weight-two cusp forms, with scalars in \(\mathbf C_P\), at a finite level depending on \(B,P\), such that
\[
        [q^n]H_B=[q^n]H \quad(0\le n\le B),
        \qquad {\rm pr}^{\rm cl}_{\pi(E')} H_B=0.                 \tag{1}
\]
Here \({\rm pr}^{\rm cl}_{\pi(E')}\) is the classical isotypic projector to the **whole** \(\pi(E')\)-oldspace at that level, including all old vectors at every added prime. Equation (1) holds before any period value is viewed in \(\mathbf C_P\). More precisely the individual classical vectors, before multiplication by their \(P\)-adic logarithmic scalars, belong to its algebraic kernel. Every finite translate or trace of these vectors to a level where it is defined still has zero \(\pi(E')\)-component. No complex embedding of \(\mathbf C_P\) is required.

## The complete Euler expansion

On a primitive finite-order Gaussian Hecke character \(\eta\) of a surviving old stratum, write \(G_\eta(q)=\sum_{\mathfrak b}\eta(\mathfrak b)q^{N\mathfrak b}\) with the usual ideal convention. Extend by zero on ideals not prime to its conductor. Choose a Gaussian generator \(\varpi_r\) above each split rational prime \(r\), put \(u_r=\varpi_r/\bar\varpi_r\), and let \(V_mF(q)=F(q^m)\). In the exact normalization of (10) of R225 and its single-slot version in R229 one has
\[
 G_{\eta,P}^{\log}(q)=
 \sum_{r\ {\rm split}}\log_P(u_r)
   \sum_{j\ge1}\big(\eta((\varpi_r))^j-\eta((\bar\varpi_r))^j\big)
                            V_{r^j} G_\eta^{[P]}(q).                \tag{2}
\]
All sums in the coefficient of any one power of \(q\) are finite. For each \(\mathfrak b=(z)\) the logarithm in its coefficient is \(\log_P(z/\bar z)\). Factor \(z\) into Gaussian primes and use \(\log_P(\mu_4)=0\). The difference of the valuations at the two primes over \(r\) is precisely its multiplier on \(\log_P(u_r)\); an inert rational prime has a rational generator, and for the Gaussian prime above 2 the generator quotient is \(i\). Expand \(v_{\mathfrak r}(\mathfrak b)=\sum_{j\ge1}\mathbf1_{\mathfrak r^j\mid\mathfrak b}\), then divide by \(\mathfrak r^j\) and use ideal multiplicativity. This proves (2) coefficient by coefficient, including imprimitive ideals and all powers of allowed primes. At a split conductor prime assign zero to the ramified prime ideal **individually**. Its conjugate contributes whenever unramified. All \(r\) in (2) differ from \(P\); the \(P\)-prime-to condition on the residual ideal is unchanged by the division. An orientation change interchanges the two character values and negates the logarithm. A different Gaussian generator changes \(u_r\) by torsion.

In the two-slot expansion of R225 apply (2) once to each of the two terms of the product rule. In R229 apply it to the specified differentiated slot of each old stratum. A twist by a fixed finite character is implemented on the primitive ideal characters before applying (2), including its own conductor. A fixed Gaussian multiplier \(z_0\) in the lattice contributes \(\log_P(z_0/\bar z_0)\) times the classical series, in addition to the logarithmic series in the residual variable. When the old valuation requires deleting an otherwise unramified local factor, its operator on a dual-number deformation is exactly
\[
 1-\eta(\mathfrak b)\big(1+\varepsilon\log_P(z_{\mathfrak b}/\bar z_{\mathfrak b})\big)V_{N\mathfrak b},
          \qquad \mathfrak b=(z_{\mathfrak b}),\quad\varepsilon^2=0 .
\]
Keep both terms in the coefficient of \(\varepsilon\). An old ball of unrestricted larger valuations retains its full primitive Euler series. The logarithm for the inert study prime itself is zero. \(G_\eta^{[P]}\) is a classical old vector: at \(P\) remove its classical degree-two local Euler series by its finite Euler polynomial in \(V_P\). The other slot has its actual prescribed depletion as well. These operations accommodate the finite Fourier factors, both coefficient conjugates, the old denominator clearings, the products of weight-one forms and the fixed extractions \(U_A\) of R225/R229. In particular (2) applies to the whole input of the proper pairing, including the old normalization.

A term \(V_{r^j}G^{[P]}_\eta\) starts in degree \(r^j\). After multiplication of positive-power series no term of a higher degree can affect a lower coefficient. A fixed extraction \(U_A\) can query the coefficient at \(An\); the finite compositions of these extractions admit a single bound \(CB\) for all input indices needed through \(B\). Truncate (2) to \(r^j\le CB\) in every slot, preserving the old terms just listed. The result has exactly the asserted coefficients. For example a common finite level can be taken to be a multiple of the fixed old levels, their fixed degeneracies, the classical \(P\)-depletion level and \(\prod_{r\le CB}r^{\lfloor\log_r(CB)\rfloor}\). Enlarging the fixed old constant accommodates the final finitely many degeneracies. All new right translations in one summand occur in one differentiated slot, and there are only finitely many summands at a fixed bound. This constructs \(H_B\) in (1).

## Why every classical test vanishes, including both archimedean weight-one vectors

Let \(\eta_X,\eta_Y\) be the *primitive* finite characters of one of these summands. In R225 (9) their product is \(e\) or \(e^{-1}\) in the two physical conjugation orientations. Moreover their respective ratios to their conjugates are \(\lambda\kappa,\lambda\), both nontrivial. In R229 (4) the ratios are \(\kappa\psi_t,\psi_t\) on \(X,Y\), again nontrivial. Indeed the \(Y\) character is \(\xi_t(\chi\circ N)\): its quotient by \(\xi_t\) is conjugation invariant and extends to \(G_\mathbf Q\) by choosing a value on complex conjugation. The \(X\) character is its reciprocal times \(\lambda\theta\). The conjugated pair has reciprocal product. Thus each of the two slots generates a cuspidal automorphic induction from \(K\), and the actual characters satisfy
\[
       \eta_X\eta_Y=(\lambda\theta)^{\pm1}.                         \tag{3}
\]
Neither old translations nor primitive Euler deletions nor a \(V_{r^j}\) change the underlying automorphic representations.

Use the unitary representation of \(E'\), whose CM inducing character in the classical elliptic convention is \(\psi_1\theta\). For a triple with the two finite inductions of (3), the identity of Weil representations
\[
  {\rm Ind}\,\eta_X\otimes{\rm Ind}\,\eta_Y
   ={\rm Ind}(\eta_X\eta_Y)\oplus{\rm Ind}(\eta_X\eta_Y^c)
\]
and restriction of the remaining induction to \(K\) give a fixed pair of factors in the complete triple product:
\[
                  L(s,\psi_1\lambda)\,L(s,\psi_1\kappa\lambda)     \tag{4}
\]
in the classical variable, centered at \(s=1\). An inversion or a conjugation of (3) interchanges the two factors after conjugating ideals as necessary. The other two factors are also Hecke \(L\)-functions given by \(\psi_1\) times finite-order characters; they are entire at \(1\) since their algebraic infinity type is nonzero. The factorization includes the bad primes. One may compute the local primitive factor on the inertia invariants of each summand of the finite-place Weil decomposition above; ordinary induction gives the ideal Euler factors attached to the individual primes of \(K\) where the character is unramified. Every such factor at the center has parameter of absolute value \(N\mathfrak r^{-1/2}<1\); a ramified Hecke line contributes 1. At infinity the factors are weight-two CM gamma factors finite and nonzero at the center. Thus this is an exact vanishing of the primitive central value, with no possible cancellation by a pole of a remaining or deleted Euler term. For \(\lambda=a\) the fixed pair contains \(L(E_{137},1)=0\), and for \(\lambda=c\) it contains \(L(E_{219},1)=0\); the latter uses \(\chi_{-3}\circ N=\chi_3\circ N\) on \(K\). These are the two original central zeros.

Use Harris–Kudla, *On a conjecture of Jacquet*, introduction (0.1), Proposition 2.1(ii) and the proof after (5.13). Their theorem applies to three cuspidal automorphic representations of \({\rm GL}_2\) with trivial product central character, over any number field, and identifies nonvanishing of the primitive central \(L\)-value with existence of a nonzero period on some quaternion algebra. In particular, vanishing rules out **every** trilinear period on the split algebra. The final proof explicitly includes all admissible real components. No discrete-series hypothesis at infinity of weight at least two is imposed on the two Artin inductions. In the test here take the antiholomorphic vector \(\bar f\) in the contragredient of the weight-two space of \(E'\) and the two holomorphic lowest weight-one vectors in the Artin inductions. The \(SO(2)\)-weights \(-2,1,1\) add to zero. Adelic integration is the classical Petersson pairing of their holomorphic product with \(f\), up to a nonzero Haar normalization: at an upper-half-plane point the product of the three weight normalization factors is \(y^{(2+1+1)/2}=y^2\), and the invariant measure is \(dx\,dy/y^2\). One may use common \(\Gamma_1\)-level for the classical Fourier models and all the degeneracies, with full determinant of its finite compact; over \(\mathbf Q\) this gives the ordinary classical component. If a diamond character is incompatible the pairing vanishes by the diamond action. Otherwise use (4) and the theorem. Hence the pairing is zero for every finite old vector of \(E'\) and every pair of finite vectors in the indicated inductions, independently of their levels or translation indices.

Classical weight-two multiplicity one and the good Hecke decomposition at each finite level define the kernel of projection to \(\pi(E')\) over the algebraic Fourier model. The complex Petersson orthogonality just proved places each individual algebraic product in that kernel. Extending scalars and summing its \(P\)-adic log coefficients keeps it there. A further degeneracy, good Hecke operator, or an old finite trace preserves the absence of that global automorphic representation: it is made up of right translations, which act within each global isotypic part. This proves the second assertion of (1) for the complete, physically weighted forms.

## The local trace and its limit

There is a useful strengthening at every genuinely new good prime \(r\) away from the fixed old levels. A nonzero difference in (2) requires \(a_r(G_\eta)=0\) and odd \(j\). Indeed at split \(r\) the ratio of the two finite character values is \(+1\) or \(-1\) by the actual quadratic ratios above. The minus sign is necessary, and the difference then occurs only at odd powers. The partner in that summand is spherical at \(r\). Spherical averaging at \(r\) of the product of \(V_{r^j}G_\eta\) with this partner consequently averages only the translated vector in the first slot. Its scalar on the original spherical line is zero at odd \(j\). In fact the spherical function at distance one is proportional to \(a_r(G_\eta)=0\), and the tree recurrence at distance \(j\) expresses the next value as a multiple of \(a_r(G_\eta)\) times the current value plus a fixed multiple of the preceding one; the latter coefficient may incorporate the central character. Induction kills precisely the required odd distances. The argument also follows by the Cartan spherical function on \({\rm GL}_2(\mathbf Q_r)\). The weight normalization of \(V_{r^j}\) only changes it by a nonzero scalar. Thus each such summand has zero spherical trace at its own new good prime even before the \(E'\)-projection. The argument does not assert that a bad old prime is spherical.

An unconditional example on the actual R229 source distinguishes the trace topologies. Take its \(G_{t,P}^\log\) and a good split \(r_0=(\varpi)(\bar\varpi)\) with \(\chi_t(r_0)=-1\), avoiding the fixed levels and \(P\). For the finite truncation of (2) first average to the spherical level **at \(r_0\)** and then apply \(T_{r_0}-a_{r_0}\). Every \(r_0\)-term was removed by this average. Every other term is an \(r_0\)-spherical eigenvector of eigenvalue \(a_{r_0}\), since its translates involve only other primes and the undeformed \(G_t^{[P]}\). Thus the resulting form is zero at every truncation. On the actual tame-level logarithmic limit the average is the identity and the same operator returns \(2\xi_t((\varpi))\log_P(\varpi/\bar\varpi)\,G_t^{[P]}\). The R229 reference functional has value \(C_0\ne0\) on \(G_t^{[P]}\), and so gives a nonzero proper pairing on this result: \(\varpi/\bar\varpi\) is a \(P\)-adic unit of nonzero valuation at \((\varpi)\), hence it is not torsion and its \(P\)-adic logarithm is nonzero. The two target functionals both have zero mass on that same classical vector. This exact comparison involves a spherical trace at \(r_0\) on the changing levels and the specific single-slot Hecke action of R229, not just an unspecified normalization of limits.

Finally the fixed-tame-level slope-\(1/2\) proper reading of \(H\) is proportional to the original \(D_{\lambda,P}\), with factor \(c_P\) in R225 (3) and \(c_P/2\) in the corresponding single-slot R229 pairing, \(c_P=-48\epsilon_{\rm loc}\log_P(g_P)/P\). Equation (1) is Fourier-window agreement across increasing levels, not convergence in a fixed overconvergent Banach space commuting with this period map. Any replacement of that map on these windows by the classical \(\pi(E')\) projector at their finite levels yields zero at every stage. If the target value is nonzero, applying these finite-level projectors before the coefficientwise limit cannot recover it. The theorem proves neither vanishing nor nonvanishing of that target value.

Primary source for the period implication: Michael Harris and Stephen S. Kudla, *On a conjecture of Jacquet*, pp.1, 4–5 and the conclusion of §5, https://www.math.utoronto.ca/skudla/harris.kudla.III.final.pdf .

## Root check: the exact failure of the two weaker topologies

The preceding construction has been checked on the complete actual raw proof, Git blob
1c0e07378b989db82d0c535b13cd221d5051e440 (15,028 UTF-8 bytes).
The root separately read Harris--Kudla's complete introductory statement, Proposition
2.1, the identity (5.13) and the final all-real-components argument. The implication
used above concerns the entire trilinear period space, not just one newvector.
No new finite arithmetic calculation is used here.

### The actual Euler truncations fail even the coefficient sup norm

This assertion concerns the primitive, actual single-slot source \(G_{t,P}^{\log}\)
of R229, at one admissible fixed \(t\) and one fixed good inert \(P\). It does not
depend on a possible value of either original target. Let \(\mathfrak f\) be an
old modulus through which the finite character and its conjugation ratio factor;
enlarge it at the finitely many old bad primes, still prime to \(P\).
The quadratic conjugation ratio is nontrivial. Hence there is a class \(b_0\)
prime to \(\mathfrak f\) on which \(\chi_t(Nb_0)=-1\).
Gaussian Chinese remaindering gives a ray class represented by
\[
 z\equiv b_0\pmod{\mathfrak f},\qquad
 z\equiv 1+iP\pmod{P^2}.
\]
The prime-ideal theorem in this fixed ray class gives infinitely many degree-one
Gaussian primes with a generator in that class. Indeed primes of degree two
have norm at most \(X\) in number \(O(X^{1/2})\), whereas the fixed ray class has
a positive prime-ideal density. Write such a prime as \((\pi)\), with rational
norm \(r\). Then \(r\) is a new split rational prime, \(\chi_t(r)=-1\), and
\[
 \log_P(\pi/\bar\pi)\equiv2iP\pmod{P^2}.
\]
Its valuation is exactly one. Roots of unity in the generator do not affect this
logarithm.

Let \(G_B^{\log}\) be (2) truncated to \(r^j\le B\). If this newly chosen rational
prime \(r>B\), none of the retained \(V_{\ell^j}\)-terms contributes to its
\(q^r\)-coefficient: \(\ell^j\) would have to divide \(r\). On the full series,
that coefficient is
\[
        2\xi_t((\pi))\log_P(\pi/\bar\pi).
\]
Its valuation is one and, after division by the fixed
\(s_P=\log_P(g_P)\) of valuation one, it is a unit. Thus the Euler truncations
do not converge in the coefficient sup norm, even though each coefficient
eventually stabilizes. All logarithmic coefficients are integral after this
normalization: every norm-one unit at the unramified quadratic study completion
has logarithm divisible by \(P\). If the normalized truncations were Cauchy in
that norm, their limit would have the stabilized coefficients, contradicting
the unit differences just exhibited. This gives a concrete obstruction to
using them in the fixed-Banach argument of R225/R229.

### Even one fixed strict neighborhood does not repair coefficientwise convergence

There is also a fixed-level counterexample to that proposed continuity.
Work on one smooth compact modular curve \(X/\mathbf C_P\) with a cusp \(c\).
Choose one point \(s\) in an omitted supersingular residue disk, and fix a strict
ordinary neighborhood \(U\) avoiding \(s\). A cusp parameter \(q_c\) is used
throughout; any cusp width is incorporated in this parameter and in the
differential. Let \(H\) be an actual overconvergent cuspidal differential on
\(U\) with a nonzero proper period. Such an \(H\) is already supplied by the
nonzero reference row of R229. Write at \(c\)
\[
                  H=\sum_{n\ge1}a_nq_c^n\,dq_c/q_c.
\]
For every \(B\), take \(m>B+1+2g(X)-2\). The restriction map
\[
 H^0(X,\mathcal O_X(ms))\longrightarrow
 \mathcal O_{X,c}/(q_c^{B+1})
\]
is surjective. Its cokernel injects into
\(H^1(X,\mathcal O_X(ms-(B+1)c))\), which vanishes by Serre duality:
the dual line bundle has negative degree. Thus there is a rational function
\(F_B\), with its only possible pole at \(s\), whose cusp jet through degree
\(B\) is
\[
                       \sum_{n=1}^{B}(a_n/n)q_c^n .
\]
It is analytic on the same \(U\); its differential is exact there and is
holomorphic at every cusp. Therefore \(dF_B\) is a cuspidal overconvergent
differential on this one fixed neighborhood. All its proper-cohomology
periods are zero, whereas its first \(B\) coefficients agree exactly with
those of \(H\). The pole order at \(s\) is allowed to grow, and there is no
claim of a uniform Banach bound.

This also gives a direct fixed-level distinction: coefficientwise convergence,
even with every term defined on a common strict neighborhood, does not commute
with the proper period map. R225/R229 instead use an actual \(U_P\)-iterate
inside a fixed Banach space, with a uniform coefficient estimate and a spectral
gap controlling the finite-dimensional small-slope part. That stronger argument
is unaffected by either counterexample here.

Neither finite-window obstruction decides whether either original
\(D_{\lambda,P}\) is nonzero. Both original endpoints remain open.
