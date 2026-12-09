# The two signed first moments as proper de Rham classes of overconvergent logarithmic theta products

Let \(K=\mathbf Q(i)\), \(S=\{2,3,73,137\}\), \(a=\chi_{137}\circ N_K\), \(c=\chi_{73}\circ N_K\), \(\theta=\delta_{-3}^{-1}\), and \(\kappa=\theta^2=\chi_{-3}\circ N_K\). Throughout this note \(e=\lambda\theta\), \(\lambda=a,c\). These are the **unreflected** R195/R199 (4)/R210 characters; \(a\theta^{-1}\) in the balanced comparison of R208 has a different orientation. Use the same rational integer-valued vector \(v\) of \(E':y^2=x^3+3x\) on the definite algebra \(B=K+Kj,\ j^2=-3\). Its maximal order \(\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]\), \(\omega=(-1+j)/2\), has class number one and twelve units. Write \(x=X+Yj\), \(N x=N X+3N Y\). For the old compact torus list \(H_0\) before the projective global-unit quotient, use
\[
 w^0_e=\sum_{b\in H_0}e(b)R(b)v,\qquad
 F_\lambda(x)=\operatorname{Im}w^0_e((x_\ell^{-1})_{\ell\in S},1^S).
\]
Extend the latter by zero when the norm of \(x\in\mathcal O\) meets \(S\). The Archimedean factor for these definite weight-two functions is trivial.

Fix a sufficiently large inert prime \(p\), \(g_p=(1+ip)/(1-ip)\), \(\epsilon_{\rm loc}=-1\), and \(D_{\lambda,p}=(\Theta^-_e)'(0)\) in the coordinate of R210. We use the usual logarithm which kills roots of unity, and \(\log_p p=0\). The complete first moment, with all old and angular factors, occurs with the exact scalar
\[
                  c_p D_{\lambda,p},\qquad
       c_p=-48\epsilon_{\rm loc}\frac{\log_p g_p}{p}.             \tag{1}
\]
The scalar \(c_p\) belongs to \(i\mathbf Z_p^\times\), and \(D_{\lambda,p}\in i\mathbf Z_p\). For every such inert \(p\) there is a fixed-tame-level Serre modular form whose normalized even \(U_p\)-iterates tend to (1) times the usual Fourier series of \(E'\) depleted at the old places. For the primes satisfying, in addition,
\[
        (3/p)=(73/p)=(137/p)=1,                                   \tag{2}
\]
there is a fixed finite list of algebraic, prime-to-\(p\) Schwartz data giving **overconvergent** weight-two cusp forms with that same limit. Their logarithmic factors use both regular refinements of actual weight-one dihedral cusp forms. For a fixed tame modular curve \(X\), polynomial \(e_{E'}\) in its good Hecke operators and finite old set \(S'\supset S\), the resulting differential \(\mathcal H_{\lambda,p}\,dq/q\) has zero residues, defines a proper de Rham class and satisfies
\[
 e_{E'}[\mathcal H_{\lambda,p}\,dq/q]
     =c_pD_{\lambda,p}[f_{E'}^{[S']}\,dq/q]
       \quad\text{in } H^1_{\rm dR}(X)\otimes\overline{\mathbf Q}_p . \tag{3}
\]
Here \(q\) is the Fourier parameter and \([S']\) deletes all positive Fourier indices meeting \(S'\). The fixed differential on the right is nonzero, with Fourier coefficient one at \(q\). In particular the original infinite usual primary group implies that \(e_{E'}\mathcal H_{\lambda,p}\) has an overconvergent weight-zero primitive. Existence of that primitive is equivalent to \(D_{\lambda,p}=0\). The four independent quadratic conditions including \((-1/p)=-1\) have density \(1/16\). The coefficient limit prior to making the refined lift does not require (2).

**1. All-depth control of the unshifted spherical logarithmic series.** Let \(A_r^e\) be the unregularized projected toric packet at conductor \(p^r\) and \(S_{e,r}\) the symmetric first moment in R210, with its original half-translation and division by \(i\). Every odd layer is identically zero in characteristic zero for these two \(e\). In fact, at a character \(\nu\) of exact local conductor \(p^s>1\) with \(s\) odd, R195 (3a) and Burungale–He–Kobayashi–Ota §5.3.1 (5.4) give a vanishing central factor. The two Hecke characters there have base signs \(+1\), those of the congruent-number twists \(1,3,73,137,219,411\) as applicable, and \(p\) misses their fixed conductors. The inert local rule is multiplication of the original sign by \((-1)^s\); the same parity holds for \(\nu^{-1}\). The classical Waldspurger identity annihilates the primitive toric period of \(v\). At positive lower conductor \(s\) the first drop, from \(s+1\) to \(s\), contributes zero when tested at a primitive \(\nu\) of conductor \(p^s\): the tree relation is \({\rm Tr}\,A_{s+1}^e=-{\rm inf}\, A_{s-1}^e\), since \(a_p(E')=0\). Two subsequent drops contribute \(-p\) at each pair of levels by the same relation. At the trivial character every level has zero mass by \(A_0^e=0\) and the initial spherical relation. This covers every character at every odd level, including the torus-unit quotient at level one. Finite Fourier inversion proves \(A_{2k+1}^e=0\).

On even levels the integral signed relation is R210 (4),
\[
       iS_{e,2k}=(-1)^k p^{k-1}D_{\lambda,p}
                                          +O(p^{2k-1})\qquad(k\ge1). \tag{4}
\]
For \(p\nmid m,\ (m,S)=1,\ r\ge1\), the complete shell satisfies
\[
  \epsilon_{\rm loc}
   \sum_{\substack{Nx=m p^r\\x\notin p\mathcal O}}F_\lambda(x)
        \log_p(XY/\overline{XY})
    =48\log_p(g_p)a_m(E') S_{e,r}+ O(p^r).                       \tag{5}
\]
Indeed R210 (8),(9) identifies the primitive image line with the normalized angle and counts twelve generators and the two projective global Gaussian units. The away operator is the full \(T_m\), including imprimitive ideals, by R212 §1 and R221 (9). The factor two taking the anti-invariant part gives the full \(48\). A point with \(p\mid Nx\) is primitive at \(p\) exactly when both \(X,Y\) are units, since \(K_p\) is unramified quadratic. The finite old weights are integral and the nonarchimedean error in (5) is uniform in the whole index \(m\).

Define
\[
 \mathcal X_{\lambda,p}(q)=\sum_{x:\ X,Y\in\mathcal O_{K_p}^\times}
       i^{-1}F_\lambda(x)\log_p(XY/\overline{XY})q^{Nx}.
\]
In the sum \(x\) runs over \(\mathcal O\). It is a Serre form of weight two at fixed tame level. Indeed take the harmonic theta of
\(((XY)^t-(\bar X\bar Y)^t)/(it)\) with \(t=(p^2-1)p^j\) and lift the fixed old Schwartz function. The polynomial is harmonic for the Gaussian Laplacian of \(NX+3NY\), with weight \(2+2t\) after taking theta. Its values converge uniformly on the whole lattice to the displayed logarithm: on units use the exponential of \(t\log_p\), and on nonunits use \(t-v_p(t)\longrightarrow\infty\). Conjugate slots have the same inert valuation. The tame group for all these theta functions can be taken fixed by the lattice and its old test function. Their weights tend to two and the coefficientwise supremum norm respects the bound before summation.

Let \(U\) act by \(a_n(Uh)=a_{pn}(h)\). From (4),(5) and the odd-layer result one obtains
\[
 \left\|(-p)^{-k}U^{2k}\mathcal X_{\lambda,p}
                       -c_pD_{\lambda,p}f_{E'}^{[S]}\right\|_q\le p^{-k}.
                                                                    \tag{6}
\]
Indeed at \(n=m p^{2h}\) insert \(r=2k+2h\) and \(a_{p^{2h}}=(-p)^h\). Division first by \(i\) and then by \((-p)^k\) gives precisely the minus sign in (1); the residual error has valuation at least \(k+2h\). At \(n=m p^{2h+1}\) the main term is zero and the error has valuation at least \(k+2h+1\). All coefficients at the old deleted indices are zero. One consequence valid on this entire inert set is that \(D_{\lambda,p}=0\) if and only if the coefficientwise primitive \(\int\mathcal X_{\lambda,p}\,dq/q\) is bounded. Under vanishing it is in fact integral by (5); otherwise its primitive coefficients at \(p^{2k}\) have unbounded negative valuations. This assertion concerns the full Serre series. The next sections construct the geometric overconvergent representative on (2).

**2. A bi-toric finite seed mapping onto the specified old vector.** Put \(G=PB^\times\) and \(U^S=\prod_{\ell\notin S}P\mathcal O_\ell^\times\). Let \(H\) denote the compact image of the old integral Gaussian torus, with probability Haar measure. Use the fixed list \(H_0\), with counting measure, in \(w^0_e\). The level may be shrunk at \(S\) so that \(w^0_e\) is fixed by \(U'_S\), that \(H\) normalizes \(U'_S\), and the level is in the kernel of each imposed character on \(H\). Intersect the conjugates of an initial open subgroup by this compact group and shrink if necessary; the intersection is still open. Use one level for both targets. The target \(w^0_e\) has right \(H\)-type \(e^{-1}\). At the identity the linear form \(L_{\theta}(w)=\int_H\theta(b)w((b,1^S))\,db\) on the \(U^S\)-spherical part of the automorphic representation \(\Pi'\) of \(E'\) is nonzero. The compact unit list computes the full base-point toric period up to its nonzero rational volume since \(h(K)=1\), the infinite weight is trivial and all outside places are spherical. This is the genuine R195 calibration, \(L(E_1,1)L(E_3,1)\ne0\), with nonzero old toric tests on \(v\). Its conjugate is also nonzero since \(v\) is real. Choose the left donor once.

For a compactly supported locally constant function \(\phi\) on \(G_S=\prod_{\ell\in S}G(\mathbf Q_\ell)\) put
\[
 P\phi(g)=\sum_{\gamma\in G(\mathbf Q)}
       \phi(\gamma_Sg_S){\bf1}_{U^S}(\gamma^S g^S).
\]
Real infinity is suppressed through the full compact projective group there. At fixed finite right level this Poincaré sum is finite at every argument. Take \(\phi\) right \(U'_S\)-invariant of right type \(e^{-1}\) and left type \(\theta^{-1}\) under \(H\). In the finite space of automorphic functions with this right level, the orthogonal projections of the \(P\phi\)'s onto \(\Pi'\) span its complete right \(e^{-1}\) part. To see this, if \(w\) in that part annihilates them, unfold the scalar product and average the test function on the left. The integral against any unprojected compact \(\phi_0\) then pairs it, up to a fixed nonzero volume, with the conjugate of \(L_\theta(R(g_S)w)\). Right averaging over \(U'_S,H\) retains precisely the type already present in \(w\). With the opposite convention for a left translate the conjugate donor occurs, which has the same nonvanishing. Since \(\Pi'^{U^S}\) is the irreducible representation \(\otimes_{\ell\in S}\Pi'_\ell\) as a \(G_S\)-representation, the orbit of a nonzero \(w\) spans it. This contradicts vanishing of the nonzero donor on every such translate. This argument uses the full \(G_S\); irreducibility for its integral compact subgroup would not suffice.

Strong multiplicity one and simultaneous semisimplicity on this finite definite space give a polynomial \(P_{\Pi'}\) in finitely many spherical good Hecke operators projecting onto all \(\Pi'\)-copies. It can be taken over \(\mathbf Q\): the space has a rational function model, the eigenvalues of \(E'\) are rational and the other systems form complete Galois orbits. Periodization and all old types have algebraic coordinates. The finite linear span just proved therefore admits a finite algebraic solution \(\phi\) with \(P_{\Pi'}P\phi=6w_e^0\). More explicitly, use averages of characteristic functions of sufficiently small compact open cosets; finite sums, probabilities of intersecting compact opens, and the entries of the finite definite pairing are algebraic, so linear solving on a finite spanning list descends. At each extra prime in the Hecke polynomial act on the mother Schwartz function by actual spherical convolution before periodization. This commutes with the sum defining \(P\). Put \(S'=S\cup\{\text{these extra primes for both rows}\}\). We have produced fixed functions \(\Phi_e\) on \(G_{S'}\) such that
\[
          P\Phi_e=6w_e^0                                                  \tag{7}
\]
as whole automorphic functions with the spherical extensions outside \(S'\). At the added primes the test is bi-maximal, of trivial unit-torus type on both sides. No Hecke action on a moving high weight is used for (7).

Here is the exact theta pullback of this identity. Split the compact projective support into the finitely many parity vectors of \(v_\ell N\) at \(S'\). On each use representatives \(\delta_\ell\in B_\ell^\times\) with \(v_\ell N\delta_\ell=d_\ell\in\{0,1\}\) in its prescribed parity and put \(A=\prod_{\ell\in S'}\ell^{d_\ell}\). The inverse image of the compact support on this shell is compact, disjoint from determinant zero, and its extended test function is locally constant on the entire vector space, extended by zero. At other primes use the integral maximal lattice. For \(n\) coprime to \(S'\), representatives \(\delta\) are rational quaternions of norm \(An\) in this lattice with those local tests. For a specified integral outside ideal of norm \(n\), they are exactly the two signed lifts per rational projective class \([\delta]\) whose coset is that ideal and whose old determinant parities agree. Indeed locally the center shifts determinant valuations by even integers. A single rational scalar realizes all required shifts, leaving only a rational unit everywhere, hence \(\pm1\). At a prime of \(n\), use its actual two elementary divisors, including those with a nontrivial central factor. With \(\gamma=[\delta]^{-1}\), the argument of the summand in the Poincaré series is precisely \(\Phi_e(\delta_{S'}^{-1})\). The local representative of the vertex outside \(S'\) is held fixed; its right compact values agree on the coset. Thus the sum of these weights for the two signed lifts, over every allowed parity cell, is \(2 P\Phi_e\) at that vertex. This factor of two is the reason for the factor six in (7), recovering twelve generators, with the whole \(H_0\) still in \(w_e^0\).

In each such cell form the logarithmic theta series
\[
 \sum_{\substack{\delta=X+Yj,\ X,Y\ \text{units at }p\\ (n,S')=1,\ N\delta=An}}
  \frac{\Phi_e(\delta_{S'}^{-1})-\overline{\Phi_e(\delta_{S'}^{-1})}}{2i^2}\,
       \log_p(XY/\overline{XY})\,q^n,                                  \tag{8}
\]
summed over \(n\ge1\) and all old cells. The bar on the algebraic coefficient uses the fixed complex conjugation **before** the \(p\)-adic embedding. Formula (8) uses \(i^{-1}\operatorname{Im}\Phi_e\), so conjugation of the logarithm is not being applied to that coefficient. Call the resulting sum \(\mathcal H_{\lambda,p}\). Its slope reads the same target as (6). For \(n=mp^r,\ r\ge1\), all primitive \(p\)-images are free lines modulo \(p^r\); \(A\) is a unit. In the model \(j:y\mapsto\tau\bar y,\ N\tau=-3\), the ratio of that line is \(X/(\bar\tau\bar Y)\bmod p^r\), giving
\[
 \log_p(XY/\overline{XY})
     \equiv 2\log_p(\alpha/\bar\alpha)-\log_p(\tau/\bar\tau)
              \pmod {p^r}
\]
for a primitive generator \(\alpha\) of the line. This congruence holds before averaging any of the old tests and is unchanged by the sign of the rational lift. The constant term vanishes after summing over vertices by the zero target mass. Now apply (7) at each vertex, the full spherical \(T_m\) away, and the multiplicity-two projective Gaussian unit comparison in R210 (9). Equation (5) follows exactly for (8) in place of the original sum with its \(i^{-1}\) factor restored on both sides, whence (6) holds for \(\mathcal H_{\lambda,p}\) and \(f^{[S']}_{E'}\). The finitely many algebraic denominators introduced in the seed are units outside a fixed finite set of rational primes. For that reason summing over the old cells preserves every indicated \(p^r\) error. This proves the normalized coefficient limit without any equivariance assumption on an unprojected entry \(v(x^{-1}s)\).

**3. The finite Gaussian characters and their old Euler terms.** In (8) apply the following argument separately to \(\Phi_e(\delta^{-1})\) and its coefficient conjugate. After multiplying \(X,Y\) by one fixed positive integer their two integral Gaussian coordinates at \(S'\) are tested by a function on a fixed finite product of residue rings. Outside \(S'\) both coordinates are independently integral: away from 2 the maximal order has basis \(1,j\) over \(\mathbf Z_\ell[i]\). On each old residue ring separate the valuation \(0,\ldots,d-1\) and the ball of elements divisible by the modulus \(\mathfrak l^d\), for each Gaussian prime \(\mathfrak l\). On each stratum the remaining nonzero truncated unit coordinates are a quotient of the product of the full local unit groups. Expand the finite test in their characters. The stabilizer on a ball divisible by \(\mathfrak l^d\) includes every unit, so that coordinate carries the trivial unit character there; all higher valuations remain in the series. This procedure includes the split old primes and both of their valuations and does not assume that each separate slot is prime to \(S'\).

For \(u,v\) in the compact integral Gaussian torus the variable \(u\delta v\) has slots \(uXv,uY\bar v\). Its coefficient, before conjugation, transforms by \(e(u)\theta(v)\). Consequently each surviving pair of unit characters \(\eta_X,\eta_Y\), trivial on units outside \(S'\), satisfies
\[
 \eta_X\eta_Y=e,\qquad \eta_X\eta_Y^c=\theta,\qquad
      \eta_X/\eta_X^c=\lambda\kappa,\quad \eta_Y/\eta_Y^c=\lambda. \tag{9}
\]
The conjugate summand inverts the two first right sides and leaves their quadratic ratios unchanged. The tests preserve strata under these unit actions, so (9) holds for every Fourier component with nonzero coefficient. Each Gaussian ideal sum vanishes unless its unit character is trivial on the diagonal \(\mu_4\). This follows by multiplication of that slot's global elements by \(i\); both its norm and \(\log_p(X/\bar X)\) are unchanged. When it survives, the prescribed local unit characters extend uniquely to the finite-order Hecke character unramified off \(S'\) with that unit convention and trivial infinity type. Indeed every ideal is principal and the generator ambiguity is \(\mu_4\). Equivalently factor out the fixed generator of its old minimum-valuation ideal and define the ideal coefficient by evaluating the generator's unit parts. Choose the convention for the primitive ideal character to agree with this coefficient (using inverse idelic unit characters would replace \(\eta\) by its inverse in the usual Artin notation). The ratios in (9) are quadratic and so have the same names under either convention. They agree globally by class number one.

Concretely, a single Gaussian stratum sum can be written by choosing Gaussian generators of the fixed lower valuation bounds, then requiring its remaining variable to be a unit at each place of an exact valuation and imposing no condition on each upper ball. The unit residues give a fixed scalar times \(\eta\) on ideals; the four possible generators give the actual multiplicity four. For the logarithmic slot one differentiates
\[
                 \eta(\mathfrak b)(1+\varepsilon L_K(\mathfrak b)),\qquad
 L_K((z))=\log_p(z/\bar z),\quad \varepsilon^2=0,\quad (\mathfrak b,p)=1.
                                                                    \tag{10}
\]
A fixed multiplier \(z_0\) in that slot contributes its literal term \(L_K((z_0))\) times the undifferentiated theta series. For an exact valuation stratum where the primitive character is unramified but its residual ideal must be a unit at \(\mathfrak l\), apply the dual-number Euler deletion \(1-\eta(\mathfrak l)(1+\varepsilon L_K(\mathfrak l))V_{N\mathfrak l}\). At a ramified prime the primitive ideal coefficients already enforce that deletion. An unrestricted upper ball retains the complete Euler series, including its uniformizer values; if a prime is shared by two slots do this independently in each. Thus no prime-by-prime period ratio is necessary. Multiplication of two slots and the product rule return exactly \(L_K(X)+L_K(Y)\). The positive norm and old rational scalings in the exponent are retained by the corresponding finite degeneracy operators, including coefficient extraction \(a_{An}\) to pass from norm \(An\) to \(n\). On first clearing rational lattice denominators this is a finite composition of \(V_m,U_m\) and deletions at fixed tame primes. Make the final deletion at rational indices meeting \(S'\) only after the two slots are multiplied. Every step can be performed on one fixed tame cover for all \(p\). The initial theta of a primitive ideal character includes one term per ideal; the preceding finite residue expansions and four-generator factors are identities on coefficients, prior to using any modularity. At \(p\) the two slots are separately depleted by the coefficient filter \(1-V_p U_p\); this condition is present in (8) also at indices prime to \(p\).

**4. Both regular refinements and their normalized tangent sum.** We prove overconvergence of the logarithmic theta in (10) coefficient by coefficient, including the primes of its conductor. Write \(\eta\) for a surviving primitive Gaussian Hecke character. Its ratio under conjugation equals the nontrivial quadratic character cutting out \(K F/K\), where \(F\) is one of
\[
 \mathbf Q(\sqrt{137}),\quad\mathbf Q(\sqrt{411}),\quad
 \mathbf Q(\sqrt{73}),\quad\mathbf Q(\sqrt{219}).
\]
Indeed over \(K\), adjoining \(\sqrt{-3d}\) and adjoining \(\sqrt{3d}\) give the same field. Let \(K_*\) be the other imaginary quadratic field in \(K F\). Under (2), \(p\) is split in \(F\) and inert in both \(K,K_*\). The primitive weight-one theta cusp form of \(\eta\) has odd irreducible Artin representation \(\rho=\operatorname{Ind}_{K}^{\mathbf Q}\eta\). The projective image is the Klein four group. Its index-two image coming from \(K\) has order two by the quadratic ratio; a lift of complex conjugation gives the other projective involution, inverting that ratio. The adjoint trace-zero representation is the sum of the three distinct quadratic characters of \(K F/\mathbf Q\). The representation is also induced from either of the other two quadratic subfields, since on each inverse image of an order-two projective subgroup its image is diagonalizable over a number field and the elements outside swap the two eigenlines. Its induction from the real \(F\) has mixed signatures at infinity because \(\rho\) is odd. At \(p\) the inert unramified Gaussian Frobenius has trace zero and nonzero determinant; its two distinct refinement eigenvalues are \(\alpha,-\alpha\).

For each of \(J=K,K_*\), use the unique anticyclotomic infinitesimal character \(L_J\) normalized by
\[
       L_J(\mathfrak b)=h_J^{-1}\log_p(z/\bar z),
                  \quad \mathfrak b^{h_J}=(z),\quad(\mathfrak b,p)=1,
                                                                    \tag{11}
\]
with \(h_J\) the class number and a fixed \(p\)-adic embedding. Finite unit ambiguity disappears from the logarithm. The corresponding Galois character follows from abelian class field theory; its inertia restriction at the inert prime is the same anti-log map up to the shared reciprocity convention. For example on principal units \(z\) that local character is \(-\log_p(z/\bar z)\) when the prime-to-\(p\) ideal Frobenius is evaluated by (11). This proves both its nonvanishing and the proportionality at inertia: via the two embedded completions, both equal the unique unramified quadratic extension of \(\mathbf Q_p\), and the nontrivial field automorphism is the same local Frobenius. More generally write \(L_{K_*}|_{I_p}=q_* L_K|_{I_p}\), where \(q_*\ne0\) is the quotient on any one principal unit with nonzero anti-log. With the common reciprocity convention and the just specified embeddings the quotient is one; retaining \(q_*\) makes the comparison independent of any rescaling of the second auxiliary character.

Let \(A\) denote the trace-zero involution of \(\rho\) which is \(+1\) on its \(\eta\)-line over \(K\) and \(-1\) on its conjugate line. Let \(B_*\) be the analogous trace-zero involution for either ordered inducing pair over \(K_*\). The classes \(z_K,z_*\) obtained by deforming the two respective inducing characters by (11) have restrictions to the two subgroups with first-order matrices \(A L_K,B_* L_{K_*}\). They take values, as adjoint cocycles up to coboundary, in the two distinct quadratic lines of the adjoint. This can also be seen by extending the anti-invariant homomorphisms on the index-two subgroups via restriction and averaging; characteristic zero removes index-two group cohomology. The two trace-zero involutions anticommute: for instance in the inducing basis over \(K\) one is diagonal and the other exchanges the two lines, or use that their anticommutator is scalar with trace equal to twice their orthogonal trace pairing. Frobenius at \(p\) conjugates each involution to its negative. In its ordered eigenbasis write
\[
  A=\begin{pmatrix}0&a_1\\a_2&0\end{pmatrix},\qquad
  B_*=\begin{pmatrix}0&b_1\\b_2&0\end{pmatrix},\qquad
 a_1a_2=b_1b_2=1,\quad a_1 b_2+a_2 b_1=0 .
\]
The two fixed-determinant infinitesimal representations given by the cocycles
\[
 z_{\rm up}=z_K-\frac{a_2}{q_*b_2}z_*,
 \qquad
 z_{\rm low}=z_K-\frac{a_1}{q_*b_1}z_*,
 \qquad
             (z_{\rm up}+z_{\rm low})/2=z_K                         \tag{12}
\]
are ordinary for opposite refinements. At inertia the first is strictly upper, the second strictly lower. Changing representatives by coboundaries in each quadratic line kills the cocycle at one chosen Frobenius lift, since Frobenius acts there by \(-1\); this preserves the inertia restriction. These are triangular deformations on the whole decomposition group with unramified quotient, whose quotient Frobenius has its prescribed original eigenvalue. Each is a nonzero global cohomology class by its nonzero \(K\)-component. Both are unramified deformations on inertia away from \(p\) in the sense that their inertia cocycles are coboundaries; (11) is unramified there and the finite residual inertia order is invertible in characteristic zero. Thus inertia-invariant ranks do not change.

Bellaïche–Dimitrov §6, Theorem 6.2 identifies the constant-determinant ordinary deformation ring with the fiber of the ordinary eigencurve over weight one; §7 Theorem 7.2 gives the same ring on the full eigencurve. The hypotheses here are primitive weight one, irreducibility and regularity at \(p\), all checked above. For each refinement (12) therefore gives the actual normalized generalized overconvergent weight-one cusp form: the dual-number eigenform has constant component the classical stabilization and first Fourier coefficient \(1+0\varepsilon\). Equivalently, the doubly infinitesimal Hecke pairing giving the first coefficient tangent is expressed by Darmon–Lauder–Rotger, introduction (1), proof of Theorem 1 in §2. They describe the subspace killed by the *square* of the eigensystem ideal at a real-multiplication form split at \(p\); only this first tangent, not an assertion of total ramification index exactly two, is used. The scaling of their unique normalized tangent is fixed here by its Galois class (12).

For \(\ell\nmid p N_\eta\), the mean of the two first-order Hecke traces is the trace derivative of \(\operatorname{Ind}_K(\eta(1+\varepsilon L_K))\), by the literal last equality in (12). For \(\ell\mid N_\eta\), Bellaïche–Dimitrov Proposition 7.1 says that \(U_\ell\) in the completed full local ring is Frobenius on a free rank-one inertia-invariant summand when \(a_\ell\ne0\), and is zero with zero inertia invariants when \(a_\ell=0\). This also commutes with taking the mean of first derivatives. For instance the trace of Frobenius on that summand is the trace of Frobenius times the finite inertia averaging idempotent; its first derivative is linear in the infinitesimal cocycle. Thus the same statement holds at these conductor primes with the complete primitive local Euler factors. Multiplicativity and the derivative of the finite Euler recurrences give every coefficient prime to \(p\), including the old bad prime powers. The mean of the first-order components of the two stabilized forms, **after \(p\)-depletion**, is precisely the logarithmic theta in (10); no uncontrolled scalar in an adjoint tangent or choice of unit in (11) remains. Before depletion the zeroth components are different stabilizations; at indices prime to \(p\) they have identical coefficients. This argument does not assert that the undepleted inducing deformation at inert \(p\) itself has an ordinary local quotient.

At all primes outside the tame conductor one may deplete by the finite coefficient filters of §3. At \(p\), \(V_p\) is defined on a possibly smaller strict ordinary neighborhood through the canonical-subgroup quotient and \(U_p\) preserves overconvergence, so the same is true of the depleted individual forms and their derivatives. The products in (8) are now products of genuine overconvergent weight-one cusp forms, at one fixed tame level. All the derivatives of the old fixed scalar multipliers and deleted Euler terms from §3 remain included. Sums of their conjugate algebraic test data use the same argument. This proves the overconvergence claimed for \(\mathcal H_{\lambda,p}\).

**5. The proper class and the exactness test.** Work on the fixed tame modular curve \(X=X_1(M)\) for sufficiently divisible fixed \(M\), increasing it for the finite tame operators in §3 and for a fine level. A common such \(M\) works for both rows. The condition at \(p\) uses the usual canonical component identifying overconvergent forms with forms on a strict ordinary neighborhood of this fixed tame curve. On any appropriate overconvergent affinoid for \(\mathcal H_{\lambda,p}\), \(U\) has a compact slope decomposition after shrinking as necessary. Its finite-dimensional slope pieces embed in \(q\)-expansions, and the coefficient supremum norm is comparable there to any Banach norm: the upper bound follows from the expansion at a cusp, and finitely many coefficient functionals separate a finite-dimensional space.

The right side of (6) belongs entirely to slope \(1/2\), since \(U^2 f_{E'}^{[S']}=-p f_{E'}^{[S']}\) exactly. Apply (6) to the remainder \(h=\mathcal H_{\lambda,p}-c_pD_{\lambda,p}f_{E'}^{[S']}\). We have \(\|U^{2k}h\|_q=O(p^{-2k})\). If \(h\) had a nonzero slope below one, decompose \(h=v+w\) at the last slope strictly below one, with \(v\) in the finite subspace and the spectral radius of \(U\) on the remaining subspace at most \(p^{-1}\). For every \(\delta>0\) one has \(\|U^{2k}w\|=O_\delta(p^{-2k(1-\delta)})\) by the spectral radius formula. On the finite subspace the inverse powers have norm \(O_\delta(p^{2k(s+\delta)})\), where \(s<1\) is its largest slope. Pass to the coefficient norm there and choose \(2\delta<1-s\). The bound on \(U^{2k}h\) forces \(v=0\). Thus the slope-strictly-below-one component is exactly the old form in (3), not a coefficientwise limit being assumed to identify Banach slopes without a bound on the rest.

In weight two Coleman's Theorems 5.1 and 5.4 compare the overconvergent quotient by \(\vartheta M_0^\dagger\), \(\vartheta=q\,d/dq\), with the first de Rham cohomology of the ordinary wide open (allowing cuspidal logarithmic poles), and identify \(U\) with \({\rm Ver}\), where \({\rm Frob}\,{\rm Ver}=p\). On the residue quotient at cusps and supersingular discs Frobenius is multiplication by \(p\) times a permutation of the geometric punctures: pull back a local \(dt/t\) by a Frobenius lift, or use the étale labels and the residue sequence. Consequently \({\rm Ver}\) has slope zero there. The slope computation applies to the cohomological quotient as well, by functoriality (or by the finite-dimensional slope decomposition of this quotient). The entire differential of (8) has zero boundary residues, so its class is in the image of \(H^1_{\rm dR}(X)\). This image embeds into the wide-open group by the localization sequence.

Take a fixed rational good Hecke polynomial \(e_{E'}\) which is the projector to the \(E'\)-isotypic part **on proper cohomology of the resulting fixed \(X\)**. It can differ from the polynomial on the definite finite space in §2. Choose the primes of this polynomial away from the fixed tame level; exclude their finite list of \(p\)'s. Existence follows either from the classical semisimple decomposition of the Jacobian into newform quotients up to isogeny and the good multiplicity-one theorem, or from this decomposition on Betti cohomology followed by comparison. It acts on the wide-open forms by the same tame correspondences commuting with \(U\). The proper summand of \(E'\), including all old degeneracies, has both slopes exactly \(1/2\) when \(p\) is inert and good: the Frobenius polynomial of \(E'\) is \(Z^2+p\), and \({\rm Ver}=p/{\rm Frob}\) has the same slopes. Hence the proper class of \(h\), which has no slope below one, is annihilated by this fixed projector. The old form \(f_{E'}^{[S']}\) and its holomorphic differential are fixed by it in cohomology. This proves (3).

Equivalently, (3) gives a scalar pairing on a fixed proper class: choose any fixed algebraic de Rham class \(b\) on \(X\) with \(\langle[f_{E'}^{[S']}dq/q],b\rangle\ne0\). Such a class exists by Poincaré duality; it may be taken rational since the form is rational and the pairing is perfect over \(\mathbf Q\). Divide the actual proper cup product of \(e_{E'}[\mathcal H_{\lambda,p}\,dq/q]\) with \(b\) by this fixed nonzero number to obtain (1). Coleman's Theorem 5.4 shows that its vanishing is equivalent to the asserted overconvergent primitive. A nonzero pairing for either target at any such study prime implies finiteness of its original usual primary group by R210 (7). No lower bound for this pairing as \(p\) varies is obtained. Although its target is now fixed proper de Rham cohomology, the form paired against \(b\) uses the actual \(p\)-adic logarithm, two \(p\)-dependent refinements and a \(p\)-depletion. No fixed algebraic \(p\)-independent de Rham class or finite algebraic-coefficient combination of fixed logarithms has been substituted for it.

**Sources.** Burungale–He–Kobayashi–Ota, *Hecke \(L\)-values, definite Shimura sets and Mod \(\ell\) non-vanishing*, §5.3.1 case I, (5.4), for the local-conductor parity of the global root number (no cross-prime nonvanishing theorem from that work is used here): https://arxiv.org/html/2408.13932v2 . Bellaïche–Dimitrov, *On the eigencurve at classical weight one points*, §2.1, §6 Theorem 6.2, §7 Proposition 7.1 and Theorem 7.2, author manuscript pp. 17–20: https://people.brandeis.edu/~jbellaic/preprint/wt1-eigencurve-v24.pdf . Darmon–Lauder–Rotger, *Overconvergent generalised eigenforms of weight one and class fields of real quadratic fields*, Adv. Math. 283 (2015), 130–142, p. 132 (1) and §2, pp. 138–141, for actual fixed-weight generalized eigenforms and the infinitesimal trace description at regular real multiplication points: https://www.math.mcgill.ca/darmon/pub/Articles/Research/66.DLR3/published.pdf . R. Coleman, *Classical and overconvergent modular forms*, Invent. Math. 124 (1996), §5 Theorems 5.1, 5.2 and 5.4, and §6, for the wide-open cohomological quotient, Frobenius/Verschiebung and small slopes: https://www.wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf . R195 works with unreflected \(\lambda\theta\) and fixes the actual donor; R199 (4) selects this one \(v\); R210 (4),(7)–(9) and R212 §1 give the signed normalization and full away shell. R221 recovers the first residue digit by a fixed-level harmonic Bockstein. Here the representative and proper cohomological comparison keep the original complete characteristic-zero first derivative.


## Root review: actual modular forms and the precise original period

The root has read the complete actual UTF-8 proof blob
\(\texttt{124ef76ed5cbcd5b91e85006e6bae4ec42a8ef90}\)
(35,280 bytes). The direct primary-source checks include
Bellaïche--Dimitrov, Definition 2.1, Lemma 2.3, Theorems 6.2
and 7.2 and Proposition 7.1 in arXiv:1301.0712; the
Darmon--Lauder--Rotger description of the fixed-weight tangent
and its normalized generalized eigenform; and Coleman,
section 5, especially Theorems 5.1 and 5.4 and the residue
calculation. These are checks of the specified passages, not
a claim that every statement in those papers was reread.

The original rows here are the unreflected \(a\theta,c\theta\)
rows of R210. The identity \(P\Phi_e=6w_e^0\) is imposed in the
entire definite automorphic function space before either the
logarithmic operation or the varying-weight construction.
In the right-ideal description, the outside condition is
\(\delta^{S'}K=g^{S'}K\); the term in the Poincaré sum is
\(\gamma=\delta^{-1}\), so
\((\delta^{-1}g)^{S'}\in K\). This reconciles the inverse
convention with the image-vertex convention and leaves the
two rational signs and all twelve order units present.

The weight-one input is an actual ordinary deformation at
each of the two regular refinements. Matching adjoint
representations alone would not give it. Here the two
explicit cocycles have the required zero lower inertia
coordinate and unramified quotient, after the stated
coboundary adjustment of Frobenius; they are unramified at
all other new places. Their mean is exactly the original
Gaussian logarithmic cocycle. The full Hecke algebra and
the inertia-invariant Frobenius description at bad primes
supply its bad Euler coefficients. The fixed algebraic
Schwartz translations and old Euler operators are applied
with their logarithmic derivatives included. Consequently
there is no unidentified scalar multiplying the desired
logarithmic theta series.

The coefficientwise estimate is used with care. On a
finite-dimensional small-slope generalized eigenspace,
the Fourier norm and a Banach norm are equivalent. The
complement has the spectral bound used in the proof.
Combining these two assertions with the estimate for the
even iterates rules out every slope below one except the
specified original \(E'\) contribution. It does not
assert equality of these norms on the whole overconvergent
space.

In Coleman's quotient the residue module has Frobenius
equal to \(p\) times a finite permutation, and hence
\(U=V\) has slope zero there. The preceding slope
calculation therefore kills all residues, including those
at supersingular boundary annuli. Only after this step
does the fixed old \(E'\) projector act on proper
\(H^1_{\mathrm{dR}}\); its isocrystal has the two slopes
\(1/2\). The complementary part of the form has no
remaining component in that quotient. This proves the
displayed proper-cohomology identity with
\(-48\epsilon_{\rm loc}\log(g_p)/p\), retaining the
complete original signed derivative, not merely its
first residue digit.

The all-inert coefficient limit and the overconvergent
realization have different stated scopes. The latter
currently uses the four quadratic splitting conditions,
a density-\(1/16\) set before discarding finitely many
primes. On this set, vanishing is equivalent to the
existence of the specified overconvergent primitive.
The logarithms, refinement choices and study depletion
still depend on \(p\). This proof does not identify these
classes with a single fixed algebraic de Rham class, or
with a fixed finite list of logarithms of algebraic
numbers. Thus a nonzero original proper class for
infinitely many distinct study primes remains to be
proved; the original usual-primary consequence is
invoked only if that original derivative is nonzero.
