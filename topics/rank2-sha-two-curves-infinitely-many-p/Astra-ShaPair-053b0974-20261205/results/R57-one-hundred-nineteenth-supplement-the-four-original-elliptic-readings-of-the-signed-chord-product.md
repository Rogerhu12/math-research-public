# The four marked chord functions at the original elliptic points and their signed two-descent

Put $d=219,\ E:y^2=x^3-d^2x$, with $T_0=(0,0)$ and $T_\pm=(\pm d,0)$. The two rational points are the fixed Mordell–Weil basis $P=(-144,1980)$, $Q=(507,10296)$. Use the field $K=\mathbf Q(i)$, the curve $C:d s^2=3(r^2-1)(2r^2+1)(r^2+2)$, its hyperelliptic involution $\iota$, $W=(1,0)$, $R_*=(13/5,396/125)$, $j(R)=[R-W]$, $D=j(R_*)$, and $Y=2D=\psi(P,Q)$. The map $\psi:E^2\to J=\operatorname{Jac}(C)$ has kernel the graph of the three-cycle $T_0\mapsto T_+\mapsto T_-\mapsto T_0$. The two true projections are
$$
 \phi_1(r,s)=\left({d(1-r^2)\over r^2+2},{d^2s\over(r^2+2)^2}\right),
 \qquad
 \phi_2(r,s)=\left({3dr^2\over r^2+2},{2rd^2s\over(r^2+2)^2}\right).
$$
They send $R_*$ to $P,Q$, respectively.

Use the original Gaussian ray of R57.106 with the additional three-division splitting of R57.112, R57.115 and R57.116, excluding bad reduction of the fixed equations and marked data. Write $B=\mathcal B_q$, $\pi=a+bi$ primary, $n=(2a-a_q(E_*))/2$, and $V=R_\lambda(\operatorname{ann} v)$, with $v=(1,1+i)^t,\ v^\perp=(-1+i,1)^t$, $E_*:y^2=x(x-1)(x+2)$. The fixed unit away from its finite bad set $u^{\mathrm{inv}}\in K^\times$ is the ratio of the two genuine nine-point translated norms in R57.116 (1). The normalized original angular value $L_q$ satisfies $L_q^3=B^8 V^{-12a}$. The following construction gives rational functions on the two original copies of $E$, and computes their joint reading on the four points $P,-P,Q,-Q$.

## A fixed correspondence with two original markings

