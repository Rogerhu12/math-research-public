# The full probe \(U_l\)-image, the two horizontal axes and the original fixed-level trace

Keep \(p>3,\ l=5\bmod12,\ p\mid l-1,\ (pl,S)=1\), the original two rows \(\lambda=a,c\), and the full complex old table \(L=L_\lambda\) before taking its imaginary part in R199. Fix the Gaussian place at \(l\) and a nonzero \(J:\mathbf F_l^\times\to\mathbf F_p\). Write \(h(x)=J(x)\) for \(x\ne0\), \(h(0)=0\). The assignment at zero below is part of a *finite test*, not a logarithm of a nonunit. All coefficient sums over integral \(B\)-elements of norm \(n\) have the factor \(1/12\), reduced modulo \(p\), and vanish if \(n=0\) or \((n,S)>1\). Let \(f=f'^{[S]}\) denote the old-depleted form of R205. Write \(U=U_l\) for coefficient extraction at \(nl\). All complex old coefficient identities may be taken in \(\mathbf Z[i]/p\) with its conjugation, including when it is a split ring.

In the R199 finite split matrix \(M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)=\left(\begin{smallmatrix}X&-3Y\\\bar Y&\bar X\end{smallmatrix}\right)\) put
\[
  q_1=a^2+b^2/3,\qquad q_2=d^2+3c^2,\qquad
  A_+(n)=\tfrac1{12}\sum L(\gamma)h(q_1),\quad A_-(n)=\tfrac1{12}\sum L(\gamma)h(q_2).
\]
Thus \(q_1=Q(\gamma),q_2=\overline{Q(\gamma)}\) exactly in the fixed residue coordinates. Both binary forms are anisotropic. The order-preserving conjugation by \(j\) of R199 interchanges the rows' norms and sends \(L\) to its complex conjugate. Hence \(A_+=R+iI,\ A_-=R-iI\). Set
\[
 C(n)=\tfrac1{12}\sum_{\gamma,\ q_1q_2\ne0}\operatorname{Im}L(\gamma)
                       J(q_1/q_2),\qquad d_l=J_l(E_\lambda(l)).
\]
At \(l\nmid n\), \(C(n)=2I(n)\), and in particular \(I(q)=J_l(E_\lambda(q))\) at all good split \(q\ne l\). On the diagonal \(d_l=J_l(B_{\lambda,\mathfrak l})\). The test and its output are distinguished by these subscripts.

Choose the primary \(\pi\) at the measuring Gaussian place. The exact left Gaussian old scalar for \(\pi\) is \(c_\pi=(\theta\lambda)((\pi)_S)\) as in R209. Now \(c_\pi^2=\chi_{-3}(l)=-1\), so write \(c_\pi=i\kappa\), \(\kappa=\pm1\), and \(c_{\bar\pi}=c_\pi^{-1}=-i\kappa\). Then the following identities of Fourier coefficients hold at all indices and all powers of \(l\):
\[
 U C=2d_l f,\qquad U I+\kappa R=d_l f,\qquad
 {\rm Tr}R=\kappa d_l f,\qquad {\rm Tr}I=I+\kappa U R=:Z_l.           \tag{1}
\]
Here \(R,I\) are genuine weight-two forms modulo \(p\) of moving level \(\Gamma_0(l)\) at this place, with a fixed sufficiently small old level. The trace is the unnormalized trace from this Iwahori to the maximal compact. The last form \(Z_l\) has the same fixed old level. No condition has been imposed that its old projection is proportional to \(f\). Equivalently
\[
 (U^2-1)I=d_l\,Uf-Z_l,\qquad (U^2-1)R=\kappa UZ_l-\kappa d_l f.     \tag{2}
\]
In particular the remaining pieces after the full fixed-level terms are carried along have \(U^2=1\), which differs from the \(U\)-zero sequence \(C\) in the case \(d_l=0\).

## The entire tree and both omitted rows

