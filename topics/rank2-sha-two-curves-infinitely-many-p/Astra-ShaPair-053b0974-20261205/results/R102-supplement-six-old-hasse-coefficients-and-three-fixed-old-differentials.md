# Six coefficient positions for the common supersingular angular weight

**Proved intermediate result.** The infinitude target remains open.

Use the four-digit CM torsion formula and its finite-flat Cartier reduction. We give the precise local implication of the latter, including the remaining old Taylor data. Write $k=\overline{\mathbf F}_p,\ m=p^2-1,\ G_2=E_1[p^2]=\ker F^4$, and use invariant differential $\omega=dx/(2y_E)$. All sufficiently large inert $p$ are allowed. On $G_2$ put $q(T)=e_{p^2}(T,[i]T)$. The normalized reduced complete old sum in that formula is a fixed nonzero scalar times
$$
 [y^{p^4-1}]\,S(q-1)\,J_d/\!dy,\qquad
 S(W)=\sum_{B\in(\mathbf Z/p^2)^\times}(c-J_1(B))^2(1+W)^B,\quad
 c=J_1(-1/2).
 \tag{1}
$$
Here $J_d$ is the reduction of the fixed old differential specified below, up to the explicit old Frobenius scalar. The common angle in (1) follows from $N_d=2F_d^2$ and $B'=-F_d^2/(N_da)=-1/(2a)$; $J_1(a)=c-J_1(B')$. Tame invariance includes $B'\mapsto-B'$ and hence removes the cosine average on this special fibre. The initial relative Cartier takes the coefficient convention at the origin; one may use absolute Cartier after taking the corresponding residue-field Frobenius powers.

Choose a formal parameter $y$ with $dy=\omega$ and $y([\lambda]T)=\lambda y(T)$ for $\lambda\in\mu_m\subset\mathcal O_{\mathbf Q_{p^2}}^\times$. Indeed $C\omega=0$ makes all forbidden $p-1\bmod p$ coefficients vanish in any formal parameter, so integration in $k[[t]]$ gives a primitive. Its first tame projection has derivative $\omega$. One can choose the parameter integral over $\mathbf F_p$ by starting there and summing the Galois-stable idempotent. All formulas below hold for each such choice; a change $y\mapsto y+a y^{p^2}+\cdots$ allowed by the two properties changes the separate entries and weights together. The extracted coefficient is intrinsically the value at the origin of the fourfold relative Cartier operation, using the same tangent framing ($dy=\omega$).

## The two local expansions

Work in $k[W]/W^{p^2}$. For $B=b+pt$, $1\le b<p,\ 0\le t<p$, put $b^* = b(c+q_p(b))$, $q_p(b)=(b^{p-1}-1)/p\bmod p$. Since $J_1(B)=t/b-q_p(b)$, summing by $t$ gives exactly
$$
 S(W)=\sum_{b=1}^{p-1}\frac{(1+W)^b}{b^2}
 [2(1+W^p)^2 W^{p(p-3)}
 +(2b^*-1)(1+W^p)W^{p(p-2)}
 +(b^*)^2W^{p(p-1)}].
$$
This is the sum of $(t-b^*)^2X^t$ via the operator $(X\partial_X-b^*)^2$ on $(X-1)^{p-1}$ at $X=1+W^p$. The first nonzero term has degree $(p-1)(p-2)$ and coefficient $-1$, since $\sum b^{-2}\binom b j=0$ for $j=0,1$ and equals $-1/2$ for $j=2$. To linearize the tame action on the multiplicative group take $u(W)=(p-1)^{-1}\sum_{\delta\in\mu_{p-1}}\delta^{-1}((1+W)^\delta-1)$, using its well-defined reductions on $\mu_{p^2}$. Then $u'(0)=1$, and invariance under this tame action gives
$$
 S=\sum_{r=p-2}^{p+1}s_r u^{(p-1)r},\qquad s_{p-2}=-1.                \tag{2}
$$
All four coefficients in (2) come from the displayed finite polynomial.

In $k[[y]]/y^{p^4}$ one has
$$
 U=u(q-1)=\kappa y^{p(p+1)} M(v),\quad v=y^m,\quad \kappa\ne0,\quad M(0)=1,
 \qquad d\log q=\kappa_1 y^{p^3}dy,\quad \kappa_1\ne0.                  \tag{3}
