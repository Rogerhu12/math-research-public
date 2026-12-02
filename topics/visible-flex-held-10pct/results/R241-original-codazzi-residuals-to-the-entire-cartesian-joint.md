# R241. Full original Codazzi residuals control the Cartesian shoulder and its six seam jets

**Proved.** Let $g=d\ell^2+r(\ell)^2du^2$ on $[0,b]\times(\mathbb R/2\pi\mathbb Z)$, with $r>0$, $r(0)=1$, $r'(0)=0$. Choose the actual unit-speed material equator $\gamma(u)$, with $T_0=\gamma_u$, upward initial meridian $A_0=e_z$, and outward normal $n_0=T_0\times A_0$. For the support equators of this problem, $T_{0,u}=-n_0/\rho$ and $n_{0,u}=T_0/\rho$, where $\rho=h+h''$ is evaluated at the true inverse of equatorial arclength. Let $M,N$ be any real periodic second-form fields with $N$ separated from zero. Put
$$
 \lambda=r'/r,\qquad L=(M^2-rr'')/N,\qquad
 f=M_\ell-L_u+\lambda M,\qquad k=N_\ell-M_u-rr'L-\lambda N .
$$
In particular the zero Gauss constraint here is an identity for the original $r$. All angular derivatives below are at fixed physical $\ell$. Assume the derivatives used in each estimate exist, are bounded and piecewise continuous on a finite radial partition, with continuous matching fields and frames at its interfaces. Smooth periodic fields on the original $C^2$ meridian with its piecewise smooth turning arcs suffice.

There is a single periodic Cartesian development $X$ from $\gamma$. The following bounds use the complete physical functions, including every omitted angular harmonic of the starting traces. With
$$
 e(\ell)=\sup_u\sqrt{M(0,u)^2+(N(0,u)+1/\rho(u))^2}
       +\int_0^\ell \sup_u\sqrt{f(t,u)^2+(k(t,u)/r(t))^2}\,dt,\qquad
 d(\ell)=\int_0^\ell e(t)\,dt ,
$$
its relative spectral Gram defect at $\ell$ is at most $2d(\ell)/r(\ell)+(d(\ell)/r(\ell))^2$. Relative to any exact comparison edge on the same original metric, the actual discrepancies in $M,N,L$ on that edge and these original residuals, with one angular differentiation, quantitatively bound all six Cartesian two-jets after **one** rigid placement. Three angular differentiations suffice for the rectangular material jet needed to estimate the whole R237 Hermite completion.

## Radial development without exponential growth

Write $R=[A,T,n]$, whose columns are the unit radial, azimuthal and outward normal directions. Use the following skew matrices in the same body coordinates on both sides:
$$
 \Omega=\begin{pmatrix}0&0&-L\\0&0&-M/r\\ L&M/r&0\end{pmatrix},
 \qquad
 \Theta=\begin{pmatrix}0&-r'&-M\\r'&0&-N/r\\ M&N/r&0\end{pmatrix}.
$$
Solve $R_\ell=R\Omega$ from the specified true equator and $X_\ell=A$ from $X(0,u)=\gamma(u)$. Skewness preserves orthogonality, and uniqueness with periodic input gives a single periodic $R,X$. For $E=R^\top R_u-\Theta$ one has exactly
$$
 E_\ell=[E,\Omega]+C,\qquad C=\Omega_u-\Theta_\ell+[\Theta,\Omega].
$$
The lower triangular entries $C_{21},C_{31},C_{32}$, using indices $1,2,3$, are respectively $-r''-(LN-M^2)/r=0$, $-f$, and $-k/r$. For a real $3\times3$ skew matrix its spectral norm is the Euclidean norm of its axial vector. Homogeneous commutator transport acts by orthogonal conjugation, so variation of constants gives $\|E(\ell)\|_\infty\le e(\ell)$, using the spectral matrix norm pointwise and the supremum over the physical circle. The initial term is exactly the connection discrepancy computed from $A_0,T_0,n_0$ above, regardless of how a numerical field was projected.

Set $D=X_u-rT$. Differentiating gives $D_\ell=RE e_1$ because $\Theta e_1=r'e_2+M e_3$ and $r\Omega e_2=M e_3$. Here $D(0)=0$. Thus $\|D(\ell)\|_\infty\le d(\ell)$. Relative to the fixed orthonormal material directions $\partial_\ell,r^{-1}\partial_u$, the two columns of $dX$ are $A,T+D/r$. The operator-norm difference from the orthonormal pair $A,T$ is at most $d/r$, proving the asserted Gram bound. If $d/r<1$, the development is an immersion. These estimates do not require $X_u/r=T$ on a finite approximate field.

## One placement and six original Cartesian derivatives

