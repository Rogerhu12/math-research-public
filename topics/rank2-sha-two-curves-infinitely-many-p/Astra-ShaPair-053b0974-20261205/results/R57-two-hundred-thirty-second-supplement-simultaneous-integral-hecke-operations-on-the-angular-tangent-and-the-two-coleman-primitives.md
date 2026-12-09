# Simultaneous integral Hecke operations on the angular tangent and the two Coleman primitives

Use the same three levels, the unreflected tests and the actual definite old vector as in R229. For a sufficiently large prime \(p\) inert in \(K=\mathbf Q(i)\), retain exactly the \(t=t(p)\) chosen there from \(89,569,89\cdot569\). Put \(\gamma_p=(1+ip)/(1-ip)\), \(s_p=\log_p\gamma_p\) and \(\epsilon=-1\). Enlarge the fixed set of bad primes once for all the three choices. The wave and quaternionic normalizations, including \(D_{d,p}=(\Theta^-_{e_d})'(0)\in i\mathbf Z_p\), are those of R210 and R229; \(d=137,73\) still measures respectively the original usual groups of \(E_{137},E_{219}\).

The original linear forms admit one simultaneous integral calibration on every finite set of inert study primes, to any specified precisions, using only two standard good primes on the weight-one slot. The de Rham error after subtracting the calibrated signed moment has a genuine overconvergent primitive with integral Fourier coefficients at infinity. We also give a fixed sequence of Gaussian numbers which determines the singular-index coefficients of this primitive. This last comparison keeps all prime divisors of the index in the finite Hecke sums.

**1. The integral tangent and the good Hecke action.** Write \(g=G_t^{[p]}\), \(h=G_{t,p}^{\log}/s_p\), and \(W_p^\circ=\mathbf Z_p g+\mathbf Z_p h\). In these conventions the logarithms of the norm-one units of the unramified quadratic field \(K_p\) form \(ip\mathbf Z_p\). Indeed the residue roots of unity are killed and the logarithm gives an isomorphism \(1+p\mathcal O_{K_p}\to p\mathcal O_{K_p}\) equivariant for conjugation, with trace zero on the norm-one part. The power-series expansion gives \(s_p\equiv2ip\bmod p^2\). Thus \(g,h\) have integral \(\mathbf Z_p\) Fourier coefficients, including at indexes divisible by old ramified primes: one uses the actual primitive ideal character and its angular coefficient there. The coefficient at 1 is \(1,0\), respectively. Write \(Jg=0,\ Jh=g\).

For every good prime \(l\ne p\) at the fixed tame levels,
\[
       T_l=a_l I+b_{l,p}J\qquad\text{on }W_p^\circ.                 \tag{1}
\]
For an inert \(l\) both coefficients vanish. For \(l=\mathfrak l\bar{\mathfrak l}\) choose \((z)=\mathfrak l\), and put \(u=\xi_t(\mathfrak l),v=\xi_t(\bar{\mathfrak l})\). Then
\[
        a_l=u+v,\qquad
        b_{l,p}=(u-v)\log_p(z/\bar z)/s_p .
\]
This is the ordinary Hecke relation for the dual-number ideal character of R225 (10); its determinant is fixed and unramified here, and deletion at \(p\) commutes with \(T_l\). The signs \(u,v\) are each \(\pm1\). They are opposite exactly when \((t/l)=-1\). Consequently the single polynomial
\[
                  B_l=T_l(1-T_l^2/4)                                   \tag{2}
\]
is \(b_{l,p}J\) at all the selected completions, including the cases where it vanishes. In fact if \(a_l=\pm2\) then \(b_{l,p}=0\); otherwise \(a_l=0\) and \(T_l^2=0\). The equality holds before reduction.

Here is the simultaneous prescription. For a finite set of inert study primes choose \(h_p\ge1\) and any \(c_p\in\mathbf Z/p^{h_p}\). Two distinct *rational* good primes \(l_1,l_2\) split in \(K\), away from all fixed levels and the study primes, can be chosen so that
\[
       B_{l_1}+B_{l_2}\equiv c_p J \pmod {p^{h_p}}
            \quad\text{on every }W_p^\circ.                         \tag{3}
\]
Choose an orientation \(\mathfrak l_j=(z_j)\) at each of the two new primes. At the two fixed selected Gaussian primes over \(89,569\) impose unit square residues on \(z_j\), and at their conjugates impose respectively nonsquare/square for \(j=1\) and square/nonsquare for \(j=2\). The desired pair of rational symbols \(((89/l_j),(569/l_j))\) is therefore \((-,+)\) or \((+,-)\), since both fixed primes are 1 modulo 8. All three \(\xi_t(\mathfrak l_j)\) equal \(+1\). Assign every \(p\) with \(t(p)=89\) or \(50641\) to \(l_1\), and each \(p\) with \(t(p)=569\) to \(l_2\). At a study prime require
\[
         z_j\equiv(1+ip)^{m_{j,p}}\pmod {p^{h_p+1}\mathbf Z[i]},
\]
where \(2m_{j,p}\equiv c_p\bmod p^{h_p}\) for the assigned prime and \(m_{j,p}=0\) for the other. The integral Gaussian Chinese remainder theorem solves these requirements separately for \(j=1,2\). Each resulting ray class contains a positive density of prime ideals of \(K\), by the ray class field and Chebotarev; ideals of residue degree two have density zero. Because \(h(K)=1\), choose a generator in the stipulated residue class, and exclude the finitely many already used primes. Fourth-root changes of generator leave \(b_{l,p}\) unchanged. Conjugation at each inert \(p\) sends the imposed residue to \((1-ip)^{m_{j,p}}\), so \(\log_p(z_j/\bar z_j)/s_p\equiv m_{j,p}\bmod p^{h_p}\), with the loss of exactly one available power from \(s_p\). Formula (3) follows, even if both primes are active on the \(50641\) branch. This prescribes one value at each study prime for its actual selected \(t\); the three different character choices at a single prime are not free coordinates of this assertion.

In particular \(g,h\) generate the saturated \(q\)-integral lattice in their \(\mathbf Q_p\)-span: at coefficient 1, then at a good \(l\) assigned the unit \(1\) in (3), the matrix is triangular with unit diagonal after a unit rescaling. Equivalently (3), applied to a \(q\)-integral vector in their span, and its first coefficient detect both scalar coordinates integrally. The image of the ordinary good Hecke algebra over \(\mathbf Z_p\) is exactly the dual-number algebra \(\mathbf Z_p[J]\). In the product over all these inert primes, the closure of the image of the ordinary good Hecke algebra over \(\mathbf Z[1/2]\) is the entire product \(\prod_p\mathbf Z_p[J]\) for the indicated finite-coordinate topology. The scalar part is supplied by rational integer multiplication and the ordinary integer Chinese remainder theorem, and (3) supplies the nilpotent part. No uniform bound for \(l_j\) as the window grows enters the argument.

**2. Calibrated integral functionals and primitives.** Use R229's exact old slot map \(\mathcal V_d\), inclusive of the primitive twists, fixed Euler annuli and derivatives of their lower-bound factors, and its normalized proper functional \(\mathscr L_d\). The domain is now \(W_p^\circ\). Write \(f=f_{E'}^{[S']}\) and \(E=e_{E'}\) for the fixed rational good Hecke polynomial that projects on proper cohomology. On \(q\)-expansions it respects the chosen integral lattice outside finitely many \(p\)'s: its tame Hecke correspondences are fixed, its coefficients are \(p\)-integral, and its eigenvalue on \(f\) is one. The input old forms from R229 may be taken at a common \(\Gamma_0\) level: the two primitive CM nebentypus characters multiply to \(\chi_{-4}^2(\eta_X\eta_Y)|_{\mathbf A_\mathbf Q^\times}=1\), as \(e_d\) and its conjugate are trivial on the center. The angular cocycle is zero on rational scalars and hence the determinant characters are unchanged at first order. Fixed degeneracies, coefficient extraction and prime deletions preserve trivial nebentypus after raising tame level. One may equally use the \(\Gamma_1\) curve of R225 and keep this trivial diamond summand. In particular on each product a good \(T_m^{(2)}\) has coefficient at \(n\) given by \(\sum_{a\mid(m,n)}a\,a_{mn/a^2}\).

