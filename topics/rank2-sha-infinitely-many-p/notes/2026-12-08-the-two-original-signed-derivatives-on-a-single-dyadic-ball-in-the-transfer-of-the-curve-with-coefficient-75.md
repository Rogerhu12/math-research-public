# Two original signed derivatives on one dyadic ball in the transfer of the curve with coefficient 75

Let \(E_c:y^2=x^3+c\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and \(\omega=(-1+\delta)/2\). Fix the supersingular signed-variable normalization of the [signed opposite-period distribution](2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md), including its Artin generator and its tame average. We use a sufficiently large rational prime \(p\) inert in \(K\). The two rank-two curves in this result are \(E_{225}\) and \(E_{-200}\). The two rank-zero reference curves are \(E_{25}\) and \(E_{-1800}\).

There is one fixed characteristic-zero quaternionic modular form \(f\) in the Jacquet–Langlands transfer of \(E_{75}\). Take the original signed evaluation on \(f\) and on its right translate by the matrix \(\operatorname{diag}(1,4)\) at 2. The first derivatives detect the original two signed quadratic coefficients, respectively. The formula at 2 holds on each tame-averaged wild digit at every finite depth. At the three neighboring vertices at distance one the same evaluations vanish identically. The six translates at distance two have explicitly proportional evaluations. These assertions use the full dyadic torus, the ramified uniformizer at 3 and the same arithmetic normalization of the two signed distributions.

## Changing the ordered pair in the physical theta construction

Write \(\theta_c\) for the unitary CM Hecke character with the infinity type already chosen for \(E_c\). Put \(q=\chi_{-8}\circ N_{K/\mathbf Q}\). The two ordered pairs of coefficients are
\[
        (A,0)=(225,25),\qquad (B,D)=(-1800,-200).
\]
The second pair is the simultaneous quadratic twist by \(-2\) of the first one. In particular the following are identities of full Hecke characters:
\[
 \theta_B=q\theta_A,\quad \theta_D=q\theta_0,\qquad
 \theta_A\theta_0=\theta_B\theta_D=\theta_{75}^2,\qquad
 \Omega=\theta_{75}/\theta_0,\quad \Omega'=\theta_{75}/\theta_D
               =q\Omega .                                             \tag{1}
\]
All four \(\theta\)'s in (1) use the same complex embedding. The first middle-character identity follows also from \(225/75=75/25=3\). At base specialization the two theta factors for \(\Omega'\) are \(\theta_{75}\Omega'=\theta_B\) and \(\theta_{75}/\Omega'=\theta_D\). Thus the rank-zero member occupies the first slot of the second pair.

Here is a construction of the actual fourth unary, including the old types. Use the scalar-five oscillator and its same splitting on each summand, in the notation of [the quaternionic transfer](2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md). At 2 the unit \(3\) has a cube root in \(\mathbf Q_2\), since cubing is an automorphism of \(\mathbf Z_2^\times\). Thus \(225/25=9\) and \((-1800)/(-200)=9\) are sixth powers. For \(B\) take exactly the dyadic Schwartz line of \(D\); for \(A\) and \(0\) use their common dyadic Schwartz line. At 3 the quadratic twist is trivial since \(-2\in\mathbf Q_3^{\times2}\). At 5 its restriction to \(K_5^\times\) is trivial: \(\mathbf Q_5(\sqrt{-2})/\mathbf Q_5\) is unramified and the norm from unramified quadratic \(K_5\) has even valuation. At infinity the norm is positive. Use the precise \(A\)-vector, including its full character at the ramified place 3, at these three places for \(B\). Away from \(2,3,5,\infty\) take the spherical vacuum. An unramified change of a Hecke character at a split good place changes its Euler value, while preserving this local test vector. Indeed Yang's unramified split local formula retains the spherical vector for the unramified character. These choices also describe \(D\) from \(0\). They realize the required torus-weight line for \(B\) in the actual oscillator at every place. [Yang, Corollaries 2.10, 2.12–2.14 and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

