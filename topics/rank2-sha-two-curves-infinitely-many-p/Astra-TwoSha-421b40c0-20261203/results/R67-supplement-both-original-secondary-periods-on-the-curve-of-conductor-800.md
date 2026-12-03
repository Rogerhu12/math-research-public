# Both original secondary Heegner readings on the elliptic curve of conductor 800

Put $I=\mathbf Q(i)$, $\varpi=1+i$ and $A:y^2=x^3-5x$. The two original pairs are $(b,\ell,d)=(1,137,137),(3,73,219)$. Write $\rho=\bar\psi_1/|\bar\psi_1|$ on finite ideals, with infinity component $z/|z|$, and $\chi_h$ for the quadratic rational character of $h$ (on $I$, pull it back by norm). Let $\theta_R$ be the quotient of the unitary CM ideal character of $y^2=x^3-Rx$ by that of $E_1$, using the *same* CM embedding. The Kummer isomorphism in [R67 §1](R67-original-central-ratios-from-two-adjacent-elliptic-periods.md) gives $\theta_R^2=\chi_R$, $\theta_R^c=\theta_R^{-1}$, $\theta_R|_{\mathbf A_\mathbf Q^\times}=1$, and $\theta_{a^2R}=\chi_a\theta_R$. The latter follows directly by adjoining $\sqrt a\,R^{1/4}$ with the same choice of positive real fourth roots and using the quadratic sign on $\sqrt a$.

There are two different fixed modular parametrizations $F_d$ of this **one** curve $A$, on a fixed common fine level, and two reference parametrizations $G_d$ into $A_d':y^2=x^3-5bd\,x$. Use the cusp normalization modulo torsion and allow rational quasi-maps. The actual point $F_d(O_b)$ is torsion for both $d$. On the original $b$-chart put $J_F=\log(F_d(t)-F_d(O_b))$ and similarly $J_G$. The invariant differential is $dx/(2y)$ on each target. For the original good inert primes $p$ outside a fixed finite set, $M=p+1$, take R27's integral angular average $V_F(x)$ of $J_F$, with $x=Z(t)^M/p$, $x_*$ its first-node value, and $\Phi=pX_b^{-M}$. Then $V_F(0)=V_F(x_*)=0$, and the primitive
$$
 dK_{d,p}=V_F\,d\log\Phi,\qquad K_{d,p}(0)=0
$$
is analytic on a neighborhood of the closed first disk. There are fixed algebraic $c_d\ne0$ such that, with the original R23/R27 normalization, 
$$
 \left(\frac{M c_{\theta,d} I_{*,\theta,d}}{a_{0,b}}\right)^2
       =c_d^2\frac{K_{d,p}(x_*)^2}{V_G(x_*)^2},
 \qquad V_G(x_*)\ne0 .                                                \tag{1}
$$
In particular each specified secondary reading of $A$ on the right detects precisely the corresponding original slope on the left. This comparison is unconditional. The usual-Sha implication from a nonzero original slope is the one already registered for that original row.

## The two adjacent products

Use the following actual representations and toric characters, for $4\mid m$:
$$
\begin{array}{c|c|c}
 &\pi&\xi_m\\ \hline
 F_d&{\rm AI}(\rho\theta_5)&\rho^{2m}\chi_d\theta_5^{-1}\\
 G_d&{\rm AI}(\rho\theta_{5bd})&\rho^{2m}\chi_b\theta_{5bd}^{-1}.
\end{array}
$$
The central restriction of $\rho$ is $\chi_{-4}$; both $\xi_m$ are trivial on rational ideles. Multiplying the two base-change constituents by the indicated character gives, respectively,
$$
   (\rho^{2m+1}\chi_d,\rho^{2m-1}\chi_{5d}),\qquad
   (\rho^{2m+1}\chi_b,\rho^{2m-1}\chi_{5d}) .
$$
Here $5bd=5b^2\ell$, and characters of square arguments cancel. For positive $m$ these give the full primitive products $L_d(m)L_{5d}(m-1)$ and $L_b(m)L_{5d}(m-1)$ in the original notation. At $m=0$ the second induction is the elliptic representation of $E_{5d}$.

