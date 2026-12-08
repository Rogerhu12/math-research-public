# R1406 — 第三固定秩二曲线的完整原旧行与三角正型比较

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md)。以下保留全部证明正文。

# The two positive binary axes for the rank-two curves with coefficients minus 200 and 225

Put \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3,\ \omega=(-1+\delta)/2\), and \(E_d:y^2=x^3+d\). We give the complete scalar-five theta row of the rational rank-two curve \(E_{225}\) and identify its entire physical axis in a binary comparison with the two earlier curves \(E_{-648},E_{-200}\). All the Hecke characters are taken in the same CM type. The new positive definite comparison uses the input \(E_{-648}\boxtimes E_{324}\). Its two output axes give, separately, the entire \(E_{-200}\)-row and the entire \(E_{225}\)-row, times nonzero rank-zero central masses. The changes of variable on the two axes are explicitly \(\delta\) and 2.

The convention for the physical functions is the positive Hermite convention of [the original binary comparison](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md). In particular \(\mathcal T_T^d\) is reduced translation of a degree-\(d\) section on the equianharmonic curve \(E_1\). On the new side write \(F_d\) for the entire Hermite series with the scalar-five finite row belonging to \(E_d\). Let \(c_*\) be the scalar called \(c_*\) in [the original five-adic row](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md), so \(F_d(c_*z)\) has degree 480 on the indicated common period lattice before descent whenever all periods of that lattice are available. Equivalently 480 is the curvature degree in this coordinate independently of the individual multipliers. Put
\[
 h_d(z)=F_d(c_*z/2)\quad(d=-200,-20000),\qquad
 a_d(z)=F_d(c_*\delta z/4)\quad(d=225,22500).
\]
These are actual sections of degrees 120 and 90, respectively; the verification below keeps the individual finite characters. On the original side use the physical degree-72 model for both \(f=f_{-648}\) and \(g=f_{324}\), including their original Hermite normalization on that same cover. With
\[
  q(T)=\tfrac16{\bf1}_{E[\delta]}(T)-\tfrac1{18}{\bf1}_{E[\delta^3]}(T),
\]
there are fixed nonzero algebraic normalization factors \(C_A,C_B\) for which
\[
\begin{split}
 &\mathcal A_{6,6}\sum_{T\in E[\delta^3]}q(T)
   (\mathcal T_T^{72} f)(z+2w)(\mathcal T_{-2T}^{72}g)(-2z+w)\\
 &\hspace{12mm}= C_A h_{-20000}(\delta z)a_{225}(2w)
                + C_B h_{-200}(\delta z)a_{22500}(2w).                 \tag{1}
\end{split}
\]
Here \(\mathcal A_{6,6}\) averages the rotations independently in the two new archimedean variables. The constants are fixed with the algebraic finite Schwartz vectors and with one common positive Gaussian normalization. Rescaling individual theta functions changes the two constants by the corresponding inverse factors. The exact overlaps below specify a choice without separate period rescalings.

The verified Mordell–Weil rank of \(E_{225}\) is two. Two independent points are \((-6,3),(6,21)\); the curve has rational three-torsion. Its conductor is \(24300\), its label is \(24300\mathrm{x}1\), and its global sign is positive. The three auxiliary curves \(E_{324},E_{-20000},E_{22500}\) have positive sign, exact algebraic rank zero and nonzero primitive central values. The independent certificates and normalizations are given at the end. Thus \(a_{225}(0)=h_{-200}(0)=0\), whereas \(h_{-20000}(0)a_{22500}(0)\ne0\). In particular the two separate specializations of (1) are
\[
\begin{split}
 C_B a_{22500}(0)h_{-200}(\delta z)
  &=\sum_T q(T)\,(\mathcal T_T^{72} f)(z)(\mathcal T_{-2T}^{72}g)(-2z),\\
 C_A h_{-20000}(0)a_{225}(2z)
  &=\sum_T q(T)\,(\mathcal T_T^{72} f)(2z)(\mathcal T_{-2T}^{72}g)(z).       \tag{2}
\end{split}
\]
The sums are already rotation invariant since the individual complete old rows are rotation invariant and \(q\) is invariant. The first formula retains the sign of the second argument of its translated old function.

