# R11 — The marked local term supplied by a cross rational equivalence

This gives the compact-support comparison needed to use an explicit rational equivalence. It does not assume such an equivalence is known for any of the four cross products on the two original curves.

Let \(P_1,P_2\in E_a(\mathbf Q)\) be independent, \(D_0=\{0,P_1,P_2\}\), \(U=E_a-D_0\), \(D=\operatorname{Div}_{D_0}^0(E_a)\otimes\mathbf Q_p\), \(d_i=[P_i]-[0]\), and \(H=H^1_{\acute et}(\bar U,\mathbf Q_p(1))\). The Gysin sequence is
\[
 0\to V_a\to H\to D\to0.                                           \tag{1}
\]
Fix the residue sign so that the connecting map is the elliptic Kummer map on the \(d_i\). This can also be read directly at level \(p^k\): a Kummer function of residue \(d_i\) has divisor \(d_i-p^k A\); the class of the degree-zero divisor \(A\) is a \(p^k\)-division point of \([d_i]\) in \(\operatorname{Pic}^0(E_a)=E_a\). Two functions with the same residue give the usual difference in \(E_a[p^k]\). This realizes the extension as the Tate realization of the 1-motive \([\operatorname{Div}_{D_0}^0\to E_a]\).

At a fixed common good \(p\) let \(\ell_i=\log_{E_a,p}P_i\), \(d=\ell_2d_1-\ell_1d_2\), and \(x=\partial d\). At every finite \(v\) there is a **unique** \(h_v\in H^{G_v}\) above \(d\): strictness gives existence, and \(V_a^{G_v}=0\) gives uniqueness. The modified real place contributes no term. At \(p\), \(H\) is crystalline because all the degree-zero boundary divisors give local finite point-Kummer classes, so (1) is a crystalline extension. Equivalently one can discard the finitely many good primes where marked sections meet and use the smooth marked model. Since \(1-\varphi\) is invertible on \(D_{\rm cris}(V_a)\), \(h_p\) is the unique Frobenius-fixed lift of \(d\) in \(D_{\rm cris}(H)\); its membership in \(\operatorname{Fil}^0\) follows from strictness. This gives a specified local splitting for the computation.

Fix \(Q\in E_b(\mathbf Q)\), \(y=\kappa(Q)\), and take \(S\) large enough for the data below. Suppose we have \(r\in H^1(G_{\mathbf Q,S},H\otimes V_b)\) above \(d\otimes y\). Define
\[
 t_v=\operatorname{loc}_v r-h_v\otimes y_v\quad\text{in}\quad
 H^1(\mathbf Q_v,V_a\otimes V_b),\qquad v\in S_f.                \tag{2}
\]
Existence of the preimage in (2) follows from the long exact sequence for (1) tensored with \(V_b\); uniqueness follows from \((D\otimes V_b)^{G_v}=0\). With a fixed sign convention for compact support,
\[
 x_c\smile y=j_S\big((t_v)_{v\in S_f}\big)
 \quad\text{in }H_c^2(G_{\mathbf Q,S},V_a\otimes V_b),          \tag{3}
\]
where \(j_S\) is the compact-support localization boundary. To check (3), choose \(e\in H\) above \(d\), so the compact 1-cocycle representing \(x_c\) has components \((de,(e-h_v)_v)\). Choose a 1-cocycle for \(r\) projecting exactly to \(d\otimes y\); any discrepancy of representatives is a coboundary and can be lifted from degree zero. Then \(\tau=e\otimes y-r\) is a global \(V_a\otimes V_b\)-cochain with \(d\tau=de\smile y\). Subtracting the compact coboundary of \((\tau,0)\) from the cup leaves \((0,(\operatorname{loc}_v r-h_v\otimes y_v)_v)\). This also proves independence from changing \(r\) by a global class with coefficients \(V_a\otimes V_b\). Projection to the angular summand gives the precise output of R4 (5). Terms at the fixed bad places still need to be included unless their vanishing has been separately established.

One possible source of \(r\) would be explicit cycles with boundary. Suppose for each \(i\) there were a rational chain of curves and functions on \(E_a\times E_b\) whose divisor equals \(m_i d_i\times([Q]-[0])\), with \(m_i\ne0\). Restriction to \(U\times E_b\), followed by division by \(m_i\), gives an actual class in \(\operatorname{CH}^2(U\times E_b,1)_{\mathbf Q}\). The Chow localization boundary has components \((Q)-(0)\) and their negatives over the indicated marks; only the **first** curve was punctured. Project the étale regulator to the usual degree-one Chow–Künneth projector on \(E_b\). The geometric degree-three cohomology of this open product in that projector is zero (the remaining possible term would use \(H^2(\bar U)=0\)). The Hochschild–Serre edge in total degree three therefore gives a class \(r_i\in H^1(\mathbf Q,H\otimes V_b)\). Compatibility of cycle classes with the localization boundary identifies its projected residue in \(H^1(\mathbf Q,D\otimes V_b)\) with \(d_i\otimes y\), up to the fixed Gysin sign; this is the degree-zero divisor Kummer class on the proper curve \(E_b\). Spreading out the finite data allows an enlarged \(S\). Combining \(r=\ell_2r_1-\ell_1r_2\) gives the normalization required in (2).

Gazaki–Love, *Torsion phenomena for zero-cycles on a product of curves over a number field*, Proposition 4.5, provides a mechanism to produce these rational equivalences when the two marks occur as simultaneous images of a specified point on one hyperelliptic curve. Besser's regulator for \(K_1\) of a proper surface uses a chain of total divisor zero; applying it on the proper surface to a chain with the nonzero boundary above would lose this marking. Besser–Loeffler–Zerbes, *Finite polynomial cohomology for general varieties*, §§2.5,3, give tools on affine opens with suitable crystalline quotients. To get a number for (2) still requires the actual marked regulator and its normalization at every contributing place. No nonzero or zero cross-matrix entry follows from the mere existence of a rational equivalence.


## Nature of the statement

Formula (3) is an unconditional cochain identity for any lift r with the stated residue. The geometric construction following it specifies exactly how a supplied rational equivalence would produce such a lift. This paper does not assert that these rational equivalences have been constructed for the original mixed pairs; the existing 219 self-product example is not a replacement. It also gives no upper bound on the middle Selmer group in R4.
