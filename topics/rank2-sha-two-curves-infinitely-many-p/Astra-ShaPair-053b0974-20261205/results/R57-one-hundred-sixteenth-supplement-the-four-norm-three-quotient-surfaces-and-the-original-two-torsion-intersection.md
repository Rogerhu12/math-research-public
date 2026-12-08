# The four norm-three quotient surfaces and the original two-torsion intersection

Use $E:y^2=x^3-d^2x,\ d=219,\ K=\mathbf Q(i)$, the genus-two curve $C:d s^2=3(r^2-1)(2r^2+1)(r^2+2)$, $W=(1,0)$, $R_*=(13/5,396/125)$, $jR=[R-W]$, $\Theta=jC\subset J$, $D=jR_*$ and $Y=2D=\psi(P,Q)$. The map $\psi:E^2\to J$ has kernel $G=\{(t,Ft)\}$, with $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$, and pulls the principal polarization back to twice the product polarization. Write $\rho_\pm:E\to E^\pm=E/\langle T_\pm\rangle$ for the normalized Vélu maps, with abscissa $(y/(x\mp d))^2$. The targets have equations $Y_\pm^2=X_\pm^3\mp6d X_\pm^2+d^2 X_\pm$. Keep the R57.106 original Gaussian ray and the additional three-division splitting of R57.112 and R57.115. Write $\pi=a+bi$, $n=(2a-a_q(E_*))/2$, $V=R_\lambda(\operatorname{ann}v)$, $v=(1,1+i)^t$, $v^\perp=(-1+i,1)^t$, and $B=\mathcal B_q$. All curves used before reduction are fixed.

## Four actual kernels and a split target

For $\epsilon,\eta\in\{1,-1\}$ use the integral Hamilton representatives
$$
 \delta_i=\begin{pmatrix}1+\epsilon i&-\eta\\
                      \eta&1-\epsilon i\end{pmatrix},
 \qquad i=(\epsilon,\eta),\qquad \delta_i^\dagger\delta_i=3I .
$$
The symbol $i$ inside a matrix entry denotes the Gaussian square root of minus one. Over $\mathbf F_9$ these matrices have the four distinct null kernel slopes $\eta(1+\epsilon i)$, so they represent the entire norm-three neighbour set. For example distinct kernels give distinct left-unit classes for the factorization calculations below, and a primitive norm-three quaternion has a kernel line at 3 among precisely those four.

On $E^2[2]$ every matrix is $A=\left(\begin{smallmatrix}1+i&1\\1&1+i\end{smallmatrix}\right)$, with $A^2=1$. Encode $T_+,T_0,T_-$ as $1,2,3$ with xor addition. For $t=1,2$, $A(t,Ft)=(1,3),(1,0)$ respectively. Therefore $A G=G'=\langle(T_+,0),(0,T_-)\rangle$. Writing $J'=E^+\times E^-$ with quotient map $\psi'=(\rho_+,\rho_-)$, each matrix induces a genuine degree-nine isogeny $\delta_i:J\to J'$. It sends the physical two-primary translations $l_{T_+},l_{T_0}$ to $(0,T'_0),(T'_0,0)$, where $T'_0=(0,0)$ on the appropriate Vélu target. Thus $L'=\delta_i L$ is the product of these two cyclic groups and the transported character $\lambda'$ is negative on each axis. The result is independent of the two signs. The adjoint matrix induces the dual polarized isogeny $J'\to J$, and composition gives $[3]$. The pullback of the product principal polarization is $3\Theta$, by pulling to $E^2$ and using the displayed Hermitian norm.

Let $F_i=\mathrm{Nm}_{\delta_i}H_\lambda$, with the exact R57.115 rational function $H_\lambda$. The kernel of the first matrix $\delta_{++}$ on $J$ is $\psi(v E[3])$; it has order nine since $\psi$ has 2-power kernel. The kernel of $\delta_{--}$ is its image by $S:(U,V)\mapsto(-iV,-iU)$, since $\delta_{--}S=S\delta_{++}$. Consequently the fixed invariant number of R57.115 has the literal description
$$
                   u^{\rm inv}=\frac{F_{--}(\delta_{--}Y)}
                                      {F_{++}(\delta_{++}Y)} .         \tag{1}