$$
For the differential, differentiate $q(T+S)=q(T)q(S)e(T,[2i]S)$ in $S$ at zero; $q(-T)=q(T)$. The resulting logarithmic derivative divided by $\omega$ is a nonzero primitive in $\mathcal O(G_2)$, by perfect Cartier duality on the nonzero tangent direction $[2i]$. The space of primitives has dimension one, dual to the tangent space of the dual elliptic kernel. A generator factors through $F^3:G_2\to E^{(p^3)}[F]\simeq\alpha_p$; its terms are powers $y^{a p^3}$, $1\le a<p$. The tame identity $q([\lambda]T)=q(T)^{N\lambda}$ and $d[\lambda]y=\lambda dy$ impose $a p^3\equiv p\bmod m$, thus $a=1$. The same proof at level one gives $d\log q_1=\kappa_{1,1}y^pdy$. The tame-linearization there has possible exponents $p+1\bmod m$; this differential shows its first exponent is $p+1$. Now $q^p=q_1([p]T)$ and $[p]$ has initial degree $p^2$, so $q-1$ has initial degree $p(p+1)$. Tame equivariance gives the first formula of (3).

Write $du/d\log(1+W)=G(u^{p-1})$; it is tame invariant and $G(0)=1$. Equations (3) give, through the required degrees,
$$
 vM'(v)=c_2 v^{p-1}G(\kappa^{p-1}v^p M(v)^{p-1}),\qquad c_2\ne0 .
$$
Coefficient comparison first proves $M=1+O(v^{p-1})$. It then gives
$$
 M=1+A v^{p-1}+B v^p+C v^{2p-1}+D v^{2p}+O(v^{2p+2}),\qquad A\ne0.
 \tag{4}
$$
The derivative leaves the coefficients of $v^p,v^{2p}$ free in this equation. The possible $v^{2p+1}$ coefficient is zero. These truncated differentiations are valid inside $G_2$, because all exponents used in (4) and their translates by the initial degree lie strictly below $p^4$.

## The common five old entries

Set $F_{d,j}=[y^{jm}]J_d/dy$. In (1), $p^4-1=m(p^2+1)$. For $r=p-2+e$, the unused degree in the variable $v$ is $2p+1-pe$; only $e=0,1,2$ contribute. Through those lengths the additional factors $M^{(p-1)r}$ are $M^2,M,1$, respectively. Equations (2)–(4) give the six-term expression, in the order $j=2p+1,p+2,p+1,3,2,1$,
$$
 \begin{split}
 &s_{p-2}\kappa^{(p-1)(p-2)}
 (F_{d,2p+1}+2A F_{d,p+2}+2B F_{d,p+1}
      + A^2 F_{d,3}+(2C+2AB)F_{d,2}+(2D+B^2)F_{d,1})\\
 &+s_{p-1}\kappa^{(p-1)^2}(F_{d,p+1}+A F_{d,2}+B F_{d,1})
       +s_p\kappa^{p(p-1)}F_{d,1}.                                       \tag{5}
 \end{split}
$$
The same six coefficients apply to both actual curves in the same coordinate. In particular the coefficient of $F_{d,2p+1}$ is nonzero.

For the old form let $Q_b=\Omega b/F_d$ and let $L_Q=F_d^{-1}d\log f_Q$, where $\mathrm{div}(f_Q)=F_d([-Q]-[O])$. The differential is unchanged by the choice of the constant multiplying $f_Q$. Its uniformization is $(\zeta(z+Q)-\zeta(z)-\pi\bar Q/\mathrm{area}(\Lambda))dz$: multiplying by $F_d$ gives logarithmic periods in $2\pi i\mathbf Z$ by the Legendre relation. The fixed old differential is
$$
                 J_d=-\sum_{(b,F_d)=1}\overline{\varepsilon_d(b)} L_{Q_b}.
 \tag{6}
$$
Here and subsequently $b$ runs modulo $F_d\mathcal O$. To recover the precise first Cartier normalization, let $\mathrm{Fr}_p Q_1=[u_p]Q_1$, where $u_p\bar u_p=-p\bmod F_d$. Since $\mathrm{Fr}_p [i]=[-i]\mathrm{Fr}_p$, it takes $Q_b$ to $Q_{u_p\bar b}$. Initial old weights are $\varepsilon_d(b)=\bar\varepsilon_d(b)^p$; replacing the translated zeta-addition by $L_Q$ adds the holomorphic term $\sum\varepsilon_d(b)U(Q_b)\omega=0$ by the Gaussian unit $i$. Relative Cartier sends each $L_Q$ to $L_{\mathrm{Fr}_p Q}$, leaving input scalar weights under the linear convention. Reindexing gives exactly $\varepsilon_d(u_p)J_d$. Absolute Cartier fixes $d\log$ and conjugates Gaussian coefficients, so $C_{\rm abs}^2 J_d=J_d$. Its constant coefficient at the origin is $-\sum\bar\varepsilon_d(b)U(Q_b)=0$ by the fixed heat-kernel formula at modulus one and $L(E_d,1)=0$. Hence $F_{d,1}=([y^0]C_{\rm abs}^2J_d/dy)^{p^2}=0$. This leaves five potentially nonzero old entries in (5).

