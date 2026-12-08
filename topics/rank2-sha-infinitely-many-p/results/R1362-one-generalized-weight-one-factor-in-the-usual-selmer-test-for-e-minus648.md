# R1362 — 原 E−648 通常主部的单广义权一因子判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md)。以下保留全部证明正文。

# One generalized weight-one factor in the usual Selmer test for \(y^2=x^3-648\)

Let \(K=\mathbf Q(\sqrt{-3})\), \(E_d:y^2=x^3+d\), \(D=E_{-648}\), \(D'=E_{-200}\), \(R=E_{-45000}\), \(D_0=E_{81}\) and \(R_0=E_{5625}\). The two first curves have rank two. At all sufficiently large \(p\equiv11,17\bmod24\) we give a sufficient condition for finiteness of the **whole usual** \(\Sha(D)[p^\infty]\). It is the nonvanishing of a first angular moment on the actual Jacquet–Langlands representation of \(D'\), on the definite algebra ramified at \(5,\infty\). On the supersingular modular curve this same moment pairs one genuine global weight-one form with one generalized supersingular weight-one eigenvector. Both ways of assigning the two factors give the same test, with opposite signs. All old projections are retained. This gives a different degree and a different Hecke packet from the [two-curve fourth-order quotient](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md).

## The quadratic leading coefficient

