# R1187 — A fixed curve of rank at least two read at the simple flex of a rank-zero theta section

Let $b=17,\ K=\mathbf Q(\sqrt{-3})$. Let $H=\sigma^{34}x^2P_3(x^3)$ be the physical rank-zero section of [R308](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) on $y^2=x^3+b$. Thus $H(0)=1$, and its underlying elliptic curve is $y^2=x^3+17^3$. Put $D=9\cdot17^3=44217$. We identify the actual weight-two theta source of $E_D:y^2=x^3+D$, prove that $E_D(\mathbf Q)$ has rank at least two, and determine every sixth angular Taylor coefficient at three. The resulting characteristic-zero simple zero in physical space gives a smooth ordinary two-variable zero; its weight tangent remains to be determined at the ordinary primes.

## Arithmetic rank

Two rational points are $P=(34,289)$ and $Q=(-884/25,289/125)$, as direct substitution verifies. The following argument proves their independence without using a computed rank. Put $r=\sqrt{17}$, $a=(5+r)/2$, $\varepsilon=4+r$, $c=2+r$. The function $y-51r$ has divisor $3(0,51r)-3O$. The corresponding map on $E_D(\mathbf Q)$, for values at finite points, is a homomorphism to $\mathbf Q(r)^\times/\mathbf Q(r)^{\times3}$. One can see the product law without a descent theorem: substitute $y=mx+n$ into the equation of the curve. For three collinear points with $x$-coordinates $x_i$, the product $\prod_i(mx_i+n-51r)$ is a cube, by evaluating their monic cubic $x^3+D-(mx+n)^2$ at $x=(51r-n)/m$. For $m=0$ each value is the same, giving the same assertion. Vertical lines give $f(U)f(-U)=-x(U)^3$. This proves the homomorphism including tangent lines by multiplicity. No rational finite point has $x=0$.

The images of $P,Q$ are $u_1=r-3,\ u_2=r-375$, respectively, after removing $r^3,(r/5)^3$. Direct multiplication yields
$$
 u_1=a^2\bar a\,\varepsilon^{-1},\qquad
         u_2=-(ca)^3\varepsilon^{-2}u_1 .
$$
For the second identity $u_2/c^3=19-5r$, $u_1 a^3=53+13r$. The two ideals $(a),(\bar a)$ are distinct of norm two, since $a+\bar a=5$. At $(a)$, therefore, $v(u_1)=2$. The unit $\varepsilon$ is not a cube: any cube root would be an integral unit $w$ of norm $-1$; its integral trace $h$ would satisfy $h^3+3h=\operatorname{Tr}(w^3)=8$, which is impossible. This proves independence of the two images. There is no rational point of order three, because the two possible $x$ loci $x=0,\ x^3=-4D$ give $y^2=D,-3D$, respectively, neither a rational square. Thus the two points are independent in the Mordell–Weil group. In detail, if they generated a subgroup of rank at most one, their images in the exponent-three quotient would span dimension at most one since that subgroup has no three-torsion.

## The actual simple flex and the ternary unit

Apply the operator of [R1182](R1182-the-original-e153-reference-and-the-full-ternary-unit.md) to $[3]^*H$. This produces the actual source for $E_D$. Indeed R306 gives identical full local ternary characters for $17^3$ and $17$, and the same Hermitian representative $17$ at all places. Multiplication by 9 is a sixth power at 2 and 17, so it preserves the entire $H$-vector there. At 3 it introduces exactly the character, conjugated Rao action and real $f$-vector of R1182. The primitive-9 Fourier selection there commutes with the specified 2/17 actions. The source is nonzero since its ternary, binary and 17-primary arrays are all nonzero and the three indices can be assigned independently by CRT. It has only sixth angular Taylor coefficients, from the global $\mu_6$ action. R1182's exact Yang square, with the positive rank-zero-base finite norm of R306 in place of its $S$-norm, applies to all those coefficients.

