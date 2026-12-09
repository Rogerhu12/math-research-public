# Two physical horizontal signs on the entire level-raising edge space

Use the two unreflected R199/R219 characters \(\chi_a=\theta a,\chi_c=\theta c\). Neither test uses the reflected 137 character of the separate balanced construction. Use R215 and R222 at an auxiliary prime \(l=5\bmod12,\ m=p^e\mid l-1,\ p>3\), and keep the same original integral vertex function \(v\) before the optional common denominator normalization in R222. Let \(h\) be the edge function (R222 (2)) with values in \(\mathbf Z/m\). Let \(D=D_\lambda\) be its actual imaginary-character difference of the two horizontal directions, regarded also as a divisor on the oriented-edge set. Define an additional integral cycle \(D^+=\sum_t\operatorname{Re}\chi_\lambda(t)([t,e_2]+[t,e_1])\) there. It is permissible to evaluate a projective rational function on this zero-cycle even when its degree is nonzero on a particular component. The edge reversal \(W\) satisfies \(WD=\kappa_\lambda D^+\). Indeed reversing the edge from \(e_2\) gives \(e_1\) on the \(\pi^{-1}t\) label, and reversing \(e_1\) gives \(e_2\) on the \(\bar\pi^{-1}t\) label. Reindexing the complete old torus table gives the same real weight with coefficient \(\kappa_\lambda\) in both cases.