The curve \(B\) has conductor \(388800\), Cremona label \(388800\mathrm{ok}1\), root number \(+\) and rank zero. The certified outward interval for its central value is \([4.178023520675,4.178023520676]\). In particular its primitive central value is positive. The arithmetic proof here uses this positivity with the constructed nonzero local eigenvectors and Yang's central period identity. It gives a nonzero value of the fourth unary at the origin. [Fixed 54-curve certificate and its Actions record](2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md).

Use the same algebraic theta structure as for the other three rows. The four finite Schwartz inputs all have fixed old rational supports and periodicities taken from the existing two dyadic and two triadic inputs, so one common multiple of their periods and their denominators works. Passing to a common theta cover pulls all their theta sections back in the same frame. Finite translations of the theta basis and its clock operator define that basis over a number field up to a common nonzero scalar. In particular the linear combination defining \(B\), with algebraic finite weights, has the same common scalar. This is the construction of the [algebraic unary sections](2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md). Normalize the new reference value to \(s_B(0)=1\), keeping \(s_0(0)=1\) and \(s_A(0)=s_D(0)=0\). If a further common pullback is used, the primitive Fourier trace is evaluated with its pulled-back old trivialization on both factors. Equivalently one can work throughout with the four original adelic Schwartz functions and perform the common scalar normalization at the end.

Now apply the signed raw construction to these four rows. The translation eigenlattices needed in its proof are common after clearing finitely many fixed bad primes: the proof averages over the very same isotropic graphs in the same scalar-five two-fold oscillator; it uses only the fixed algebraic old data and is linear in either input. The class table is finite at the resulting fixed old level. For \(i,j\in\{A,0,B,D\}\), denote the bounded signed distributions by \(\mathcal N_{ij}\) and use \(\iota T=(1+T)^{-1}-1\). The previous norm-one tree argument, or its proof applied to these four inputs, gives
\[
 \begin{split}
     \mathcal N_{ij}(0)&=(p+1)s_i(0)s_j(0),\\
     Q_i^*&=\mathcal N_{i0}/\mathcal N_{00},\qquad
     \mathcal N_{ij}(T)=\mathcal N_{00}(T)Q_i^*(T)Q_j^*(\iota T).
                                                                    \tag{2}
 \end{split}
\]
For the second identity the original product of opposite primitive Fourier sums is used at each order \(p^{2m-1}\); the same signed cyclotomic factor occurs on both sides. The unit \(\mathcal N_{00}(0)=p+1\) allows division in the bounded algebra. Equality follows from the finite-zero property for a nonzero bounded power series over the integer ring of a finite extension. The four values use the same primitive label and its opposite. A fixed tame character at 2 therefore introduces no \(p\)-varying Euler factor in (2). In particular \(Q_B^*(0)=1\).

