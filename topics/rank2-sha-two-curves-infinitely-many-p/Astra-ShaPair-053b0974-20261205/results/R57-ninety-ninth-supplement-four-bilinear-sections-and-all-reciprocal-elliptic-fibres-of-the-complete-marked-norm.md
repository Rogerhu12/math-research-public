# Four bilinear sections, all reciprocal elliptic fibres, and the exact moving-fibre resultant

This supplement computes the complete marked étale-line norm on the original elliptic curve. Part I gives an exact four-section formula for the fixed norm-one function. Part II keeps every non-axis and axis line, including its central value and its local constants. The final formulas compute the full moving-fibre correction, rather than only its elliptic class-sum. The original Brandt–Miller comparison remains open.

Throughout the two parts, $\psi=p:E^2\to J_C$ and $H=\widetilde G$ denote the same isogeny and the same norm-one function. The original colour labels and physical embedding are those of supplements 92, 96 and 97.

## Part I. Four bilinear sections for the norm-one function

Fix $d=219$, $E:y^2=x^3-d^2x$, $C:ds^2=3(r^2-1)(2r^2+1)(r^2+2)$ and $W=(1,0)$. Use the two maps $\phi_i:C\longrightarrow E$ of the original marked construction and put $J_C=\operatorname{Jac}(C)$, $\psi=(\phi_1^*,\phi_2^*):E^2\to J_C$. The kernel is the graph of an isomorphism $F:E[2]\to E[2]$. Write $T_0=(0,0)$ and $T_\pm=(\pm d,0)$. We use $\Theta_W=\{[R-W]:R\in C\}$ and $\Theta_R=\Theta_W+[R-W]$. Thus $\Theta_R=\{[R+S-K_C]:S\in C\}$ because $2W\sim K_C$.

### The full pullback of the theta divisor

On $E^2$ set
$$
              u(X)=\frac{y_X}{x_X-d},\qquad v(Y)=\frac{y_Y}{x_Y+d}.
$$
Each is a function of degree two. The polar divisors are $[O]+[T_+]$ and $[O]+[T_-]$ respectively. Then $\psi^*\Theta_W$ is the complete $(2,2)$-divisor with affine equation $u+v=0$.

Indeed, if $\psi(X,Y)=[R-W]$, then
$$
        (2X+T_0,2Y+T_+)=(\phi_1(R),\phi_2(R))
$$
since $\phi_1(W)=T_0,\phi_2(W)=T_+$ and $(\phi_{1,*},\phi_{2,*})\psi=[2]$. The displayed elliptic maps satisfy $2x_1+x_2=d$. Duplication gives $x(2X)=(u^2-d)^2/(4u^2)$ and $x(2Y)=(v^2+d)^2/(4v^2)$, so the last relation implies
$$
             \frac{u^2}{(u^2-d)^2}=\frac{v^2}{(v^2-d)^2}.
$$
Its four components have equations $v=\pm u$ and $uv=\pm d$. The component of $\psi^*\Theta_W$ at $(O,O)$ has $v/u=-1$: the two invariant differentials pulled back to $W$ are in ratio $-1:1$, and both slope functions have the same principal part at the elliptic origin. The component $v=-u$ is geometrically irreducible. The two double covers of its $u$-line are given by adjoining square roots of $u^4-6du^2+d^2$ and $u^4+6du^2+d^2$; they have disjoint simple branch sets. Its degrees on the two projections are both two, the same as those of $\psi^*\Theta_W$ by the product pullback polarization. Thus it accounts for the whole divisor. This also computes the marked coordinate
$$
   r^2=\frac{u^4+6du^2+d^2}{u^4-6du^2+d^2},
   \qquad
   r=\frac{2x_Y-d-u^2}{2x_X+d-u^2}
$$
with sign fixed by $r=1$ at the origin. At $r=13/5$ the four possible $u$ are $\pm(73\pm11\sqrt{73})/4$.

The graph label is determined by the three pairs of Weierstrass points at $r^2=1,-1/2,-2$. For $\phi_1$, these are the fibres at $T_0,T_+,O$; for $\phi_2$, they are at $T_+,T_-,O$. Consequently $F(T_0)=T_+$ and $F(T_+)=T_-$, hence $F(T_-)=T_0$. These are equalities in $E[2]$, independent of the sign convention for addition.