The two true target forms \(p\mathscr L_d\) have coordinates
\[
               (0,-24\epsilon D_{d,p})\quad\hbox{on }(g,h),          \tag{4}
\]
by (1) and (6) of R229. They are integral over \(\mathcal O_{K_p}\), and \((p\mathscr L_d)J=0\). Every polynomial in the good Hecke operators acts on either target functional by its ordinary scalar eigenvalue, with its entire off-diagonal coefficient killed. For the real reference of R229 one has \(\mathscr L_1(g)=12(1+1/p)w^0_\theta(1)\). Thus \(p\mathscr L_1(B_{l_1}+B_{l_2})\) is integral, and its coordinate on \(h\), modulo the respective \(p^{h_p}\), is
\[
                     12(p+1)w^0_\theta(1)c_p.                        \tag{5}
\]
The fixed nonzero rational integer \(w^0_\theta(1)\) is computed on the original R195/R199 vector. Consequently a simultaneous unit calibration is possible at every finite window after the fixed excluded primes. This uses neither integrality of \(\mathscr L_1(h)\) nor an assumption about Wieferich primes for any preassigned Gaussian generator. The second formula concerns the operator on the weight-one slot, with the twist factor \(\chi(l_j)^{-1}\) if applied on its already-twisted term. It is not a Hecke operator on the weight-two product.

