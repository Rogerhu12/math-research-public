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


## Supplement: the degree-ten vacuum, original marked Wronskian and all three-division translates

### The degree-ten vacuum and the marked Wronskian for the original rank-two curve with coefficient 225

Let \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3,\ \omega=(-1+\delta)/2\), \(E:y^2=x^3+1\), and let \(\Lambda=\Omega\mathcal O_K\) be the period lattice of \(dz=dx/(2y)\), with the same \(\Omega\) as in [the scalar-five coordinates](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Put \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\). Write \(\mathcal T_v^d G(z)=\exp[-d\bar v(z+v/2)/A]G(z+v)\), and \(\mathcal A_6 G(z)=\frac16\sum_{u\in\mu_6}G(uz)\). The variable in the actual new degree-90 row is \(a_{225}(z)=F_{225}(c_*\delta z/4)\), as in [the two positive binary axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). We retain the original low dyadic vector \(u_-\), the original odd vector \(v_5\) at five for the cubic splitting of \(E_{25}\), and all good spherical factors.

We determine exactly the entire section obtained upon temporarily putting the single vacuum \({\bf1}_{(1/3)\mathbf Z_3}\) at three. Its six marked translates recover the physical \(E_{225}\)-row. The vacuum and its marked lift also express that row as the Wronskian of the two actual lower-degree tests against one fixed old section. All proportionalities below have nonzero constants independent of the analytic variable, the Hermite order, and the study prime. Where a transcendental choice of the finite theta functional or of \(c_*\) enters a whole unnormalized row, we keep that common choice. The displayed normalized one-center functions and all their Taylor coefficients belong to fixed algebraic frames. The first possible coefficient of the original rank-two projection is computed explicitly below.

## The true fixed vacuum at three

Let \(\Phi_0\) denote the product of the specified local finite factors with the three-adic vacuum \(\phi={\bf1}_{(1/3)\mathbf Z_3}\), and let \(F_{\Phi_0}\) be the scalar-five Hermite generating series in the same fixed normalization. At three use \(D_{a+b\delta}\phi(t)=\psi_3(-15a(t+b/2))\phi(t+b)\), so all \(D_v,\ v\in\delta^{-1}\mathcal O_{K,3}\), fix the vacuum. The denominator two is harmless there. At two the genuine \(u_-\) is fixed by \(D_{2\mathcal O_{K,2}}\), at five \(v_5\) by \(D_{\mathcal O_{K,5}}\), and at the good primes the unit balls have their usual invariance. For \(v\in 2\delta^{-1}\mathcal O_K\) the rational Weyl relation in (7) of the scalar-five computation gives the exact shift \(-\Omega\bar v/2\) on the variable of \(F_{\Phi_0}(c_*z/4)\). These shifts are the complete lattice \(\delta^{-1}\Lambda\). Their exponential is the reduced translation factor, with trivial semicharacter. Therefore
\[
 F_{\Phi_0}(c_*z/4)=h(\delta z),\qquad \deg h=30/N\delta=10.
 \tag{1}
\]
The vacuum is even at two and three and odd at five. Hence \(h\) is odd. All finite factors are eigenvectors for the rational cube root of unity: at three this is the genuine one-dimensional vacuum line; all the other factors are the same torus lines as for \(E_{25}\). Thus \(h\) is an eigenfunction for \(z\mapsto\omega z\). Equivalently one can use rational torus equivariance before division by the period lattice. In degree ten the sigma semicharacter is also trivial. Consequently \(h/\sigma^{10}\) is an odd elliptic function on \(E\) with poles only at \(O\) and of order at most ten. It has the form \(y\sum_{j=0}^3 c_j x^j\), in a single rotation character. These assertions do not require assuming any value for that character.

Write \(R=\Omega/3\); \(T=\delta R\) is nonzero in \(E[\delta]\). The genuine \(E_{25}\) old row has third-place vector proportional to \(f_{-1/3}-f_{1/3}\), where \(f_a=D_{-a}\phi\). Rational shifts \(v=\pm2/3\) represent the two required classes (possibly interchanged). Their other factors fix \(\Phi_0\), and changing a real representative by a real integer at three introduces no half-pairing phase. In the degree-thirty coordinate their complex shifts are \(\mp R\). The previously proved \(G_{25}(0)\ne0\) now implies \(h(T)\ne0\), since the two terms at zero are opposite reduced values of the same odd section. Here \(x(T)=0,\ y(T)\ne0,\ \sigma(T)\ne0\). This forces \(c_0\ne0\), and the one rotation character then forces \(c_1=c_2=0\). In particular
\[
              h(z)=\sigma(z)^{10}y(z)(A_0+B_0 x(z)^3),\quad A_0\ne0,
              \qquad h(uz)=u h(z)\quad (u\in\mu_6).
 \tag{2}
\]

Now restore the actual three-adic row of \(E_{225}\) from (5) of the two-axis comparison. It is \(\sum_{u\in\mu_6}u f_{wu}\), \(w=\delta/9\); in particular the coefficient of \(f_{w\omega}\) is \(\omega\). Lift the individual operator \(D_{-wu}\) by the rational shift \(v=-4wu\). At three the difference \(-3wu\) belongs to \(\delta^{-1}\mathcal O_{K,3}\) and is parallel to \(wu\), so that the half-pairing is zero. The shifts fix \(u_-\) at two and \(v_5\) at five, and all other unit balls. In (1) the shift on the argument of \(h\) is \(-\delta\Omega\bar v/2=2\bar u R\). Replacing \(2\bar uR\) by \(-\bar uR\) changes it by the collinear period \(3\bar uR\). The half-pairing phase is again one and the degree-ten semicharacter is trivial. Changing the summation variable \(u\mapsto-u\) contributes a common sign. After the additional argument substitution \(z\mapsto\delta z\) of the physical degree-90 row we obtain
\[
 a_{225}(z)\ \propto\ \sum_{u\in\mu_6}u\,
              (\mathcal T_{\bar u R}^{10}h)(-3z)
       =\sum_{u\in\mu_6}(\mathcal T_R^{10}h)(-3u z).
 \tag{3}
\]
The identity on the right follows from (2) and the full reduced exponential. Every term at its center is the same. The curve \(E_{225}\) has two independent rational points, and its primitive central value is zero by the analytic-rank-zero theorem. The original theta identity with its nonzero local tests gives \(a_{225}(0)=0\). Thus \(h(R)=0\) individually. Since \(R\in E[3]\setminus E[\delta]\), the three-division polynomial gives \(x(R)^3=-4\); also \(y(R)^2=-3\). Equation (2) gives \(A_0=4B_0\ne0\). We have proved
\[
 h(z)\ \propto\ \sigma(z)^{10}y(z)(x(z)^3+4)
           \ \propto\ \frac{\sigma(3z)\sigma(2z)}{\sigma(\delta z)} .
 \tag{4}
\]
Indeed its zero divisor is \(E[3]+E[2]-E[\delta]\), counting geometric multiplicities. The quotient on the right has the same divisor, degree ten, and trivial semicharacter: the two odd arguments \(3,\delta\) are both \(1\bmod2\mathcal O_K\), and the even one contributes no sign. This determines their ratio up to a nonzero constant. For the subsequent marked formulas one may choose the rational model \(\sigma^{10} y(x^3+4)\).

## The marked Wronskian of the two old degree-two tests

