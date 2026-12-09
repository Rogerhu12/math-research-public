# The two marked singular-weight residues as Gaussian Hermitian theta series

Let $K=\mathbf Q(i)$ and $O=\mathbf Z[i]$. The following identifies the complete residues in the two original ball coordinates of R57.174. It gives an explicit Siegel section, including its finite test and the contribution of every rational multiple of a primitive vector. The resulting holomorphic forms belong to the span of theta series of positive Hermitian lines over $K$ at fixed level. The individual coefficients of these finite theta expansions remain to be determined; the final section puts them in one fixed number field with fixed denominators after an explicit common scalar normalization.

## The rational quadratic space and the two period maps

Use $\gamma=X+Yj$, $j^2=-3$, $\omega=(-1+j)/2$ and $L_0=(\mathbf Z[\omega]+i\mathbf Z[\omega])\oplus O$. In the order $(z,X,Y)$ the quadratic form is $Q_0=N z-N X-3N Y$. For $z=a+ib,\ X=c+id,\ Y=e+if$, define
$$
 S(a,b,c,d,e,f)=2(a+c,b+d,3e,3f,3(b-d),3(a-c)).
$$
On the target take $q_*(x)=x_0x_5+x_1x_4-x_2^2-x_3^2$, and let $B_*,B_0$ denote the polar forms, without division by two. Direct substitution gives $q_*(Sx)=12Q_0(x)$. The numerator lattice contains $\mathbf Z^6$ and is contained in $\tfrac12\mathbf Z^6$. The last two inverse pairs of sum-and-difference coordinates and the factors $6$ in the middle give
$$
 12\mathbf Z^6\ \subset\ S L_0\ \subset\ \mathbf Z^6.                  \tag{1}
$$
Use the R57.174 test $\phi_1(\gamma,z)=w(\gamma)\overline{\varepsilon(z)}$ or $\phi_{2,c}(\gamma,z)=w(\gamma c)\overline{\varepsilon(z)}$ with its original old index $c$ and its zero values. Take $H$ such that these tests factor through $L_0/HL_0$. The function $\psi(Sx)=\phi_i(x)$, extended by zero from $SL_0$ to $\mathbf Z^6$, factors through $\mathbf Z^6/N\mathbf Z^6$, $N=12H$. Use its locally constant extension to $\widehat{\mathbf Z}^6$ and zero outside. This construction keeps the primitive conditions on the original coordinates and the imprimitive vectors which satisfy them.

For the complexified Hermitian matrix
$$
 Z=\begin{pmatrix}x_1&x_2+i x_3\\ x_2-i x_3&x_4\end{pmatrix}
 \quad\text{put}\quad \Xi(Z)=(-\det Z,x_1,x_2,x_3,x_4,1).
$$
In the tube $\Im Z=(Z-Z^\dagger)/(2i)>0$, one has $q_*(\Xi)=0$ and $B_*(\Xi,\bar\Xi)=4\det\Im Z$. Krieg, Raum and Wernz, *The maximal discrete extension of the Hermitian modular group*, Documenta Math. 26 (2021), Section 4, (6), (7) and Theorem 3, give
$$
 \rho(g)\Xi(Z)=\det(CZ+D)\Xi(gZ).
$$
Here $g$ lies in the quasi-split special unitary group in the tube realization. Using $1,i$ for the off-diagonal Gaussian coordinates is a unimodular integral change from $1,1+i$. The rational descent needed here can be checked in (7). The four corner entries are signed block determinants. The remaining columns are Hermitian coordinates of products of blocks with their two-by-two adjugates. The middle block is given by the coordinates of $AZD^\sharp+BZ^\sharp C^\sharp$. These expressions are real on the real group by (6). For Gaussian blocks the real corner entries lie in $\mathbf Q$, and taking Hermitian coordinates uses only $(b+\bar b)/2$ and $(b-\bar b)/(2i)$. Equivalently, expanding the formulas with $K=\mathbf Q[i]$ gives rational polynomial identities in the $\mathbf Q$-coordinates of the blocks. This gives the same action over every $\mathbf Q_v$. A sufficiently deep principal level dividing a power of $2N$ at primes dividing $2N$, and full level elsewhere, preserves (1) and $\psi$. The distinction concerning rational points in KRW Remark 3(d) can be handled directly here.