At every primitive $T\in E[3]\setminus E[\sqrt{-3}]$, $x_T^3=-4b,\ y_T^2=-3b$, and $\ell_T=\zeta(T)-\eta(T)=-x_T^2/(2y_T)$. The actual polynomial of $H$ has
$$
 P_3(-4b+w)=w(20736b^4-17280b^3w+3888b^2w^2-228bw^3+w^4).
$$
Thus $H$ has a simple zero at all six of these points. Every Weyl term of the true raw source is a constant times $C_T(3z)$, where
$$
 \begin{split}
 X&=x(z+T),\qquad
 V=\left(e^{-\zeta(T)z}\sigma(T+z)/\sigma(T)\right)^{34},\\
 C_T(z)&=e^{34\ell_Tz}V X^2P_3(X^3)/c_T,\qquad
 c_T=6x_T^4y_T P_3'(-4b).
 \end{split}
$$
In particular $C_T(0)=0,\ C_T'(0)=1$. The Weyl phases and physical period in this assertion are the ones checked in R1182; they depend on the common charge and shifts only. For $\epsilon\in\mu_6$ one has $C_{\epsilon T}(\epsilon z)=\epsilon C_T(z)$ by the covariance of $X,V,\ell_T$ and first-derivative normalization. The true sum therefore has all its sixth angular derivatives equal to one common nonzero scalar times $3^m h_m(C_T)$, with any one fixed $T$. The scalar cannot vanish because the other angular derivatives are all zero and the raw Fourier array is nonzero. In particular its value at zero vanishes, and the exact square gives $L(E_D,1)=0$.

At three let $\delta^2=-3,\ u=(X-x_T)/\delta,\ v=y(z+T)/\delta$. Put $L=\zeta(T+z)-\zeta(T)$. The vector field is
$$
 u'=2v,\quad v'=-\delta(x_T+\delta u)^2,\quad
              L'=-(x_T+\delta u),\quad V'=34 L V,
$$
with integral initial point $(0,y_T/\delta,0,1)$. Here $X^3+4b=3\delta U$ for an integral polynomial $U$ of $u$. In the displayed expansion of $P_3$, the four nonconstant terms of its parenthesis have valuations at least four after substituting $w=3\delta U$; the constant has valuation four. As $v_3(c_T)=11/2$, the function $D_T=V X^2P_3(X^3)/c_T$ is an integral polynomial in this vector field. All its Hurwitz coefficients $d_j=D_T^{(j)}(0)$ are integral, and $d_0=0,\ d_1=1$. In addition $d_3\equiv0\bmod\delta$. Over the residue field the cube of the vector field is a derivation. It vanishes at the specified point on each coordinate: $u'=2v,\ v'=0,\ L'=-x_T$, and $D^3V(0)=0$ using $V'=34LV$, $L(0)=0$, $D^2L=0$. This proves the additional assertion on the polynomial.

For every integer $m\ge1$, Leibniz now gives
$$
 \frac{h_m(C_T)}{m(34\ell_T)^{m-1}}
   = 1+\sum_{j=2}^m {m-1\choose j-1}
                 \frac{d_j}{j(34\ell_T)^{j-1}}\ \in\ 1+\delta\mathcal O.
$$
Indeed $v_3(\ell_T)=-1/2$ and $(j-1)/2-v_3(j)>0$ for all $j\ge2$ except $j=3$, where $d_3$ supplies positive valuation. The same binomial sum converges uniformly for $m\in\mathbf Z_3$, with values in $1+\delta\mathcal O$; after projecting away the sixth-root phase this proves a genuine simple weight zero at three. Normalize the physical section $S_D$ by $[z^6]S_D=1$, allowed by the result at $m=6$. Formula $\ell_T^6=-4b/27$ gives
$$
      \frac{h_{6n}(S_D)}{720 n(-108b\,34^6)^{n-1}}\in1+3\mathbf Z_3
                         \qquad(n\ge1).
$$
The ratio is rational because the fixed differential system has rational coefficients and all six possible $T$ are one orbit; the ratio of sixth-angular derivatives $h_{6n}(C_T)/h_6(C_T)$ is unchanged on that orbit. Thus $L(\psi_D^{12n+1},6n+1)>0$ for every $n\ge1$ by the actual square.