The conductors on $I$ of the inducing character and the toric character are, on the first row, $\varpi^3(5)$ and $\varpi^2(5d)$, on the second $\varpi^3(5b\ell)$ and $\varpi^2(5\ell)$. Indeed $\theta_{5bd}=\chi_b\theta_{5\ell}$, $\chi_b$ has unit conductor at $3$ if $b=3$ and is unramified at two over $I$ (replace $3$ by $-3$ over $I$). The quartics $\theta_5,\theta_{5\ell}$ each have dyadic conductor two and tame conductor one at their odd prime divisors by the dyadic Kummer computation of R67(2). The eighth power of $\rho$ has trivial unit character, including the full dyadic character. Induction with $|\mathrm{disc}(I)|=4$ gives conductor $800$ for $A$.

The finite split-algebra conditions in the Rankin epsilon convention are $\epsilon_v=\chi_{-4,v}(-1)$. At $2$ the two induced constituents on either row are one self-dual determinant-one induction of conductor exponent five and its unramified quadratic twist by $\chi_{5,2}$: $\ell\equiv1\bmod8$, $\rho^8$ is locally trivial, induction permits conjugating the negative unitary power, and $\chi_3\circ N=\chi_{-3}\circ N$ is unramified. The first may equivalently be written $\pi_{E_d,2}$ or $\pi_{E_b,2}$. Their root-number product is $(-1)^5=-1$. At an odd inert place the local two inductions are identical: unramified quadratic rational characters pulled to the unramified quadratic field are trivial, and both constituents are twisted by the same ramified quadratic if the place is $3$ and $b=3$. Their root-number product is one. All rational split places have split toric algebra. The two archimedean weights at $m>0$ are $2m+2,2m$; at $m=0$ they are $2,2$. This is precisely the Waldspurger and modular-curve Gross–Zagier range used in R67. The sign of $L_{5d}(m)$ is $-1$ for all supported $m\ge0$, as $5d=685,1095\equiv5,7\bmod8$; the local power/root computation of R67 §1 applies also at the inert ramified place $3$, where its quadratic unit type and rational uniformizer value stay fixed. The adjacent series $L_{5d}(m-1)$ has sign $+1$.

## Fixed tame test lines and their genuine phase

Use the original $I$-torus marking. At nonsplit exceptional places take the full inverse-character line of the finite $\xi_0$ in the rational finite modular-parametrization representation after extending scalars to $I$. The character is fixed on the entire torus for the supported $m$. The sign just verified and compactness modulo center give its existence and uniqueness. At good places take the spherical vector. At $5$ on both rows and at $\ell$ on the $G_d$ row, exactly one constituent $\mu\xi_{m,w}$ is unramified for a chosen component $w$. Use R67's test $W(y)=\mu(y)|y|^{1/2}1_{\mathbf Z_v}(y)$ in the diagonalized Kirillov model. Its zeta integral is the entire local $L$-factor, including the moving unramified Euler factor. Use identical $w$ on both rows at $5$ and the original R23 component at $\ell$.

At $\ell$ on the $F_d$ row **both** constituents have conductor one, while $\pi_{A,\ell}$ is unramified. In the diagonalized spherical model take the finite sum of translates
$$
 w_{\chi}=\sum_{a\bmod\ell}\left(\frac a\ell\right)
                  \pi(n(a/\ell)) w^\circ,\qquad
 n(z)=\begin{pmatrix}1&z\\0&1\end{pmatrix}.
$$
The spherical Whittaker function vanishes for $v_\ell(y)<0$ and has value one on units in the usual normalization. Translation multiplies it by the additive character of conductor zero at $ay/\ell$. Summing gives zero for $v_\ell(y)>0$ and the nonzero quadratic Gauss sum times $(y/\ell)$ on units. The toric zeta at $1/2$ is therefore that fixed Gauss sum times the unit volume for *every* supported $m$, and the full local $L$-factor here is one. This rational finite combination of group translates provides the desired test without assuming a spherical test works for ramified $\xi$. A common fine level contains these choices; the one-dimensional twisted-newvector constraints at the one-ramified-factor places and compact character projections are defined over $I$ by R67 §2. The extra vector $w_\chi$ is obtained by rational group operators there on a spherical line. This gives fixed pure test tensors up to one fixed algebraic scalar, independently on the two rows.