### Four normalized ratios

Temporarily choose $\delta^2=d$, and form the four sections of the common product line with polar divisors $[O]+[T_+]$ and $[O]+[T_-]$,
$$
  f_0=u+v,\quad f_{T_-}=u-v,\quad
  f_{T_0}=\frac{uv+d}{\delta},\quad f_{T_+}=\frac{uv-d}{\delta},
  \qquad
  K_s=\frac{f_s^4}{f_0f_{T_-}f_{T_0}f_{T_+}}.                           \tag{1}
$$
The first subscript $0$ denotes the identity of $E[2]$. Every quotient $K_s$ is defined over $\mathbf Q$. Translation of $Y$ by $T_-$ and $T_0$ sends $v$ to $-v$ and $d/v$ respectively. Under the first substitution the four sections are permuted with two negative signs. Under the second they are permuted with the common factor $\delta/v$. Thus for all $T\in E[2]$,
$$
                K_s(X,Y+T)=K_{s+T}(X,Y),\qquad \prod_s K_s=1 .          \tag{2}
$$
All four functions descend exactly through $\psi$. In fact the generators $(T_+,T_-),(T_-,T_0)$ of its kernel act on $(u,v)$ as $(-u,-v)$ and $(d/u,d/v)$. Their actions on the four sections are a common factor and an even number of minus signs. In the fourth powers and the product these signs disappear.

Let $\ell_h$, $h\in\{0,i,j,k\}$, be the four original labelled points of $\ker(\phi_{1,*},\phi_{2,*})$ in the construction of its norm-one function. For every fixed old root point $R$ on $C$ define $t(R)\in E[2]$ by $\psi(0,t(R))=\ell_{c(R)}$. This uses the original transport of the labels. The old root points are all points over the two roots of each of the original 48 quadratics, with its own original colour $c(R)$. Choose any lift $\psi(X_R,Y_R)=[R-W]$ in characteristic zero. Put
$$
          K(X,Y)=\prod_R K_{t(R)}(X-X_R,Y-Y_R).                         \tag{3}
$$
Changing any lift leaves the answer unchanged by kernel invariance. The translated divisor of $f_0$ is exactly the translate of $\psi^*\Theta_W$ constructed above. The zero divisors of the other three sections are its three translates by $(0,T)$ by (2) and the explicit substitutions on sections. They have the same pole divisor as sections in the one product line. Therefore the complete divisor of (3) is the pullback of that of
$$
                H(V)=\prod_h G_h^{J_C}(V-\ell_h),
 \qquad  G_h^{J_C}([R_1+R_2-K_C])=R_h(1,r(R_1))R_h(1,r(R_2)).
$$
In particular there are no omitted one-variable functions. For each $R$ the true coefficients of its four theta translates are $4\mathbf1_{s=t(R)}-1$, precisely as in (1). The fixed source functions $R_h$ have equal numerator and denominator degrees and nonzero leading coefficients at infinity, so there is no extra support above infinity.

Both functions are defined over $\mathbf Q$. To see the colour assertion explicitly, complex conjugation sends $F_{A,B,C}$ to $-F_{A,-B,C}$ and the latter has the same colour by the finite original table. The sum of the exponents in each $R_h$ is zero. Conjugations fixing $\mathbf Q(i)$ permute the two roots and their two lifts without changing the colour. The isogeny, the labelled two-torsion and $W$ are rational. Both functions have norm one over the four translations by the $\ell_h$: for (3) use (2); for $H$ use $\prod_hG_h^{J_C}=1$. Consequently $H\circ\psi=cK$ with $c\in\mathbf Q^\times$ and $c^4=1$. In fact $c=1$. On the real $r$-line no old quadratic has a zero, since its real part at $(1,r)$ is $-B(1+r^2)$ with $B\ne0$. Pairing $J=(A,B,C)$ with $(A,-B,C)$ gives $F_J F_{A,-B,C}=-|F_J|^2$. There are 24 pairs and each exponent is odd; thus every $R_h(1,r)$ is positive on the real line. At a generic real Jacobian point its unique effective degree-two representative is a real divisor, so its two points are both real or conjugate. In both cases $G_h^{J_C}$ is positive. Hence $H$ is positive on generic real points. The root points $R$ in (3) are all nonreal and occur in conjugate pairs of the same colour, making (3) positive there as well. This fixes the constant pointwise. The same equality applies to regularized leading coefficients in the product over all the original branches. Its comparison with the fixed Miller value remains open.