## The finite input and the local cubic at three

Write \(E_{t^2}\) for a cubic twist of \(E_1\) with rational parameter \(t\). Passing from \(E_{81}\) to \(E_{324}\) changes \(t=9\) to \(t=18\), with relative Kummer parameter 2. For the two output products the rational cubic parameters, omitting the original quadratic factor \(-8\) on the first coordinate, are \((50,15)\) and \((5,150)\), respectively. Their common product divided by \(9\cdot18\) is \((5/3)^3\), exactly the change permitted by the scalar-five similitude. The two output pairs differ by inverse twists with parameter 10; \(10\in1+9\mathbf Z_3\) is a cube locally at 3. Their two complete local pairs at this prime must therefore agree. We compute both of them from the input.

Keep \(w_0=\delta/9,\ \mathcal L=\delta^{-1}\mathcal O_{K,3},\
 f_s^{(\alpha)}=D_{-s}^{(\alpha)}{\bf1}_{(1/3)\mathbf Z_3}\) as in the original calculation. At 3 the scalar-one input is
\[
        \left(\sum_{g_1\in\mu_6}f_{w_0g_1}^{(1)}\right)
               \boxtimes
        \left(\sum_{g_2\in\mu_6}\epsilon(g_2)f_{w_0g_2}^{(1)}\right),
       \qquad \epsilon(\omega)=\omega^2,\quad \epsilon(-1)=1.           \tag{3}
\]
Here the original conductor-four row for \(E_{-648}\) is unchanged. To verify the second character, at 2 the cubic change by 2 has the same local class as 10, since 5 is a cube in \(\mathbf Q_2^\times\). Its torus line is the nontrivial cubic in the original dyadic vacuum block. In the notation of the [two complementary projections](../notes/2026-12-08-the-complementary-three-adic-projector-and-its-two-rank-zero-cubic-products.md), that line has eigenvalue \(\omega\) before changing the splitting. Equivalently the Hecke splitting ratio at 2 has value \(\omega\) on the unit \(\omega\), since the lattice change at \(\omega\) is its value at \(3\omega^2\). By the principal idele the same Hecke ratio at 3 takes \(\omega^2\) on \(\omega\). Its lattice change at \(\delta(\omega-1)=3\omega^2\) is \(\omega\). The high row therefore uses the inverse factor \(\omega^2\) as in (3). The relative cubic is trivial on rational units and on \(\delta\) (its square there is one); it leaves the sign on \(-1\) unchanged. Its local conductor at 3 divides \(\delta^2\): locally 2 has the same rational cube class as \(1/5\), since 10 is a cube, and the cubic splitting change by 5 in the original scalar-five test has conductor at most two. In particular the deep conductor-four test on \(G_2/G_4\) is unchanged. Yang's lattice criterion uses the same leading norm \(Nw_0=1/27\), so (3) uses the same centers, not merely abstractly isomorphic six-dimensional spaces. See [Yang, Propositions 1.2 and 1.6](https://people.math.wisc.edu/~tonghaiyang/rank.pdf).