Indeed the stabilizer of $\mathbf Qe_0$, $e_0=(1,0,\ldots,0)$, is the Siegel parabolic: in Pluecker coordinates this is the line of the standard maximal isotropic plane. The rational Hermitian translations and the rational long Weyl element put $\Xi(H')$ in the orbit of this line for every rational Hermitian $H'$. These $\Xi(H')$ span the six-dimensional rational space, by independence of the constant, the four linear coordinates and the determinant. For any nonzero rational null vector $y$ there is consequently an $H'$ with $B_*(y,\Xi(H'))\ne0$. A rational group element then puts $y$ in the chart $y_5\ne0$, where the null equation writes its line as $\mathbf Q\Xi(H'')$ for another rational Hermitian $H''$. Thus there is one orbit of rational null lines. The Siegel Levi $\operatorname{diag}(A,(A^\dagger)^{-1})$ acts on $e_0$ by $\det A$. Taking $A=\operatorname{diag}(r,1)$ gives every $r\in\mathbf Q^\times$. In particular a representative for each rational line can be chosen to give an integral primitive $y=\rho(\gamma)^{-1}e_0$ with either prescribed orientation.

In the two balls write
$$
 \omega_1=(1,i,u,iu,v/3,-iv/3)/2,\qquad
 \omega_2=(1,i,v,-iv,-u,-iu)/2 .
$$
Then $B_0(x,\omega_i)=J_i(x)$ and $B_0(\omega_i,\bar\omega_i)=h_i$, with the $J_i,h_i$ of R57.174. Writing $S\omega_i=\sigma_i\Xi(Z_i)$ gives
$$
 \begin{aligned}
 \sigma_1&=3(1-u),&
 Z_1&=\begin{pmatrix}i(1+u)/(3(1-u))&2v/(3(1-u))\\0&i\end{pmatrix},\\
 \sigma_2&=3(1-v),&
 Z_2&=\begin{pmatrix}i/3&0\\-2u/(1-v)&i(1+v)/(1-v)\end{pmatrix}.
 \end{aligned}                                                        \tag{2}
$$
Thus the two balls meet at the same diagonal CM point. For $j_y(Z)=B_*(y,\Xi(Z))$ we have $j_{Sx}(Z_i)=12J_i(x)/\sigma_i$ and $h_i=|\sigma_i|^2\det(\Im Z_i)/3$. The whole raw lattice series on the ball is $12\cdot48^s/\sigma_i$ times the whole tube series with summand $\psi(y)j_y(Z_i)^{-1}(\det\Im Z_i/|j_y(Z_i)|^2)^s$. These identities are termwise and also apply to their meromorphic continuations.

## The finite scalar integral and the Siegel section

Project $\psi$ into characters $\vartheta$ of $(\mathbf Z/N)^\times$ by applying $|(\mathbf Z/N)^\times|^{-1}\sum_a\vartheta(a)^{-1}\psi(ay)$, and denote the result by $\psi_\vartheta$. Thus $\psi_\vartheta(ty)=\vartheta(t)\psi_\vartheta(y)$ for $t\in\widehat{\mathbf Z}^\times$. The involution $y\mapsto-y$ cancels every even summand. For an odd $\vartheta$, let $\eta$ be the idele class character of $\mathbf Q$ with $\eta_\infty=\operatorname{sgn}$ and $\eta_f|_{\widehat{\mathbf Z}^\times}=\vartheta^{-1}$. In particular $\eta_f(n)=1$ for every positive rational $n$ embedded diagonally at all finite places. This follows from the product formula for the character, including at primes dividing $nN$.

Give $\widehat{\mathbf Z}^\times$ multiplicative volume one. On the finite special unitary group define the section
$$
 f_{\vartheta,f}(g;s)=\int_{\mathbf A_f^\times}
  \psi_\vartheta(t\rho(g)^{-1}e_0)\,\eta_f(t)|t|_f^{1+2s}\,d^\times t.       \tag{3}
$$
For a rational representative with primitive integral $y=\rho(\gamma)^{-1}e_0$ the integrand is supported on $t\in\bigcup_{n\ge1}n\widehat{\mathbf Z}^\times$. Unit translation cancels the two opposite characters. Hence (3) equals $\sum_{n\ge1}\psi_\vartheta(ny)n^{-1-2s}$, including all $n$ that meet the marked support. Reversing the orientation changes its sign and the sign of $j_y^{-1}$. The whole lattice sum is twice the sum over rational lines with this coefficient. For a general $g$ only finitely many lower valuation bounds change. Compact support supplies those bounds. At the good primes the constant spherical value is the Euler factor of $L(1+2s,\eta)$, with the convention $L_\ell(w,\eta_\ell)=(1-\eta_\ell(\ell)\ell^{-w})^{-1}$. The integral converges absolutely for $\Re s>0$ and is holomorphic near $1$. More explicitly the fixed finite test is a finite sum of elementary tensors. Outside its fixed exceptional set one has the usual normalized spherical sections times their absolutely convergent Euler product. At each remaining place and on the compact group the finitely many old open cosets give holomorphic scalar combinations of standard sections. The sum over rational lines may first be rearranged for $\Re s$ sufficiently large. On compact subsets of the domain $|j_y|$ is bounded below by a positive multiple of the Euclidean length of a real null vector: the perpendicular space of a positive plane is negative definite. This and the elementary lattice point bound give absolute convergence there.

For a Levi element with determinant $r\in\mathbf A_\mathbf Q^\times$ on the special unitary group, changing $t$ to $tr^{-1}$ multiplies (3) by $\eta_f(r)|r|_f^{1+2s}$. Extend $\eta$ to a unitary Hecke character $\chi$ of $K$ with $\chi_\infty(z)=\bar z/|z|$. Here is one construction. Prescribe $\eta_f$ on $\widehat{\mathbf Z}^\times$ and the inverse of $\chi_\infty$ on $\mu_4$ inside $\widehat O^\times$. These prescriptions agree on $\{1,-1\}$. The continuous character of the resulting compact subgroup factors through a finite quotient of $\widehat O^\times$. Characters of subgroups of a finite abelian group extend to that group. Since $K$ has class number one, $\mathbf A_K^\times=K^\times K_\infty^\times\widehat O^\times$, and the unit compatibility gives the required character trivial on $K^\times$. Its restriction to $\mathbf A_\mathbf Q^\times$ is $\eta$. Its finite restriction can be chosen unramified away from $2N$. The archimedean section is
$$
 f_\infty(g;s)=\det(CiI+D)^{-1}|\det(CiI+D)|^{-2s}.
$$
On the full unitary Levi its character factor at infinity is $\overline{\det A}/|\det A|$, as prescribed. The unitary group is the product of its Siegel parabolic and its special unitary group, over $\mathbf Q$ and locally: Hilbert 90 realizes any unitary determinant as $\det A/\overline{\det A}$. Thus the normalized induced section extends from the special unitary group for this $\chi$, and the rational flag sets agree. Its normalized parameter in Yamana's convention is
$$
                         s_Y=s-\tfrac12.                              \tag{4}
$$
Indeed $\delta_P^{1/2}(m(A))=|N_{K/\mathbf Q}\det A|$, so for rational $r=\det A$ the normalized exponent is $2+2s_Y=1+2s$.

Denote by $E_\vartheta(Z;s_Y)$ the sum of this section with Yamana's sum over $P(\mathbf Q)\backslash U(2,2)(\mathbf Q)$ and the classical weight-one frame. Explicitly multiply the adelic value at $g_Z(iI)=Z$ by $\det(C_{g_Z}iI+D_{g_Z})$. The automorphy cocycle and $|\det(C_{g_Z}iI+D_{g_Z})|^{-2}=\det\Im Z$ give exactly the line summand above. Yamana, *The Siegel-Weil formula for unitary groups*, Pacific J. Math. 264 (2013), Theorem 1, permits a simple pole at the positive point $(n-j)/2$ only if $\chi|_{\mathbf A_\mathbf Q^\times}=\varepsilon_{K/\mathbf Q}^{\,j}$ for the present $\delta=1$. At $n=2$, $s_Y=1/2$ one must have $j=1$. Every sector except $\eta=\chi_{-4}$ therefore has zero residue. Holomorphic scalar factors in (3) introduce no further poles. If $\vartheta_0^{-1}=\chi_{-4}|_{\widehat{\mathbf Z}^\times}$, (1)--(4) give the equality of the actual marked holomorphic functions
$$
 F_i(u,v)=\frac{1152}{\sigma_i}\,
           \operatorname {Res}_{s_Y=1/2}E_{\vartheta_0}(Z_i;s_Y).        \tag{5}
$$
The numerator is $2\cdot12\cdot48$, including the two oriented primitive representatives and the value of the parameter factor at the pole. Both sides retain the full constant contribution in the tube frame, which also acquires $1/\sigma_i$ on the ball. In particular the extra constant for $(\kappa,l)=(1,4)$ in the paragraph of Kiefer's Theorem 8.10 is included.

## The theta spaces and fixed level

Here are the two representation-theoretic ingredients in using (5). First, the actual residual vector is square integrable by Yamana, Lemma 3.4 ($m=1<n=2$). It is holomorphic of scalar weight one and has Fourier indices of Hermitian rank at most one. Indeed Kiefer's singular-weight expansion has only null indices and its constant term. In the tube coordinates a null index is a matrix of determinant zero. This assertion applies to the finite translates on all adelic components. For a finite special unitary translate one simply changes the finite test in (3). For a general finite translate write it as $d k$ with $d=m(A)$ and $k$ special unitary. Conjugation by $d$ on the six-dimensional realization is effected projectively by the rational similitude
$$
 (x_0,H',x_5)\longmapsto (N\det A\ x_0,\ AH'A^\dagger,\ x_5).
$$
It scales $q_*$ by $N\det A$ and preserves the rational-axis line locally. Consequently the new section on the special unitary group is, up to an idele scalar in the integral, again (3) for a compact locally constant finite test. This also follows by substituting the similitude in the integrand. Any such test is a finite sum of lattice cosets, with a sufficiently small even common period lattice whose dual contains the support. Only isotropic cosets can meet the null cone. Thus the same singular expansion applies. Finite dimensionality at fixed compact level and holomorphic weight, or the archimedean lowest-weight decomposition of the square-integrable representation, lets one take the irreducible constituents.

Second, the rank-one theta characterization applies to these constituents. Jian-Shu Li, *Singular automorphic forms*, Proc. ICM Zurich 1994, Sections 1--5, Lemmas 1.2 and 1.3, Remark 1.4, Theorem 1.5, Theorems 3.2 and 4.1 and Proposition 5.1, gives the local-global rank identification, the coherent rational Hermitian orbit, and the theta realization with multiplicities when the smaller group is anisotropic. Here the ground field for the Hermitian spaces is the quadratic field $K$, the maximal Siegel rank is two, and the smaller group is the norm-one torus of a Hermitian line. Li's quaternionic case Q1 does not arise. An automorphic character twist on the large group is trivial on its special unitary subgroup, since it factors through determinant. A rank-zero constituent similarly contributes zero at the stated scalar weight on the special group. A scalar-valued weight-one form can of course have a nonzero constant Fourier coefficient. For rank one the coherent rational line is positive at infinity, since a nonzero holomorphic Fourier index is positive semidefinite. In the oscillator model of a positive line the scalar holomorphic type is the Gaussian: in the Fock model the two standard polynomial doublets are acted on by the two separate $SU(2)$ factors of the maximal compact, and the only polynomial invariant in a single doublet is a constant. This also excludes a polynomial weight on the two Gaussian variables in the resulting series. The finite-level scalar holomorphic space is finite dimensional, so projecting a dense theta span onto this space already gives its actual linear span. Li's anisotropic multiplicity statement and the theta construction are used here for the full residual vector.

Yamana gives the following more specific normalization on each coherent Siegel-Weil component. In his Proposition 1.4(2),(4),(5), $R(V_v,\chi)$ for a line is the quotient of $\mathcal S(V_v^2)$ by the action of $U(V_v)$, and the normalized local intertwiner on $R(V_v\oplus H_1,\chi)$ maps onto this quotient. Proposition 3.5 gives zero on the corresponding incoherent component and factors through the small representation on a coherent one. For a matching holomorphic section and Schwartz function with
$$
 M^\circ(1/2,\chi)f(1/2)=f_\Phi(-1/2),
$$
his Theorem 3.7 equates the positive residue to $c_0 I(g;\Phi)$ in the measures of that theorem. The constant in the positive-residue normalization is given separately in Yamana, *On the Siegel-Weil formula: the case of singular forms*, Compos. Math. 147 (2011), Theorem 5.2 and Corollary 5.7. The local quotient maps give Schwartz lifts of the corresponding components. They may be taken spherical at every unramified place outside a fixed finite set. At the remaining finite places average a lift over a compact open stabilizing its image with volume one. Equivariance preserves the specified image and supplies a lift at fixed level. The same averaging works in the surjection from the complementary representation under the normalized intertwiner. Thus a choice of preimage here calls for no variable auxiliary-prime level. The statement of Theorem 3.7 requires the displayed matching. The characterization for the full marked residue above uses Li, and does not assume in advance a computed matching formula for the individual old test.

For clarity the possible line classes also admit a finite bound directly from the level. Write a positive rational line as $V_d=(K,d\,x\bar x)$, $d\in\mathbf Q_{>0}^\times/N(K^\times)$. At an odd inert prime $\ell$ of full compact level, a line in the spherical theta image must have even $v_\ell(d)$. Otherwise scale to $v_\ell(d)=1$ and lift a nonzero spherical vector to a compact-averaged Schwartz function in $\mathcal S(K_\ell^2)$. The integral diagonal Hermitian unipotents force $d x_j\bar x_j$ to be integral on its support for $j=1,2$. Since $K_\ell/\mathbf Q_\ell$ is unramified, this forces support in $O_\ell^2$. Invariance under the integral long Weyl element forces the same support for its Fourier transform, with the pairing scaled by $d$ and the standard additive character of conductor $\mathbf Z_\ell$. Consequently the original function is invariant under translation by $\ell^{-1}O_\ell^2$, the annihilator of $O_\ell^2$ for that pairing. Translating any point of $O_\ell^2$ outside it proves the function is zero, a contradiction. This reasoning also applies after averaging inside the special unitary compact, so a determinant twist has no effect. The positive classes are therefore represented by squarefree products of inert primes of bad level: a positive rational having even valuation at all inert primes is a Gaussian norm by factorization in $O$, and $2=N(1+i)$. For the original tests the support of the old conductors and lattice is contained in $\{2,3,73,137\}$, where $73$ and $137$ split. One can choose $H$ supported there since the tests are spherical outside those places. The resulting upper list is $d=1,3$. If a fixed marked test with additional bad primes is used, retain the squarefree products of all its inert bad primes.

Finally $U(V_d)(\mathbf Q)\backslash U(V_d)(\mathbf A)$ is compact and its quotient by the real torus and a finite open stabilizer consists of finitely many classes. Toric character weights in the theta lift, if present, only change the finite coefficients. With $\psi_\infty(t)=e^{2\pi i t}$, the classical Gaussian terms have the form
$$
 \sum_{\lambda\in r+M'O^2}
     \exp\bigl(2\pi i\,\operatorname{tr}(d\,\lambda\lambda^\dagger Z)\bigr).
                                                                    \tag{6}
$$
Here $\lambda$ is a column, $r\in (M')^{-1}O^2/M'O^2$, and $M'$ is a single fixed integer large enough for the finitely many translated Schwartz tests and the rational changes of scale on the lines. This follows by writing those tests as finite sums of characteristic functions of compact open cosets. The splitting on the smaller torus can be chosen trivial at infinity on the Gaussian scalar vector, or absorbed into the toric character before the finite sum. Equations (2), (5), and (6) give finite expansions on both actual balls about their common CM point. The final section below determines a fixed arithmetic scale and bounds the denominators of the coefficients in (6). Determining the individual coefficients and the normalization of their CM Taylor coefficients are further calculations. The section (3) specifies the old vector on which those calculations must be performed.


## Arithmetic normalization from the nonconstant Fourier coefficients

For either original pushed test $\psi$ put $L=N\mathbf Z^6$ in $(\mathbf Q^6,q_*)$. Then $\mathbf Z^6\subset L'$, so $\psi$ on the null cone corresponds to the single algebraic vector
$$
 v=\sum_{\beta\in\operatorname{Iso}(L'/L)}\psi(\beta)\mathfrak e_\beta .
$$
Here $\psi$ is zero off $\mathbf Z^6/L$. The primitive cusp vector for this lattice is $z=N e_0$. Take $z'=e_5/N$ and $\zeta=N e_5$, so $N_z=(z,L)=N^2$ as a positive generator and $(\zeta,z)=N_z$. The perpendicular lattice $K_z=L\cap z^\perp\cap(z')^\perp$ consists of the four middle coordinates. Kiefer's tube coordinate is $W=Z/N$, with the four Hermitian coordinates of $Z$ understood, and his lift is exactly $Z_L(W)=\Xi(Z)/N$. Hence each coset summand in his coordinates is $N$ times our tube summand. In the notation of (5) let $\mathcal T_\psi$ be the raw tube series over all nonzero null vectors. The all-content unfolding in Kiefer, *Orthogonal Eisenstein Series and Theta Lifts*, Theorem 5.1 and proof of Theorem 8.1, or equivalently Theorem 7.1 of the published harmonic-points paper after expanding its partial zeta factors, gives
$$
 \Phi_{0,v}(W,s)=\frac{\Gamma(1+s)}{(-2\pi i)\pi^s}\,N\mathcal T_\psi(Z,s).
                                                                  \tag{7}
$$
In this formula each nonzero vector of a fixed discriminant coset has a unique expression as a positive integer times an oriented primitive vector in $L'$. This accounts for both signs and for every imprimitive support condition before the unfolding.

Let $P$ be the projection onto invariants of the finite Weil representation on $\mathbf C[L'/L]$, given by averaging its finite image. Its matrix is algebraic, as is also clear by projecting onto the common $S,T$-fixed space with the standard positive Hermitian product and the algebraic Weil matrices. The residue of $E_{0,v}(\tau,s)$ is invariant by Kiefer, Section 2. Since $P$ commutes with the slash action its residue is that of $E_{0,Pv}$. In Kiefer's definition $\widetilde\Gamma_\infty$ consists of the powers of $T$. There are four lifts of each ordinary $\mathrm{PSL}_2$ cusp representative, and the definition has prefactor $1/2$. Thus on invariant vectors $E_{0,Pv}=2E^{\rm std}(\tau,s)Pv$, where the standard Eisenstein series has first term $(\Im\tau)^s$. Its residue is $3/\pi$ by the scalar scattering coefficient or the area $\pi/3$. Therefore
$$
             \operatorname{Res}_{s=1}c_{0,v}(\gamma,0,s)=\frac6\pi(Pv)_\gamma .
$$

For $\lambda\in K_z'$ nonzero with $q(\lambda)=0$ in the positive cone, write $a_\lambda$ for the coefficient of $e((\lambda,Z)/N)$ in $\operatorname{Res}_{s=1}\mathcal T_\psi(Z,s)$. Kiefer's Theorem 8.10, using $(\lambda,\zeta)=0$, and (7) now give
$$
 \frac{a_\lambda}{-12\pi i/N}
   =\sum_{b\in\mathbf Z/N^2}\ \sum_{n\mid\lambda}
      e(nb/N^2)\,(Pv)_{\lambda/n+bz/N^2},                         \tag{8}
$$
where a divisor is positive and $\lambda/n\in K_z'$, with the divisor convention of that theorem. All nonconstant coefficients divided by this single scalar belong to one fixed number field, with a common integral denominator, since the number of coordinates of $Pv$ is finite. Every other nonconstant Fourier coefficient vanishes.

Choose a complex basis from the finitely many theta series in (6) spanning this marked residue, with a common group and Fourier lattice. Their positive Fourier coefficients are integers. The nonconstant coefficient functionals separate this space: a form in their common kernel is constant on the tube, and a constant function of weight one for a principal congruence group is zero by the transformation law for a lower unipotent. Some finite square minor of the nonconstant coefficient matrix is consequently invertible over $\mathbf Q$. Equation (8) and inversion of that one fixed matrix show that, after division by $-12\pi i/N$, the marked residue has theta coefficients in a fixed number field and with fixed denominators. The weight-one transformation law in this step keeps the additional constant in Kiefer's exceptional case. On the two balls the factor is multiplied by $576/\sigma_i$ as in (2). This determines the common arithmetic scale without evaluating a CM theta constant, choosing a study prime, or giving a nonvanishing assertion for any particular Taylor coefficient.

## Source and independent review details

The source for the full theta span is Li's published ICM Zurich 1994 article, printed pp.790–799 in the 1995 proceedings, especially Lemma 1.3, Theorem 1.5, Theorem 2.2, (3.1), Theorem 3.2, Theorem 4.1 and Proposition 5.1:
https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1994.2/ICM1994.2.ocr.pdf#page=86 .
In this application $D=K$, $\dim_{\mathbf Q}D=2$, $\dim_{\mathbf Q}D_0=1$, and the stable-range inequality is $4>1+4(1/2)-2=1$. The anisotropic smaller group is the norm-one torus. The upper multiplicity bound and the actual closed theta span give the entire residual vector. Compact projection at finite level and the scalar Gaussian type reduce this to the finite-dimensional ordinary theta span; a mere equality of local parameters would not suffice.

The root independently checked the similarity (1), both physical maps (2), the exponent in (3)–(4), the distinction between oriented vectors and rational lines in (5), and the inert-prime support/Fourier argument bounding the positive line classes. KRW's Remark 3(d) is not used to assert arbitrary rational surjectivity: the rational null-line orbit is proved directly above. Yamana's Theorem 3.7 is used only with its displayed coherent matching condition, not as an unevaluated preimage for the actual marked vector.

For (7)–(8) the root read the author version of Kiefer's all-content unfolding and the published Math. Z.301 (2022) Theorem 8.10, including its final weight-one sentence:
https://arxiv.org/pdf/2109.06603 ;
https://doi.org/10.1007/s00209-022-03011-w .
The factor $6/\pi$ above includes both central lifts after the factor $1/2$ in the definition. The coefficient formula at weight one has $n^{\kappa-1}=1$ and retains every allowed positive divisor. The exceptional tube constant is kept throughout and is fixed by the same finite nonconstant Fourier minor, rather than being deleted. Determining the actual coefficients or a nonzero Taylor determinant still requires additional work.
