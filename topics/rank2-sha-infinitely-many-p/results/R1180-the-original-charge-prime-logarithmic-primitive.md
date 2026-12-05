# R1180 — A principal logarithmic primitive at the charge prime of the original sextic source

Let $p=17$, $Q=289$, $B(m)=(m-s_{289}(m))/288$ and $S_1$ denote the unit-model section giving the original $S_{17}$ by $S_{17}(z)=17^{-1}S_1(17^{1/6}z)$. There is a fixed constant $c$ such that
$$
 v_{17}([z^m]S_1)\ \ge\ -B(m)+v_{17}(m)-c
      \qquad(m>0,\ 18\mid m).                               \tag{1}
$$
Thus $v_{17}(h_m(S_{17}))\ge v_{17}(m!)+m/6-1-B(m)+v_{17}(m)-c$ on these same actual weights. In contrast with choosing one sample in a first digit layer, the factor $m$ in (1) comes from a primitive of the whole principal projection.

## The actual disk and its theta covering

Work over a sufficiently large finite extension of $\mathbf Q_{17}$, with $v(17)=1$. Let $t=x_E^{-1/2}$ on $E_1:y_E^2=x_E^3+1$, $L(t)=z$, and $\tau^{288}=17$. The reciprocal coordinate is regular in the actual formal group and $u=t/\tau$, $Z=z/\tau$. The scaled logarithm is strictly overconvergent in $u$, has reduction $u+\ell_0u^{289}$ with $\ell_0\ne0$, and has derivative a unit on the closed disk. In fact the coefficients for degrees $1<j<289$ are integral by the height-two logarithm bound, while the degree-$289$ term has valuation $-1$ before scaling by the height-two equation $L([17]t)=17L(t)$. For larger $j$ use $v([t^j]L)\ge-v(j)$ from the integral invariant differential and $(j-1)/288>v(j)$, with strict tail growth. All $289$ geometric points of $E[17]$ lie on the scaled disk and are its distinct zeros of $Z$. Indeed its lower terms and reduction give $289$ simple logarithm zeros, while the height-two multiplication law has all $288$ nonidentity torsion parameters of valuation $1/288$ by its Newton polygon (the intermediate coefficients below degree $289$ are divisible by $17$). Translation by any such point preserves the closed scaled disk and on it fixes $Z$, by the integral formal group law and convergence of the logarithm.

Use $x$ for a new disk parameter, distinct from $x_E$. For a unit $\ell$ lifting $\ell_0$, Hensel inversion near $u=x$ gives $u=u(x)$ with $Z=x+\ell x^{289}$ and $u(x)\equiv x$ modulo the maximal ideal. It is strictly overconvergent, by doing Newton iteration at a slightly larger radius using the strict error and unit derivative at radius one. The same argument gives its inverse on the disk, or solves $x+\ell x^{289}=L(\tau u)/\tau$ near $x=u$. [R1160, Part I (2)–(4)](../results/R1160-the-exact-charge-prime-radius-and-alternate-factorial-lattice.md) gives
$$
  (\sigma(L(\tau u))/(\tau u))^{34}
       =\exp(d u^{18})B_0(u),\qquad v(d)=1/16
$$
with $B_0$ and its inverse strictly overconvergent. To see the strict assertion, all logarithm terms except degree $18$ satisfy the bound at slope $1/320$, strictly smaller than the scale $1/288$. The difference $d(u(x)^{18}-x^{18})$ has valuation greater than $1/16$ at some radius greater than one. Also $d x^{18}-(1/17)\log(1+17d x^{18})$ has the same strict property by the cancellation of its linear term in $x^{18}$. Their exponentials and inverses are strictly overconvergent. Thus for $C=17d$ the actual section is a strictly overconvergent factor in $x$ times $Y$ on the covering
$$
 Z=x+\ell x^{289},\qquad Y^{17}=1+Cx^{18},
 \qquad v(C)=17/16, \qquad Y(0)=1.                          \tag{2}
$$
Put $g=\sigma(L(t))^{34}$ on this cover. The same calculation makes $g/t^{34}$ a strict unit times $Y$, so $g^{17}$ is a single-valued strictly analytic function of $t$ on the scaled disk. Its only zero there is the origin, of order $34\cdot17$. The center acts on $g$ by the tautological character $Y\mapsto\lambda Y$, $\lambda\in\mu_{17}$.

The finite covering in (2) is étale on the closed scaled disks. With $\pi^{16}=-17$, the equation of $v=(Y-1)/\pi$ has reduction of Artin–Schreier shape $v^{17}-v=c_0x^{18}$ with $c_0\ne0$, with unit derivative. Its irreducibility follows from the pole of order $18$ at infinity, prime to $17$ (an Artin–Schreier coboundary with a pole has pole order divisible by $17$). This also verifies connectedness of the central covering. The chosen point $\widetilde O=(x=0,Y=1)$ lies over the identity.

