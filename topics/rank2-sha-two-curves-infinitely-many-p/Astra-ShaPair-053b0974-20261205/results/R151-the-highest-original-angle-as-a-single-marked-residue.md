# The highest original angular coefficient as a residue on one marked branch fibre

Let $Q$ run over the good auxiliary primes in the R136 plus progression, with $i_0=i\bmod\bar\pi,\ h^2=137$, and let $x\in\mathbf F_Q^\times$ be an original angular label. Write $J=J_Q((\delta_0/h)^4x^4)$. Use $E:y^2=x_E^3-x_E$, $X=1/x_E^2,\ w=y_E/x_E,\ \omega=dx_E/(2y_E)$, and $T_\pm=(\pm1,0)$, $T_0=(0,0)$. Use the undoubled theta frame with $U(0)=1,\ P=U^{137}A(X)$ of R136.

## One auxiliary lift with both old half-period marks

The Hamilton norm-$Q$ lift of the non-axis ratio gives an integral Gaussian pair $(u,v)$ with $Nu+Nv=Q$ and $v_0/u_0=x$ at $\bar\pi$, with $u_0\ne0$. Equivalently one takes the rank-one matrix with first row $(u,v)$ and second row $(-\bar v,\bar u)$ in the R135 ideal construction. To recall why all the lines have such an integral lift, the Hurwitz order has class number one by Euclidean division for its norm. The rank-one row line defines a left ideal of reduced norm $Q$, and a generator of norm $Q$ can be multiplied on the left by a Hurwitz unit to make it integral. For a half-integral generator with numerators $a,b,c,d$ odd, take a half-unit with signs congruent to the conjugate numerators modulo four. Then the real numerator of its product is $a^2+b^2+c^2+d^2\equiv0\bmod4$ and the imaginary numerators are 0 modulo four. An additional integral unit interchanges the rows if necessary. All these left operations preserve the prescribed row space.

Exactly one entry of the integral pair is even in $\mathbf Z[i]$ in the sense of divisibility by $1+i$. Left multiplication of the quaternion by $1+j$ or $1-j$ gives
$$
       (\alpha,\beta)=(u\mp\bar v,v\pm\bar u),\quad
       N\alpha+N\beta=2Q,\quad \beta_0/\alpha_0=x.
$$
Both entries are odd. Choose the sign with first row nonzero, which exists because the two first rows sum to twice the original one. The ratio is finite and nonzero, so $\alpha_0,\beta_0$ are both units. This accommodates $N\alpha=N\beta=Q$.