## The original ordinary tangent

For each sufficiently large split $p$, take the bounded ordinary measure for $C_T$ with period $\Omega_p$. This exists because $C_T(3z)$ is an algebraic magnetic translate of $[3]^*H$ on the same degree-306 line bundle; both division by its fixed nonzero first derivative and rescaling by the ordinary unit $3$ preserve boundedness, and give integrality away from finitely many primes. Its first raw moment is $\Omega_p$, a unit, and its total mass is zero. The unit-part mass is also zero: R300's ordinary core on $C_T$ is a scalar times the component at a primitive $T'$, since the correspondence intertwines the prime-to-$p$ Weyl translations, commutes with $[3]$, and $H$ is an eigenvector; every one of those values at zero vanishes. On the two-variable disk form
$$
            B_p(s,z)=\int_{\mathbf Z_p^\times}
                     \langle t\rangle^s e^{tz/\Omega_p}\,d\nu_T(t).
$$
The $z$-disk is taken sufficiently small for the exponential. Exactly $B_p(0,0)=0$; moreover $\partial_zB_p(0,0)\equiv1\bmod p$, because the nonunit part of the first moment is divisible by $p$. Consequently the analytic implicit function theorem gives a unique local zero $z=z_p(s)$ and $z_p'(0)=-\partial_s B_p(0,0)/\partial_zB_p(0,0)$. The numerator is the actual principal logarithmic moment of the source of this curve up to a fixed nonzero normalization: at all positive $(p-1)\mid m$, the full ordinary moments are those of the single flex by the Weyl and rotation formula, with the physical factor $3^m$. Taking $m=m_0+(p-1)p^j\to m_0$ in $\mathbf Z_p$, $m\to+\infty$ classically, drops the nonunit terms; also $3^{m}\to\langle3\rangle^{m_0}$. The derivative of this weight multiplier gives no extra term at zero because the common unit mass is zero. Thus this simple geometric zero does not by itself determine the sign or nonvanishing of its weight tangent. Nor does the ternary factor $m$ divide the global raw coefficients: for every sufficiently large split $p$, the ordinary measure gives $\Omega_p^{6p}h_{6p}(S_D)\equiv\Omega_p^6h_6(S_D)\not\equiv0\bmod p$.


## Keeping the original angular component in the tangent comparison

The geometric first derivative in the preceding model must not be
identified with a first derivative of the original sixth-angular source.
This can be checked in the same actual space, without changing any
principal unit moment. Put
$$
 C^{(j)}(z)=\frac16\sum_{\epsilon\in\mu_6}
                   \epsilon^{-j}C_T(\epsilon z),\qquad 0\le j<6 .
$$
For a split $p>3$, $\mu_6$ consists of Teichmüller units.
Pushforward of the ordinary measure by multiplication by $\epsilon$
therefore leaves the principal integrand $\langle t\rangle^s$
unchanged. At every $s$ its value on $C^{(j)}$ is zero if
$j\ne0$, and its value on $C^{(0)}$ is the full principal value
for $C_T$. In contrast, the first spatial derivative of the unit
moments is supported only by $j=1$.

For any fixed nonzero algebraic $\lambda$ the genuine linear
combination $C^{(0)}+\lambda C^{(1)}$ consequently preserves the
whole principal Mellin function and multiplies the nonzero first
spatial derivative by $\lambda$. Its implicit zero curve has
weight slope divided by $\lambda$. This does not change whether
that slope is zero; it shows precisely why the freely adjustable
geometric derivative cannot determine it.

For the actual angular-zero source itself the spatial coordinate
is $u=z^6$. The unit-part coefficient of $u$ differs from its
fixed nonzero sixth derivative divided by $6!$ by a term
divisible by $p^6$, up to fixed denominators. It is a unit at
all sufficiently large split primes after the fixed physical
normalization. Thus the same implicit-function construction can
be made within this original angular component. The original
$E_{17}$ source already has this property because $h_6(S)=720$.
The additional ternary valuation formula above is a proved
arithmetic input; a horizontal nonzero weight derivative is a
separate requirement.

