# Integral split-torus coinvariants for the two balanced first moments

Let \(K=\mathbf Q(i)\), \(D=K+Kj\), \(j^2=-3\), and \(\psi=\psi_1\theta\), \(\theta=\delta_{-3}^{-1}\), \(\kappa=\theta^2=\chi_{-3}\circ N_K\), \(a=\chi_{137}\circ N_K\), \(c=\chi_{73}\circ N_K\), as in R195 and R208. Fix the oriented prime \(\mathfrak l\mid5\) of \(K\) and a finite character \(\nu\) of the anticyclotomic \(\mathbf Z_5\)-extension in R208. Use the following actual positive-variable rows:
\[
\begin{array}{c|ccc}
d&e_d&m_d&n_d\\ \hline
137&a\theta^{-1}&a&a\kappa\\
219&c\theta&c\kappa&c
\end{array}
\qquad
\pi_\nu=\operatorname{AI}_K(\psi\nu)^{D^\times},\qquad
\Omega_d=e_d/\nu .
\tag{1}
\]
In R195's original real-vector test the first character is \(a\theta\); its inversion in R208 negates its first moment after the prescribed reflection and retains its vanishing test. Equation (1) keeps the same positive study variable on the two fixed factors. At an additional finite anticyclotomic character \(\rho\), they are \(L(1,\psi_1 m_d\rho)\); the other factors are \(L(1,\psi_1 n_d\nu^2\rho^{-1})\).

We determine the integral local tests on \(\pi_{\nu,5}\), including the two uniformizer characters, and their effect on complete first moments. The same open-orbit vector has local toric value exactly one in the two rows. A pair of integral translates of that vector separates the two rows even modulo each study prime power. For each allowed split study prime this acts on the original balanced derivatives of R208. The local theorem itself and the finite toric reindexing work at inert study primes as well. The analytic donor statement at the end uses the weight-two case of Finis for both types of study prime. No nonzero value of either complete original first derivative is presumed.

## The integral torus quotients

Put \(F=\mathbf Q_5\), write \(t(u)=\operatorname{diag}(u,1)\) for the split projective torus \(T\simeq F^\times\), and write
\[
       \mu=\psi_{\mathfrak l}^{\,u}\nu_{\mathfrak l},\qquad
       \chi_d=\Omega_{d,\mathfrak l}^{-1}=e_{d,\mathfrak l}^{-1}\nu_{\mathfrak l}.
\]
Here the superscript \(u\) means unitary normalization, so that \(\psi_{\mathfrak l}^{\,u}(5)=\psi(\mathfrak l)/\sqrt5\) in the fixed ideal convention. All base characters in this display are unramified at \(5\) before \(\nu\) is inserted. Let \(P>5\) be a rational prime and \(R\) a finite extension valuation ring at \(P\) containing the needed character values and \(\sqrt5\), or its quotient by any power of its maximal ideal. The fixed central character is trivial. The genuine normalized split component has the integral compact model
\[
 I_R=\operatorname{Ind}_{B(F)}^{\mathrm{GL}_2(F)}
              (\mu,\mu^{-1})_R,\quad
 f\left(\begin{pmatrix}a&*\\0&d\end{pmatrix}g\right)
       =\mu(a/d)|a/d|^{1/2}f(g).
\]
Use locally constant sections and right translation \(R(t)f(g)=f(gt)\). All factors in this model are units of the coefficient ring. Each \(\chi_d\)-coinvariant means the quotient by the relations \(R(t(u))f-\chi_d(u)f\).