There is a canonical linear map to actual weight-zero functions, normalized to vanish at the selected cusp, given by
\[
  {\cal P}_{d,p}(w)
    =\vartheta^{-1}\!\left(p E\mathcal V_d(w)-p\mathscr L_d(w) f\right),
       \qquad \vartheta=q\,d/dq .                                   \tag{6}
\]
To see **existence as a dagger function**, the class of the parenthesized differential is zero in the wide-open cohomological quotient. On \(h\), this is the entire proper-class comparison in R225 §5 and R229 (2),(3), including the vanishing of all boundary residues. On \(g\), the forward periodized classical nonangular packet on every positive shell divisible by \(p\) is zero, so \(U\mathcal V_d(g)=0\); equivalently the wide-open class is zero, since Verschiebung on this cohomological quotient is invertible. There is no contribution at the constant Fourier index. Coleman's exact sequence (R225 cites his §5, in particular Theorem 5.4) now gives a genuine overconvergent weight-zero primitive; its constant on the connected component is fixed by the displayed normalization. Applying \(E\) commutes with passage to the class. This proof is distinct from coefficientwise boundedness.

For **integrality at the selected cusp**, put \(r=v_p(n)\). For \(h\) restore its factor \(s_p\) first. On even \(r\ge2\), the whole sum-log for the forward seed has coefficient \(c_p^{\,0} D_{d,p}a_n(f)+O(p^r)\), with \(c_p^{\,0}=-48\epsilon s_p/p\); this is the individual-shell formula R225 (4),(5), including the full away index. On odd \(r\) the forward main term vanishes exactly by the odd trace. For the reverse seed the unshifted periodization is identically zero at every vertex, hence its sum-log coefficient is \(O(p^r)\) in *both* parities by the image-line comparison. Taking the half sum as in R229 gives the error \(O(p^r)\) for the single \(Y\)-logarithm. The good polynomial \(E\) preserves this bound term by term: every index \(nm/a^2\) in its tame action still has the same \(p\)-valuation \(r\). Multiplying by the unit \(p/s_p\), then dividing by \(n\), gives an integral coefficient in (6). At \(r=0\), \(n\) is a unit and all displayed coefficients are integral outside fixed excluded primes by the integral angular normalization and (4). At \(g\) the coefficient at \(p\mid n\) is exactly zero and all remaining coefficients are integral. Therefore
\[
                 {\cal P}_{d,p}(W_p^\circ)\subset \mathcal O_{K_p}[[q]]
                 \quad\text{at the chosen cusp}.                    \tag{7}
\]
The assertions about the dagger function and about its coefficients at this cusp concern distinct integral structures. Formula (6) makes the dependency on good input operations explicit:
\[
       {\cal P}_{d,p}(T_l w)
          =a_l{\cal P}_{d,p}(w)+b_{l,p}{\cal P}_{d,p}(Jw).
\]
In particular when the original signed derivative vanishes the *uncorrected* polarized primitive in (6) is itself a dagger function integral at this cusp on the whole lattice. Conversely if \(D_{d,p}\ne0\), the \(p^{2k}\)-th coefficient of the uncorrected formal primitive on \(h\) has valuation \(v_p(D_{d,p})-k\) for \(k>v_p(D_{d,p})\), outside the fixed small primes. Indeed \(a_{p^{2k}}(f)=(-p)^k\) and (7) separates an integral error. This tests nonzero signed derivatives of arbitrary finite valuation.

