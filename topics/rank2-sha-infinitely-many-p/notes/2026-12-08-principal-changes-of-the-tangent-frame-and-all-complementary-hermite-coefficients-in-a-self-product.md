# Principal changes of the tangent frame and all complementary Hermite coefficients in a self-product

Use the [opposite primitive products, (4)–(6)](2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md) at a sufficiently large inert \(p\), and take either of the two actual rank-two degree-360 sections \(s=s_i\). Both variables in the product are this same section. Its normalization is the one fixed there: \(s(0)=0\), it is even, invariant under the six rational CM unit rotations, and its first nonzero Taylor term has degree six. Write \(e=p+1,\ J(j)=s^{(j)}(0)\). Put \(a(\lambda,k)={\cal H}_{ii}(V_{\lambda,k})\) for the normalized self-dual vacua in that calculation and take the residues of these fixed-denominator values in \(\overline{\mathbf F}_p\). In fact all these values are rational. Complex conjugation of the two original Gaussian-normalized sections takes the line \(\lambda u_k\) to \(\bar\lambda u_{-k}\). Interchanging the two identical factors takes it to \(\lambda^{-1}u_{-k}\); the reparametrization of \(x\) on the line does not contribute a Weyl scalar since the line is isotropic. We have \(\bar\lambda=-\lambda^{-1}\), and a sign in the second slot fixes the even original section. The values were already shown to lie in \(K\); these symmetries prove the rationality assertion separately at each neighbor. A rotation in \(\mu_6\) in the second slot likewise preserves \(a\).

For \(b=0,1,2\) use the \(k\) moments \(m_b(\lambda)=\sum_{k\in\mathbf F_p}k^b a(\lambda,k)\bmod p\). The contribution to the physical Green trace at one half its second moment uses every residue line. One has
\[
       m_0(\lambda)=0,\qquad
       m_1(u\lambda)=m_1(\lambda)\ (u\in\mu_6),\qquad
       m_1(\lambda^{-1})=-m_1(\lambda).                               \tag{1}
\]
Indeed the exact sum of the normalized vacua over \(k\) for **one** fixed \(\lambda\) equals the unshifted product vacuum by additive orthogonality. Its value is \(s(0)^2=0\). The other two equalities follow from the preceding actual symmetries; the negative sign in the last is on the tangent coordinate.

These relations make all first-principal changes of the original frame cancel in its scalar pairing. There is a sharper question in which one first permits an arbitrary change of residual \(G(\mathbf F_p)\)-frame, \(G=\mathrm{SU}(2)\) for the unramified local Hermitian plane, and then asks whether different lifts of that frame have the same weighted pairing. The answer for this actual section is the following finite criterion:
\[
 \begin{gathered}
 \text{The \(k^2\)-pairing is independent of the lift of every residual frame}\\
 \Longleftrightarrow\quad
  J(j)\,J(e-j)\equiv0\bmod p\quad\hbox{for all }6\le j\le e-6,\ 6\mid j.
                                                                       \tag{2}
 \end{gathered}
\]
The frame changes in this statement act on the neighbor labels in the coefficient polynomial \(k^2\); the global theta functional is fixed. Validity of the right side would establish this particular invariance property. It would not by itself identify a fixed holomorphic algebraic weight carrying the full arithmetic reading. We prove the equivalence without assuming the right side.

## The first tangent moment on a fixed residue line

Keep the same primitive root \(\epsilon\), integer \(c\bmod p\) and physical map \(v\mapsto P_v\) as in (4)–(5) of the opposite primitive products. For a fixed norm-minus-one Teichmüller \(\lambda\) write
\[
 b_\lambda(n)=\sum_{\substack{x\in\mathbf F_{p^2}^\times\\cN(x)=n}}
                  \widehat s([x]/p)\widehat s(\lambda[x]/p),
 \qquad
 M_1(\lambda)=\sum_{k=0}^{p-1} k\,a(\lambda,k).
\]
Here \([x]\) denotes the multiplicative lift. This is a coupled angular sum on one fixed graph, before summing the \(p+1\) distinct graph slopes. By the original tangent Fourier identity and \(m_0=0\) in characteristic zero,
\[
        M_1(\lambda)=
                  \sum_{n\in\mathbf F_p^\times}\frac{b_\lambda(n)}
                                                       {\epsilon^n-1}. \tag{3}
\]
The geometric sum gives \(\sum_{k=0}^{p-1} k\epsilon^{kn}=p/(\epsilon^n-1)\), canceling the \(p^{-1}\) in the normalized vacuum. The sign thus follows the original (5) convention in which the Weyl multiplier is \(\epsilon^{k cN(x)}\). Each \(M_1(\lambda)\) has the fixed denominator of the finite table. To identify its residue one also needs the individual summands in (3) to be integral in the ramified evaluation field, not just this final sum.