The finite-unit toric characters cancel in the entire ray-class toric sum. The class-number-one reduction, including the archimedean raised angular type, is exactly R67 §2 and leaves the value at the one specified marked square times the fixed volume. Hsieh's bilinear identity (Proposition 2.1) with his local split zeta formula (Lemma 3.4) now gives the relative moving phase. Indeed the two zetas normalized by the full local factor are fixed at each split bad place for the above $W$; its epsilon factor is that of the two twisted constituents. Changing $m_0$ to $m$ multiplies an epsilon factor of conductor exponent $a$ over a conductor-zero additive character by $(u_w/\bar u_w)^{a(m-m_0)}$, $u_w=\bar\psi_1(w)$, with the R23 finite-idele convention. At $5$ there is one conductor-one constituent on each row, at $\ell$ there are respectively two and one. Thus the only noncommon moving factor is $(u/\bar u)^{m-m_0}$, where $u=\bar\psi_b(w)$ differs from $\bar\psi_1(w)$ at most by a real sign. Nonsplit bilinear factors are fixed nonzero by perfect pairing of the two compact character lines under the rational normalizer. The two archimedean factors and the original period-coordinate tangents cancel as in R67 §3. With $j_{F,m}=[X_b^m]J_F$ and $j_{G,m}$ defined the same way, calibration at one large nonzero $m_0$ therefore gives
$$
       (c_d\bar u^m j_{F,m}/j_{G,m})^2
                  =\ell^{m+1/2} L_d(m)/L_b(m).                        \tag{2}
$$
The fixed constant is algebraic by the R23 root and the fixed algebraic differential coefficients at $m_0$. Eventual nonvanishing at positive supported $m$ follows from the same bounded-conductor Greenberg input as R67, with the adjacent factor of sign $+1$ verified above. Equation (2) at any supported positive index with nonzero denominator also allows a zero numerator.

## The genuinely contracted elliptic map and the original endpoint

Initially a rational test vector over $I$ is an external tensor $f=f_1+i f_2$. Rational maps are normalized at cusps modulo torsion, and integer denominators may be cleared throughout. Its same-holomorphic-weight external conjugate $f^\dagger=f_1-i f_2$ has finite type inverse to the original one. Test it against $\rho^{2m}\xi_0^{-1}$. On the first row the positive constituent becomes $\rho^{2m+1}\chi_{5d}$, on the second it also becomes $\rho^{2m+1}\chi_{5d}$. Since its central value vanishes by sign, the Hermitian Waldspurger formula applied to this actual vector, or the local equivariance obstruction where the toric functional is zero, gives zero for the whole period. Finite-unit cancellation then gives $[X_b^m]J^\dagger=0$ for every $4\mid m>0$, by the actual differential/raise coefficient identity of R67 §3.

In fact the original based primitives and their external conjugates are invariant under $X_b\mapsto iX_b$ on this marked germ. For $\beta=1+i$ the rational torus element is a compact unit away from two, and the vector at two is a character vector for the *whole* local torus. Thus right translation by $\beta_f$ multiplies the vector by $\xi_{0,f}(\beta_f)^{-1}=1$ (also for its conjugate), using the trivial archimedean component of $\xi_0$ and the global principal-idele identity. Automorphy identifies this action with pullback on the fixed square component by the inverse rational fractional linear map. The weight-two object is the holomorphic differential $f(\tau)d\tau$, so this identity includes its Jacobian; the based primitive has no leftover scalar or constant. The Cayley coordinate at $i$ transforms by $\beta/\bar\beta=i$ or its inverse with the reciprocal convention. These give the same invariants. Since $X_b$ is a constant multiple of that coordinate formally, all the powers of the two primitives are multiples of four. It follows that $J^\dagger$ vanishes identically on the original chart and $J_F,J_G=O(t^4)$. On each marked component in question the honest contracted maps are $f_1+[i]f_2$, and $f_1-[i]f_2$ is constant there, torsion modulo the prescribed cusp normalization. The notation $F_d,G_d$ refers to the first contraction on its respective elliptic target. Indeed $[i]^*(dx/2y)=i\,dx/(2y)$ with $[i](x,y)=(-x,iy)$. This argument does not identify maps on distinct determinant components.

At $m=0$ the degree-one-normalized finite-order point integral is the marked external $f(O_b)$ times a nonzero volume. Use the general pure-tensor Gross–Zagier formula and the positive principal polarization as in R67 §3. All local test pairings are nonzero, including our quadratic Gauss integral at $\ell$. The derivative on the common $A$ row vanishes, since $L(E_d,1)=0$ and $L(E_{5d},1)=0$. Both rational point components are torsion. For the reference the derivative is a nonzero archimedean scalar times $L(E_b,1)L'(E_{5d},1)$, nonzero by the original reference central values and the rigorous certificate below. Hence some rational component is nontorsion. The inverse contraction is torsion, so the honest original contraction is nontorsion.

