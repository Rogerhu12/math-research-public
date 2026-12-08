# Elliptic and rational-line descent of the entire original marked Hecke product

The full moving function, its actual two marked values and its complete Cartier divisor descend to the original elliptic curve over $\mathbf F_q$. One specified nontrivial character retains the original product and descends further to a fixed rational line, with a fixed genus-one curve giving the individual quadratic norms. Part II identifies the elliptic function as the exact Hecke product of four fixed rational functions pulled back by $(1-\operatorname{Frob}_q)/2$, with every divisor and multiplicity specified. These statements do not assert the remaining Brandt–Miller scalar comparison.

## Elliptic descent of the entire moving divisor on the marked reduction

Use the subray of R57.97, with $q=13\bmod24$ and the designated Gaussian $\pi=a+bi$, $a=3\bmod4,\ b=2\bmod4$. Write $T_0=(0,0), T_\pm=(\pm219,0)$, let $J=\operatorname{Jac}(C)$, and let $\psi:E^2\to J$ be the quotient by the graph of the permutation $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$. Identify $L=\psi(E^2[2])$ with $E[2]$ by $\psi(x,y)\mapsto y-Fx$ on two-torsion. The isomorphism of the fixed cover $C'=C\times_{J,\psi}E^2$ with the component of $t_+(A)+t_-(B)=0$ uses $t_\pm(X)=y(X)/(x(X)\mp219)$. Its first projection $p_1:C'\to E$ is finite of degree two, with involution $\tau(A,B)=(A,T_--B)$. In fact the degree-two function $t_-$ on the second curve has poles at $O,T_-$, and $t_-(T_--B)=t_-(B)$. The two quartic branch polynomials of the component are $z^4-6dz^2+d^2,\ z^4+6dz^2+d^2$ for $d=219$, with disjoint zero sets at our good primes. Thus this function field is a genuine quadratic extension of the first elliptic function field.

Use the actual $X_*=(A_*,B_*)$ above $R_*$ from R57.96. Set $Z_+=(R_*,X_*)$, $Z_-=(\iota R_*,-X_*^\sigma)$, with $\sigma$ the $q$-power Frobenius on coefficients. One has $X_*^\sigma=X_*+(T_0,T_+)$ and $2X_*=(P-T_0,Q-T_+)$. In particular $X_*-(-X_*^\sigma)=(P,Q)$. The two geometrical maps $2A+T_0,\ 2B+T_+$ send these marks to $(P,Q)$, $(-P,-Q)$. With $\gamma=(1+\pi)/2,\ w(X)=\psi\gamma X,\ U=w(X_*)$, one has $2\gamma X_*=(T_0,T_+)$, $U\in J[2]$, and $\sigma U=U+T_0$. Both the fixed function $H$ of R57.97 and each factor used below have precisely the normalization there. In particular set
$$
 K_\beta(X)=H(\beta w(X)-U+T_-),\qquad
 G_q(X)=\prod_{\mathrm N\beta=q}K_\beta(X),\qquad u=c_0/c_j .
$$
The two-mark formula of R57.97, also using simultaneous negation on $C'$, gives
$$
       [u^{2a}G_q(Z_-)/G_q(Z_+)]^3=\mathcal B_q^{-8}.           \tag{1}
$$
These are values of units of the marked curve local rings, including the exceptional tangent term.

There exists a unique rational function $g_q^\natural\in\mathbf F_q(E)^\times$ satisfying the following function field identity on the entire marked cover:
$$
                         G_q(X)=g_q^\natural(A-A_*).             \tag{2}
$$
To prove this put $S=\operatorname{diag}(1,-1)$. It preserves the graph on two-torsion, fixes $L$ pointwise, and induces on $J$ the automorphism from $(r,s)\mapsto(-r,s)$ of $C$. Indeed the first elliptic map is fixed, and the second is negated, by the formulas of R57.91. For a mark $M=(a',b',c')$ the reflected form satisfies $F_M(1,-r)=-F_{(a',-b',-c')}(1,r)$. The change of mark is conjugation by the old quaternion $i$; it fixes all four arguments $0,i,j,k$ in the dyadic quotient (each change of sign there is trivial), hence preserves the old colour. Each of the 48 old exponents is odd, giving total sign $+1$. On Abel–Jacobi points the induced action is $S j(R)=j(sR)-j(sW)$ for $s(r,s_0)=(-r,s_0)$; in the degree-two symmetric-square representation the base-point correction disappears since $2sW\sim K_C$. Consequently $g_h(-r)=g_h(r)$, then $G_h(SV)=G_h(V)$ by the symmetric-square formula, and $H(SV)=H(V)$. Simultaneous negation on $J$ also fixes every $G_h$ and $H$, by the hyperelliptic involution on each argument.