For $j=up+v_0$ in that list ($0\le u\le2,1\le v_0\le3$), the twice-iterated Cartier coefficient identity gives
$$
 F_{d,j}
 =\left([y^{j-1}]\, C_{\rm abs}\!\left(y^u
 C_{\rm abs}(y^{v_0-1}J_d)\right)/dy\right)^{p^2}.
 \tag{7}
$$
Indeed multiplying by $y^{j-1}$ changes the target coefficient index to $jp^2-1$, and $y^{j-1}=y^{up}y^{v_0-1}$. Both Cartier products in (7) are local until an algebraic representative is supplied.

One possible choice fixing all formal coordinate freedom is the strict isomorphism to the Lubin–Tate group for uniformizer $-p$ and logarithm $L(y)=\sum_{k\ge0}(-p)^{-k}y^{p^{2k}}$. Such a strict isomorphism exists because $[-p]$ on the source formal group has reduction $\mathrm{Fr}^2$ in the parameter $-x/y_E$ over $\mathbf F_p$, with derivative $-p$. The displayed Honda logarithm defines the Lubin–Tate group for the same uniformizer (the functional-equation construction); its derivative reduces to one. If $J_d(z)=\sum b_{d,n}z^n dz$ in the flat parameter, then for every entry of (5)
$$
 F_{d,j}=\operatorname{red}_p\sum_{a=0}^j
 b_{d,am}(-p)^{-(j-a)}
 \left[\binom{am}{j-a}+p^2\binom{am}{j-a-1}\right].
 \tag{8}
$$
This is the coefficient in $J_d(L(y))L'(y)$, as degrees are below $p^4$. Integrality follows for the entire expression, without asserting termwise integrality. For positive $4\mid n$, the fixed Taylor coefficient $b_{d,n}$ is $-4(F_d/\Omega)^{n+1}L(n+1,\bar\psi_d^{\,n+1})$, by the absolutely convergent old lattice series and the sign of the $n$th zeta derivative. The fixed complex values are nonzero; (8) concerns their particular arithmetic combination after reduction.

## A global primitive with one pole and three fixed old differentials

The local products in (7) admit a further common geometric reduction. Put $P_0=(0,0)$ on $E_1$ and use $Y_E$ for its Weierstrass ordinate. In characteristic $p$ take the polynomial $B_0(x)$ with
$$
 B_0'(x)=(x^3-x)^{(p-1)/2},\qquad B_0(1)=0
$$
obtained by integrating each monomial (with zero $x^p$ term). The integrand has only odd powers, has degree below $2p-1$, and its $x^{p-1}$ term is zero. Consequently $B_0$ is even and vanishes at both $1,-1$ to order at least $(p+1)/2$: in Taylor expansion, positive exponents below $(p+1)/2$ have invertible derivatives. Let
$$
             A_p(P)=B_0(x)/(2Y_E^p).
$$
It has $dA_p=\omega,\ A_p(O)=0,\ [i]^*A_p=iA_p$, and precisely one pole of order $p$, at $P_0$. Indeed the numerator has degree $(3p-1)/2$ so the function has order one at $O$. At either half-period $x=\pm1$ the apparent pole cancels. At $P_0$ the numerator must be nonzero, since otherwise the derivative calculation would give a nonconstant global function with no poles. Define $c_p\in\mathbf F_p^\times$ as its pole coefficient with respect to an invariant-tangent parameter at $P_0$.

For each fixed old point $Q$, the following are identities in the function field, respectively its old residue field:
$$
 A_p(P+Q)-A_p(P)=c_p\bigl(L_Q(P-P_0)/\omega\bigr)^p,\qquad
 A_p(Q)=c_p\,U(Q-P_0)^p.                                                  \tag{9}
