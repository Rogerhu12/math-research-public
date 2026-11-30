# A direct unweighted full-angular \(L^2\) bound for the genuine positive cap displacement

2026-11-30, Astra-exact-e4c2051d-20261130. On the [R195](R195-actual-selected-positive-continuation-to-a-single-body-exit.md) genuine original \(s=0\) branch, put \(W_T=(B_T,C_T)=\Psi(T_t)\), \(W_b=(B_b,C_b)=\Psi(Q_b)\), in each case using its own true moving-to-physical map at fixed original radius. Compare the two fields at the **same physical angle** \(\theta\). On \(I=[9/10,25/8]\), with normalized angular \(L^2\) and the original unweighted radial \(dr\),
\[
 \left[\int_I\bigl(\|B_T-B_b\|_2^2+\|C_T-C_b\|_2^2\bigr)\,dr\right]^{1/2}
           <5.17\,10^{-8}.                                           \tag{1}
\]
This is uniform on every reached \(0\le t\le1\) and the entire original common parameter interval. It includes the actual infinitely many angular harmonics, the independent curvature mean, and the state-dependent forcing at the actual height. It incurs no reciprocal of the old running weight. The estimate is an integral over the cap; the remaining \(C_rA_\phi^1\) body exit in the original moving angle requires additional control.

## Exact secant and positive primitive flux

Denote \(D=B_T-B_b,\ E=C_T-C_b,\ Y=E-\langle E\rangle,\ e=\langle E\rangle,\ X=I_\theta D\), where \(I_\theta=\partial_\theta^{-1}P_\perp\) and the actual reflection makes \(D\) odd. Let \(A=(K+B^2)/C\) and \(H=A_T-A_b\). The exact finite secant identity is
\[
 D^2-HE=\frac{(B_TC_b-B_bC_T)^2+K(C_T-C_b)^2}{C_b C_T}.
\]
It follows by multiplying by the two denominators. Both denominators have the same strictly negative sign. For the mean-separated quantitative form write
\[
 H=-\ell E+a_1D+a_2E,\quad \ell=K/C_{\rm ref}^2,\quad
       |a_1|<.041,\quad |a_2|<.0521.                                 \tag{2}
\]
Here \(a_1,a_2\) average \(2B/C\) and \(\ell-(K+B^2)/C^2\) on the straight chord in the common physical coordinates. To verify the constants, [the actual repaired cap](R133-supplement-continuous-centre-physical-cap-and-residual-conjugation.md) has \(|\widehat u|<.02,\ |\widehat v|<6,\ |\widehat B|<.006236,\ |\widehat C|<.318182\); [R185](R185-actual-selected-positive-continuation-without-a-terminal-exit.md) puts each end within \(3.08\,10^{-7}\) in physical component-sum sup norm of this same centre. These bounds persist on the chord. For \(\widetilde u=B/C,\widetilde v=1/C\) on it, one has \(|\widetilde u-\widehat u|<6(1+.02)(3.08\,10^{-7})/(1-6(3.08\,10^{-7}))<1.89\,10^{-6}\). The repaired centre has \(|K\widehat v^2+\widehat u^2|<2\), \(|\ell-K\widehat v^2-\widehat u^2|<.052\). As \(K>0\), the change of \(K v^2\) is bounded by \(2[(1-6(3.08\,10^{-7}))^{-2}-1]<7.4\,10^{-6}\); the change of \(u^2\) is \(<8\,10^{-8}\). These estimates prove (2) and give \(|C|<.334,\ |B|<.0068\) on both actual fields.

The [true all-mode rotational reference](R133-supplement-actual-final-all-mode-physical-cap-Green.md), (C.16),(C.19), and [the exact Gauss cap estimate](R133-supplement-physical-cap-L1-Wiener-sources-and-practical-nonlinear-body-ball.md), (A.17), give \(.910<\ell<1.933\): \(1/(1+\ell_-)<.523455817\) and \(\ell<1.39^2\). Here and throughout the actual meridian metric may be \(h^2dr^2+a^2d\theta^2\), with \(h=\sqrt{E_{\rm metric}}\), \(\gamma=h/a,\ \beta=a_r/a\). Its rotational slope satisfies \(|\beta|/\gamma=|a_r|/h<1\). The same (C.15) with \(q_M<1.39\) gives \(\gamma>2.10\), by letting \(M\to\infty\) in \(M\gamma q_M-2\beta\ge2.9252958741 M\). The original R159 bound gives \(\gamma<14\). All differential identities below are in \(dr\).

