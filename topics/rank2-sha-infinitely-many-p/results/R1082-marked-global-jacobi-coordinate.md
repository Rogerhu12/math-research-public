# R1082：E137全conductor-p商的原标记Jacobi坐标及真实二边

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条固定原四阶点和完整循环商，用实际norm定义代数坐标及全部缩放。与[原Honda norm框全迹](R1082-actual-cyclic-quotient-norm-trace.md)的差异e_H亦逐项计算，保留完整高阶项；局部uniformizer结论本身不控制原c0的估值。

Work with \(D=137\), \(E:y^2=x^3-D^2x\), \(\omega=dx/(2y)\), \(K=\mathbf Q(i)\), and good \(p>3\) inert in \(K\). Put \(S_0=(0,0), S_\pm=(\pm D,0)\). Choose a half \(T_4\) of \(S_+\), write \(h_0=-y(T_4)/x(T_4)\), and use \(u=-h_0x/y\). Thus \(h_0^2=2D\) and \(u(T_4)=1\). This same marking fixes the scale at every quotient. All coordinates or products on the original curve are algebraic before passage to the Honda field.

**A1. The normalized global parameter.** One has \({\rm div}(u)=[O]+[S_0]-[S_+]-[S_-]\). Addition on the original displayed cubic gives \(u(-P)=-u(P)\), \(u(P+S_0)=-u(P)\), \(u(P+S_+)=-1/u(P)\). In the last identity one can also compare divisors, then use \(T_4+S_+=-T_4\). For each cyclic subgroup \(H\subset E[p]\) of order \(p\), put \(\phi_H:E\to E_H=E/H\), \(v_H={\rm Norm}_{\phi_H}u\), and
\[
 \Delta_H=\prod_{0\ne T\in H}u(T),\qquad
 \delta_H=\prod_{0\ne T\in H}(-x(T)/y(T)).
\]
Then \(\Delta_H=h_0^{p-1}\delta_H\). The four points of the divisor of \(v_H\) are the respective images of the four marked points. All three translation and sign rules for \(u\) hold for \(v_H\). In fact \(\prod_{T\in H}u(T_4+T)=1\), since \(u(T_4+T)u(T_4-T)=1\) and \(u(T_4)=1\). In particular the scale and sign of the transported function have no line-dependent choice.

Here is an explicit modular version. In any short invariant Weierstrass coordinates on a marked \(A\), with \(S_j=(e_j,0)\), set \(h(A,\omega)=-y(T_4)/(x(T_4)-e_0)\). This is homogeneous of weight one. If \(2T_4=S_+\), write \(x(T_4)=e_++r\). The duplication equation gives \(r^2=(e_+-e_0)(e_+-e_-)\); substitution in the cubic shows \(h^2=e_+-e_-\). Thus \(h\) is holomorphic on the interior and at each cusp of the fixed full tame-level curve in characteristic zero. For the latter assertion the difference of two nonzero half-period abscissas is holomorphic of weight two, as follows directly from their Tate expansions, and a pole would remain a pole after squaring. The function \(-h(A,\omega)(x-e_0)/y\) with the prescribed divisor takes value \(1\) at \(T_4\). It equals \(v_H\) on the quotient by uniqueness. With \(\omega_H^V\) the characteristic-zero differential normalized by \(\phi_H^*\omega_H^V=\omega\), take the first derivative at \(O\). The product defining \(v_H\circ\phi_H\) then gives
\[
             h(E_H,\omega_H^V)=h_0\Delta_H .
\]

