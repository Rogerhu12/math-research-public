# The two native Miller values and the odd Heegner lattice branch

Keep $E=389\mathrm a1$, $K=\mathbf Q(\delta)$, $\delta^2=-7$, $P_1=(0,0)$ and $P_2=(1,0)$. The [uniform first-derivative formula](2026-12-07-one-fixed-semiabelian-formula-for-all-first-heegner-conductors-and-depths.md) contains two fixed semiabelian points and the original unknown scalar. We calculate the two point reductions by rational functions on the given elliptic model and compare their nonvanishing with the norm assertion of [R232](../results/R232-negative-rank-one-regular-lattice-and-faithful-auxiliary-moments.md).

Let
$$
 A=\left(-16/7,(-49+51\delta)/98\right),\qquad B=-A=\bar A .
$$
The curve equation follows by substituting $(2y+1)^2=4x^3+4x^2-8x+1$. This is a nontorsion anti-invariant point. At the good prime over $7$ it reduces to the identity since its $x$ has negative valuation; its formal subgroup is pro-$7$. At the split prime $11$, point counting gives $\#E(\mathbf F_{11})=16$, so there is no nonzero $7$-torsion in $E(K)$. For example the respective numbers of affine $y$ at $x=0,\ldots,10$ are obtained from the quadratic $y^2+y=x^3+x^2-2x$. R232 permits any fixed nontorsion negative point, with its finite saturation exceptions removed. Fix its sign by taking the negative point on the dual elliptic curve to be the line bundle $\mathcal O_E((A)-(O))$, transported to $E$ by the polarization used for the Weil pairing. On reversing this choice both linear height readings and the signed normalization of $\mu_p$ change sign.

Put $\pi_2=(1+\delta)/2$, $\pi_{23}=4+\delta$ and
$$
      c_1=(\pi_2/\bar\pi_2)^4,\qquad c_2=\pi_{23}/\bar\pi_{23}.
$$
For an inert good $d\nmid 3\cdot7\cdot17\cdot389$, put $N=d+1$, $m=N-a_d$, as before. Choose a function $f_{m,i}\in\mathbf F_d(E)^\times$ with divisor $m[P_i]-m[O]$; it exists since $mP_i=O$ and is unique up to scalar. The norm-one elements
$$
                 T_i(d)=c_i^{\,m}\frac{f_{m,i}(B)}{f_{m,i}(A)}
                         \quad\bmod d
\tag{1}
$$
are well-defined, since the evaluating points are distinct from the divisor support at these primes. In the orientation of the boundary character $[B]-[A]$, for every good study prime $p$ and $q=p^j\mid N$ the coefficients $C(t_i)$ in the uniform theorem equal $C(T_i(d))$. Thus (1) can be inserted in the formula for the actual unsquared $v_d$ at every such depth, using the same $\mu_p$. In particular a common nontrivial $p$-part is not assumed for the reductions.

## The modulus and the integral correction

