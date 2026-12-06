# R136. The original imaginary angular factor and the fixed Gaussian isogeny pencil

**Status: proved intermediate identities and a non-torsion old period; the horizontal nonvanishing assertion remains open.**

Keep the normalization $A=-2$ of R133. The polynomial denoted by $A(X)$ below is the entire degree-$34$ source $A_{137}(X)$ of R43. We work on the plus progression $Q\equiv1\bmod 8$, $(Q/137)=1$, with the same good-prime exclusions as R132–R133. Write $m=Q-1=4n$, $i_0=i\bmod\bar\pi$, $\delta=11-4i$, and $s=s_Q=a_Q(\Pi)/(\pi+\bar\pi)$. A subscript $0$ on a Gaussian integer denotes its image under $i\mapsto i_0$. The primitive source, its two angular lifts, and the quotient by $\mu_4$ are as in R108.

## The positive fibre alone

Choose $h^2=137$ in $\mathbf F_Q$ and set $Y=(\delta_0/h)^4x^4$. Multiplication by $(\delta_0/h)^4$ permutes $\mu_n$, independently of the root $h$. Define
$$
 a_j=137^{-2j}P_{137}^{(4j)}(0),\qquad b_j=U^{(4j)}(0),\qquad
 J_Q(Y)=\frac{1}{8i_0}\sum_{j=1}^{n-1}
               (a_jb_{n-j}-a_{n-j}b_j)Y^j \pmod Q.                         \tag{1}
$$
Then $\Im H_Q(x)=4sJ_Q(Y)$, where $J_Q(Y)$ has its unique lift in $\{-1,0,1\}$. Moreover $J_Q(Y^{-1})=-J_Q(Y)$. With $G_+(Y)=\operatorname{monic\,gcd}(Y^n-1,J_Q(Y)-1)$ the original angular element satisfies
$$
                          B_{\Im,Q}^{\,4}=G_+(0)^{\,8s}.                    \tag{2}
$$
The numerical comparison of R113 on the plus progression asks precisely for $Z_Q=G_+(0)^8$.

To check the orientation, write the split matrix of a norm-$Q$ generator at $i_0$ as $\left(\begin{smallmatrix}u&v\\ w&d\end{smallmatrix}\right)$. At $-i_0$ it is $\left(\begin{smallmatrix}d&-w\\ -v&u\end{smallmatrix}\right)$. The image lines have slopes $r$ and $-1/r$ for every off-axis generator because $ud=vw$; the formula also follows from the second column if the first column vanishes. Their marked parameters are $x=i_0/r$ and $x^{-1}$ modulo $\mu_4$. The evaluation of the rational generator on the old Brandt table has not changed. Consequently $H_{-i_0}(x^{-1})=H_{i_0}(x)$ as Gaussian integers. Apply R133 to the latter value at both places, using this same generator. The two residue formulas for the Gaussian integer become the two sums with bases $\bar\delta_0^{\,4}x^{-4}$ and $\delta_0^{\,4}x^4$ in the *same* finite field, respectively. Their difference is $2i_0\Im H_{i_0}(x)$. Here $s$ is the same sign at both orientations since the two old Legendre factors agree on the plus progression. Substitution of $Y$ and $137^{2n}=1$ proves (1). The two-lift alphabet of R108 gives $\Im H\in\{0,4,-4\}$. Inversion exchanges the $+1$ and $-1$ fibres, including all fixed points with value zero. Their shifts by $(\delta_0/h)^4$ cancel in the product because $J_Q$ has mass zero. Taking the fourth power in the original angular quotient now gives (2), including its dyadic part. The R113 orientation $\xi_Q$ is $s$ on this progression.

## One section of two fixed elliptic variables

On the original square lattice $E_1$ use $X(z)=1/\wp(z)^2$, $T_0=(0,0)$ and $P=P_{137}=U^{137}A(X)$. All statements in the doubled frame are obtained by pullback under $[2]$. Put
$$
 B(X(z))=\frac{U(\delta z)}{U(z)^{137}},\qquad
 C(X(z))=\frac{U(\bar\delta z)}{U(z)^{137}}=\overline{B}(X(z)).