## Translation normalization and the full finite torus

For $P\in E[17]$ there is a rational function $h_P$ with divisor $34(-P)-34(O)$. For any such function
$$
  D^2\log h_P=34(x_E(R)-x_E(R+P)),\qquad D=d/dz .             \tag{3}
$$
Indeed the complex quotient $\sigma(z+z_P)^{34}/\sigma(z)^{34}$ differs from $h_P$ by an exponential of a linear function: the difference of their logarithmic derivatives is an entire doubly periodic function, hence constant. Differentiating gives (3), an identity of algebraic functions which holds in the characteristic-zero local field as well.

The primitive $\zeta(L(t))$ is single-valued meromorphic on a slightly larger scaled disk by its convergent expression $t^{-1}-\sum_{j\ge1} b_j t^{6j-1}/(6j-1)$ with $b_j=(-1)^j4^{-j}\binom{2j}{j}$. Consequently $34(\zeta(L(R+P))-\zeta(L(R)))-D\log h_P$ is constant on the disk by (3). Here $\zeta(L(R))$ denotes that actual continued function in the formal parameter of $R$. Summing over a $P$-orbit telescopes the two zeta sums, and $\prod_{j=0}^{16}h_P(R+jP)$ is a constant by its divisor. The constant difference is therefore zero. It follows that $g^{17}(R+P)/(h_P(R)^{17}g^{17}(R))$ is constant. After scaling $h_P$, translation lifts on the cover by the rule $g\mapsto h_P g$. This is an automorphism: the strict unit times $Y$ description of $g/t^{34}$ extends the lift also at its apparent zeros or poles, and the inverse is obtained by translating by $-P$. These lifts act on $g f(R)$, for rational $f$ representing a global section, by exactly the theta-group translation of $\mathcal O(34O)$, with scalar ambiguity $\mu_{17}$. Their commutator is the usual theta-group pairing, nondegenerate on $E[17]$ since $17$ divides $34$ precisely once.

The symmetry of the actual line bundle is the involution $[-1]$, represented by $(x,Y)\mapsto(-x,Y)$ since $L$ and its coordinate changes are odd and $g$ is even. In the lifts above there is a unique $T_P$ satisfying $[-1]T_P[-1]=T_P^{-1}$. Indeed the two sides of this proposed equality differ initially by a central scalar in $\mu_{17}$, which is removed uniquely by scaling the lift since two is invertible modulo $17$. This relation also gives $T_P^{17}=1$ because it is a central scalar equal to its inverse. Thus these are the canonical symmetric order-$17$ lifts in the actual global theta representation. One may equivalently characterize the global lifts by those same two conditions in the full theta group.

Write $R_\xi(x,Y)=(\xi x,Y)$ for $\xi\in\mu_{18}$. It fixes $\widetilde O$, commutes with the center and with $[-1]$, and sends $Z$ to $\xi Z$. On the underlying torsion group it acts by multiplication by $\xi$ in $\mathbf F_{289}^\times$. Indeed the local CM endomorphisms of the integral formal group extend the action of $\mathcal O_K$ to $\mathcal O_{K,17}$ by continuity. Their logarithm in characteristic zero is scalar multiplication. Thus on the disk the change induced on the base $t$ by $R_\xi$ agrees, first as a germ at zero and hence throughout, with the formal endomorphism $[\xi]$. The uniqueness just proved gives
$$
 R_\xi T_P R_\xi^{-1}=T_{\xi P}.                             \tag{4}
$$
This argument fixes the theta-translation character on every sheet, without assigning a freely chosen phase to the nonidentity points.

In the actual global theta representation restricted to $E[17]$, the connected center acts with its fixed primitive character and the finite Schrödinger module has dimension $17$, with the degree-two factor as multiplicity space. The physical source $S_1$ is a scalar multiple of $v_2\otimes f_1$ in this factorization. This pure tensor is explicit in [R292, Sections 3–4](../results/R292-jzero-actual-minimal-theta-degree-and-cubic-source-module.md): the degree-$68$ source descends along a two-primary translation which leaves the $17$-coordinate unchanged, and Section 4 uses precisely the descended $2$- and $17$-dimensional factors. The $\mu_{18}$ nonsplit torus acting on the $17$-part has $f_1$ in its character line of multiplicity one. This is the actual finite Schwartz vector of [R306, (8)–(12), (15)–(17), and Section 6](../results/R306-jzero-three-sextic-original-local-data-and-full-weight-squares.md) identified with the physical section in [R307, Section 1](../results/R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). R306 identifies the symplectic automorphisms in that finite model with the CM pull/trace theta operators. Changing the simultaneous scalar convention for the Weil action twists the character label and leaves the eigenline and its multiplicity unchanged. The homothety to the unit model transports both translations and the line. In canonical symmetric lifts the finite Weil action implements $T_P\mapsto T_{\xi P}$ without an inner linear character, by its symplectic definition in the standard odd-order Heisenberg group.

