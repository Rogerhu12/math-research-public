# R1312. A finite class-polynomial formula for the complete first Heegner derivative through three digits

Retain the original two point maps to $A=E_{-72}$, their physical CM projection at the common fine old level, and the convention
$$
 C_p=-d\log_p(b)\,\alpha_{\rm old}\log_A(P_0)F'(0),\qquad d=p+1,\quad N=d/3 .
$$
Let $p>7$ be sufficiently large and inert in $\mathbf Q(\sqrt{-3})$. The coordinate on both central equianharmonic disks is the one from $y^2=x^3+tx+1$, with actual $j$-function
$$
 J(t)=\frac{a t^3}{b_0+c t^3},\qquad a=6912,\quad b_0=27,\quad c=4.
$$
The generator ratio $b$ in $C_p$ is unrelated to $b_0$. Let $L(t)$ be the logarithm of the centered original numerator map before averaging the $p+1$ first neighbors. On the fixed algebraic $Y=J(t)$ disk define
$$
             \ell(Y)=\sum_{\epsilon^3=1}L(\epsilon t)=\sum_{m\ge1}\ell_mY^m .
$$
The cubic action on the deformation parameter is the actual old CM unit action with its prescribed marking change. The centered group sum of these three algebraic maps is invariant under $t\mapsto\epsilon t$ and descends locally to the $Y$ disk. Indeed $t^3=b_0Y/(a-cY)$ has integral coefficients away from $2,3$, and finite old map sums are integral after one fixed clearing. In particular $\ell'$ is integral at every admissible $p$. The cubic sum is nonconstant since its constancy would kill the full original $d$-term tame group germ. Its fixed first nonzero coefficient has index, say, $e$. At each coarse neighbor $y$ below the argument of the height-two logarithm in the boundary calculation gives $v_p\ell(y)=e/N$ after finitely many primes have been excluded.

Use the symmetric classical modular polynomial $\Phi_p(X,Y)$, monic in either variable. Write $H(Y)=H_{-3p^2}(Y)$ for the monic ring class polynomial. Define integral polynomials
$$
 U(Y)=\frac{Y^N-H(Y)}p,\qquad
 V(Y)=-\frac{\Phi_{p,X}(0,Y)+Y-\Phi_{p,X}(0,0)}{pY},\qquad D_Y=Y\frac{d}{dY}.
$$
Then $U(0)$ is a unit. The following residue in the unramified coefficient field accounts for the boundary and the entire regular trace of the original integral:
$$
\begin{aligned}
 3C_p/p^2\equiv {}&
 -[Y^N]U\ell
 -3[Y^{2N}]\ell U(NU-D_YU)\\
 &-[Y^{N-1}]U(V-V(0))\ell'
 +\frac1N[Y^N]U\,D_Y\!\left(\ell\log\frac{U}{U(0)}\right)\pmod p .
\end{aligned}                                                    \tag{1}
$$
Only Taylor coefficients up to the displayed degrees are used. All divisions in the final finite logarithm have denominator less than $p$. A nonzero right side implies finiteness of the entire usual $p$-primary Tate–Shafarevich group of the fixed curve $E_{-648}$ by the integral Heegner quotient. No infinite supply of such primes is asserted.

## The actual coarse Hecke fiber

The $p+1$ cyclic quotients of the canonical predecessor of $j=0$ all have CM order of conductor $p$. Locally at $p$ their lattices are the $p+1$ index-$p$ lattices up to homothety in the maximal unramified quadratic lattice, with multiplier order $\mathbf Z_p+p\mathcal O_{K_p}$. At other places the multiplier order remains maximal. The class number of the maximal order is one. Taking the over-lattice under multiplication by the maximal order takes every proper ideal class at conductor $p$ back to this one class, and its fiber is $(\mathcal O_K/p)^\times/(\mathbf F_p^\times\mathcal O_K^\times)$ of order $N$. Thus the three lines differing by the nontrivial cubic units have the same coarse $j$, with all $N$ coarse values distinct. Equivalently an isomorphism between two quotient lattices must preserve their common maximal over-lattice up to a scalar, and its stabilizer acts through the group of order three. In the fine disk these are exactly the three $t$-values differing by cube roots of unity. The monic cyclic-isogeny product therefore gives
$$                  \Phi_p(0,Y)=H(Y)^3.                              \tag{2}$$
Each root $y_H=J(t_H)$ has valuation $1/N$ since the fine parameter has valuation $1/d$. The integral class polynomial has all lower coefficients divisible by $p$ and constant of valuation one. The usual Kronecker congruence for the classical modular polynomial gives $\Phi_p(X,Y)\equiv(X^p-Y)(X-Y^p)\bmod p$. It also follows by the cyclic subgroup description on the ordinary locus in characteristic $p$ and the monic polynomial identity, or by inserting the $j$-series into the monic cyclic-isogeny product. Consequently $\Phi_{p,X}(0,Y)\equiv-Y\bmod p$. By symmetry and (2),
$$                 c_0=\Phi_{p,X}(0,0)=3H(0)^2H'(0)\in p^3\mathbf Z_p . \tag{3}$$
These facts give the asserted integrality of $U,V$.