Now $\gamma\equiv i\bmod2$, $S U-U=\psi(0,-2\gamma B_*)=T_+$, and $w(\tau X)=S w(X)+\psi(0,\gamma T_-)=S w(X)+T_+$. Every normalized $\beta$ fixes $L$, and conjugation by $S$ permutes the sphere by changing the signs of the last two quaternionic coordinates. Applying $H\circ S=H$ therefore gives the individual identity
$$
                          K_\beta(\tau X)=K_{S\beta S}(X).         \tag{3}
$$
It follows that the complete product is $g(A)$ for a rational function on $E_{\mathbf F_{q^2}}$. Simultaneous negation gives $g(-A)=g(A)$, so $g$ is an abscissa function. Replacing $U$ by $\sigma U=U+T_0$ has the same effect as translating $X$ by $(T_0,T_+)$, because $\psi\gamma(T_0,T_+)=T_0$ and every $\beta$ fixes this element. Therefore $g^\sigma(A)=g(A+T_0)$ as functions, with no scalar. Since $A_*^\sigma=A_*+T_0$, $g_q^\natural(Y)=g(Y+A_*)$ has $\mathbf F_q$-coefficients. This proves (2).

At the two marks $Y=A-A_*$ is $O,-P$. Evenness before the translation gives the additional equality $g_q^\natural(-P)=g_q^\natural(T_0)$. Both this value and $g_q^\natural(O)$ are units. On $E$ the abscissa $x$ has divisor $2[T_0]-2[O]$; thus classical Weil reciprocity on this *fixed elliptic curve* gives
$$
 \left(\frac{g_q^\natural(-P)}{g_q^\natural(O)}\right)^2
       =x(\operatorname{div}_E g_q^\natural),\qquad
 \mathcal B_q^{-16}=u^{12a}\,x(\operatorname{div}_E g_q^\natural)^3.  \tag{4}
$$
The second expression involves the norm of the abscissas on the actual full elliptic divisor, including multiplicities and residue degrees. In particular it does not replace a fibre by the sum of its points in the group law. For a termwise version write $p'_1(X)=A-A_*$. One has
$$
  x(\operatorname{div}_E g_q^\natural)^2=
     \prod_\beta(x\circ p'_1)(\operatorname{div}_{C'}K_\beta).    \tag{5}
$$
This follows by the pushforward of the pullback by $p'_1$, of degree two. For (5) one can work over $\overline{\mathbf F}_q$ and combine conjugate closed points. All points above $O,T_0$ are regular units for the $K_\beta$: the two points over each abscissa argument are interchanged by $\tau$, the points with $A=A_*+T_0$ are obtained from $Z_-$ by simultaneous negation and $\tau$, and (3) and R57.97 give individual unit leading terms. Equivalently every two-element orbit of $\beta\mapsto S\beta S$ gives the actual quadratic norm of a single $K_\beta$, and each fixed Gaussian term descends individually.

For comparison the actual Miller function $Y\mapsto f_q(2Y+P)$ is also defined on this same $\mathbf F_q$-elliptic curve; its ratio at $-P,O$ is $C_q^{-1}$. Thus, in the generalized Jacobian of $E$ with these two marks and ratio orientation $-P/O$, the divisor of the complete descended function measures the original Hecke value, and the fixed pullbacks of $(Q)-(O)$ and $(iQ)-(O)$ measure the Miller value after multiplication by $q-1$ and $-2b$. More explicitly put $m_P(Y)=2Y+P,\ A_1=m_P^*((Q)-(O)),\ A_i=m_P^*((iQ)-(O))$, and use the fixed rational function
$$
 k(Y)=\frac{x(Y)-x(P)+u}{x(Y)-x(P)+1}.
$$
It has values $1,u$ at $O,-P$. In this fixed generalized Jacobian the class
$$
 3[\operatorname{div}g_q^\natural]+6a[\operatorname{div}k]
            -96\big((q-1)[A_1]-2b[A_i]\big)
$$
lies in the torus and has value $\mathcal B_q^{-8}C_q^{96}$. Here $A_i$ and all field identifications use the originally designated embedding of $i$. The assertion that this difference has modulus value $1$ requires a further equality for the moving divisor in (4). Equation (4) proves elliptic descent of the entire source and its exact abscissa norm.