If \(n=l^r m,\ (m,lS)=1,\ r>0\), the condition \(q_1q_2\ne0\) on \(\gamma\) means both matrix rows are primitive. Its local right ideal is cyclic of index \(l^r\), with unit first image-line slope \(u\bmod l\). On that line \(3q_1/q_2=u^2\bmod l\) by the two rank-one equations of R199. Thus its complete probe weight here only depends on the first edge of the length \(r\) path and is \(2J(u)-J(3)\). Factor the norm-\(l^r\) ideal to the left first. The complete remaining norm-\(m\) sum gives \(a_m(f')L(\beta)\) at its generator \(\beta\) by the unramified good Hecke operator on the old definite vector, including all imprimitive norm-\(m\) ideals. Global units change none of the image ratios. For a first edge from the root \(o\) to \(x\) and \(s=r-1\) subsequent steps, the unweighted terminal sum is
\[
          a_{l^s}(f')L(x)-a_{l^{s-1}}(f')L(o),
          \qquad a_{l^{-1}}:=0 .                                     \tag{3}
\]
In fact \(s=0\) is immediate, and \(s=1\) removes the single return edge from \(T_l\). At higher steps each point in the preceding shell has exactly \(l\) allowed successors; the recursion is \(u_s=a_l u_{s-1}-l u_{s-2}\) for \(s\ge2\). The graph statement is made on the original tree, so passage to any finite quotient retains multiplicities. Applied to the compact torus-weighted evaluations it uses the same root and initial vertex in each torus translate. The total root value is \(L(1)=0\). Moreover the two horizontal initial weights also have \(L(\pi)=L(\bar\pi)=0\). The open initial weight sum is zero since the full Hecke degree-one sum is \(a_lL(1)\). Its imaginary \(J(u)\) sum is \(d_l\) by the actual R199 definition. Consequently (3) gives \(C(l^r m)=2d_l a_{l^{r-1}}a_m\), proving the first identity in (1) including the first edge.

We have extended the rowwise functions by zero separately, so at a horizontal matrix \(h(q_1)-h(q_2)\) can be nonzero even though \(C\)'s test is zero. First row zero is exactly \(\gamma=\pi\beta\) integral, and second row zero is \(\gamma=\bar\pi\beta\). This is an equivalence of local integral divisibility at \(l\), while away from \(l\) the Gaussian factor is a quaternion unit. At their intersection both original tests are zero. At \(\pi\beta\) the lower numerator is multiplied by the nonzero square \(\bar\pi^2\bmod\mathfrak l\), and at \(\bar\pi\beta\) the upper numerator is multiplied by that same square. The added term \(2J(\bar\pi)\mathbf1_{q_i(\beta)\ne0}\) has identically vanishing global sum against \(L\), on both rows. Indeed the bare sum on each index is \(a_m(f')L(1)=0\) at good indices, zero otherwise. The condition that a single row vanish is the left Gaussian factorization just used, hence is a constant old scalar times the bare sum at the lowered index. This argument also applies when \(\beta\) itself has a zero row, and treats the zero-th Fourier coefficient via the original old support. Therefore
\[
  C(ln)=2I(ln)-\operatorname{Im}\!\left(c_{\bar\pi} A_+(n)-c_\pi A_-(n)\right)
        =2I(ln)+2\kappa R(n).                                        \tag{4}
\]
This proves the second equality of (1) without omitting any higher \(l\)-power branch.

## Local Fourier and fixed-level trace

We use the split determinant Weil representation, additive character of conductor \(\mathbf Z_l\) and the self-dual measure \({\rm vol}({\rm M}_2(\mathbf Z_l))=1\), as in R205 (7)–(9). It is enough to evaluate the finite Fourier sums over algebraic cyclotomic integers and then reduce above \(p\); all powers of \(l\) are units. Write \(\phi_+=\mathbf1_M h(q_1)\) for the upper-row test, and analogously \(\phi_-\). Its Fourier transform is supported on the lattice \(Y\) with first row integral and \(l\) times its second row integral. Free integration on the second row of the source forces the first of these, and lower-level invariance in the first row forces the second. In the two-dimensional finite transform the input \(x=a+(b/3)s\in\mathbf F_{l^2}\) has norm \(q_1\), and the phase \(aD-bC\) for the dual row \((C,D)=lY_2\bmod l\) is \({\rm Tr}(x(D+Cs)/2)\). Put \(G=\sum_{x\ne0}J(Nx)e_l({\rm Tr}x)\), read modulo the chosen place over \(p\). Substitution \(x\mapsto x(D+Cs)/2\) in the sum and \(\sum_{x\ne0}e_l({\rm Tr}x)=-1\) give
\[
 \widehat\phi_+(Y)=l^{-2}
     \left(h(q_2(lY_2))+(G-J(4))\,\mathbf1_{lY_2\not\equiv0\bmod l}\right). \tag{5}
\]
At the dual zero row the transform is zero because \(N:\mathbf F_{l^2}^\times\to\mathbf F_l^\times\) has fibers of size \(l+1\) and \(\sum J(x)=0\bmod p\). This is essential at the entire integral sublattice. The corresponding formula for \(\phi_-\) interchanges the binary forms. A change of sign of the additive character or the dual coordinate does not affect the nonconstant term; the theta contribution of the constant in parentheses will vanish exactly.