Let $J$ be the generalized Jacobian of $E$ with reduced modulus $A+B$. Its torus splits over $K$. A point can be written as a degree-zero line bundle $L$ with a gluing isomorphism $L_A\to L_B$. The boundary character is $[B]-[A]$: if a divisor is $\operatorname{div}f$ and its support is disjoint from the marks, the canonical section gives the torus coordinate $f(B)/f(A)$. Equivalently, a pair of boundary scalars is evaluated at the divisor $[B]-[A]$. The dual lattice generator maps to the divisor class $[B]-[A]=-2([A]-[O])$. This is the 1-motive description of the reduced generalized Jacobian, or follows from the torsor of nonzero elements of $L_B\otimes L_A^{-1}$ along the normalized Poincaré bundle. The dual of $\mathbf Z(\eta)\to E^\vee$ with value minus twice the chosen negative point is therefore $J$. There is a map of extensions $G\to J$ inducing the identity on $E$ and squaring on the torus, by pushout or by duality. [Russell, *Albanese varieties with modulus over a perfect field*, Theorems 3.24–3.25](https://msp.org/ant/2013/7-4/p04.xhtml)

Let $S_i$ be the rational point of $J$ represented by $[P_i]-[O]$, using the canonical section of the divisor line bundle on the two marks. At a split place where the marks remain distinct smooth sections, the valuation of this gluing relative to the integral line bundles is
$$
 I_v(B,P_i-O)-I_v(A,P_i-O).
\tag{2}
$$
Indeed in integral frames the section at a mark has valuation its intersection multiplicity; the gluing maps the value at $A$ to the value at $B$. This also applies at $389$: the minimal regular model has irreducible nodal fiber, $\operatorname{Pic}^0$ is its connected Néron model, and all four sections lie in the smooth locus with disjoint supports for this evaluation. The gluing of line bundles there gives the integral Poincaré extension (uniqueness on the identity components). No split place has $A=B$ in the residue field: their affine ordinates differ by $51\delta/49$, and the possible exceptional primes $3,7,17$ are inert or ramified. Only $7$ can identify $A$ with $O$.

At the prime $(\pi_2)$ one has $\delta\equiv-1\bmod4$, so $A$ has ordinate $0\bmod2$. The difference $x(A)-x(P_1)=-16/7$ has valuation four. The projection $x$ is étale there since $2y+1$ is a unit, so $I_{\pi_2}(A,P_1)=4$, with $B$ disjoint. At $(\pi_{23})$, $\delta\equiv-4\bmod23$, so $A$ has ordinate $0\bmod23$. Now $x(A)-x(P_2)=-23/7$ has valuation one and $2y+1$ is again a unit. The conjugate primes interchange $A,B$. These computations exhaust (2) at the split places: any other intersection with $P_i$ would require the indicated rational $x$-difference to vanish there. Hence the rational points $\nu_i=S_i+c_i$ (addition in $J$) are integral at all split places in the specified extension.

The image of the canonical $Q_i$ of the uniform formula lies above $2P_i$ and is integral at every split place (the map of the two Poincaré extensions extends there). Its difference with $2\nu_i$ is a rational point of the norm-one torus. Its valuation is zero at split places by construction and at inert or ramified places by the norm-one condition. Thus it belongs to $\mathcal O_K^\times=\{\pm1\}$. After good reduction and multiplication by $m$, this sign is invisible at every odd $q$. Since the map $G\to J$ squares on the torus,
$$
             2C(t_i)=2C([m]\overline{\nu_i}) .
$$
The boundary evaluation at $\operatorname{div} f_{m,i}$ gives (1) after cancelling the unit $2$. All constants in (1) are fixed before choosing the auxiliary or the study prime.

## A restriction on the actual first norm lattice

Suppose $p\mid d+1$, $p\nmid a_d$ and work at $q=p$. If either $C(T_i(d))$ is nonzero, then $P_-$ is **not** a global point norm modulo $p$ from the degree-$p$ ring-class subfield $F/K$ of $K[d]$. More generally $h_d(P_i,P_-)\ne0$ prevents either of those two point arguments from being a global norm modulo $p$.

Indeed the defining height uses the dual-number character of $F/K$. If the second argument is a norm modulo $p$, its global point preimage in $E(F)/p$ gives a global minus lift by Shapiro. It is induced finite at every place also for the full field $K[d]$: locally one can first lift the upstairs finite point by the norm from $K[d]$ to $F$, since this extra degree is prime to $p$ when $p\parallel N$, and more generally by unramified connected-fiber norms away from $d$ and the absence of residue $p$-torsion at $d$. The character on the latter extension is zero, so transitivity gives the desired dual-number class. The sum in the height is then a global sum of invariants and vanishes. For a first-argument norm one chooses the global induced finite plus lift instead and obtains zero at each place by local finite orthogonality. The regular-prime formula and (1) prove the claim.

In particular consider an actual degree-$p$ input also satisfying the hypotheses of R232, with its rank-one cyclotomic lattice $A_0$ and exponent $a_{\mathrm{lat}}$ for the full Heegner point in that lattice. R232 (6) proves that $a_{\mathrm{lat}}$ odd implies $P_-$ is a point norm in the completed lattice and hence modulo $p$. Whenever one of the two values (1) survives the indicated character, the exponent $a_{\mathrm{lat}}$ must therefore be even. This conclusion uses an actual norm in R232. It does not distinguish $a_{\mathrm{lat}}=0$ from the positive even exponents or establish $\mu_p\ne0$.