$$
Their theta characters agree in numerator and denominator because $\delta\equiv1\bmod 2$ and its norm is $137$; the Hermitian multipliers have the same norm. Each quotient is therefore an elliptic function, invariant under $i$, with unique pole of order $136$ at $T_0$. Both numerator and denominator vanish there to orders one and $137$. Since $X$ generates the $\mu_4$-invariant field and has pole order four there, $B,C$ are degree-$34$ polynomials over $K=\mathbf Q(i)$. The constant terms are one and $B$ has leading coefficient $-\delta$. The latter follows also from the exact recurrence below.

Consider the single section
$$
 \mathcal I(z,w)=P(w)U(\bar\delta z)-U(\delta w)P(z)
 =U(z)^{137}U(w)^{137}
       \big(A(X(w))C(X(z))-B(X(w))A(X(z))\big).                             \tag{3}
$$
Both terms have the same degree and characteristic in each variable. For any integer lifting the given $x\in\mathbf F_Q^\times$,
$$
                    [z^{Q-1}]\mathcal I(z,xz)=-8i_0J_Q(Y)\pmod{\bar\pi}.
$$
Indeed Wilson's theorem gives $k!(m-k)!\equiv-1$ for $4\mid k$, and $P(0)=0$, $P^{(m)}(0)=0\bmod Q$ remove the endpoints. The two terms of (3) then give the two oriented residue polynomials above with their displayed signs. This uses the actual rigidified divided trace of R133. The rational numerator in (3) by itself does not give this coefficient.

The roots of $B$ are the $34$ values $X(T_0+t)$ for $0\ne t\in E_1[\delta]$ modulo $\mu_4$. Using $X(z+T_0)=1/X(z)$ and $B^*(X)=X^{34}B(1/X)$ gives the quotient isogeny
$$
                 X(\delta z)=X(z)\big(B^*(X(z))/B(X(z))\big)^4.             \tag{4}
$$
Zeros and poles on $E_1$ agree, including the simple kernel points before the fourth power; at $O$ both sides have leading term $\delta^4z^4$. In particular $W_\delta(z)=B(1/X(z))$ has divisor $\sum_{t\in E_1[\delta]}[t]-137[O]$.

## A non-torsion multiplicative period of the actual old line

The fixed polynomials have the exact Gaussian resultants
$$
 \operatorname{Res}(B,C)=2^{2312},\qquad
 \operatorname{Res}(B,A)=2^{2312}S,\qquad
 S=268278606398927+177237650841608i.
                                                                            \tag{5}
$$
Also $\operatorname{Res}(X^2-2X+5,B)=2^{136}$ and $\operatorname{disc}(B)=-2^{2244}(-11+4i)^{33}$. These formulas imply that the pencil $[B:C]$ has good reduction at every odd place, in the homogeneous model of degree $34$. The common finite base locus for $[A:C]$ away from $2,137$ occurs only over the conjugate of the indicated fixed divisor.

Here is a reproducible calculation with finite exact operations. In $v=z^4$ set $R=z^{-2}/\wp(z)$, $V=z^{-3}U'/U$. From $(1/\wp)''=2-6(1/\wp)^2$ and $(U'/U)'=1/\wp$ obtain
$$
 R_0=U_0=1,\quad
 R_k=-6[R^2]_{k-1}/((4k+1)(4k+2)),\quad
 V_k=R_k/(4k+3),\quad U_{k+1}=[UV]_k/(4k+4).
$$
Compute through $k=34$, set $X=vR^2$, and successively subtract $B_jU^{137}X^j$ from $U(\delta z)$ using the degree-$j$ coefficient of the current remainder. All $B_j$ lie in $\mathbf Z[i]$. Gaussian fraction-free elimination on the Sylvester matrices gives (5) and the discriminant from the derivative. The [exact Gaussian certificate](../scripts/r136-isogeny-pencil.mjs) starts with the complete R43 integer coefficients. For quick checks $B_0=1,\ B_1=262-1540i,\ B_2=29861+28996i$ and $B_{34}=-\delta$.

The Galois group of the $34$-point set is the full cyclic quotient $\mathbf F_{137}^\times/\mu_4$. At the good place $(\delta)$, inertia on the connected $\delta$ line surjects onto $\mathbf F_{137}^\times$: the opposite line is unramified and the determinant is cyclotomic over $\mathbf Q_{137}$. This identifies the degree-two resolvent with the original Legendre character on the split old torus. Its field, also read directly from the discriminant, is $L=K(\sqrt{\delta})$. Choose one generator of the cyclic kernel for the Legendre marking and set
$$
 V_\pm=\prod_{\left(\frac{t}{137}\right)=\pm 1}
          \frac{A(X(T_0+t))}{C(X(T_0+t))},\qquad
                         V=V_+/V_-\in L^\times,                             \tag{6}
