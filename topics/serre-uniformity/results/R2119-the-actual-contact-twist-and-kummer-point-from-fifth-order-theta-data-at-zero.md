# Both the actual twisting character and the Kummer image from theta derivatives at zero

**Theorem (proved).** On the [actual rational graph threefolds](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), the fifth-order Taylor expansion of the single rational odd theta divisor at the origin determines the quadratic character $\chi=\tau_C\rho$ of the [matched contact theorem](R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs.md), whenever its line is ordinary. In coordinates defined in §§1 and 5 its square class is
$$
                 \boxed{\quad -\frac{C_{41}}{3A^2 B}\quad}.
$$
In particular it can be computed on the original principally polarized variety before knowing its scalar Torelli twist or a plane equation. We also recover the projective Kummer point from theta derivatives by one linear system. Here the Kummer point means the image in the quotient by sign under second-order theta functions.

Let $C$ be a smooth complex plane quartic with Jacobian period matrix $\Omega$ in a symplectic basis. Write $\delta=[a,b]$ for an odd characteristic, with $a,b\in\{0,1\}^3$, and use
$$
 \vartheta(h)=\sum_{n\in\mathbf Z^3}
   \exp\left(\pi i(n+a/2)^t\Omega(n+a/2)
                      +2\pi i(n+a/2)^t(h+b/2)\right).
$$
Let $U+V$ be the effective divisor of the corresponding theta characteristic. Its double is the intersection with the bitangent. Put $D=[U-V]$. We give the Kummer coordinates
$$
          \kappa(D)=[\Theta_\sigma(D)]_{\sigma\in\mathbf F_2^3},
         \qquad \Theta_\sigma(h)=\theta[\sigma,0](2h,2\Omega),
$$
using only derivatives at zero of $\vartheta$ through order five and of the eight second-order theta functions through order four.

## 1. The formula

Let $L=d\vartheta(0)$, $H=\ker L$, and choose $e$ with $L(e)=1$. The theta divisor at zero is the graph
$$
                 \vartheta(h+F(h)e)=0\qquad(h\in H),
                  \qquad F=F_3+F_5+O(\|h\|^7).
$$
For homogeneous Taylor terms $T_j$ of $\vartheta$ on the ambient vector space, the required terms are
$$
            F_3=-T_3|_H,\qquad
            F_5=-T_5|_H-(\partial_e T_3)|_H\, F_3 .                 \tag{1}
$$
Oddness gives the absence of even terms. All Taylor coefficients below are ordinary coefficients, with factorials already divided out.

Form the binary quadratic $\det\operatorname{Hess}(F_3)$ on $H$. Its two projective zeros are distinct exactly for an ordinary bitangent. If it fails to have two distinct zeros, $U=V$ and $\kappa(D)=\kappa(0)$. Otherwise take representatives $u,v$ of the two zero directions and use ambient coordinates $h=xu+yv+we$. Write
$$
        F_3(xu+yv)=A x^3+B y^3,\qquad
        C_{41}=[x^4y]F_5(xu+yv),\qquad
        R=\frac{27 A^2 B}{4 C_{41}} .                             \tag{2}
$$
All three $A,B,C_{41}$ are nonzero.

Let $J$ be the $8\times8$ matrix whose column $\sigma$ consists of the coefficients of
$$
              1,\ x^2,\ xy,\ xw,\ y^2,\ yw,\ w^2,\ x^2y^2
$$
in $\Theta_\sigma(xu+yv+we)$. The matrix is invertible. Solve
$$
                  J c=(0,0,0,0,0,0,1,R)^t.                       \tag{3}
$$
Then the required answer, with indices added modulo two, is
$$
         \boxed{\qquad
         \kappa(D)=\left[(-1)^{\sigma^t b} c_\sigma
                           \right]_{\text{slot }\sigma+a}.
                     \qquad}                                     \tag{4}
$$
In particular the construction does not require inversion of an Abel map or knowledge of the contact coordinates in a plane model.

## 2. Finding the contact directions and the fifth-order coefficient