$$
In the two full nine-point norms the common central factor $H_\lambda(Y)$ cancels. Its regularity and nonzero value can be checked by the R57.112 resultant formula at $2293,\ i=600$, with $T=O$: all $4\cdot48$ factors have nonzero numerator and denominator. The other factors were checked in R57.115.

## The cubic projections and their actual chord

For $\delta_{++}$, the two projective morphisms $C\xrightarrow{j}J\to J'$ have the following abscissas:
$$
 X_+(r)=\frac{2id(r+1)(2r^2+1)}{(r-1)(2r-1+3i)^2},\qquad
 X_-(r)=-\frac{d(r+1)((2+i)r+1-i)^2}{(r-1)(r^2+2)} .
$$
Write $R=X_+/d,\ T=X_-/d,\ L_+=(1+i)r+1,\ L_-=1-i-r$. Then
$Y_+=-d s X_+'/(3L_+)$, $Y_-=d s X_-'/(3L_-)$.
These formulas are exact including the sign. To verify them put $G_0=(r^2-1)(2r^2+1)(r^2+2)$. If $N/D$ is either of $R,T$, direct multiplication gives
$$
       G_0(N'D-ND')^2=3L_\pm^2\,N(N^2\mp6ND+D^2)D .
$$
This identity of Gaussian polynomials has zero difference coefficient by coefficient. Thus the displayed coordinates give morphisms to the appropriate smooth projective elliptic curves. Both send $W$ to $O$. Their invariant differentials pull back to $-3L_+\,dr/(2ds)$ and $3L_-\,dr/(2ds)$. Here and below $ds$ in a denominator of this notation means $d\cdot s$, with $d=219$. Indeed the two original quotient coordinates satisfy
$\phi_1^*\omega=-3r\,dr/(d s)$, $\phi_2^*\omega=3\,dr/(d s)$; the original square lifts of $j$ have half these differentials because the dual composite is doubling. Normalized Vélu maps preserve the invariant differential. This gives exactly the two rows of the asserted matrix. In characteristic zero two such maps with the same differential and base point coincide, by subtracting them as maps to an abelian variety. These fixed identities can then be reduced at every good prime. Each map has degree three, also seen either from its abscissa or from $\delta_{++*}\Theta\equiv3$ times the product polarization.

For $\epsilon=-1$ take the Gaussian conjugates. Changing $\eta$ negates the second coordinate before and after the matrix. The automorphism $(r,s)\mapsto(-r,s)$ has this action on the original Jacobian, with the shift $jW'$ on the based curve, $W'=(-1,0)$. Its image in $J'$ is $(T'_0,T'_0)$. Therefore changing $\eta$ is obtained on the image curve by $(A,B_1)\mapsto(A,-B_1)+(T'_0,T'_0)$. This describes every source and target translation without choosing divisions of marked points.

Write $(x,y)=A+T'_0\in E^+$ and $(X,Z)=B_1\in E^-$. The image curve for $\delta_{++}$ has the single chord equation
$$
              y Z=-49d^3+(1+2i)d^2x+(-1+2i)d^2X-3d\,xX .              \tag{2}
$$
For verification, $x=d/R,\ y=-Y_+/R^2,\ X=dT,\ Z=Y_-$. If $R=N/D_0,\ T=M/E_0$ as above and $N_1=N'D_0-ND_0',\ M_1=M'E_0-ME_0'$, substitution into (2), with all denominators cleared, is
$$
 G_0 N_1M_1 =
 3L_+L_-\big[-49N^2E_0^2+(1+2i)ND_0E_0^2+
                 (-1+2i)N^2ME_0-3ND_0ME_0\big].
$$
The factors above give identical coefficients on both sides. The image is generically one-to-one: otherwise on a dense open of $\Theta$ one of the finitely many nonzero three-torsion translates would take points back into $\Theta$, contradicting its trivial translation stabilizer. The displayed nonzero section of $\mathcal O(3O)\boxtimes\mathcal O(3O)$ has the same divisor class as the image in the shifted coordinates, and the same bidegree $(3,3)$, so its complete effective zero divisor is the image. Fixed-component exceptions can also be excluded by the positive ample degree of any residual effective divisor.

