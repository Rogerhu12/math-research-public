# The second coordinate regulator and the exact sigma logarithm of all moving marks

Retain the marked full split ray, the oscillator $E_1:y^2=x^3+1$, $p=6k+1>110$, $H=\bar\pi\bmod p$ and the arithmetic curve $E_{225}$ from [the scalar theta trace and global primitive](2026-12-10-the-scalar-theta-trace-and-a-global-polynomial-primitive-for-the-native-ordinary-residue.md). Write $\omega=dx/(2y)$, $D_E=d/\omega$, $r=p-1$ and $t=x^{-3}=w^6$. In characteristic zero put $D(t)=(1+t)^{-1/2}$, $V(t)=z/w$, $L(t)=\sigma(z)/w$, $U(z)=L(t)^{90}P(t)$ and $C(t)=P(t)L(t)^{90}D(t)$, with the complete original degree-fourteen $P$. Set $u_j=[z^j]U(z)$ and $C_j=[t^j]C(t)$, so $u_0=C_0=0$ and $u_r=C_k=0\bmod p$. All $u_j$ used below with $j\le r$ are integral at $p$.

Define the rational function on the reduced oscillator
$$
        R=t^{-k}Q_c(t)/H,\qquad
        R\equiv\frac{1}{2p}\log_p\frac{x^p}{x\circ[\pi]}\pmod\pi .
$$
The normalization is the one in [the canonical Frobenius calculation](2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md). We compute the complete contribution of the moving divisor of $R$ to the original ordinary test $y_p$. A nonzero $y_p$ implies finiteness of the whole usual $p$-primary group at this prime.

## A primitive whose own differential coefficient is exact