With \(w=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) and \(n(x)=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)\), the two boundary characters at the cosets of \(1,w\) are
\[
 d_\infty(u)=\mu(u)|u|^{1/2},\qquad d_0(u)=\mu(u)^{-1}|u|^{-1/2}.
\]
On the open orbit of \(wn(x)\), \(x\in F^\times\), one has \((R(t(u))f)(wn(x))=d_0(u)f(wn(x/u))\). Restriction to the two endpoints gives an exact sequence with kernel the functions compactly supported on this open orbit and cokernel zero, with endpoint module \(R_{d_0}\oplus R_{d_\infty}\). A section zero at the endpoints vanishes in neighborhoods thereof. Conversely, locally trivialize the two fibers on disjoint compact-open neighborhoods to extend any two endpoint values.

Let \(\phi=\psi_1(\mathfrak l)\), so \(\phi\bar\phi=5\) and \(\phi+\bar\phi=a_5(E_1)=-2\) for \(E_1:y^2=x^3-x\). The related \(E':y^2=x^3+3x\) has \(a_5(E')=-4\). At 5 the characters \(a,c,\kappa\) all have value \(-1\) on \(5\). Therefore
\[
\begin{array}{c|cc}
 & r_d=d_\infty(5)/\chi_d(5)&
    s_d=\chi_d(5)/d_0(5)\quad(\nu=1)\\ \hline
137&-\phi/5&+\phi/5\\
219&+\phi/5&-\phi/5 .
\end{array}                                                        \tag{2}
\]
Indeed \(r_d=\psi_1(\mathfrak l)m_d(\mathfrak l)/5\); the auxiliary character cancels as a character of the *whole* \(F^\times\). The other quotient at \(\nu=1\) reads \(\psi_1(\mathfrak l)n_d(\mathfrak l)/5\). Both \(1-\phi/5\) and \(1+\phi/5\) are units at every \(P>5\): their rational norms are \(8/5\) and \(4/5\), respectively. Reversing the chosen Gaussian place conjugates the table and preserves these norms.

Twist the endpoint sequence by \(\chi_d^{-1}\). Taking smooth \(\mathbf Z_5^\times\)-coinvariants is exact over \(R\), as each finite quotient has order dividing \(4\cdot5^k\); normalized averaging and passage to the union of finite levels give the assertion. On the surviving outer endpoint the operator \(5-1\), where \(5\) acts by right translation by \(t(5)\) and the prescribed character twist, is invertible by (2). At the inner endpoint its compact character differs by \(\nu^{-2}\). If \(\nu\ne1\), this is nontrivial on the local units: the finite character has odd \(5\)-power order, and if \(\nu^2\) were globally unramified it would be trivial since \(h(K)=1\). It is already unramified away from \(5\). The nontrivial compact character remains nontrivial upon reduction at \(P\), because its order is prime to \(P\); the entire inner endpoint then has zero compact coinvariants. If \(\nu=1\), formula (2) makes \(5-1\) invertible there as well. Thus the full endpoint module has zero kernel and cokernel for \(5-1\) after the compact step. The kernel-cokernel exact sequence identifies the full \((T,\chi_d)\)-coinvariants of the open submodule with those of \(I_R\).

On the open orbit the answer is \(R\), with the functional
\[
             L_d(f)=\int_{F^\times} f(wn(x))\,
                      \frac{\chi_d(x)}{d_0(x)}\,d^\times x,\qquad
             \operatorname{vol}(\mathbf Z_5^\times)=1 .             \tag{3}
\]
Twisting removes the character in the translation action. Compact-open unit indicators and their subdivisions have exactly their Haar integrals in the quotient; every subdivision index is a unit in \(R\), and the valuation-coordinate translates identify the different annuli. This proves rank one over \(R\), with no dependence of the permitted coefficient primes on the conductor of \(\nu\). It proves the same statement after all the indicated reductions. For explicit computations on general sections, (3) extends by geometric continuation of the tails. At infinity
\[
 wn(x)=
 \begin{pmatrix}-1/x&1\\0&x\end{pmatrix}
 \begin{pmatrix}1&0\\1/x&1\end{pmatrix}.
\]
For all sufficiently large \(j\) the sum over \(v_5(x)\le-j\) is then \(\mu(-1)f(1) r_d^j/(1-r_d)\). At the other endpoint the tail from \(v_5(x)\ge j\) vanishes by compact averaging when \(\nu\ne1\); at \(\nu=1\) it is \(f(w)s_d^j/(1-s_d)\). These formulas introduce only the units already calculated.