Write \(q=\chi_{-8}\circ N_{K/\mathbf Q}\), and \(\xi(\sigma)=(\sigma\sqrt[3]{15}/\sqrt[3]{15})^{-1}\). In the CM type of the fourth-order quotient, the three characters form a cycle, so that
\[
       \varphi_{D'}\xi=\varphi_R,\qquad
       \varphi_{D'}\xi^{-1}=\varphi_D .
\]
The two quadratic twists of \(R,D\) by \(-2\), rescaled by \(2^6\), are \(R_0,D_0\), respectively. In the first pair the identity on short coefficients is \((-45000)(-2)^3/2^6=5625\). The new reference is the minimal model in the row \(24300{\rm z}1\) of [Cremona's data](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.20000-29999), file blob \(\mathtt{82cedcaff918d366259eee9c65aea50411840f03}\). The row gives torsion order \(3\), Tamagawa product \(27\), analytic rank zero and analytic order of Sha \(1\), hence the exact modular-symbol value \(L(R_0,1)/\Omega_{R_0}=3\). The two individual floating-point periods in the row are unnecessary. The [database authors' reliability account](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q) records the exact rank-zero modular-symbol computation in this conductor range. For \(R,D_0\) the corresponding nonzero quotients are \(6,1\), and \(D\) has analytic and algebraic rank two, as recorded in the fourth-order quotient. In particular both matching Rankin signs are positive at the trivial wild character. The newform used below belongs to \(D'\) of conductor \(43200\).

Let \(\Gamma\) be the anticyclotomic group, \(\Lambda=\mathcal O_{K,p}[[\Gamma]]\), \(t=\gamma-1\), and \(\iota(\gamma)=\gamma^{-1}\). Use the actual BKO signed functions with the plus interpolation at order \(p^n\), \(n\) odd and positive, local conductor \(p^{n+1}\). Put
\[
    H=\frac{\mathscr L_R}{\mathscr L_{R_0}}\,
                \iota\!\left(\frac{\mathscr L_D}{\mathscr L_{D_0}}\right).
                                                                    \tag{1}
\]
The study prime is inert in \(K\) and split in \(\mathbf Q(\sqrt{-2})\) in both progressions. The same local isomorphism with scale \(w=\sqrt{-2}/2\), \(w^6=-1/8\), transports the local signed basis to that of its twist in both ratios. Its \(w\) factor in the dual exponential cancels \(w^{-1}\) in the transported Betti period. [BKO (2.5), (2.9), Lemma 3.14 and the proof of Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X) then give three units, for \(R,R_0,D_0\), after excluding finitely many primes. The [usual Selmer control](../notes/2026-12-07-the-two-e24-signed-systems-over-one-fixed-pure-cubic-field.md), the two independent rational points, and [Selmer parity](https://annals.math.princeton.edu/2010/172-1/p11) give
\[
        H\in t^2\Lambda,\qquad
        \#\Sha(D)[p^\infty]=\infty\quad\Longrightarrow\quad H\in t^4\Lambda.
                                                                    \tag{2}
\]
Indeed an infinite cofinitely generated primary group contributes positive corank. The root number of \(D\) is positive, so its usual Selmer corank is then at least four. The order of its original signed function bounds that corank from above. In particular a nonzero quadratic coefficient of (1), at any integral depth, implies finiteness of the original group.

Write \(S_C(\theta)=L_K(\varphi_C\theta,1)\) with primitive factors. Automorphic induction and the transported periods give the actual interpolation
\[
 H(\theta)=
 \frac{S_R(\theta)S_D(\theta^{-1})}
      {S_{R_0}(\theta)S_{D_0}(\theta^{-1})}
 =\frac{L(1,\pi_{D',K}\otimes\xi\theta)}
        {L(1,\pi_{D',K}\otimes\xi q\theta)} .                        \tag{3}
\]
The bad supports of the first matched pair are \(2,3,5\), those of the second \(2,3\). Depleting both sides at five leaves (3) unchanged because \(q_5\) is trivial on \(K_5^\times\). The moving characters are ramified at \(p\); each old uniformizer and both conjugate Hecke constituents are taken in the same reciprocity convention as in (1).

## The local tests for the representation of \(D'\)

At \(5\), relative to \(E_{-72}\) the short coefficient of \(D'\) is multiplied by \(25/9=(5/3)^2\). The CM parameter is therefore tame cubic on inertia, a regular character of \(\mathbf F_{25}^\times/\mathbf F_5^\times\), up to inverse. Both \(\xi_5\) and \((\xi q)_5\) are the same primitive cubic character. In the split representation the depth-zero cuspidal type restricts on this torus to the regular representation less the two primitive cubic lines. On the other shells its stabilizer tests the full unipotent of the finite cuspidal type against the trivial character. These are exactly the local computations of [the complete five-adic toric projectors](../notes/2026-12-08-a-rank-zero-one-two-cubic-cycle-and-both-complete-five-adic-toric-projectors.md). Both required lines consequently occur on the division side. On the division units the old factor is the same character of the residue of \(a/\sqrt{-3}\) in both rows, namely \(\xi_5^{-1}\) for the convention \(\int f(xt)\xi(t)\,dt\). Interchanging the two cubic characters of the depth-zero parameter preserves the availability of each line.

At \(2\), \(D'/(-8)=25\) on short coefficients; \(5\) is a cube in \(\mathbf Q_2\), and \(25\) is thus a sixth power. The representation is precisely the previously calculated twist of the compact induction of the sign character of \(\mathrm{GL}_2(\mathbf F_2)\), with its trivial central extension before twisting. Here \(\xi_2=1\), and \(q_2\) is nontrivial. With \(h=\mathrm{diag}(1,4)\), the basal reference vector \(v\) and the radius-two numerator vector \(v'\), with values \(v(1)=v'(h)=1\), obey
\[
             v'=6P^{\rm triv}_{T_2}\pi_{D',2}(h^{-1})v .             \tag{4}
\]
The translated basal vector is supported on one of the six vertices and its stabilizer has mass \(1/6\). In the stabilizer the sign of the reduction of \(hth^{-1}\) for \(t=a+4b\omega\) is \((-1)^b=q_2(t)\), so the entire six-term average has the desired character and value. The reverse translate of \(v'\) has a nonzero basal reference coefficient. The calculation uses the two actual old vectors.

At \(3\), \(q_3=1\), and the two rows have the same full torus character. The local component here is the component of \(D'\), whose conductor exponent at three is three. The global Rankin root numbers at the basal character, have positive product separately for numerator and reference, by the constituents \(R,D\) and \(R_0,D_0\). The usual local toric dichotomy assigns infinity and five to the division side, two to the split side by (4), and spherical good primes to the split side. It follows that three is on the split side for **this** representation in both rows. This argument uses the Rankin epsilon over \(\mathbf Q_v\), including the quadratic induction factor when comparing to the epsilon over \(K_v\). Since \(K_3^\times/\mathbf Q_3^\times\) is compact, choose its unique eigenline with the prescribed character, using Haar projection of a smooth vector on which it is nonzero. This includes the uniformizer component. The varying character has odd order, is unramified there, and takes value one on \(\sqrt{-3}\) as its square is rational. Thus the complete test at three is shared by the two rows at every wild level. The torus at five is unramified with rational uniformizer. At both places the same actual algebraic vector can be chosen over \(K\) by applying the full torus projector in the rational eigenspace. The fixed auxiliary finite level can be enlarged once to contain these tests.

Let \(\Pi'\) be the definite transfer on the algebra of discriminant five. Its reference basal toric value \(P_0\) is nonzero by the Waldspurger formula applied to the three old tests and the product \(L(R_0,1)L(D_0,1)\). The numerator test obtained by (4) is a nonzero vector \(f\in\Pi'\) whose basal toric period equals zero because \(L(D,1)=0\). At \(p\), \(a_p(D')=0\). For even \(m=n+1\) let \(W_{\psi,m}\) be its counting-measure toric sphere sum against the primitive wild character and the complete old row for \(\psi=\xi,\lambda=\xi q\). The normalized spherical matrix coefficient at distances zero and two is \(1,-1/p\) respectively. Against a primitive last-layer character its Haar toric integral is \(p^{-m}\), as all earlier stabilizer layers cancel. The Euler quotient \((1+1/p)^{-2}\) and the square of the number \(p^{m-1}(p+1)\) of vertices therefore leave \(p^m\). [The normalized Waldspurger formula](https://doi.org/10.2140/ant.2014.8.2523) applied on the same \(\Pi'\) gives
\[
 H(\theta)=C\,\frac{W_{\xi,m}(\theta)\overline{W_{\xi,m}(\theta)}}
                      {W_{\lambda,m}(\theta)\overline{W_{\lambda,m}(\theta)}},
                                                                    \tag{5}
\]
where \(C\in\overline{\mathbf Q}^{\times}\) is a fixed old comparison, a unit at all sufficiently large primes. The tests and sphere sums can be taken over \(K\) and \(K(\mu_{p^n})\), respectively. The latter field has just one place over the inert \(p\), so conjugation preserves the valuation. At \(m=2\) the reference modulo \(z=\zeta_p-1\) is \((-p-1)P_0\), since the second sphere acts by \(a_{p^2}(D')-1\). It is a unit. The numerator at the trivial character is zero. Consequently, for its original first raw moment \(M_1=\sum i\,c_i\) with \(W_{\xi,2}(\theta)=\sum c_i(1+z)^i\),
\[
        M_1\ne0\bmod p
          \quad\Longrightarrow\quad v_z H(\theta)=2
          \quad\Longrightarrow\quad [t^2]H\ne0 .                    \tag{6}
\]
Thus (6) suffices for the whole usual group in (2). Only the first nontrivial layer of conductor \(p^2\) is used for this test.

## Two expressions for the first moment

Keep the class-number-one order \(\mathcal R=\mathcal O_K+\mathcal O_K\delta^{-1}(1+j)\), \(\delta=\sqrt{-3}\), \(j^2=-5\), and \(j a=\bar a j\). The same order serves both sources. The old function and the good Hecke projector in what follows are taken **from \(\Pi'\)**. On the old shell \(\mathcal S\) with Smith type \((1,4)\) at two and unit at three and five put
\[
 c(x)={\bf1}_{\mathcal S}(x)\int_{T^0}\lambda(v) f(vx)\,dv,\qquad
 {\cal E}c(x)=\tfrac16\sum_{y:\,\mathrm{Nrd}(y)=4,\,y\ {\rm primitive\ at}\ 2}c(yx)
\]
with \(T^0=\prod_{v=2,3,5}\mathcal O_{K,v}^\times\). Choose the finite tame good Hecke projector \(e'=\sum b_d' T_d\) onto the complete \(\Pi'\) packet at one common fixed level for the old vectors and their torus translates. Algebraic cusp eigensystems in this fixed space can be separated by good Hecke operators. The compact function has left \(\lambda^{-1}\) and right \(\xi^{-1}\). At the element \(h\) of (4) it gives a nonzero multiple of \(P_0\). The six dyadic cosets reduced by the six global units in \({\cal E}\), and orthogonal projection on left torus characters, give a positive nonzero inner product of \({\cal E}c\) with \(f\), equal to a positive old volume times the squared \(L^2\)-norm of \(c\). This is the inner-product computation of [the two-sided old test](../notes/2026-12-08-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md) applied to the vector (4). With the full right old torus projections one gets \(P_\xi e'{\cal E}c=k f\) for a fixed \(k\ne0\): multiplicity one gives one line in the isolated representation. In particular \(k\) is a unit away from finitely many primes after an algebraic normalization.

For \(c^\star=c\circ (x\mapsto j x^\# j^{-1})\), the left and right compact characters interchange. On norm-\(4d\) generators at the basal vertex, including all elementary divisors in \(T_d\), this anti-involution is an exact bijection before dividing by six. It exchanges \(b\) with \(\bar b\) in \(x=(a+bj)/\delta\). The two basal toric periods of \(e'{\cal E}c\) and \(e'{\cal E}c^\star\) with their own characters are equal, hence zero. Here the class number of \(K\) is one, and its compact adelic unit representatives absorb the old character; equivalently the period is unchanged on applying its full torus projector. The basal functional is nonzero on the unique full \(\lambda^{-1}\) line of \(\Pi'\) by the reference normalization. It follows that \(P_\lambda e'{\cal E}c^\star=0\) as an entire vector. This is the basal argument of [the crossed old vector](../notes/2026-12-08-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md) with its two necessary inputs, the vanishing basal of \(D,R\) and the nonvanishing basal of \(D_0,R_0\), now supplied by (3).

Use \(u(a)=-\log_p(a/\bar a)/(2\log_p(\gamma/\bar\gamma))\). On every primitive sphere take the complete measure with weights \(b'_d c((a+bj)/\delta)/6\) on
\[
       Na+5Nb=12dp^m,\qquad a\equiv b\bmod\delta,\quad p\nmid ab
\]
and the old shell restriction. The order has units \(\mu_6\). Its class number and the norm lattice give each generator with this multiplicity. The true first wild exponent of the torus is \(u(a)-u(b)\bmod p\), by the norm-\(-5\) realization of \(j\) whose ratio to its conjugate is Teichmüller. Denote the resulting measure in \((u,v)=(u(a),u(b))\) by \(\mu_m\). On every sphere its \(u-v\) pushforward is \(k\) times the true numerator, and its \(u+v\) pushforward is zero by the crossed vector, including all nonunit old strata. In particular
\[
             kM_1=2\int u\,d\mu_2=-2\int v\,d\mu_2 \pmod p .        \tag{7}
\]

## The complete supersingular tests

In the finite compact Fourier expansion of this \(c\), write \(r_a=N a_0,r_b=5N b_0\) for the old shifts and \(c_{\rm old}\) for each full coefficient, including generator multiplicity and indicated old Euler depletions. Across an exact old valuation stratum the stripped generators are products of rational inert primes \(2,5\) and the ramified \(\delta\); their ratios to conjugates have zero \(p\)-adic logarithm. The joint left and right torus laws give \(AB=(\xi q)^{-1},\,AB^c=\xi^{-1}\) on normalized unary labels. Thus the normalized primitive factors have labels \(A=(\nu\xi)^{-1}\kappa^{-1}, B=\nu^{-1}\kappa\), with \(\nu^2=q\) and \(\kappa^c=\kappa\), as proved in the two-sided old test. These labels describe the support only; the coefficients here are those computed from the new function \(c\).

On a fixed fine level put \(G_C=g_C|_S\), \(\Psi_C=(P_{C,p}/B_p)|_S\) at the supersingular divisor \(S\), with \(P_{C,p}=(\Theta_{C,p+1}-\Theta_{C^c,p+1})/p\bmod p\) the divided unary theta series. Use the same dilation/depletion on both summands. Write \(B_p=E_{p+1}/12\bmod p\), a unit along \(S\), and \(G_{b'}=b'^*\omega_{D'}=c_{f'} f_{D'}\) for the weight-two section of the fixed modular parametrization \(b':X\to D'\) of degree \(d_{b'}\). In the notation of [the weight-one extensions](../notes/2026-12-08-the-two-weight-one-supersingular-extensions-and-the-complete-mixed-hecke-split.md), form the bilinear sum
\[
 {\cal B}'_p(U,V)=\sum_{S}\frac{G_{b'}^p}{B_p^2}
     \left(U_{12}^{[2]}\sum_d b'_d T_d^{[2]}
              \sum_{\rm old}c_{\rm old}(V_{r_a}U_A)(V_{r_b}V_B)\right).
\]
The notation \(V_{r_b}V_B\) is the usual dilation of the second input section. The total Hodge weight of each residue summand is zero. Put
\[
 k_p=-\frac{p}{2\log_p(\gamma/\bar\gamma)},\qquad
 K'_p=\binom{(p-1)/2}{(p-2)/3}(-200)^{(p-1)/2-(p-2)/3}.
\]
The following two equalities reduce the exact test (6) to one generalized input:
\[
 \begin{split}
  \frac{kM_1}{2}
    &=-k_p\frac{c_{f'}K'_p}{d_{b'}}\,{\cal B}'_p(\Psi,G),\\
  -\frac{kM_1}{2}
    &=-k_p\frac{c_{f'}K'_p}{d_{b'}}\,{\cal B}'_p(G,\Psi),\qquad
          {\cal B}'_p(G,G)=0 .                                     \tag{8}
 \end{split}
\]
All identities in (8) are in the residue field. To see the two first signs and scales, the two weight-\(p^2+1\) inputs are respectively the full old sums of \(k_p V_{r_a}\vartheta^{p-2}P_{A,p}\,V_{r_b}g_B\) and \(k_p V_{r_a}g_A\,V_{r_b}\vartheta^{p-2}P_{B,p}\). At the required index one has \(n^{p-2}=1/n\) for unit norms and the divided theta range gives \(u(a)\) and \(u(b)\). If \(p\) divides one norm it divides both, and the differentiated factor kills it. The complete indices at \(jp^2\), after the tame operators, equal \(a_j(D')\) times the same first readings: for a good \(j\) the identity \(T_jT_d=\sum_{h\mid(j,d)}h T_{jd/h^2}\) has exactly the modular coefficients \(h^{p^2}=h\bmod p\). Good Hecke operators preserve both crossed identities. If \(j\) is divisible by an old prime the fixed shell gives zero and \(a_j(D')=0\), since reduction is additive at \(2,3,5\). If \(p\mid j\), use the spherical recursion \(a_p=0\) on the true eigenvector and the crossed identity. At the first return the sum of the \(p\) first-digit exponents is zero modulo \(p\), and every subsequent return has multiplicity \(p\). These also match \(a_{p j}(D')\bmod p=0\). For the constant input \(V_{r_a}\vartheta^{p-1}g_A\,V_{r_b}g_B\), the original basal is zero and the spherical recursion preserves the constant vanishing.

Thus the [two relative Cartier operations and proper Serre pairing](../notes/2026-12-08-both-cartier-operations-recover-the-original-newform-and-its-supersingular-scalar.md) apply to each complete input with \(D'\) throughout. The explicit \(K'_p\) is the Cartier coefficient of \(x\omega_{D'}\) in this model of \(D'\), and \(c_{f'},d_{b'}\) are the pullback and trace normalization. On \(S\), \(\vartheta^{p-2}\) on weight \(p+2\) gives \(-B_p^{p-2}\), with \(V_r B_p=r^{-1}B_p\). Removing the common \(B_p^{p-1}\) leaves exactly the two weight-two products in (8) with their indicated minus signs. For the constant input \(\vartheta^{p-1}g_A|_S=-B_p^{p-1}G_A\). This proves (8). In particular it is one complete product with a global weight-one factor, on the actual source \(D'\), whose nonzero value would prove finiteness for \(D\). Nonvanishing of that product for infinitely many primes remains to be established.

## Independent integer certificate for the new reference

The [certificate program](../scripts/certify_e5625_fixed_reference.py) also proves \(L(R_0,1)>0\) directly from the published model and conductor \(N=24300\). Write \(F(z)=\sum_{n\ge1}a_n e^{2\pi i nz}\), \(x=\exp(-2\pi/\sqrt N)\), and \(M=2500\). At each good prime it computes \(a_\ell=-\sum_{x_0\bmod\ell}(\frac{x_0^3+5625}{\ell})\), then uses the multiplicative Hecke recurrence. The bad additive factors at \(2,3,5\) are one. Hasse and multiplicativity give \(|a_n|\le d(n)\sqrt n\le2n\) for every \(n\). Thus the error in the truncated fixed-point sum \(\sum_{n\le M}a_nx^n\) is at most
\[
  2x^{M+1}\left(\frac{M+1}{1-x}+\frac{x}{(1-x)^2}\right),
\]
and that in \(2\sum_{n\le M}a_nx^n/n\) is at most \(4x^{M+1}/(1-x)\). The verified outward bounds are \(2.12224087840\,10^{-39}\) and \(1.68077442\,10^{-42}\), respectively. Machin's arctangent identity encloses \(\pi\); integer square roots enclose \(\sqrt3\) in \(2\pi/\sqrt N=\pi/(45\sqrt3)\). The exponential evaluations and both signed sums use outward integer intervals throughout.

At \(z=i/\sqrt N\), the weight-two Fricke slash gives \((F|W_N)(z)=-F(z)\). The first interval below excludes zero, so the Fricke eigenvalue is \(-1\), and the functional equation has sign \(+1\). Splitting the Mellin integral at that fixed point therefore identifies the second complete sum with \(L(R_0,1)\). The certified intervals including tails are
\[
 8.803412120348<F(i/\sqrt N)<8.803412120349,\qquad
 2.992447285264<L(R_0,1)<2.992447285265 .
\]
[Actions run 47988151675, job 147213562258](https://github.com/Rogerhu12/math-research-public/actions/runs/47988151675/job/147213562258) completed this proof. The program was committed at **a5835423b60a7f2d2a8c4fbe813ac91edf1ba1a4**, and the workflow at **0a06854fd2ef7d3f6808cabdb88ac75f4e5c77bc**. The program SHA-256 was `f88e7262e2634840fb975098f87871dd4759db9ae199970ea448b3bcf1b14996`, its interval dependency SHA-256 was `7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5`, and the 2500 Fourier coefficients had SHA-256 `20348df7a55ea4449f0ecfd66e5c19c245bdf6aeba95a31eda78512a217b17f5`. This verifies the new nonzero reference entering (5) independently of the modular-symbol central value.