Use the differential $\Lambda$, the Verschiebung $V_E$, and $g=\psi^{90}(f\circ V_E)-(\bar\varepsilon_\pi/H)f^p$ in (2)–(5) of the scalar theta trace, with $f=P_{225}(x^3)$ and $\mathcal C(g\omega')=0$ on the upper curve. There is a particularly useful choice of the primitive in that calculation:
$$
                 F_{\mathrm{can}}=H^{-1}D_{E'}^{p-2}g .
$$
Indeed $g=D_{E'}F$ for some affine polynomial $F$ by Cartier exactness. Since the invariant derivation satisfies $D_{E'}^p=HD_{E'}$, one has $D_{E'}F_{\mathrm{can}}=g$. Also $F_{\mathrm{can}}\omega'$ itself is exact. This choice preserves the sharp pole bound $90p-7$. Direct differentiation at most $p-2$ times gives an affine polynomial with possible pole at most $91p-8$. A larger pole than $90p-7$ would have to be divisible by $p$, since its derivative has pole at most $90p-6$. The rotation weight of $F_{\mathrm{can}}$ is one, so its pole order is $5\bmod6$. The only candidates would be $np$ with $90p-7<np\le91p-8$ and $n=5\bmod6$. There are none.

Take $G=c^{90}H(\tau^{90}/w)^p F_{\mathrm{can}}$ as before, with functions pulled up to the fiber product and $c=H^{-1}$, $\tau=w/Y$, $Y^2=1+w^6$. Now $G\omega$ is exact as well: the factor is a $p$th power up to a constant, and $\omega$ pulls back to $H\omega'$ on the upper elliptic curve. The residue formula (5) of the scalar theta trace becomes
$$
                       y_p=H\operatorname{res}_{O',+}G\,d\log R.      \tag{1}
$$
To check this, $Y^{-p}$ in that formula may be replaced by one at the marked positive origin, because $Y^{-p}-1$ vanishes to order $6p$, $G$ has pole at most $p-7$, and $d(t^{-k}Q_c)$ has pole at most $p$. Put $\xi=-y/x=Y/w$, so $dt/(6t)=\xi\omega$. Since $d(t^{-k}Q_c)=(\xi^p-H\xi)\omega$ and $d\log Q_c=d\log R+k\,dt/t=d\log R-\xi\omega$, the remaining differentials combine to $\xi^p\omega-Hd\log R$. The product $G\xi^p\omega$ is exact and has zero residue. This proves (1).

A second rational operation on the same coordinate suffices. With $\delta_R=D_E R/R$, put
$$
             R_2=H^{-1}D_E^{p-2}\delta_R .
$$
The equality $D_E^{p-1}\delta_R=H\delta_R-\delta_R^p$ follows from the characteristic-$p$ identity $(D_E+\delta_R)^p=D_E^p+D_E^{p-1}\delta_R+\delta_R^p$ for an invariant derivation plus multiplication, conjugating $D_E$ by $R$. Equivalently it is the Cartier identity for $d\log R$. Hence $dR_2=d\log R-H^{-1}\delta_R^p\omega$. Multiplication by $G$ again kills the extra term in the residue. Integrating (1) by parts then gives
$$
                         y_p=-H\operatorname{res}_{O',+}\Lambda R_2. \tag{2}
$$
Indeed $dG$ differs from $\Lambda$ by a term of order $5p$ there, whereas $R_2$ has pole order at most $p-1$. This $R_2$ is a global rational choice of a primitive for the displayed corrected logarithmic differential. At any zero or pole of $R$ of order prime to $p$, it has a pole of exact order $p-1$. This follows already by differentiating the local simple pole of $\delta_R$ in a parameter with unit invariant differential. In particular the growing support exhibited by (7) of the scalar theta trace survives in the second rational operation itself.

## Transferring the entire divisor before evaluating

For each geometric point $T$ put $n_T=\operatorname{ord}_T R$. The polar terms of $D_E\delta_R$ are those of $-\sum_T n_T x(P_E-T)$, where $P_E$ is the running elliptic argument. To see this choose the local translate of the origin parameter, in which the invariant differential has constant one and no terms in degrees one through five. The principal part of $\delta_R$ is $n_T/w$ and $x(P_E-T)=w^{-2}$. Thus the difference is regular everywhere and is constant; it disappears on differentiating $p-3$ times. Formula (2) becomes
$$
 y_p=\sum_T n_T Y_p(T),\qquad
 Y_p(T)=\operatorname{res}_{O',+}\Lambda\,D_E^{p-3}x(P_E-T).        \tag{3}
$$
All the zeros of $Q_c$, all the points with $x=0$, and the origin are included in (3), with their actual ramification multiplicities.

Define fixed polynomials over $\mathbf Q$ by
$$
        B_h(X)=\frac{D_E^{6h-2}x}{(6h)!},\qquad X=x^3,\quad h\ge1 .
$$
Their degree is $h$. The leading coefficient is $1/(6h)$ by the double pole of $\wp$, and rotation invariance and the invariant derivation give the polynomial assertion. For $1\le h\le k$ the coefficients are $p$-integral.

At each $T\ne O$ one has the finite identity
$$
            Y_p(T)=H\sum_{h=1}^{k-1}u_{6(k-h)}B_h(x(T)^3)
                           \quad\text{in }\overline{\mathbf F}_p.   \tag{4}
$$
Here the function evaluated against $\Lambda$ is regular at the distinguished origin, so only degrees up to $p-1$ enter. The integral change to the additive coordinate through degrees strictly below $p$ is sufficient in this residue: replace it by the truncation of $\int dw/Y$ through $w^{p-1}$ with linear term $w$. Its differential first differs in degree $p-1$, killed for the residue by the order six zero of $U$, and the $p$th power of its ratio with $w$ differs from one only in degrees at least $6p$. The translated Taylor coefficients of $D_E^{p-3}x$ through degree $p-7$ are $D_E^{p-3+j}x(-T)/j!$ with unit factorials. The $j=0$ contribution is multiplied by $u_r=0\bmod p$. For $j=6h$, $1\le h\le k-1$, the identity $D_E^{p-1}x=Hx$ gives $D_E^{p-3+6h}x=HD_E^{6h-2}x$. These polynomials are even, so their value is the same at $T$ and $-T$. The original comparison of $C_*$ with $C$ through $2k$ on the marked sheet now proves (4).

For the exceptional term at $O$, no nonsingular translated Taylor expansion is needed. $D_E^{p-3}x=(p-1)!\,B_k(x^3)$ is the reduction of this integral polynomial. Thus, since $n_O=-(p-1)\equiv1$,
$$
                      n_OY_p(O)=-[t^k]C(t)B_k(1/t)\pmod p .         \tag{5}
$$
The polar factor in (5) requires the available comparison through $2k$, rather than just through $k$.

## The fixed moment functional and its sigma integral

For all $b\in\mathbf Z_{(p)}[X]$ of degree $<k$,
$$
 \sum_{T\ne O}n_T b(x(T)^3)=-\mu(b)\pmod p,\qquad
                 \mu(X^j)=[t^j]D(t)/V(t)\quad(j\ge0).              \tag{6}
$$
First $\sum_{T\ne O}n_T=-n_O\equiv-1$. For positive $j$ the two points $x=0$ give zero. Each root $\alpha$ of $Q_c$, counted with multiplicity, gives $6\alpha^{-j}$: the divisor of the fiber of $t=x^{-3}$ has total multiplicity six also at the two-torsion mark. Newton's identities express the sum as $-6j[t^j]\log Q_c$. For $j<k$ the polynomial $Q_c$ agrees with $V(t)$ modulo $p$ through degree $j$. Since $6tV'+V=D$, (6) follows. The statement is about the whole weighted divisor, not separately chosen Frobenius orbits.

This fixed functional is in fact integration against a positive probability measure on $[-1,0]$. One verification uses the Stieltjes representation on the cut $(-\infty,-1]$. Indeed
$$
 \frac{V(t)}{D(t)}
    =\int_0^1\left(\frac{1+t}{1+s^6t}\right)^{1/2}\,ds .
$$
Each ratio under the square root has positive imaginary part in the upper half-plane for $s<1$; the chosen square root has positive real and imaginary parts. The reciprocal $D/V$ therefore has negative imaginary part there and is positive on $(-1,\infty)$. The Stieltjes representation, or the Cauchy integral over its cut, yields $D/V=\int_{[-1,0]}(1-Xt)^{-1}\,d\mu(X)$. More explicitly the Herglotz measure for $-D/V$ is supported on the indicated cut by real analytic continuation; positivity on the positive axis and the limit zero at positive infinity give the pure Stieltjes transform there. The limit follows from $V(t)\asymp t^{-1/6}$ as $t\to+\infty$ by scaling $s$. Changing the variable on the cut from $-a$, $a\ge1$, to $X=-1/a$ gives the stated probability normalization since $(D/V)(0)=1$. The coefficient proof of (6) is independent of this real interpretation.

The entire transform of the polynomials in (4) admits an exact evaluation over $\mathbf Q$:
$$
  \sum_{h\ge1}B_h(X)z^{6h}
      =-\log L(t)-\tfrac16\log(1-Xt),\qquad t=x(z)^{-3},            \tag{7}
$$
$$
           \sum_{h\ge1}\mu(B_h)z^{6h}=\log\frac{z}{\sigma(z)} .      \tag{8}
$$
For (7) take a regular complex point with $x(T)^3=X$ and the translated normalized sigma germ $\theta_T(z)$ of value one, formed from $\sigma(z+z_T)/\sigma(z_T)$ by any linear exponential correction. Its logarithmic second derivative is $-x(z+z_T)$, so the negative sixfold rotational average of its logarithm has coefficients $B_h(X)$. In the product over all six rotations the linear exponential cancels. Pair each rotation with its negative and use sigma addition; the three pairs give exactly $\sigma(z)^6(x(z)^3-X)=L(t)^6(1-Xt)$. This proves (7) for general $X$ and therefore coefficientwise as a polynomial identity. Formula (6) in characteristic zero gives $\mu(\log(1-Xt))=-6\log V(t)$ on differentiating the two formal series and comparing their constant terms. Substitution in (7) proves (8).

Combining (3)–(8) computes the complete part away from the exceptional origin:
$$
 \boxed{\quad
 \sum_{T\ne O}n_TY_p(T)
       =H[z^{p-1}]U(z)\log\frac{\sigma(z)}{z}\pmod p .
 \quad}                                                             \tag{9}
$$
Only the coefficients of the logarithm through degree $p-7$ occur, since $U$ vanishes to order six. Thus its possibly nonintegral isolated coefficient of degree $p-1$ is not used.

## The two complementary parts of the native test

In (7), Lagrange inversion for $z^6=t V(t)^6$ gives
$$
       [X^j]B_k(X)=\frac1{6k}[t^{k-j}]V(t)^{-6k}
                   \equiv-[t^{k-j}]V(t)\pmod p,\quad 1\le j\le k.
$$
Only degrees below $k$ occur here, so the characteristic-$p$ simplification $V^{1-p}=V$ in this range is integral. The constant term of $B_k$ pairs with $C_k=0\bmod p$ in (5). Therefore the origin contributes exactly
$$
                  n_OY_p(O)=\sum_{j=1}^k C_{k+j}[t^{k-j}]V .
                                                                    \tag{10}
$$
For comparison, in (9) the same coefficient change gives $H[t^k]C(\log L-\log V_0)$, where $V_0=V-d_kt^k/p$. The $p$th power of the coordinate unit does not change this coefficient, by $P(0)=0$ and the vanishing constant of the logarithm. For $1\le i\le k$ the [reciprocal-numerator identity, (6)](2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md) gives $H[t^i]\log L=[t^{k+i}]V\bmod p$. Thus (9) is the low half of the same convolution, including the original subtracted logarithm. Together (9) and (10) recover the whole $y_p$ with both halves in the original normalization.

The function in (8) also identifies the term remaining after evaluations of fixed old Frobenius constants. It cannot as a germ be replaced by a finite sum of logarithms of elliptic rational units, a polynomial in $z$, and a multiple of $\log z$. Indeed on differentiating, the elliptic rational terms are periodic meromorphic functions. The quasi-periods of $\zeta(z)$ are $\bar\lambda/A_\Lambda$ on lattice translations $\lambda$. Comparing its differences with those of the resulting polynomial rules out degrees higher than one in that derivative, and the possible $1/z$ term must cancel by its nonperiodic polar difference. The remaining linear slope cannot equal $\bar\lambda/(A_\Lambda\lambda)$ on two noncollinear periods. This obstruction is for a full fixed germ; it does not assert that a particular coefficient at a particular prime is nonzero. Equations (9) and (10) leave open the infinitude of nonzero native ordinary readings.
