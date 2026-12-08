# R1420 — 两原秩二曲线的四个完整旧交换与两个真signed单位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-four-old-translates-of-one-mixed-definite-form-and-two-signed-units.md)。以下保留全部证明正文。

# Four old translates of one definite form and two signed units for the two original derivatives

Use the degree-\(360\), scalar-five oscillator on \(E:y^2=x^3+1\) over \(K=\mathbf Q(\sqrt{-3})\). Denote four rational curves \(y^2=x^3+d\) and their original unary rows by
\[
       A=225,\qquad D=-200,\qquad 0=25,\qquad O=-1800 .
\]
The subscript \(0\) always means the rank-zero common reference with \(s_0(0)=1\); \(O\) is a second rank-zero curve. Both \(A,D\) have rank two with their physical zero masses. The original exact descents, signs and the nonzero primitive central values for both reference curves are recorded in the [fifty-four twist certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). We use the \(A,D,0\) frame of the [fixed projective table](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md). We fix the remaining scale of \(O\) below, and write \(o=s_O(0)\ne0\).

Let \(G=\mathrm{SU}(x\bar x+y\bar y)\). For \(v=2,3\) put \(w_v=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) at the one indicated place, identity everywhere else. On the original ordered class function \(\varphi=\Phi_{AD}\), the four fixed right translates are exactly
\[
            \varphi=\Phi_{AD},\qquad R(w_2)\varphi=-\Phi_{O0},
       \qquad R(w_3)\varphi=\Phi_{0O},\qquad
            R(w_2w_3)\varphi=-\Phi_{DA}.                             \tag{1}
\]
They share their entire good projective Hecke system. In particular the first translate at 2 and the translate at 3 have nonzero masses at the original identity class. The untransformed function has mass zero there. No local translate in (1) acts on the study-prime Gross orbit. The earlier positive norm-five change of binary polarization used a different input and projected it onto two summands. Formula (1) acts directly on one product of the two rank-two target rows in the original scalar-five space.

## The four ordered tensors

Keep the unitary splitting \(\chi=\theta_{25}\) of the original one-variable oscillator. Write the other unitary CM characters as \(\theta_i=\chi\widetilde\eta_i\), where \(\widetilde\eta_i(a)=\eta_i(a/\bar a)\). Let \(\nu\) be the cubic character on the norm-one torus associated to the ratio \(225/25=3^2\), and let \(\vartheta(a/\bar a)=\chi_{-8}(Na)\) be the quadratic character associated to \((-200)/25=-8\). With the same CM orientation, the four torus characters are respectively \(\nu,\vartheta,1,\nu\vartheta\). The last identity holds on the full ideles: \((-1800)/25=3^2(-8)\), and the two geometric twist isomorphisms use the same sixth-root convention. In particular \(\theta_A\theta_D=\theta_0\theta_O\) at *all* places, not just on good traces.

