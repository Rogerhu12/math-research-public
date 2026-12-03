# The paired split comparison on the entire ordinary central weight disk

Keep all data, raw Fourier inversion, integral group elements and translations of [R14](R14-paired-split-auxiliaries-and-linear-heegner-elements.md). Work at any sufficiently large split \(p\mid Q-1\) and let \(P\) be as there. Choose the actual two Serre–Tate bases on \(b,d\) compatibly under the fixed marking and the isomorphism of their underlying families \(t_d=l^3t_b\). Clearing any fixed denominator in the quasi-isogeny is harmless at the retained \(p\); transport both bases, so \(C_d/C_b=l^3\) for \(X_a=C_a\log q_{\rm ST}\). The two numerator/reference elliptic maps are both on the original \(b\)-chart. Other compatible unit basis scalings in \(\mathbf Z_p^\times\) only multiply the weight character below by the corresponding principal-unit character.

For \(x=F,G\) and \(u\) a nonhorizontal \(Q\)-line, use the based primitive \(J_{x,u}\) of the composite map on the source. It is analytic on its full ordinary residue disk. For \(D=q_{\rm ST}\partial_{q_{\rm ST}}\), the integral \(DJ_{x,u}\) has bounded Amice measure \(\mu_{x,u}\). For the complete marked weight-one grouped Robert section \(H_{a,u}\), use the measure \(\nu_{a,u}\) of \(B_aH_{a,u}\) (R49's \(B\) is a unit everywhere on the ordinary disk). In the same Fourier conventions form the \(O[P]\)-valued bounded weight series
\[
 \begin{split}
 \mathbb H_x(T)&=\sum_u[u]\int_{\mathbf Z_p^\times}
         y^{-1}(1+T)^{\log_p(y)/\log_p(1+p)}\,d\mu_{x,u}(y),\\
 \mathbb K_a(T)&=\sum_u[u]^{-1}\int_{\mathbf Z_p^\times}
         (1+T)^{\log_p(y)/\log_p(1+p)}\,d\nu_{a,u}(y).
 \end{split}
\]
Here \(O\) is the unramified coefficient valuation ring containing the markings. Each integral is taken on the full unit group, so these are precisely the trivial tame weight components. The signs of both group identifications may be reversed together.

There is an equality in \(O[P][[T]]/(N_P)\), \(N_P=\sum_{s\in P}s\):
\[
 \mathbb H_F(T)^2\mathbb K_b(T)
      =c(1+T)^{\log_p\eta/\log_p(1+p)}
             [h]\mathbb H_G(T)^2\mathbb K_d(T).
\]
Indeed take the positive supported weights \(m\) and write \(c_m=c\eta_0^m\) in the preceding note, where \(c\) is a fixed algebraic unit at \(p\) and \(\eta_0=l^{4}\bar u_0^{-2}\in\mathbf Z_p^\times\). For \(m\equiv0\bmod(p-1)\), convert the three coefficients on each side of the nontrivial-character comparison into ordinary full moments. In a source \(a\)-chart the multiplier is \(m! C_a^m\); both elliptic rows use \(C_b\). Thus the new scalar is \(c\eta^m\) with \(\eta=\eta_0 C_b/C_d\). On the \(b\)-chart if all sections were already pulled back by \(t_d=l^3t_b\), the same factor comes directly by incorporating that change in \(c_m\).

At weights \(m_n=m+(p-1)p^n\), the error from replacing a full elliptic moment by its unit weight specialization is at most \(p^{-(m_n-1)}\) in absolute value, and for a Robert moment it is at most \(p^{-m_n}\), by integration over \(p\mathbf Z_p\). The good tame level is fixed for this \(Q\); all the measures used here are bounded. Since \(\eta= l/\bar u_0^2\in I^\times\) belongs to \(\mathbf Q_p^\times\) at the chosen split embedding (and is a unit there), its Teichmüller component disappears and \(\eta^{m_n}\) tends to the claimed bounded weight character at \(T=(1+p)^m-1\). This step works also at \(m=0\). Evaluation at each nontrivial character of \(P\) and the one-variable identity theorem give the equality of bounded formal series after that character evaluation. Coefficientwise characteristic-zero Fourier inversion shows that the difference before evaluation is \(N_P\) times a scalar integral series: all coordinates are integral and this scalar is any one group coordinate. No division by \(|P|\) is needed in the quotient identity.

If \(p\nmid\operatorname{Im}\lambda\), \(\mathbb K_b(T)\) is an actual unit of \(O[P][[T]]\). In fact its augmentation at \(T=0\) modulo \(p\) is the same as the augmentation of its full \((p-1)\)-st moment; the latter is the unit \((p-1)! C_b^{p-1}\mathcal K_{b,p-1}(1)\) from the preceding note. That suffices by the local criterion for a commutative group ring of a finite \(p\)-group over a complete unramified DVR and its formal series ring. At \(T=0\) the same reduction for the numerator and elliptic moments shows, under the paired cofactor hypothesis \(r_{d,p}\ge3\), that \(\mathbb H_F(0)\bmod p\in I^2\). A geometric reading of this value requires the complete \(p\)-root trace and the actual transported source and connected target points; these are not identified merely by the weight interpolation. The displayed all-weight equality alone asserts neither higher \((I,T)\)-divisibility nor a growth improvement as \(p\) varies.

## Sources

The actual positive coefficients and all finite normalizations are proved in [R14](R14-paired-split-auxiliaries-and-linear-heegner-elements.md). The cofactor transfer is [R13 and its supplement](R13-supplement-ordinary-positive-auxiliary-jets.md). The bounded ordinary measures and the unit frame are [#14 R49](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md); the unit-weight interpolation of based elliptic primitives uses [#52 R12](../../Astra-ShaPair-94578025-20261204/results/R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md).