## One test and two integral translations

The common generator is the section supported on the compact part of the open orbit with
\[
 f_\star(wn(x))
      =1_{\mathbf Z_5^\times}(x)d_0(x)/\chi_d(x)
      =1_{\mathbf Z_5^\times}(x)\nu_{\mathfrak l}(x)^{-2}.
                                                                    \tag{4}
\]
The last expression uses only unit arguments. Thus \(L_{137}(f_\star)=L_{219}(f_\star)=1\). The characters have different values at \(5\):
\[
 c_5=\chi_{219}(5),\qquad \chi_{137}(5)=-c_5 .
\]
With this scalar unit define
\[
 \begin{split}
 f_{137}&=\tfrac12\{f_\star-c_5^{-1}R(t(5))f_\star\},\\
 f_{219}&=\tfrac12\{f_\star+c_5^{-1}R(t(5))f_\star\}.
 \end{split}                                                       \tag{5}
\]
Their evaluations under \((L_{137},L_{219})\) are exactly \((1,0)\) and \((0,1)\). This proves that the joint local reading is surjective to \(R^2\) at every indicated precision. These are two sections of the same representation; the displayed formulas do not require \(R(t(5))\) itself to have finite order on that representation.

In a split row realization the section (4) can be written with a two-variable Schwartz function. Set
\[
 I_\Phi(g)=\mu(\det g)|\det g|^{1/2}
         \int_{F^\times}\Phi\big(y(0,1)g\big)\mu(y)^2|y|\, d^\times y .
\]
Left multiplication by an upper triangular element contributes \(\mu(ad)|ad|^{1/2}\) by the determinant and \(\mu(d)^{-2}|d|^{-1}\) by change of variable, giving precisely the preceding normalized principal series. This model is obtained by the split row polarization. In the split two-coordinate action of Chan, Lemma 5.17 as applied in Lemma 7.13, the source \((u,u^{-1})\) acts by \((u^{-1}x_1,u x_2)\), besides the fixed splitting character. Fourier transformation in the *first* coordinate gives \(|u|\Phi(u y,u z)\); the compensating source splitting character in her unprimed theta lift removes the fixed character. The ordinary source character on this norm-one torus is \(\mu(u)^2\). This also fixes the reciprocal in the quotient action of the row integral. With this row convention use \(\operatorname{vol}(\mathbf Z_5^\times)=1\). On support in \((\mathbf Z_5^\times)^2\), substitution \(z=yx\) gives exactly
\[
 L_d(I_\Phi)=\mu(-1)
 \int\!\!\int \Phi(y,z)
     (\mu/\chi_d)(y)(\mu\chi_d)(z)|yz|^{1/2}\,d^\times y\,d^\times z.
                                                                    \tag{6}
\]
The compact weights are \(1,\nu^2\): the full characters there before restriction are \(\psi^u e_d\) and \(\psi^u e_d^{-1}\nu^2\). Taking \(\Phi=\mu(-1)^{-1}1_{\mathbf Z_5^\times}(y)1_{\mathbf Z_5^\times}(z)\nu_{\mathfrak l}(z)^{-2}\) produces (4) as an equality of sections. The inverse partial Fourier transform uses additive measures of compact-open sets with denominators powers of \(5\). Formula (6) specifies a local choice of scalar and polarization. A global automorphic realization still has its own period normalization.

## The complete finite moment

