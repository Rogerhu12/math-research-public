# R1349 — 两条秩二曲线在同一定四元数球上的四阶原比值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md)。以下保留全部证明正文。

# Two rank-two curves in one fourth-order toric quotient of a fixed rank-zero newform

Let \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), and \(E_d:y^2=x^3+d\). Write
\[
 D=E_{-648},\qquad D'=E_{-200},\qquad R=E_{-45000},\qquad
 D_0=E_{81},\qquad D'_0=E_{25}.
\]
The first two curves have rank two. Both terms of a single quotient of toric norms come from the weight-two newform of \(R\) on the definite quaternion algebra of discriminant five. Its numerator uses the two original rank-two characters. Its denominator uses their two actual quadratic twists \(D_0,D'_0\), both of analytic rank zero. At the varying prime both norms use exactly the same sphere. We obtain the following two sufficient conditions at every sufficiently large \(p\equiv11,17\bmod24\). In both congruence classes \(p\) is inert in the CM field \(K\) and splits in \(\mathbf Q(\sqrt{-2})\).

* A nonzero second binomial moment modulo \(p\) of the first sphere in (8) implies that the whole usual \(p\)-primary Tate–Shafarevich groups of **both** \(D,D'\) are finite.
* A nonzero third binomial moment modulo \(p\) of the same sphere implies that at least one of the two whole usual primary groups is finite.

The full characteristic-zero criterion is the nonvanishing of any of coefficients four through seven in (2); the fourth individually suffices for both curves. The first-sphere tests include all the old coefficients. The nonzero central value of the denominator normalizes the tests. No nonvanishing at infinitely many study primes is used or proved.

## The three curves and the two matching references

Put \(s=\sqrt[3]{15}>0\) and define \(\xi(g)=(g(s)/s)^{-1}\). It is an anticyclotomic character of order three of \(K\). In the CM convention in which the Hecke character of \(E_d\) transforms inversely to the Kummer phase of a sixth root of \(d\), one has
\[
 \varphi_R\xi=\varphi_D,\qquad \varphi_R\xi^{-1}=\varphi_{D'}.
\]
Indeed \(D'/D=25/81=(s/3)^6\) and \(R/D=625/9=(s^2/3)^6\) for the short coefficients; these are explicit changes \((x,y)\mapsto (u^2x,u^3y)\). Reversing the CM type conjugates the displayed characters. The two rational quadratic twists of \(D,D'\) by \(-2\) have short coefficients \(5184,1600\), which after division by \(2^6\) give \(81,25\). Write \(q=\chi_{-8}\circ N_{K/\mathbf Q}\).

The relevant rows in [Cremona's lower-conductor BSD data](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.00000-09999) are \(972{\rm b}2\) and \(2700{\rm u}1\) with coefficients \(81,25\). In both rows \(L(1)/\Omega=1\), with \(\Omega\) the real period, Tamagawa product nine, torsion order three and analytic order of Sha one. The row \(388800{\rm o}1\) in the [upper-conductor data](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.380000-389999) is \(R\); it has \(L(1)/\Omega=6\), Tamagawa product six and trivial torsion. The rank-zero quotients in this conductor range are exact modular-symbol data as explained by [Cremona and Sutherland](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q). The original \(D\) is \(15552{\rm bq}2\), three-isogenous to \(E_{24}\), of rank two by the original two-descent data. The original \(D'\) is \(43200{\rm kl}1\), with independent points \((6,4),(9,23)\) and exact analytic rank two as in [the complete five-adic tests and rank certificate](../notes/2026-12-08-a-rank-zero-one-two-cubic-cycle-and-both-complete-five-adic-toric-projectors.md). The original \(D\) likewise has exact analytic rank two in the rigorous conductor range. All five Hasse–Weil signs are positive. For example the complete complex Rankin function of \(D/K,\xi\) has second derivative \(L''(D',1)L(R,1)\ne0\), whereas that of \(R/K,\xi\) has order four. These complex assertions identify the actual constituents; none substitutes for an anticyclotomic derivative.

## The complete signed quotient

Use the genuine BKO elliptic-unit systems and the plus values of these four curves at the indicated inert primes. Normalize Betti generators and local signed bases by transporting between each curve and its own twist. In both pairs the parameter of the change of short model is the **same** \(w=\sqrt{-2}/2\): \(w^6=-1/8\). Choose compatible complex and \(p\)-adic embeddings of the algebraic scale; \(w\in\mathbf Q_p^\times\) is a unit. For \(j:(x,y)\mapsto(w^2 x,w^3y)\), \(j^*\omega_0=w^{-1}\omega\). The Betti period scale \(\Omega_0/\Omega=w^{-1}\) is canceled by the ratio \(w\) of the local \(\delta_{\theta^{-1}}\) on the transported signed bases. This is the direct application of [BKO (2.5), (2.9) and Lemma 3.14](https://doi.org/10.1017/S147474802300021X), in exactly the convention verified in [the original complete ratio](R1284-the-real-cubic-cup-quotient-and-rational-character-traces-at-all-precisions.md). In a different common choice of generators the corresponding ratios are multiplied by Iwasawa units; we use the transported generators to state the finite equalities. Their complex periods need not both be the positive real periods of the displayed minimal models.

Write \(\Lambda=\mathcal O_{K,p}[[\Gamma]]\), \(t=\gamma-1\) for a generator of the anticyclotomic group, \(\iota(\gamma)=\gamma^{-1}\), and
\[
 X={\mathscr L_D\over\mathscr L_{D_0}},\qquad
 Y={\mathscr L_{D'}\over\mathscr L_{D'_0}},\qquad H=X\,\iota Y .
 \tag{1}
\]
By the proof of BKO Corollary 4.11(i) each denominator is a unit for all sufficiently large good inert \(p\), separately for the rank-zero curves \(D_0,D'_0\). These are the same supersingular plus branch as the corresponding target. The actual interpolation points used here have exact order \(p^n\) with \(n\) **odd and positive**, local conductor \(p^{n+1}\); the first is \(n=1\), of conductor \(p^2\). The augmentation unit of the reference is supplied by the rank-zero theorem; we do not replace this first nontrivial character by a conductor-\(p\) character. The two independent rational points on each target and the signed-control inclusion give \(X,Y\in t^2\Lambda\). More generally the \(t\)-order bounds from above the corank of the **usual** Selmer group over \(\mathbf Q\), by the [complementary signed control and main conjecture](../notes/2026-12-07-the-two-e24-signed-systems-over-one-fixed-pure-cubic-field.md). If a target's whole usual primary group is infinite, cofiniteness gives positive additional corank. The [Dokchitser–Dokchitser parity theorem](https://annals.math.princeton.edu/2010/172-1/p11) and its positive global sign raise the corank to at least four. Thus, with \(H\in t^4\Lambda\),
\[
 \begin{split}
 [t^4]H&=[t^2]X\,[t^2]Y,\\
 \Sha(D)[p^\infty],\ \Sha(D')[p^\infty]\ \text{both infinite}
    &\ \Longrightarrow\ H\in t^8\Lambda .
 \end{split}                                                       \tag{2}
\]
Here inversion preserves a quadratic leading coefficient. Consequently a nonzero fourth coefficient suffices for both usual groups; a nonzero coefficient through the seventh suffices for at least one. The implication uses nonzero values in characteristic zero at any integral depth.

Write \(S_C(\theta)=L_K(\varphi_C\theta,1)\), with primitive local factors. The complex conjugate appearing in BKO gives the same value because conjugating ideals sends \(\varphi_C\theta\) to its complex conjugate. In each of \(D,D_0\) the bad support is exactly \(2,3\), and in each of \(D',D'_0\) it is \(2,3,5\). All four wild characters here are ramified at \(p\). Thus passing from BKO's local depletion to the primitive ratio preserves each ratio; if a uniform old modulus is chosen, the two good factors at \(5\) in the first ratio cancel, since the local quadratic norm character is trivial. Automorphic induction, including its second conjugate Hecke factor, gives at **every** matching \(\theta\)
\[
 H(\theta)=
 {S_D(\theta) S_{D'}(\theta^{-1})\over
  S_{D_0}(\theta) S_{D'_0}(\theta^{-1})}
 =
 {L(1,\pi_{R,K}\otimes\xi\theta)\over
  L(1,\pi_{R,K}\otimes\xi q\theta)} .                              \tag{3}
\]
In (3) the parameter one denotes the classical weight-two center. The denominator is nonzero also at the matched finite characters by the two signed units and the nonzero local interpolation factors. Unlike comparing separate analytic central derivatives, this is the actual single function \(H\) in (1).

## The same local packets and both actual dyadic eigenlines

At five the parameter of \(\pi_R\) is the tame regular induction from the unramified quadratic field. Its residue character \(\lambda\) is a primitive cubic character of \(\mathbf F_{25}^\times/\mathbf F_5^\times\), up to conjugation; relative to \(E_{-72}\) the twist factor on the short coefficient is \(5^4\). The character \(\xi_5\) is also primitive cubic; the \(3\)-factor of \(15\) is a cube in \(\mathbf Q_5\). The quadratic \(q_5\) is trivial on \(K_5^\times\), since the unramified quadratic character of \(\mathbf Q_5^\times\) is trivial on norms from \(K_5\). Thus the two local torus characters are the **same** at five. In the split algebra the cuspidal finite type restricts to the regular representation of the nonsplit quotient torus of order six minus \(\lambda,\lambda^{-1}\). Neither cubic character occurs. In every other Bruhat–Tits shell the unit torus stabilizer contains the full unipotent residue group on the local type and the character of conductor one is trivial on that stabilizer. Cuspidality therefore excludes its occurrence on those shells too, as in [the complete local projector](../notes/2026-12-08-a-rank-zero-one-two-cubic-cycle-and-both-complete-five-adic-toric-projectors.md). The local multiplicity-one dichotomy puts **both** test lines in the division algebra at five. Explicitly the depth-zero division representation induced from \(K_5^\times(1+\mathfrak P)\), with a compatible central extension, restricts on \(\mathcal O_{\rm div}^\times\) to the sum of \(\lambda,\lambda^{-1}\) pulled back under its residue map. This is the [depth-zero Jacquet–Langlands model](https://math.stanford.edu/~conrad/JLseminar/Notes/L20.pdf). The chosen right test line has character \(\tau_5=\xi_5^{-1}\) in the period convention \(\int f(xu)\xi(u)\,du\). Hence every local unit, and not merely the old torus, acts on it by \(\tau_5\) of its residue.

At two \(\xi_2\) is trivial because \(15\) is a cube in \(\mathbf Q_2\). The local representation of \(R\) is \(\pi_0\otimes(\chi_{-8}\circ\det)\), where \(\pi_0=\mathrm{c\!-\!Ind}_{J}^{\mathrm{GL}_2(\mathbf Q_2)}\operatorname{sgn}\), \(J=\mathbf Q_2^\times\mathrm{GL}_2(\mathbf Z_2)\), with sign on \(\mathrm{GL}_2(\mathbf F_2)\) and trivial central extension. Indeed \(R/(-8)=5625=75^2\) as short coefficients and \(75\) is a \(2\)-adic cube. The local model is therefore the one in [R1297](R1297-one-constant-weight-ordinary-tangent-on-the-native-dyadic-annulus.md). Put \(T_2=\mathcal O_{K,2}^\times/\mathbf Z_2^\times\), \(h=\mathrm{diag}(1,4)\) in the basis \(1,\omega\). In the untwisted model the base vector \(v\) at \(J\) has trivial torus character. The vector \(v'\) with value \(\operatorname{sgn}(j)q(t)\) at \(jht\) and zero off \(JhT_2\) has character \(q\) on the six vertices of radius two. In the notation \(t=a+4b\omega\) of that proof the compatibility is \(\operatorname{sgn}(hth^{-1}\bmod2)=(-1)^b=\chi_{-8}(Nt)\) on the stabilizer. After twisting back, \(v\) gives the reference \(\xi q\) line and \(v'\) the target \(\xi\) line. With \(v(1)=v'(h)=1\) the full compact projection with Haar probability is
\[
                   v'=6P_{T_2}^{\rm triv}\,\pi_{R,2}(h^{-1})v .
 \tag{4}
\]
Indeed the translated vector is supported at the single vertex \(Jh\), its value at \(h\) is one, \(\chi_{-8}(\det h)=1\), and the stabilizer of this vertex has Haar mass \(1/6\). The six entries all survive the defining average with precisely the stated signs. Thus both lines are in the split algebra at two.

At three \(q_3=1\) since \(-2\) is a square in \(\mathbf Q_3\). At every finite prime other than \(2,3,5,p\) the data are unramified and use the split algebra. At \(p\) the representation is unramified principal series and can only occur on the split side. The sign of the central Rankin product is positive at the basal character for **each** of the two rows by its two elliptic signs. At infinity the holomorphic weight-two period against a finite torus character is on the definite side. The Tunnell–Saito criterion, equivalently the product of its local Rankin signs, now puts three on the split side also, since five and infinity are already the two division places. In this argument the local epsilon is the Rankin epsilon over \(\mathbf Q_v\), with the induction factor when expressed in terms of base-change epsilon over \(K_v\). The wild anticyclotomic character is trivial on the old unit tori and at the ramified uniformizer \(\delta\) over three: its unramified value there has odd order and \(\delta^2\) is rational. At inert five the local quotient is compact modulo the rational center. Thus the old projections, including the full local torus at three, are unchanged at all these wild conductors; the varying good-prime test below gives the same local sign. We use exactly one representation on \(B_{5,\infty}\), including its component at three, for numerator and denominator.

Choose the same algebraic nonzero local test vector at three and the same one at five, with the specified character in each case, and use (4) at two. Take spherical vectors at other finite primes. Such algebraic tests exist in the rational newform's fixed-level eigenspace after scalar extension to \(K\), since finite averages for the cubic character are defined over \(K\), smoothness and local toric multiplicity one give a nonzero line, and strong multiplicity one isolates the same rational Hecke packet. Equivalently choose the reference vector first, with all its old projections. The nonzero central value \(L(D_0,1)L(D'_0,1)\) and the test-vector form of Waldspurger ensure its global basal period \(P_0\ne0\). Equation (4), applied in the two-component only, gives the desired global test for the other character; the nonzero local projection and the restricted tensor product ensure this is a nonzero vector, even though its basal global period is zero. The two norms are normalized in the same algebraic automorphic realization.

## Finite toric sums and the fourth-order test

Set \(m=n+1\) even. At \(p\) let \(W_{\psi,m}(\theta)\) be the primitive finite toric sum on the sphere of radius \(m\), against \(\theta\), for \(\psi=\xi,\xi q\), with these old tests and the full old torus integral. Use counting measure on the sphere and the same fixed old volumes throughout. The unramified torus is transitive on this sphere of \(p^{m-1}(p+1)\) vertices. In the normalized local matrix coefficient \(\phi\), \(a_p(R)=0\) gives \(\phi(0)=1,\ \phi(2)=-1/p\). On the last stabilizer coset layer the distance is two, and outside it each full coset integral of the primitive character is zero. The Haar-probability local toric integral is therefore \(p^{-m}\). In the normalized Waldspurger factor the spherical Euler quotient is \((1+1/p)^{-2}\), precisely as in [the original unramified computation](R1292-the-two-toric-packets-and-one-algebraic-logarithm-on-all-native-quaternion-spheres.md). The square of the counting-measure correction is \(p^{2m-2}(p+1)^2\), so that \(|W_{\psi,m}(\theta)|^2=c_\psi p^m L(1,\pi_{R,K}\otimes\psi\theta)\). Here absolute square means the algebraic product with complex conjugation after choosing the fixed Betti normalization. At the other places \(\theta\)'s unramified values at split good primes contribute the standard local Euler factors. All the fixed bad comparisons were already made above. The ratio \(c_\xi/c_{\xi q}\) is a fixed nonzero algebraic number, a unit away from a finite set. Indeed the adjoint value and global periods cancel on the *same* automorphic representation, both definite norms are finite algebraic sums after common volume normalization, and the two sets of fixed local integrals are nonzero algebraic scalars. This is the same ratio normalization as [Cai–Shu–Tian, §1C and (2-1)](https://doi.org/10.2140/ant.2014.8.2523). Therefore
\[
 H(\theta)={c_{\xi q}\over c_\xi}\,
       {W_{\xi,m}(\theta)\overline{W_{\xi,m}(\theta)}
        \over W_{\xi q,m}(\theta)\overline{W_{\xi q,m}(\theta)}} .
 \tag{5}
\]
If a fixed-volume convention introduces an extra algebraic scalar in both absolute squares it cancels. The finite sums themselves are over \(K(\mu_{p^n})\) after the choices above. At an inert \(p\), this field has a unique place over \(p\), the compositum of the unramified quadratic completion with the totally ramified cyclotomic field. Complex conjugation thus preserves the valuation of each sum.

At the first layer \(m=2\) the reference \(W_{\xi q,2}(\theta)\) is an integral unit outside the same sort of finite excluded set. In fact reduction modulo \(\zeta_p-1\) changes the wild character to one and the actual sphere sum at one acts on the spherical vector by \(a_{p^2}-1=-p-1\). Thus its reduction is that of \((-p-1)P_0\), where \(P_0\) is the fixed nonzero algebraic period just obtained, in compatible old-volume units. The target sphere has zero sum at one because its basal period is zero. Let \(i(u)\in\{0,\ldots,p-1\}\) represent its first anticyclotomic exponent and \(c_u\in K\) its full old coefficient. Clear all fixed denominators prime to the varying sufficiently large \(p\). With \(z=\zeta_p-1\) and \(v_z(z)=1\),
\[
 M_j=\sum_u\binom{i(u)}j c_u,\qquad
 W_{\xi,2}(\theta)=\sum_{j=0}^{p-1}M_j z^j,\qquad
 v_z(H(\theta))=2v_z(W_{\xi,2}(\theta)).
 \tag{6}
\]
The last equality uses (5) and the unit reference; it holds also with \(+\infty\) allowed. Since \(v_z(p)=p-1\) and the coefficients lie in the unramified \(K_p\), for \(p>7\) the moments of degree at most three read successive \(z\)-adic digits modulo \(p\) whenever preceding ones vanish modulo \(p\). The constant \(M_0=0\) exactly, \(M_1=0\bmod p\) unconditionally by \(t^4\mid H\). If \(M_2\ne0\bmod p\), (6) gives valuation four, which forces \([t^4]H\ne0\). If \(M_3\ne0\bmod p\), the valuation in (6) is at most six, contradicting \(H\in t^8\Lambda\). These are the two asserted whole-group tests. At arbitrary odd \(n\) the exact quotient (5) remains valid, with the actual denominator at that layer; its first-layer unit argument is not being applied at higher layers.

## One integral quaternion sphere for both original rows

We spell out the finite coordinates in (6), so that the two high-rank functions are kept in the numerator even after reducing modulo \(p\). Use the presentation \(B_{5,\infty}=K+Kj,\ j^2=-5,\ jc=\bar c\,j\). At five the valuation of \(-5\) is odd in an unramified quadratic norm test, and the algebra is definite at infinity. Put
\[
 u=\delta^{-1}(1+j),\qquad \mathcal R=\mathcal O_K+\mathcal O_Ku .
\]
It is an order because \(u^2=-2\) and \(uc=\bar c\,u+(c-\bar c)/\delta\). The trace form gives reduced discriminant \(15\) for \(\mathcal O_K+\mathcal O_Kj\); the displayed enlargement has index three, hence reduced discriminant five. This proves maximality and excludes any other ramification. If \(x+yu\) has norm one, \(N(\delta x+y)+5Ny=3\) forces \(y=0,\ x\in\mu_6\). This unit group contributes the complete Eichler mass \((5-1)/12=1/3\), so the right ideal class number is one. See [Voight, Theorem 25.3.15](https://jvoight.github.io/quat-book.pdf).

With \(m=n+1\) the full primitive sphere of radius \(m\) is given by
\[
 a,b\in\mathcal O_K,\quad a\equiv b\bmod\delta,\quad
 Na+5Nb=3p^m,\quad p\nmid ab,\qquad
 \alpha=\delta^{-1}(a+bj) .                                        \tag{7}
\]
Take all such pairs modulo the single simultaneous left action of \(\mu_6\). Indeed a right ideal attached to a vertex has norm \(p^m\), is locally maximal elsewhere, and has elementary divisors \(1,p^m\) at \(p\). It has a norm-\(p^m\) generator by class number one, unique up to right units; its adjugate is \(\alpha\), unique up to left units. Conversely (7) precisely tests this primitive elementary divisor condition, since the norm equation at the inert prime makes \(p\mid a\) equivalent to \(p\mid b\). The old evaluation is at \(\alpha/p^m\), equivalent to \(\alpha\) for the trivial central character, just as in the column convention of R1292.

Denote the two fixed old functions by \(c_\psi(a,b)\). More explicitly, start with the two specified automorphic vectors, use the class-number-one compact old-unit torus sum against \(\psi\), and evaluate at the old components of \(\alpha\). This is the finite old evaluation after using the global ideal generator in the toric period. At five the test transforms on **all** division-algebra units by \(\tau_5\). The old torus sum at five, including its character, therefore removes precisely the torus argument and contributes the factor \(\tau_5(a/\delta\bmod5)\) at \(\alpha\), in the above right-translation convention. Indeed \(j\) lies in the radical at five and the reduction is \(a/\delta\in\mathbf F_{25}^\times\); \(\tau_5\) is central-trivial. Both rows have this exact same factor. The remaining coefficient is the complete fixed-level evaluation at two and three with their respective toric characters and actual vectors (4). We retain that entire factor. It is locally constant at a fixed tame level, \(K\)-valued, and the final product is invariant under simultaneous left \(\mu_6\). Changing all reciprocity conventions conjugates the cubic phases and replaces both wild characters accordingly.

Choose a local unit \(\lambda_p\) of norm \(-5\) in \(K_p\) with \(\lambda_p/\bar\lambda_p\) Teichmüller. For existence first lift a residue norm preimage of \(-5\) multiplicatively and then multiply by the rational principal-unit square root of the remaining factor of \(-5\). In particular the full norm \(-5\) is kept; the unit \(\lambda_p\) itself need not be a root of unity. Realize \(j(z)=\lambda_p\bar z\). The Smith kernel of \(\alpha\) gives \(\bar z/z=-a/(\lambda_p b)\bmod p^m\). Use an element \(\gamma\in\mathcal O_{K,p}^\times\) projecting to a generator of the pro-\(p\) local quotient. The ratio of a line generator to its conjugate and the \(p\)-adic logarithm give
\[
 i(a,b)\equiv -{\log_p(a\bar b/(\bar a b))\over
                          2\log_p(\gamma/\bar\gamma)}
                      \pmod {p^{m-1}} .
\]
Indeed dividing the kernel equation by its conjugate doubles the trace-zero logarithm and removes the Teichmüller factor. The denominator logarithm generates the trace-zero line of \(p\mathcal O_{K,p}\) over \(\mathbf Z_p\). This handles the actual primitive lattice, including both coordinates. In (6) we may consequently use
\[
 M_j={1\over6}\sum_{(7),~m=2}
        c_\xi(a,b)\binom{i(a,b)}j
                  \pmod p,\qquad 0\le j\le3,                        \tag{8}
\]
where this sum is now over all pairs before dividing by six. For an integral coefficient version set
\[
 T_p(a,b)=\frac{(a\bar b)^{p+1}-(\bar a b)^{p+1}}p
                        (Na\,Nb)^{p-2}\ \in\mathcal O_{K,p}.
\]
Frobenius at the inert prime is conjugation, so the numerator before division by \(p\) is divisible by \(p\) termwise. Since \(p\nmid ab\), we have \(T_p(a,b)\equiv \log_p(a\bar b/(\bar a b))/p\bmod p\). This follows by raising that norm-one number to \(p+1\) and reducing the reciprocal of \((\bar a b)^{p+1}\) modulo \(p\). Thus \(i(a,b)\) in (8) equals a single nonzero scalar times \(T_p(a,b)\bmod p\), with the scalar independent of \((a,b)\). As \(M_0,M_1\) already vanish modulo \(p\), the second test is equivalently the nonvanishing of the full \(c_\xi\)-weighted sum of \(T_p^2\). If this second sum vanishes the third test is equivalently that for the full sum of \(T_p^3\). Nonvanishing of either raw moment suffices for at least one of the two fixed curves. These formulas give a genuine higher-order angle on one rank-zero Hecke eigenspace with a unit reference. A proof that either full weighted moment is nonzero for infinitely many \(p\), or that (2) detects infinitely many \(p\) at greater integral depth, is still required.