Choose integral coordinate \(t=-x/y\) at \(O\) and denote its Néron logarithm by \(z(t)=t+O(t^2)\). Put
\[
 w(t)=\frac1{p^2-1}\sum_{v\in\mu_{p^2-1}}v^{-1}[v](t).
\]
Here \([v]\) in this formula is the CM formal endomorphism for the full unramified quadratic integer \(v\). This is an integral uniformizer with linear coefficient one and \(w([u]P)=u w(P)\) for every \(u\) in that group. Thus in characteristic zero \(z=w+O(w^{p^2})\) by equivariance of the Lie logarithm: all higher exponents are \(1\bmod(p^2-1)\). We only use this Lie expansion for finite coefficients, without evaluating the logarithmic change back at an actual torsion point.

For this fixed \(\lambda\) there is an integral formal germ with Lie expansion
\[
 G_\lambda(t)= s(z(t))s(\bar\lambda z(t)),\qquad
 G_\lambda(t(P_v))=\widehat s(v)\widehat s(\lambda v)
                    \quad (v=[x]/p,\ x\ne0).                        \tag{4}
\]
To justify integrality and the evaluation, use the same \(B=S_Z^{360}\), \(f=s/B\) as in the real cyclotomic descent. Approximate \(\bar\lambda\) by algebraic integers \(a_\nu\) tending to it at \(p\), all congruent to one on the fixed old stabilizers. The multiplication functions \(r_{a_\nu}(t)=B(a_\nu z)/B(z)^{a_\nu\bar a_\nu}\) are integral about \(O\), with constant one: the normalized Cartier divisor of their numerator and denominator is supported away from \(O\) on the good special fiber, and their value at \(O\) fixes the vertical coefficient. Each finite coefficient in the Lie expansion tends to the one of \(B(\bar\lambda z)B(z)\) since \(N a_\nu\to-1\). Coefficientwise convergence therefore gives an integral limit in the \(t\) chart. At \(P_v\) with positive \(t\)-valuation the tails are uniformly small by integrality. The actual rigidifying factor has
\(b(v)b(\lambda v)=r_{a_\nu}(P_v)b(v)^{1+Na_\nu}\) for sufficiently advanced approximations, with full numerator congruence modulo \(p^2\). Its last power tends to one because \(b(v)\) is a principal \(p\)-adic unit and \(1+Na_\nu\to0\). Multiplying by \(f(P_v)f([\bar\lambda]P_v)\) proves (4), including every old factor. All integrality here is at the fixed study place.

Define the polynomial over the residue field
\[
        P_{s,p}(Y)=
         \sum_{\substack{6\le j\le e-6\\6\mid j}}
             \frac{J(e-j)}{(e-j)!}\frac{J(j)}{j!}\,Y^j \pmod p.       \tag{5}
\]
These factorials are all prime to \(p\). Integrality of the individual low jets follows, for example, from the fixed integral polynomial recurrence of the [Hermite degree-360 rows](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md), outside fixed primes. Equation (5) is the coefficient of \(w^e\) of the unaveraged (4) at \(Y=\bar\lambda\). The endpoints vanish because the section has a zero of order six and \(z=w+O(w^{p^2})\). Averaging (4) over the \(e\) norm-one rotations kills all exponents not divisible by \(e\) and retains exactly this coefficient. In particular for a representative \(P_n\) of the original stratum \(cN(x)=n\),
\[
          b_\lambda(n)=
               e\,[w^e]G_\lambda\,w(P_n)^e+O(w(P_n)^{2e})
\]
with integral remainder. Since \(v_p w(P_n)=1/(p^2-1)\) and \(v_p(\epsilon^n-1)=1/(p-1)\), the quotient in (3) is integral, and the indicated error after division has *strictly positive* valuation. The residues of \(w(P_n)^e/(\epsilon^n-1)\) for different \(n\ne0\) are all one common nonzero \(\kappa_p\). Indeed the division-field CM multiplier \(b\) at this unramified LT place sends the norm stratum to \(nN b\) and the chosen \(\epsilon^n\) to \(\epsilon^{nN b}\) by the Weil pairing. Its inertia realizes all such norms (the full first-layer LT inertia is \(\mathbf F_{p^2}^\times\)); it fixes the unramified parameters of \(w\). The choice within each stratum likewise does not change \(w^e\). This argument compares integral residues in a common ramified extension before reducing; it does not replace the unit by an arbitrary variable depending on \(\lambda\) or on \(n\). Consequently
\[
                m_1(\lambda)=-e\,\kappa_p P_{s,p}(\bar\lambda)
                              \quad\hbox{in }\mathbf F_{p^2}.         \tag{6}
\]
The factor \(p-1\) from the \(n\)-sum contributes its residue \(-1\). In particular simultaneous vanishing of all \(m_1(\lambda)\) is equivalent to the coefficient conditions on the right of (2): there are \(e\) different arguments and the degree is strictly less than \(e\).

## First-principal action and the other residual frames