## Part II. The reciprocal elliptic fibres for the complete marked étale-line norm

Use the fixed curve $C$, its marked point $W$, $j(S)=[S-W]$, $L:J\to E^2$, $p=L^\dagger$, and the elliptic coordinates of the ninety-first and ninety-sixth supplements. Here $E=E_{219}$, $L_0=\ker L$ and $p(x,y)\mapsto y-Fx$ identifies $L_0$ with $E[2]$. Write $\ell_c$ for the actual element of $L_0$ attached to the old colour $c$, using the stated labelling at the chosen prime. Let $G_h$ be the Mumford functions and $\widetilde G(Z)=\prod_c G_c(Z-\ell_c)$. Thus the four colours index all elements of $L_0$.

Fix a sufficiently large allowed ordinary Gaussian auxiliary prime $q=\pi\bar\pi$ with the physical embedding $\pi=0\bmod q$. Put $K_q=E[\bar\pi](\overline{\mathbf F}_q)$ of order $q$, and $\rho=d[\bar\pi]=2a$ for $\pi=a+bi$. Assume the nonintersection property from the ninety-seventh supplement: for every old root $t$ and either lift $R_t$ on $C$, no $V\in J[\bar\pi]\setminus\{0\}$ or its translate by $L_0$ lies on $\Theta\pm j(R_t)$. The admissible $q=5\bmod8$ subray there supplies this hypothesis. All products below are geometric, with intersection multiplicities; their total descends to $\mathbf F_q$. Evaluation at zero on an elliptic line means its regular value after restricting to that actual line.

**Non-axis lines.** Let $(k,l)$ be the first column of one normalized Hamilton matrix $\beta$, with both coordinates nonzero. Here $Nk+Nl=q$, $k=1,l=0\bmod2$ and $\gcd(k,l)=1$ in the Gaussian integers: a common prime would have norm dividing $q$ and force one coordinate to vanish. Both Gaussian maps are separable modulo $q$ since their individual norms are positive and less than $q$. Set
$$
 \nu(T)=p(kT,lT),\qquad \lambda=(l,-k)L,\qquad
 \varphi=l\phi_1-k\phi_2.
$$
There is an exact sequence $0\to E\xrightarrow{\nu}J\xrightarrow{\lambda}E\to0$. The primitive vector embeds $E$ into $E^2$, and its image meets $\ker p=\operatorname{graph} F$ trivially, as is seen modulo two. The kernel of $\lambda p=[2](l,-k)$ consists of four translates of that embedded curve. The graph of $F$ maps bijectively onto their four indices because $(l,-k)$ acts there by $-F$. Taking its quotient proves scheme-theoretic exactness. In particular $\nu(E[2])=L_0$ through $T\mapsto-FT$, independent of $\beta$. The degree of $\varphi$ is $2q$ by polarization. In characteristic $q$ it is separable, since its differential is $(l+k/r)\phi_1^*\omega$ and each coefficient is nonzero.

Fix a centre $\Delta\in L_0$. For each of the 48 old quadratics and each of its two roots $t$, choose either $R_t$ over $t$. Write $\epsilon_J=F^{-1}(\Delta+\ell_{c(J)})\in E[2]$. For every $S$ in $\varphi^{-1}(\varphi(R_t))$ define $T_S$ uniquely by $\nu(T_S)=[S-R_t]$. Then the entire line product is
$$
 \prod_{U\in K_q}^{\rm reg}\widetilde G(\nu(U)+\Delta)
 =
 (4d^6)^{96q-48}
 \prod_{J}\ \prod_{F_J(1,t)=0}\
 \prod_{\substack{\varphi(S)=\varphi(R_t)\\S\ne R_t}}
        y([\bar\pi]T_S-\epsilon_J)^{-2}.                            \tag{1}