We use the classical Riemann description of the theta divisor as the Abel image of $C^{(2)}$ after translation by the characteristic. See for example [McMullen, *Complex Analysis on Riemann Surfaces*, §15](https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/213b/course/course.pdf) and [Agostini, Çelik, Struwe and Sturmfels, *Theta Surfaces*, Theorem 2](https://link.springer.com/article/10.1007/s10013-020-00443-x). Here the Abel map of $C^{(2)}$ is injective because a plane quartic has no pencil of degree two. Its derivative has rank two at a distinct pair since the canonical map is an embedding. At a doubled point the first and second coefficients of a local Abel expansion span its differential image, by the elementary symmetric coordinates of the two local parameters. They are independent by the same embedding property. Thus the translated theta divisor is smooth. Its tangent plane projectivizes to the secant of a distinct pair or the tangent of a doubled point. Equivalently one may apply Riemann's singularity theorem, since every effective degree-two divisor has exactly one section up to scalars.

Suppose first that $U,V$ are distinct. Let $u,v$ be the tangent directions of their Abel branches in the vector space of the universal covering. Their projective points are the canonical images of $U,V$ and they span $H$. The differential $L$ on the Jacobian pulls back to the canonical differential cutting out $2U+2V$. Thus the normal coordinate $w$ of either Abel branch has a zero of exact order three at its base point. Using $x$ and $y$ respectively as branch parameters, write the two branches relative to their base points as
$$
 \begin{aligned}
      c_U(t)&=(t,\, b(t),\, F(t,b(t))),& b(t)&=b_2t^2+O(t^3),\\
      c_V(s)&=(a(s),\,s,\, F(a(s),s)),& a(s)&=a_2s^2+O(s^3).
 \end{aligned}
$$
For simplicity $F(x,y)$ here means $F(xu+yv)$. The coefficients $b_2,a_2$ are nonzero. Indeed the canonical map is represented on a branch by the derivative of its Abel map, and a vanishing coefficient would give zero projective derivative there, since the normal component starts at order three.

The branch sum lies on the theta divisor. Consequently
$$
 F(t+a(s),s+b(t))=F(t,b(t))+F(a(s),s).                            \tag{5}
$$
In degree three this forces $F_3=A x^3+B y^3$, with $AB\ne0$ by the orders just computed. Its binary Hessian determinant is $36ABxy$, recovering the claimed directions. In degree five take the coefficient of $t^4s$. Only the term $3B s b(t)^2$ of the cubic and the $x^4y$ term of $F_5$ can contribute. Hence
$$
                             C_{41}=-3B b_2^2\ne0.                \tag{6}
$$

If the line is a hyperflex, take $u$ the Abel tangent at the single contact and $v$ completing it to a basis of $H$. The normal coordinate on the branch now has order five because the differential vanishes to order four. As before its first two coordinates are $t,b_2t^2+O(t^3)$ with $b_2\ne0$. The graph equation in degrees three and four forces the coefficients of $x^3$ and $x^2y$ in $F_3$ to vanish. Thus $F_3$ is divisible by $y^2$ and its Hessian determinant cannot have two distinct zeros. This proves the criterion.

## 3. The fourth-order jet of the translated product

Return to the ordinary case. Choose a lift of $D$ to the universal cover. The translated theta divisor at $D$ corresponds to the pair $2U$, since $U+V+D=2U$ as divisor classes. Its tangent plane is $H$ because the canonical tangent at $U$ is the original bitangent. Hence $d\vartheta(D)=\mu L$ for some $\mu\ne0$. Oddness gives $d\vartheta(-D)=\mu L$ as well. Write
$$
           \mu^{-1}\vartheta(D+h)=w+Q(h)+T(h)+O(\|h\|^4)
$$
with homogeneous quadratic and cubic terms. Substitute $h=c_U(t_1)+c_U(t_2)$, for which the expression vanishes identically. Its degree-two term gives $[x^2]Q=0$. Put $S=t_1+t_2$, $P=t_1t_2$, $K=[xy]Q$. The degree-three terms give
$$
          0=A(S^3-3PS)+K b_2 S(S^2-2P)+([x^3]T) S^3 .
$$
Comparing $PS$ yields $K=-3A/(2b_2)$.

Now
$$
            G(h)=\mu^{-2}\vartheta(h+D)\vartheta(h-D)
$$
has constant zero and full quadratic term $w^2$. Its restriction to $w=0$ has fourth term $-Q(x,y,0)^2$ by oddness. Thus
$$
                       [x^2y^2]G=-K^2
                           =-\frac{9A^2}{4b_2^2}
                           =\frac{27A^2 B}{4C_{41}} .            \tag{7}
$$
This establishes every entry of the right side of (3) from derivatives at zero.

## 4. The eight independent rows and the Kummer coordinates

For every parameter $z$ the defining series give
$$
       \vartheta(h+z)\vartheta(h-z)
          =\sum_{\sigma\in\mathbf F_2^3}
               (-1)^{\sigma^tb}\Theta_\sigma(h)\Theta_{\sigma+a}(z).
                                                                    \tag{8}
$$
Indeed in the double sum put $l=n+m+a$ and $k=n-m$. Then $k\equiv l+a\bmod2$, the quadratic form separates into the two halves and the phase from $b$ is $(-1)^{l^t b}$. The eight functions of $h$ on the right are independent by their disjoint Fourier supports.

In their span, the constant and the six quadratic coefficients have joint rank seven. As $z$ ranges over the theta divisor the product in (8) has constant zero and quadratic part $(d\vartheta(z)h)^2$. These squares span all six quadratics because the projectivized gradients contain the open set of transverse lines in the canonical plane. Indeed for any such line choose two of the four intersection points and apply the tangent description in §2. A product with $z$ off the divisor supplies a nonzero constant. Finally $G(h)-\vartheta(h)^2$ has all seven coefficients zero but has nonzero $[x^2y^2]$ by (7), since $\vartheta(h)$ restricted to $H$ starts in degree three. This proves invertibility of (3). Applying (8) to $G$ shows that the solution is $c_\sigma=\mu^{-2}(-1)^{\sigma^t b}\Theta_{\sigma+a}(D)$, proving (4).

Everything is projective at the last step. In particular the sign of $D$, the ordering and scaling of the two axes, and the choice of the normal lift $e$ do not affect the result in the original Kummer coordinates.

## 5. The rational square classes on the original polarized variety

Return to the actual threefold over $\mathbf Q$, denoted by $\mathscr A$ to distinguish it from the coefficient $A$. Its [unique rational odd characteristic](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) gives a symmetric theta divisor through zero over $\mathbf Q$. Indeed over the algebraic closure it is the translate of $W_2$ by the negative of the rational contact pair, and the scalar Torelli descent sign preserves this symmetric divisor. Use additive coordinates on $\operatorname{Lie}\mathscr A$ via the formal group logarithm over $\mathbf Q$. This is the analytic additive coordinate after embedding into $\mathbf C$. Through any fixed order it can also be obtained by formally integrating the invariant differentials in characteristic zero. The graph of the theta divisor over its tangent plane $H$, using any rational complementary vector $e$, therefore has rational coefficients in rational coordinates. In §1 a local defining function may be multiplied by a scalar to normalize $L(e)=1$. The graph does not depend on this scalar.

Suppose the [rational bitangent](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) is ordinary. The two Hessian directions of §2 are interchanged precisely by the contact character $\rho$, since the scalar Torelli sign has no projective effect. Choose nonzero vectors $u,v$ on them over $\mathbf Q$ when split, and otherwise conjugate vectors in their quadratic field, so that every Galois element fixes the ordered vectors or just interchanges them. For instance normalize by a single rational linear functional nonzero on both. Equivalently the square class of $\rho$ is the discriminant of the binary quadratic $\det\operatorname{Hess}(F_3)$ in any rational basis of $H$. It is also $-3$ times the discriminant of the binary cubic $F_3$ modulo squares. To see the latter assertion, changing from a rational basis to $u,v$ multiplies the discriminant by the sixth power of the basis determinant, while the discriminant in these axes is $-27A^2B^2$. The determinant transforms by $\rho$ and $AB$ is fixed.

The degree-four part of (5), at $t^2s^2$, gives
$$
                      A a_2+B b_2=0.
$$
In particular the nonzero algebraic number
$$
                     \lambda=\frac{b_2}{A}=-\frac{a_2}{B}
$$
has the square prescribed by (6),
$$
                  \lambda^2=-\frac{C_{41}}{3A^2B}=-\frac9{4R}.
$$
These branch coefficients are algebraic since they come from formal Abel expansions over the algebraic closure with the algebraic linear coordinates just chosen.

To check the descent, choose the geometric isomorphism from the Jacobian to $\mathscr A$ with descent sign $\tau_C$. Under a Galois element fixing the two contacts, the transported $U$-branch transforms by this common scalar sign. With first coordinate as parameter, its quadratic coefficient $b_2$ thus transforms by $\tau_C$ and $A$ is fixed. Under an element interchanging the contacts, the transported $U$-branch becomes the $V$-branch up to that same scalar sign, and the axes are interchanged. Thus $b_2$ goes to $\tau_C(\sigma)a_2$ and $A$ goes to $B$. In both cases
$$
                      \sigma\lambda=(\tau_C\rho)(\sigma)\lambda .
$$
It follows that the indicated quotient of coefficients is rational and represents exactly $\chi=\tau_C\rho$. This also proves independence of its square class from all rational choices and the ordering used above. Multiplying by the square class of the actual Cartan field gives the vertical twisting character. In particular every odd prime of ramification of the horizontal character is detected by an odd valuation of this specified rational quotient. Controlling those valuations simultaneously for different polarizations requires further arithmetic information.