For an independent normalization check, let $Q(s,T)=\prod_H(T-t_H(s))$ use the original fine branches from the predecessor algebraic parameter $s$ and put $C_0=\prod_{H(y)=0}(a-cy)$. Then
$$
 H(J(t))=C_0 Q(0,t)/(b_0+ct^3)^N .
$$
Taking the cubic term in $\Phi_p(J(s),J(t_H(s)))=0$ at $s=0$ gives
$$
 (H'(y_H)J'(t_H)t_H'(0))^3=-(a/b_0)\Phi_{p,X}(0,y_H).
$$
Here the left side uses the coefficient of $s^3$ in the cubic (2), and there is no factorial. The fine isogeny branches are étale, $J'(t_H)\ne0$ and the class roots are simple, so $\Phi_{p,X}(0,y_H)\ne0$. Differentiating $Q(s,t_H(s))=0$ and substituting the preceding identities now yields
$$
 \left(\frac{\partial_sQ(0,t_H)}{t_H^d}\right)^3
   =\frac{a^{d+1}}{b_0 C_0^3}\,\frac{\Phi_{p,X}(0,y_H)}{y_H^d}.
 \tag{4}
$$
The shared constant has no effect after weighting by the original points, since $\sum_y\ell(y)=0$ by the full good Hecke relation. In particular the exact algebraic boundary term in the earlier formula is $\frac13\sum_y\ell(y)\log_p(\Phi_{p,X}(0,y)/y^d)$.

## The complete trace before approximation

Write $\Xi(Y)=\tau(t)^3$, using the horizontal coordinate of initial derivative one. This is a single-valued meromorphic function in the coarse disk since $\tau(\epsilon t)=\epsilon\tau(t)$. Its Taylor series at the origin is rational with nonzero linear term. Introduce the analytic unit
$$
                         D(Y)=\Xi(Y)H(Y)^3/Y .
$$
All first-shell poles of $\Xi$, of order three, are canceled precisely by $H^3$, and the simple zero at the origin is canceled by $Y$. On $|Y|<p^{-1/(Np)}$, $D$ and $D^{-1}$ are analytic. Indeed the next possible torus-eigenline preimage of the Gross–Hopkins period after the first shell has conductor $p^2$ and valuation $v_p(t)=1/(pd)$ by the quasi-canonical locus and its valuations. Its $Y$-valuation is $1/(Np)$. The period has neither other zeros nor poles on the intervening disk. The normalized unit $D/D(0)$ has Gauss norm one on each closed disk strictly inside that radius, since an analytic function and its inverse there have no zeros and its constant term is one.

Let $G$ be the regular primitive in the complete fine boundary formula and let $G_0(Y)=\sum_{\epsilon^3=1}G(\epsilon t)$. Directly taking the three branches in the formula for $dG$ gives
$$
 dG_0=\tfrac13\ell\,d\log\Xi+\sum_{y:H(y)=0}\ell(y)d\log(1-Y/y).
 \tag{5}
$$
Indeed $\prod_\epsilon(1-\epsilon t/t_H)=1-t^3/t_H^3=(1-Y/y_H)a/(a-cY)$, whose extra factor is common and has coefficient $\sum_H L(t_H)=0$. The three branches of $d\log\tau$ coincide and each equals $d\log\Xi/3$.

For each root $y$, near the predecessor origin write $Y=J(t_H(s))$ and $X=J(s)$. The common projective isogeny identity from the full-disk proof is $\Xi(Y)=c_*/\Xi(X)$ with a single nonzero constant on all fine branches. At $y$ there is an algebraic local solution $X=X_y(Y)$ of $\Phi_p(X,Y)=0$ with $X_y(y)=0$ because $\Phi_{p,X}(0,y)\ne0$. It has order three. These local algebraic branches need not form a globally single-valued coarse branch. They are used here only for jets at each root. Since $\Xi(X)=\xi X+O(X^2)$ with the same nonzero $\xi$,
$$
 D(Y)\equiv -\frac{c_*}{\xi}\frac{\Phi_{p,X}(0,Y)}Y
                   \pmod{(Y-y)^3}
 \quad\text{at every root }y .                                 \tag{6}
$$
To verify this precision, divide $\Phi_p(0,Y)+X_y\Phi_{p,X}(0,Y)+O(X_y^2)=0$ by $X_y$. The error is $O((Y-y)^3)$. Also $X_y/\Xi(X_y)=1/\xi+O((Y-y)^3)$. This proves the claimed value and two additional derivative identities with one shared scale.

Put $T_m=\sum_y y^m$, including $T_0=N$. Inserting $\Xi=YD/H^3$ in (5) gives the regular divided differences $(\ell(y)-\ell(Y))/(Y-y)$, as well as $\ell/(3Y)$ and $\ell D'/(3D)$. Integrating the monomials and summing over the endpoints gives
$$
 3\sum_yG_0(y)=
     -p\sum_{m\ge1}\ell_mT_m/m
     -3\sum_{i,j\ge1}\ell_{i+j}T_i T_j/j
     +\sum_y\int_0^y\ell\,d\log D .
$$
In the divided-difference term the contribution with $i=0$ was $-3N\sum\ell_mT_m/m$, and $1-3N=-p$. By (4) and (6) the boundary three times its original value is $\sum_y\ell(y)(\log D(y)-p\log y)$ up to a constant times zero. At every root $y^N=pU(y)$. Integration by parts thus proves the complete characteristic-zero identity
$$
\begin{aligned}
 3C_p={}&-p\sum_{m\ge1}\ell_m T_m/m
   -3\sum_{i,j\ge1}\ell_{i+j}T_iT_j/j\\
 &-\sum_y\int_0^y\log(D/D(0))\,d\ell
   +\tfrac pN\sum_y\ell(y)\log(U(y)/U(0)).
\end{aligned}                                                       \tag{7}
$$
Both endpoint-independent log constants vanish against $\sum_y\ell(y)$. All traces here are unnormalized sums of the $N$ conjugate values. The displayed integrals are ordinary analytic primitives on the first-shell closed disk. The bounds below justify the expansions and all sums independently.

## Hermite replacement over the entire disk

Divide $F(Y)=D(Y)/D(0)$ by $H^3$ to write
$$
                    F=R+H^3 Q_1,\qquad \deg R<3N.
$$
For clarity, on a closed disk of radius $\rho$ strictly between $p^{-1/N}$ and $p^{-1/(Np)}$, the monic $H^3$ has dominant term $Y^{3N}$. Tate algebra division gives $\lVert R\rVert_\rho\le1$ and $\lVert Q_1\rVert_\rho\le\rho^{-3N}$. The remainder is determined by its jets at the $N$ roots, hence independent of $\rho$, and so is the quotient. Letting $\rho$ tend to the larger radius shows $v([Y^i]Q_1)\ge-(i+3N)/(Np)$ and $v([Y^i]R)\ge-i/(Np)$. The coefficients are in the unramified field because the division is unique over that field. In particular $R$ is integral and $R(0)\equiv1\bmod p^3$ using $H(0)^3$ and the integral $Q_1(0)$. It is a unit on every closed disk of radius $<1$. The polynomial
$$
 P(Y)=\bigl(\Phi_{p,X}(0,Y)-kH(Y)^3\bigr)/Y,
 \qquad k=3H'(0)/H(0)\in\mathbf Z_p
$$
is of degree at most $3N-1=p$ and integral over $\mathbf Z_p$, using (3). It is congruent to $-1-kY^p\bmod p$. By all the jets in (6) and uniqueness of Hermite interpolation, $R$ is a nonzero common scalar times $P$. In particular
$$                          R/R(0)=P/P(0) .                          \tag{8}$$
This constructs the replacement on the whole first-shell disk using polynomial division. It does not assert that the full coarse inverse isogeny branch extends across this disk.

We verify the precision after *integrating*. Choose $\pi^N=p$ and put $Y=\pi v$. On $|v|\le1$, $|H|\le p^{-1}$ and $|Q_1|\le1$ by the coefficient bounds: for $i< Np-3N$ the quotient coefficients are integral and all remaining scaled coefficients are integral as well. Thus $F/R-1=H^3Q_1/R$ is in $p^3$ on the unit $v$ disk. On the larger disk $|Y|\le p^{-1/(2N)}$ the same quotient bounds give $\lVert Q_1\rVert\le p^{3/p}$, $\lVert H\rVert\le p^{-1/2}$ and $\lVert R^{-1}\rVert=1$. Hence $\log(F/R)$ is defined and bounded by one there. The derivative $\ell'$ is integral. Coefficients of $\log(F/R)(\pi v)\ell'(\pi v)$ on the unit disk are in $p^3$. The coefficient of $v^{m-1}$ additionally has valuation at least $(m-1)/(2N)$ from the larger disk. Integration includes the factor $\pi/m$. For $m<p^2$ this gives valuation at least $3+1/N-1>2$. For $m\ge p^2$, the second bound gives $1/N+(m-1)/(2N)-v_p(m)>2$, tending to infinity. Summing at all roots and taking the unramified trace yields an error divisible by $p^3$. The common constant $\log R(0)$ in normalizing $R$ contributes zero against the endpoint sum of $\ell$. Thus the entire remaining integral in (7) uses $\log(P/P(0))$ modulo $p^3$.

## Trace and denominator budget

One has $v_p(T_m)\ge\lceil m/N\rceil$ for $m>0$. In particular for $1\le m\le N$, Newton's identities for $H=Y^N-pU$ give
$$                       T_m\equiv m p\,U_{N-m}\pmod{p^2}           \tag{9}$$
where $U_j=[Y^j]U$. Indeed the terms involving smaller $T_i$ multiply coefficients divisible by $p$. Beyond $N$ we use the full valuation bound, including $v_p(T_p)\ge3$ when dividing by $p$.

For the fixed elliptic germ $\ell_m\in\mathcal O$ for $m<p^2$. This follows from $[p]$ on the supersingular target. In comparing $\log_A([p]z)=p\log_A z$ through degree $m<p^2$, all coefficients of $[p]z$ involved are divisible by $p$. Once prior logarithm coefficients are integral, the coefficient equation divides by $p-p^m$, of valuation one for $m>1$, with numerator divisible by $p$. Composition with the integral centered group germ preserves the assertion. At every degree the derivative bound gives $v_p(\ell_m)\ge-v_p(m)$.

In the first term of (7) only $m\le N$ survives modulo $p^3$: for $N<m<p^2$ one has $\lceil m/N\rceil-v_p m\ge2$, including $m=p$. For $m\ge p^2$ the linear valuation bound dominates both possible logarithmic denominators. In the double sum only $i,j\le N$ survive, since $\lceil j/N\rceil-v_pj\ge1$ always and is at least two for $j>N$. The coefficient $\ell_{i+j}$ is integral for $i+j<p^2$, and above that range the sum of the two linear trace bounds exceeds both logarithmic losses by at least three. Substitution of (9) gives the first two terms of (1), with $\sum_{i,j\le N} i\,\ell_{i+j}U_{N-i}U_{N-j}=[Y^{2N}]\ell U(NU-D_Y U)$.

For degrees less than $N$,
$$           \log(P/P(0))\equiv p(V-V(0))\pmod{p^2,Y^N}.          \tag{10}$$
Indeed all coefficients of $H^3$ through degree $N$ are divisible by $p^2$, and its constant term cancels $c_0/k$ whenever $k\ne0$. The defining formula for $P$ remains valid when $k=0$. Normalize its resulting constant term before taking the log. For degrees $N$ through $p-1$ the logarithm is still a multiple of $p$ because the first nonconstant term of $P/P(0)\bmod p$ can only be in degree $p$. In all degrees its logarithmic derivative is integral and in fact divisible by $p$, since the derivative of $Y^p$ vanishes modulo $p$. Thus $\log(P/P(0))$ has integral coefficients through degree $p^2-1$. Multiplying by the integral $\ell'$ and taking a primitive, the $m=p$ coefficient receives a division by $p$ but its degree $p-1$ integrand was divisible by $p$ and $T_p\in p^3$. The terms $N<m<p$ have $T_m\in p^2$ and a factor $p$ from the integrand. For $p<m<p^2$, $\lceil m/N\rceil-v_p m\ge3$. Beyond that range the trace bound again dominates both losses. Formula (9) therefore gives exactly the third term of (1).

Finally $\log(U/U(0))$ has integral derivative and no constant term. Its coefficients and those of $\ell$ through degree $p-1$ are integral. At $p\le m<2p$ there is at most one possible logarithmic denominator in their product, while $\lceil m/N\rceil\ge3$. For larger degrees the linear trace bound dominates the two possible logarithmic losses. After the prefactor $p/N$ in (7), all $m>N$ disappear modulo $p^3$. Applying (9) to $m\le N$ gives the last term of (1). This proves integrality of the complete expression divided by $p^2$, with all nonlinear regular and boundary terms retained. The polynomials $U,V$, the index $N$ and the truncation of the fixed elliptic germ vary with the research prime. Nonvanishing of the resulting finite coefficient for infinitely many inert primes remains open.

For the underlying algebraic inputs see [Sutherland, *On the evaluation of modular polynomials*](https://msp.org/obs/2013/1-1/obs-v1-n1-p26-p.pdf), and [Gross–Hopkins, Theorem 1 and the description of the canonical and quasi-canonical eigenline fibers](https://arxiv.org/abs/math/9401220).