In the new first variable apply the original low odd projector
\(\Pi_3=(\frac13\sum_{e=0,\pm1}D_{4e}^{(5)})(1-\mathcal P_1)/2\).
For first low index \(-e/3,\ e=\pm1\), and second high index \(w_0 k\), the old pair is determined by
\[
   (g_1,g_2)\equiv(e\delta+2k,-2e\delta+k)\pmod {3\mathcal O_{K,3}}.
\]
At \(k=1,e=1\) it is \((-\omega,\omega^2)\), and at \(e=-1\) it is the conjugate pair. The old half-cocycle phases are respectively \(\psi_3(1/6)=\omega\) and \(\psi_3(-1/6)=\omega^2\). They must now be multiplied by \(\epsilon(\omega^2)=\omega\) and \(\epsilon(\omega)=\omega^2\). The odd difference is therefore
\[
                     \omega^2-\omega\ne0.                            \tag{4}
\]
Under \(k\mapsto\omega k\) each original half-cocycle gains \(\omega^2\), while \(\epsilon(g_2)\) gains another \(\omega^2\); the complete high coefficient gains \(\omega\). Under \(k\mapsto-k\) the odd pair changes sign, with no extra sign from \(\epsilon\). In the original lattice bases and with their common vacuum norm, the resulting two factors are
\[
      \sum_{e=\pm1} e f_{-e/3}^{(5)}
        \quad\boxtimes\quad
      \sum_{k\in\mu_6}\gamma(k)f_{w_0k}^{(5)},\qquad
      \gamma(\omega)=\omega,\quad\gamma(-1)=-1 .
                                                                        \tag{5}
\]
The projection coefficient is \((\omega^2-\omega)/2\), since the squared norm of the low difference is twice the common single-center norm. The signed high line in (5) is distinct from the \(E_{5625}\) line, which has \(\gamma(\omega)=\omega^2\).

Independently, \(E_{225}\) has conductor \(3\cdot90^2\). Its CM conductor is \((90)\): prime-to-\(2,3,5\) it is good, the fifth-place exponent is one in the inert quadratic extension, the dyadic factor agrees with \(E_{25}\), and the third-place conductor has exponent four in \(\delta\). Equivalently the known character of \(E_{5625}\) changes at 3 by the cubic of \(15/75=1/5\), of conductor at most two; its deep conductor-four character is preserved. At 2 the parameter 15 is a local cube, as is 5; at 5 its valuation is one, giving the same cubic as \(E_{25}\); the factor 3 in \(15/5\) gives an unramified change there. Its Hecke splitting at 3 has value \(\omega\) on \(\omega\), using the dyadic value \(\omega\), the fifth-place value \(\omega^2\), and the infinity value \(\bar\omega\). It has value \(i\) on \(\delta\), as for \(E_{5625}\), since the relative cubic evaluates trivially there. Its vacuum lattice character at \(\omega\) is \(\chi_3(3\omega^2)=\omega^2\), and its value at \(-1\) is \(-1\). The inverse character in the conductor-four orbit is thus exactly (5). There is no global-sign argument standing in for its high vector.

## The two independent contractions at 2 and 5

Use the dyadic functions \(e_0=(-1)^t{\bf1}_{\mathbf Z_2},\ e_1={\bf1}_{1/2+\mathbf Z_2}\), and \(c=(1+\sqrt3)/\sqrt2\). In scalar one the old dyadic vacuum basis is \(u_+=e_0+ce_1,\ v_+=ce_0-e_1\); in scalar five it is \(u=e_0-ce_1,\ v=ce_0+e_1\). The latter two have eigenvalues \(1,\omega\) at \(\omega\) in the \(E_{25}\)-splitting. In scalar one the new input second vacuum is \(v_+\), since its relative cubic character is the one of the \(t=10\) line above. Conjugation of the residual Fourier matrices by \(\operatorname{diag}(1,-1)\) on passing from scalar one to five gives these same assignments.

In more detail, for any one-variable dyadic vacuum vectors \(a e_0+b e_1,\ a'e_0+b'e_1\), their tensor pulled back by \(M\) is \((a e_0-b e_1)\boxtimes(a'e_0-b'e_1)\). Check the four integral or half-integral cosets: on a mixed coset the integral coordinate receives the sign from adding twice the half-integral coordinate, and on the two unmixed cosets the total sign stays fixed. The original high \(-8\) character on the first coordinate then gives, in the transported wave,
\[
       \tfrac12\sum_{g_1\in\mu_6}D_{g_1/2}u\ \boxtimes\ D_{g_1}v
\]
as in the original comparison, since the differences between \(g_1/10,g_1/5\) and \(g_1/2,g_1\) lie in \(2\mathcal O_2\) and are parallel to the shifts. The two true projections of \(D_1v\) on \(u,v\) have coefficients \(2c/(1+c^2)\) and \((c^2-1)/(1+c^2)\), respectively: \(D_1v=ce_0-e_1\). For each choice of the second line, define its first wave by projecting term by term in this formula and dividing by the indicated coefficient. The first-coordinate sign-paired summands \(g_1\bmod\{\pm1\}\) belong to distinct orthogonal high cells. Neither resulting wave is zero. The full norm-one torus on the first wave is determined by simultaneous covariance of the input, including its ramified quadratic and its total nontrivial dyadic cubic. Thus in the first case the first wave has the relative cubic and the second does not; in the second case the first wave is the ordinary \(-8\) high line and the second has the relative cubic. Both waves in each pair are even. The principal subgroup in the second vacuum acts trivially.