## An individual nontrivial character retaining the marked Hecke value

Take $\chi:L\to\{\pm1\}$ with kernel $\{0,T_-\}$, so $\chi(T_0)=\chi(T_+)=-1$. Define $H_\chi(V)=\prod_{l\in L}H(V+l)^{\chi(l)}$ and
$$
 C_{\beta,\chi}(X)=H_\chi(\beta w(X)-U+T_-),\qquad
 Q_q(X)=\prod_{\mathrm N\beta=q} C_{\beta,\chi}(X).
$$
Translation of $H_\chi$ by $l$ raises it to the power $\chi(l)$. The involution $\tau_B=\tau$ interchanges the factors $\beta,S\beta S$ as in (3). The involution $\tau_A(A,B)=(T_+-A,B)$ over the other elliptic projection makes the *same* interchange. Indeed use $S_A=-S$, so $S_AU-U=T_+$, and $\psi(\gamma T_+,0)=T_0$. The discrepancy $T_0+T_+=T_-$ acts trivially on $H_\chi$. Both linear transformations fix $H_\chi$ by the proof of (3). Thus $Q_q$ is fixed by both involutions. They generate the Galois group of the degree-four map to $z=t_+(A)=-t_-(B)$, by the two independent quartic branch polynomials above. Simultaneous negation fixes $Q_q$ and negates $z$. Consequently $Q_q$ is a rational function $q_q(T)\in\mathbf F_{q^2}(T)^\times$ on $T=z^2/d$, retaining the true elliptic lifts on both sides.

Translation by the deck element $(T_0,T_+)$ sends $T$ to $T^{-1}$. Indeed $t_+(A+T_0)t_+(A)=-d$ directly from $x(A+T_0)=-d^2/x(A)$. It adds $T_0$ to $w$, so $q_q(T^{-1})=q_q(T)^{-1}$. Likewise $\sigma U=U+T_0$ gives $q_q^\sigma(T)=q_q(T)^{-1}$. Write $v=\sqrt{73}(T-1)/(T+1)$. The simultaneous changes $\sqrt{73}\mapsto-\sqrt{73}$, $T\mapsto T^{-1}$ fix $v$. Hence
$$
 \mathcal Q_q(v):=q_q\!\left(\frac{\sqrt{73}+v}{\sqrt{73}-v}\right)
         \in\mathbf F_q(v)^\times,\qquad
 \mathcal Q_q(-v)=\mathcal Q_q(v)^{-1}.
$$
At $Z_+$, $z=(73+11\sqrt{73})/4,\ T=(97+11\sqrt{73})/24,\ v=73/11$, while $Z_-$ gives $-73/11$. The value at the first mark is
$$
 \boxed{\displaystyle
 \mathcal Q_q(73/11)^3
       =\left(\frac{c_0c_k}{c_ic_j}\right)^{6a}\mathcal B_q^{\,8}.} \tag{6}
$$
In fact the four $G_q$ with shifted centres at $Z_+$ have values $c_l^{2a}B_l^2$ by the proof of R57.97. Their signed product uses $\chi(l)$. The old Hurwitz three-cycle gives $B_i=B_j=B_k$, and $B_0B_iB_jB_k=1$; cubing gives (6). This retains the original Hecke value up to the displayed fixed exponent and scale.

There is a small common curve for the *individual* moving factors in this formula. Use the invariant differential with $U_c=D t_+(A),\ V_c=D t_-(B)$ in the normalization of the two quartic covers, so that $U_c^2=z^4-6dz^2+d^2,\ V_c^2=z^4+6dz^2+d^2$. Each $C_{\beta,\chi}$ is fixed by $\tau_A\tau_B$ and by simultaneous negation. The first negates both $U_c,V_c$ and fixes $z$; the second fixes the derivatives and negates $z$. Their fixed field is the function field of the fixed genus-one curve
$$
                 V^2=T^4-34T^2+1,\qquad V=U_cV_c/d^2 .
$$
It is a genus-one double cover at these good primes. The involution $V\mapsto -V$ induces $\beta\mapsto S\beta S$ on the individual functions. Therefore each nonsingleton pair in the product defining $q_q(T)$ is a genuine quadratic norm from this fixed curve to the $T$-line. The two remaining Gaussian factors are individually functions on the line. Formula (6) uses all these pairs with their exact multiplicities. It does not evaluate their uncomputed product in terms of the marked Miller function.


