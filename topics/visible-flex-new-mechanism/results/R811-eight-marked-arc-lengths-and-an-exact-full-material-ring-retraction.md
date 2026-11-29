# R811. Eight marked arc lengths and an angular retraction on the full material annulus

Use the actual R743/R750 right annulus, material meridian length \(\ell\), clockwise source perimeter \(\sigma\pmod P\), and the fixed metric \(g_0\). Denote the prescribed angular speed by \(h(\ell,\sigma)=\sqrt{g_{0,\sigma\sigma}}>0\). The symbol \(h_c=10^{-8}\) denotes the width of the physical negative-curvature collar. In that collar the material speed includes the original normal offset and its angular derivative. On the long S and the fillet it is \(1+k_0u\). Use the actual source position to evaluate \(h\) on the whole domain. Fix a phase, with no assumption on the half-turn parity of the unknown position.

## A root on every marked free interval

Each of the upper and lower main sheets has four intervals \(I_j\) where the original basal cutoff \(w>0\). For \(|v|\) their containing intervals are \((c-.0005,c+.1005)\), \(c=.206,.847\), with both signs of \(v\). If the smoothed cutoff has a small constant zero edge, use the endpoints of its actual positive component. The width is at most .101 in material arclength. There are eight physical components. Choose the original seam \(\sigma=0\) on the complement. Every \(I_j\) contains the marked interior interval \(K_j:\ |v|\in[c+.020,c+.080]\), of length \(b=.060\). There \(w=1\), the basal and incremental curvatures on the target line are both on their true constant plateaux, and the target line, with its true clockwise orientation, has signed \(k_\lambda\) of magnitude
$$
 k_j=\frac{.0052}{.102(.998)}+\lambda\frac{1.0148}{.100(.998)}\in(.05,10.23).
$$
Reversal of sheet or label changes the sign according to the original orientation. Let \(z=(|v|-c-.020)/b\) and let \(f=64z^3(1-z)^3\) on \(0<z<1\), zero elsewhere. Define the fixed world variation \(E_j=-\operatorname{sgn}(k_\lambda)fN_\lambda\), with transverse unit normal \(N_\lambda\) and zero axial component. This \(C^2\) variation and its first two derivatives vanish outside \(K_j\). Its support is separated from both marked ends of \(I_j\). With \(m=\int f\,d\sigma=16b/35>.0274\),
$$
 \int |E_{j,\sigma}|\le 2+k_jm,\qquad
 \|E_{j,\sigma}\|_\infty\le12/b+10.23<211,\qquad
 \int T_\lambda\cdot E_{j,\sigma}=k_jm.
 \tag{1}
$$
Here \(T_\lambda\cdot N_{\lambda,\sigma}=-k_\lambda\) on the oriented line.

Let \(\chi(\ell)\in[0,1]\) equal one through the true forced foot \(\ell_f=.050069\), equal zero from .05010 on, and be \(C^2\) with flat first two derivatives at both transition ends. Given a regular raw \(C^2\) annulus \(P\) with the genuine prescribed material positions and two jets, put
$$
 L_j(a,\ell)=\int_{I_j}|P_\sigma+aE_{j,\sigma}|\,d\sigma,\qquad H_j=\int_{I_j}h\,d\sigma .
$$
Find one scalar per physical component by
$$
 L_j(a_j,\ell)=(1-\chi)L_j(0,\ell)+\chi H_j .                 \tag{2}
$$
At \(\chi=0\) set \(a_j=0\). These eight independent equations impose no mirror on the surface.

Here is a quantitative branch on the actual all-phase zero-control R775 reference \(P_{\rm ref}\) and an open set relative to the hard positions. Require \(\|P_\sigma-P_{{\rm ref},\sigma}\|\le10^{-11}\) throughout the eight early intervals \(\ell\le.05010\), and \(\|P_\sigma-P_{{\rm ref},\sigma}\|\le.01\) everywhere else. Smaller strict bounds give a relative open neighbourhood. These bounds illustrate one branch; at another field the exact bracket and speed tests (1)–(2) can be checked directly.

For \(\ell\le2h_c\) the R724 collar estimates \(|E_v|\le1.75t^2,\ |E|\le21t^4\), the \(w\)-cutoff bound \(2\cdot10^4\), and the R743 \(t(d)\) reparametrization bound put the raw reference angular derivative within \(10^{-10}\) of its uncompensated straight-ring tangent. The source obeys the same estimate. More precisely the angular correction for each is \(<10^{-12}\), so their angular **speeds** differ by \(<10^{-10}\). For \(2h_c<\ell<.050\), the source and outer reference are respectively \((x,\gamma_0-bN_0)\) and \((x,\gamma_\lambda-bN_\lambda)\). The R743 bounds on the tiny offset give angular-speed discrepancy less than \(10^{-10}\) here also. One may use the direct bound \(\big||P_{{\rm ref},\sigma}|-h\big|\le |k_\lambda-k_0|\,|b|\) since both squared speeds have the identical \(b_\sigma^2\) term. On the short remaining S piece \(.050\le\ell\le.05010\), the true \(|\theta'|<1.163\), \(u(.050)=u'(.050)=0\); hence \(|u|<5.82\cdot10^{-9}\). There is no basal offset or radial blending there. Over \(I_j\), \(|k_\lambda-k_0|\le k_j\), and on \(K_j\) the positive angular reference speed has direction exactly \(T_\lambda\). Together these facts give
$$
 \frac{|H_j-L_j(0,\ell)|}{k_jm}
 \le\frac{.101}{m}\left(5.82\cdot10^{-9}+\frac{1.1\cdot10^{-10}}{.05}\right)<3.0\cdot10^{-8}. \tag{3}
