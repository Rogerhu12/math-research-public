# Precision two on the first higher transverse layer

Let $p>37$, $q=p^2$, $k=\mathbf F_q$, $W=\mathbf Z_{p^2}$, $e=q-1$, $Q=q$, $e_2=eQ$ and $s=(q+p)Q=e_2+(p+1)Q$. Let $E/\mathbf Z_p$ be a good supersingular short equation with parameter $t=-x/y$ and differential $\omega=dx/(2y)$. Use $P$ of order $p^2$, $P_1=pP$, and labels
$$
                    X=[m]P+R,\qquad R\in E[p].
$$
By [the transverse precision theorem, §1](R2119-one-fewer-lifting-digit-for-all-transverse-point-field-symbols.md), the local field $L=\mathbf Q_{p^2}(E[p^2])$ has uniformizer $\pi=t(P)$, with $v_L(p)=e_2$. The $p$-Hilbert symbol is measured with respect to a primitive $\zeta_p$.

**Theorem (proved).** For any two short lifts of the same framed special curve agreeing modulo $p^2$, the $p$-Hilbert symbols of all pairs of multiplicative ratios of differences of coordinates of the indicated labels are identical, with the correspondence of labels below. As usual the inputs of coordinate differences are nonidentity and each difference is nonzero. This applies also to the functions $\Delta/(x(X)-x(2X))^6$. In particular there is no new digit at precision $p^3$ on this layer.

## 1. A Cartier calculation

On a short equation over $W$ write $z=\int\omega$, $x=x(z)$ and $\zeta'=-x$ with $\zeta(z)=z^{-1}+O(z^3)$. For a nonzero signed integer $m$ prime to $p$, set
$$
                  H_m(P)=\zeta(mz)-m\zeta(z).
$$
These are rational functions by the zeta addition formula, integral as functions on the good model away from $E[m]$. A bar on them is implicit on the special fibre. We need
$$
           \boxed{\quad [t^{q-1}]\big(H_m H_l\,\omega/dt\big)=0
                             \quad(p\nmid ml).\quad}                \tag{1}
$$
This is a statement about the geometric expansion at $O$ on a supersingular special curve with $q$-Frobenius $[-p]$.

Here are details, including the simple poles of the product. For torsion $R\ne O$ of order dividing $N$ prime to $p$, write
$$
                    b(R)=\zeta(z_R)-\eta(N z_R)/N
$$
on a complex lattice, where $\eta(\lambda)$ is the quasi-period of $\zeta$ for a period $\lambda$. Set $b(O)=0$. The expression is independent of $N$ and the representative. It is algebraic in the sense of an elliptic curve with differential and a torsion point. In fact the constant term of $H_N$ at $R$, in the translated short parameter, is $-N b(R)$ by the addition law. This also proves integrality in the good model. To justify this without reducing analytic functions, $H_N$ is a sum of the rational chord slopes for multiplication up to $N$. Each has integral generic reduction, since multiplication by consecutive positive integers induces distinct maps up to sign on the special curve, with the doubling step taken by the tangent. The only horizontal poles of $H_N$ are simple poles on $E[N]$. Normality and finite étaleness of that divisor therefore give the assertion at all its sections. The same argument applies to $H_m$, and its constant term at $R$ is
$$
                      b(mR)-m b(R)
$$
whether $mR=O$ or not. Its residue after multiplication by $\omega$ at a nonzero point of $E[m]$ is $1/m$, zero at every other nonzero point.

Use a common $N$ divisible by $|m|,|l|$, prime to $p$. Let $c_R$ be the residue at $R$ of $H_m H_l\omega$. At a nonzero $R$ it is the sum of the residue of one factor times the constant of the other, in the preceding convention. In particular it is a linear combination of the weight-one functions $b(S)$ with rational $p$-integral coefficients. At $O$ the residue is zero by parity.