$$
where the products count each $\mu_4$ orbit once. Changing the chosen generator by a nonsquare interchanges the two signs. These are two products over orbits of one fixed rational map. Under $t\mapsto 2t$ the coordinate $u=X(T_0+t)$ goes to $(1+u)^4/(16u(1-u)^2)$, by the doubling formula. The order of $2$ on the $34$-element quotient is $17$, giving exactly the two fibres in (6).

The nonidentity automorphism over $K$ interchanges $V_\pm$. Their product is exactly $S$ by (5), since $A,C$ have the same degree. The absolute norm
$$
                  N_{K/\mathbf Q}S=103386595527202144061370776993
$$
is odd, prime to $137$, and is not a square. Choose a place of $K$ with odd valuation of $S$, away from $2,137$. It is unramified in $L$. An inert place gives even valuation to $V_+V_-$, hence this place splits. At one of the primes above it $V$ has odd nonzero valuation, by subtracting the valuations of the two conjugates. This proves that the multiplicative old period is non-torsion. In particular its Kummer extension over a field containing the $p$-th roots of unity is nontrivial for every sufficiently large study prime $p$. This concerns the stated old period; identifying a specialization of it with the angular factor (2) requires an additional comparison.

## The canonical transport of the two Miller labels

Write $P_\mathrm{MW},T=[i]P'_\mathrm{MW}$ and $c$ for the original R113 data on $E_{137}$, where now $X=d^2/x^2,\ d=137$ via the quadratic twist. Fix the sign convention $\mathrm{div}(f_{N,P_\mathrm{MW}})=N([P_\mathrm{MW}]-[O])$ and positive torus coordinate $f(T)/f(-T)$. Define
$$
 H_\delta(z)=W_\delta(z-T)/W_\delta(z+T).
$$
Then $\mathrm{div}\,H_\delta=[\delta]^*([\delta T]-[-\delta T])-137([T]-[-T])$ and $H_\delta(O)=1$. The canonical map between the two generalized Jacobians covers $[\delta]$ on $E$ and is $137$-th power on the torus. In divisor coordinates it sends a degree-zero divisor $D$ to $[\delta]_*D$ with torus correction $H_\delta(D)^{-1}$. Indeed on $D=\mathrm{div} f$ Weil reciprocity gives
$$
 H_\delta(D)=
 \frac{(\operatorname{Norm}_{[\delta]}f)(\delta T)}
      {(\operatorname{Norm}_{[\delta]}f)(-\delta T)}
       \left(\frac{f(T)}{f(-T)}\right)^{-137}.
$$
Thus the formula respects the source quotient; the uniqueness of this lift follows from $\operatorname{Hom}(E,\mathbf G_m)=0$. One may use divisors with disjoint support, then extend by the group law. For the true lift $\iota(c)+[P_\mathrm{MW}]-[O]$ its transported torus coordinate is $c^{137}/H_\delta(P_\mathrm{MW})$. For either $\delta$ or $\bar\delta$ its full $N_Q$-fold evaluation on good split reductions is therefore $Z_Q^{137}$. Without this correction the ratio of the two directions contains $(H_\delta(P_\mathrm{MW})/H_{\bar\delta}(P_\mathrm{MW}))^{N_Q}$; the canonical labels cancel that entire factor. Equations (2)–(6) and this transport do not identify the remaining $G_+(0)^8$ with $Z_Q$.

## Registered inputs and exact certificate

The source is the complete R43 polynomial, not only its degree-31 cofactor. The original full angular alphabet and old markings are R108's; the rigidified trace and absolute scalar are R132–R133 (R133 commit 4604d3f3698fa512e764f714910eb32952539c1f). The marked point and torus label are R113's. Root and global separately reran the finite exact Gaussian certificate and obtained all four displayed resultants, the discriminant and the nonsquare norm. These fixed computations prove the stated old-period non-torsion; they give no infinite-prime assertion for the original moving angular products.
