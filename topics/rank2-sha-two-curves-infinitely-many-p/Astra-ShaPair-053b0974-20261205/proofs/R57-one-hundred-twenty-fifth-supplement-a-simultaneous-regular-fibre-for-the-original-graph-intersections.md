# A simultaneous regular fibre for the graph intersections on the original elliptic curve

Use the elliptic curve $E=E_{219}$, the marked points $P,Q$ and the fixed degree-sixteen cover $g:Z\to E_X$ of R57.121. Write $k=\mathbf F_q$, $k_2=\mathbf F_{q^2}$, $d=219$, $r_*=13/5$, $\pi=a+bi$ and $\Phi=-\pi$. We use the ray of R57.106 and the further condition $\pi=-1\bmod3$ as in R57.112. On a positive-density subset of this ray both functions $T$ in R57.122 have
$$
                              T(O)=1.                                 \tag{1}
$$
We establish regularity of every original signed factor at the four fixed abscissas needed for the separable graphs. This also gives a global evaluation of the entire intersection divisor by the same Miller function which reads the comparison value $C_q$.

## A residue test which handles every norm-$q$ row

It suffices to consider $X=P+Q,P-Q,P+iQ,P-iQ$ and their negatives. For the second choice of graph coefficients in R57.122 we also need $X=\pm P$. At any of the first four points put $x=x(X), y=y(X)$. The complete fibre of $g$ is described by
$$
 r^2=\frac{d-2x}{d+x},\qquad V=\phi_2 R=(d-2x,2r y),\qquad
 k_0^2=2d^2\,\frac{r-r_*}{r+r_*},\qquad x(U)=d+k_0,\qquad
 x(T')=k_0^2+4d^4/k_0^2+1 .                                        \tag{2}
$$
Here $R=(r,s)$ and its other coordinate is specified by $\phi_1R=X$. The two choices for $r$ change $V$ to $-V$ and $k_0$ to $\pm2d^2/k_0$. The choices over $2d^2/k_0$ correspond to $U\mapsto T_+\pm U$. Therefore the field-of-definition and divisibility tests below need just one $r$, both signs of $k_0$ and either sign of each elliptic ordinate. The negation of $X$ preserves the same tests. In this notation $k_0$ denotes the coordinate $x(U)-d$, not a residue field.

Suppose that the fibre is unramified, that every $R,U,T'$ lies in $k_2$, and that at each of its points
$$
                     U\notin3E(k_2)\quad\text{or}\quad V\notin3E(k_2).                 \tag{3}
$$
Then every numerator and denominator row used to define $\mathcal M(0,X)$ in R57.121 is a unit. Here is a test for this assertion before any cancellation. Since $3$ is inert in $\mathbf Z[i]$ and the rational $q$-Frobenius is $-\pi=1\bmod3$, $E(k_2)/3E(k_2)$ is one-dimensional over $\mathbf F_9$. Indeed the $3$-adic Tate module is free of rank one over $\mathbf Z_3[i]$, and the $3$-primary rational points are the kernel of $\pi^2-1$ on its divisible module. Equivalently a point $W\in E(k_2)$ is in $3E(k_2)$ if and only if
$$
                [(\pi^2-1)/3]W=O.
$$
The forward implication is immediate. For the reverse one may choose any geometric $W'$ with $3W'=W$. Then $(\Phi^2-1)W'=[(\pi^2-1)/3]W$, so in the vanishing case $W'$ is rational over $k_2$.

Identify the quotient by $3$ on $E^+\times E^-$ with the one on $E^2$ by the actual degree-four isogeny $(\rho_+,\rho_-)$ of R57.116. Fix any $\mathbf F_9$-basis of the one-dimensional coefficient line and use $x\bar x+y\bar y$ on the resulting two coordinates. The matrix $\delta_i$ has Hermitian norm $3$ and sends $(0,-V)$ to an isotropic vector. If $V$ is nonzero modulo three then this vector is nonzero: the second column of $\delta_i$ has first entry $\pm1$. The vector $(-3T',U)$ is anisotropic whenever $U$ is nonzero modulo three. Every transformed Hamilton row $\beta'$ in $\delta_i\beta=e_\beta\beta'\delta_{++}$ preserves its nonzero norm up to the unit $q$; the sign $e_\beta$ has no effect. Thus the sum of the two vectors cannot vanish under (3). When $U$ is zero modulo three, only the nonzero vector $\delta_i(0,-V)$ remains. This applies to the base row as well, with the identity in the second term.

Consequently every resulting point $Z_\beta$ on the quotient surface is outside the image $L'$ of the fixed two-torsion subgroup. It suffices to test actual lifts in the norm defining $F_i$. They are all in $\mathbf F_{q^6}$: their kernel is a two-dimensional $\mathbf F_3$-group rational over $k_2$, and the square of Frobenius acts on a fibre over $k_2$ by a translation of order dividing three. None of the lifts lies in $L$. On the old ray, each old $R_{\rm old}$ satisfies $\Phi^6R_{\rm old}=\iota R_{\rm old}\ne R_{\rm old}$. If a lift lay on $jC+jR_{\rm old}+l$, the degree-two effective representative of its translate by $-l+2W$ would be unique, since the lift is outside $L$. Its invariance under $\Phi^6$ would force the representative to be the pair $R_{\rm old}+\iota R_{\rm old}$, which is canonical. This contradiction excludes the entire old divisor, including both its zeros and poles. It proves the asserted rowwise regularity.

## A fixed Frobenius class

Use the rational prime and primary Gaussian generator
$$
       q_0=220018333,\qquad a=-13957,\quad b=-5022,\qquad
                       i\bmod\pi=185101044 .
$$
Here $q_0=a^2+b^2=13\bmod24$, $(73/q_0)=-1$, and $\pi=3+2i\bmod8,\ \pi=-1\bmod3$. All twelve signs $(b_M/q_0)$ of R57.97 (8) are negative; the optional condition $(5/q_0)=-1$ also holds. For the following table identify $k_2$ with $k[w]/(w^2-2)$. In each of the last two columns the value is the sum of a $1$ for $[(\pi^2-1)/3]U\ne O$ and a $2$ for $[(\pi^2-1)/3]V\ne O$. The two columns refer to $k_0$ and $-k_0$.
$$
\begin{array}{c|r|l|l|rr}
 X&x&r&k_0&+&-\\\hline
 P+Q&184302358&164393348&53566903&3&2\\
 P-Q&103273904&213943210&69525976w&3&3\\
 P+iQ&52354398&168190323w&1650339+28888324w&1&1\\
 P-iQ&65837021&176089488&171972072w&3&3
\end{array}
$$
The four abscissas of $T'$ are respectively $59306385,195491312,47674701,53157257$. They belong to $k$ and avoid $0,\pm d$. The quadratic covers in (2) are étale there and the remaining denominators are units. Here is SageMath code reproducing the witness, including its old signs and every nonzero test.

```python
q = 220018333
assert is_prime(q)
a, b, d = -13957, -5022, 219
assert q == a*a+b*b and q%24 == 13 and (a%8,b%8)==(3,2)
assert (a%3,b%3)==(2,0) and kronecker(73,q)==kronecker(5,q)==-1
rows = [[17,44537],[97,54409],[17,97,35753],[5,17,521,929],
        [5,17,97],[97,109,4441],[5,113],[5,17,180097],
        [17,109,881],[622129],[233,3929],[113,5009]]
assert all(kronecker(2*prod(row),q)==-1 for row in rows)
K = GF(q)
A = PolynomialRing(K,'W')
L = GF(q**2, name='w', modulus=A.gen()**2-2)
w = L.gen()
ii = L(185101044)
assert a+b*ii==0 and ii**2==-1
E = EllipticCurve(L,[-d*d,0])
P, Q = E(-144,1980), E(507,10296)
def CM(R):
    return R if R==E(0) else E(-R[0],ii*R[1])
def theta(R):
    return ((a*a-b*b-1)//3)*R+((2*a*b)//3)*CM(R)
data = [(184302358,164393348,53566903,59306385,[3,2]),
        (103273904,213943210,69525976*w,195491312,[3,3]),
        (52354398,168190323*w,1650339+28888324*w,47674701,[1,1]),
        (65837021,176089488,171972072*w,53157257,[3,3])]
star = L(13)/5
for X, (x,r,k0,xT,answer) in zip([P+Q,P-Q,P+CM(Q),P-CM(Q)],data):
    r,k0,x = L(r),L(k0),L(x)
    assert X[0]==x and r**2*(d+x)==d-2*x and r!=0
    assert r not in [star,-star,1,-1] and k0!=0
    assert k0**2*(r+star)==2*d*d*(r-star)
    assert k0**2+4*d**4/k0**2+1==L(xT) and xT not in [0,d,q-d]
    V = E(d-2*x,2*r*X[1])
    actual = []
    for h in [d+k0,d-k0]:
        y2 = h*(h*h-d*d)
        assert y2!=0 and y2.is_square()
        U = E(h,y2.sqrt())
        actual.append(int(theta(U)!=E(0))+2*int(theta(V)!=E(0)))
    assert actual==answer
```

In characteristic zero take the fixed finite Galois field over $\mathbf Q(i)$ containing the splitting fields of these marked fibres, their displayed elliptic points and their three-division fibres, and the old ray and marked fields specifying R57.106 and the new congruence at three. The witness is unramified in the data used here: the old moduli are prime to $q_0$, the fibres (2) are étale, and three-division is finite étale at this good prime. One may implement the old conditions by their ray fields and square roots of the twelve numbers $b_M$. For primes in the Frobenius class of the witness, the square of Frobenius fixes every marked fibre point. Whether it has a fixed point in a given three-division fibre is also determined by that same action, up to simultaneous relabelling. All the tests (3) therefore persist on a set of positive density by Chebotarev. Degree-one primes of the Gaussian field suffice. If a further primary Gaussian congruence at a sufficiently large study prime $p$ is desired, the variable ray field of modulus $(1+i)^3p^h$ meets the fixed Galois field in $\mathbf Q(i)$. The intersection is abelian, unramified at $p$, and hence has conductor dividing $(1+i)^3$, whose ray class group is trivial. This permits compatible primary residues of norm $1\bmod p^h$ on the same set of auxiliary primes. The densities here are for each fixed choice of study modulus.

For $X=\pm P$ in the second graph formula the centres at $t=O$ are $Y_{\pm Q}$ up to the fixed dyadic shifts, and their norm arguments differ only by the rational three-division points of R57.121. Regularity follows by the old four-point orbit argument there, after excluding the finitely many primes where $[6]Y_Q=0$. Thus all graph restrictions at $t=O$ meet actual units. Along the whole axis $t=O$ the function $\mathcal M(O,X)$ is $1$ in $k(E_X)$: the involution $j_0$ of R57.121 pairs the geometric points of the generic $g$-fibre without fixed points, and the two factors on each pair are reciprocals. At every marked unit just certified the graph value is therefore $1$, proving (1) for both choices.

## Evaluation of the complete intersection by one Miller function

Put $N=\#E(k)$ and choose $h=f_{N,Q}$, with $\operatorname{div} h=N([Q]-[O])$. For either choice of coefficients in R57.122 define a divisor on $E_t$ by
$$
 \mathscr D=\sum_\sigma n_\sigma\big((\Gamma_\sigma^+)^*\operatorname{div}\mathcal M-
                                (\Gamma_\sigma^-)^*\operatorname{div}\mathcal M\big).
$$
Here each graph is parameterized by $t$. All its intersections, including multiplicities of tangent branches, enter the Cartier pullback. The restrictions are nonzero on every graph by R57.121–122. Thus $\mathscr D=\operatorname{div} T$ on the complete elliptic curve. Since $T(O)=1$ and $T(Q)$ is a unit, the entire resulting divisor avoids the support of $h$. Individual summands may first have to be combined. With the second graph choice, Weil reciprocity on $E_t$ and R57.107 now give
$$
 h(\mathscr D)=T(Q)^N=L_q^{-16N},\qquad
 h(3\mathscr D)=\mathcal B_q^{-128N}V^{192aN},\qquad
 h([iP]-[-iP])^{2b}=C_q^N.                                          \tag{4}
$$
All divisor evaluations use residue-field norms. The equality $\mathcal B_q=C_q^{12}$ would give
$$
         h\big(3\mathscr D+3072b([iP]-[-iP])\big)=V^{192aN}.
$$
Conversely this displayed equation establishes the desired comparison on every primary part where $128N$ is invertible. Equation (4) places both readings in the same normalized Miller evaluation. The value on the last displayed divisor, which still contains the moving intersections, remains to be determined.

## The two separable graphs and their Frobenius translates on the fixed cover

For the first graph list in R57.122, even the global intersections on the inseparable graphs can be pulled back to the original fixed $Z$. For $\sigma=1,i$ define the two maps
$$
                t_\sigma^\pm(z)= Q+\sigma^{-1}(g(z)\mp P).
$$
They identify the normalization of the graph pullback for $X=\pm P+\sigma(t-Q)$ with $Z$. For the graph with $\sigma\Phi$, use $z\mapsto(\operatorname{Fr}_Z z,t_\sigma^\pm(z))$, where $\operatorname{Fr}_Z$ is the $q$-power map. The equation holds because $P,Q,i$ are defined over $k$. On a geometric component the function field of this image is $k(Z)^q k(g)$ after the indicated translations and base extension to geometric constants. It equals the full function field: $g$ is separable, so a local separating coordinate of $k(g)$ is not a $q$-th power, and the one-variable function field over perfect constants has degree $q$ over its $q$-th powers. Here $q$ is prime. Equivalently the graph base extension is radicial and the displayed parameterization has generic degree one. In the possibly disconnected case Frobenius transports the geometric components and one takes every component in the norm.

Write $F(t,z)$ for the full expression R57.121 (1) before its degree-sixteen norm. Put $A_\sigma^\pm(t)=\mathcal M(t,\pm P+\sigma(t-Q))$ and $U_\sigma=A_\sigma^+/A_\sigma^-$. The same definition gives $U_0$ for the constant graphs. The ratio
$$
 W_\sigma=U_{\sigma\Phi}/U_\sigma^q,\qquad \sigma=1,i
$$
has the following explicit expression on the fixed cover. For each sign take the norm by $t=t_\sigma^\pm(z)$ of
$$
             \frac{F(t,\operatorname{Fr}_Z z)}
                  {F(\Phi t,\operatorname{Fr}_Z z)}.
$$
Divide the plus norm by the minus norm. Indeed $F$ is defined over $k$, so the denominator is $F(t,z)^q$. The two arguments on each original row now differ only by the centre translation $\delta_i\psi(0,(1-\Phi)t)$. On both signs this displacement is $\delta_i\psi(0,\sigma^{-1}(1-\Phi)g(z))$. This formula includes the base row and all signed weights.

For the five-graph choice let $\mathscr D_5=\operatorname{div}T$. At the certified primes each individual graph ratio, including $W_\sigma$, has unit values at $O,Q$. Thus its divisor can be evaluated by $h$ before combining the terms. The powers of the unshifted $U_1,U_i$ in $T$ are $a(q-1),-b(q+1)$ respectively. Their divisor evaluations by $h$ lie in $k^\times$, so one entire unshifted contribution cancels and the other has exponent $-2b$. The exact equality is
$$
 h(\mathscr D_5)=
 h(\operatorname{div}U_i)^{-2b}
 h(\operatorname{div}W_1)^{a-1}
 h(\operatorname{div}W_i)^{-b}
 h(\operatorname{div}U_0)^{-s},\qquad s=q-1-2b .
$$
Here $U_0=(u(t+Q)/u(t-Q))^{16n}$ with the fixed $u$ of R57.121. The two $W_\sigma$ retain their actual global Lang-shifted intersection divisors. Their values and the retained separable term have not been compared to the fixed pair $[iP]-[-iP]$.

The independent exact verification of the displayed prime, all twelve old signs, all four field equations, all three-division tests and the four $T'$ abscissas is [r125-independent-frobenius-corner-check.mjs](../scripts/r125-independent-frobenius-corner-check.mjs). It uses direct arithmetic in $\mathbf F_q[w]/(w^2-2)$, trial division for primality and its own elliptic group law; it reproduces the displayed masks without SageMath.
