# R1700 — The complete ordinary tangent on one etale fiber of a fixed connection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md)。以下保留全部证明正文。

# The complete ordinary tangent on one étale fiber of a fixed differential equation

Use the original section \(C=s^dR\), \(d=90,\ R=P_{225}(x^3)\), on \(E_1:y^2=x^3+1\). Write \(D=d/\omega\) for the invariant derivative. At a sufficiently large split prime \(q=\pi a\) choose \(\pi\) to induce the absolute Frobenius on the native special fiber, as in the [first-level formula for the first digit](../notes/2026-12-10-the-first-ordinary-logarithmic-moment-from-the-dual-frobenius-kernel-and-the-marked-theta-derivative.md). Write \(s_a(P)\) for the actual sigma marking of opposite division points. For their fixed complex uniformization let \(Z(P)=\zeta(z_P)-\bar z_P/A_\Lambda\), viewed at the native place through its algebraic torsion value. Take \(\log_\pi q=0\), and let \(k_j=\eta_\pi^j/a^j\) be the scalar of the actual level-\(j\) cylinder formula.

Define rational functions independently of the study prime by
\[
 A_0=R,\qquad A_1=-DR/d,\qquad
 A_k=-\big(D A_{k-1}+(k-1)x A_{k-2}\big)/d\quad(k\ge2).
\tag{1}
\]
All are integral on the good affine curve away from a fixed finite set of primes, since \(Dx=2y,\ Dy=3x^2\). The **whole** first logarithmic moment on the units, in the coordinate \(\log\langle b\rangle/\log(1+q)\), satisfies
\[
 \boxed{\displaystyle
  \frac{\log(1+q)}{k_1}\,m_\pi
     =\sum_{0\ne U\in E_1[a]}s_a(U)^d
          \left(R(U)\log_\pi Z(U)
                -\sum_{k\ge1}\frac{A_k(U)}{k\,Z(U)^k}\right).}
\tag{2}
\]
This is a convergent equality in the native completion. In particular all depths use the same \(q-1\) primitive first-level points with their true marks. On these points \(v_\pi Z(U)=-1\), so an individual inner term has valuation at least \(k-v_q(k)\). The functions, recursion and sign inside the parentheses are the same for all of the ordinary primes under consideration.

## The opposite Tate-module coordinate

At every point \(V\ne O\) in \(E_1[a^j]\) the étale division jets satisfy
\[
 \Gamma_j(V)=\frac{D^2\psi_{a^j}(V)}{2 D\psi_{a^j}(V)}
             =-q^j Z(V).
\tag{3}
\]
This is the constant term of \(J_{a^j}=D\log\psi_{a^j}\) at the simple zero of the division function. Using (3) or the sigma addition formulas, if \(V\) is primitive then
\[
 \Gamma_j(V)=a^{j-1}\Gamma_1([a^{j-1}]V)+qJ_{a^{j-1}}(V).
\tag{4}
\]
The first term is a native unit by the additive-character computation in the first-level formula. The second is in \(q\mathcal O_\pi^{\rm ur}\): \([a^{j-1}]\) is étale at the native place and the reduction of \(V\) is outside its kernel. In particular \(\Gamma_j(V)\) is a unit. For any positive integer \(b\) prime to \(q\),
\[
          \Gamma_j(bV)=b\Gamma_j(V)-q^j J_b(V)/b
                       \equiv b\Gamma_j(V)\pmod {q^j}.
\tag{5}
\]
The denominator of the rational logarithmic derivative is a unit in the local frame, since the point remains outside the kernel of \([b]\).

More intrinsically set \(\Gamma_j(O)=0\) when considering the map modulo \(q^j\). It is an additive embedding from \(E_1[a^j]\) to \(\mathcal O_\pi^{\rm ur}/q^j\): the ordinary elliptic zeta addition correction at distinct nonopposite points is an integral chord slope, and at a double it is the integral tangent slope. Reduction is injective on the étale subgroup, including these comparisons; the only points with \(y=0\) have order two. Oddness handles opposite pairs. Its kernel is zero by (3), (4), and \(\Gamma_j(V)=q^{j-i}\Gamma_i(V)\) for a point of order \(q^i\). For an abstract Tate-module generator \(V_j\) with \([q]V_{j+1}=V_j\), the elements \(\Gamma_j(V_j)\) are compatible modulo \(q^j\). They converge to a unit identifying this Tate line with a rank-one \(\mathbf Z_q\)-lattice in the completed unramified integers, on which arithmetic Frobenius acts by its actual scalar \(\pi\) on the opposite Tate module. This comparison uses an abstract compatible generator only for the lattice assertion. The physical tower used in (2) has the transition below.

