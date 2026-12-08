# Miller functions for the two Frobenius graphs and the complete four marked rows modulo three

We use R57.106 and the preceding two-graph calculation, including its notation $E=E_{219}$, $C,J,\psi,L,\lambda,\widehat C,\widetilde C,\delta_\theta,\zeta$. Let $\Phi$ be the $q$-power Frobenius on the original auxiliary ray $q=13\bmod24,\ (73/q)=-1$. The projected exceptional coefficient is $a_q(E_*)$ for the rational curve $E_*:y^2=x(x-1)(x+2)$. We give a rational function for the two remaining graphs together with this coefficient, keeping the actual marked values. We then compute a separate occurrence of the same coefficient in the full original quaternionic sphere and determine what its eigenspace reads on the unshifted and shifted three-division marks.

## The two-variable Miller function

On each of the four elliptic quotients $D={\cal E}_\xi$ of $\widehat C$ use the point $\infty^+$ over infinity as origin, and put $c=\infty^-$. Both are rational in the monic model. Its cover involution is $j_D(V)=c-V$. Write $A=a_q(D)=-a_q(E_*)$, $N=q+1-A$. Define the divisor on $D\times D$
$$
 \Xi=(1-j_{D,2})\bigl(\Gamma_\Phi+\Gamma_\Phi^t-A\Delta\bigr).
$$
Here $j_{D,2}$ acts in the second coordinate. For the generic point $U$ of $D$, take any rational function $h_U(V)$ over $\mathbf F_q(D)$ with divisor on the second elliptic curve
$$
       [\Phi^2U]+q[U]-A[\Phi U]-N[0].
$$
It exists because $\Phi^2+[q]-[A]\Phi=0$; on an elliptic curve a degree-zero divisor is principal precisely when its sum is zero. Take $f_{N,c}$ with divisor $N[c]-N[0]$, since $c$ is rational and $N=\#D(\mathbf F_q)$. These are classical Miller functions, obtainable by the chord-and-vertical rule. Put
$$
 M(U,V)=\frac{h_U(V)}{h_U(c-V) f_{N,c}(V)}.
$$
Multiplying $h_U$ by any rational function of $U$ cancels exactly. The remaining freedom, a constant in $f_{N,c}$, has no effect on the divisor or on its pairing with a degree-zero divisor.

The full bivariate identities are
$$
    \operatorname{div}M(U,V)=(\Phi,1)^*\Xi,\qquad
    \operatorname{div}M(U,\Phi V)=q\Xi .                              \tag{1}
$$
In the pullback by $(\Phi,1)$ the forward graph gives $\Gamma_{\Phi^2}$, its transpose gives $q\Delta$, and the diagonal gives $\Gamma_\Phi$. The multiplicity $q$ is the inseparable degree of Frobenius. On the generic vertical fibre the divisor of $h_U(V)/h_U(c-V)$ differs from the desired signed sum by $N[c]-N[0]$. The displayed $f_{N,c}$ removes it. The only possible unaccounted components are whole fibres over $U$. The divisor of $M$ and the graph expression are both anti-invariant in $V$; indeed $f_{N,c}(V) f_{N,c}(c-V)$ is constant. Every whole fibre over $U$ is invariant, so all these coefficients are zero. Applying $(1,\Phi)^*$ proves the second identity since the simultaneous $q$-power map pulls back every $\mathbf F_q$-rational Cartier divisor to its $q$-multiple.