There is no hidden branch at an old quadratic direction. For example for the first image, divide $N(r)D_0(t)-D_0(r)N(t)$ and $M(r)E_0(t)-E_0(r)M(t)$ by $r-t$, then take the resultant in $r$. Divided by $62208$ it is
$$
 (2+12i)+12t+(10+30i)t^2+18t^3+3t^4-18t^5+
                    (10-30i)t^6-12t^7+(2-12i)t^8.
$$
At $2293,\ i=600$, the Euclidean gcd with each of the 48 original $F_M(1,t)$ is one, and none of their leading coefficients vanishes. This also proves the characteristic-zero noncollision. The abscissas at the two common poles and the hyperelliptic branch points are handled by the projective formulas. At an old root outside these fixed positions $r$ is unramified on the source; all four images are obtained by the indicated sign symmetries. One may equally retain full section intersection multiplicities at the finitely many excluded reductions.

For each genuine old $R_0$ and translation label $l$, translate the left minus the right side of (2) by $\delta_i jR_0+\delta_i l$, using the indicated conjugation and shifts for the other three $i$. With the R57.97 multiplicities these affine chord functions give $F_i$ up to an overall constant. Indeed, in $\operatorname{div}H_\lambda$ the coefficient at $R_0,l$ is $4\lambda(l)\lambda(l_{c(R_0)})$, by summing $4[c=l]-1$ over all four translates. In a fixed old row the terms with equal first coordinate and opposite second label have opposite weights, and conversely. Consequently the divisors at infinity from each of the two affine elliptic coordinates cancel separately and completely. The remaining divisors are exactly the isogeny pushforwards of the old theta translates. The ratio of the two functions is constant by properness. Translation by a negative member of $L'$ inverts each full expression, so that constant has square one. If a normalized ratio at two points is wanted it cancels exactly. In formulas using $F_i$ below the function is always the genuine norm itself.

## Commutation with the original coloured sphere

Write the original primitive rows $\beta=a_0+b_0i+c_0j+d_0k$ with $a_0=1\bmod4$ and the other three coordinates even. Every such row acts on $J$ and $J'$, being the identity modulo two on the square. For any $i,\beta$ there is a unique $j$ such that
$$
                 \delta_i\beta=e\,\beta'\delta_j,\qquad e\in\{1,-1\},
                                                                       \tag{3}
$$
with $\beta'$ a normalized row of norm $q$. In fact $\beta$ permutes the four null lines modulo three, and the kernel of $\delta_i\beta$ specifies $j$. Then $\delta_i\beta\delta_j^\dagger/3$ is integral by the kernel criterion over $\mathbf F_9$ (divisibility in Gaussian entries gives divisibility of integral quaternion coordinates). It has norm $q$. The common invertible reduction of $\delta_i,\delta_j$ at two makes its reduction the identity; the sign is chosen to normalize its real coordinate modulo four. Conversely, given $\beta',j$, the image line of $\beta'\delta_j\bmod3$ specifies $i$, and the same calculation supplies $\beta$. This is an exact factorization of the two neighbour correspondences.