Let \(P_{j,b}\) be the actual point in the [opposite-ray transform, equations (2) and (9)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Thus \(P_{j,b}=[b]P_{j,1}\), its mass is \(k_j C_a(P_{j,b})\), and
\[
                     [a]P_{j+1,b}=[\pi]P_{j,b}.
\tag{6}
\]
The masses on the units sum to zero at each level. Equation (5) therefore gives
\[
 \log(1+q)m_\pi\equiv
        k_j\sum_{V\ {\rm primitive}\ a^j}
                        C_a(V)\log_\pi\Gamma_j(V)
                      \pmod {q^j}.
\tag{7}
\]
Indeed the integral of \(\log\langle b\rangle\) and its finite cylinder approximation agree to this precision. The term independent of \(b\) in (5) multiplies zero.

## Exact trace reduction at any prescribed precision

Fix \(l\ge1\) and put \(j=l+1\). On the complement of the reduction of \(O\), \(J_{\pi^l}/\pi^l\) is integral. For \(l=1\) this follows because the rigidified \(\psi_\pi\) reduces to a nonzero constant there. The product formula gives the full assertion by writing \(J_{\pi^l}/\pi^l\) as the sum over \(0\le i<l\) of \(a^{l-1-i}(J_\pi/\pi)\circ[\pi^i]\). In particular on the primitive opposite orbit
\[
  \Gamma_j([\pi^l]V)=a^l\Gamma_j(V)-q^j(J_{\pi^l}/\pi^l)(V).
\]
We can reindex (7) by \([\pi^l]V\), then replace the logarithm by \(\log_\pi\Gamma_j(V)\) modulo \(q^j\) after summation: the discarded constant \(l\log_\pi a\) again multiplies zero. The first factor is now \(C_a([\pi^l]V)\).

For \(U=[a^l]V\ne O\), (4) becomes
\(\Gamma_j(V)=a^l\Gamma_1(U)+qJ_{a^l}(V)\).
Expand its logarithm around the first summand. The term \(l\log_\pi a\) disappears upon the full sum. We shall trace each power of \(J_{a^l}\) in the remaining expansion along the étale map \([a^l]\).

In the rational target frame \(s(U)^d\) write the traced functions as
\[
 T_i(U)=\operatorname{Tr}_{[a^l]}
        \left(J_{a^l}^{\,i}
          \left(\frac{\psi_{\pi^l}}{\psi_{a^l}}\right)^d
                                  R\circ[\pi^l]\right)(U).
\tag{8}
\]
The cubical isomorphisms of the two equal-norm pullbacks identify this trace in the target mark with the actual sum of \(J_{a^l}(V)^i C_a([\pi^l]V)\). By the split eigenrelation \(T_0=\lambda_l R\) with the original scalar for this operator. In the physical cylinder normalizations,
\[
                             k_{l+1}\lambda_l=k_1 .
\tag{9}
\]
For a direct check, \(V\) ranges over \([a^l]V=U\), so \([\pi^l]V\) ranges over the precise descendants in (6) of the label with mark \(U\). Their masses sum to the first-level mass \(k_1 C_a(U)\). Both operators are scalar on the section; evaluation at any nonzero marked value gives (9). Such a value exists for all sufficiently large \(q\), since the fixed section has degree 90.

Let \(J=J_{a^l}\), and write \(L\) for the input of (8) with \(i=0\). As rational functions on the integral open over \(U\ne O\),
\[
        DL\equiv-dJL\pmod {q^l},\qquad
        DJ=-a^{2l}x(U)+q^l x(V).
\tag{10}
\]
For the first formula differentiate the cubical ratio. The extra terms have a factor \(J_{\pi^l}\) or \(\pi^l (DR)\circ[\pi^l]\), both divisible by \(q^l\) on this open. The asserted integrality can be checked at points with nonzero target in the special fiber. There the denominators of the division functions in (8) are units and \([\pi^l]V\) is also nonzero. The second identity follows directly from the derivative of zeta. Trace commutes with invariant differentiation on this finite étale open with the scale \(a^l\) on the target. Thus
\[
 a^l D T_{i-1}\equiv -d T_i-(i-1)a^{2l}xT_{i-2}\pmod {q^l}
\]
for \(i\ge1\), omitting the last term when \(i=1\). These are function congruences on an integral open, so they may be differentiated throughout the induction. Hence
\[
                      T_i/a^{li}\equiv\lambda_l A_i\pmod{q^l}
                              \quad(i\ge0).
\tag{11}
\]
Every nonconstant term in the logarithmic expansion carries \(q^i/i\), of valuation at least one. Consequently (11) gives the needed precision \(q^{l+1}\) even if \(q\mid i\). The terms with \(i-v_q(i)\ge l+1\) contribute zero at this precision. We get
\[
 \log(1+q)m_\pi\equiv
 k_1\sum_{U\ne O}s_a(U)^d
   \left(R(U)\log_\pi\Gamma_1(U)+
          \sum_{i\ge1}\frac{(-1)^{i+1}q^i A_i(U)}
                              {i\,\Gamma_1(U)^i}\right)\pmod{q^{l+1}}.
\]
The right side is independent of \(l\). Now (3) and the chosen logarithm branch prove (2).

## The differential equation and its actual characteristic-\(q\) cover

Introduce a variable \(Z\) and the kernel from (2),
\[
 W=R\log Z-\sum_{k\ge1}A_k/(k Z^k),\qquad
 S=\partial_Z W=\sum_{k\ge0} A_k Z^{-k-1}.
\]
Coefficient comparison in (1) gives the first-order equation
\[
              (\Delta+d Z)S=dR,\qquad \Delta=D-x\partial_Z .
\tag{12}
\]
Its exponential generating function is fixed in characteristic zero:
\[
 \sum_{k\ge0} A_k(z)\frac{t^k}{k!}
       =\sigma(z)^{-d} C(z-t/d)\exp(t\zeta(z)).
\tag{13}
\]
One may check (13) by the initial value at \(t=0\) and the equation \(\partial_t E=-(D E+xtE)/d\). In the marked translation around a nonzero torsion point, the quasi-period correction to the translated section changes the exponential to \(\exp(tZ(U))\); this is the same reduced sigma convention as in (2).

Write \(H=a\bmod\mathfrak q\). The invariant derivative on the ordinary special fiber obeys \(D^q=HD\). This is the ordinary Hasse scalar for the given \(\mathbf F_q\)-differential; the scalar is the reduction of the Frobenius trace \(\pi+a\). Also \(D^{q-1}x=Hx\). Indeed the difference is killed by \(D\), hence is a \(q\)-th power over the perfect constant field; the possible pole at \(O\) has order at most \(q+1\). Its \(q\)-th root can therefore have at most a single simple pole, and is constant on the elliptic curve. Equivariance under the three rotations rules out that constant (here \(q\equiv1\bmod6\)). On the function field with \(Z\) adjoined it follows that \(\Delta^q=H\Delta\) by checking both base functions and \(Z\). For \(\nabla=\Delta+dZ\) the derivation-plus-multiplication identity in characteristic \(q\) now gives
\[
 \nabla^q-H\nabla=d\,\mathfrak P,\qquad
 \mathfrak P=Z^q-HZ-D^{q-2}x .
\tag{14}
\]
In particular the reduction of the actual Laurent series \(S\) is the rational function
\[
               S=\frac{\nabla^{q-1}R-HR}{\mathfrak P}
                           \quad\text{in characteristic }q.          \tag{15}
\]
Here (15) asserts reduction of \(\partial_Z W\), whose coefficients are integral; denominators \(k\) in \(W\) itself are retained in (2).

The zero cover in (14) has an explicit identification on \(E_1\setminus\{O\}\):
\[
             P\ \longmapsto\big([a]P,\ J_a(P)/H\big).
\tag{16}
\]
To verify its equation put \(U=[a]P\) and differentiate in \(P\). From \(DJ_a=-H^2x(U)\) and \(D^{q-1}x=Hx\) the derivative of \(\mathfrak P(U,J_a/H)\) is zero. Its poles can occur only in \(\ker[a]\). In a local invariant parameter there the leading terms of \((J_a/H)^q\) and \((D^{q-2}x)(U)\) have equal coefficient \(H^{-q}\), since \(J_a\) has residue one and \((-1)^{q-2}(q-1)!=1\) in \(\mathbf F_q\). It is a \(q\)-th power of pole order strictly less than \(q\), hence constant. Oddness gives zero. Finally translation by the \(q\) kernel points adds the \(q\) distinct constants \(\gamma(V)/H\) to \(J_a/H\), by the first-level formula. This identifies the finite étale covers. Formula (14) concerns the specific algebraic operator along \(\Delta\); vanishing of one summed value (2) imposes a condition on its horizontal primitive with the original marks.

The finite trace in (2) is the original first derivative, including its possible exact zero. A proof of its nonvanishing for infinitely many ordinary primes still requires control of the complete weighted sum at the prescribed torsion lifts.