Upper unipotents fix the integral test, and lower unipotents in \(l\mathbf Z_l\) fix it since \(l\det Y\) is integral on the dual support. A diagonal unit in the Weil action adds \(2J(u)\mathbf1_{q_i\ne0}\). The latter theta with the actual old \(L\) is identically zero by the preceding bare and Gaussian-factor argument. Thus the *global* rowwise theta is invariant at the Iwahori after reduction; no claim of local scalar invariance is needed before the all-index zero is used. The old Schwartz factors have fixed congruence level, and the rank-four positive-definite theta construction and transformation law give weight two. The unnormalized trace over representatives \(1,n(r)w\) (\(r\bmod l\)) adds to the test \(l\mathbf1_{\det Y\in\mathbf Z_l}\widehat\phi_+\), by additive orthogonality and the split Weyl index one. Clear the dual upper-row lattice by \(\gamma=\bar\pi Y\) on the left. Its first row multiplier is a unit, the second multiplier has valuation one, \(N\gamma=l NY\), and the global old weight becomes \(L(Y)=c_{\bar\pi}^{-1}L(\gamma)=c_\pi L(\gamma)\). The change in \(h(q_2)\) is an additive constant on its nonzero row times the earlier bare-minus-axis theta, zero. That same zero kills the \(G-J(4)\) term of (5) after clearing the lattice. The determinant condition gives the true \(U\) on the Fourier index as in R205. The scalar is \(l\cdot l^{-2}=l^{-1}=1\bmod p\), giving
\[
              {\rm Tr} A_+= A_+ +c_\pi U A_- ,\qquad
              {\rm Tr} A_-= A_- +c_{\bar\pi} U A_+.                   \tag{6}
\]
In the second formula clear instead by \(\pi\) on the left. The real and imaginary parts of (6), followed by (4), give (1)–(2). In particular the old trace of the *real* row reads the original angular derivative, while its imaginary partner \(Z_l\) is a second fixed-level form. At each original input \(l\), their finite parameters are distinct.

At the first coefficient one can describe the latter fixed-level value explicitly:
\[
   a_1(Z_l)=\kappa R(l)=\frac{\kappa}{12}
       \sum_{\substack{N\gamma=l\\\text{image open}}}
                {\rm Re}L(\gamma)\,J(z_\gamma),\qquad
        z_\gamma=2\,{\rm Im}(X\bar Y)\in\mathbf Z.                       \tag{7}
\]
Indeed \(I(1)=0\). At the two horizontal ideals all old generator evaluations vanish, and on every other row at norm \(l\) both \(Q,\bar Q\) are units, so \(z_\gamma\ne0\bmod l\). The conjugation by \(j\) pairs their real weights and interchanges \(Q,\bar Q\). Thus \(2R(l)\) is their real-weighted sum of \(J(Q\bar Q)=J(-3)+2J(z_\gamma)\), since \(Q\bar Q=l^2-3z_\gamma^2\). The constant has zero total weight. Formula (7) does not identify this even moment with the first image-line moment with the odd weight \(\operatorname{Im}L\). In fact there is an all-index form of the even correction. Put
\[
       H_l(ln)=\tfrac1{12}\!\sum_{\substack{N\gamma=ln\\q_1q_2\ne0}}
                                 {\rm Re}L(\gamma)J(z_\gamma).
\]
At these open rank-one rows \(Q\bar Q\equiv-3z_\gamma^2\bmod l\). The sum of their \({\rm Re}L\) is zero: delete the two horizontal sets from the bare sum and restore the simultaneous lower \(l^2\)-divisibility set, whose weight is again a constant Gaussian scalar times a bare sum. Pairing by \(j\) shows that their contribution to \(R(ln)\) is \(H_l(ln)\). On the first horizontal set \(h(q_1)=0\); on the second the real part is \({\rm Re}(c_{\bar\pi}A_+(n))=\kappa I(n)\). At the overlap the contributions vanish, and the scaling constants multiply the already zero bare-minus-axis sum. This gives
\[
              UR(n)=H_l(ln)+\kappa I(n),\qquad
              Z_l(n)=2I(n)+\kappa H_l(ln).
\]
Thus the even correction and the probe are read in one exact fixed-level combination at *all* Fourier indices, including its \(l\)-power tail.