Fix the away-from-5 tensor of a finite-level automorphic vector in (1). Use a common finite coefficient extension and an intertwiner sending the chosen local model into the actual functions on the definite class set. Include its scalar throughout. At study depth \(r\) the full torus sum defines a group-ring element \(\Theta_{d,r}(f)\) by integrating against \(\Omega_d\) and the oriented study Artin symbol, with the conductor translate at the study place. At 5 use the same Haar normalization over the finite refinements required by the sections being compared. Their indices have only 2 and 5 as possible prime divisors. There is no averaging by the order of the study-primary group here. Right translation at the disjoint prime 5 gives
\[
 \Theta_{d,r}(R(t(u))f)
   =\chi_d(u)[\operatorname{Art}_r(t(u))]^{-1}\Theta_{d,r}(f).
\]
This follows by replacing the torus argument by its product with \(t(u)\). Reversing the convention for *all* Artin symbols inverts the group elements consistently. The augmentation of this full element vanishes for every test, because the toric period on every vector is zero at the fixed central factor in (1). This also applies to every predecessor translate in the ordinary stabilization. Thus in the first augmentation quotient the Artin factor has no effect, even if the class of the local uniformizer is nontrivial in the study group. The finite first coefficient, including the original \(\mathbf Z/P^h\) precision of that quotient, is \(\chi_d\)-equivariant. The same is true of the bounded first derivative at a split study prime using (3) of R208 and its common root \(\alpha_\nu\).

It follows for each row, at characteristic zero and in each integral finite-level realization, that
\[
       D_{d,\nu}(f)=L_d(f)\,D_{d,\nu}(f_\star),                       \tag{7}
\]
with the corresponding finite first coefficient in place of \(D\) at finite depth. For a given comparison the global lattice scaling is identical on the two sides. For finite-depth integrality the local model must map to the output lattice being used; the same fixed scalar can be included on both sides. Equations (4) and (5) isolate each of the two **existing** readings without a division by a possible first moment. In particular the actual image on both coordinates is the sum of the two corresponding principal ideals on the separate axes when the codomain of each row is \(R\). The local calculation alone does not determine either generator in (7). At inert \(P\) the reindexing statement is about complete finite moments; the all-balanced ordinary Iwasawa assertion of R208 has split study place. No inert signed control theorem for every moving \(\nu\) is required or asserted in (7).

## The auxiliary donors at an inert valuation prime

Fix either an allowed split study prime \(P\), or a sufficiently large good inert one. For \(b=411,73\) apply Finis, *Divisibility of anticyclotomic \(L\)-functions and theta functions with complex multiplication*, Annals of Mathematics 163 (2006), Theorem 1.1, pp. 768–770, with tower prime 5, valuation prime \(P\ne5\), and \(k=1\). Write \(\lambda_{\rm F}=(\psi_1 n_d\nu^2)^{-1}\) in the convention of that theorem. Then \(L(0,\lambda_{\rm F})=L(1,\psi_1 n_d\nu^2)\) by conjugating ideals, and the infinity type in Finis is \((-1,0)\). The finite conductor outside 5 is fixed. The two base donors \(E_{411},E_{73}\) have positive sign by R195. Twisting by the indicated anticyclotomic character of the split 5-tower leaves both signs positive, by the paired local epsilon factors checked in R208. The square map permutes the finite characters of \(\Gamma_5\). At ramified inert old places any nontrivial compact character has a value differing from one by a \(P\)-unit after removing the fixed old exceptional primes; the 5-tower is unramified there. Therefore the sum of local \(\mu_P\)'s in Finis is zero, uniformly in this family.