For nonzero $R\in E[N]$ take the logarithmic differential $\rho_R=d\log f_R/N$ with $\operatorname{div}(f_R)=N[R]-N[O]$. It has simple residues $1,-1$, and its constant coefficient in the expansion at $O$ is $-b(R)$. For example the logarithmic differential in complex coordinates is
$$
        \left(\zeta(z-z_R)-\zeta(z)+\eta(N z_R)/N\right)dz .
$$
Indeed the $N$th power of the sigma quotient times $\exp(\eta(Nz_R)z)$ is periodic by the Legendre relation. All these formulas specialize since one may normalize $f_R$ by a constant to have no vertical divisor, and $N$ is a unit. Identities of algebraic Laurent coefficients can equally be verified over a finitely generated field of characteristic zero embedded in $\mathbf C$.

Let $\mathcal C$ be the absolute Cartier operator. Subtracting the second-order parts of $H_m H_l\omega$ by multiples of $x(P-R)\omega$ and the remaining simple parts by $c_R\rho_R$ leaves a regular differential. The constant differential is killed by $\mathcal C$ and the second-order differentials are killed by $\mathcal C^2$, since $\mathcal C(x\omega)$ is regular and translation commutes with Cartier. Each $\rho_R$ is fixed by Cartier. Consequently the left side of (1), the $q$th power of the constant coefficient of $\mathcal C^2(H_m H_l\omega)$, is
$$
                   -\sum_{R\ne O} c_R b(R)^q
                       =-\sum_{R\ne O} c_R b([-p]R).               \tag{2}
$$
The last equality uses the $q$-Frobenius and the rational definition of $b$ in the chosen frame.

In characteristic zero the last sum in (2) vanishes identically. On the lattice $\mathbf Z+\tau\mathbf Z$ it is a holomorphic modular form of weight two for the full group, by the weight-one rule of $b$, since the sum includes the whole torsion set. For holomorphy at infinity write $z_R=(r+s_0\tau)/N$ with $0\le s_0<N$. With $Q_\tau=e^{2\pi i\tau}$ the Fourier expansion is
$$
 b(R)=\pi\cot(\pi z_R)+4\pi\sum_{j\ge1}
      \frac{Q_\tau^j}{1-Q_\tau^j}\sin(2\pi j z_R)+2\pi i s_0/N .
$$
This follows by logarithmic differentiation of the Jacobi product and the Legendre relation. It is bounded at infinity for every nonzero torsion point, including $s_0=0$. Thus the sum vanishes since there are no level-one forms of weight two. Reducing the identity with the indicated integral coefficients proves (1).

## 2. Comparing two uniformizers

Put $M_E(T)=[p]_E(T)$,
$$
    A_E(T)=\frac{M_E(T)+T^q}{pT}\in1+T^4\mathbf Z_p[[T]],\qquad
    U_E(T)=T A_E(T)^{-1/e}.
$$
Thus $\lambda=U_E(t(P_1))$ satisfies $\lambda^e=p$. Label the first torsion by $R_u$ such that $t(R_u)=U_E^{-1}([u]\lambda)$ for $u\in k$, where $[u]$ is its Teichmüller lift. The labelling is additive. For the second equation $E'$ use the same $\lambda$ and any $P'$ with $pP'=R'_1$, using the corresponding $U_{E'}$. Compare labels using the same $m,u$ on the two sides. Changing the choice of $P'$ with $pP'$ fixed is a Galois action trivial on all the offsets and on $\mu_p$, so the identification is immaterial for the symbols. We write $\pi'=t'(P')$, using the normalized valuation of its field interchangeably with that of $L$.

We recall the part of the explicit reciprocity formula used in [the complete local symbol theorem](R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md), from S. V. Vostokov, [*Explicit formulas for the Hilbert symbol* (2000), §8.1.1](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94). For Laurent series of the form $B=T^m b(T)$ with $b\in W[[T]]^\times$ put
$$
    l(B)=p^{-1}\log\big(B(T)^p/B^\varphi(T^p)\big),
$$
where $\varphi$ is the Witt Frobenius. For two such lifts $B,C$ of nonzero field elements, the exponent of the $p$-Hilbert symbol is, up to a fixed sign, the residue-field trace of the residue of
$$
        \frac{l(C)\,d\log B-p^{-1} l(B)\,d\log C^\varphi(T^p)}
                    {Z(T)^p-1}\pmod p,                              \tag{3}