## The local tangent and the level-two kernel

For an additional concrete description on good invertible matrices let \(G_l={\rm PGL}_2(\mathbf F_l)\), and take the nonsplit point \(s\) with \(s^2=-3\). Its stabilizer is \(T_{\rm ns}\) of order \(l+1\). On \(z\in \mathbf P^1(\mathbf F_{l^2})\setminus\mathbf P^1(\mathbf F_l)\) put \(D_z=(z-\bar z)/(s-\bar s)\in\mathbf F_l^\times\). The finite functions
\[
 r_a(z)=J(N(z-a)/D_z)\quad(a\in\mathbf F_l),\qquad r_\infty(z)=J(1/D_z)
\]
are precisely the normalized first-row projective functions: if \(z=gs\), then \(D_{gs}=\det(g)/N(c s+d)\) for the bottom row of \(g\). In particular their differences recover the probe \(J(N(gs))\); the difference between this and \(J(q_1/q_2)\) in the R199 matrix convention is a fixed constant \(J(3)\), killed by the bare sum. The action of \(G_l\) permutes the \(r_a\) modulo constants, the added change being \(J\) of a nonzero scalar in the projective linear representative. The sum of all \(r_a\) is constant: \(\prod_{a\in\mathbf F_l} N(z-a)=-(z-\bar z)^2\) and \(D_z^{l+1}=D_z^2\), so this constant is \(J(12)\). The left stabilizer of one endpoint contains all split dilations and gives nonzero changes of constant. Moreover \(r_0-r_\infty=J(Nz)\) is nonconstant, since every norm fiber of size \(l+1\) contains points outside \(\mathbf F_l\).

The span \(V_l\) of the \(r_a\) and constants is therefore an actual nonsplit extension
\[
         0\longrightarrow\mathbf F_p\longrightarrow V_l
           \longrightarrow{\rm St}_{\mathbf F_p}\longrightarrow0.        \tag{8}
\]
For details, the split projective permutation representation is \(\mathbf1\oplus{\rm St}\) over \(\overline{\mathbf F}_p\) since \(l+1=2\bmod p\) is a unit. Its augmentation summand is irreducible here: the additive translations have one one-dimensional invariant line on the summand, and all \(l-1\) nontrivial characters, each once. Diagonal units permute the latter transitively. A proper nonzero subrepresentation would yield a one-dimensional sub or quotient; the only possible projective characters are trivial or quadratic determinant, both absent from the summand by Frobenius reciprocity and self-duality. The constant-sum relation and the nonconstant difference therefore give the displayed quotient. The whole \(V_l\) lies in functions on \(G_l/T_{\rm ns}\), which has no copy of this Steinberg representation as a submodule: the nonsplit torus is simply transitive on the rational projective line, so \({\rm St}^{T_{\rm ns}}=0\), and use Frobenius reciprocity. Thus (8) does not split. It describes a genuine local extension before taking the full old theta. It does not show the \(l\)-new modular contribution vanishes.

A nonzero coefficient of \(I\) at a prime away from \(l\), as obtained in R211, can coexist with \({\rm Tr}R=0\) and nonzero \(Z_l\) or with a contribution on \(U^2=1\) after removing the old terms. Establishing a nonzero old trace in (1) for infinitely many study primes, or the equivalent complete diagonal supply, remains necessary.