$$
The spectral index here is the actual first column; its reduced étale image is the line in $\ker\bar\beta$, whereas its differential has image in the complementary tangent realization prescribed by $\beta$. Indexing by adjugates gives the same labels.

To prove (1), put $g_t(T)=S_t^0(kT,lT)$ with the exactly normalized elliptic function of the ninety-sixth supplement. Its positive divisor is the sum of the two fibres above $R_t$ and $\iota R_t$ transported by the corresponding $S\mapsto T_S$. The choices have signs because $[S-R_t]\in\Theta-j(R_t)$ and $[S-\iota R_t]\in\Theta+j(R_t)$. Its poles before cancellation are $4[k]^*[O]+4[l]^*[O]$. The nonintersection property and the coprimality of $k,l$ to $\bar\pi$ show that no nonzero point of $K_q+E[2]$ away from $E[2]$ contributes to the divisor. For clarity, this means that the intersection of its support with $K_q+E[2]$ is contained in $E[2]$.

With the invariant local parameter translated to $e\in E[2]$, the valuations $d_e$ of $g_t$ are $-6$ at $O$ and $-4$ elsewhere. At $O$ each positive fibre contributes one: the tangent test is $k+tl\ne0$ because the old quadratic is nonsplit, whereas the two axis poles each have order four. At $e\ne O$ the poles are from $l$ only, and no positive fibre meets this point: its two-point Mumford presentation is the corresponding pair of Weierstrass points, which excludes $R_t$. The leading coefficients are
$$
 c_O=\frac{(k+tl)^2}{k^4l^4},\qquad
 c_e=\frac{x(e)-d(1+2t^2)/3}{l^4}\quad(e\ne O).
$$
For the second formula the coefficient along $V=O$ of $S_t^0(U,V)$, after multiplying by the fourth power of the invariant parameter on $V$, is $x(U)-d(1+2t^2)/3$ by the quadratic formula of that supplement. This coefficient remains regular at each of the three indicated $e$. Equivalently, $S_t^0$ has only its indicated pole lines, so removal of the $V$-pole gives a regular function near $(e,O)$.

Let $u_\epsilon(T)=1/y([\bar\pi]T-\epsilon)$. Its divisor is $[\bar\pi]^*(4[\epsilon]-\sum_{e\in E[2]}[e])$. At $e\in E[2]$ its valuation is $w_e=4{\bf1}_{e=\epsilon}-1$ with leading coefficient
$$
 b_e(\epsilon)=
 \begin{cases}-\rho^3,&e=\epsilon,\\
 [\rho(3x(e-\epsilon)^2-d^2)]^{-1},&e\ne\epsilon.
 \end{cases}
$$
This follows from $y\sim-z^{-3}$ at $O$ and $\partial y=3x^2-d^2$ at nonzero two-torsion. Tame Weil reciprocity for $g_t,u_\epsilon$ has positive sign at all the four intersections since each $d_e$ is even. The product of the three-to-minus-one readings over the punctured grid is therefore
$$
 u_\epsilon((\operatorname{div}g_t)_{\rm off})
              \prod_{e\in E[2]} b_e(\epsilon)^{d_e}/c_e^{w_e},
$$
where “off” removes all four points $e$. The normalized quadratic resultant identity, applied to the four shifts $\nu(U+e)$, identifies the product over $J,t$ on the left with the corresponding punctured grid for $\widetilde G$. The leading polynomial constants of the old quadratics cancel when multiplied over the four shifts, since $\sum_e w_e=0$. Restoring the actual central reading cancels every $c_e^{-w_e}$. Its total valuation is zero: each $\epsilon_J$ occurs 24 times among the 96 roots.

For any $X$ off the two-torsion,
$\prod_{e\in E[2]}y(X+e)=4d^6$, by translation on the Weierstrass model. Thus $\prod_\epsilon u_\epsilon=(4d^6)^{-1}$ and $\prod_\epsilon b_e(\epsilon)=(4d^6)^{-1}$. The latter contributes $(4d^6)^{432}$ after summing $d_e=-18$ and using the 24 repetitions. The remaining axis poles number $(Nk-1)+(Nl-4)=q-5$ with multiplicity and contribute $(4d^6)^{96(q-5)}$. The hyperelliptic involution identifies the two positive fibres and sends $T_S$ to $-T_S$; the sign from the odd ordinate is $(-1)^{2q-1}$ per root and its 96-fold product is one. The sole removed point in either fibre is $S=R_t$ or $S=\iota R_t$ respectively, of multiplicity one. This gives exactly (1).