$$
where $Z(T)$ is an integral unit lift of $\zeta_p$ in the chosen uniformizer. The logarithm of a monomial in the corrected logarithm is zero and its logarithmic differential is the ordinary Laurent differential.

Write $\zeta_p=Z_0(\lambda)$ with $Z_0(S)\in W[[S^{p+1}]]$ having constant term one and leading nonconstant coefficient a unit. This is possible by the norm-one inertia as in the first-level symbol theorem. Then use
$$
                  Z_E(T)=Z_0\big(U_E(M_E(T))\big).
$$
Since $E'\equiv E\bmod p^2$ coefficientwise, $M_{E'}\equiv M_E\bmod p^2$ and $A_{E'}\equiv A_E\bmod p$. Thus $Z_E$ and $Z_{E'}$ **have the same reduction**. By (3) any fixed pair of Laurent series as above evaluated at $\pi$ and $\pi'$ has identical symbols. Moreover
$$
         \frac1{Z_E(T)^p-1}=\gamma T^{-s}(1+O(T^{4pQ}))\pmod p        \tag{4}
$$
for a nonzero $\gamma\in k$, by $\bar M_E=-T^q$ and $U_E(S)=S+O(S^5)$.

Here is the needed precision for lifting imprimitive parameters. We have
$$
    p=\pi^{e_2}V_E(\pi),\qquad
    V_E(T)=\left(A_E(M_E(T))-
           \frac{M_E(T)^e-T^{e_2}}p\right)^{-1}\in W[[T]]^\times .