Let $X_c,R_c$ be an exact comparison immersion at $\ell=b$ and let $L_c,M_c,N_c$ be its physical second form there. For the R224 cone these are determined by its own signed raw curve, $L_c=(r')^2h_{rr}$, $M_c=r'h_{ru}$, $N_c=h_{uu}$ on its constant-slope arc. Both sides use the same point labels $u$. Form $\Theta_c$ with the same $r,r'$ and the comparison coefficients. Fix a single azimuth $u_0$, take $Q=R(b,u_0)R_c(b,u_0)^\top$ and add one translation mapping $QX_c(b,u_0)$ to $X(b,u_0)$. Both frames use the same handedness, hence $Q\in SO(3)$. Bars below denote this placement on the entire comparison edge.

Put $\mu=\|\Theta-\Theta_c\|_\infty=\sup\sqrt{(M-M_c)^2+((N-N_c)/r)^2}$ and $q=e(b)+\mu$. With $\mathcal A=\Theta+E$ one has $R_u=R\mathcal A$, $\bar R_{c,u}=\bar R_c\Theta_c$. Differentiating $R\bar R_c^\top$ and integrating along the shorter material arc from $u_0$ gives $\|R-\bar R_c\|_\infty\le F=\pi q$. This uses one fixed $Q$ for every azimuth. Write $R_*=r(b)$ and $d=d(b)$. Then
$$
 \|X-\bar X_c\|_\infty\le\pi(R_*F+d),\quad
 \|X_\ell-\bar X_{c,\ell}\|_\infty\le F,\quad
 \|X_u-\bar X_{c,u}\|_\infty\le R_*F+d.
$$
The first estimate integrates the difference of the azimuthal tangents after matching one actual point. For the three second derivatives one obtains
$$
\begin{aligned}
 \|X_{\ell\ell}-\bar X_{c,\ell\ell}\|_\infty
     &\le \|L-L_c\|_\infty+\|L_c\|_\infty F,\\
 \|X_{\ell u}-\bar X_{c,\ell u}\|_\infty
     &\le q+\|\Theta_c e_1\|_\infty F,\\
 \|X_{uu}-\bar X_{c,uu}\|_\infty
     &\le R_*(q+\|\Theta_c e_2\|_\infty F)+d_1(b).
\end{aligned}
$$
Indeed $X_{\ell\ell}=Ln$, $X_{\ell u}=R\mathcal A e_1$, and $X_{uu}=rR\mathcal A e_2+D_u$. The next paragraph supplies $d_1$ as a full bound for $D_u$. If a problem prescribes a common axial translation without the rotation $Q$, the actual anchor frame and anchor position errors for that placement must be added to the frame and position bounds. The rotation here never alters the material point correspondence.

## Angular derivatives and the actual material Hermite joint

The following recurrence makes every needed derivative explicit. For an angular derivative of order $j$ let $c_j=\|\partial_u^j C\|_\infty$, $\omega_j=\|\partial_u^j\Omega\|_\infty$, as functions of radial arclength. Set
$$
 e_j(\ell)=\|\partial_u^j E(0)\|_\infty+
 \int_0^\ell \left(c_j+\sum_{i=0}^{j-1}{j\choose i}e_i\omega_{j-i}\right)dt .
$$
For $j=0$ this is the preceding $e$. The initial matrix and its derivatives follow from the complete differences $M(0,u)$, $N(0,u)+1/\rho(u)$. The estimate $\|\partial_u^j E\|\le e_j$ follows inductively by differentiating the commutator equation. The commutator of two skew matrices has axial vector equal, up to the common sign convention, to the cross product of their axial vectors; hence its spectral norm is at most the product of their spectral norms. The homogeneous equation for $\partial_u^j E$ again acts by orthogonal conjugation.

Set $a_j=\|\partial_u^j\Theta\|_\infty+e_j$, $t_0=1$ and, pointwise in $\ell$,
$$
 t_{j+1}=\sum_{i=0}^j {j\choose i}t_i a_{j-i},\qquad
 d_j(\ell)=\int_0^\ell\sum_{i=0}^j {j\choose i}t_i e_{j-i}\,dt .
$$
Leibniz applied to $R_u=R\mathcal A$ and $D_\ell=REe_1$ proves $\|\partial_u^j R\|\le t_j$ and $\|\partial_u^jD\|\le d_j$; all $\partial_u^jD(0)$ vanish against the true equator.

At the terminal edge set $b_j=\|\partial_u^j\Theta_c\|_\infty$, $q_j=e_j+\|\partial_u^j(\Theta-\Theta_c)\|_\infty$, $F_0=F$, and
$$
 F_{j+1}=\sum_{i=0}^j {j\choose i}\big(t_iq_{j-i}+F_i b_{j-i}\big).
$$
Leibniz on $R\mathcal A-\bar R_c\Theta_c$ gives $\|\partial_u^j(R-\bar R_c)\|\le F_j$. For $p_{ij}$ bounding $\|\partial_\ell^i\partial_u^j(X-\bar X_c)\|_\infty$, use the preceding position bound and
$$
 p_{0,j}\le R_*F_{j-1}+d_{j-1}\quad(j\ge1),\qquad p_{1,j}\le F_j,\qquad
 p_{2,j}\le\sum_{i=0}^j{j\choose i}
 \left(\|\partial_u^i(L-L_c)\|_\infty t_{j-i}
       +\|\partial_u^i L_c\|_\infty F_{j-i}\right).
$$
Here each displayed right side is an available upper bound on the corresponding spatial error, by $X_u=rT+D$, $X_\ell=A$ and $X_{\ell\ell}=Ln$.

Finally set $\ell=x(s)$ and $u=\phi(s,\psi)=\psi-e(s)\sin(2\psi)/2$ in both fields. The three radial functions to compare in the original material chart are $X$, $x_sX_\ell+\phi_s X_u$, and
$$
 x_s^2X_{\ell\ell}+2x_s\phi_sX_{\ell u}+\phi_s^2X_{uu}
 +x_{ss}X_\ell+\phi_{ss}X_u .
$$
Differentiate these functions zero, one or two times in $\psi$, using $\partial_\psi=\phi_\psi\partial_u$ on spatial fields and the ordinary product rule on chart factors. This uses at most $p_{0,4},p_{1,3},p_{2,2}$ and hence at most $c_3,\omega_3$ and their lower orders. All chart factors come from the actual fixed meridian and angular warp. These nine material bounds can be inserted into the R237 left cardinal-quintic formula to pay the metric and second derivative costs on the whole repaired collar. Bounds only on the six total-order-two jets do not supply those nine bounds.

## Signed cell integrals for a radial discretization

The error bound can retain cancellation in the original radial equations. On one actual interval $[a,b]$ define $P(t,u)=\int_a^t C(\ell,u)\,d\ell$ at fixed physical $u$. Its two possibly nonzero lower entries have the exact endpoint formulas
$
\begin{aligned}
 P_{31}(t)&=M(a)-M(t)+\partial_u\int_a^t L\,d\ell-\int_a^t\lambda M\,d\ell,\\
 P_{32}(t)&=N(a)/r(a)-N(t)/r(t)+\partial_u\int_a^t M/r\,d\ell+\int_a^t r'L\,d\ell .
\end{aligned}
$
The second expression follows by combining $-N_\ell/r+\lambda N/r$ into $-(N/r)_\ell$. These formulas eliminate radial differentiation of the finite fields. They apply without modification in a computational chart varying with $\ell$ when its inverse is used at the fixed integration label $u$.

The field $V=E-P$ satisfies $V_\ell=[V,\Omega]+[P,\Omega]$, with $V(a)=E(a)$. Hence
$
 \|E(t)\|_\infty\le \|E(a)\|_\infty+\|P(t)\|_\infty+
 \int_a^t\|P(s)\|_\infty\|\Omega(s)\|_\infty\,ds .
$
At a cell boundary one propagates the bound with the true signed terminal $\|P(b)\|$, while the intermediate values give the uniform bound needed in the $D$ integral. The same method applies after angular differentiation: for $E^{(j)}$ subtract $\partial_u^jP$ and bound the lower commutators already given in the recurrence. It is sufficient to enclose the actual quadratures and both endpoint fields; a small projected collocation residual on its own does not bound these signed expressions.

## A signed six-component validation of the actual Gram tensor

At fixed physical $u$ put $p=M/r$, $e=(a,b,c)=(E_{32},-E_{31},E_{21})$ and $v=(P,Q,S)=R^\top D$. The exact differential equations are
$$
\begin{aligned}
a'&=Lc-k/r,&b'&=pc+f,&c'&=-La-pb,\\
P'&=LS,&Q'&=pS+c,&S'&=-LP-pQ-b.
\end{aligned}
$$
The initial data are $a(0)=-1/\rho-N(0)$, $b(0)=M(0)$ and $c(0)=P(0)=Q(0)=S(0)=0$. The axial vector of $\Omega$ is $(p,-L,0)$. The commutator becomes the cross product of $e$ with that vector, and differentiating $R^\top D$ gives $-\Omega v+Ee_1$. These identities prove all six signs.

For $w=Q/r+(P^2+Q^2+S^2)/(2r^2)$, the two eigenvalues of the true relative Gram difference are $w\pm\sqrt{w^2+(P/r)^2}$. In fact its entries in the orthonormal material directions are $0,P/r,P/r,2w$. A normal component $S$ enters only quadratically.

Inserting any differentiable pair of approximate triples in the six equations, let $\epsilon_e,\epsilon_v$ bound the Euclidean norms of their residuals against the exact original coefficients. With uniform initial errors $A_0,B_0$, the errors of the two triples are bounded by
$$
 A(t)=A_0+\int_0^t\epsilon_e(s)\,ds,\qquad
 B(t)=B_0+\int_0^t(\epsilon_v(s)+A(s))\,ds .
$$
Each homogeneous diagonal evolution is skew. The coupling $e\mapsto(0,c,-b)$ has operator norm one, proving these two bounds by variation of constants. The enclosure of the approximate $v$, enlarged by $B$, can be substituted in the exact eigenvalue formulas. This gives a direct full-circle posterior validation method for the original Cartesian radial development, with its true equatorial data and angular chart, when the trial residuals have been bounded over their entire cells.

This lemma applies to continuous original data or to residuals bounded over full cells and the entire angular circle. The finite projected solver residual, a list of samples of $f,k$, and a right-hand finite port each leave terms in the estimates to be bounded. A closed embedded family with its geometry and a full refinement sequence requires those additional inputs.