**A2. The actual degree-two correspondence.** Let \(\nu_H\) be the invariant differential with \(\nu_H(O)=dv_H(O)\) and \(w_H=dv_H/\nu_H\). The involution \(P\mapsto\phi_H(S_0)-P\) of the double cover \(v_H\) negates \(w_H\). Negation on the group negates \(v_H\) and fixes \(w_H\). At the two poles of \(v_H\) the function \(w_H\) has double poles. Translation by \(\phi_H(S_+)\) sends \(v_H\) to \(-1/v_H\) and \(w_H\) to \(w_H/v_H^2\). These assertions and \(w_H(O)=1\) give one scalar \(\lambda_H\) and the genuine global equation
\[
                  w_H^2=1+\lambda_H v_H^2+v_H^4 .
\]
Let \(H'=(1+i)H\) and let \(\alpha:E_H\to E_{H'}\) be the induced degree-two isogeny. Its kernel is \(\phi_H(S_0)\). The four preimages of the two poles of \(v_{H'}\) are the four geometric points \(2P=\phi_H(S_0)\). They are exactly the ramification points for \(v_H\), where \(w_H\) vanishes. The zeros of \(v_H/w_H\) are the four marked two-division points, as are the preimages of the zeros of \(v_{H'}\). Divisors and the derivative at \(O\) therefore give
\[
 v_{H'}\circ\alpha=c_Hv_H/w_H,\qquad
 c_H=(1+i)\Delta_{H'}/\Delta_H .
\]
Differentiating in \(\nu_H,\nu_{H'}\) gives \(w_{H'}\circ\alpha=(1-v_H^4)/w_H^2\). Comparing coefficients in the two quartic equations gives
\[
 c_H^4=\lambda_H^2-4,\qquad \lambda_{H'}c_H^2=-2\lambda_H .
\]
These are identities of the marked quotients in characteristic zero; no choice of a different Hecke vector is involved.

**A3. The first discrepancy between the marked algebraic parameter and Honda.** Let \(s\) be the derivative-one Honda parameter with \([-p]s=-ps+s^{p^2}\), take \(s_1=s(P_1)\), and for the line with primitive generator \([a]P_1\) use \(\rho_H=[a]^{p-1}s_1^{p-1}\), where brackets indicate unramified Teichmüller lift. Thus \(\rho_H^{p+1}=p\). Put \(t=-x/y\), \(e_H=\delta_H/(-\rho_H)\). In the formal product
\[
 e_H=\prod_{r\in\mathbf F_p^\times}
       \frac{t([r][a]s_1)}{[r][a]s_1}
\]
the notation \(t(s)\) is the true integral change of formal parameter. Its quotient by \(s\) is an integral power series in \(s^4\) since \(t(iP)=it(P)\). The product is also invariant under all \([r]\), so that only powers of \(s\) divisible by \({\rm lcm}(4,p-1)=2(p-1)\) occur. This proves \(e_H\in1+\rho_H^2O_\Phi[[\rho_H^2]]\).

The coefficient of \(\rho_H^2\) is a \(p\)-unit for every such \(p\). Write \(z\) for the physical elliptic logarithm and \(r=x^{-1/2}\sim z\) at the origin. Then
\[
 t=r(1-D^2r^4)^{-1/2},\quad
 z=rV(D^2r^4),\quad V(X)=\sum_{j\ge0}\binom{2j}{j}\frac{X^j}{4^j(4j+1)}.
\]
Since \(z=s+O(s^{p^2})\), for \(n=2p-2,\ k=(p-1)/2\) the Lagrange inversion formula (equivalently integration by parts with \(d\log t\)) gives
\[
 [s^n]\log(t(s)/s)
   =\frac{D^{p-1}}{2p-2}[X^k]\frac{1+X}{1-X}V(X)^{-(2p-2)}.
\]
All coefficients of \(V\) through \(k\) are integral at \(p\): \(4j+1=p\) has no integer solution for \(p\equiv3\bmod4\), and \(4k+1<2p\). The same logarithm at this order uses powers only through \(k<p\). Modulo \(p\), let \(V_k=\sum_{j=0}^k v_jX^j\) with \(v_j=(-1)^j\binom kj/(4j+1)\). One has \(v_{k-j}=v_j\) since \(k\) is odd, and \(V^{-(2p-2)}\equiv V_k^2\bmod(p,X^{k+1})\). By symmetry the middle coefficient after multiplying by \((1+X)/(1-X)\) is exactly \(V_k(1)^2\). Partial fractions, or the integral of \((1-t^4)^k\) from zero to one, gives \(V_k(1)=4^k k!/\prod_{j=0}^k(4j+1)\) modulo \(p\). Consequently the coefficient of \(\rho_H^2\) in \(e_H\) reduces to
\[
                  \frac12\left(\frac{4^kk!}{\prod_{j=0}^k(4j+1)}\right)^2\ne0.
\]
Here the logarithm of the product contributed \(p-1\) and its smaller positive coefficients vanish. Higher terms cannot change this residue. On this actual second line \(\rho_{H'}=-i\rho_H\). A2 gives \((e_{H'}/e_H)^4=1-\lambda_H^2/4\). The first nonzero terms just computed on the two lines give \(v_p(\lambda_H)=1/(p+1)\). This is a statement about the marked deformation parameter; its nonzero first coefficient is distinct from nondivisibility of the complete Coleman trace.


## 与原读数的接口

本条的t=-x/y是固定代数参数；原primitive杯积稿中的t=s1^(p−1)是另一局部参数ρ。两者不能互换。所有H同一个原T4标记，故h0、Δ_H以及(1+i)箭的系数均由真实quotient固定。A3给出的非零系数只控制e_H与λ_H的最初阶；[完整CW估值](R1082-full-companion-cw-integral-bound.md)及[primitive整杯](R1082-primitive-cup-finite-sha-residual-condition.md)仍要求同一全迹c0的跨p上界。