At 5 the original two unit balls still pull back to \({\bf1}_{i+2j=0}\) on \(\mathbf F_5^2\) where \(i,j\) are the residues of \(5t_1,5t_2\). The odd signs in (5), the even dyadic factors and rational sign change in each new variable retain the odd-odd part here. Denote by \(v_5\) the real \(E_{25}\) vector, given by the actual finite Weil matrix, with \(v_5(1)=1\), and by \(Jv_5(i)=v_5(2i)\) its opposite cubic. Then
\[
 \langle{\bf1}_{i+2j=0},Jv_5\otimes v_5\rangle
        =\sum_jv_5(j)^2,\qquad
 \langle{\bf1}_{i+2j=0},v_5\otimes Jv_5\rangle
        =-\sum_jv_5(j)^2 .
\]
These are the only partners by simultaneous torus covariance; the entire odd subspace consists of the two different cubic lines. The true compact subgroup, including the principal units, is used. With \(\|v_5\|^2=\sum_j v_5(j)^2\), the projection constants are \(1/\|v_5\|^2,-1/\|v_5\|^2\) in the displayed unnormalized vectors. This formula is unchanged by a common Haar factor on the finite chart. The good prime factors remain spherical. At good split primes a change of the unramified splitting and its matching torus character leaves the same spherical vector.

For a more invariant check of the labels, the first low three-adic line is the \(E_{25}\) line. If the first-coordinate cubic parameter has 2- and 5-exponents \(a_1,c_1\), its unit at 3 has the \(E_{25}\) class exactly when \(c_1=a_1+1\bmod3\), since 2 and 5 have opposite classes modulo \(\pm1\bmod9\). The total 2-exponent is one and the total 5-exponent is zero modulo 3. When the second dyadic line is \(u\), the first parameter is \(50=2\cdot5^2\) and the second \(15=3\cdot5\). When it is \(v\), the first is 5 and the second \(150=2\cdot3\cdot5^2\). The relative quadratic \(-8\) is only in the first coordinate. In each case the splitting just identified realizes the three-adic and dyadic projectors, and its five-adic cubic is then uniquely selected by the principal rational \(\omega\) for each angular degree divisible by six. The simultaneous torus character of the product is unchanged. This proves the two stated global labels \(A=(-20000,225), B=(-200,22500)\) with the indicated order of all old lines. In the preceding normalizations the constants \(C_A,C_B\) are the common coefficient in (4) divided by two, times respectively the two indicated dyadic coefficients and the signed five-adic projection constants. The powers, phases and norms at infinity have not been independently adjusted between the two pairs.

## The common physical line and the original trace

At 2 the low vacuum in each second factor is fixed by \(D_{2\mathcal O_2}\); at 3 its high row is fixed by \(D_{\delta\mathcal O_3}\); at 5 its finite row is fixed by \(D_{\mathcal O_5}\). For instance at 3 the pairing of a member of \(\delta\mathcal O_3\) with any \(w_0 k\) has integral trace character. At good places use the integral Weyl invariance. All \(D_{2\delta\mathcal O_K}\) therefore fix the original wave. On \(F_d(c_*z)\) a rational shift \(v_0\) gives the reduced shift \(-\bar v_0\Omega/8\), with its exponential factor fixed by the rational Weyl product. It follows that \(a_d(z)=F_d(c_*\delta z/4)\) descends to the original \(E_1\) lattice with degree \(480\cdot3/16=90\), for \(d=225,22500\). Any flat character of this even-degree line fixed by both \(-1,\omega\) is trivial, since their fixed subgroups in the dual elliptic curve have relatively prime orders. The same reasoning for the first factors, using invariance at 2 by \(4\mathcal O_2\) and at 3 by \(\mathcal O_3\), gives their degree 120 in the variable \(c_*z/2\). The entire sections themselves are nonzero: choose simultaneously a nonzero local coefficient in each of the finite waves by CRT; their product is even, and the resulting discrete Fourier expansion in the imaginary Hermite variable has a nonzero frequency coefficient. A zero central value says only that the zeroth derivative vanishes. On the two physical axes one has the actual equality of polarizations \(120N\delta=90N2=360\).