$$
For every \(|a|\le2\cdot10^{-7}\) on \(K_j\), the vector \(P_\sigma+aE_{j,\sigma}\) differs from \(T_\lambda\) by at most \(10.23(5.82\cdot10^{-9})+1.1\cdot10^{-10}+211(2\cdot10^{-7})<4.24\cdot10^{-5}\). Its unit direction differs by \(<8.5\cdot10^{-5}\). By (1)
$$
 L_{j,a}\ge k_jm-8.5\cdot10^{-5}(2+k_jm)>.8 k_jm .
$$
The intermediate value theorem and (3) now give a unique root in the stated bracket with \(|a_j|<3.75\cdot10^{-8}\). The positive derivative and the length regularity below give \(a_j\in C^2\), including its matching to the zero branch at .05010. The construction is continuous in the original phase. No theorem here supposes that every later iterate remains inside this small neighbourhood.

There is a global speed margin on the actual reference. Up to \(\ell=.052\) use its small early perturbation and \(|u|\le1.163(\ell-.050)^2/2\) on the S. On \(.052\le\ell\le.598\), the reference angular derivative is a convex combination of \((1+k_\lambda u)T_\lambda\) and \((1+k_0u)Q_\lambda T_0\). Here \(-.044<u\le0\); each speed exceeds .549, and the target angle shift relative to the rigid \(+.5074\lambda\) is at most \(.5074\lambda\), including the U pieces. Projection onto the angular bisector gives speed \(>.53\). From .598 on the field is the rigidly turned source. On the fillet \(0\le u<.112\). The U has \(|k_0|\le\pi/(.998 L_U)\), \(L_U\ge.4\) from its defining integral, while the source main lines have curvature \(<.052\) in absolute value. Consequently the speed exceeds \(1-.112\pi/(.998\cdot.4)>.11\) there and on the terminal open strip. Thus the global speed of \(Q=P+\sum a_jE_j\) stays positive in the specified neighbourhood; outside the early correction intervals its margin is \(>.10\). On those intervals the pre-correction speed is near one. These estimates concern actual first derivatives, not the visual closeness of two circles.

## Full material inverse and exact boundary positions

For the periodically extended coordinate define
$$
 V(\ell,z)=\int_0^z |Q_\sigma(\ell,t)|\,dt,\quad H(\ell,s)=\int_0^s h(\ell,t)\,dt,\quad
 b_*(\ell)=H(\ell,P_{\rm per})/V(\ell,P_{\rm per}),\qquad b_* V(\ell,z)=H(\ell,s),
$$
where \(P_{\rm per}=P\)'s material perimeter (the original fixed scalar perimeter, independent of the raw position). Positivity gives a unique increasing inverse after choosing \(z(\ell,0)=0\), with \(z(\ell,s+P_{\rm per})=z(\ell,s)+P_{\rm per}\). Set \(A(\ell)=Q(\ell,0)\) and
$$
 \widehat F=A+b_*\bigl(Q(\ell,z(\ell,s))-A\bigr).
 \tag{4}
$$
Since \(z_s=h/(b_*|Q_\sigma|)\), the original marked-coordinate identity \(|\widehat F_s|=h(\ell,s)\) holds on every actual angular circle. At \(\ell\le\ell_f\) the complementary \(w=0\) components already have the prescribed unit angular speed. On each of the eight remaining intervals, (2) assigns its exact material length. Summing in the original clockwise order gives \(b_*=1\), and \(V(\ell,s)=H(\ell,s)\) at both ends of each free interval and throughout every complementary component. Hence \(\widehat F=P\) pointwise there. On both genuine open end components the entire raw circle already has its required material speed. The eight roots are then zero, the scale equals one and the inverse is the identity around the entire ring. All six traces agree by equality on the prescribed open sets and \(C^2\) continuity at their boundaries. This includes the true negative collar, all of the extended forced sleeve and the rigid disk edge. The chosen seam cannot drift. The same construction applies to the second physical angular half without identifying its controls with the first, and the prescribed left shell is obtained by the original axial reflection.

## Differentiating the same position