At each original inert $p$ the full $T_p$ sum of a rational map has zero differential and is constant torsion by evaluation at cusps. This uses all the markings on the outgoing fiber of its correct opposite source; all evaluated targets lie on the specified target chart. Manin–Drinfeld gives the same answer for the cusp or degree-one Hodge-class normalization. Consequently $V_F(x_*)=-\log F_d(O_b)=0$ and $V_G(x_*)=-\log G_d(O_b)\ne0$. Here the logarithm on algebraic points over a fixed finite extension has torsion kernel. The complete formal residue and integration-by-parts proof in the R67 companion now applies to (2): take $j=p^h$, $B_j=\operatorname{Res}_{0}\Phi^j dx/x$, a unit, and obtain $p^j j_{F,Mj}/B_j=jK_{d,p}(x_*)+O_p(j^2)$, $p^j j_{G,Mj}/B_j=-V_G(x_*)+O_p(j)$. R27's slope limit and cancellation of the same Teichmüller limit of $\bar u^{Mp^h}$ give (1). This construction allows the common source charts too: $(x,y,t)\mapsto(bx,b^{3/2}y,b^3t)$ takes the $b=1$ Gaussian family to the $b$ family after the fixed square root is chosen; $B_b(b^3t)=B_1(t)$, $U_b(b^3t)=U_1(t)$, and $X_b=b^3X_1$. Thus $d\log\Phi$ agrees after transport. The toric markings and characters of the two maps remain as explicitly prescribed.

## Exact certificate for the auxiliary elliptic derivatives

For $D=685,1095$ the congruent-number curve $E_D$ has conductor $32D^2$ and sign $-1$; its Gaussian quadratic twist has dyadic conductor exponent three over $I$ and tame ideal conductor $(D)$. With $x=2\pi/(D\sqrt{32})$ the Mellin argument of R67 gives $L'(E_D,1)=2\sum_{n\ge1}(a_n/n)E_1(nx)$. The coefficient at odd $n$ prime to $D$ is computed by summing the real parts of the primary generators $u+iv$ of norm $n$ and multiplying by the Jacobi symbol $(D/n)$. Primary means $u$ odd, $v$ even, $u+v\equiv1\bmod4$. These conditions choose exactly one of the four generators for each ideal of odd norm, and conjugation pairs the imaginary parts to zero. Coefficients at even $n$ or $(n,D)>1$ vanish. The Gaussian ideal count gives $|a_n|\le\tau(n)\sqrt n\le2n$.

The [integer checker](../checks/check-common-800-adjacent-derivatives.py) proves
$$
     12<L'(E_{685},1)<14,\qquad 6<L'(E_{1095},1)<8 .
$$
Its rational enclosure works as follows. Let $N=20D$, $J=16$, $h=x/J$, $B=10000DJ$. Then $11107/B<h<11108/B$ from $3.14159<\pi<3.14160$ and $1.41421<\sqrt2<1.41422$. The latter follows by squaring the endpoints, and the former follows for example from the alternating series for $16\arctan(1/5)-4\arctan(1/239)$ through powers $11$ with the first omitted term as error. Set $L=J(N+1)$ and $S=2^{60}$. Scaled bounds for $e^{-kh}$ for $0\le k\le L$ follow by starting both at $S$, multiplying the lower one by $1-11108/B$ with downward rounding and the upper by $(1+11107/B)^{-1}$ with upward rounding. Since $e^{-t}/t$ decreases, integrating over $[kh,(k+1)h]$ gives a lower term $e^{-(k+1)h}/(k+1)$ and an upper term $e^{-kh}/k$. The integral beyond $Lh$ is at most $e^{-Lh}/(Lh)$. These bounds and directed rounding enclose each scaled $E_1(nx)$ for $1\le n\le N$ before multiplication by its signed coefficient. Set $b_0=10000D$, $l=11107$. The remaining absolute tail before the outer factor two is bounded by
$$
    \frac{2 e^{-(N+1)x}}{(N+1)x(1-e^{-x})}
    \le \frac{2 e^{-Lh} b_0(b_0+l)}{(N+1)l^2},
$$
using $1/(1-e^{-x})\le(1+x)/x$. Thus both strict intervals are certified by integer arithmetic.

The two original numerator torus characters on $A$ differ by $\chi_{137}\chi_{219}$ on $I$. Their fixed unit projections at the split primes $137$ and $73$ are different; in particular the selected quadratic Gauss vector cannot be replaced by its unweighted spherical value. No relation between the two secondary readings follows solely from their common elliptic target.