**The two pure Gaussian axes.** Parametrize the two actual reduced axis lines by $\nu_x(T)=p(T,0)$, $\nu_y(T)=p(0,T)$. Use $\epsilon_J=F^{-1}(\Delta+\ell_{c(J)})$ on the first and $\epsilon_J=\Delta+\ell_{c(J)}$ on the second. Put $V_{x,t}=\phi_1(R_t)+T_-$ and $V_{y,t}=\phi_2(R_t)+T_0$. Then
$$
 \prod_{U\in K_q}^{\rm reg}\widetilde G(\nu_j(U)+\Delta)
  =(4d^6)^{48}\prod_{J,t} y([\bar\pi]V_{j,t}-\epsilon_J)^{-2}.
 \tag{2}
$$
Indeed after removing the common pole along the other coordinate axis, the per-root functions for the two axes are respectively
$$
 g_{x,t}=x(T)-d(1+2t^2)/3,\qquad
 g_{y,t}=t^2x(T)+d(2+t^2)/3 .
$$
This follows by expanding the same normalized quadratic along either axis. In particular each has exactly the indicated two zeros $\pm V_{j,t}$ and a double pole at $O$ (translation of the abscissa verifies the identification). Common axial poles in the two-variable functions cancel by the zero total old weight. The identical reciprocity now has $d_O=-2$ and the other $d_e=0$, with no off-axis poles; $\prod_\epsilon b_O(\epsilon)=(4d^6)^{-1}$ gives the exponent 48 in (2). The two signs combine to $+1$ over the 96 roots. At a pure Gaussian branch its true differential direction is opposite to its reduced étale axis. The corresponding central readings nevertheless agree, since $R_h(1,0)=R_h(0,1)$ for each old colour: the two leading coefficients are interchanged by sign reversal of the third coordinate among the original marks with the same colour. The remaining $G_h$ factors at nonzero elements of $L_0$ are ordinary nonzero values. No identification of the two tangent lines is used.

Thus every term of the complete marked étale-grid norm is an ordinary ordinate on the original elliptic curve, including the term formerly read in the exceptional tangent direction. In (1) the degree-$2q$ fibres vary with their actual Hamilton columns; the individual points in (2) are fixed before applying $[\bar\pi]$. The unpunctured-grid norm and the complete angular product alone are different readings in the distribution identity, so these evaluations still leave their joint comparison with the original Miller coordinate open.


**The full moving fibre and its normalized Miller correction.** For a non-axis column and one old root put $D=\sum_{S\ne R_t}[[\bar\pi]T_S]$, where the double brackets mean the divisor of the indicated points, with all the preceding fibre multiplicities. Set $m=2q-1$ and let $A$ be its elliptic sum. Then
$$
 A=[\bar\pi]\bigl(T_+-\nu^\dagger j(R_t)\bigr).
$$
Indeed the fibre before applying $[\bar\pi]$, with its single zero restored, is $\nu^*(\Theta-j(R_t))$. The class-sum of $\nu^*\Theta$ is $\bar k T_++\bar l T_-=T_+$, by the line bundle $p^*\mathcal O(\Theta)=\mathcal O(O+T_+)\boxtimes\mathcal O(O+T_-)$ and $k=1,l=0\bmod2$. Pullback of the translated principal polarization changes that sum by $-\nu^\dagger j(R_t)$. For a pure axis use $D=[[\bar\pi]V_{j,t}]$, $m=1$, and $A=[\bar\pi]V_{j,t}$.