$$
Indeed the first difference has zero differential and therefore is a $p$-th power over the perfect ground field. It has poles only at $P_0-Q,P_0$, of leading coefficients $c_p,-c_p$. At these points $L_Q(P-P_0)/\omega$ has simple-pole coefficients $+1,-1$. Subtraction leaves a constant: all intermediate polar orders are excluded by the $p$-th power property. Summing over the full cyclic orbit of $Q$ kills the difference and also the sum of the logarithmic kernels, by telescoping their translated zeta functions and applying the quasi-period formula. The order of $Q$ is invertible, so the constant is zero. Evaluate at $O$, using $U(-P_0)=0$. The identities use $Q\ne P_0,O$, as holds for all the old labels here.

Put
$$
 J_{d,a}=-\sum_b\varepsilon_d(b)\,U(-Q_b-P_0)^a L_{Q_b},\quad 0\le a\le2.
$$
These are three fixed characteristic-zero old differentials, reduced at $p$; the tame $U$-values are algebraic by the division-function formula in the four-digit calibration. The sums of their residue weights vanish by the $i^{-(a+1)}$ symmetry. For absolute Cartier one has
$$
 C_{\rm abs}(A_p^a J_d)=c_p^a J_{d,a}+
       {\bf1}_{a=2}\lambda_{d,p}\omega.                                  \tag{10}
$$
At $-Q_b$ this follows by taking the $p$-th root of the residue and using (9); all old pole orders are at most one. At $P_0$ the source has pole order at most $ap$, so the image has order at most $a$. Its $i$-character is $i^{-a-1}$. A simple-pole term at this fixed point would have character 1 and a double-pole term character $-i$, which excludes all possible poles there for $a=1,2$. Thus the remaining difference is holomorphic; $\omega$ has character $i$, allowing only the indicated $a=2$ correction.

Finally write $h^p=y-A_p$ in the formal ring over $k$, possible since both derivatives equal $\omega$ and both functions vanish at $O$. Equations (7) and (10) imply
$$
 F_{d,j}=
 \left([y^{j-1}]\sum_{a=0}^{v_0-1}\binom{v_0-1}a c_p^a
 C_{\rm abs}\!\left(y^u h^{v_0-1-a}J_{d,a}\right)/dy\right)^{p^2}.
 \tag{11}
$$
The potential holomorphic term would occur only for $v_0=3,\ j=3,\ u=0$, and the second Cartier operation kills it because $E_1$ is supersingular. This exhibits the same three fixed old sections per curve, the same universal local series $y,h$ on both rows, and final extraction at degree at most $2p$. It retains one Cartier application on the indicated local product, so evaluating the last displayed coefficients naively can still require its order-$O(p^2)$ jet. Neither a fixed-rank recurrence uniform in $p$ nor a horizontal unit follows from this reduction.

### Earlier high-weight comparison

For the original 137 row and $p\equiv3\pmod8$, the preceding full Steinberg comparison already takes the plus second coefficient to weight $p+1$. A divided square on the conductor-$137p$ paths gives it as a combination of two critical values with one signed period, with a strictly positive characteristic-zero numerator on $(137/p)=1$. The present four-digit construction keeps each additive cusp separately and transports both original rows, for all sufficiently large inert primes, to the full height-two torsion scheme and the common angular functional. See [the earlier two-critical-value formula and its proof](https://github.com/Rogerhu12/math-research-public/blob/2b8e64a4ef38d294786f79d7478f30664b5b6cb0/topics/rank2-sha-infinitely-many-p/results/R1082-two-critical-values-on-one-supersingular-gaussian-eigenform-detect-the-original-plus-quadratic-coefficient.md).


### Nearby fixed half-period calculation

The same fixed rational point $T_0=(0,0)$ is used in [GPT-ShaPair-3dda4007 R1](https://github.com/Rogerhu12/math-research-public/blob/28d284355086d56ed301bc5c44561069fa3e90e0/topics/rank2-sha-two-curves-infinitely-many-p/GPT-ShaPair-3dda4007-20261206/results/R1-translation-removes-cartier-holomorphic-ambiguity.md) to remove the holomorphic ambiguity of the odd ordinary R41 resonances. That proof includes all fixed $k$ and the exact $k=3$ shifted coefficient. Its two-torsion symmetry mechanism is prior work. The present calculation concerns the complete supersingular norm pairing, the original additive cusp words, and their particular old differentials; it does not turn the earlier shifted index into the original prime-index test.


The exact input scalars and finite-flat trace are fixed in [the four-digit calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md) and [the complete Cartier trace](R102-supplement-the-height-two-cartier-trace-of-the-complete-norm-chirp.md).