## The full finite group-ring Fricke identity underlying the two traces

The local comparison extends to every odd \(m=p^e\mid l-1\). Use coefficients in the integral cyclic algebra \(R=\mathbf Z[i,\zeta_l,1/(12l)][C_m]\), writing \(X\) for its generator and \(\mathcal N=\sum_{j\in C_m}X^j\). Write \(J:\mathbf F_l^\times\to C_m\) for the given quotient. For \(\epsilon=+,-\) let \(\mathcal A_\epsilon(X)\) be the theta series with the original full complex old weight and test \(\mathbf1_{\mathrm M_2(\mathbf Z_l)}\mathbf1_{q_\epsilon\ne0} X^{J(q_\epsilon)}\). Every coefficient has augmentation zero by the identical bare-minus-Gaussian-axis calculation above. The first derivative after \(X=1+x\), reduced modulo \(m\), is exactly \(A_\epsilon\) on all indices. Unit diagonals of the local Weil action multiply the full test by \(X^{2J(t)}\) or its inverse with the opposite diagonal convention. Upper unipotents and lower unipotents of depth \(l\) fix the test, so it is the weight-two level-\(\Gamma_1(l)\) family at this place with that diamond action. The same statements for the first derivative hold modulo \(m\), using the vanishing of the augmented series. No infinite tame branch or newform interpolation is used.

Use \(e_l(x)=\exp(2\pi i x/l)\) and put
\[
 g(X)=\sum_{v\in\mathbf F_l^\times}X^{J(v)}e_l(v),\quad
 G(X)=\sum_{x\in\mathbf F_{l^2}^\times}X^{J(Nx)}e_l(\operatorname{Tr}x),
 \qquad C_l(X)=l^{-1}X^{J(4/\bar\pi^2)}G(X).
\]
Here the nonzero residue \(\bar\pi\) is taken at the fixed Gaussian place above \(l\). In the normalized weight-two Fricke operator \(W_l\) with determinant \(l\), i.e. the local Weyl transform followed in the theta series by \(\tau\mapsto l\tau\) and the factor \(l\), one has the exact identities
\[
   W_l\mathcal A_+(X)=c_\pi C_l(X)\mathcal A_-(X^{-1}),\qquad
   W_l\mathcal A_-(X)=c_{\bar\pi} C_l(X)\mathcal A_+(X^{-1}).         \tag{9}
\]
For precision about the old normalization, choose \(w_0\in{\rm SL}_2(\mathbf Z)\) congruent to the Weyl element at sufficiently deep \(l\)-power level and to the identity at the fixed old principal level of the two Schwartz tests. Such a matrix exists by the product congruence theorem for \({\rm SL}_2(\mathbf Z)\); away from these places it is integral and acts on the self-dual spherical test. Use the concrete representative \(w_0\operatorname{diag}(l,1)\) for \(W_l\). Its second factor is the weight-two operator \(f(\tau)\mapsto l f(l\tau)\). The first acts by the indicated Weyl transform only at \(l\), as follows from the theta transformation law. Thus the actual representative at old level is congruent to \(\operatorname{diag}(l,1)\), and one need not assume \(l=1\) modulo an old modulus. It normalizes the old principal level there. Other conventions differing by an old diagonal must carry along that action. The computation below determines the result on this pair of original theta series.

Indeed at a nonzero dual lower row in (5), the finite Fourier transform becomes
\[
       l^{-2}X^{-J(q_2(lY_2))+J(4)}G(X),
\]
and at its zero row it equals \(l^{-2}(l^2-1)\mathcal N/m\). Applying the l-dilation of the Fourier index and changing global variables \(\gamma=\bar\pi Y\), the nonzero dual row satisfies \(lY_2=\bar\pi\gamma_2\) in the Gaussian identification and \(l NY=N\gamma\). Hence the factor of \(X\) becomes \(X^{J(4/\bar\pi^2)}X^{-J(q_2(\gamma))}\). The old weight contributes \(c_\pi\) exactly as in (6); the unit measure factor is \(l\cdot l^{-2}=l^{-1}\). The zero row contributes the bare theta of the remaining Gaussian-divisible lattice, which is zero on all indices. For the other Fricke identity exchange the two rows and clear by \(\pi\), with the same scaling unit \(\bar\pi\) at the residue place. This yields (9). A choice of either sign of the standard additive character makes the same Gauss factor here because \(J(-1)=0\).