Here are the local vectors in a common factorization, including their signs under negation of the unary variable. Representatives can be chosen once at every fixed place. At 2 let \(u\) be the original even reference vacuum \(e_0-c_+e_1\), and \(u'\) the original even high \(-8\) wave \(\frac12\sum_{g\in\mu_6}D_{g/2}u\). They are distinct functions on the dyadic lattice. At 3 let \(l\) be the odd difference of the two low centers at \(1/3,-1/3\). Let \(h\) be the actual signed conductor-four row on the centers \(w_0g,\ w_0=\delta/9,\ g\in\mu_6\), with \(\gamma(\omega)=\omega,\ \gamma(-1)=-1\), using the coefficients of (5) of the [two original positive axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). At 5 denote by \(v_5\) the original **odd** cubic vector, in the \(E_{25}\)-splitting, of (5) of the [five-adic Gaussian calculation](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md).

| Unary row | 2 | 3 | 5 |
|---|---|---|---|
| \(0\) | \(u\) | \(l\) | \(v_5\) |
| \(A\) | \(u\) | \(h\) | \(v_5\) |
| \(D\) | \(u'\) | \(l\) | \(v_5\) |
| \(O\) | \(u'\) | \(h\) | \(v_5\) |

Indeed the cubic twist by \(3\) is locally a cube at 2 and 5. At 2 this follows by Hensel on the odd unit 3, at 5 by cubing on the residue units and Hensel. At 3 the quadratic twist \(-2\) is a square, again by Hensel. At the inert prime 5 its unramified quadratic norm character is also trivial on the full local norm-one test: the valuation of a norm from \(K_5\) is even. Thus the complete \(O\)-vector uses exactly the dyadic test of \(D\) and the high triadic test of \(A\), including its \(\mu_6\) phases and ramified conductor. At all other finite places take the common spherical test, and at infinity take the same positive Gaussian. An unramified change of character at a good split place changes the Euler factor according to that character; it leaves the spherical Schwartz vector the same. This gives the true primitive oscillator row for \(O\) in Hermitian parameter 5. The global Yang identity for the mass in this space has nonzero local projections, and \(L(E_{-1800},1)\ne0\); hence its actual center is nonzero. The finite theta test is not inferred from rank zero alone.

To specify constants, take the raw tensors in this table with the fixed common spherical and archimedean normalizations. If the three previously fixed scalar multiples are \(l_A,l_D,l_0\), choose the raw \(O\) row with multiple \(l_O=l_A l_D/l_0\) on the same physical oscillator argument. This fixes its scale at all the \(p\)-power labels simultaneously. The three given rows are in the common CM theta basis with fixed algebraic ratios of their absolute scales, so this gives the same integral-frame comparison outside fixed primes. One can alternatively normalize \(s_O(0)=1\) and multiply all occurrences of \(\Phi_{0O},\Phi_{O0}\) in (1) by the same fixed nonzero constant. The four rows use the same degree \(360\) in their common argument: both local lattice slots of the new wave are fixed by the intersection of the dyadic and triadic invariance lattices of the original two, and a common prime-to-\(p\) period cover may always be used for their tensor evaluation. More intrinsically all identities use the raw unary old functions and the same argument of the rational Weyl functional; no additional flat characteristic is introduced by choosing a lower individual period for \(O\).

## The signs of the two actual translations

Write \(J_v S(x,y)=S(y,-x)\) in the binary Schrödinger polarization. The intertwining property of the Weil representation implies \(\omega_G(w_v)=\varepsilon_v J_v\), with one scalar for the entire local oscillator. In particular it is independent of the test, its conductor and the study prime. We compute it for the genuine splitting; a restriction to the linear-change-of-variables formula alone would not identify the two splittings on the intersection.

Use the [true quaternionic transfer for \(E_{75}\)](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md). In \(B=K+jK,\ j^2=-1\), our \(w\) is left multiplication by \(j\) or \(-j\) according to the orientation of the substitution. They give the same action here: the center on the quaternionic representation is trivial, and the simultaneous parity of every row pair in the table is even. The ordered \(A,0\) vector is nonzero and belongs to \(\pi_{75}\); its full torus character is \(\Omega^{-1}\), \(\Omega=\theta_{75}/\theta_{25}\).

At \(2\) the scalar \(25\) is a sixth power, and \(3\) is a cube. Thus \(\pi_{75,2}\) is the quadratic twist of \(\pi_{1,2}\) by \(\chi_3(\det)\), where \(\chi_3\) belongs to \(\mathbf Q_2(\sqrt3)\). Indeed the sextic parameters \(75\) and \(3^3\) have sixth-power ratio in \(\mathbf Q_2\). On \(K_2^\times\), \(\Omega=\chi_3\circ N\). After removing the twist the \(A,0\) vector has trivial torus character. The representation \(\pi_{1,2}\) is compactly induced from the inflation of the sign of \(\mathrm{GL}_2(\mathbf F_2)\) on the stabilizer of the vertex \(\mathcal O_{K,2}\), with trivial central character. Units in the nonsplit torus reduce to a group of order three at this vertex, so the center vector is torus-invariant. This is the entire trivial torus line by toric multiplicity one. Write \(j=\lambda c\) on the lattice, with \(c\) the nontrivial conjugation and \(N\lambda=-1\). Its residue is a transposition multiplied by a three-cycle or identity. Its sign is \(-1\). The removed twist at \(j\) is \(1\) because \(\operatorname{nrd}j=1\). On the original \(u\otimes u\) the bare \(J_2\) acts by \(+1\); hence \(\varepsilon_2=-1\).

At \(5\), \(\Omega\) is trivial on \(K_5^\times\): \(3\) is a cube in \(\mathbf Q_5^\times\) and acquires a square root in its unramified quadratic extension. The compact type of \(\pi_{75,5}\) is the same as for \(\pi_{25,5}\). The tame parameter on \(\mathbf F_{25}^\times/\mathbf F_5^\times\) has order three, as in the original five-adic row. Its inflation is the cuspidal representation \(\rho_\theta\) of \(\mathrm{GL}_2(\mathbf F_5)\) attached to this regular character. For clarity the primitive central twist from a uniformizer does not affect a unit \(j\). On the six-element nonsplit torus \(T\) modulo center, the character average for the trivial line is one. Indeed the identity contributes \(4\) and the five other class elements contribute \(-\sum_{t\ne1}(\theta(t)+\theta(t)^{-1})=2\). The \(j\)-trace on this line is \(|T|^{-1}\sum_t\operatorname{tr}\rho_\theta(tj)\). Write \(j=\lambda c\) as before. Half of the classes have \(N(t\lambda)\) square in \(\mathbf F_5^\times\); these are split regular with trace zero. For the others the eigenvalues are \(\alpha,-\alpha\) with \(\alpha^2=N(t\lambda)\) and \(\alpha^5=-\alpha\). Its class in the six-element torus has order two. Thus the cuspidal character value is \(-\theta(\alpha)-\theta(-\alpha)=-2\). The resulting trace is \(-1\). This compact torus line remains the unique line of the full local representation. Now \(v_5\otimes v_5\) has \(J_5\)-eigenvalue \(-1\), and so \(\varepsilon_5=1\). The finite cuspidal character values are the regular semisimple formula for the nonsplit torus. For the depth-zero compact induction and the finite character formula see [Mieda, Definitions 5.1–5.2 and Theorem 5.3](https://www.ms.u-tokyo.ac.jp/~mieda/pdf/explicit-LLC.pdf) and [Deligne–Lusztig, §§7–8](https://publications.ias.edu/sites/default/files/Number27.pdf).

At the good finite places the spherical vacuum is fixed by the integral \(w\) and also by \(J_v\). At infinity the positive equal Gaussians are fixed by \(G(\mathbf R)\) and by ordinary real rotation. Finally \(w\) is rational and rational substitution preserves the global Schwartz theta functional, with its rational splitting. Applying the functional to an ordinary test with nonzero theta sum, or comparing the two rational lifts, gives \(\prod_v\varepsilon_v=1\). Consequently \(\varepsilon_3=-1\). At 2 both unary functions have positive parity. At 3 both have negative parity. Applying the two calibrated interchanges now proves (1), before any averaging at the wild prime.

## Two signed units and a cubic coefficient

Use the fixed signed coordinate \(T\) and \(\iota T=(1+T)^{-1}-1\). For each pair \(i,j\) write \(N_{ij}\) for its actual signed Gross distribution. Denote \(Q_i=N_{i0}/N_{00}\), with \(Q_0=1\). The full finite orbit identity gives
\[
 N_{ij}/N_{00}=Q_i(T)Q_j(\iota T),\quad
 Q_A(0)=Q_D(0)=0,\quad Q_O(0)=o .
 \tag{2}
\]
It applies also to \(O\): for the tensor in the table the finite primitive Fourier sum is the product of the very same individual opposite-torus periods, and its reference is the same \(00\) integral unit. All individual measures are bounded after the same reference division, by the finite-orbit comparison of the projective table (equivalently the signed comparison with a fixed rank-zero row). The \(O\) row differs from \(0\) by a fixed sextic twist which is trivial over the study completion \(K_p\), for inert \(p>5\): units in \(\mathbf Q_p\) have cube roots in \(\mathbf Q_p\) and square roots in \(K_p\). The fixed old smoothing may be taken independently prime to all four conductors; the primitive reference normalization of masses gives \(Q_O(0)=s_O(0)/s_0(0)\). Precisely, (6) of the projective-table construction gives \(N_{ij}(0)=(p+1)s_i(0)s_j(0)\). This is the finite spherical sum with its normalized old vectors. Hence \(N_{00}(0)=p+1\) and no separate Euler factor occurs in (2). In particular \(o\) is a fixed algebraic unit away from finitely many primes. All subsequent quotients are taken there.

Let \({\cal J}_v=-R(w_v)\), whose action is exactly \(J_v\) at \(v=2,3\), and form the signed distribution \(W_{s,t}\) of \((1+s{\cal J}_2)(1+t{\cal J}_3)\Phi_{AD}\), divided by \(N_{00}\), for \(s,t\in\{1,-1\}\). On this subspace the two operators are commuting involutions. Apart from the common harmless factor four these are exact local normalizer eigenprojections; the eigenvalues of the genuine \(R(w_2),R(w_3)\) are \(-s,-t\). By (1)–(2),
\[
 W_{s,t}=Z+sQ_O-tQ_O^\iota-stZ^\iota,\qquad
 Z=Q_A Q_D^\iota,\quad H^\iota(T):=H(\iota T).                    \tag{3}
\]
In particular \(W_{+,-}(0)=2o\), \(W_{-,+}(0)=-2o\), so **both entire projected distributions are units**. Put \(a_j=[T^j]Q_A,\ d_j=[T^j]Q_D\). The two nonzero-mass projections give
\[
 [T^2]\left(\frac{W_{+,-}}{-W_{-,+}}-1\right)
       =-\,\frac{2a_1d_1}{o}.                                       \tag{4}
\]
Indeed \(W_{+,-}=X+Y,\ W_{-,+}=X-Y\) for \(X=Z+Z^\iota\) and \(Y=Q_O+Q_O^\iota\). The ratio minus one is \(2X/(Y-X)\). Its linear term is zero and \([T^2]X=-2a_1d_1\). For both equal-sign projections the \(O\) contributions cancel on addition, giving a different coefficient:
\[
 [T^3](W_{+,+}+W_{-,-})=4(a_1d_2-a_2d_1).                          \tag{5}
\]
This follows by expanding \(Z-Z^\iota\) through degree three, keeping the quadratic term of \(\iota T\). A nonzero value of (4) puts both curves through their original usual-primary criterion at that prime. A nonzero value of (5) puts at least one through it. The two rank-zero unit masses do not determine either coefficient.