On the first elliptic curve introduce the actual rational function
$$
   \Phi(z)=\frac{\mathcal I(\alpha z,\beta z)}{U(z)^{274Q}},\quad
   \mathcal I(z,w')=P(w')U(\bar\delta z)-U(\delta w')P(z).
$$
For every odd Gaussian $\lambda$, its normalized theta factor $B_\lambda=U(\lambda z)/U(z)^{N\lambda}$ is elliptic. Its theta characteristic agrees on the lattice, since $\lambda\equiv1$ or $i\bmod2$, $N\lambda$ is odd and $U(iz)=U(z)$. It is a polynomial in $X$, with constant 1 and roots $X(T_0+t)=1/X(t)$ for the nonzero points of $E[\lambda]$ modulo $\mu_4$. The identity $X(T_0+t)=1/X(t)$ follows from translation by $(0,0)$. Every coefficient is integral at the good auxiliary prime. Indeed for $t\in E[\lambda]$ its reduction cannot equal $T_0$, as $[\lambda]T_0=T_0$. Thus each reciprocal root $X(t)$ is integral. For $\lambda_0\ne0$ the reduction of the isogeny is étale, so a nonzero kernel point cannot reduce to $O$ either and the leading coefficient of $B_\lambda$ is a unit. These statements also apply if $Q\mid N\lambda$.

The morphism $X([\lambda]z)$ on the quotient $X$-line is $c_\lambda X(B_\lambda^*/B_\lambda)^4$, where $B_\lambda^*(X)=X^{\deg B_\lambda}B_\lambda(1/X)$ and $c_\lambda=(\lambda/\operatorname{lc}B_\lambda)^4$. This follows from the translated kernel divisors and the leading coefficient at $O$. For the multipliers just used $c_\lambda$ is an auxiliary-place unit. In particular $P_\lambda^*=B_\lambda^{137} A(X([\lambda]z))$ is an integral polynomial since $137-4\deg A=1$. We obtain
$$
 \Phi=P_\beta^*B_{\bar\delta\alpha}-B_{\delta\beta}P_\alpha^*.
$$
It has its only possible pole at $T_0$ of order at most $274Q$, is invariant under $[i]$, and $\Phi(O)=0$.

## A residue on $T_+$

Put
$$
 \rho=-w(1-X)^{-69},\qquad
 \operatorname{div}(\rho)=275[T_0]-137[T_+]-137[T_-]-[O].
$$
Indeed $\operatorname{div}w=[T_+]+[T_-]-[T_0]-[O]$ and $\operatorname{div}(1-X)=2[T_+]+2[T_-]-4[T_0]$. In the finite field the exact angular test is
$$
 \boxed{\displaystyle 4i_0 J=
       \operatorname{Res}_{T_+}\bigl(\Phi\,\rho^{Q}\omega\bigr)
       =\operatorname{Res}_{T_-}\bigl(\Phi\,\rho^{Q}\omega\bigr).}
$$

Use the characteristic-zero flat additive parameter $z$ in R136 (3), so the section has coefficient $-8i_0J$ in degree $Q-1$ after pullback. Indeed the pullback scales that degree by $\alpha_0^{Q-1}=1$ and reduces $\beta/\alpha$ to $x$. The R136 recurrence gives the coefficients of $U$ integral in every order below $Q-1$: every denominator in its formation is a product of integers $<Q$. The analogous assertion for $\mathcal I$ through $Q-1$ follows from $P=U^{137}A(X)$, $X=z^4R(z^4)^2$; even the last needed $R_k$ has $k\le(Q-1)/4-1$. The factor $U^{274Q}$ agrees with 1 modulo $Q$ through order $Q-2$, and its degree-$Q-1$ coefficient multiplies $\Phi(0)=0$.

For the true residue take the integral parameter $\tau=-x_E/y_E=z+O(z^5)$. The expression $z(\tau)/\tau$ has integral coefficients up to degree $Q-2$, by integrating the Néron differential with denominators at most $Q-1$. Therefore $(\tau/z)^Q\equiv1$ through degree $Q-2$; any next coefficient drops out of the residue since $\Phi(0)=0$. Also $\rho=\tau^{-1}(1-X)^{-69}$. These identities give $\operatorname{Res}_O(\Phi\rho^Q\omega)=-8i_0J$. The differential is regular at $T_0$ and has no other possible poles than $O,T_+,T_-$. Since $[i]^*\rho=-i\rho,\ [i]^*\Phi=\Phi,\ [i]^*\omega=i\omega$ and $Q\equiv1\bmod4$, it is invariant under $[i]$, which interchanges $T_+,T_-$. The residue theorem gives the displayed formula.



Here is a coefficient-level way to justify the change from the flat parameter without assuming integrality of its unknown top coefficient. For $1\le k\le Q-2$,
$$
 [\tau^{Q-1}]z(\tau)^kz'(\tau)
    =\frac{Q}{k+1}[\tau^Q]z(\tau)^{k+1}\equiv0\pmod Q.
$$
The expression on the right uses only coefficients of $z$ through degree $Q-1$, all integral. For $k=Q-1$ the coefficient is one. The only dangerous case is $k=0$, and it has coefficient $\Phi(O)=0$. Thus no unproved integrality at degree $Q$ is used.

## Which part of the full mixed norm is marked

On the R148 fibre $T=g(X(\alpha z))$ put $Y=X(\beta z)$. At $z=T_+$ both $X$-values are 1, since both multipliers are odd. The $34$ inverse $f$-branches above 4 are unramified and finite. Exactly one of these distinct inverse branches has $Y=1$, since $f(1)=g(1)=4$ and the first map is unramified there, as certified in R148. Thus precisely one factor $Y-y_j(T)$ of the actual norm vanishes here, with all other factors units. The factors outside the full norm, including the normalized theta factors, are units here: $B_\lambda(1)\ne0$ for these odd multipliers, and $32/\delta\ne4$. The difference is not identically zero. Unequal $N\alpha,N\beta$ give unequal map degrees. If they are equal they are both $Q$; being nonzero under the same reduction, $\alpha,\beta$ are associates of the same Gaussian prime. Then $X(\alpha z)=X(\beta z)$ and $f\ne g$.

When additionally $(482/Q)=-1$, the local order of this vanishing is exactly two for every original label. If $[\lambda]T_+=T_{s_\lambda}$, the expansion of the two quotient coordinates is $X([\lambda](T_++t))=1-4s_\lambda\lambda_0^2t^2+O(t^4)$. Equality of the quadratic terms in the equation $f(Y)=g(X)$ would force $(\beta_0/\alpha_0)^2=(s_\alpha/s_\beta)(19+11i_0)^2/482$, a nonsquare because $-1$ is a square. All fixed bad primes in the branch and unit computations are excluded. This quadratic contact supplies a uniform local nonzero term in the actual source.

The residue still uses the higher jet on that same source. In an integral parameter $t$ at $T_+$, the Laurent series of $\rho^Q$ has only $Q$-divisible exponents. Consequently the residue tests coefficients $[t^{kQ-1}]\Phi\,\omega/dt$, $1\le k\le137$, with the weights of the actual Laurent series. Equivalently it is the $Q$-th power of $\operatorname{Res}_{T_+}\rho\,\mathrm C(\Phi\omega)$ for the absolute Cartier operator. In particular the nonzero quadratic contact contributes zero directly to the coefficient test when $Q>3$.


## An exact Hasse coefficient on the quotient line

This same marked residue can be written without choosing an elliptic local parameter. Put
$$
 n=(Q-1)/4,\qquad d=(137Q-1)/2.
$$
The divisor computation gives the exact identity
$$
 \rho^2=x_E(1-X)^{-137}.
$$
Since $dX=-2x_E^{-3}dx_E$, it follows that
$$
 \Phi\rho^Q\omega
   =\frac14\Phi(X)X^{-n-1}(1-X)^{-d-1}\,dX. \tag{1}
$$
The map $X:E\longrightarrow\mathbf P^1$ has ramification degree2 at each of $T_\pm$ above $X=1$. Taking the residue in (1), with $t=X-1$, therefore gives
$$
 \boxed{\quad
 8i_0J=(-1)^{d+1}
       [t^d]\bigl(\Phi(1+t)(1+t)^{-n-1}\bigr).
 \quad} \tag{2}
$$
All of $\Phi$, including the units from the other33 inverse branches and the normalized original theta factors, remains in (2). It is not replaced by the distinguished factor alone.

For an exact independent check of this marked formula, the [certificate](../scripts/r151-single-marked-residue-certificate.py) uses $Q=73$, $i_0=27$, $\alpha=5$, $\beta=11$. These come from the norm73 integral pair $(u,v)=(8,3)$ by multiplication by $1+j$ and give the actual label $\beta/\alpha=46$. The program reconstructs $A,B,C$ from the original R136 integer constructor, builds the odd division polynomials for5 and11, and composes the entire two terms of $\Phi$ at $X=1+t$. It obtains
$$
 \deg\Phi=5000,\qquad
 ([t^0]\Phi(1+t),[t^1]\Phi(1+t))=(0,18),
$$
$$
 [t^{5000}]\Phi(1+t)(1+t)^{-19}=70,\qquad
 \operatorname{Res}_{T_+}=38,\qquad J=-1
       \quad\text{in }\mathbf F_{73}.
$$
The coefficient is evaluated directly from the marked polynomial using Lucas's binomial rule, rather than from the residue at $O$. The author also checked the original flat coefficient independently. The root executed the complete marked-polynomial certificate with its input regenerated from R136; the values above all passed. The global reviewer independently checked the proof, including the odd Gaussian lift, the good-reduction theta factors, the top-coefficient integrality issue and the residue sign.

The theorem transfers each actual original angle to one specified marked fibre. The nonzero quadratic contact, and this one finite calibration, do not prove that the high Cartier coefficient is nonzero for all labels or for infinitely many study primes. The complete original multiplicative-angle comparison remains open.