All cyclotomic phases and the augmentation correction can be verified in \(R\). For \(t\in\mathbf F_l,\ n\in\mathbf F_l^\times\), the number of \(x\in\mathbf F_{l^2}^\times\) with trace \(t\) and norm \(n\) is \(1-\chi(t^2-4n)\), where \(\chi\) is the quadratic character with \(\chi(0)=0\). The analogous ordered-pair count in \((\mathbf F_l^\times)^2\) with sum \(t\) and product \(n\) is \(1+\chi(t^2-4n)\). Since \(\sum_te_l(t)=0\), their weighted sums give \(G(X)=-g(X)^2\), including the trivial evaluation. The substitution \(v=wu\) in the double Gauss sum gives
\[
 g(X)g(X^{-1})=l+(1-l)\mathcal N/m,\qquad
 C_l(X)C_l(X^{-1})=1+(l^{-2}-1)\mathcal N/m.
\]
Both quotients are integral in the stated coefficient ring since \(m\mid l-1\). The latter acts identically on the entire series with zero augmentation. This pays \(W_l^2\) without dividing by a nonunit to remove its norm line. The partial Fricke plus its \(U_l\)-translate computes the genuine unnormalized Iwahori trace at first order. Since \(C_l(1)=-1/l\) and \(l=1\bmod m\), the inverse variable in (9) gives \(W_lA_+=c_\pi A_-\), \(W_lA_-=c_{\bar\pi}A_+\) modulo \(m\). Thus \(W_lR=\kappa I,\ W_lI=\kappa R\); \(R\pm\kappa I\) are the two full Fricke eigendirections. At higher order the derivative of \(C_l(X)\) has to be retained.

There is also an exact characteristic-zero description of which local types are needed as lifts of the away-\(l\) finite probe. On invertible matrices use the difference of the two functions \([J(q_i/\det)]\), where \([\,]\) is one fixed lift by integers of a residue in \(C_m\). Its reduction gives \(J(q_1/q_2)\). Subtract the common constant (the average of the one-variable table) from each individual function before expanding their *difference* in characteristic zero; no average is taken in the integral angular formula. After multiplicative Fourier expansion, only the \(m-1\) nontrivial characters \(\nu\) can occur. The function \(\nu(J(q_1(g)/\det g))\) is fixed on the right by the full nonsplit torus for \(s^2=-3\): this torus scales the norm of each row by precisely its determinant. Left lower triangular multiplication takes its first row to its old first row times the upper diagonal entry, and hence acts by the two diagonal characters \(\nu,\nu^{-1}\); similarly the second row uses the opposite Borel. In the table on inverse matrices used for the actual definite space, this gives a right compact type contained in the finite principal series \(\operatorname{Ind}_{B(\mathbf F_l)}^{\operatorname{GL}_2(\mathbf F_l)}(\nu,\nu^{-1})\). It has trivial central character and is irreducible since \(m\) is odd and \(\nu\ne1\). The old rational function remains the given one in this lift. Thus the local semisimple Weil inertia characters in this characteristic-zero realization are the indicated mutually inverse nontrivial tame characters. Their reductions are both trivial at \(p\); an extension with nontrivial unipotent inertia after reduction has not been excluded. In particular this refinement and the split Fricke eigendirections do not force the spherical trace of the real row to be nonzero.


## Specializing the actual Hecke translates of the two-point divisor