On $E_U$ set $k=x(U)+d,\ K_0=2d^2$ and $f(r)=(r-13/5)/(r-1)$. Let $Z$ be the complete normalization of the fibre product of the three double covers
$$
         f(r_+)=k^3,\qquad f(r_-)=(K_0/k)^3,\qquad
         x(T')=k^2+K_0^2/k^2+1,
       \qquad R_\pm=(r_\pm,s_\pm)\in C,\quad T'\in E .
$$
All components enter every norm. Each cover is generically separable and the total generic degree over $E_U$ is eight. This multiplicity convention also works upon reduction. Put $p_\pm:Z\to C,\ p_\pm=R_\pm$. Translation by $T_-$ followed by inversion on $E_U$ sends $k$ to $K_0/k$, by the two-torsion addition formula on the displayed Weierstrass equation. Thus
$$
        \mathfrak j(U,R_+,R_-,T')=(T_--U,R_-,R_+,-T')
$$
is an involution on the entire normalization. Set $Y_0=D+jR_+-jR_-$. Then $Y_0\circ\mathfrak j=Y-Y_0$.

Keep the four $3$-neighbour isogenies $\delta_i:J\to J'=E^+\times E^-$ of R57.116, with matrix rows $(1+\epsilon i,-\eta)$, $(\eta,1-\epsilon i)$, indexed by $i=(\epsilon,\eta)$. Here $E^\pm=E/\langle T_\pm\rangle,\ \rho_\pm:E\to E^\pm$ and $T'_0=(0,0)$ on both targets. Put $F_i=\operatorname{Nm}_{\delta_i} H_\lambda$, using the exact even rational function of R57.115. For each actual $\beta$ on the original norm-$q$ sphere, retain the exact factorization $\delta_i\beta=e_\beta\beta'\delta_{++}$, $e_\beta=\pm1$, from R57.116. Write $\lambda_\beta=\lambda(l_{h(\beta)})$; its sum is $2a$. On $Z$ form
$$
 \widetilde X=(\rho_+(-3T'),\rho_-U),\quad
 Z_\beta=\delta_i Y_0+e_\beta\beta'\widetilde X,\quad
 Z_{\rm base}=\delta_{++}Y_0+\widetilde X,\quad
 F={\prod_\beta F_i(Z_\beta)^{\lambda_\beta}\over F_{++}(Z_{\rm base})^{2a}} .
$$
This is the actual degree-nine norm on the étale cover $3T=U$ evaluated with $X=\psi(vT+v^\perp T')$, by precisely the rowwise kernel argument of R57.116 (4), now with centre $Y_0$. The polarized product isogenies, not a new choice of eigenvectors, specify every factor.

As $\rho_-(T_-)=O$, one has $\widetilde X\circ\mathfrak j=-\widetilde X$. Therefore $\widehat F=F/(\mathfrak j^*F)$ has the exact product expression
$$
 \widehat F=
 \left(\prod_\beta
  \left({F_i(Z_\beta)\over F_i(Z_\beta-\delta_iY)}\right)^{\lambda_\beta}\right)
 \left({F_{++}(Z_{\rm base})\over F_{++}(Z_{\rm base}-\delta_{++}Y)}\right)^{-2a}.
                                                               \tag{1}
$$
Evenness of each true nine-point norm gives the indicated minus sign. The displacement in every row is constant on $Z$ and comes from the original $P,Q$:
$$
   \delta_iY=(\rho_+ R_i,\rho_- S_i),\qquad
   R_i=(1+\epsilon i)P-\eta Q,\qquad S_i=\eta P+(1-\epsilon i)Q .
                                                               \tag{2}
$$
These points have infinite order. For example $P,Q$ are independent over $\mathbf Z$, and conjugation separates their rational and imaginary Gaussian parts since $i$ is defined over $K$. The actual difference of old translated theta divisors in (1) is part of the construction.

## Fibres, common local parameters, and the four original readings

Over $U=T_-$ there are eight unramified geometric branches. Here $k$ has order two, $R_-=W$ with local parameter of order three, $T'=O$ with local parameter of order two, and $R_+=R_*$ or $\iota R_*$, with $r_+-13/5$ of order six. Each choice for $R_+$ has four branches, coming from the two local square roots on each of the other double covers. The assertions follow directly from the simple ramification of $C\to\mathbf P^1_r$ at $1$, its unramified fibre at $13/5$, and the double pole of $x$ at $O$. Over $U=O$ the same conclusions hold with the two $C$-labels exchanged. Geometric branches need not be individually rational after reduction, and their complete orbit product is understood.

At $T_-$, $Y_0=Y$ for $R_+=R_*$, and $Y_0=0$ for $R_+=\iota R_*$. At $O$, $Y_0=0$ for $R_-=R_*$, and $Y_0=Y$ for $R_-=\iota R_*$. At a zero centre, variation of $Y_0$ has order at least three; at the nonzero centre it is congruent to the constant $Y$ to the same precision. In both fibres $\psi(vT_-)=0$, and the whole three-division fibre gives $\psi(vE[3])$. For centre $Y$ this gives $F=(u^{\rm inv})^n$ by the true four-slope calculation of R57.112 and R57.116. For centre zero, the eight regular lifts contribute a product of one. At the central lift the linear term of $T$ has order one, the parameter of $T'$ has order two and nonzero initial coefficient, and the centre changes only in order at least three. In particular in the unique exceptional row the order-two term along $v^\perp$ precedes both the centre and the Frobenius term; the same homogeneous quotient defining the true angular value is read. It follows that $F=L_q$ there. These assertions also show the meromorphic product defines a nonzero function on every component. They verify the values of the *complete* products before evaluating any divisor at the endpoints.

Let $\Delta=[R_*]-[\iota R_*]$. The divisor $p_+^*[R_*]$ consists of exactly the four branches just described over $T_-$, each with multiplicity six, and similarly for its other marking. The reciprocal statement for $p_-$ uses $O$. Thus $F$ and $\widehat F$ are units along these four divisors and
$$
               \widehat F(p_+^*\Delta)
       =F(p_+^*\Delta-p_-^*\Delta)
       =\big((u^{\rm inv})^n/L_q\big)^{48}.                       \tag{3}
$$
The signs and the exponent use the given degree-six ramification, including on the second set of four points.

Define the two rational functions on the **original** elliptic curve $E$ by
$$
       M_{1,q}=\operatorname{Nm}_{\phi_1p_+}\widehat F,\qquad
       M_{2,q}=\operatorname{Nm}_{\phi_2p_+}\widehat F .
$$
As actual divisors on $C$, one has
$$
  2\Delta=\phi_1^*([P]-[-P])+\phi_2^*([Q]-[-Q]).
$$
Indeed the other involution of the first double cover is $a(r,s)=(-r,s)$, and that of the second is $a\iota$. The two unwanted terms at $r=-13/5$ cancel with opposite signs. The maps are unramified at all four markings for the primes in use. Equations (1) and (3) give
$$
 \boxed{\ 
  {M_{1,q}(P)\over M_{1,q}(-P)}\,{M_{2,q}(Q)\over M_{2,q}(-Q)}
        =(u^{\rm inv})^{96n} L_q^{-96}
        =(u^{\rm inv})^{96n} B^{-256}V^{384a}. \ }                 \tag{4}
$$
There is also an exact function identity that specifies the left side at any simultaneous zero or pole. Write $N=\operatorname{Nm}_{p_+}\widehat F$. At a variable point $R\in C$, the two pulled-back ratios on the left, now evaluated at $(\phi_1R,\phi_2R)$ and their negatives, multiply to $(N(R)/N(\iota R))^2$, by the two commuting deck involutions. Equivalently use the single parameter $x(\phi_1R)-x(P)=-(x(\phi_2R)-x(Q))/2$, since $2x(\phi_1R)+x(\phi_2R)=d$. Specialization at $R_*$ gives the nonzero finite joint leading quotient even when an extra point at $r=-13/5$ individually meets a zero or pole. This includes its tangent coefficient, with no arbitrary choices on the two factors. On the subray $2a\equiv a_q(E_*)\equiv0\bmod p^e$ the factors $u^{\rm inv},V$ contribute zero angular index to (4) for odd $p$. The coefficient of the true angular index of $B$ is $-256$, a unit at every such $p$.

More precisely, write $C_i=\delta_i\Theta$ for the cubic chord curve of R57.116, and $R_0$ for an old marked root on $C$ in the actual old divisor. The sign here denotes a translate of points: in the original Mumford symmetric-square expression at $X=jS_1+jS_2$, setting $S_1=R_0$ gives precisely the component $jR_0+jC$. Thus one subtracts $\delta_i(jR_0+l)$ from the two arguments when evaluating the equation of this component. Each $F_i(Z_\beta)/F_i(Z_\beta-\delta_iY)$ in (1) pulls back the divisor
$$
 \sum_{R_0,\,l\in L}4\lambda(c(R_0))\lambda(l)
   \big([C_i+\delta_i(jR_0+l)]-[C_i+\delta_i(jR_0+l)+\delta_iY]\big).
                                                                    \tag{5}
$$
Include the base row with coefficient $-2a$; take the pushforward by $\phi_jp_+$ to obtain $\operatorname{div}M_{j,q}$. Formula (5) is an identity of divisors on the split surface and its pullbacks as Cartier rational functions. One may take their intersections using the full product, moving a common test point before specialization at a coincident endpoint. The row restrictions are proper: on a zero-centre fibre the eight noncentral lifts avoid the full old divisor and the central physical tangent is outside every old tangent, as in R57.116. For a translated row use the other fibre under $\mathfrak j$. Both statements retain any isolated intersections with their multiplicities.

## The complete two-torsion cross ratio on the original square

There is an explicit reading of (5) on $E^2$. It gives both the symmetric and the alternating part of each four-term chord; keeping both is needed for the value. For the $++$ chord use coordinates $A\in E^+$ after the fixed translation by $T'_0$, $B'\in E^-$, and column vectors $v_A=(1,x(A),y(A))^t$, $v_{B'}=(1,x(B'),y(B'))^t$. The equation of R57.116 (2), moved to the left, is $H(A,B')=v_A^t M v_{B'}=0$ with
$$
 M=\begin{pmatrix}49d^3&(1-2i)d^2&0\\-(1+2i)d^2&3d&0\\0&0&1\end{pmatrix},
 \qquad \det M=152d^4 .
$$
For the other $i$ use the fixed conjugations, inversions and two-torsion shifts of R57.116; in particular a sign change in an elliptic argument changes the sign of its moving displacement as well. All computations below commute with those coordinate changes. At a fixed old root first subtract its actual translate, then insert the fixed chord coordinate. The four dyadic terms are
$D_{ab}=H(A+aT'_0,B'+bT'_0)$ for $a,b\in\{0,1\}$.
The contribution is the $4\lambda(c(R_0))$-th power of the complete cross ratio $D_{00}D_{11}/(D_{10}D_{01})$. This convention follows from $\lambda'$ being negative on each coordinate axis; any specified base-label shift is kept in $A,B'$.

Let $\widehat\rho_\pm$ be the dual isogenies. Write $U_1=(x_1,y_1)=\widehat\rho_+(A)$, $U_2=(x_2,y_2)=\widehat\rho_-(B')$ on the original $E$, and $e_1=d,e_2=-d$. For a point $A'$ on the corresponding factor put $g(A')=y(A')/x(A')$ in the displayed Vélu coordinates. In those coordinates $x(U_j)=g(A')^2/4+e_j,\ y(U_j)=(1-d^2/x(A')^2)y(A')/8$. Translation by $T'_0$ sends $(x,y)$ to $(d^2/x,-d^2y/x^2)$ and $g$ to $-g$.
Define matrices and columns on the original $E^2$ by
$$
 U^{(j)}=
 \begin{pmatrix}
  1&2x_j+e_j&4y_j\\ 2x_j+e_j&d^2&0\\
  4y_j&0&-4d^2(x_j-e_j)
 \end{pmatrix},\qquad
 w_j=\begin{pmatrix}-d^2\\2x_j+e_j\\-y_j/(x_j-e_j)\end{pmatrix}.
$$
In fact, for $p=v_{A'},p'=v_{A'+T'_0}$, the symmetric tensor $(p p'^t+p'p^t)/2$ is $U^{(j)}$; the alternating column $p\times p'=2g(A')w_j$. These statements follow by substitution, including $x+x'=4x_j+2e_j$. Thus with
$$
   \mathcal S=\operatorname{tr}(U^{(1)} M U^{(2)}M^t),\quad
   \mathcal W=w_1^t\operatorname{cof}(M)w_2,\qquad
   h=g(A)g(B'),\quad h^2=16(x_1-d)(x_2+d),
$$
the entire cross ratio is the following rational function on the indicated quadratic cover of the original square:
$$
              {D_{00}D_{11}\over D_{10}D_{01}}
                    ={\mathcal S+2h\mathcal W\over
                       \mathcal S-2h\mathcal W}.                      \tag{6}
$$
Here $\operatorname{cof}$ is the matrix of cofactors, with no transpose in the cross-product pairing. To check the factors of two, $D_{00}D_{11}+D_{10}D_{01}=2\mathcal S$, and the difference is $(p\times p')^t\operatorname{cof}(M)(v_{B'}\times v_{B'+T'_0})=4h\mathcal W$. In particular the norm of $\mathcal S+2h\mathcal W$ down to $E^2$ is $D_{00}D_{11}D_{01}D_{10}$. Inversion in (6) is precisely the action of the deck involution. The actual lifted arguments fix $h$ and distinguish a given reading from its inverse.

The fixed shift of this radical in (1) has an exact sign. On either factor write $A'$ for a variable lift and $\alpha$ for a fixed one, $U=\widehat\rho A'$, $R=\widehat\rho\alpha$, $e=\pm d$. For $R\ne O,T_e$ put
$$
 \ell_{U,R}(e)=y(R)+(e-x(R)){y(U)-y(R)\over x(U)-x(R)} .
$$
It is the ordinate of the line through $U,R$ at abscissa $e$. As an equality of rational functions on the source elliptic curve one has
$$
                  g(A'+\alpha)g(A')g(\alpha)=-8\ell_{U,R}(e).
                                                                    \tag{7}
$$
Indeed, evaluating the cubic cut by this line at $e$, a root of the elliptic cubic, gives
$\ell_{U,R}(e)^2=(x(U)-e)(x(R)-e)(x(U+R)-e)$. This proves the equality after squaring. With $t=-x(A')/y(A')$ near $O$, $g(A')=-1/t$, the parameter of $U$ is $2t+O(t^2)$, and $\ell_{U,R}(e)=(x(R)-e)/(2t)+O(1)$. Since $g(\alpha)^2=4(x(R)-e)$, comparison gives precisely the displayed negative sign. The formula extends with the same normalization to tangencies and coincident values by the rational identity.

For example, the displacement by $-\delta_iY$ uses $\alpha_1=-\rho_+R_i,\ \alpha_2=-\rho_-S_i$ in the unaltered coordinates. Denote their images on $E$ by $R'_1=-2R_i,\ R'_2=-2S_i$ and $g_j=g(\alpha_j)$. If $h'$ is the radical in the displaced row of (1), equation (7) gives
$$
            h'h={64\,\ell_{U_1,R'_1}(d)\,\ell_{U_2,R'_2}(-d)
                       \over g_1g_2}.                                \tag{8}
$$
The fixed shifts in the coordinate definitions commute with these translations; under an inversion use the corresponding transformed $\alpha_j$. In particular one may work throughout with the same lifted quadratic function field when comparing the two terms. Its change of radical is prescribed by the two genuine Miller lines evaluated at the original points $T_+,T_-$. This retains the local tangent convention and all four values in each old row. In (8), $g_1,g_2$ are nonzero constants in the fixed field of (2), independent of $q$; their signs refer to the actual named isogeny images.

The comparison still to be determined is the value, on these original marked points, of the divisors (5) after summing the full sphere. Equations (6)–(8) describe their moving lines on the original copies of $E$. Equation (4) gives the product of the four marked evaluations including their joint tangent normalization. Equality of that full weighted product with the canonical Poincaré–Miller value of R57.94 on the same curve would require an additional divisor or marked-value identity. These formulas alone give no lower bound on the order of $B$ for infinitely many auxiliary primes.
