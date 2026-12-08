# The degree-ten vacuum and the marked Wronskian for the original rank-two curve with coefficient 225

Let \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3,\ \omega=(-1+\delta)/2\), \(E:y^2=x^3+1\), and let \(\Lambda=\Omega\mathcal O_K\) be the period lattice of \(dz=dx/(2y)\), with the same \(\Omega\) as in [the scalar-five coordinates](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Put \(A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\). Write \(\mathcal T_v^d G(z)=\exp[-d\bar v(z+v/2)/A]G(z+v)\), and \(\mathcal A_6 G(z)=\frac16\sum_{u\in\mu_6}G(uz)\). The variable in the actual new degree-90 row is \(a_{225}(z)=F_{225}(c_*\delta z/4)\), as in [the two positive binary axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). We retain the original low dyadic vector \(u_-\), the original odd vector \(v_5\) at five for the cubic splitting of \(E_{25}\), and all good spherical factors.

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

The two complete vacuum tests underlying the \(E_{81}\) and \(E_{324}\) second-coordinate rows are, up to their respective nonzero scales, \(X(z)=\sigma(z)^2x(z)\) and \(S(z)=\sigma(z)^2\). They form a basis of \(H^0(E,\mathcal O(2[O]))\) in this frame. For the second test one can verify the assertion directly as for the first: after removing the third-place high translate the dyadic cubic lines are the two orthogonal eigenlines in the same vacuum, with the same \(2\mathcal O_2\) invariance. Both resulting theta series are nonzero by their CRT finite coefficients and Fourier uniqueness. Their rational cubic characters differ at two, so they have distinct cubic eigencharacters before division by \(\sigma^2\); only \(1,x\) are possible functions by the degree bound. The first line is \(X\) by [the fixed three-division calculation](2026-12-08-the-two-six-element-graphs-and-the-rank-zero-sections-at-the-original-three-division-point.md). The other line is therefore \(S\). This argument concerns the vacuum before restoring its own high three-adic character; in the marked single-center formulas those finite weights must still be retained when forming an entire orbit sum.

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