On a norm-minus-one line \(\beta\) write the first column \((1,\beta)\). A special-unitary matrix congruent to the identity modulo \(p\) has modulo \(p^2\) the form \(1+pX\), with \(X\) of trace zero and skew-Hermitian. Its effect on the tangent label at \(\lambda\) is addition of a fixed common coordinate scale times
\[
                \frac{C+(D-A)\lambda-B\lambda^2}{\delta\lambda},
                   \qquad X=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]
The scale in (5) of the opposite primitive products is linear and nonzero. By (1), summing \(m_1(\lambda)\), \(\lambda m_1(\lambda)\), or \(\lambda^{-1}m_1(\lambda)\) gives zero, using transposition for the first sum and a nontrivial cube root rotation for the last two. Every principal change of the starting frame therefore preserves \(\sum_{\lambda,k} k^2 a(\lambda,k)\bmod p\): the first correction is twice this linear combination and the second correction is a multiple of \(m_0(\lambda)=0\) for each line.

To treat all residual frames, parametrize their smooth conic by \(\mathbf P^1_{\mathbf F_p}\). The tangent coordinate \(k\) is measured in the rational anisotropic-torus vector field which in the \(\lambda\) coordinate is a nonzero constant times \(\delta\lambda\partial_\lambda\). Its zeros on the geometric projective line are two different degree-two-conjugate points; neither is an \(\mathbf F_p\) point. In a rational affine coordinate \(s\) this vector field is \(H(s)\partial_s\) with \(H\) an irreducible quadratic and nonzero leading coefficient \(H_\infty\); that leading coefficient is the homogeneous value at infinity. The tangent fields of the whole Lie algebra are the \(q(s)\partial_s\) for arbitrary quadratic forms \(q\) of degree at most two. For example the projective action of \(\mathrm{SL}_2\) gives \(c_0+c_1s+c_2s^2\) with all three coefficients free in characteristic \(p>3\). The first congruence subgroup realizes every such infinitesimal action, by lifting the Lie matrix modulo \(p^2\) and smoothness. In particular its shifts in units of the physical frame are \(q/H\).

For a lift of a residual projective matrix \(g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), define \(H_g(s)=H(as+b,cs+d)\) in the homogeneous binary notation. Reducing the transformation of the \(p\)-level affine fibers gives an affine map
\[
       k\longmapsto J_g(s)k+\beta_g(s),\qquad
       J_g(s)=\det(g)H(s)/H_g(s).
\]
Indeed \(g'(s)=\det(g)/(cs+d)^2\) and the two tangent scales are \(H(s)\) and \(H(gs)\). The offset \(\beta_g(s)\) measures the difference between the chosen Teichmüller basepoints; no vanishing of this offset is assumed. Precomposing with a principal frame change adds \(J_g(s)q(s)/H(s)\). Upon comparing the two squared weights, the terms with \(\beta_g\) and the whole pure squared shift vanish after contraction, since \(m_0(s)=0\) at every line. Independence under all choices of lift of \(g\) therefore requires and suffices that
\[
           \sum_{s\in\mathbf P^1(\mathbf F_p)}
               m_1(s)\frac{H(s)q(s)}{H_g(s)^2}=0
             \quad\text{for all }q.                                  \tag{7}
\]
We suppressed the common nonzero factor \(2\det(g)^2\). Values at infinity in (7) are ratios of homogeneous forms of equal degree.

The conjugate pair of roots of \(H_g\) ranges over all nonsplit pairs as \(g\) varies: the image of the split derived group is \(\mathrm{PSL}_2(\mathbf F_p)\), transitive even on \(\mathbf P^1(\mathbf F_{p^2})\setminus\mathbf P^1(\mathbf F_p)\). For example the stabilizer of one such point in \(\mathrm{PGL}_2(\mathbf F_p)\) is its nonsplit torus of order \(p+1\); the determinants of its representatives have both squareclasses by the finite norm, so the stabilizer index in the derived projective group is the same \(p^2-p\). Extend the \(q\)-coefficients in (7) to \(\mathbf F_{p^2}\) by linearity. For \(H_g(s)\) a multiple of \((s-\gamma)(s-\gamma^p)\) take \(q=(s-\gamma^p)^2\). As \(g\) varies this makes
\[
     D(T)=m_1(\infty)H_\infty+
                  \sum_{s\in\mathbf F_p}\frac{m_1(s)H(s)}{(s-T)^2}
\]
zero at all \(p^2-p\) points \(T=\gamma\). On multiplication by \((T^p-T)^2\) its numerator has degree at most \(2p\). Thus the rational function is identically zero; its double-pole coefficients at the rational points force every \(m_1(s)=0\), and its remaining constant gives \(m_1(\infty)=0\). Conversely these vanishings imply (7) for every frame. This proves (2) by (6). In contrast, the cancellation in the starting frame above needed no such vanishing.

The products in (5) are between original lower Hermite coefficients. Their joint behavior at complementary \(p+1\) weights is not determined by an individual fixed nonzero coefficient. Neither their vanishing nor nonvanishing at varying primes directly supplies a failure of the original integer divisibility in the physical frame.