To apply (1) to the preceding four-character splitting, let $p_\xi:\widehat C\to{\cal E}_\xi$ be the marked quotient. Negation on $\widehat C\subset E^2$ interchanges the sign pair $(e,f)$ with $(-e,-f)$, inducing an isomorphism $N_\xi:{\cal E}_{\xi'}\to{\cal E}_\xi$, where $\xi'$ is the opposite sign pair. This is defined over $\mathbf F_q$, commutes with $\Phi,j_D$, and its inverse is $N_{\xi'}$. Under this isomorphism the projected graph of $-\Phi$ and its transpose are exactly $\Gamma_\Phi,\Gamma_\Phi^t$ on the same elliptic curve. The projected graph of $[-1]$ becomes its diagonal. More explicitly on the $(X,Y)$ coordinates of $\widehat C^2$ with the old centre $Z_R-\Phi Z_R$ placed in the target of addition, use
$$
          U=N_\xi p_{\xi'}(X),\qquad V=p_\xi(Y-\hat h),
                  \qquad h=0,\eta .
$$
Here $H_\theta=\{0,T_-,\eta,\eta+T_-\}$ and $\psi\hat h=h$; the maps in $V$ are independent of the lift since $G=\ker\psi$ lies in $\ker\xi$. Thus the two factors introducing $h$ are actual maps over the residue field. After summing the two old labels in the kernel of $\lambda$, the full divisor due to $R$ has the factor $2\lambda(c(R))$; the four-character graph identity has factor $1/4$. Consequently the product, over $h,\xi$, of $M(U,\Phi V)^{\lambda(c(R))}$ has divisor **$2q$ times** the whole contribution of $R$ pulled back from $\delta_\theta^*\operatorname{div}\mathrm{Nm}_{b_\theta}H$. This compares full cycles. It includes the exceptional coefficient with the sign in (1).

For the actual row put $v=(1,1+i)^t,\ A_\beta(T)=\psi(-i\beta vT)$. Pull the preceding expression to the normalized components over $E$ of
$$
              \psi(X+Y)+\zeta jR=A_\beta(T)
                        \quad (X,Y\in\widehat C).
$$
Their total generic degree is $512$, since the addition cover of $\widetilde C^2$ has degree $32$ and $(\psi,\psi)$ on these two curves has degree $16$. With $\epsilon_+:E\to E^+$ of degree two, the projection formula and (1) therefore give the $2048q$-th power of the original $f_{4,\kappa}(\operatorname{div}\mathcal A)$ by the product of these Miller readings. Weight each sphere row by $\lambda(l_{h(\beta)})$ and the identity row by $-2a$, as in R57.106. Weil reciprocity on each normalized component computes this product by evaluating $M(U,\Phi V)$ at the divisor of $f_{4,\kappa}\circ\epsilon_+$. In the presence of intersections move the latter by one common formal parameter and specialize the complete product by its leading coefficient, or equivalently keep its full tame symbols. The pullback integer $2048q$ is invertible at every odd study prime dividing $q-1$.

The test points genuinely come from a finite fixed set. The isogeny to $E^+$ has $X(\epsilon_+T)=y(T)^2/(x(T)-d)^2$. For a preimage of $\kappa$, $X=-d$ gives $x(T)=(-1\pm\sqrt 2)d$, hence $2T=T_-$ by the duplication formula. Over the other test point $O$ one has $2T=0$. Thus $2iA_\beta(T)=\psi(\beta v\,2T)=0$ in both cases: $\psi(vT_-)=0$, and $\beta$ is the identity on $E^2[2]$. Downstairs all the fibres consequently have the same unordered pair $\{\Phi R,\iota R\}$. It is noncanonical and consists of two distinct points by $\Phi^2R=\iota R\ne R$. All the addition covers here are étale over this pair. Specifying the fixed old Frobenius and $\beta\bmod4$ specifies these labelled points, with their two orderings and all dyadic lifts, in a fixed finite field extension independent of $q$. The Frobenius coordinates in (1) are reductions of the corresponding fixed conjugates.

At a point on a graph, the evaluation still depends on the intersecting row. For example the differential in $V-\Phi U$ is that in $V$; its slope on the addition fibre uses the actual $-i\beta v$ in the independent tangent basis of the two old points. If $\beta v=\pi w$, take the full $q$-fold pullback of the saturated tangent, since $[\pi]=-\Phi$. There is a direct check on which constants survive the complete sphere. For each individual row at $\kappa$, $W_\theta(\beta\kappa)=W_\theta(\pm\kappa)=1$, using $W_\theta=\mathrm{Nm}_{b_\theta}H$ and the genuine finite cosets. At $O$ its regular scalar is the product of the $H$-values on $\ker b_\theta\setminus L$ and the two leading constants at $L\cap\ker b_\theta$, independent of the row. The remaining factor is its direction $R_\lambda(\operatorname{ann}(\beta v))$ with the saturation correction of R57.106. The row-independent scalar cancels in the sum of weights $2a-2a=0$. Thus knowing Kummer orders of the individual fixed non-CM test points alone does not fix the original angular product.


## An exact sphere identity at level three

Write $\mathbf F_9=\mathbf F_3[i]$ and label the four isotropic lines by their slopes
$\mathscr I=\{1+i,1-i,-1+i,-1-i\}$. Write $P_3(t)=1/t=-\bar t$ for their permutation, distinct from the rational point $P$ on $E$. Reduce the original norm-$q$ matrix modulo three. With $A_0,B,C_0,D_0$ its four quaternion entries, its signs and projective action are
$$
 \beta=\begin{pmatrix}A_0+Bi&-C_0-D_0 i\\ C_0-D_0 i&A_0-Bi\end{pmatrix},
 \qquad \lambda(l_{h(\beta)})=(-1)^{(B+C_0)/2},\qquad
       t\longmapsto\frac{\beta_{21}+\beta_{22}t}{\beta_{11}+\beta_{12}t}.
$$
Since $q=1\bmod3$, it has determinant one and preserves the Hermitian form. Define the integral matrix
$$
       M_q(j,k)=\sum_{\beta:\,\beta j=k}\lambda(l_{h(\beta)}).
$$
Then, as a matrix on the four specified lines,
$$
 M_q=\frac{2a+a_q(E_*)}{2} I+
      \frac{2a-a_q(E_*)}{2}P_3 .                                     \tag{2}
$$
This is the same rational trace as in the exceptional projector of the moving theta divisor. In particular it can be prescribed modulo the study power with the compatible Gaussian conditions as above. The equality determines all sixteen signed counts, including the zeros. It does not require Hecke equivariance of a proposed map from the theta curve.

Here is a direct modular-forms certificate. Extend the counts to any $n=13\bmod24$ by summing all quadruples of norm $n$ with $A_0=1\bmod4$ and the other three even, using the same matrix convention. One obtains at each $n$ one half the sum with arbitrary odd $A_0$: negating all four coefficients leaves the sign and projective action unchanged. The conditions $n=5\bmod8$ and $n=1\bmod3$ depend only on the four residues modulo twelve, since for the former $B/2+C_0/2+D_0/2$ must be odd. Define the coefficients to vanish outside this progression. Each of the sixteen generating series is a sum of integral-coset theta components of the even lattice $12\mathbf Z^4,\ Q(x)=\sum x_i^2$, whose level is $576$. Its weight is two and its determinant is a square. Under $\Gamma_0(576)$ the integral cosets are permuted by scalar units modulo twelve, with no phase since $Q(x)$ is integral; the discriminant character is trivial. All our weights are invariant under this simultaneous scalar action. The series thus have trivial character on $\Gamma_0(576)$. This follows directly from the coset transformation law in [Scheithauer, Proposition 4.5](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf).

Use the normalized forms of $E_1:y^2=x^3-x$, of conductor 32, and $E_*:y^2=x(x-1)(x+2)$, of conductor 96. The latter is [Cremona curve 96a1](https://www.lmfdb.org/EllipticCurve/Q/96a1/); the former is the fixed Gaussian weight-two form. For either form $f$, its projection to $n=13\bmod24$ has trivial character on $\Gamma_0(576)$: express it by the finite Fourier average of $f(z+b/24)$. For each $\gamma\in\Gamma_0(576)$ the conjugate $T_{b/24}\gamma T_{-b/24}$ is integral with the same lower-left entry; the bottom-right and top-left entries of $\gamma$ agree modulo 24 because every unit there squares to one. This proves the transformation statement, including the holomorphy at cusps by the finite rational translates.

The index of $\Gamma_0(576)$ is $1152$, so the weight-two valence bound is $192$. Checking the following eight nonzero positions suffices to identify each of the sixteen modular forms. For each row $j$ the indicated first and second numbers give the two occupied entries after taking their half sum and half difference, in columns $j,P_3j$; the other columns are zero.
$$
\begin{array}{c|rrrrrrrr}
 n&13&37&61&85&109&133&157&181\\ \hline
 a_n(E_1)&6&-2&-10&-4&6&0&22&-18\\
 a_n(E_*)&-2&-2&6&-12&14&16&-10&-10
\end{array}
$$
For reproducibility the finite count uses the following loops, with arithmetic on slopes in $\mathbf F_9$.
$$
 \begin{gathered}
 |A_0|,|B|,|C_0|\le\lfloor\sqrt n\rfloor,\quad A_0=1\bmod4,\quad B,C_0=0\bmod2;\\
 m=n-A_0^2-B^2-C_0^2;\quad
  D_0\in\{d_0\in2\mathbf Z:d_0^2=m\};\\
 x=A_0+Bi-(C_0+D_0i)j,\quad y=C_0-D_0i+(A_0-Bi)j;\quad
  M_n(j,y/x)\mathrel{+}=(-1)^{(B+C_0)/2}.
 \end{gathered}
$$
There is no zero $x$ on a null line. The right-hand coefficients at good primes are minus the sums of the quadratic character of the displayed cubics; at $85=5\cdot17$ and $133=7\cdot19$ take their multiplicative products. This proves the full coefficient identity at all $n$ in the progression. For the primitive Gaussian prime on the stated ray $a_q(E_1)=2a$, giving (2).

## An original shifted value detected for almost every study prime

Put $P=(-144,1980),\ Q=(507,10296)$ on $E$, and $Y=\psi(P,Q)$. This is $2D$ plus a fixed dyadic translation for the distinguished $D=j(R_*)$. Choose $U_3\in E[3]\setminus\{0\}$; the Gaussian action identifies $E[3]$ with the one-dimensional $\mathbf F_9$-space generated by $U_3$. Put $Z=\psi(U_3,(1+i)U_3)$ and $S(U,V)=(-iV,-iU)$. This matrix preserves the graph $G$ and induces the actual reciprocal-slope automorphism on $J$. Write
$$
 L_Y(V)=\prod_{\ell\in L} H(Y+V+\ell)^{\lambda(\ell)},\qquad
            P_Y(V)=L_Y(V)L_Y(-V),\qquad
            u_Y=\frac{P_Y(SZ)}{P_Y(Z)} .
$$
The following calculation will specify a lift $U_3$ for which these values exist and $u_Y$ is not a root of unity. These are values of the fixed function $H$ with its original 48 quadratic factors.

Over the Gaussian field the isotropic orbit of $vU_3$ under $\mathrm{SU}_2(\mathbf F_3)$, modulo sign, has just four points, one on each null line. Indeed the stabilizer in the special unitary group of a null line acts on its generator by $b$ with $b/b^3=1$, hence by $\pm1$. This follows by completing the generator to a basis of Hermitian pairing one and computing the determinant. The action on the four null lines is transitive: the order is 24 and the stabilizer has order $2\cdot3=6$, with the factor 3 coming from the trace-zero upper-unipotent entry. The matrix $S$ belongs to that special unitary group and acts by $P_3$. Thus (2) is also an identity for the actual **individual** marks up to the sign identified in $P_Y$; no average over the eight nonzero Gaussian scalars has been made.

Define the genuine translated sphere function
$$
 {\cal H}_Y(X)=
 \frac{\prod_{\beta} H(Y+\beta X+l_{h(\beta)})}{H(Y+X)^{2a}} .
$$
At a good prime $q$ on the ray with all three-division points rational, its exact two-mark evaluation is
$$
   \prod_{\pm,\ \ell\in L}{\cal H}_Y(\pm Z+\ell)^{\lambda(\ell)}
                    =u_Y^{(2a-a_q(E_*))/2}.                          \tag{3}
$$
Indeed the original $\beta$ is the identity on $L$, translation by $l_{h(\beta)}$ introduces precisely $\lambda(l_{h(\beta)})$, and (2) gives the two exponents. The denominator removes $2a$ times the entry at $Z$. The analogous non-CM difference at $Y=0$ is identically one: $r\mapsto1/r$ fixes $W$ and $G_h\circ S=G_h$ by the original reciprocal symmetry; $S$ acts by $Fi$ on $L$, preserving $\lambda$. Reindexing the four factors in $L_0$ then proves $P_0(SZ)=P_0(Z)$. This is why the fixed rank-two marking in (3) matters.

Here is a finite certificate of infinite multiplicative order at the translated mark. Reduce at $q_0=2293$ sending $i$ to $600$, and choose $U_3$ reducing to $(142,1569)$. This point is killed by three as checked by the duplication rule; $[1+i]U_3$ has abscissa $303$. The first component of $S(vU_3)$ has abscissa $1990$, and its slope is $-1+i$. Choose the Gaussian generator $U_3$ once over the fixed three-division field by étale lifting. The following residues are the four direct products for the chosen sign and its opposite. They are ordinary fourth roots obtained by using exponents $\lambda(\ell)\lambda(l_{c(M)})$ on each quadratic resultant; the fourth powers give $L_Y$.
$$
 \begin{array}{c|rrrr}
 \text{abscissa of first component}&142&142&1990&1990\\
 \text{ordinate of first component}&1569&724&2177&116\\
 \text{slope}&1+i&1+i&-1+i&-1+i\\
 \text{resultant product}&1334&590&1652&1508
 \end{array}
$$
For clarity the exact modular recipe follows. Add the first component to $P$, obtaining $A=(x,y)$; add the second to $Q$, then add $\ell\in\{0,T_+,T_0,T_-\}$, obtaining $B=(x',y')$. All are ordinary affine arguments in this calculation. Compute
$$
 z=\frac y{x-d},\quad w=\frac {y'}{x'+d},\quad
 Z'=\frac{x^2-2dx-d^2}{x-d},\quad W'=\frac{(x')^2+2dx'-d^2}{x'+d},
 \quad m=\frac{z^2+w^2}{2},\quad n=\frac{Z'W'-z^2w^2-d^2}{6d}.
$$
For each of the original 48 triples form the resultant, in the variable $t$, of its $F_M(1,t)$ with $(m-n)+2zw\,t+(m+n)t^2$, using the exponents just specified. This is the actual R57.99 formula. If the coefficients of the two quadratics in descending order are $a,b,c$ and $g,h,k$, the resultant used is $(ak-cg)^2-(ah-bg)(bk-ch)$. All denominators and all these resultants are nonzero at this prime. The R3 colour is determined by its quaternion test (1); equivalently with $r=1+2h,\ n_r={\rm N}r$, inspect the doubled integer-coordinate vector $r(-1+3M)\bar r-n_r(2e)$ for each Hurwitz unit $e$, taking the unique $h$ for which the four coordinates are all $0\bmod8$ or all $4\bmod8$.

The numerator pair product in the table is $1018$, the denominator pair product $561$, and their quotient $1040$ in $\mathbf F_{2293}$. Thus $u_Y=1040^4=593\bmod2293$. Its twelfth power is $629\ne1$, while $2292=12\cdot191$ with 191 prime. The order of this reduction is divisible by 191. But $u_Y$ belongs to $\mathbf Q(i,E[3])$, unramified at 191 by good reduction. A root of unity in that field cannot have order divisible by 191. The same finite certificate verifies all the characteristic-zero evaluations, since none reduces to a zero or pole of the recipe.

For every sufficiently large split study prime $p$, we can keep the original generic Gaussian condition and choose a positive-density set of $q$ for which (3) is a nonzero order-$p$ angular reading. First prescribe $\pi=-1\bmod3$, making $E[3]$ rational because $\Phi=-\pi$; the norm is $1\bmod3$, compatible with $q=13\bmod24$. Compatibility here can be checked on the actual primary Gaussian generator. Prescribe $\pi\equiv3+2i\bmod8$, $\pi\equiv-1\bmod3$, and the R57.106 norm residue signs at $73$ and the other odd primes in the R57.97 twelve-row table. At every such odd prime the norm on the Gaussian residue units is onto, in the split and inert cases alike. These are precisely the compatible fixed quadratic conditions already used there; Chinese remaindering also permits the indicated study residue below. Degree-one primes in the resulting Gaussian ray class have $\chi_{219}(q)=-1$ and hence $\Phi_E=-\pi=1\bmod3$. They therefore split in $\mathbf Q(i,E[3])$ itself. This construction settles the intersection with that fixed division field before adjoining the new Kummer coordinate, rather than assuming the two old fields disjoint. At the study places prescribe $\pi=(b,b^{-1})\bmod p$ with $b^2\ne-1,\ b\ne\pm1$, so $2a=b+b^{-1}$ is nonzero modulo $p$. The fixed non-torsion number $u_Y$ is not a $p$-th power in its fixed field for all sufficiently large $p$, by the finitely generated group of units outside a fixed finite set of places. It remains a nonpower after adjoining $\mu_p$ by the coprime degree. Work over the fixed Galois field $\mathbf Q(i,E[3])$; degree-one primes there split completely over $\mathbf Q$. The Gaussian mod-$p$ division and the fixed old normal fields have degree prime to all sufficiently large $p$ over this field. Thus over their compositum with $\mu_p$ the $p$-Kummer coordinate of $u_Y$ may still be prescribed nonzero. More explicitly an allowed Frobenius fixes $u_Y,\mu_p$, and all $p$ translations in its fibre occur. One can then prescribe $a_q(E_*)=0\bmod p$ by the special-linear disjointness argument of the preceding supplement, since the new Kummer coordinate and its finitely many conjugates have solvable normal closure over the fixed field. Chebotarev over the fixed field yields positive density; the degree-greater-than-one prime ideals have density zero. Formula (3) now has nonzero exponent modulo $p$, with the original translation $Y$ retained on both sides.

The nonzero value in (3) belongs to the two regular three-division marks of the translated sphere. The angular value defining $\mathcal B_q$ lies over the zero three-division orbit. The calculation at $Y=0$ and the cancellation of the regular constants in (1) specify the distinction for these actual functions. Passing from (3) to the original angular value at zero, or comparing that value to the normalized Miller function on $E_{219}$ of the original pair $P,Q$, remains open.


## Independent checks and retained limitation

The root and the dedicated global reviewer independently recomputed all sixteen theta entries at the eight positions up to the full weight-two bound 192, using the stated Gaussian mod-three action and separate elliptic point counts. Both recomputed the four resultant products $1334,590,1652,1508$ from the actual 48 marks, including the group additions and all dyadic shifts. The root also read Scheithauer's Proposition 4.5 and the displayed model/conductor of 96a1. The bivariate divisor identities were checked with the inseparable multiplicity $q$, the fixed marked quotient maps and the factors $512,2,2q$. These are proofs and finite certificates for the stated functions; the nonzero translated value (3) is still a regular three-division reading, and its transfer to the original zero-orbit angular product has not been proved.