For a \(C^2\) immersed family \(Y(\ell,\sigma)\), put \(v=|Y_\sigma|,\ T=Y_\sigma/v,\ \Pi=I-TT^T\). On any fixed interval \([p,q]\) one has
$$
 L_\ell=\int T\cdot Y_{\ell\sigma},\qquad
 L_{\ell\ell}=\int \frac{|\Pi Y_{\ell\sigma}|^2}{v}
  + [T\cdot Y_{\ell\ell}]_p^q-\int T_\sigma\cdot Y_{\ell\ell}.          \tag{5}
$$
It follows first for smooth \(Y\) by differentiating and integrating by parts. Compact subdomains with \(v>0\) allow \(C^2\) smooth approximation with all terms on the right converging uniformly, so the identity and continuous second derivative hold for the stated \(Y\). This also applies to a moving upper label by first taking the fixed-upper-label primitive and then applying the chain rule. For \(Y=P+aE_j\) at fixed \(a\), the two other derivatives needed in (2) are
$$
 L_{aa}=\int|\Pi E_{j,\sigma}|^2/v,\qquad L_{\ell a}=\int(\Pi E_{j,\sigma})\cdot(\Pi P_{\ell\sigma})/v .
$$
For \(\mathcal E=L_j(a,\ell)-(1-\chi)L_j(0,\ell)-\chi H_j\) the same root gives \(a'_j=-\mathcal E_\ell/\mathcal E_a\) and \(a''_j=-(\mathcal E_{\ell\ell}+2\mathcal E_{\ell a}a'_j+\mathcal E_{aa}(a'_j)^2)/\mathcal E_a\). Both cutoff derivatives and both derivatives of \(H_j\) enter. Equation (5), applied also to the actual source, provides the radial derivatives of both primitives and the global scale. The angular derivatives are ordinary endpoint evaluations.

Write \(G(\ell,z)=b_*V(\ell,z)\) and evaluate it at the same inverse label \(z\). The complete derivatives of that label are
$$
 z_\ell=(H_\ell-G_\ell)/G_z,\qquad z_s=H_s/G_z,\qquad
 z_{\ell\ell}=(H_{\ell\ell}-G_{\ell\ell}-2G_{\ell z}z_\ell-G_{zz}z_\ell^2)/G_z,
$$
$$
 z_{\ell s}=(H_{\ell s}-G_{\ell z}z_s-G_{zz}z_\ell z_s)/G_z,\qquad
 z_{ss}=(H_{ss}-G_{zz}z_s^2)/G_z .
$$
Let \(B=Q(\ell,z)-A,\ B_\ell=Q_\ell+Q_z z_\ell-A',\ B_s=Q_z z_s\). Then
$$
 B_{\ell\ell}=Q_{\ell\ell}+2Q_{\ell z}z_\ell+Q_{zz}z_\ell^2+Q_z z_{\ell\ell}-A'',\quad
 B_{\ell s}=(Q_{\ell z}+Q_{zz}z_\ell)z_s+Q_z z_{\ell s},\quad
 B_{ss}=Q_{zz}z_s^2+Q_z z_{ss}.
$$
The true five derivatives of (4) are \(A'+b_*'B+b_*B_\ell,\ b_*B_s,\ A''+b_*''B+2b_*'B_\ell+b_*B_{\ell\ell},\ b_*'B_s+b_*B_{\ell s},\ b_*B_{ss}\). A finite implementation must bind one representative, retain length and inverse errors, and evaluate all five derivatives at its actual shifted material label. A sampled integral with independently substituted exact speed is not, by itself, a literal numerical six-jet or a continuous certificate.

## Nested positions and remaining equations

Permit a scalar \(\tau\) independent of \(\ell,s\) for each phase and set \(F_\tau=P+\tau(\widehat F-P)\). At \(\tau=0\) the old R805 positions, all five material derivatives and all original coefficient derivatives are unchanged exactly. An existing original row can therefore be inherited under its true material coordinates and original finite representation. At \(\tau=1\) the exact continuum position has the source angular Gram. A native representation with positive speed that already realizes that angular speed is a fixed point wherever (2) uses the zero root on its chosen branch; a true solution with a degenerate auxiliary root is also fixed by the choice \(a_j=0\), although smooth continuation of this chart there needs further analysis. Neither position nor phase is projected onto a half-turn-invariant class.

The radial and mixed Gram equations at \(\tau=1\) remain actual independent conditions on \(F_\tau\). For an exact-retraction position one may write them as \(\widehat F_\ell\cdot\widehat F_s=g_{0,\ell s}\) and \(|\widehat F_\ell|^2=g_{0,\ell\ell}\). At intermediate \(\tau\) retain all three original components. At every numerical \(\tau\), including one, read the actual complete Gram of the finite representative, its two end and side welds, curvatures, ordered normal balls, common diameter and finite phase displacement. If shifted labels cross a merely \(C^2\) angular knot, a parameter derivative of the second material jet may be one-sided. A finite-difference curvature observation there does not give a two-sided exact active Jacobian. The result proved here is a full material angular correction with real end data and a quantitative regular branch. No nonzero complete isometry, global reach or all-time shell follows from it.