The operative projector before rational angular averaging is only \(\Pi_3\). Its Weyl expression on the support plus the parity difference equals the difference of the two averages over \(E[\delta]\) and \(E[\delta^3]\) with weights \(1/6,1/18\); this is (6)–(8) of the original binary comparison. All steps also hold for the present input: the second dyadic vacuum has the same \(2\mathcal O_2\)-invariance, both third-place waves have the same actual level and all fifth-place invariances are unchanged. The rational lifts of the Weyl operations and their half-products are therefore identical, including the shifts \((T,-2T)\) in the old frame. Equivalently projectivity introduces no new phase on choosing a period representative, since \(72/9\) is even. This proves (1), not just an equality between selected local matrix coefficients. Specializing the variables gives (2) by the genuine four central masses.

## The usual primary group for the third curve

For \(C=E_{225},R_0=E_{5625}\) use the primitive diagonal central value
\[
 H_C(m)=6m!(2\pi/\sqrt3)^m
         (90/\Omega_C)^{2m+1}N(90)^{-m}
         L_K(\varphi_C^{\,2m+1},m+1),\quad 6\mid m,
\]
where \(\Omega_C\mathcal O_K\) is the period lattice for the Néron frame away from the fixed bad primes. For every sufficiently large inert prime \(p\), the two global Tate characters differ by the finite cubic for the ratio \(225/5625=1/25\). Its sixth root is \(1/\sqrt[3]{5}\in\mathbf Q_p^\times\), an actual unit since cubing is bijective on \(\mathbf Z_p^\times\) for \(p\equiv2\bmod3,\ p>5\). The curves are consequently CM-isomorphic integrally even over \(\mathbf Q_p\). Their common Frobenius-square uniformizer is \(-p\), and the same Lubin–Tate group, integral signed generator \(v_+\), primitive conductor 90 and same elliptic-unit smoothing can be used on the two sides. The characters
\(\nu_m=(\rho_C/\bar\rho_C)^m\), \(m\in(p+1)\mathbf Z_{>0}\), agree. Their values at a generator of the anticyclotomic group satisfy \(v_p(\nu_m(\gamma)-1)=1+v_p(m)\).

These verify all curve-dependent inputs of [the original signed specialization](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md): the two ray traces have the same unramified norm eigenvalue, the same base Euler and factorial, and the fixed conductors are now identical even at 5. The local isomorphism supplies the same dual-exponential period before taking the ratio; no individual factorial or local signed period is declared a unit. The primitive \(R_0\) rank-zero Rubin function is a unit for all sufficiently large inert \(p\) by the signed main theorem's rank-zero unit criterion. Thus, with the same integral Rubin functions and signed specialization convention,
\[
 v_p\frac{H_{225}(m)}{H_{R_0}(m)}
    =v_p\frac{\mathscr L_{225}(\nu_m)}{\mathscr L_{R_0}(\nu_m)}
       \quad\text{when }H_{R_0}(m)\ne0.                               \tag{6}
\]
At \(m=p+1\) the original double reduction gives \(v_p H_{R_0}(m)=0\). Signed control bounds the corank \(s_p\) of the usual Selmer group of \(E_{225}/\mathbf Q\) by the augmentation order of the numerator. The two independent rational points give \(s_p\ge2\); parity for this positive-sign curve and cofiniteness give \(s_p\ge4\) if the whole usual \(\Sha[p^\infty]\) is infinite. Hence at every sufficiently large inert prime a valuation \(v_p H_{225}(p+1)<4\) implies finiteness of that group. At sufficiently large ordinary split primes the same implication holds with \(p-1\), by [the ordinary proof](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md): the old characters have order dividing six, the ordinary Katz trace-zero parameter is primitive, and ordinary main-conjecture control applies to this CM curve over its class-number-one field. Its fixed reference \(R_0\) has rational three-torsion, so its two base Euler factors are units at these split primes; at positive weights the ordinary factors have the normalization given there.