The true difference equations in the common physical angle are
\[
 D'=\gamma H_\theta-2\beta D+F_B,\qquad
 E'=\gamma D_\theta+\beta(H-E)+F_C .
\]
These are the nonlinear physical Codazzi equations underlying (C.12),(C.14) with the precise off-shell covariance [A.7](R133-supplement-physical-cap-L1-Wiener-sources-and-practical-nonlinear-body-ball.md). The difference source is explicitly treated below. Differentiate the real flux \(P=-2\langle X,Y\rangle\), using \(\partial_\theta X=D,\ I_\theta\partial_\theta=P_\perp\). No coefficient is differentiated. The exact result is
\[
 P'=2\gamma(\|D\|_2^2-\langle H,Y\rangle)
       +2\beta\langle X,3Y-H\rangle
       -2\langle I_\theta F_B,Y\rangle-2\langle X,F_C\rangle.       \tag{3}
\]
For \(d=\|D\|_2,\ y=\|Y\|_2\), use \(\|X\|_2\le d/4\) from all signed fourfold frequencies. In the last term of \(3Y-H\), the constant \(\ell e\) pairs to zero with \(X\). Dividing the source-free part of (3) by \(\gamma\), (2) gives a lower
\[
 1.9795d^2+(2\ell-.1042)y^2
 -[.082+(3+\ell+.0521)/2]dy-.1042|e|y-.02605|e|d .
\]
Split each product by \(2ab\le a^2+b^2\), retaining the same \(\ell\) in the \(y^2\) and \(dy\) terms before minimizing. This yields
\[
 \frac{P'-(\text{source terms})}{\gamma}
      \ge .679d^2+.631y^2-.066|e|^2.                                \tag{4}
\]
Indeed the remaining coefficients before outward rounding are at least
\(1.9795-(.804025+1.933/4)-.013025=.67920\) and
\(1.75(.910)-.908225-.0521=.632175\). This full-circle positivity uses the actual mode spacing and ordinary mean. It has no smallness requirement on the angular slope in (3) or (4).

## Off-shell forcing at its own angle

If \(k=(k_u,k_v)\) is one of the two ordinary moving sources, pull it to its own physical angle by composition with that field's inverse map. In the following formula the same letters mean these pullbacks. Put \(J=I_\theta(C k_v)\), \(G=-Y\). The physical derivative in the original reflection convention is
\[
 f_B=Ck_u-BCk_v-B_\theta J,\quad f_C=-C^2 k_v-C_\theta J .
\]
For this one source its contribution in (3), divided by two, is exactly
\[
 -\langle Ck_u-BCk_v,I_\theta G\rangle
 -\langle B[(P_\perp(Ck_v))I_\theta G+JG]\rangle
 +\langle X,C^2k_v\rangle
 -\langle C[D J+X P_\perp(Ck_v)]\rangle .                          \tag{5}
\]
This follows from \(I_\theta^*=-I_\theta\) and two integrations by parts in \(\theta\); in particular the potentially unknown \(B_\theta,C_\theta\) no longer occur. The projection \(P_\perp(Ck_v)\) subtracts the actual physical mean, and the ordinary \(C^2k_v\) term keeps its full value. The actual angular Jacobian satisfies \(j<1.096\) for both fields throughout by R185, so each pullback \(L^2\) norm is at most \(\sqrt{1.096}\) times its original moving \(L^2\) norm. With \(\|I_\theta\|_{2\to2}=1/4\), (5) costs, in the physical components before this Jacobian,
\[
 \tfrac14 |C|_\infty\|k_u\|_2 y+
 \tfrac34 |B|_\infty|C|_\infty\|k_v\|_2 y+
 \tfrac34 |C|_\infty^2\|k_v\|_2 d .
\]
The Frobenius bound for these three coefficients, multiplied by \(2\sqrt{1.096}\), is \(<.25\). Hence the two actual sources \(F=(1-t)D\Psi_{T_t}g_b-D\Psi_{Q_b}g_b\), pulled back separately at each field, together cost at most
\[
              .5\|g_b(r)\|_{2,\phi}\,(d^2+y^2)^{1/2}.                \tag{6}
\]
This is uniform in \(0\le t\le1\). Both cap fields can have nonzero residual.

## Real cut, terminal and mean in the integrated estimate

At \(L=9/10\), \(Y=G_{\rm cut}\) is exactly the [R202 physical cut difference](R202-actual-four-nonlinear-selected-positive-cut-adjoint-observations.md). R195 and the original admitted \(\gamma(Q_b)\) give \(\|Y\|_{A^0}<7.82\,10^{-8}+10^{-9}/128<7.821\,10^{-8}\). R202 gives \(\|P_{1:4}Y\|_{A^0}<5.82411\,10^{-10}\). For a real even nonmean function, \(\|f\|_2\le\|f\|_{A^0}/\sqrt2\); the two sets of frequencies are orthogonal. Thus
\[
 \|I_\theta Y(L)\|_2
 \le \sqrt{\{(5.82411\,10^{-10}/4)^2+(7.821\,10^{-8}/20)^2\}/2}
 <2.77\,10^{-9}.
\]
R185 gives \(|B_T-\widehat B|<3.08\,10^{-7}\). For \(Q_b-\widehat Q=\delta_*Z_{\rm dir}\) use its pair \(A^0<1.9\,10^{-9}\) in the same direct quotient/angle computation of R185. The shift is \(<(1.9\,10^{-9})(1/2.999+7.001/2.999^2)/4\), the quotient change costs \(.334(1.9\,10^{-9})\), and the old angular derivative costs at most \(1/16\) times the shift. Hence its physical pair displacement costs \(<7\,10^{-10}\). We obtain \(\|D(L)\|_2<3.09\,10^{-7}\), and
\[
              -P(L)\le2\|D(L)\|_2\|I_\theta Y(L)\|_2
              <1.712\,10^{-15}.
\]

At the actual outer endpoint \(Y(R)=Z_T-Z_b\) and \(\|Y(R)\|_2<5.703\,10^{-10}\) by R195 and the true selected baseline. In the convention \(J_\theta=i\operatorname{sgn}(k)\), the true Robin secant is \(J_\theta D=-Q_\theta Y+\xi\). The full long graph and the original boundary mismatch give \(\|\xi\|_2\le .006\|Y\|_2+.00067F_B+1.01\,10^{-14}\), \(F_B<10^{-100}\) for the actual returned height. The rotational multiplier \(Q_\theta\) is positive (equivalently retain the \(<2^{-500}\) outer comparison with the positive scalar in the error). Since \(I_\theta=-|D_\theta|^{-1}J_\theta\) on nonmean inputs, its leading term has nonpositive flux. Consequently \(P(R)\le\|\xi\|_2\|Y\|_2/2<5\,10^{-21}\). At every radius \(e=1/m_T-1/m_b\). Both moving means have absolute value \(>3.19\) from the repaired cap lower \(3.1914104290\) and R185's \(1.51\,10^{-7}\) fee. [R197](R197-actual-independent-moving-mean-throughout-the-positive-body.md) gives \(|e|<6.667889\,10^{-9}/3.19^2<6.553\,10^{-10}\).

Finally set \(V^2=\int_I\gamma(d^2+y^2)\,dr\). The actual complete source obeys \(\|g_b\|_{L_r^2L_\phi^2}<7.044651\,10^{-8}\) by [R141](R141-supplement-actual-complete-positive-Newton-source.md). Integrate (4), use (6) with \(\gamma>2.10\), the two true fluxes, and \(\int_I\gamma<14(89/40)\). They give
\[
 .631 V^2<1.714\,10^{-15}+2.431\,10^{-8}V .
\]
The positive root is smaller than \(7.49\,10^{-8}\); using the unrounded scalar sum \(2(3.09\,10^{-7})(2.77\,10^{-9})+5\,10^{-21}+.066(14)(89/40)(6.553\,10^{-10})^2\) gives \(V<7.482\,10^{-8}\). Therefore the full squared norm in (1) is bounded by \(V^2/2.10+(89/40)(6.553\,10^{-10})^2<(5.17\,10^{-8})^2\). This proof measures the displacement from \(Q_b\), with no finite angular projection in the actual bulk and no replacement of \(T_t\) by a signed trial.