## Part II. A norm on a fixed rational double cover of the original elliptic curve

Let $E=E_{219}$, $P=(-144,1980)$, $Q=(507,10296)$, and write $T_0=(0,0)$ and $T_\pm=(\pm219,0)$ for its nonzero two-torsion. Use the genus-two curve $C$, its Weierstrass point $W$, the marked point $R_*=(13/5,396/125)$ and the isogeny $\psi:E^2\to J=\operatorname{Jac}(C)$ from the genus-two construction. Put $j(R)=[R-W]$ and $D=j(R_*)$. Write $X_*=(A_*,B_*)$ for the marked lift of $D$. Thus $2A_*+T_0=P$, $2B_*+T_+=Q$, and the conjugate lift is $X_*+(T_0,T_+)$.

Take the original good auxiliary ray $q\equiv13\bmod24$, $(73/q)=-1$, with the hypotheses used in the two marked evaluations. In the chosen Gaussian coordinate the Frobenius of $E$ is $-\pi$, where $\pi=a+bi$ is primary of norm $q$. Put $\gamma=(1+\pi)/2$. Then $[2]\gamma=1-\mathrm{Frob}_q$ on $E$. Since $\pi$ is primary and $q=5\bmod8$, we have $a=3\bmod4$ and $b=2\bmod4$, hence $\gamma=i\bmod2\mathbf Z[i]$. Frobenius on $X_*$ gives $(1+\pi)X_*=(T_0,T_+)$. In particular
$$
                          \gamma P=0,\qquad \gamma Q=T_0.                 \tag{II.1}
$$
Indeed $i$ fixes $T_0$ and exchanges $T_+,T_-$.

The curve
$$
 \mathcal C=\{(z,y)\in E^2:\psi(z,y)\in j(C)-D\}
$$
is defined over $\mathbf Q$. It is the translate by $-X_*$ of $\psi^{-1}j(C)$, independently of the choice of lift of $D$. Its first projection $\rho:\mathcal C\to E$ is finite of degree two. In the four bilinear sections of the fixed model its equation is $f_0(z+A_*,y+B_*)=0$. The second slope $v(B)=y_B/(x_B+219)$ has deck involution $B\mapsto T_--B$. Thus the involution over $z$ is $\tau(z,y)=(z,T_0-Q-y)$. Another involution is
$$
                       \iota(z,y)=(-P-z,-Q-y).
$$
In the untranslated coordinates this is $-X+(T_0,T_+)$, and $(T_0,T_+)\in\ker\psi$, while $j(C)$ is stable under inversion.

Let $H=\prod_sG_s(V-\ell_s)$ be the fixed norm-one function on $J$, with the four labels $\ell_s$ in the order $0,T_+,T_0,T_-$ of the marked construction. Here the three torsion labels on $J$ are identified by $T\mapsto\psi(0,T)$. In this paragraph put $K_\ell(X)=H(\psi X+\ell)$ on $E^2$. These four functions are fixed over $\mathbf Q$. Write $h(\beta)$ for the original dyadic colour of a normalized quaternion of norm $q$. Then on the full curve one has an exact identity
$$
 \rho^* g_q^\sharp=
 \left.[\gamma]^*\left(\prod_{\mathrm N\beta=q}^{\rm normalized}
                         \beta^*K_{\ell_{h(\beta)}}\right)\right|_{\mathcal C},
                       \qquad g_q^\sharp\in\mathbf F_q(E)^\times.        \tag{II.2}
$$
In particular no scalar depending on the point or its chosen sheet occurs. To check the normalization, set $U=\psi\gamma X_*$. The original factor at $X=X_*+(z,y)$ is $H(\beta\psi\gamma X-U+e_q)$; the marked identity $(\beta-1)U+e_q=\ell_{h(\beta)}$ gives exactly the factor on the right of (II.2). All data in that right side are defined over $\mathbf F_q$. For $S=\operatorname{diag}(1,-1)$ the permutation $\beta\mapsto S\beta S$ preserves the set of normalized generators and the dyadic colour. Also $H(SV)=H(V)$: on $C$ the automorphism changes $r$ to $-r$, the original quadratics are interchanged by $(A,B,C')\mapsto(A,-B,-C')$ in each colour, and $S$ fixes all four $\ell_s$. Inversion fixes $H$ as well, by the hyperelliptic involution in its symmetric-square formula. Equation (II.1) gives $\gamma(T_0-Q)=0$, so $\tau$ permutes the factors by $S\beta S$. Descent through the fixed degree-two cover now proves (II.2). Equivalently its square is the field norm of the right side through $\rho$.