Write $f_D$ for the elliptic Miller function with divisor $D-[A]-(m-1)[O]$ and leading coefficient one at $O$, and $u_e(X)=1/y(X-e)$. For any point $x$ write $f[x]$ for its leading coefficient in the invariant translated parameter, including at a zero or pole. Tame reciprocity, squared to remove the intersection sign, gives the exact identity
$$
 u_e(D)^2=u_e[A]^2u_e[O]^{2(m-1)}
       \left(\frac{f_D[e]^4}{\prod_{v\in E[2]}f_D[v]}\right)^2.
 \tag{3}
$$
The support of $D$ misses $E[2]$ by the nonintersection hypothesis, but $A$ need not do so. Equation (3) includes $A=O$ and the other two-torsion without alteration. Across the 96 roots the factors at $O$ change the prefactor of (1) to $(4d^6)^{48}$, also the prefactor in (2). In particular the class-sum on its own omits the displayed Miller correction.

There is a single-variable computation of the entire reading with even this common prefactor removed. Let $M_{\beta,t}(X)=\prod_{U\in D}(X-x(U))$ be monic with all multiplicities. In expressions indexed by $e\in E[2]$ write $M(e)=M_{\beta,t}(x(e))$ for $e\ne O$ and $M(O)=1$. For **each** of the lines in (1) and (2), its complete regular value is
$$
             \prod_{J,t}
             \frac{M(\epsilon_J)^4}{M(T_0)M(T_+)M(T_-)}.           \tag{4}
$$
Indeed $m$ is odd and $\prod_{U\in D} y(U)^{-2}=-1/(M(T_0)M(T_+)M(T_-))$. At $e\ne O$, with $f(X)=X^3-d^2X$, the exact translation law is $y(U-e)=-f'(x(e))y(U)/(x(U)-x(e))^2$. It supplies $M(e)^4/f'(x(e))^{2m}$. Each label occurs 24 times and $\prod_{e\ne O}f'(x(e))=-4d^6$. Thus the denominator from the translation laws cancels the full prefactor $(4d^6)^{48m}$, while the 96 minus signs give one.

For an explicit resultant let $P_k(X)=\prod_{T\in\ker[k],\,T\ne O}(X-x(T))$ and define $P_l$ likewise. The monic polynomial $h$ whose roots are the $x(T_S)$ for $S\ne R_t$ is characterized by
$$
 h(x(T))=c_O^{-1}P_k(x(T))^2P_l(x(T))^2g_t(T).
$$
The right side is even. The divisor of $P_k(x)^2$ cancels the finite poles contributed by $4[k]^*[O]$, with the correct ramification at two-torsion; similarly for $l$. The remaining zero divisor above finite $x$ is the fibre paired with its negative, and the leading coefficient at $O$ gives the specified monic normalization. If $x([\bar\pi]T)=U(x(T))/V(x(T))$ in lowest terms, then
$$
 M_{\beta,t}(X)=
 \frac{\operatorname{Res}_z\bigl(h(z),V(z)X-U(z)\bigr)}
      {\operatorname{Res}_z(h(z),V(z))}.
$$
The denominator is nonzero because no $T_S$, $S\ne R_t$, belongs to $E[\bar\pi]$. For the axes use the degree-one polynomial directly. In the ratio of two centres $\Delta,\Delta+\delta$ the three factors in the denominator of (4) cancel, leaving the fourth power of the product of $M(\epsilon_J+\nu|_{E[2]}^{-1}\delta)/M(\epsilon_J)$ over all roots and all retained lines. This is an evaluation of the entire moving-fibre correction. Identifying this last product with the Miller coordinate at the two fixed Mordell–Weil points requires further arithmetic.


## Exact preceding constructions

The fixed marked maps are in [supplement 91](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md). The complete original quaternion action and Mumford functions are in [supplement 92](R57-ninety-second-supplement-the-normalized-quaternion-isogenies-and-the-complete-219-product-on-its-fixed-genus-two-jacobian.md). The normalized elliptic theta equation and quadratic resultant are in [supplement 96](R57-ninety-sixth-supplement-the-elliptic-theta-equation-the-physical-two-division-point-and-one-kummer-quadratic.md). The norm-one function, the complete distribution formula and the admissible subray with no noncentral grid intersections are in [supplement 97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md). All use the usual original elliptic curve; these norm identities alone make no assertion of finiteness for a new primary component of its Tate–Shafarevich group.