**3. Fixed Gaussian values in the corrected primitive.** The finite quaternionic seed in R229 can, before its Fourier decomposition, be chosen with values in \(K\). To check descent, take the finite family of basic compact-support indicators used in the spanning construction, project them to the two old torus types (whose values belong to \(\mu_4\)), then apply the good rational Hecke projector at the common level. Their periodized entries on the finite definite double-coset space belong to \(K\), with rational local volumes. The required vector \(6w^0_{e_d}\) has entries in \(K\). Solvability on extending scalars gives solvability over \(K\) by row reduction. The companion identity \(P\Phi^\vee=0\) only uses the isotypic projection and the target toric vanishing, and is preserved by this choice. Thus a single integer \(C>0\) clears the denominators of all \(\operatorname{Im}\Phi\) for these finitely many fixed seeds. No restriction on the larger fields of characters in their subsequent finite Fourier expansions is involved.

Before either study-prime deletion, on the complete R225 positive-norm cells \(N\delta=A n,\ \delta=X+Yj\), define
\[
 V_{d,t}(n)=\prod_{A,\delta:\,N\delta=A n,\,XY\ne0}
           (Y/\bar Y)^{C\,\operatorname{Im}\Phi_{d,t}(\delta_{S'}^{-1})}
               \ \in K^\times,\qquad V_{d,t}(n)\overline{V_{d,t}(n)}=1. \tag{8}
\]
Use exactly the same rational norm scalings, signed integral lifts and old exclusions as in the shell coefficients; put \(V(n)=1\) at deleted indices and nonpositive or nonintegral arguments. The tests vanish on the two axes. On \(Y=0\) use the stabilizer \(u\delta u^{-1}\) in the old compact torus: its character is \(e_d/e'_{d,t}=\psi_t\). On \(X=0\) use \(u\delta v\) with \(u=1/\bar v\): its character is \(e_de'_{d,t}=\kappa\psi_t\). Both characters are nontrivial already on units at a split prime of \(t\), and the same is true of the conjugate coefficient row. In particular deleting the axes does not perturb the unweighted comparison.

Write the fixed good polynomial \(E\) on the trivial-nebentypus component as \(\sum_j (m_j'/C')T_{m_j}\), with \(m_j'\in\mathbf Z,\ C'>0\), all \(m_j\) good and fixed. Such an expression follows by the usual Hecke multiplicative relations, including \(T_{l^{k+1}}=T_l T_{l^k}-l T_{l^{k-1}}\) in weight two. Form one fixed sequence for each of the six pairs
\[
 Z_{d,t}(n)=\prod_j\ \prod_{a\mid(n,m_j)}
               V_{d,t}(nm_j/a^2)^{a m_j'}\in K^\times .             \tag{9}
\]
Letters \(m_j'\) here are the signed numerators and need not equal the indices \(m_j\). Every entry has norm one, hence is a \(p\)-unit at every inert rational prime. With fixed constants its split prime support is contained among primes of size at most \(O(n)\), together with the fixed old set: on clearing the fixed lattice denominators, \(N Y\le C_1 n\) at each contributing index. The support is allowed to vary with \(n\).

For every good inert \(p\) in the selected \(t\)-branch and \(p\mid n\), (6) has the exact coefficient identity
\[
 n[q^n]\mathcal P_{d,p}(h)=
       \frac{p}{i CC' s_p}\log_p
          \frac{Z_{d,t}(n)}{Z_{d,t}(n/p^2)}
       +24\epsilon D_{d,p}\,a_n(f).                                \tag{10}
\]
In fact if \(p\mid N\delta\), either both slots are units or both are divisible by \(p\), since \(K_p\) is unramified quadratic and \(p\ne3\). In the second case division of the whole quaternion by the rational central \(p\) is a bijection onto the complete \(n/p^2\) shell. It leaves the projective old argument and \(Y/\bar Y\) unchanged. At every good index in \(T_{m_j}\) one has \(p\nmid m_j\) and the same gcd list \(a\mid(n,m_j)\) occurs after multiplication or division by \(p^2\), whenever the latter index is integral. Formula (8) followed by (9) is consequently the exact prime filtration for the actual \(Y\)-logarithm. Equations (4) and (6) supply the sign and the last term of (10). For any *fixed* \(n\) the numerator before deletion is also exactly \(Z_{d,t}(n)\) at all sufficiently large \(p\) selecting \(t\), since \(C_1 n<p^2\) prevents divisibility by \(p\) in the finitely many nonzero integral slots after fixed denominator clearing. For general \(p\nmid n\) such a simplification has not been made.

For example, (7) and (10) imply the simultaneous necessary congruences, for \(p\mid n\) and \(r=v_p(n)\),
\[
 D_{d,p}=0\quad\Longrightarrow\quad
 \left(\frac{Z_{d,t}(n)}{Z_{d,t}(n/p^2)}\right)^{p+1}
                          \equiv1\pmod {p^r}.                        \tag{11}
\]
Here the power kills the residue norm-one torus, with no loss of principal-unit precision. Conversely (11) for \(n=p^{2k}\), all \(k\), forces \(D_{d,p}=0\) by (10) and \(v_p(a_{p^{2k}}(f))=k\). This is a fixed single-coordinate number sequence and the corrected proper primitive, in distinction to R210's original sextic product and R212–213's transported rational \(Q\)-value. The integral statement for both original tests is (4), not merely the reference in (5).

The new comparison takes place on the fixed proper curve of R225/R229 and gives actual logarithms of the fixed Gaussian arguments of (9) at singular indices. Infinitely many arguments are allowed. It does not identify the whole family with the periods of a fixed finite-dimensional algebraic connection, nor does independence of a calibrated integral axis show a nonzero value for either signed coefficient in (4). In particular the simultaneous prescription (3) concerns the nilpotent operator on the input. This operator annihilates both target functionals before any reduction, while measuring the rank-zero calibration by the specified residue (5).


## Root review: the integral input and the actual primitive

The root read the complete 17,562-byte actual blob
59ec43a0c3ba408ae1077dd3b11c9ade41ee9740, including all three
sections and all the divisor terms in (9). The earlier
R225/R229 geometric comparison is used on its actual fixed
overconvergent space.

The two-prime prescription is a Chinese remainder construction
on Gaussian generators, followed by prime ideals in a specified
ray class. It does not assume disjointness of ray class fields.
At each selected completion the coefficient of the active
nilpotent is exactly twice the prescribed normalized logarithm.
The extra power in the modulus is necessary because \(s_p\)
has valuation one. The assertion chooses one \(t(p)\) at
each prime; it does not prescribe three independent values
at a single prime. The saturated lattice conclusion follows
from the coefficient at 1 and one active coefficient with
unit nilpotent entry.

The good Hecke algebra can therefore control the input
nilpotent at every finite collection of study primes.
Both original target forms annihilate that nilpotent
identically. Thus neither the closure statement nor the
unit reference calibration is a hidden nonvanishing
assertion for the targets. The factor \(p\) in (4) cancels
the \(p^{-1}\) in the original first-moment normalization;
it is not removed by a change of lattice.

The primitive in (6) is first proved to exist in the
dagger category by the actual cohomology comparison.
For the classical input its \(U_p\)-image is zero, while
\(U_p\) is invertible on the cohomological quotient. For
the logarithmic input the fixed good projector removes
the other proper constituents and the complete shell
estimate removes the boundary. Subtracting the displayed
multiple of the holomorphic class gives zero in that
quotient. Only afterward is the integral Fourier estimate
proved. Formal division of a series by its index would
not establish dagger existence.

For indices with \(v_p(n)=r\), every term of the tame
weight-two Hecke operation still has that same \(r\).
The single-log remainder is \(O(p^r)\); normalization
by \(p/s_p\) preserves its valuation, and division by
\(n\) gives an integral coefficient. The uncorrected
coefficient at \(p^{2k}\) has valuation
\(v_p(D_{d,p})-k\) once \(k>v_p(D_{d,p})\).
This includes original derivatives of positive finite
valuation.

Finally, (8)--(10) use the fixed seed over \(\mathbf Q(i)\)
before its Fourier character expansion. They retain the
finite old norm scalings and every gcd term of the fixed
Hecke polynomial. At an inert prime dividing the norm,
the two Gaussian slots are either both units or both
divisible by \(p\). The latter terms are exactly the
central copy of the \(n/p^2\) shell. This proves the
displayed quotient of the same fixed Gaussian sequence
at every singular index. It does not assert the same
deletion formula for arbitrary nonsingular indices.
The all-depth congruence criterion is consequently an
actual restatement of the original signed coefficient,
and not a weaker test on a different Selmer group.
The required infinitude of nonzero original coefficients
is still open.