Let $t_i\in L$ be the labels $0,i,j,k$ for the indices $++,+-,-+,--$, respectively, with $t_{++}=0$. In this sentence $i,j,k$ on the right are the old quaternion-colour labels. The genuine colour change in (3) is
$$
                   l_{h(\beta')}=l_{h(\beta)}+t_i+t_j.
$$
One direct verification uses the normalized half-coordinate parities of $b_0,c_0,d_0$. For fixed index $i$, $\delta_i\beta\delta_i^{-1}\equiv\beta\bmod4$ because $\beta=1+2M$, the Lipschitz algebra modulo two is commutative, and $\delta_i$ is invertible at two. For $\delta_i\delta_{++}^{-1}$ the three parity changes are $((\epsilon-1)/2,(\eta-1)/2,(\eta-\epsilon)/2)\bmod2$, up to the harmless real-coordinate normalization sign. On the original four odd parity triples $111,100,010,001$ this is precisely addition by the listed colour. In particular, if $s_i=\epsilon\eta$, $\lambda(l_{h(\beta')})=s_i s_j\lambda(l_{h(\beta)})$. With the corresponding fixed translations on the target even the affine rows agree up to the sign in (3), which acts trivially on their two-torsion labels. Therefore summing the four branches with signs $s_i$ does commute with the true $q$-operator. The ratio (1) uses the opposite coefficients on $--,++$; the commuting signed norm has the same positive coefficient on this pair. The following computation keeps each branch and its actual sign.

## An étale three-division pullback and the remaining two-torsion intersection

On $E_U$ put $k=x(U)+d$, with $\operatorname{div}(k)=2[T_-]-2[O]$. Let $X_0$ be the complete normalization, taking all components, of the fixed degree-four correspondence
$$
   f(r)=(r-13/5)/(r-1)=k^3,\qquad
   x(T')=k^2+k^{-2}+1,\qquad R=(r,s)\in C,\quad T'\in E .
$$
The same proof works with $(2d^2)^2k^{-2}$ in place of $k^{-2}$, a choice useful for the symmetry $U\mapsto T_--U$. Form the genuine degree-nine étale pullback $X_1=X_0\times_{E_U,[3]} E_T$. At the good primes in use its entire deck group is rational. On $X_1$ use $Y_R=2jR,\ X=\psi(vT+v^\perp T')$ as in R57.115, and the genuine function
$$
             \mathscr F=
        {\prod_\beta H_\lambda(Y_R+\beta X)^{\lambda(l_{h(\beta)})}
                  \over H_\lambda(Y_R+X)^{2a}} .
$$
For each $\beta$ choose $i=i(\beta)$ so that (3) holds with $j=++$, and keep the associated $\beta',e$. The integral identity
$$
   \delta_{++}[\,v,v^\perp\,]=
               \begin{pmatrix}0&-3\\3&0\end{pmatrix}
$$
is an equality on the square. Consequently
$\widetilde X=\delta_{++}X=(\rho_+(-3T'),\rho_- U)$ on $J'$. The exact full three-division norm on $X_0$ is
$$
 \boxed{\quad
 \mathscr G=\operatorname{Nm}_{X_1/X_0}\mathscr F
     ={\prod_{\beta} F_{i(\beta)}
            (\delta_{i(\beta)}Y_R+e\,\beta'\widetilde X)^{\lambda(l_{h(\beta)})}
       \over F_{++}(\delta_{++}Y_R+\widetilde X)^{2a}}.\quad}         \tag{4}
$$
To see this for each row, translation of $T$ by $E[3]$ adds all nine different points of $\psi(vE[3])=\ker\delta_{++}$ to $X$. Their images under $\beta$ are all nine points of $\ker\delta_{i(\beta)}$. Their product is therefore exactly the indicated $F_i$ evaluated on the split surface. There are no idempotent or degree denominators. The old point $R_0$ of the chord functions and the varying point $R$ on $X_0$ remain separate. This rowwise argument works before taking a weighted sum, including the antisymmetric mark (1).

Above $U=T_-$, $k$ has order two, $R=R_*$ or $\iota R_*$, and $T'=O$. Each of the four geometric branches maps unramified to $E_U$: at the second elliptic point $x(T')$ has a pole of even order four, and the first hyperelliptic value is unramified. The lifts have $T=T_-+S,\ S\in E[3]$, as $3T_-=T_-$. Further $\psi(vT_-)=0$, since $(1+i)T_-=FT_-$. The central $S=0$ contributes exactly one to (4), as the sum of the row signs is $2a$ and $H_\lambda(\pm Y)$ is a unit. For $S\ne0$ the exact matrix of R57.112 gives the whole product over the four pairs equal to $(u^{\rm inv})^n$, on each branch. It is independent of the sign of $Y_R=\pm Y$ by evenness and permutation $S\mapsto-S$.

Above $U=O$, $k$ has order $-2$; the hyperelliptic parameter at $W$ has order three, and $T'=O$ has elliptic parameter of order two. Again there are four unramified branches. The nine lifts are indexed by $T=S\in E[3]$. All eight nonzero points contribute a product of exactly one by the $Y_R=0$ case of the same matrix and $H_\lambda\circ S=H_\lambda$ for the reciprocal automorphism of R57.112. They are regular, since the original R57.106 ray avoids the old divisor on rational points off $L$. At $S=0$ the local coordinate of $T$ has order one because $[3]$ is étale. Every ordinary row has its true direction, and in the exceptional row the term $\beta v^\perp T'$ has order two with the required direction, whereas $\beta vT$ has order $q$ and $Y_R$ has order at least three. Thus the remaining angular value is $L_q=(B_0/B_1)^2 V^{-4a}$ with $L_q^3=B^8V^{-12a}$, exactly as in R57.115. All four branches have $\mathscr G=L_q$. This also verifies that the full product is a nonzero rational function on each component.

It follows by ordinary Weil reciprocity on $X_0$, with all endpoints disjoint from the divisor of $\mathscr G$, that
$$
  \boxed{\quad (x+d)(\operatorname{div}\mathscr G)^3
          =(u^{\rm inv})^{24n}\, B^{-64}\,V^{96a}.\quad}              \tag{5}
$$
The test on the left is pulled back from $E_U$, or equivalently evaluated on the pushforward of the actual divisor. Before cubing it equals $(u^{\rm inv})^{8n}L_q^{-8}$, by the order-two zero and pole on each of four branches. This is a single fixed two-torsion intersection on the genuine split-surface expression (4).

One can bound each effective chord intersection directly. On $X_0$ the maps to $U,R,T'$ have degrees $4,12,16$: use the degree-two $k$, the degrees of $k^3$ and $k^2+k^{-2}+1$, and the double covers on the respective targets. Each projection of $\delta_iY_R$ to an elliptic factor has degree $3\cdot4\cdot12=144$. The sum of the two product degrees of $\widetilde X$ is $2(9\cdot16+4)=296$; composition with $\beta'$ multiplies this sum by $q$. The separate sign involutions on $R,T'$ cancel the cross terms in the total polarization degree, also on a possibly split normalization when counted over all components. As one chord has class three times the product polarization, the degree for a single old translate is $864+888q$, counting inseparable multiplicities. Equivalently compute its pullback on $X_1$ before taking the isogeny norm: in the two legs there the degrees are $4,108,144$ for $T,R,T'$, giving $2(432+3q(4+144))$. Properness can be checked before the norm at $U=O$. The nonzero three-division lifts avoid the old theta translates by the R57.106 avoidance argument; at the origin the initial rational directions avoid their old tangents. The individual chord calculation retains its local multiplicities if effective divisors meet on the normalization.

For a coordinate isogeny on this product there is an elementary Miller calculation with the same normalized chord. At fixed $B_1$ make its ordinate nonzero and write the horizontal chord equation as $\ell(A)=y(A)-m x(A)-b=0$ in the indicated shifted coordinate on $E^+$. Its divisor is $\sum_{j=1}^3[U_j]-3[O]$. For a separable elliptic isogeny $\tau$, $\operatorname{Nm}_\tau\ell$ is again the section of a line through the three points $\tau U_j$, up to a constant (a vertical line with infinity included in a degenerate fibre). This follows from pushing its divisor and from the group law. In any horizontal ratio evaluated at $A,A+T'_0$ the constant cancels separately for each second coordinate. In particular take $\tau=\bar\pi$ on a rational horizontal fibre and its Frobenius-stable triple. Then $\{\tau U_j\}=\{[-q]U_j\}$, since $\pi=-\Phi$ and $\Phi$ permutes the triple. With $f_{q,U_j}$ the usual Miller functions, the pushed line evaluated at $A$ divided by that at $A+T'_0$ is
$$
 \left({\ell(-A)\over\ell(-A-T'_0)}\right)^q
              \prod_{j=1}^3{f_{q,U_j}(-A-T'_0)\over f_{q,U_j}(-A)} .  \tag{6}
$$
Indeed $\ell^q/\prod_j f_{q,U_j}$ has divisor $\sum[qU_j]-3[O]$. Over a nonrational coefficient fibre, Frobenius first carries that triple to its actual conjugate fibre; one combines complete orbits with that indexing. Coincidences are interpreted on a common local parameter in the full rational ratio. A general $\beta'$ need not preserve either coordinate of $J'$. Formula (6) computes the coordinate-isogeny contribution and (5) retains the full moving term for the original sphere.