Consequently
$$
 \sum_{\xi\in\mu_{18}} T_{\xi P}S_1 \ \in\ \overline{\mathbf Q}_{17} S_1 .
                                                               \tag{5}
$$
Indeed, if the torus eigencharacter of $f_1$ is $\chi$, the average on the left is $18$ times the $\chi$-projection of $T_P S_1$. The degree-two vector is unchanged and the specified $17$-component has dimension one. Formula (5) only uses the multiplicity statement on the original finite-dimensional global section space.

Let $A$ denote the full projection $18^{-1}\sum_{\xi}S_1(\tau \xi Z)$ as a function on (2), with each term continued by $R_\xi$. At a point $T_P\widetilde O$ above $Z=0$, (4) turns its value into evaluation at $\widetilde O$ of the average (5), using a consistent pullback convention (reversing all $P$ gives the same assertion). It vanishes since $S_1(0)=0$. All other sheets differ by a central scalar; $A$ has the same central character. Hence $A$ vanishes on the full fiber $Z=0$. This uses the global section only for those residual values.

## The primitive and the coefficient lattice

The $\mu_{18}$-invariant projection is $A=Y D(x^{18})$ with $D$ strictly overconvergent. Set
$$
 T=x^{18}=\frac{(1+\pi v)^{17}-1}{C},\qquad
 W=Z^{18}=T(1+\ell T^{16})^{18}.
$$
The polynomial $T(v)$ has integral coefficients, unit leading coefficient and unit linear coefficient; $W(v)$ has unit linear coefficient as well. These identities give a single affine-line coordinate $v$ on the angular quotient, with $v=0$ on the chosen branch and integral inverse $v(W)$. The strict function $A(v)=(1+\pi v)D(T(v))$ vanishes at all the zeros of $W(v)$, which all lie in the closed disk. Their lifts to (2) are obtained by choosing $x$ with $x^{18}=T(v)$. Thus $A(v)W'(v)/W(v)$ is strictly overconvergent, because a logarithmic derivative has at most simple poles. Its termwise primitive $B_0(v)$ remains strictly overconvergent, as division by positive integers costs only logarithmically in the degree.

The central action is $v\mapsto\lambda v+(\lambda-1)/\pi$, $\lambda\in\mu_{17}$, an integral affine change. Project $B_0$ to the same character as $Y$ by the usual finite average. This gives $dB=A\,dW/W$ with $B=Y b(T)$ and $b$ strictly overconvergent. To justify the latter form, the monic polynomial expressing $v^{17}$ in terms of $T$ and the lower powers of $v$ has integral coefficients. Therefore every $v^k$ is a combination of $1,v,\ldots,v^{16}$ over integral polynomials in $T$ of degrees at most $k$. Applying this to the strictly overconvergent coefficients of $B$ preserves strict overconvergence in $T$. Conversion to the finite basis $1,Y,\ldots,Y^{16}$ costs only a fixed constant. The character projection retains precisely the stated component.

For the final bound use the weighted monomials $\tau^{s_Q(j)} Z^j$. Their integral span is a ring by digit subadditivity. Strict overconvergence puts $b(x^{18})$ in that ring after multiplication by one fixed scalar. The coefficient of $x^{18j}$ in $Y$ has valuation $s_{17}(j)/16$, at least $s_Q(18j)/288$ since $s_Q(18j)\le18s_{17}(j)$. The change $Z=x+\ell x^Q$ and its inverse preserve the ring. Indeed for $0\le k\le n$, $s_Q(n-k+Qk)\le s_Q(n-k)+s_Q(k)$; the excess of the right side over $s_Q(n)$ is $(Q-1)$ times the number of base-$Q$ carries, at most $(Q-1)v_{17}\binom nk$ by ordinary base-$17$ carries. The substitution is triangular with diagonal one in each finite truncation. This proves the inverse statement too. Thus $v([Z^m]B)\ge s_Q(m)/288-c$ with $c$ fixed. Finally $dW/W=18\,dZ/Z$ and the actual projection agrees with $S_1(\tau Z)$ in every coefficient with $18\mid m$. Dividing by $\tau^m$ proves (1).

The additional $v_{17}(m)$ is a lower bound on the original coefficient. It does not bound the extra possible valuation of $[z^m]H_3$ on an entire congruence class.