For split \(P\) use part (1); the local Gauss factor for an unramified valuation prime is one in this convention. For inert \(P\), part (2) has the additional \(b_P(\lambda_{{\rm F},P},w)\). This is zero **for the actual donors**: their local character at this inert valuation place is unramified. Finis proves this directly after §3 (14) by choosing a lattice of degree prime to \(P\) and applying his Proposition 3.4. The factor \(|D_K|^{1/4}\) is also a \(P\)-unit. The period \(\Omega_\infty\) in the theorem is taken for a good CM curve with nonvanishing Néron differential at \(P\); it can be chosen on the square CM lattice, with fixed algebraic period conversions to the R195 conventions outside a fixed finite set. It follows for each such fixed \(P\), for all but finitely many auxiliary \(\nu\), that
\[
 v_P\!\left(L(1,\psi_1 n_d\nu^2)/\Omega_\infty\right)=0
                 \quad(d=137,219).                                    \tag{8}
\]
There is no uniform conductor threshold in \(P\) in this assertion. It neither treats a donor made ramified at \(P\) by an additional study twist nor grants a unit for an independently normalized discriminant-three quaternionic period. Equations (7) and (8) remove the auxiliary local linear-algebra and analytic donor obstructions separately; the complete first coefficients of the two original curves still require a global nonvanishing input.

Primary sources. C. Chan, *Period identities of CM forms on quaternion algebras*, Forum of Mathematics, Sigma 8 (2020), e25, Lemma 5.17 and §§6.1, 7.2.3, https://doi.org/10.1017/fms.2020.21 . T. Finis, cited above, Theorem 1.1 and §3 (14), https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p02.pdf .

## Root review and exact source scope

The root read the complete corrected 15,690-byte actual blob
\(\texttt{a6aa36bcbc0ba547b1a8bb89397384bf484151e6}\).
An earlier unpublished draft used a common full torus character for
the two balanced rows. That draft is withdrawn. Table (1) and table
(2) above are the actual R208 characters; the present proof uses them
throughout.

The endpoint argument is integral. First take compact-unit
coinvariants, whose finite averaging orders are units at \(P>5\).
Then take the kernel and cokernel of the discrete uniformizer
operator. The two endpoint obstructions disappear either by a
nontrivial prime-to-\(P\) compact character or by one of the explicit
units \(1\pm\phi/5\). Their norms \(8/5,4/5\) do not depend on \(\nu\).
This identifies each whole torus quotient with the open-orbit
quotient, including its integral reductions. It does not appeal only
to multiplicity one over a field.

The common section \(f_\star\) has support on units, where the two
characters coincide. On \(t(5)\) they differ by a minus sign, and the
two tests (5) give the two axes with determinant \(2c_5\), a unit.
Thus the local pair is surjective, while the complete global pair is
multiplied coordinate by coordinate by its two existing first
moments. There is no common unknown scalar identified between these
two different torus characters.

The extension of (3) to noncompact chart tails is algebraic geometric
continuation with the stated invertible denominators. It is not a
claim that a geometric series with a \(P\)-adic unit ratio converges
in \(R\). The change from the split polarization to the row model
Fourier transforms the first slot and keeps its modulus factor.

The root directly checked Chan's Lemma 5.17 and its displayed split
action in the proof of Lemma 7.13
([primary preprint](https://arxiv.org/pdf/1807.09435)).
The latter lemma assumes an unramified character. Here the
ramified row integrals are proved directly; its unramified zeta
factor is not imported.

At finite study depth, the full augmentation is zero before passing
to the first augmentation quotient. Consequently multiplication by
the study Artin class of \(t(5)\) contributes no extra first-order
term. This explains why the same local tests apply to complete first
moments. A global integral embedding and its scalar must still be
retained. The ordinary bounded comparison in R208 is invoked only
at split study primes; no moving-\(\nu\) signed comparison is
asserted here.

The root also directly read Finis's Theorem 1.1 and the unramified
case following §3 (14) in the cited
[Annals primary text](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p02.pdf).
The actual inert valuation-place character in (8) is unramified,
so its \(b_P\) term vanishes. The conclusion is for each fixed
good \(P\), with a conductor threshold that may depend on \(P\).
A character ramified at the study place and a separately normalized
quaternionic period are outside this assertion. Neither the
local rank-one quotients nor the analytic donor units prove
nonvanishing of either original first moment.