There is a complete description of the elliptic divisor in (II.2). For every geometric point $R$ above an old quadratic root let $c(R)$ be its colour, $n_{R,s}=4{\bf1}_{c(R)=s}-1$ and $\Theta_R=j(C)+j(R)$. Use the two hyperelliptic lifts individually. Then
$$
  2\operatorname{div}_E g_q^\sharp
   =\sum_{\beta,R,s} n_{R,s}\ \rho_*
       \left(\mathcal C\cdot(\psi\gamma\beta)^*
                    (\Theta_R+\ell_s+\ell_{h(\beta)})\right).            \tag{II.3}
$$
These are proper Cartier intersections. The roots of each $F_J$ are not rational on this ray; Frobenius sends $\Theta_R$ to a different translate, since $j$ is injective and the principal polarization has trivial translation stabilizer. The irreducible $\mathbf F_q$-curve $(\psi\gamma\beta)(\mathcal C)$ cannot lie in both translates. This argument also applies when $\beta$ is inseparable. Each intersection in (II.3) has length $8q\,\mathrm N\gamma=2q(q+1+2a)$ before multiplication by its signed coefficient. In fact $[\mathcal C]=[\psi^*\Theta]=2\lambda_0$ numerically, where $\lambda_0^2=2$ is the product polarization. The pullback class of the second factor is $2q\,\mathrm N\gamma\,\lambda_0$ by $\beta^\dagger\beta=q$.

More explicitly, choose $\psi(X_R,Y_R)=j(R)$ and let $t$ be defined by $\psi(0,t)=\ell_s+\ell_{h(\beta)}$. The corresponding elliptic divisor is the norm through $\rho$ of the zero section
$$
 f_t\big((\gamma\beta(z,y))_1-X_R,\;(\gamma\beta(z,y))_2-Y_R\big)=0,\qquad
 f_0(z+A_*,y+B_*)=0 .
$$
Use the homogeneous $(1,1)$ equations in the two slope coordinates, including their poles. This gives the precise degree-two resultant, with all multiplicities, over each $z$. Formula (II.3) follows by pullback of the actual divisor of $H$ and the identity $\rho_*\rho^*=[2]$ on divisors (multiplication by two).

Finally (II.1) gives $\gamma(P,Q)=(0,T_0)$, and each normalized $\beta$ fixes $(0,T_0)$ on $E^2[2]$. Applying $\iota$ to (II.2) yields the full function
$$
 \rho^*\frac{g_q^\sharp(-P-z)}{g_q^\sharp(z)}
  =\left.[\gamma]^*\prod_\beta\beta^*
       \frac{K_{\ell_{h(\beta)}+\psi(0,T_0)}}{K_{\ell_{h(\beta)}}}
                                                        \right|_{\mathcal C}.    \tag{II.4}
$$
In each fixed ratio the common product of the four bilinear denominators cancels. The two original marks in (II.2) have first coordinates $0,-P$. With $u=c_0/c_j$ as in the marked evaluation,
$(u^{2a}g_q^\sharp(-P)/g_q^\sharp(0))^3=\mathcal B_q^{-8}$. On the same rational elliptic curve the Miller function is $z\mapsto f_q(2z+P)$, whose quotient at those marks is $C_q^{-1}$. Evaluation of (II.4) against its thirty-second power is the remaining scalar comparison. The norm and resultant specify its entire moving divisor on a fixed curve; the claimed agreement on a positive-density set of primes remains open.


## Preceding constructions and scope

The original physical curve, maps and basis points are in [supplement 91](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md); the genuine half-points are in [supplement 96](R57-ninety-sixth-supplement-the-elliptic-theta-equation-the-physical-two-division-point-and-one-kummer-quadratic.md). The one norm-one function and the two actual marked evaluations, including every local leading value, are in [supplement 97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md). The four bilinear sections and complete elliptic-fibre resultants used here are in [supplement 99](R57-ninety-ninth-supplement-four-bilinear-sections-and-all-reciprocal-elliptic-fibres-of-the-complete-marked-norm.md).

The two main goals remain open. A function on the same curve with the same pair of marked points can have a different ratio of its values there. The exact formulas above retain that remaining ratio rather than equating it merely from descent or from a common divisor class.