We use for the two rank-two rows the already established original comparison \((Q_A^*)^2=F_A,\ (Q_D^*)^2=F_D\) with reference \(E_{25}\). It is unnecessary to transfer a new signed main conjecture between the reference curves. Writing \(h_i=[T^2]F_i\), (2) gives exactly
\[
 \mathcal N'_{A0}(0)=(p+1)(Q_A^*)'(0),\qquad
 \mathcal N'_{BD}(0)=-(p+1)(Q_D^*)'(0),\qquad
 \left(\frac{\mathcal N'_{i j}(0)}{p+1}\right)^2
   =\begin{cases}h_A &(i,j)=(A,0),\\ h_D &(i,j)=(B,D).
     \end{cases}                                                     \tag{3}
\]
The minus sign comes from placing the target in the second slot. Nonzero \(h_i\) suffices for finiteness of the entire usual \(p\)-primary Tate–Shafarevich group of that rank-two curve. This is the same sufficient criterion as for the common old reference \(E_{25}\).

## One automorphic representation and a two-dimensional torus subspace

Put \(B_{\mathbf Q}=K+jK\), \(j^2=-1\), using a right \(K\)-basis \(1,j\); this algebra is ramified at \(3,\infty\). Distinguish the algebra \(B_{\mathbf Q}\) from the label \(B=-1800\). Extend the ordered theta functions to \(B_{\mathbf Q}^\times(\mathbf A)\) by the norm-matched construction of the quaternionic transfer, using \(\mu=\theta_{75}/\chi\) in each case. By (1) the restriction of \(\mu\) to \(K^1\) cancels the product of the two unary weights for both pairs. At every split good prime the degree-one operator on either extended function is
\(\sqrt{\ell}\,\theta_{75,\mathfrak l}^{-1}(1+\theta_{75,\mathfrak l}^2)\), and at inert good primes it is zero. The two functions belong to the same true transfer \(\Pi=\pi_{75}^{B_{\mathbf Q}}\) by Jacquet–Langlands and multiplicity one. The construction is nonzero for each ordered pair: the first signed source provides nonzero primitive toric evaluations, and for the second pair the anticyclotomic nonvanishing theorem applied to its two underlying positive-sign CM factors gives simultaneous nonzero primitive periods at some high conductor. Use one sufficiently large inert study prime and a distinct auxiliary good prime at least 5 in that nonvanishing theorem. Both untwisted global signs are positive. In the even local conductor exponents of the original signed test the root numbers remain positive; at the study prime the ratio of the two CM characters is the sixth-power class 9, and the common unramified inert local sign change at an even conductor exponent is trivial. The two finite exceptional sets of primitive characters may be removed simultaneously, including inversion of the second label. [Burungale–He–Kobayashi–Ota, Theorem 1.1](https://arxiv.org/abs/2408.13932). Denote the two extended functions by \(f,f'\) respectively.

At \(3,5\) the local normalized right torus characters are the same for both pairs, namely \(\Omega_v^{-1}\). Indeed \(L_t R_{t^{-1}}=\operatorname{diag}(1,\bar t/t)\), the second unary supplies its full local torus character, and \(q_v=1\). The compact torus modulo center includes the class of the \(K_3\)-uniformizer \(\delta\). Local toric multiplicity one bounds each corresponding local eigenspace by one, also at the division-algebra place. For a compact torus modulo center this follows for the actual vector eigenspace from its equivalent statement for equivariant linear functionals, by semisimplicity and unitarity. At all remaining finite places except 2 both functions are spherical. At infinity their definite weight-two transfer is trivial. Thus the two global vectors are on exactly the same one-dimensional away-from-2 factor. This uses the separate conditions at every place, in the fixed multiplicity-one automorphic copy. [Cai–Shu–Tian, §3A](https://arxiv.org/abs/1408.1733).

At 2 set \(\mathcal T=K_2^\times/\mathbf Q_2^\times\), \(T_d=\operatorname{im}(1+2^d\mathcal O_{K,2})\), and \(H=\mu_3\langle\delta\rangle T_3\). Put \(\epsilon=\chi_3\), the quadratic character of \(\mathbf Q_2^\times\) for \(\mathbf Q_2(\sqrt 3)\). Since 3 is a cube in \(\mathbf Q_2^\times\), its sextic Kummer character on \(K_2^\times\) is quadratic and equals \(\Omega_2=\epsilon\circ N\). One also has \(\Pi_2=\pi_{1,2}\otimes\epsilon(\det)\): \(75/3=25\) is a sixth power in \(\mathbf Q_2\) and the sextic twist by 3 is its quadratic twist here. On undoing this determinant twist the two original right characters become respectively \(1\) and \(q_2\).

The finite group \(\mathcal T/T_3\) has order 12 by counting units modulo 8 and dividing by the four rational unit classes. The residue units \(\mu_3\) give its order-three part. The class of \(\delta=1+2\omega\) has order two and lies in \(T_1\setminus T_2\). Hence \([\mathcal T:H]=2\). For \(q_2=\chi_{-8}\circ N\), one has \(q_2(\delta)=\chi_{-8}(3)=1\); the character is trivial on \(\mu_3T_3\). It is nontrivial at \(1+4\omega\), whose norm is 13. It follows that \(1,q_2\) give exactly all extensions of the trivial character on \(H\) in \(\mathcal T\). With the determinant twist restored, \(f,f'\) span the entire \(\Omega_2^{-1}|_H\) eigenspace with the prescribed away-from-2 old line. We next identify each line in an explicit integral vertex model.

## A vertex model at the prime 2

Take \(G_2=\mathrm{GL}_2(\mathbf Q_2)\), \(K_0=\mathrm{GL}_2(\mathbf Z_2)\), and \(J=\mathbf Q_2^\times K_0\). At this split quaternionic place identify the embedded \(K_2\) with the multiplication action on the lattice with basis \(1,\omega\). This identifies the integral torus with a nonsplit Cartan modulo 2 and specifies the vertex and the coordinates for the translate. Any change of the ordered \(\mathbf Z_2\)-basis carries all the tests below by the corresponding conjugation.

Here is a local proof of the required compact-induction model that works in residue characteristic two. The curve \(E_{16}\) has the good model \(Y^2+Y=X^3\) under \(x=4X,y=8Y+4\). Passing from \(E_{16}\) to \(E_1\) uses a sixth root of 16. Over the maximal unramified extension at 2 its Kummer inertia is cyclic of order three. This inertia acts on a prime-to-6 Tate module by the two primitive cubic eigenvalues, so the Artin conductor exponent is 2 and the Swan conductor is zero. The central character of its weight-two representation in unitary normalization is trivial. By the local newform theorem the representation \(\pi_{1,2}\) has a vector fixed by \(\Gamma_0(4)\), and none fixed by \(\Gamma_0(2)\). The statement for \(\Gamma_0\) in place of \(\Gamma_1\) uses the trivial central character. [Casselman, *On some results of Atkin and Lehner*](https://personal.math.ubc.ca/~cass/research/publications.html).

Conjugation by \(d=\operatorname{diag}(1,2)\) sends \(d^{-1}\Gamma_0(4)d\) onto the principal congruence subgroup \(\ker(K_0\to\mathrm{GL}_2(\mathbf F_2))\): the off-diagonal entries become even and both diagonal entries are odd. The principal-congruence fixed space is therefore nonzero. Every constituent in it, regarded as a representation of \(\mathrm{GL}_2(\mathbf F_2)\cong S_3\), is the sign character. The other two irreducibles have a vector fixed by a transposition, which would lift to a \(\Gamma_0(2)\)-fixed vector. Choose a nonzero sign vector \(v_0\). Its \(J\)-line has trivial scalar action. The vectors obtained from it at distinct vertices of the Bruhat–Tits tree are orthogonal for the invariant positive Hermitian form. To see this, reduce a pair of distinct vertices by the Cartan decomposition to the base and \(\operatorname{diag}(1,2^r)\) with \(r>0\). The upper unipotent with top-right entry 1 acts by \(-1\) on the first line; its conjugate into the stabilizer of the second has top-right entry \(2^r\) and acts by \(+1\). The two lines are orthogonal. The translates span the irreducible smooth representation. Thus \(\pi_{1,2}\) is the compact induction of the inflated sign character from \(J\), with one line at every vertex. This proof also gives a basis for the actual smooth representation: all its vectors are finite linear combinations of vertex vectors. The sign on a line changes with its chosen representative through the prescribed action of \(J\).

The base vertex vector is fixed by \(\mathcal T\); its mod-2 units act by the alternating subgroup of \(S_3\). At distance two put \(g=\operatorname{diag}(1,4)\) and \(v_g=R(g)v_0\). With \(R\) denoting right translation on automorphic forms, the stabilizer of its vertex is \(gJg^{-1}\). In the chosen basis a unit \(t=a+b\omega\) acts by multiplication, with conjugate matrix
\[
 g^{-1}\begin{pmatrix}a&-b\\ b&a-b\end{pmatrix}g
             =\begin{pmatrix}a&-4b\\ b/4&a-b\end{pmatrix}.           \tag{4}
\]
Hence the stabilizer in \(\mathcal T\) is \(T_2\). For \(4\mid b\) the integer \(a\) is odd and (4) acts on the sign line by \((-1)^{b/4}\). This is \(q_2(t)\), as \(a^2-ab+b^2\equiv1-b\bmod 8\). The orbit has six vertices and is the entire sphere of radius two. Representatives are
\(\mathcal R=\{1,\omega,\omega^2,\delta,\delta\omega,\delta\omega^2\}\), all rational elements of the global torus.

Restore the determinant twist. Normalize the Hermitian norm of \(f_2\), the local factor of the first form, to one for this norm calculation only. The base line is the \(\Omega_2^{-1}\)-line, by toric multiplicity one. If \(P_{\Omega'}\) denotes compact averaging against \(\Omega'_2(t)\) with probability Haar measure, (4) gives
\[
       P_{\Omega'} R(g)f_2=\frac16\sum_{r\in\mathcal R}
                          \Omega'_2(r) R(rg)f_2,\qquad
       \|P_{\Omega'}R(g)f_2\|^2=\frac16 .                            \tag{5}
\]
In fact both sides are obtained by quotienting the torus by \(T_2\); on it the weight cancels the stabilizer action. The six terms are orthogonal vertices with coefficients of absolute value \(1/6\). It follows that their sum spans the torus line of the second form. The first and second physical dyadic lines are also orthogonal since their compact characters differ. Consequently, in the global automorphic representation there is a nonzero constant \(c\), independent of the study prime, the primitive character and the depth, such that
\[
                  f'=c\,P_{\Omega'}R(g_2)f.                          \tag{6}
\]
Here \(g_2\) denotes the adele supported at 2 with value \(g\); the projector acts on the local factor at 2. The factor \(c\) is the ratio in the physical normalizations. Equation (5) determines the norm of the projected unit vector, without making a unit-norm choice for either global form.

For the algebraicity of \(c\), one can use the finite raw identity (8) below. Choose a tame average on which \(f'\) is nonzero, whose existence follows from nonzero primitive evaluations. Its value is algebraic by the normalized algebraic finite class table for \((B,D)\). At 2 multiply \(g\) by the local central scalar \(1/2\), which acts trivially. This replaces \(g\) by an element of reduced norm one. Hence the other value in (8) is a finite sum of entries on the same algebraic definite class table for \((A,0)\), evaluated after a fixed norm-one right translation. Their nonzero ratio is \(c\). It is a unit outside a fixed finite set of primes.

## Equality on every tame average and the entire ball

Let \(\mathscr L_{p,m,s}\) be the raw functional that takes the sum of the values on the \(p+1\) old-normalized even vertices of tame slopes \(\lambda\gamma^{-s}\), \(\lambda\in\alpha\mu_{p+1}\), with the same \((-1)^m\) as in the signed construction. Here \(s\) ranges over the wild quotient of order \(p^{2m-1}\), \(\gamma\) is the fixed Artin generator and \(\alpha\) is the given opposite base slope. Every component of the evaluation outside \(p\) is the identity. One may take separately any of these functionals, their wild Fourier combinations, their signed group-ring quotients, or the corresponding bounded first derivatives when these quotients exist.

For every vector \(v\) with the same away-from-2 old factor as \(f\) and for each \(r\in\mathcal R\), one has the exact covariance
\[
         \mathscr L_{p,m,s}(R(r_2)v)
                  =\Omega_2(r)^{-1}\mathscr L_{p,m,s}(v).            \tag{7}
\]
Indeed insert \(r^{-1}\in B_{\mathbf Q}^\times(\mathbf Q)\) on the left at each point of evaluation. The component at 2 then cancels. At every remaining place away from \(p\), the new right argument is \(r_v^{-1}\), so the unchanged vector factor contributes \(\Omega_v(r)\) at the nonsplit old primes and 1 at the good spherical unit arguments. This step includes the action of \(\delta^{-1}\) at 3. The infinite component is trivial. At \(p\), \(r_p\) is a unit. Its conjugation on the even vertex multiplies its slope by a sixth root of unity, since \(\bar r/r\in\mu_6\); the sign of the inverse of the ratio is immaterial for this exact permutation of the full tame sum, and the remaining right compact factor fixes the spherical vector. The wild digit \(s\) stays fixed. The global character \(\Omega\) is trivial on the principal idele \(r\); as \(\Omega_p(r)=1\), the product of the remaining character factors is precisely \(\Omega_2(r)^{-1}\). The covariance applies in particular to \(v=R(g_2)f\). This proof works at the fixed tame sum, before taking any Fourier coefficient or any limit.

Since \(q_2(r)=1\) on these six representatives, (5)–(7) yield
\[
     \mathscr L_{p,m,s}(f')=c\,\mathscr L_{p,m,s}(R(g_2)f),\qquad
     \mathscr L_{p,m,s}(R((rg)_2)f)
              =\Omega_2(r)^{-1}\mathscr L_{p,m,s}(R(g_2)f).          \tag{8}
\]
Thus the signed function on the right of the first equality exists with its full integral accuracy, after the one fixed scalar \(c\). All its finite raw coefficients are already those of the physical pair \((B,D)\) divided by \(c\). In particular its signed limit is \(\mathcal N_{BD}/c\). The left toric period can use \(\Omega'\) outside \(p\), as dictated by the ordered pair \((B,D)\); the raw finite samples in (8) keep all those old local components at the identity.

At distance one take \(d=\operatorname{diag}(1,2)\). The element \(\delta=1+2\omega\) fixes this vertex. Formula (4) with 4 replaced by 2 gives a mod-2 transposition. Hence \(R(\delta_2)R(d_2)f=-\Omega_2(\delta)^{-1}R(d_2)f\). On the other hand (7) gives the positive character \(\Omega_2(\delta)^{-1}\) on its tame evaluation. Thus every \(\mathscr L_{p,m,s}(R(d_2)f)\) vanishes. The rational rotations \(\mu_3\) take this vertex to all three neighbors of the origin, and (7) gives the same vanishing there. This vanishing holds even when both signed derivatives in (3) are nonzero.

For clarity let \(\mathscr D_p\) denote the first derivative of the signed tame-averaged functional on the span of the base, the three places at distance one and the six places at distance two, tensored with the one fixed away-from-2 old factor. The preceding finite identities define it on that whole ten-dimensional span. Then
\[
 \begin{split}
        \mathscr D_p(f)&=(p+1)(Q_A^*)'(0),\\
        c\,\mathscr D_p(R(g_2)f)&=-(p+1)(Q_D^*)'(0),\\
 \mathscr D_p\text{ vanishes on the entire ball of radius two}
                   &\quad\Longleftrightarrow\quad h_A=h_D=0 .        \tag{9}
 \end{split}
\]
The ball consists of ten *vertex lines*, each with the sign prescribed by its stabilizer. If their linear span supports a nonzero signed first derivative for infinitely many study primes, the finite pigeonhole principle gives one fixed curve among \(E_{225}\) and \(E_{-200}\) with finite whole usual \(p\)-primary group for infinitely many such primes. Equations (3)–(9) do not prove this antecedent. The compact induction already has twelve distinct vertex lines at distance three. The rational rotations used in (7) have at most six elements there; the two physical derivatives do not provide the evaluations on all subsequent spheres.