For relating the actual angular row to (6), at \(12\mid m\) take for \(R_0\) the identical scalar-five Schwartz model, including its opposite cubic \(Jv_5\) and its high third-place coefficient \(\omega^2\). Both bad compact torus character components and the principal subgroups are constant in this range. Yang's primitive theta-value formula gives the ratio of the two central values as the ratio of absolute squares of the two real Hermite coefficients times a fixed nonzero algebraic factor and powers of fixed period ratios. To check normalization, both curves have the same primitive conductor and Hermitian scalar and use the same real Hermite line; the relative archimedean Hermite factor and \(m!\) thus cancel. The positive normalizing constants from the finite Schwartz lines are fixed, and \(\Omega_{225}/\Omega_{5625}\) is a fixed algebraic number up to a sixth root of unity by their sextic isomorphism. The actual finite rows can be chosen simultaneously real. At 3 the Schrödinger formula gives \(\overline{f_a^{(5)}}=f_{-\bar a}^{(5)}\). Since \(w_0=\delta/9\) is purely imaginary, conjugating the term indexed by \(w_0 k\) changes its index to \(w_0\bar k\). In both curves the coefficient obeys \(\gamma(\bar k)=\overline{\gamma(k)}\), for either of the two cubic eigenvalues and the real sign at \(-1\). Reindexing the whole high orbit therefore fixes the individual row for each curve. At 2 the two vacuum vectors are real. At 5 the two inputs \(v_5,Jv_5\) are real in their displayed normalization, by the simultaneously real eigenvectors of the real and imaginary parts of the symmetric unitary kernel. The remaining spherical balls and the Hermite variable are common and real. A different fixed normalization of an entire finite row changes only the fixed multiplier. The common theta-group rational model then places each ratio of real derivatives in the same algebraic closure up to fixed constants and period powers. In particular its square, using the same embedding, is the indicated algebraic ratio; complex conjugation does not pair independently chosen \(p\)-places in an absolute-square calculation. This gives, outside a fixed finite set, when the reference is nonzero,
\[
       v_p(H_{225}(m)/H_{R_0}(m))
         =2v_p(a_{225}^{(m)}(0)/a_{R_0}^{(m)}(0)),                       \tag{7}
\]
where \(a_{R_0}=F_{5625}(c_*\delta z/4)\) in the same degree-90 chart. In particular for \(p\equiv11\bmod12\) the second axis in (2) gives the test for the usual primary group in (6), with \(m=p+1\), after division by the displayed fixed central factor and \(2^m\). The split statement at \(p-1\) likewise directly uses this fixed row whenever \(12\mid p-1\).

The [certificate for the 54 fixed cubic twists](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) gives the conductor, exact ranks, torsion and finite-reduction independence witnesses above. In particular its strict real intervals for the three comparison centers are
\[
\begin{array}{c|c|c}
d&\text{Cremona label}& L(E_d,1)\\\hline
324&972\mathrm a2 &(1.605097826619,\ 1.605097826620)\\
-20000&43200\mathrm{kd}1 &(4.195359916437,\ 4.195359916438)\\
22500&24300\mathrm w1 &(2.375106984294,\ 2.375106984295).
\end{array}
\]
All three exact descent bounds are \([0,0]\). The rank-two certificate for \(E_{225}\) and the rank-zero comparison centers are independent of the period identities. Equations (1)–(7) do not show that one of the three physical rank-two readings escapes its bad divisibility for infinitely many study primes.