For each \((n,lS)=1\) put
\[
 V_\lambda(n)=\prod_{N(\alpha\mathcal O)=n}(Q(\alpha)\overline{Q(\alpha)})^{\operatorname{Re}L_\lambda(\alpha)}
      \in\mathbf Q_{>0},\qquad
  \mathcal B(n)=h(T_nD),\quad \mathcal C(n)=h(T_nWD).
\]
The original \(U_\lambda(n)\) is in \(K^1\), and \(J_lU_\lambda(n)=2I(n)\), \(J_lV_\lambda(n)=2R(n)\) by conjugation of the integral ideals. Both have unit reductions. With \(a=a_l(f')\), the original fixed-level trace \(Z_l=\operatorname{Tr} I\) of R215 satisfies
\[
 \frac{\mathcal B(n)}2=a_n d_l-a I(n)-2\kappa_\lambda R(n),
 \qquad \frac{\mathcal C(n)}2= Z_l(n)-2I(n)-\kappa_\lambda a R(n).       \tag{1}
\]
In particular the right-hand matrices use the same \(a\) on both old labels, even if their \(\kappa_\lambda\) differ.

Here one needs the full correction to R222's trace when transporting a mark. If \(\gamma\) generates an integral norm-\(n\) right ideal, take \(w=M_\gamma^\# e_i\) and \(V=\pm M_\gamma^\# e_{3-i}/n\) with \(\det(w,V)=1\). The unique colliding \(l\)-edge at that vertex has generator \(\beta\) with image line \([w]\bmod l\). The composite \(\gamma\beta\) has horizontal image at \(l\) and is \(\pi\alpha\) or \(\bar\pi\alpha\) according as \(i=2\) or \(1\). As \(\gamma\) varies the resulting norm-\(n\) ideals of \(\alpha\) run through the full set exactly once: the composite ideal with first step of norm \(n\) and horizontal \(l\)-image is uniquely specified by these two independent local data, and left division by the horizontal Gaussian generator is invertible at \(n\). Choices of right generator change the binary form only by sign. In R222's notation
\[
 r(A)r(B)=r(M_\alpha^\# e_1)r(M_\alpha^\# e_2)/n^2
             =3 Q(\alpha)\bar Q(\alpha)/n^2.
\]
For example at \(e_2\), \(A=M_\alpha^\# e_2/\bar\pi,\ B=-\bar\pi M_\alpha^\#e_1/n\). At the other axis the same cancellation holds. The angular difference between the full \(l\)-lift sum and the fixed individual value is \(J_l(4n^2/(Q(\alpha)\bar Q(\alpha)))\) times the integer weight of the matched branch. For the difference \(D\) the old masses in this difference are \(\operatorname{Im}L_\lambda(\pi\alpha)-\operatorname{Im}L_\lambda(\bar\pi\alpha)=2\kappa_\lambda\operatorname{Re}L_\lambda(\alpha)\). The constant \(4n^2\) has total weight zero. Thus \(\mathcal B(n)-j(H_l(T_nD))=-2\kappa_\lambda J_lV_\lambda(n)\) with \(j\) the leading-unit logarithm specified in R222. R215 (10) proves the first formula of (1).

For \(D^+\) the matched weight is instead \(\operatorname{Re}L_\lambda(\pi\alpha)+\operatorname{Re}L_\lambda(\bar\pi\alpha)=0\). There is no correction to its transported sum at any of these indices. The same complete \(H_n\) has \(H_n(D^+)=V_\lambda(n)\) in characteristic zero: \(r(M_\alpha^\# e_1)r(M_\alpha^\# e_2)=3NQ(\alpha)\), the denominator from the two marks and the norm normalization are \(3n^2\), the total real weight is zero, and the order-unit signs appear twice. The coprime relation gives \(jH_l(T_nD^+)=jV_\lambda(ln)-a jV_\lambda(n)\). Both full horizontal subsets in \(V_\lambda(ln)\) cancel, since \(\operatorname{Re}L_\lambda\) changes there to opposite multiples of \(\operatorname{Im}L_\lambda\), and their norm factors are the same \(l^2NQ(\alpha)\). On the open edges \(NQ(\gamma)=(ln)^2-3z_\gamma^2\) and its constant \(-3\) has zero total real weight. Consequently \(jV_\lambda(ln)=2H_l^{\mathrm{ev}}(ln)\) with the genuine real logarithmic row of R215. Substitute \(Z_l(n)=2I(n)+\kappa_\lambda H_l^{\rm ev}(ln)\) to obtain the second formula of (1). All of (1) also holds at \(p^e\) by the same rowwise finite sums; integers lifting the two old parts of \(L\) are fixed throughout.

**Rational old Hecke relations and two real signs.** Write \({\cal H}\) for the free abelian group on sufficiently good square indices \(n=m_0^2\) with \(m_0\) squarefree, and \(\Psi:{\cal H}\to\operatorname{End}V_{\mathrm{old}}\) for their actual good Hecke action on the entire fixed old definite vertex space. This includes its norm characters and every old compact multiplicity; one can shrink the old level once to use ordinary integral functions. Its image is a free abelian group of finite rank: in the integral vertex basis it is a subgroup of a fixed finite rank integral matrix algebra. Thus \({\cal R}=\ker\Psi\) has finite codimension also after reduction modulo any \(p\), and its vectors lift to exact integral annihilators. In (1) one also needs \(\sum c_n Z_l(n)=0\). The fixed-level forms \(Z_l\) are weight two at a fixed old level by the full R215 trace, which lowers the auxiliary level before this annihilator is used. In particular this step never takes a fixed Sturm bound at varying level. If the old vertex space has been chosen insufficiently large for their full characteristic-zero lift, add the corresponding fixed-level integral Hecke action on scalar weight-two forms to \(\Psi\); one may pass to one fixed fine level dominating it. At good study primes its proper smooth compactified modular curve has weight-two cusp lattice of relative differentials, by Kodaira–Spencer, and \(H^1(\Omega^1)\) is torsion-free by relative duality with constants. Allowing all modular forms instead amounts to differentials with at most logarithmic poles at the fixed cusps, whose first cohomology vanishes componentwise. Thus reduction of the fixed integral lattices reaches their mod-\(p^e\) versions for every \(e\), after a fixed enlargement of the old denominators. The full unnormalized trace to this level is defined at \(p^e\): in R215 the rowwise non-invariance is a scalar multiple of the same identically zero bare theta, and \(l\equiv1\bmod p^e\) in the finite Fourier calculation. For an invariant modular form after descent one may pull back to this fixed fine level without any averaging by a multiple of \(p\). This enlargement is fixed independently of \(l\). Hence every such exact relation kills the \(a_n\) row and the first Fourier coefficient of \(T_L Z_l\), equal here to \(\sum c_n Z_l(n)\).

For \(L=\sum c_n T_n\) in \({\cal R}\) write \(U_\lambda[L]=\prod U_\lambda(n)^{c_n}\) and \(V_\lambda[L]=\prod V_\lambda(n)^{c_n}\). The complete \(W\)-sign evaluation on this correspondence is
\[
 h\bigl(L(1+sW)D_\lambda\bigr)=-(a+2s)\bigl(j U_\lambda[L]+
               s\kappa_\lambda j V_\lambda[L]\bigr),\qquad s=\pm1.    \tag{2}
\]
On the right the norm-one radicand and the positive rational radicand are specified before choosing \(l\).

There are as many exact relations with jointly independent two-row valuation columns as desired. Take valuations of \(U_a,U_c\) on all oriented prime pairs outside a fixed finite set and reduce modulo \(p\). By R216 every nonzero linear combination of the two maps on \({\cal H}/p\) has infinite rank. This follows from the fresh-valuation conclusion there, enlarging the finite set after each selected column. Restriction to the finite-codimension image of \({\cal R}/p\), and passage to a target modulo a previously chosen finite-dimensional subspace, preserve this property. In two maps \(A,B\) with this property some argument \(x\) gives independent \(Ax,Bx\): otherwise choose \(y,z\) with \(Ay,Az\) independent, forcing the scalar in \(By=cAy,Bz=cAz\) to be equal by considering \(y+z\). Any other nonzero \(Ax\) can be compared with one independent of it, and for \(Ax=0\) the same comparison with \(x+y,x+z\) forces \(Bx=0\). This would make \(B=cA\), a contradiction. Induction gives \(L_1,\ldots,L_t\) with all \(2t\) valuation columns independent modulo \(p\). Choose actual integral lifts in \({\cal R}\) as above.

Fix any depth \(e\). Over \(K(\mu_{p^e})\), the Kummer coordinates of these \(2t\) norm-one elements can be prescribed arbitrarily, even after adjoining the \(p^e\)-th roots of all the fixed rational \(V_\lambda[L_j]\) and the required Gaussian study and old ray fields. Indeed outside \(Sp\) and the fixed ramification one can select an invertible modulo \(p\) minor of the columns. The selected prime pairs are unramified in the ray base. Their two valuations on each rational radicand are equal, while those of a norm-one radicand are negatives. Subtracting the two valuation readings eliminates the rational part, and 2 times the selected matrix remains invertible modulo \(p^e\). The same argument at every lower layer precludes any reduction in the absolute Kummer degrees over the rational-radical extension; equivalently use the Kummer pairing on the two eigenspaces before adjoining those roots. In particular there is an automorphism of the full Kummer field giving arbitrary values on the specified norm-one radicals and zero on every rational radical. To combine this with the ray, put \(C=K(\mu_{p^e})\) and let \(A/K\) be a finite abelian extension including \(C\) and all imposed Gaussian ray data. The Kummer group of the radicals over \(C\) is naturally a subgroup of \(\operatorname{Hom}(\langle U,V\rangle,\mu_{p^e})\). As every radicand belongs to \(K\), the action of \(\operatorname{Gal}(C/K)\) on that group is the scalar cyclotomic action. Take an element with multiplier different from one modulo \(p\); multiplication by its multiplier minus one is an automorphism on every quotient of this finite abelian \(p\)-group. In \(\operatorname{Gal}(A/C)\) this action is trivial. The intersection of the two fields over \(C\) is therefore trivial. This proves simultaneous compatibility with the entire prescribed ray, including all ramified radical valuations. Both full fields are normal over \(\mathbf Q\) after including the conjugate prime ideals: the radicands are fixed or inverted by Gaussian conjugation. Chebotarev may be applied to oriented degree-one Gaussian primes over \(K\), discarding the zero-density degree-two primes. The resulting rational primes have positive density with at least one of the chosen orientations. Normalize the quotient \(j:\mathbf F_l^\times\to\mathbf Z/p^e\) using the place over \(l\) and a single primitive cyclotomic root, consistently for all the coordinates.

Choose \(l=5\bmod12,\ l=1\bmod p^e\) with \(a_l(f')\ne\pm2\bmod p\), for example by prescribing the compatible old value of \(\theta((\pi_l))=\pm i\) and a generic norm-one Gaussian residue at \(p\). Then for every set of \(2t\) residues \(jU_\lambda[L_j]\) and vanishing \(jV_\lambda[L_j]\) the displayed full evaluations (2) occur on a positive-density set of \(l\). The ray is also generic for R199 after omitting \(z=\pm1\). There is a more precise level-raising choice. Fix \(h\ge1,\ e>2h,\ \delta=\pm1\) and let \(\alpha_l=\theta((\pi_l))\pi_l\), so \(a_l=\alpha_l+\bar\alpha_l\). Choose primary \(\pi_l\) in the same old class and \(p\)-adic class such that \(\alpha_l\equiv\delta(1+p^h i)/(1-p^h i)\bmod p^e\). Its norm is one modulo \(p^e\); its two deviations \(1-\delta\alpha_l,\ 1-\delta\bar\alpha_l\) have exact valuation \(h\), including at an inert study prime. This fixes \(v_p(1+l-\delta a_l)=2h\), and hence \(v_p(a_l-2\delta)=2h\). The old CM unit \(\theta((\pi_l))\) in this prescription need not be identified with the row-specific \(i\kappa_\lambda\). The underlying marker \(\pi_l\bmod p=\pm i\) is admissible for both original rows. On prescribing \(jU_\lambda[L_j]\) to be units for all \(j,\lambda\), the sign \(s=\delta\) in (2) is nonzero modulo \(p\), and the sign \(s=-\delta\) has valuation exactly \(2h\) modulo \(p^e\). More generally these \(2t\) original Kummer coordinates can be prescribed independently before multiplying by the two displayed sign multipliers. This holds for every sufficiently large study prime, though the auxiliary primes and the exact relations vary.

Finally \(L\) kills both degeneracy copies of the full old vertex space on the oriented-edge finite set, over characteristic zero. For either sign an integral lift of \(h\) evaluated on the integral cycle in (2) is nonzero whenever its residue above is nonzero. The usual mass pairing on the finite set is compatible with the marked cycle evaluation, or one may identify a point mass with its inverse-mass compensated function. The correspondence \(L\) is self-adjoint. Sign projection commutes with it. Some characteristic-zero \(l\)-new constituent of that sign must pair nontrivially with the indicated signed combination of the two actual toric marks. On forward and reverse trace zero the nonbacktracking operator \(U_l\) is \(-W\), so \(s=-\delta\) is the sign matching the old congruence \(a_l=(l+1)\delta\bmod p\). These are genuine Steinberg twists at \(l\); norm characters are already old. The marks are complete toric functionals: compact Gaussian units at \(l\) fix each horizontal edge, Gaussian class number one and the old unit table account for the remaining finite torus, and taking real or imaginary parts introduces just \(\chi_\lambda^{\pm1}\). Thus the nonzero finite pairing gives actual nonzero toric periods of \(l\)-new cusp forms; no claim of a unit for any individual complex-normalized period follows from the sum. The new constituents are not shown to lie in the full away-from-\(l\) congruence class of \(f'\). The same exact relation \(L\) that establishes their joint nonvanishing kills the \(a_nd_l\) term in (1); neither of the two ordinary Tate–Shafarevich conclusions is asserted.
**A single square-index translation retaining the original digit.** The square-index theorem of R216 remains true if every prime \(r\mid m_0\) is further required to satisfy \(a_{r^2}(f')\not\equiv0\bmod p\). This is an additional condition on the individual primes in a Hecke monomial. In the adjoint-word proof there, keep the two local lifts \(u,f_3\) of the inertia element and geometric or arithmetic Frobenius in the original tame-quartic type at 3, as in R211. For every characteristic-zero Brandt constituent \(\rho\) participating in the probe, its adjoint representation \(R_\rho=\operatorname{Ad}^0\rho\) satisfies the simultaneous matrix identity
\[
  1+R_\rho(u)+R_\rho(f_3)+R_\rho(uf_3)=0 .
\]
Indeed these conjugations form a Klein four group, and their common fixed subspace on the trace-zero matrices is zero: the diagonal matrix with eigenvalues \(i,-i\) forces its centralizer to be diagonal and the interchange by \(f_3\) then forces it scalar. This identity is in characteristic zero and introduces no denominator. For the original \(\rho_0\) of \(f'\), which is induced from \(G_K\), suppose \(\operatorname{Tr}R_{\rho_0}(g)=0\bmod p\). Then \(g\in G_K\), since an anti-diagonal matrix has adjoint trace \(-1\). Its two Gaussian eigenvalues have ratio \(x\) satisfying \(1+x+x^{-1}=0\bmod p\). In the same global character basis the ratio of \(\rho_0(u)\) is \(-1\), and \(f_3,uf_3\notin G_K\). Thus the adjoint traces of \(\rho_0\) on \(gu,gf_3,guf_3\) are respectively \(2,-1,-1\bmod p\). Replace the bad factor \(\operatorname{Tr}R_\rho(g)\) in each monomial by the negative sum of its three translates at precisely these words, before choosing the distinct approximating good Frobenius primes. This substitution holds for every \(\rho\), including non-CM ones; the determinant multipliers attached to the original monomial are retained. In realizing the new good Hecke coefficients one uses \(\operatorname{Tr}R_\rho(g t)=\operatorname{tr}\mathrm{Sym}^2\rho(gt)/\delta(gt)\) with the new common determinant. Choose the finite quotient also deep enough for \(\rho_0\). Each new \(r\) has \(a_{r^2}(f')\equiv r\operatorname{Tr}R_{\rho_0}(gt)\ne0\bmod p\); all trace polynomials and all earlier denominator precisions are unchanged. The proof of R216 therefore selects indices \(n=m_0^2\) where \(a_n(f')=\prod_{r\mid m_0}a_{r^2}(f')\) is a \(p\)-unit. This also proves the infinite-rank statements above on the span of this restricted set of indices.

Here is an unaveraged consequence. For each fixed study prime \(p\) sufficiently large, fixed depth \(e\), and both rows \(\lambda=a,c\), partition these actual individual indices by their full old Hecke matrices modulo \(p^e\) on the fixed integral space used in \(\Psi\). There are only finitely many cells. For each \(\lambda\) at least one cell has valuations of its \(U_\lambda(n)\) spanning an infinite-dimensional space over \(\mathbf F_p\). Select one such cell per row. From these cells select any prescribed finite number of indices for each row, inductively so that all the selected valuation columns, one per marked index, are jointly independent. Fresh indices can avoid any finite specified list. In its chosen cell the scalar \(a_n\) is a fixed unit modulo \(p^e\) and the reading \(Z_l(n)\) takes a common value for each fixed \(l\); the cells of the two rows may differ. Now prescribe \(J_l U_\lambda(n_j)\) arbitrarily for each selected pair and set \(J_l V_\lambda(n_j)=0\) simultaneously by the same Kummer argument. Also fix a permissible \(a_l\bmod p^e\) by the Gaussian ray, choosing in particular a unit \(a_l\), either at good generic norm-one trace or at the preceding level-raising ray. On a positive-density set of oriented auxiliary primes one gets the complete values
\[
 \frac{h(T_{n_j}D_\lambda)}{2a_{n_j}}
     =d_{\lambda,l}-\frac{a_l}{2a_{n_j}}J_l U_\lambda(n_j),
\quad
 \frac{h(T_{n_j}WD_\lambda)}2=Z_l(n_j)-J_l U_\lambda(n_j).
 \tag{3}
\]
Both formulas are for one geometric Hecke correspondence with its ordinary positive multiplicities, without a signed linear combination across indices. Thus for example for each row one can prescribe every residue of \(\mathbf Z/p^e\) exactly once as the known translation of its single, common original digit \(d_{\lambda,l}\) using distinct fixed indices in its selected cell. The second set of translates has a shared, independently defined old origin within that cell, and (3) keeps their indexing. The argument prescribes the differences through fixed Gaussian numbers; to specify the absolute origin one would still need an independent evaluation of at least one of these physical edge pairings or another relation surviving on the unshifted origin. In particular the existence of all these values is compatible with \(d_{\lambda,l}=0\) in either row.


## Root review: the retained old space and the two different conclusions

The root read the entire actual 23,754-byte package
\(\texttt{2a94262280b1a3f0100dc5bcbb243956bb759ad5}\),
including the 19,274-byte proof and the 2,997-byte checker.
The single recorded run checks the physical horizontal transport
at \(\ell=101\) on all generators of the three stated norms, and
the finite bad-ratio substitution. It is not repeated.

The two identities (1) use the transported marked branch. Its
binary norm product is \(3NQ(\alpha)/n^2\), not the special value
at an untranslated original marking. This is why the additional
\(-2\kappa J_\ell V_\lambda(n)\) term is needed. The two horizontal
subsets in the real row cancel with their actual phases; no
averaging over missing ideal generators is implicit.

The exact relation module is taken in a fixed finite-rank integral
matrix space. Its image is torsion-free and hence free, so the
kernel has the asserted finite codimension modulo \(p\).
The full fixed-level modular lattice needed for \(Z_\ell\) is
included before taking this kernel. The cohomology argument
justifies lifting those weight-two reductions; it does not
supply a uniform fixed-level bound for arbitrary forms of
varying auxiliary level.

For completeness, the Pauli identity in the last part is used
only on the actual quartic-type probe spectrum already registered
in R211, section “A completed test at a fixed probe and its prime
coefficients”, and R216, sections “An integral trace identity on
the square subgroup” and “An integral trace calculation on the
square subgroup”. The two local inertia lines there have
characters \(\eta,\eta^3\), interchanged by Frobenius.
Reduced-norm characters restrict through \(\mathbb F_3^\times\)
and were already excluded from that probe. They are allowed in
the larger finite old space used for the annihilator, but the
Pauli substitution is not asserted for them. With this exact
scope, it holds simultaneously for all relevant two-dimensional
constituents, and the common determinant multipliers are retained
when choosing the new distinct good Frobenius primes.

The Kummer prescription separates the norm-one and rational
radicands by their opposite and equal valuations at conjugate
prime pairs. Compatibility with the prescribed Gaussian ray
then uses a different argument: over the cyclotomic base the
radical group has cyclotomic conjugation action, whereas an
abelian ray extension over \(K\) has trivial such conjugation.
A multiplier different from 1 modulo \(p\) excludes a nontrivial
common \(p\)-quotient. Thus arbitrary deep ray conditions have
not been assumed independent merely from the disjointness of
their ramification supports.

In the level-raising prescription the two conjugate factors
\(1-\delta\alpha_\ell\) have valuation \(h\), while
\(v_p(\ell-1)>2h\). Therefore \(v_p(a_\ell-2\delta)=2h\)
exactly. Formula (2) detects both signs at the stated precisions.
Its conclusion supplies some genuine new constituents with
nonzero actual toric periods; it does not put those constituents
in the entire away-from-\(\ell\) congruence class of \(f'\).
The annihilator in (2) also kills the original \(d_\ell\) term.

Formula (3) is a separate assertion and retains that term with
a unit coefficient. The fixed indices lie in full old-Hecke
cells, so their \(Z_\ell(n)\) values agree within each selected
row cell. Their prescribed translation differences do not
specify either cell's absolute origin. For instance prescribing
all residues once gives a permutation of the complete residue
set whatever the common value of \(d_\ell\) is, including zero.
An independent absolute edge evaluation or a relation which
retains that origin is still needed to infer original diagonal
nonvanishing. Neither conclusion in this note establishes a
new infinite set of original usual finite primary groups.