Use the fixed three-discriminant Hecke functions \(H_n\) of R219, and its fixed degree-zero divisor \(D_\lambda\) on the finite union of rational curves. Thus \(D_\lambda\) is the full \(\operatorname{Im}(\theta\lambda)\)-weighted difference of the two rational points \(e_2,e_1\) on the old Gaussian torus labels. The function \(r(z)=z_1^2+3z_2^2\) and the integral adjugate convention there give the *ideal*-normalized equality \(H_n(D_\lambda)=U_\lambda(n)\); there is no additional square on this evaluation. In particular \(J_lU_\lambda(l)=2d_l\). For every \(n\) prime to \(lS\), the following are evaluations of the same moving rational function on actual fixed divisors:
\[
 \begin{split}
  J_l H_l(T_nD_\lambda)&=2a_n(f')d_l-a_l(f')J_lU_\lambda(n),\\
  J_l H_l((T_n-a_n(f'))D_\lambda)&=-a_l(f')J_lU_\lambda(n).
                                                                        \tag{10}
 \end{split}
\]
Every quantity inside \(J_l\) is a unit at the chosen Gaussian place. One evaluates and multiplies the characteristic-zero functions first; there is no termwise substitution at a zero of the reduction.

For a direct check, on the open first edges at \(l\) the product \(U_\lambda(ln)\) reduces to \(U_\lambda(l)^{a_n(f')}\), by the same full norm-\(n\) Hecke sum on the old vector as in (3). The powers of \(3\) from \(u^2/3\) have zero total exponent. On a horizontal branch \(\gamma=\pi\beta\), \(Q/\bar Q\) acquires the constant \(\pi^2/\bar\pi^2\), and the old exponent is \(\operatorname{Im}(c_\pi L(\beta))=\kappa\operatorname{Re}L(\beta)\). The total real weight on the full norm-\(n\) fiber is zero, so this entire constant, including its nonzero \(l\)-adic valuation, has no net effect. On the other horizontal the same remaining \(Q(\beta)/\bar Q(\beta)\) has exponent \(-\kappa\operatorname{Re}L(\beta)\). Thus the two complete horizontal products cancel, not just their valuations. All lower-norm factors are \(l\)-units since \(l\nmid n\) and the two binary forms are anisotropic. This proves \(U_\lambda(ln)\bmod\mathfrak l=U_\lambda(l)^{a_n(f')}\). See also R212 at depth one. R219's coprime Hecke identity and transport of the test divisor give
\[
      U_\lambda(ln)=H_l(T_nD_\lambda)\,U_\lambda(n)^{a_l(f')}.
\]
The first line of (10) follows, and subtracting \(a_n\) copies of \(D_\lambda\) proves the second.

These centered Hecke divisors yield simultaneous freely prescribed values at *the same varying probe*. Fix any sufficiently large \(p\), either splitting type, and \(h\). By R216 choose squarefree \(m_1,\ldots,m_h\) such that \(U_\lambda(m_i^2)\) are independent modulo \(p\)-th powers, with each exhibiting a nonzero valuation modulo \(p\) outside all earlier supports and \(Sp\). Later indices avoid the finitely many forbidden primes. More generally the same assertion holds for a nonzero combination of the two labels, replacing the divisors by \(uD_a+vD_c\) and the units by \(U_a^uU_c^v\). The increasing fresh valuations show that every nonzero Kummer combination is ramified at a place outside \(Sp\); this remains true over \(K(\zeta_p)\). In particular the Kummer fields of the units are disjoint over that base from the fixed Gaussian CM residual and old ray-class field used to impose \(l\)'s old signs and generic Gaussian marker: those fixed fields have no ramification at the fresh places. Take their normal closure over \(\mathbf Q\); the Gaussian units here have norm one, so the whole Kummer extension over \(K(\zeta_p)\) is already normal over \(\mathbf Q\). Choose \(l=5\bmod12,\ l=1\bmod p\), and fix its oriented primary Gaussian residue \(z\ne\pm1\), of norm one; the required compatible Gaussian ray exists by the norm surjectivity on units at 3 and the Chinese remainder theorem. The sign of the unit \(\theta((\pi_l))=\pm i\) may be held fixed by taking the old part of an existing representative of this ray. At such \(l\),
\[
    a_l(f')=\theta((\pi_l))\bigl(\pi_l-\bar\pi_l\bigr)
                  \equiv\theta((\pi_l))(z-z^{-1})\ne0\bmod p .
\]
Its residue is fixed on this oriented class. Chebotarev now gives a positive-density set of \(l\), with oriented residue maps, for each prescribed vector of readings \(J_lH_l((T_{m_i^2}-a_{m_i^2})D_\lambda)\in\mathbf F_p^h\), by (10). No value of \(d_l\) was assumed for this assertion.

The geometry of the other orientation can also be checked on the special fiber. On the open branches of \(T_l\), the two distinct characteristic-zero marks \(e_2,e_1\) have the same reduction after applying the adjugate rank-one matrix: the kernel is the original image line, disjoint from these two marks on exactly the open branches. Both belong to the same target component and have opposite multiplicities. On the two horizontal branches the characteristic-zero marks each remain themselves, and the target Gaussian labels are shifted by \(\pi^{-1}\) and \(\bar\pi^{-1}\). Reindex the entire projective unit table. Their real signed coefficients add to \(\operatorname{Im}((c_\pi+c_{\bar\pi})(\theta\lambda)(t))=0\). Thus the specialization of \(T_l D_\lambda\) is zero as a signed zero-cycle, prior to applying a function. For \(n\) prime to \(lS\), the zeros and poles needed for \(H_n\) lie above the two roots of \(r\) and their determinant-\(n\) projective transforms; these are all nonrational at \(l\) since \(l=5\bmod12\), while the reductions of the marked branches are rational. Scalar integral factors in \(H_n\) are units at \(l\), so \(H_n(T_lD_\lambda)\equiv1\bmod\mathfrak l\). Equations (10) are consistent with this order of the commuting correspondences. The same noncollision fails for \(H_l\). In particular the residual angular value \(H_l(D_\lambda)\) on the original untranslated divisor is still needed to settle the usual-primary question.


## Root review, notation and the retained old-level action

The root read the complete actual source package
f36d25ed9e23ace3c806c252b3928e5f642fa8c9: the 27,508-byte proof
and the complete 1,870-byte finite checker. Its single recorded check at
\(l=41,p=5\) tested 1,681 dual rows, 1,640 nonsplit points, and tangent
dimension 42. That finite check supports the displayed local calculation;
none of the infinite assertions is inferred from it.

The even correction written \(H_l(ln)\) in the first fixed-level
subsection is a finite even moment, which can equivalently be denoted
\(H_l^{\mathrm{ev}}(ln)\). It is different from the rational functions
\(H_n\) of R219 used in the final subsection. In particular, the even
moment formula is not an identification with the original odd diagonal
digit.

The concrete partial Fricke representative keeps its actual old
component. Applying the proved transformation twice to this pair of
theta series clears the two Gaussian scalings by
\(\pi\bar\pi=l\), and the old labels satisfy
\(L(l\gamma)=L(\gamma)\), because this is a central old unit and the
central character is trivial. The norm-line correction in
\(C_l(X)C_l(X^{-1})\) acts by zero on the augmentation-zero family.
These two facts establish the stated square on this pair. They do not
assert that the square of the chosen representative is a central
operator on every form at the old principal level.

Both Iwahori traces keep all \(l\)-power indices, both Gaussian axes and
their overlap. The bare-minus-axis zero is used on the complete theta
series, not imposed as pointwise invariance on the finite Schwartz
function. In the full group ring no averaging by \(m^{-1}\) is used;
the written quotients involving \(\mathcal N/m\) have integral
coefficients because their scalar numerators are divisible by \(m\).
All higher derivatives of \(C_l\) remain present. The local nonsplit
extension and the characteristic-zero principal-series lift do not
remove possible new or unipotent residual pieces.

Finally, the translated-divisor response uses R219's exact
ideal-normalized \(U_\lambda(n)=H_n(D_\lambda)\) and
\(J_lU_\lambda(l)=2d_l\). R216's fresh Kummer classes permit the stated
arbitrary simultaneous responses on those centered Hecke translates,
without assuming a nonzero \(d_l\). The noncollision of \(H_n\) on the
specialized \(T_lD_\lambda\) is restricted to \(l\nmid n\).
It cannot be used for \(H_l\) itself. The original untranslated
diagonal, and ultimately the original ordinary/signed study derivative,
still require their own nonzero supply.

A subsequent same-prime first-contact expansion was checked against
R212 and returns the same original \(S_2\), after its two Teichmüller
remainders cancel. It is not a second independent nonvanishing input
and is not inserted into this frozen proof as a new conclusion.