$$
This follows by $M_E(\pi)^e=p A_E(M_E(\pi))$. Moreover $V_E\equiv V_{E'}\bmod p$ and $\bar V_E=1+O(T^{4Q})$. For the latter assertion expand $M_E=-T^q+p T A_E(T)$ in the divided term. If $B(T)$ is an integral parameter series of order $d\le Q$ after reduction, replace the terms $p B_{<d}^*(T)$ in degrees below $d$ by $T^{e_2}V_E(T) B_{<d}^*(T)$. This gives a lift of the required form $T^d b(T)$ with exactly the same value at $\pi$. At $\pi'$ its difference from the value of the original series has valuation at least $2e_2$, by $V_E\equiv V_{E'}\bmod p$.

Use this construction on the parameters of all nonzero labels and their nonzero sums and differences. Before replacement a parameter of label $[m]P+R_u$ is the series
$$
     [m]_E(T)+_E W_{u,E}(M_E(T)),\qquad
               W_{u,E}(S)=U_E^{-1}([u] U_E(S)).                    \tag{5}
$$
For sums of such labels use their actual formal sums of series. For any nonzero term needed we may and do take the scalar of each original label in $[-(p-1)/2,(p-1)/2]$, absorbing any multiple of $p$ into its offset. Every sum and difference then has scalar either zero or a unit at $p$. Thus the order $d$ on reduction is $1$ or $Q$, also for the formal sums of series. If the scalar is zero the sum of the offset labels is nonzero. Factor the coordinate differences by the formal parameters of $X,Y,X+Y,X-Y$ and the integral unit of (6) of the transverse precision theorem. This gives Laurent lifts suitable for (3) with their prescribed values at $\pi$. At $\pi'$ the effect of replacing terms below $d$ is a relative unit of depth at least $2e_2-Q>s$ and can be ignored. The reduction of the corresponding logarithmic differentials through degree $2Q$ is unchanged by the replacement since $e_2-Q>2Q+1$.

## 3. The variation is a residue of two first derivatives

After comparing the common Laurent lifts in (3), the remaining change takes place inside the field of $\pi'$. Keep the original scalar integers in (5). A variation of the equation coefficients, of the scalar multiplication series or of $M_E$ by $p^2$ is negligible at this precision. Indeed the additive error is in depth at least $2e_2$ and the parameter factors have depth at most $Q$. There is one term of precision only $p$ coming from $U_E$ in $W_{u,E}$.

Write $H=(M_{E'}-M_E)/p^2$. The derivative of $H$ is zero modulo $p$ by the invariant differential identity for the multiplication series, just as in the higher transverse precision theorem. Thus
$$
 A_{E'}(S)-A_E(S)
      \equiv p h S^{p-1}+O(p S^{2p-1})\pmod{p^2},\qquad h=[S^p]H .
$$
Since $A_E=1+O(S^4)$, inversion gives
$$
 W_{u,E'}(S)-W_{u,E}(S)
       \equiv \frac{p h}{e}([u]^p-[u])S^p+O(pS^{p+4})\pmod{p^2}.     \tag{6}
$$
At $S=M_E(\pi')$ its leading change is therefore $c(\pi')^{e_2+pQ}(w^p-w)$, where $w=-u$, $c=h/e\bmod p$, using any integral lifts on the right. The error has depth $>s+Q$. This uses $\bar V_{E'}=1+O(T^{4Q})$. To first order these are displacements in the invariant differential as well, since the offset parameter has depth $Q$ and the differential equals $(1+O(t^4))dt$.

For a product of differences with integer exponents, denoted by $R$, let $\mathcal H_R(T)$ be its logarithmic derivative under infinitesimal translations of each original label by $(w^p-w)$ in the invariant differential, taken on the special curve with the original parameter series (5). Let $\Lambda_R$ be the corresponding derivative using the scalar $m$ in place of $w^p-w$. Thus
$$
                 d\log R(T)=\Lambda_R(T)\,\omega(T)
                         \quad\text{on reduction}                  \tag{7}
$$
for the original series, since the offset parameters are functions of $T^q$ modulo $p$. In particular the right side has at most a simple pole. For $\mathcal H_R$ the pole order is at most $Q$ by the factorization of the differences.

By (6) the remaining variation of $R$ is a relative unit
$$
       \delta R\equiv1+c(\pi')^{e_2+pQ}\mathcal H_R(\pi')
                                               \pmod{U_{s+1}},      \tag{8}
$$
taking arbitrary integral lifts of the Laurent coefficients through exponent $Q$. This follows by the linear Taylor formula on each parameter factor and the remaining integral unit. The first changes after division by the parameter have depth at least $s-2Q$, twice which exceeds $s$, so quadratic terms are immaterial. The lift choices do not affect the result. The discriminant in the function of order twelve makes no contribution, since its change is in $1+p^2W$.

Two such variation units have trivial symbol by the filtration law. It suffices therefore to pair (8) against each common original lift $G$ of a second product. Write (8) through depth $s$ as a product of Artin–Hasse units with parameters in the indicated degrees $s-2Q,\ldots,s$. This uses only their first terms, and the corrected logarithms are exactly those first monomials. In (3) take the variation as the second input. The second numerator term has zero residue since $p(s-2Q)>s$. By (4) all that can remain, up to a fixed scalar and residue-field trace, is
$$
              \boxed{\quad [T^{Q-1}]
                 \mathcal H_R(T)\Lambda_G(T)\,\omega(T)/dT.\quad}    \tag{9}
$$
We show that this coefficient itself is zero.

## 4. Vanishing of the variation coefficient

For each product, form the formal vector by attaching to a coordinate difference at labels $X,Y$ the terms
$$
                   [X+Y]+[X-Y]-2[X]-2[Y] .
$$
Keep terms separately with their multiplicities $d_j$ so that their scalar parts $m_j$, offset leading coefficients $w_j$ and translation directions $b_j$ are formed by the same addition or subtraction on the original data. Thus $b_j=w_j^p-w_j$ for $\mathcal H_R$ and $b_j=m_j$ for $\Lambda_R$. In either case $\sum_j d_j b_j m_j=0$. On the special fibre the full offsets have parameters
$$
                   W_j=w_j T^Q+O(T^{5Q}).
$$
By construction $m_j=0$ implies $w_j\ne0$.

The logarithmic derivatives with either list of directions have expansion
$$
   \left(\sum_{m_j=0} d_j b_j/w_j\right)T^{-Q}
       +\sum_{m_j\ne0} d_j b_j
          \left( H_{m_j}(P)
               -w_j T^Q x([m_j]P)
               -\tfrac12 w_j^2 T^{2Q} (D x)([m_j]P)\right)
                                +O(T^{3Q-4}),                       \tag{10}
$$
where $P$ denotes the formal variable with $t(P)=T$ and $D=d/\omega$.

We justify this calculation at the singular terms. In characteristic zero the logarithmic derivative of the coordinate difference in its two inputs is the corresponding linear combination of $\zeta$ at the four labels, by the sigma addition formula. For a nonzero scalar $m$ its expansion at the translating parameter $W$ starts
$$
  m\zeta(z)+H_m(P)-W x([m]P)-\tfrac12 W^2(Dx)([m]P) .
$$
The logarithm of the short parameter is $W+O(W^5)$. For a zero scalar the expansion starts $1/W+O(W^3)$. All multiples of $\zeta(z)$ cancel. No nonintegral high zeta coefficients are being reduced. In detail write $\zeta(z(t))=1/t+J(t)$ over characteristic zero. In the signed combination, the part using $J$ is integral in the formal parameters. This follows from the rational chord identity
$$
 \zeta(z_1+z_2)-\zeta(z_1)-\zeta(z_2)
       =\frac{y_1-y_2}{x_1-x_2}.
$$
Subtracting $1/(t_1+_E t_2)-1/t_1-1/t_2$ leaves an integral regular series in $t_1,t_2$. Indeed the only possible denominator factors of the slope are the two input parameters and their formal sum, all with simple poles of the displayed principal parts. This also follows by factoring the difference as above and cancelling the diagonal factor in $y_1-y_2$. For the derivative in the first input add the two chord identities at the second point and its negative, and for the other input interchange the roles. These give exactly the needed signed combinations. The directions can be lifted additively from the original labels for this calculation.

After removing the exact terms $1/W$ at zero scalars, the remaining Taylor series in the original offsets is therefore integral with Laurent coefficients in $T$. At total offset degree $r$ the pole order is at most $r+1$, by expanding $1/([m]_E(T)+_E W)$ for the nonzero scalars, whose linear terms are units. This gives the error in (10) from degree at least three. For the zero scalars $1/W_j$ differs from its indicated first term by $O(T^{3Q})$. Thus (10) follows with the required precision.

Write
$$
 \mathcal H_R=\alpha T^{-Q}+H+T^Q X_1+T^{2Q}Y_1+\cdots,\qquad
 \Lambda_G=K+T^Q X_2+T^{2Q}Y_2+\cdots.
$$
The second expansion has no $T^{-Q}$ term. The functions $H,K$ are linear combinations of $H_m$ and the $X_i,Y_i$ are combinations of $x([m]P)$ and $(Dx)([m]P)$ respectively. Every nonzero $m$ used is prime to $p$. Further, $K\omega$ is a logarithmic differential of a rational function. Indeed each $mH_m\omega$ is $d\log\psi_m$ for the division function of divisor $[m]^*[O]-m^2[O]$, and the coefficients in $K$ are integral multiplicities times $m$.

In (9) the term $HK$ gives zero by (1). The term $\alpha T^{-Q}K$ uses $[T^{2Q-1}]K\omega/dT$, equal by Cartier to the $q$th power of $[T]K\omega/dT$, which is zero since $H_m=(1/m-m)/T+O(T^3)$ and $\omega/dT=1+O(T^4)$. The term $\alpha X_2$ gives zero because $\mathcal C^2(x([m]P)\omega)=0$ by pullback under $[m]$. The only remaining possible terms require the residue of a linear combination of $HX_2$, $KX_1$ and $\alpha Y_2$ times $\omega$. Each is a sum of Laurent series starting in order $-3$ with no term of relative degree two, so those residues vanish. This proves (9) is zero, and finishes the comparison by bilinearity.