For a nonzero torsion point \(P\) with a lift \(p_0\), write
\(S_P(z)=e^{-\bar p_0 z/A}\sigma(p_0+z)/\sigma(p_0)\).
The period shift of the sigma quotient cancels that of the reduced exponential. The point \(R\) is a simple zero of (4). Translating that quotient by \(R\), the factor with argument \(3R\) is shifted by a period; the exponents from its multiplier and from the other two factors have exactly the total degree ten. Since \(2R=-R\) in \(E\), division by the nonzero derivative gives the exact normalization
\[
 H_R(s)=\frac{\mathcal T_R^{10}h(s)}{(\mathcal T_R^{10}h)'(0)}
       =\frac{\sigma(3s)}3
           \frac{S_{-R}(2s)}{S_{\delta R}(\delta s)},\qquad
 A_{225}(z)=\mathcal A_6 H_R(-3z).
 \tag{5}
\]
Thus \(A_{225}\) is the entire original \(a_{225}\) divided by a fixed nonzero scalar. In particular all 27 points of \(E[\delta^3]\) are zeros: when \(-3z\in E[\delta]\), each of the six shifted points in (3) lies in \(E[3]\setminus E[\delta]\), where \(h\) has a simple zero.

The two complete vacuum tests underlying the \(E_{81}\) and \(E_{324}\) second-coordinate rows are, up to their respective nonzero scales, \(X(z)=\sigma(z)^2x(z)\) and \(S(z)=\sigma(z)^2\). They form a basis of \(H^0(E,\mathcal O(2[O]))\) in this frame. For the second test one can verify the assertion directly as for the first: after removing the third-place high translate the dyadic cubic lines are the two orthogonal eigenlines in the same vacuum, with the same \(2\mathcal O_2\) invariance. Both resulting theta series are nonzero by their CRT finite coefficients and Fourier uniqueness. Their rational cubic characters differ at two, so they have distinct cubic eigencharacters before division by \(\sigma^2\); only \(1,x\) are possible functions by the degree bound. The first line is \(X\) by [the fixed three-division calculation](../notes/2026-12-08-the-two-six-element-graphs-and-the-rank-zero-sections-at-the-original-three-division-point.md). The other line is therefore \(S\). This argument concerns the vacuum before restoring its own high three-adic character; in the marked single-center formulas those finite weights must still be retained when forming an entire orbit sum.

Let \(G_{-8}=\sigma(3z)/(3\sigma(z))\) be the actual dyadic target vacuum of that calculation. The duplication identity and the Néron derivation \(D=d/dz,\ Dx=2y\), give the *fixed* Wronskian and its relation to our new vacuum:
\[
    X S'-S X'=-2y\sigma^4=\sigma(2z),\qquad
    h\ \propto\ G_{-8}\frac{X S'-S X'}{X},
    \qquad X=\frac{\sigma(\delta z)}{\delta\sigma(z)}.
 \tag{6}
\]
The division on the right extends to the entire section (4). There is an identity at the original marks as well. Equal-degree reduced translations of \(X,S\) have exactly the same exponential. Differentiating that exponential gives terms which cancel in the Wronskian. Hence with \(X_R=\mathcal T_R^2X,\ S_R^{\rm row}=\mathcal T_R^2S\),
\[
 \mathcal T_R^{10}h(s)\ \propto\
   (\mathcal T_R^8G_{-8})(s)
   \frac{X_R(s)(S_R^{\rm row})'(s)-S_R^{\rm row}(s) X_R'(s)}{X_R(s)}
   =(\mathcal T_R^8G_{-8})(s)\,X_R(s)\,(D(1/x))(R+s).
 \tag{7}
\]
On the right of the proportionality, equality uses \(S_R^{\rm row}/X_R=1/x(R+s)\). For the two single-center functions \(U(z)\propto(\mathcal T_{-R}^8 G_{-8})(3z)\) and \(V(t)\propto(\mathcal T_R^2X)(6t)\) of (3) in the linked three-division paper, the opposite point in the first factor is accounted for by the evenness of \(G_{-8}\): \((\mathcal T_R^8G_{-8})(-3z)=(\mathcal T_{-R}^8G_{-8})(3z)\). Combining (3) and (7) gives the original equality
\[
 \boxed{\quad a_{225}(z)\ \propto\
   \mathcal A_6\left[
      U(z)\,V(-z/2)\,
       \frac{-2y(R-3z)}{x(R-3z)^2}\right].\quad}
 \tag{8}
\]
The meromorphic multiplier here is exactly the derivative of \(1/x\) in the invariant variable \(s\), or \(1/6\) times the derivative of the marked ratio of the two old rows in their degree-72 variable, up to their fixed scales. At each nonzero \(\delta\)-division point there is a double pole. On the same fiber \(X\) supplies a simple zero and \(G_{-8}\) supplies another. This proves holomorphy of the whole right side before averaging and retains every Weyl multiplier at the original three-division point. The bare meromorphic factor is not itself an additional Selmer row.

## Exact sixth coefficient

Set \(x_R=x(R),\,y_R=y(R),\,r=x_R^2/(2y_R)\). Then
\[
 x_R=3r^2,\qquad y_R=9r^3/2,\qquad
 x(T)=0,\quad y(T)=-y_R/\delta,\quad T=\delta R.
\]
For the last relation, add \([\omega]R\) and \(-[\omega^2]R\). Their slope is \(2y_R/(\delta x_R)\), so their sum has coordinates \(0,-y_R/\delta\). Write \(a_Q=\zeta^*(Q)\) in the invariant Néron normalization. The tangent addition formula at \(R\), with \(2R=-R\), gives \(a_{-R}=r\). Also \(a_T=0\), since \(\omega T=T\) and its weight is \(-1\). The successive holomorphic derivatives at a translated point in \(\log S_Q\) are \(a_Q,-x_Q,-2y_Q,-6x_Q^2,-24x_Q y_Q\). It follows that the first five coefficients of \(\log(S_{-R}(2s)/S_T(\delta s))\), as a polynomial in \(rs\) modulo \(s^6\), are
\[
             2,\ -6,\ 33/2,\ -36,\ 432/5 .
\]
For instance the cubic coefficient before division by \(r^3\) is \((16y_R+2\delta^3 y_T)/6=11y_R/3\). Upon exponentiating, the coefficients of degrees two and five are respectively \(-4\) and
\[
      432/5-72-99+33+36-8+4/15=-70/3 .
\]
Since \(\sigma(3s)/3=s+O(s^7)\), we have
\[
 [s^3]H_R(s)=-4r^2,\qquad [s^6]H_R(s)=-70r^5/3,\qquad
           [z^6]A_{225}(z)=-17010\,r^5\ne0.
 \tag{9}
\]
Thus the sixfold original projection has exact order six at its center. These formulas give the exact scale for the normalized average (5), including the factor \((-3)^6\), with the extra \(6!\) required if using invariant derivatives in place of coefficients.

## What the common old translates measure

For each \(\tau\in E[3]\), pullback by \([-3]\) transfers \(\mathcal T_\tau^{90}\) to \(\mathcal T_{-3\tau}^{10}\) in (3), with any compatible lifts. The latter translation is by a period. On the summand with center \(\bar u R\) it acts by the commutator
\(\chi_\tau(\bar u R)=e_{30}(-\tau,\bar uR)\). Here \(e_m(v,w)=\exp(m(\bar v w-v\bar w)/A)\) in compatible lifts; on \(E[3]\) the indicated pairing is the usual perfect three-division pairing raised to the power ten, and depends only on the points. Translation by a period in the original degree-ten line acts trivially. This gives for every \(n\ge0\)
\[
 [z^n](\mathcal T_\tau^{90} A_{225})(z)
   =\frac{(-3)^n}{6}[s^n]H_R(s)\,
             \sum_{u\in\mu_6} u^n\,\chi_\tau(\bar uR).
 \tag{10}
\]
In particular the entire original zero-angle projection satisfies
\[
 \mathcal A_6\mathcal T_\tau^{90}a_{225}=
 \begin{cases}
     a_{225},&\tau=O,\\
     -a_{225}/2,&\tau\in E[\delta]\setminus\{O\},\\
     0,&\tau\in E[3]\setminus E[\delta].
 \end{cases}                                                     \tag{11}
\]
Indeed the six \(\bar uR\) are exactly \(E[3]\setminus E[\delta]\). The sum of an additive character over this set is its full group sum minus its sum on \(E[\delta]\). That subgroup is its own orthogonal complement. This is an identity of the whole series in characteristic zero, before specialization at a study prime. It preserves the original angle exactly and shows that these nine old translations by themselves supply only one row in this angle.

Their lower jets are different. At \(\tau\in E[\delta]\setminus\{O\}\) the character in (10) is constant on each of the two \(\mu_3\) cosets, taking reciprocal primitive cube roots there; consequently the first nonzero degree is three by (9). If \(\tau\notin E[\delta]\), the first-degree sum is nonzero. To see this, view \(R\) as an \(\mathcal O_K/3\)-basis of \(E[3]\); the ring is \(\mathbf F_3[\varepsilon]/(\varepsilon^2)\) and its units are precisely the six reductions of \(\mu_6\). The additive character \(v\mapsto\chi_\tau(vR)\) is primitive in this case, and the multiplicative character for \(n=1\) is nontrivial on \(1+\varepsilon\mathbf F_3\). For a direct verification, extend the multiplicative character to the additive group by zero outside the units. Its Fourier transform vanishes on the imprimitive additive characters, since their stabilizer contains \(1+\varepsilon\mathbf F_3\). Its transforms at all primitive characters differ from one another by a unit-character value; they cannot all vanish by Fourier inversion. The constant term in (10) always vanishes since \(H_R(0)=0\), and \(H_R'(0)=1\). This gives exact orders \(6,3,1\) at \(O,E[\delta]^\times,E[3]\setminus E[\delta]\), respectively; multiplication by a local reduced translation factor does not alter order of vanishing.

On the common degree-360 frame the two genuine rows \(h_{-200}(\delta z)\) and \(a_{225}(2z)\) are already separated by the three-point trace for \(E[\delta]\). Pullback by \(\delta\) makes each of those translations trivial on the first row. On the second row transfer the translations by \([2]\); (3) shows that pre-averaged summands have nontrivial character on \(E[\delta]\), since their centers are outside its orthogonal complement. Thus the unaveraged sum of the three translations is exactly zero on the whole second row and exactly three times the whole first row. This gives their direct sum in the original marked level; the rank-zero reference is not supplied by this separation.

There is a precise remaining limitation of the Wronskian test. Before taking the different binary axis maps, divide out the common \(\sigma^2\) in (6)–(8) and work in the elliptic argument \(R+s\). The two degree-two functions and the new marked derivative give \(x,1,-2y/x\). On \(L(2[O]+[T]+[-T])\), \(T=\delta R\), a basis is
\[
                    1,\qquad x,\qquad y/x,\qquad 1/x .
\]
The pole bounds and independence follow directly from the Weierstrass equation and parity, and degree four gives the dimension. The simple-pole residues of \((-2y/x)\,dz\) are both \(-1\); those of \(dz/x\) are opposite, since \(Dx(\pm T)=\pm2y(T)\). Thus even at a common local argument the Wronskian provides just the indicated one of the two allowed polar rows. Passing from these fixed sections to the original Selmer tests additionally involves the actual graph coefficients and both binary argument scalings, as in the two-axis identity. Equations (4)–(11) do not assert simultaneous nonvanishing of those physical first derivatives at infinitely many primes.


## Supplement: six sigma kernels, the integral degree-fourteen polynomial and the common physical ratio

### The six sigma factors of the degree-ninety section and the fixed ratio of the two physical axes

Put \(E:y^2=x^3+1,\ dz=dx/(2y)\), let \(\Lambda=\Omega\mathbf Z[\omega]\), and take \(\delta=i\sqrt3,\ \omega=(-1+\delta)/2\). The Weierstrass sigma function has \(\sigma'(0)=1\), \(x(z)=z^{-2}+\cdots,\ y(z)=-z^{-3}+\cdots\). Use the reduced translated sigma
\[
 S_Q(z)=e^{-\bar q z/A_\Lambda}\,\frac{\sigma(z+q)}{\sigma(q)},\qquad q\bmod\Lambda=Q\ne O.
\]
It is independent of the lift and \(S_{-Q}(z)=S_Q(-z)\). Let \(U=\Omega/3\bmod\Lambda,\ Q=[\delta]U\), and set \(r=x(U)^2/(2y(U))\). One has \(x(U)^3=-4,\ y(U)^2=-3,\ x(U)=3r^2,\ y(U)=9r^3/2\).

We use the physically normalized degree-90 row \(a_{225}(z)=F_{225}(c_*\delta z/4)\) of [the two original axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). Its complete three-adic orbit, with its first-order single-translate normalization, is
\[
       H_U(s)=\frac{\sigma(3s)}{3}\,
           \frac{S_{-U}(2s)}{S_Q(\delta s)},\qquad
       G(z)=\frac16\sum_{u\in\mu_6} H_U(-3uz).                        \tag{1}
\]
Thus \(H_U'(0)=1\). The original finite Hermite normalization of \(a_{225}\) differs from \(G\) by a fixed nonzero constant. In particular this normalization is independent of the derivative index. The [degree-ten vacuum and marked Wronskian, equations (3)–(5)](../notes/2026-12-08-the-degree-ten-vacuum-and-the-marked-wronskian-for-the-original-rank-two-curve-with-coefficient-225.md) give (1). The reduction of the high row uses the original low dyadic vector \(u_-\), the actual five-adic cubic \(v_5\), and the third-place coefficients \(\gamma(\omega)=\omega,\gamma(-1)=-1\). Its single-center vacuum has scalar multiple \(\sigma(3s)\sigma(2s)/\sigma(\delta s)\) in degree ten. Pulling the center back through the true Weyl translation gives (1); summing just a cubic suborbit would leave a different section. We compute the entire sum, not only its first coefficient.

In the normalization (1) the result is
\[
 \boxed{\quad
 G(z)=\frac{27r^5}{2\delta}\,
       \sigma(3\delta z)\sigma(2\delta z)^2\,\sigma(5z)\,
       \sigma((2+3\omega)z)\sigma((2+3\omega^2)z).
       \quad}                                                        \tag{2}
\]
The second kernel occurs twice. The six norms sum to \(27+12+12+25+7+7=90\). With \(E[\alpha]\) meaning its reduced kernel divisor, including \(O\), the divisor is precisely
\[
 E[3\delta]+2E[2\delta]+E[5]+E[2+3\omega]+E[2+3\omega^2].
\]
In particular it has order six at \(O\), and the coefficient of \(z^6\) is \(-17010r^5\).

## A cubic projection in degree nine

For \(\delta\) multiplication the division formula in this normalization is \(\sigma(\delta z)=\delta\,\sigma(z)^3x(z)\). The zeros and poles of the two sides agree by \(\ker\delta\) and the leading term specifies the constant; the reduced CM multipliers agree. The sigma addition formula gives \(S_Q(t)S_{-Q}(t)=\sigma(t)^2(x(t)-x(Q))\). Since \(x(Q)=0\) and \(\delta^2=-3\), it follows that
\[
 S_Q(\delta s)S_{-Q}(\delta s)=-\frac{\sigma(3s)}{\delta\sigma(\delta s)},\qquad
 H_U(s)=-\frac{\delta}{3}\sigma(\delta s)S_{-U}(2s)S_{-Q}(\delta s). \tag{3}
\]
Both formulas hold at removable zeros by continuation. As \(Q\in E[\delta]\), rotation by \(\omega\) fixes \(Q\) and \(S_{\pm Q}(\omega t)=S_{\pm Q}(t)\). More explicitly,
\[
     S_{-Q}(\delta s)=\sigma(s)^3\bigl(y(U)-y(s)\bigr),\qquad
     S_Q(\delta s)=\sigma(s)^3\bigl(-y(U)-y(s)\bigr).                 \tag{4}
\]
For the first equality the three zeros are the inverse image of \(Q\) by \(\delta\), namely the three distinct points \(U,\omega U,\omega^2U\). They have common ordinate \(y(U)\). The fiber is reduced and \(y(U)^2=-3\ne1\). The degree-three multipliers match because \(\bar\delta Q=0\) and the odd sigma semicharacter on the equianharmonic lattice is preserved by \(\delta\bmod2\). Both sides have value one at zero. The second equality follows by replacing \(s\) with \(-s\).

Define
\[
 B_{-U}(z)=\sum_{j=0}^2\omega^j S_{-U}(3\omega^j z),\qquad
 B_U(z)=B_{-U}(-z).
\]
The quotient \(B_{-U}/\sigma^9\) is elliptic with only a pole of order at most nine at \(O\). Indeed the three terms have degree nine and the same semicharacter as \(\sigma^9\): the flat three-division translate disappears after the pullback by \([3]\). The quotient has character \(\omega^2\) under \(z\mapsto\omega z\). In the affine coordinate ring of \(E\), \(x(\omega z)=\omega x(z),\ y(\omega z)=y(z)\); with that character the only monomials of weighted degree at most nine are \(x^2,x^2y\). Consequently
\[
           B_{-U}(z)=\sigma(z)^9x(z)^2(a+b\,y(z)) .                   \tag{5}
\]

The two algebraic constants in (5) come from the second and fifth Taylor terms of the actual normalized translated sigma. The reduced zeta addition law at \(U+U=-U\) gives \(a_{\rm red}(U)=-x(U)^2/(2y(U))=-r\). Since \((\log S_P)''(s)=-x(s+P)\), the differential equations \(Dx=2y,\ Dy=3x^2\) give, with \(t=rs\),
\[
 \log S_{-U}(s)=t-\tfrac32 t^2+\tfrac32t^3-\tfrac94 t^4+\tfrac{27}{10}t^5+O(t^6).
\]
For the exponential series the second coefficient is \(-1\) and the fifth is \(-1/6\). For clarity its first five positive-degree coefficients through this order are \(1,-1,1/6,-1/3,-1/6\), by the logarithmic derivative recurrence. In \(B_{-U}\) only the terms of degree \(2\bmod3\) survive. Using the equianharmonic expansions, \(\sigma^9x^2\) starts with \(z^5\) and \(\sigma^9x^2y\) with \(-z^2\); all later terms of each have index increments divisible by six. It follows that
\[
                   b=27r^2,\qquad a=-243r^5/2=-b\,y(U).              \tag{6}
\]
In particular both members of the complete pair of opposite three-division translates have been fixed in one normalization.

## The remaining three kernels

Since \(-\mu_6=\mu_6\), the sum in (1) may be taken at \(3uz\). In (3), the positive cubic suborbit gives
\(\sigma(3\delta z)S_{-Q}(3\delta z)B_{-U}(2z)\), times \(-\delta/3\). The negative cubic suborbit gives the same expression with \(Q,U\) reversed and the opposite sign from \(\sigma\). Substitute (4)–(6). The bracket involving the two ordinates is exactly
\[
 (y(U)-y(3z))(y(2z)-y(U))
     -(-y(U)-y(3z))(y(2z)+y(U))
     =2y(U)\bigl(y(2z)+y(3z)\bigr).
\]
Hence the full **sum** before division by six is
\[
 -\frac{2\delta b\,y(U)}{3}\,
 \sigma(3\delta z)\sigma(3z)^3\sigma(2z)^9x(2z)^2
                      \bigl(y(2z)+y(3z)\bigr).                        \tag{7}
\]
The final ordinate combination has a complete divisor identity
\[
 y(2z)+y(3z)
       =-\frac{\prod_{j=0}^2\sigma((2+3\omega^j)z)}
                        {\sigma(2z)^3\sigma(3z)^3}.                  \tag{8}
\]
For finite \(2P,3P\), equality of the two ordinates at \(2P,-3P\) says \(2P=-\omega^j 3P\) for some \(j\). The three kernels in (8) have orders \(25,7,7\). Their nonzero points are distinct: a point in the last two kernels is killed by their difference \(3\delta\), coprime to their norm seven, and the first kernel is coprime to both. They are also disjoint from the nonzero two- and three-torsion points. Thus the numerator accounts for 36 finite zeros away from \(O\). Poles of the left side away from \(O\) are the nonzero two- or three-torsion points, all of order three. At \(O\) the leading coefficient is \(-35/216\) times \(z^{-3}\). The pole divisor has degree \(3(4+9-1)=36\), so all 36 zeros just listed are simple and exhaustive. In the sigma quotient the norms sum to \(39=3N2+3N3\); its semicharacters also cancel (three nonzero odd multipliers upstairs, three copies of the odd multiplier 3 downstairs). Its leading coefficient is \(35/216\) times \(z^{-3}\). This proves the identity including its sign.

Apply (8) and \(\sigma(2z)^6x(2z)^2=\sigma(2\delta z)^2/\delta^2\) in (7), then divide by six. The coefficient is \(b\,y(U)/(9\delta)=27r^5/(2\delta)\), giving (2). Equivalently, the product of the six sigma multipliers is \(-1260\delta\), giving the stated sixth coefficient. This independently matches the coefficient of the whole orbit in (1).

## An integral degree-fourteen polynomial with the same leading normalization as the other rank-two axis

Write \(X=x(z)^3,\ Y=X+1\) and set
\[
 \begin{split}
 L&=X^3-96X^2+48X+64,\\
 P_7&=7X^2-4X+16,\\
 \Psi_5&=32Y^2(X^2+20X-8)-27X(X+4)^3 .
 \end{split}
\]
Normalize \(s_{225}\) to be \(-1/(36\delta)\) times the product of sigma factors in (2), so \(G=-486r^5s_{225}\). Then
\[
  s_{225}(z)=\sigma(z)^{90}P_{225}(X),\qquad
  P_{225}(X)=X\,Y\,(X-8)^2(X+4)\,L\,\Psi_5\,P_7.                    \tag{8a}
\]
In particular its leading germ is \(35z^6\), matching the normalization of \(h_{-200}\). To check the factors directly, the usual division formulas give
\[
 \begin{split}
 \sigma(3\delta z)/\sigma(z)^{27}
      &=3\delta\, x(X+4)L,\\
 \sigma(2\delta z)/\sigma(z)^{12}
      &=-2\delta\,x(X-8)y,\\
 \sigma(5z)/\sigma(z)^{25}&=\Psi_5,\\
 \sigma((2+3\omega)z)\sigma((2+3\omega^2)z)/\sigma(z)^{14}&=P_7 .
 \end{split}
\]
For the first line use \(\sigma(3s)/\sigma(s)^9=3x(s)(x(s)^3+4)\) at \(s=\delta z\), together with \(x(\delta z)=-(X+4)/(3x^2)\) and \((X+4)^3-108X^2=L\). For the second use \(\sigma(2s)/\sigma(s)^4=-2y(s)\) and \(y(\delta z)=(8-X)y/(3\delta X)\). The fifth division polynomial comes from the ordinary Weierstrass recurrence, as in (12) of the original five-adic calculation. The two norm-seven kernels in the final line are those of \(2\pm\delta\), since \(2+3\omega=(2-\delta)\omega\) and its conjugate gives the other one. The nonzero points are precisely the two cases \(x(2z)=\omega^{\pm1}x(z)\); removing the points with \(x=0\) and using \(x(2z)/x(z)=(X-8)/(4Y)\) gives \(P_7=0\). Its degree and its leading coefficient fix the displayed identity. Multiplying the four lines, including the square in the second, proves (8a). In the equal-leading polynomial normalization, (10) below is equivalently \(s_{225}(2z)=-(64/27)h_{-200}(\delta z)\mathcal U(z)\).

## The fixed degree-zero function on the actual common physical curve

Normalize the row \(h_{-200}\) by the previously computed formula
\[
 h_{-200}(s)=-\tfrac1{72}\sigma(s)\sigma(4s)\sigma(5s)\sigma(6s)
                 \sigma(\delta(2+\delta)s)\sigma(\delta(2-\delta)s).
\]
The two positive binary axes in this coordinate are \(G(2z)\) and \(h_{-200}(\delta z)\). Their quotient is now known as a meromorphic function on the very same elliptic curve in both factors. The factors \(\sigma(6\delta z)\) cancel, as does one of the two copies of \(\sigma(4\delta z)\) in the numerator. The identities \(2+3\omega=(2-\delta)\omega,\ 2+3\omega^2=(2+\delta)\omega^2\) give a combined unit multiplier of one. The ratio divided by its value at \(O\) is exactly
\[
 \mathcal U(z)=-\frac{27}{32\delta}\,
       \frac{\sigma(4\delta z)\sigma(10z)
              \sigma(2(2+\delta)z)\sigma(2(2-\delta)z)}
            {\sigma(\delta z)\sigma(5\delta z)
              \sigma(3(2+\delta)z)\sigma(3(2-\delta)z)} .              \tag{9}
\]
Both norm sums are 204 and the same sigma semicharacter occurs on the two sides. The quotient before the factor \(-27/(32\delta)\) has value \(-32\delta/27\) at zero, since the product of the four denominator multipliers is \(-945\) and that of the numerator is \(1120\delta\). In terms of the actual normalizations,
\[
                G(2z)=256r^2 y(U)\,h_{-200}(\delta z)\mathcal U(z).   \tag{10}
\]
The quotient is rotation invariant, with full divisor supported on the indicated fixed torsion kernels. After canceling intersections in this degree-zero divisor, (9) still holds without an extra exponential factor. In particular the original derivative at order \(n\) satisfies the complete binomial convolution furnished by differentiating (10). Dividing by the value of \(\mathcal U\) at zero, or taking a logarithmic derivative of (9), does not erase the other terms of this convolution. This exact common-field comparison leaves the required simultaneous constraint on the prime-index central coefficients open.



## Independent exact Actions certificate for the new row and all three physical readings

### Actions certificate for the six sigma factors in degree ninety and the first physical digits of three rank-two curves

On \(E_1:y^2=x^3+1\) take \(dz=dx/(2y)\), \(\sigma'(0)=1\), \(\delta^2=-3\) and \(\omega=(-1+\delta)/2\). In the exact integral normalization with first term \(35z^6\), the certificate verifies
\[
 \sigma(z)^{90}P_{225}(x(z)^3)
 =-\frac1{36\delta}\sigma(3\delta z)\sigma(2\delta z)^2\sigma(5z)
             \sigma((2+3\omega)z)\sigma((2+3\omega^2)z).
\]
Here \(P_{225}=X(X+1)(X-8)^2(X+4)L\Psi_5(7X^2-4X+16)\), with \(L=X^3-96X^2+48X+64\) and \(\Psi_5=32(X+1)^2(X^2+20X-8)-27X(X+4)^3\). The finite local calculations identifying this section with the physical \(E_{225}\) row are in the [two-axis comparison](../results/R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md) and [six-factor proof](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md).

## Exact series and global equality

The code builds the two sides independently. Put \(t=z^6\) and \(x=z^{-2}a(t)\). The Laurent expansion has \(a_0=1,\ a_1=-1/7\). For \(j\ge2\) the differential equation \(x''=6x^2\) gives
\[
  ((6j-2)(6j-3)-12)a_j=6\sum_{i=1}^{j-1}a_i a_{j-i}.
\]
The program checks the first integral \((x')^2=4x^3+4\) throughout the computed range. Twice integrating \(-(\log\sigma)''=x\) gives \([t^j]\log(\sigma(z)/z)=-a_j/((6j)(6j-1))\). The left side of the certificate uses the polynomial \(P_{225}\) and this \(x,\sigma\) pair. The right side uses the power sums of the six multipliers in \(\log(\sigma(\alpha z)/(\alpha z))\). The two multipliers of norm 7 are the roots of \(Y^2-Y+7\), so their power sums are integers obtained by the trace recurrence. The product of all six multipliers is \(-1260\delta\).

The computed coefficients of the two series agree over \(\mathbf Q\) through order 252. All exponents in these two sections are divisible by six. Both sections lie in the same degree-90 line on \(E_1\). The sum of the six norms is 90. Four multipliers have odd norm and preserve the sigma semicharacter modulo 2, and the two copies of \(2\delta\) contribute trivial signs. The total semicharacter is trivial. The polynomial side also has trivial semicharacter and is holomorphic since \(\deg P_{225}=14\). Any nonzero difference in this line has at most 90 zeros with multiplicity. The exact agreement at the single origin through order 252 therefore proves the displayed global identity.

## Three physical readings

With \(s_d=\sigma^{m_d}P_d(x^3)\) in the integral polynomial normalizations, the next table gives \(s_d^{(p+1)}(0)/p\bmod p\). The degrees are \(m_{-648}=72,\ m_{-200}=120,\ m_{225}=90\). The first two polynomials are those of [the original degree-72 computation](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) and [the original degree-120 computation](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Each row uses the same physical invariant variable \(z\).

| \(p\) | \(d=-648\) | \(d=-200\) | \(d=225\) |
|---:|---:|---:|---:|
| 11 | 9 | 3 | 2 |
| 23 | 21 | 11 | 4 |
| 47 | 31 | 29 | 44 |
| 59 | 19 | 55 | 49 |
| 71 | 37 | 36 | 43 |
| 83 | 55 | 2 | 23 |
| 107 | 21 | 20 | 91 |
| 131 | 48 | 28 | 43 |
| 167 | 144 | 127 | 67 |
| 191 | 90 | 157 | 36 |
| 227 | 127 | 214 | 34 |
| 239 | 40 | 68 | 161 |
| 251 | 59 | 149 | 150 |

For each of these primes \(p=6\ell-1\equiv11\bmod12\) the certificate computes the full rational Taylor coefficient in \(z\), includes the factor \((p+1)!/p\) and verifies that the denominator is invertible modulo \(p\). An independent check uses \(v=x^{-1/2}\sim z,\ u=v^6,\ h=(1+u)^{-1/2},\ z=v A(u),\ \sigma(z(v))=vB(u)\). For \(V_d(u)=u^{m_d/6}P_d(1/u)\) and \(n=p+1\), it proves at each listed weight the equality in \(\mathbf Q\)
\[
 [z^n]s_d=[u^\ell]V_d B^{m_d}h A^{-n-1},
\]
and checks the reduced digit against \(-[u^\ell]V_d B^{m_d}h A^{-2}\). All three residues are nonzero for each of these thirteen primes. The analytic and Selmer comparisons keep their original local normalization and their stated hypotheses at each prime. This finite computation leaves the infinitude of primes with a nonzero physical digit open.

GitHub Actions run 48060219713, job 147456098172, completed successfully in the certificate workflow. The run used Python 3.12 and SymPy 1.13.3. The script commit is `9a4948934258ddc1f25e0afc22f43baeb2c51c4d`, its SHA-256 is `d6e9fe85fd5e9c3bbe2c0a3e378f50ddb00752fa03f633c2a1c2344a76fcd7a8`, and the workflow ran at commit `163940760e068344b17f7c9733e6d92f5d669446`. [Certificate script](../scripts/check_225_sigma_and_three_physical_carries.py), [workflow](../../../.github/workflows/rank2-225-sigma-and-three-carries.yml), [complete job log](https://github.com/Rogerhu12/math-research-public/actions/runs/48060219713/job/147456098172).



## Supplement: both original ordinary measures on one primitive label and the exact elliptic-unit norm

### Both rank-two measures at the same primitive label and the exact norm of their elliptic unit

Use the equal-leading normalizations from [the six sigma factors and the common physical axes](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), and put
\[
 s_A(z)=-\tfrac{27}{64}s_{225}(2z),\qquad
 s_B(z)=h_{-200}(\delta z),\qquad d=360.
\]
They are two genuine degree-\(d\) sections with the same trivial semicharacter on \(E:y^2=x^3+1\), and \(s_A=\mathcal U s_B\). In this normalization \(\mathcal U(O)=1\). The fixed elliptic function \(\mathcal U=\rho/\rho_0\) uses
\[
 \rho=\frac{\prod_{\alpha\in I}\sigma(\alpha z)}
                {\prod_{\beta\in J}\sigma(\beta z)},\qquad
 I=(4\delta,10,2\lambda,2\bar\lambda),\quad
 J=(\delta,5\delta,3\lambda,3\bar\lambda),\quad
 \rho_0=(2/\delta)^5=-32\delta/27,
\]
where \(\lambda=2+\delta\). We use these concrete balanced divisors rather than an arbitrary trivialization of the theta line. Both rank-two values at zero vanish. The theorems below compare their physical mass, first logarithmic derivatives and entire additive cell series. Their actual label dependence is essential.

## One common theta transform

Let \(p=\pi V\) split, \(V=\bar\pi\), with \(p\) sufficiently large and the generators selected by \(\pi,V\equiv1\bmod 2d\mathcal O_K\). We may further split the fixed old fields as in [the ordinary two-measure construction](../notes/2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md), imposing a positive-density ray. Normalize the connected coordinate at \(\pi\) by \(z(T)=\Omega_*\log(1+T)\), with one common \(\Omega_*\). Let \(\mu_i\) be the two bounded measures represented by \(s_i\) in this frame. The ordinary construction applies on the entire even-degree theta space with a fixed integral algebraic numerator, after discarding its finitely many bad primes and clearing fixed scales. In detail, for the rigidifying point \(Z=(-1,0)\) of [the complete Fourier duality](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md), take \(S_Z\) as there, \(S_Z(0)=1\), and define
\[
     P_i(W)=\left(s_i/S_Z^d\right)(W-Z).
\]
The right hand side is an elliptic function in \(W\), with its only possible pole at \(W=O\); the two flat multipliers cancel since \(dZ=O\). These are algebraic numerators. For example \(S_Z(z)^2=(x(z)-x(Z))\sigma(z)^2\), and \(s_i/\sigma^d\) is rational by the explicit division polynomials of the two sections. Algebraic translation by \(Z\) preserves algebraicity. These \(P_i\) give exactly \(s_i(z)=S_Z(z)^dP_i(Z+z)\); no invariance under translation by \(Z\) is assumed.

For \(a=\pi^k,\ \bar a=V^k,\ N=p^k\), let \(P_k\) be the primitive connected point with cyclotomic label \(\zeta_N\). On \(E[\bar a]\times E[a]\) use
\[
 e_{dN}(t,v)=\exp(dN(\bar t v-t\bar v)/A_\Lambda).
\]
As in the duality formula, define \(t_c\in E[\bar a]\) by \(e_{dN}(t_c,v)=\zeta_N^{-cj}\) whenever \([\bar a]v=[j]P_k\), and set \(Q_{k,c}=[a]t_c\). The pairing is perfect; in particular a unit label gives exact \(V^k\)-division order. For compatible \(P_k,\zeta_N\) these labels have the actual parent relation \([V]Q_{k+1,c'}=[\pi]Q_{k,c}\) for \(c'\equiv c\bmod p^k\). One way of tracking both factors of \(\pi\) is to take \(q_k\) Weil-dual to \(P_k\) in the underlying \(e_N^d\) pairing, with sign fixed above. Then \(Q_{k,1}=[\pi^{2k}]q_k\) by adjunction on the two complementary axes, and \([p]q_{k+1}=q_k\); these two identities give the displayed parent relation. The label of a point is the same for \(s_A\) and \(s_B\).

The Schur operator in the Fourier duality proof commutes with the entire level-\(d\) Heisenberg group, because \(\pi,V\equiv1\bmod2d\). It is consequently scalar on all of \(H^0(E,L^d)\), including these two sections. Its scalar is exactly \(a=\pi^k\) in the original orientation: the norm computation and the section \(S_Z^d\) bound its phase up to \(\mu_6\); the calibration by \((-y\sigma^3)^{d/3}\) removes that phase modulo 3. Here \(6\mid d\) as required, this calibrating section has value one at \(O\), and its zeros are still the three nonzero two-division points, so the integrality and orbit proof at 3 is unchanged. The same coprime-power argument at both completions gives the rigidified value of \(S_Z^d\) on the corresponding division axes. In particular the cell mass \(b^i_{k,c}=\mu_i(c+N\mathbf Z_p)\) satisfies
\[
 V^k b^i_{k,c}= S_{Z,\bar{\mathfrak p}}(Q_{k,c})^d P_i(Z+Q_{k,c}).
\]
When \(c\) is primitive both masses are nonzero, by their explicit old divisors. Their ratio is **exactly \(\mathcal U(Q_{k,c})\)**: evaluating the ratio of the two \(P_i\) at \(Z+Q\) evaluates the ratio of the original sections at \(Q\). The complete-germ equality in the same orientation is
\[
 \frac{\int_{c+N\mathbf Z_p}(1+T)^x\,d\mu_A(x)}
      {\int_{c+N\mathbf Z_p}(1+T)^x\,d\mu_B(x)}
       =\mathcal U\big(Q_{k,c}+ (a/\bar a)z(T)\big)                   \tag{1}
\]
in the characteristic-zero local Taylor ring at \(T=0\); addition on the right means translation on \(E\) using its invariant logarithm coordinate. Both reduced exponentials cancel. Formula (1) follows from the full-germ identity, including the common factor \(\bar a^{-1}\), not from interpolation of finitely many derivatives. The opposite torsion point is not substituted into a connected power series outside its domain. In particular the two measures on the same unit cells give the exact finite conditional identity
\[
 \sum_{c'\equiv c\bmod p^k} b^B_{k+1,c'}\mathcal U(Q_{k+1,c'})
                  =b^B_{k,c}\mathcal U(Q_{k,c}).                     \tag{2}
\]

For comparison with the characteristic-zero logarithmic test, use \(A_i(P)=d^{-1}D\log s_i(P)-\bar P/A_\Lambda\) in the reduced coordinate and \(B^i_{k,P}=-p^k A_i(P)\) on the true primitive division labels. Here \(D\log\) of a section is formed in its additive coordinate; the expression with the antiholomorphic correction is invariant on the torsion lift. Then
\[
       B^A_{k,P}-B^B_{k,P}=-(p^k/d)D\log\mathcal U(P).              \tag{3}
\]
At the physical \(\pi\)-place \(\mathcal U\) and its inverse are integral units at every primitive \(V\)-power point, because reduction there preserves the entire \(V\)-power order and the horizontal divisors have fixed old order. The rational \(D\log\mathcal U\) is integral there as well. The two \(B\)'s are physical units by the same conditional-mean argument as for the old sections: each nonzero primitive mass is a physical unit on this ray, since the fixed section divisor avoids the primitive point after good reduction and its common integral rigidification is a unit there. The normalized first moment on \(c+p^k\mathbf Z_p\) is therefore \(c\bmod p^k\), and in the invariant differential frame it equals one common unit times \(B^i_{k,Q}\). It follows from (3) that \(\log_p B^A_{k,P}-\log_p B^B_{k,P}\in p^k\mathcal O_\pi\). For the trivial-tame logarithmic moments \(\mathcal M_i=\int_{\mathbf Z_p^\times}\log_p x\,d\mu_i(x)\), both aggregate unit masses are zero by the common nonunit Euler identity and \(s_i(0)=0\). Approximating \(\log_p x\) on each unit cell by the logarithm of its conditional mean consequently gives
\[
  \mathcal M_B\equiv\sum_{c\in(\mathbf Z/p^k)^\times}
       b^B_{k,c}\log_p B^B_{k,Q_{k,c}}\pmod {p^k},
 \quad
  \mathcal M_A\equiv\sum_{c\in(\mathbf Z/p^k)^\times}
       b^B_{k,c}\mathcal U(Q_{k,c})\log_p B^B_{k,Q_{k,c}}\pmod {p^k}. \tag{4}
\]
A common logarithmic kernel is thus tested against two explicit, distinct multipliers. The fixed common scalar converting a conditional mean to \(B^i_{k,Q}\) drops out of both sums by the stated zero masses.

## The multiplicative norm with the same true children

For the **unnormalized** unit \(\rho\) the product formula is
\[
        \prod_{V^k T=P}\rho(T)=\rho(P).                              \tag{5}
\]
Take the split subray on which \(V\) fixes every point in the old support, a further fixed compatible ray condition. Pushforward then preserves \(\operatorname{div}\rho\). Thus the two sides of (5) differ by a constant. To find it, evaluate at \(P=O\). For \(N=p^k\) take a generator \(v\) of \(E[V^k]\) with \(Nv\in\Lambda\), and representatives \(jv,\ -(N-1)/2\le j\le(N-1)/2\). For every one of the eight old multipliers \(\eta\) there is an integer \(m\) prime to \(p\) and a period \(\tau\) with \(\eta v=mv+\tau\). Use \(\widehat\sigma(z)=e^{-|z|^2/(2A_\Lambda)}\sigma(z)\); the corresponding multiplier for a period \(\tau\) is its sigma sign times \(\exp((\bar\tau z-\tau\bar z)/(2A_\Lambda))\). The balanced norm sums make the total real metric factor in \(\rho\) exactly one. On taking the product of \(\widehat\sigma(j\eta v)\) over \(j\ne0\), the factors from the periods \(j\tau\) have signs paired at \(j,-j\). The symplectic phase has exponent proportional to \(m\sum j^2\), and
\[
   \sum_{j=-(N-1)/2}^{(N-1)/2}j^2=\frac{N(N^2-1)}{12}\in 2N\mathbf Z
\]
for odd \(N\) prime to 3. Since \(Nv\in\Lambda\), the total phase is one. Reducing \(j m v\) back to centered representatives modulo \(Nv\) introduces only paired period signs and has zero symplectic phase, because these shifts are parallel. Hence every multiplier gives the very same product over the nonzero kernel. Four numerator and four denominator copies cancel. The full product at zero includes \(\rho(O)=\rho_0\), which proves (5). Applying (5) to the true \(p\) children of a primitive parent gives
\[
      \prod_{c'\equiv c\bmod p^k}\mathcal U(Q_{k+1,c'})
                 = \rho_0^{\,1-p}\mathcal U([\pi]Q_{k,c}).            \tag{6}
\]
Thus the additive identity (2), involving the actual theta masses, and the unweighted multiplicative norm (6) have different scalar and label actions. In particular \(\log_p\rho_0=5\log_p(2/\delta)\ne0\), as \(\rho_0\) is a \(p\)-unit which is not a root of unity, but a constant logarithm has zero pairing with either of the original mass rows.

## Separation of the labels and the degree bound on multipliers

The exact ratio has expansion
\[
                   \mathcal U(z)=1+7150 z^6+O(z^{12}).               \tag{7}
\]
Indeed \(\log(\sigma(z)/z)\) has sixth coefficient \(-G_6/6=1/210\), since \(g_3=140G_6=-4\) for this Néron frame. For \(x=2^6=64,\ y=\delta^6=-27,\ c=5^6,\ l=\lambda^6+\bar\lambda^6=-286\), the difference of the four sixth-power sums is \(y(x^2-1)+(x-y)c+(x-y^2)l=1501500\). The normalized quotient has constant one, giving (7). Over the opposite connected place a primitive \(Q\) of exact \(V^k\)-order has integral formal parameter of valuation \(1/((p-1)p^{k-1})\). One uses this integral parameter, not the formal logarithm evaluated at torsion: substituting a parameter with linear coefficient one preserves the exact first unit in (7) and the later coefficients of the rational function are integral near \(O\). Thus for \(p\nmid7150\) outside the fixed bad set,
\[
      v_V(\mathcal U(Q)-1)=6/((p-1)p^{k-1}).
\]
The degree of \(K(E[V^k])/K\) is \((p-1)p^{k-1}\) and the corresponding local extension is totally ramified by the CM character on the ordinary connected line. Rotations by \(\mu_6\) fix \(\mathcal U\). The displayed valuation shows that \(\mathcal U(Q)-1\) is a uniformizer of the \(\mu_6\)-fixed local field, and that \(\mathcal U(Q)\) alone generates the global fixed field as well. Consequently (1) separates the primitive labels exactly up to their \(\mu_6\)-orbit. This separation does not give all polynomial multipliers within the space of ordinary physical tests.

For instance, at a point of exact annihilator \(3\lambda\), the denominator section \(s_B\) has precisely one simple zero and the numerator \(s_A\) is nonzero. At a point of exact annihilator \(10\) the roles are reversed, again with a simple zero. This follows immediately from the two complete degree-360 kernel divisors. Therefore \(s_B\mathcal U^j\) is a global holomorphic section of this same line for integer \(j\) exactly when \(0\le j\le1\). More generally in degree \(360h\) the indicated family \(s_B^h\mathcal U^j\) is holomorphic precisely for \(0\le j\le h\), \(h\ge1\). Interpolating arbitrary functions of the separating label by taking large powers of \(\mathcal U\) therefore changes the physical input. Equations (1)–(7) establish the two weighted tests on precisely the same labels at every level; they do not show that either limiting moment in (4) is nonzero at infinitely many primes.


## Passage from these two logarithmic moments to the usual groups

The test has the ordinary interpretation for each of the two original curves. Let \(M_i(X)\) be the Mellin series on the trivial tame component, with \(\langle x\rangle=(1+p)^{\ell(x)}\) and kernel \((1+X)^{\ell(x)}\). Then \(M_i(0)=0\) and \(\mathcal M_i=\log_p(1+p)M_i'(0)\). Put \(n_r=(p-1)p^r\). Use [the primitive ordinary interpolation and the Selmer bound](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), together with [the two actual binary axes, (6)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) for \(E_{225}\), and [the scalar-five construction for \(E_{-200}\)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) with its own rank-zero reference. Here is the order argument explicitly. On this split ray \(12\mid n_r\), so the complete tame vectors are precisely those giving the real Hermite coefficients. The corresponding central-value ratio, after division by its rank-zero comparison, has valuation twice that of the ratio of the derivatives of the two sections of order \(n_r\). The fixed constants and the fixed nonzero CM scalings raised to \(n_r\) are units after the finite exclusions. The exponents \(\delta^{n_r}\), \(2^{n_r}\) from the common polarization are units as well. In the formal-group measure the same ordinary period to power \(n_r\) multiplies both derivatives. Removing the mass of \(p\mathbf Z_p\) multiplies them by the common factor \(1-V^{-1}(\pi/V)^{n_r}\), a unit for \(n_r>0\). Thus the valuation of the Hermite ratio is exactly that of the two bounded unit-restricted Mellin specializations at \(X_r=(1+p)^{n_r}-1\). For the rank-zero reference its base specialization is nonzero: its degree-\(d\) section has nonzero value at zero and the base Euler factor is \(1-V^{-1}\ne0\). Consequently the reference Mellin valuations are constant for large \(r\). The primitive ordinary Katz interpolation for the same reference likewise has nonzero base specialization. Both ordinary parameters have valuation \(r+1\) along this sequence, as in the ordinary Selmer bound. Comparing the eventual slopes of the valuations therefore gives the ordinary Katz augmentation order of the curve as twice \(\operatorname{ord}_X M_i\) whenever the latter is finite. In particular \(\mathcal M_i\ne0\) implies ordinary Selmer corank at most two, hence finiteness of the corresponding whole usual \(\Sha(E_i/\mathbf Q)[p^\infty]\) by the two independent rational points and cofiniteness. The reference need only be nonzero in this slope argument. It supplies no nonvanishing of either of the two sums in (4).



## 同号补篇：全部六倍角权及两类惰素数

完整原稿见 [全部六倍权的原位归一](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md)。两份独立审查和主审均已逐处核验；本补篇扩展原充分判据的素数范围，不宣称无穷非零。

# The same scalar-five theta rows in every angular weight divisible by six

Write \(E_d:y^2=x^3+d\), \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\). Compare the two physical pairs \((E_{-200},E_{25})\) and \((E_{225},E_{5625})\), in this order of numerator and reference. The [old five-adic row](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) and the [two binary axes, (6)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) used weights \(12\mid n\). The positive Hermitian scalar remains 5 and the same finite eigenvectors compute the primitive value when \(n\equiv6\bmod12\) as well.

Let \(\chi=\phi_{25}N^{-1/2}\) be the splitting character with infinity component \(|z|/z\). For each curve \(C\) above denote its unitary Hecke character by \(u_C=\phi_C N^{-1/2}\). In the scalar-five construction choose the same baseline toric character \(\eta_{C,0}\) used for that curve, so that \(\chi\widetilde\eta_{C,0}=u_C\), where \(\widetilde\eta(z)=\eta(z/\bar z)\). For \(n\) a nonnegative multiple of six put \(\eta_{C,n}=\eta_{C,0}(\chi|_T)^n\), \(T=\ker N\). Then
\[
 \chi\widetilde\eta_{C,n}=u_C\chi^{2n}=u_C^{2n+1}.
\]
Here the final equality uses that \(u_C/\chi\) is the known finite sextic twist, so its \(2n\)-th power is trivial. This includes both the pulled-back quadratic character of \(E_{-200}\) and the cubic characters at 3 and 5 for the positive pair.

At each finite nonsplit place the torus consists of units and \(\chi\) on units takes its values in \(\mu_6\). Thus \(\eta_{C,n}\) and \(\eta_{C,0}\) are exactly the same character of the full local torus, including the principal subgroup at 3. The local Weil representations have the same fixed splitting \(\chi\), so the physical eigenvectors and their norms are unchanged. One can also check the root-number formula directly at the old uniformizers. At 2 and 5 the rational uniformizers have unramified unitary value \(-1\) for \(\chi\). At 3 one may have \(\chi_3(\delta)\in i\mu_6\) in the chosen embedding, but \(\chi_3(\delta)^{2n}=1\) since \(12\mid 2n\). Equivalently \(\delta/\bar\delta=-1\) in \(T_3\). There is no change of its ramified test or of its dichotomy sign. All good nonsplit places are unramified. At split good places the character on a uniformizer may vary and its primitive Euler factor must be kept; the unramified comparison in Yang's Corollary 2.14 keeps the spherical Schwartz function fixed. At infinity it is the same positive oscillator and the actual \(n\)-th Hermite vector; \(n\) is even. The class-number-one torus sum over the units uses the unchanged six relative phases because \(\epsilon^n=1\) for every \(\epsilon\in\mu_6\). These checks apply directly to [Yang's central-value formulas, (2.12)–(2.19) and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

Use the common physical degree 360 on \(E_1\), writing \(J_C(n)\) for the invariant derivative of order \(n\), with its full factorial. For the negative pair one can take \(h_{-200}(\delta z)\) and \(G_{25}(2\delta z)\). For the other pair one takes \(s_{225}(2z)\) and \(a_{5625}(2z)\), with the same fixed choices and nonzero scales as for the positive binary axes. The fixed constant \(-27/64\) used in comparing the two target measures is a unit outside 2 and 3 and can be retained. Within each pair the archimedean Hermite normalization and the real variable scale are the same. The finite Schwartz norms and the initial model constants are fixed. Complex conjugation fixes the chosen original rows in the real Hermite calculation: at 3 conjugation sends \(f_{w_0 k}\) to \(f_{w_0\bar k}\), with \(w_0=\delta/9\), and conjugates its coefficient to the coefficient at \(\bar k\); the high true wave is fixed after reindexing. The dyadic and five-adic rows have the same real structures as at \(n=0\). The explicit sections use a common algebraic frame, with their relative real scales fixed up to a single algebraic number and powers of fixed period ratios upon using primitive \(H_C(n)\). Consequently at all sufficiently large primes, when the reference derivative is nonzero,
\[
 v_p\!\left(\frac{H_C(n)}{H_{C_0}(n)}\right)
   =2v_p\!\left(\frac{J_C(n)}{J_{C_0}(n)}\right),\qquad 6\mid n .       \tag{1}
\]
The fixed constants are the ones in the previously calibrated formula on \(12\mid n\); extending to \(n\equiv6\bmod12\) does not require a new calibration. All the changes just tracked are common archimedean factors or the actual unramified primitive Euler factors in the two central values. The equality of valuations follows from the unchanged identity of absolute squares, with the same coefficient embedding on both real rows. There is no assertion here that the individual varying factorial is a unit.

For every sufficiently large inert prime \(p\), put \(n=p+1\). The complete degree-360 restricted-power calculation gives \(J_{C_0}(p+1)\equiv360\kappa_p J_{C_0}(0)\pmod p\), where \(\kappa_p\) is the nonzero Cartier coefficient of \(x\,dz\). Both reference centers are nonzero and are units after excluding finitely many primes. The target derivatives belong to \(p\mathcal O\) since their centers vanish. The primitive \(H_{C_0}(p+1)\) is a unit as well, by the [two-slot supersingular reduction](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md). In [the primitive signed specialization](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) the original local CM curves are integrally isomorphic over \(K_p\) within each pair: use a square root of \(-2\) for the negative pair and a cube root of 5 for the positive pair. Both local Frobenii over the rational uniformizer are \(-p\). The extra finite twist is killed by \(6\mid n\); the anticyclotomic tame part is killed by \(p+1\mid n\). Thus the same signed generator, first-level norm, factorial and dual-exponential period occur on both sides of the ratio. The actual principal-unit parameter at \(n=p+1\) has valuation one. The rank-zero series is an integral unit away from fixed primes. The ordinary or signed Selmer bound and parity for each of the two rational rank-two curves therefore imply
\[
 \Sha(C/\mathbf Q)[p^\infty]\text{ infinite}
 \quad\Longrightarrow\quad
 J_C(p+1)\in p^2\mathcal O
 \qquad(p\text{ inert and sufficiently large}).                       \tag{2}
\]
This includes the inert progression \(p\equiv5\bmod12\).

At a good split prime, \(p+1\equiv2\bmod6\). The same fixed sections are \(\mu_6\)-invariant, so \(J_C(p+1)=0\) identically in characteristic zero. In particular if both curves had infinite usual primary groups for all but finitely many rational primes, the fixed degree-360 sections would satisfy \(J_C(p+1)/p\equiv0\bmod p\) at almost all rational primes. This conclusion concerns the one indicated derivative at \(O\). It gives no vanishing of the whole connection or its \(p\)-curvature.
