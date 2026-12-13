# Confluent determinants of the original divided derivatives have just one principal part in each product and a fixed-field additive trace with a nearly full degree saving

Let $A:y^2=x^3+225$, $f=90$, let $G_0$ be the original rational source with its simple poles at the primitive old labels, and use the fixed invariant derivation $\partial$. For $l\ge0$ set $g_l=\partial^lG_0/l!$. Fix $m\ge2$ and $n\in6\mathbf Z_{\ge0}$, and on the original elliptic curve put
$$
       B_{n,m}(X)=\det[g_{n+6(i+j)}(X)]_{0\le i,j<m},\qquad
       F_{n,m}(X)=\prod_{i=0}^{m-1}g_{n+12i}(X).
$$
At each old point the pole orders of these two rational functions satisfy
$$
 \operatorname{poleord}(B_{n,m})\le D=n+12(m-1)+1,\qquad
 \operatorname{poleord}(F_{n,m})=A_0=m(n+1)+6m(m-1).                  \tag{1}
$$
Although each determinant term before cancellation has total pole order $A_0$, only one principal-part factor can occur in the expanded determinant. This gives an exact bound for the **whole additive trace** over one CM kernel, with no factor growing like the number of angular characters in the degree. At $m=2$ the numerator of this trace is precisely the complete additive average of the two oppositely marked angular resolvent products at the three balanced weights, up to the sixfold unit multiplicity and factorial scalars, by finite character orthogonality.

Write $\lambda$ for a generator of a sufficiently large split prime ideal of norm $q$, and $S_\lambda(H)=\sum_{T\in A[\lambda],\,T\ne O}H(T)$. On each old ray class there are polynomials over a fixed old number field, of degrees at most $D$ and exactly $A_0$, respectively, such that $S_\lambda(B_{n,m})$ and $S_\lambda(F_{n,m})$ are their values at $\lambda$, each plus its own fixed multiple of $q$. Consequently the ratio has at every complex embedding
$$
       \left|\frac{S_\lambda(B_{n,m})}{S_\lambda(F_{n,m})}\right|
               \ll_{n,m} q^{-(A_0-D)/2}\qquad(q\longrightarrow\infty).
                                                                         \tag{2}
$$
Its absolute logarithmic Weil height is at most $(A_0/2)\log q+O_{n,m}(1)$. The saving $A_0-D=(m-1)(n+1)+6(m-1)(m-2)$ thus accounts for a proportion tending to $1-1/m$ of this fixed-weight conductor-height bound as $n$ grows. Nonvanishing of the numerator for infinitely many genuine fixed weights at each $m$ is proved below.

## Cancellation as an identity of functions

In the complex additive parameter $z$ centered at $-P$, let $r_P\ne0$ be the old residue. Near that point the matrix in $B_{n,m}$ is a holomorphic matrix plus the rank-one matrix
$$
       r_P(-1)^n z^{-n-1}\,[z^{-6i}z^{-6j}]_{i,j}.
$$
Indeed differentiating the simple principal part $l$ times and dividing by $l!$ gives exactly $(-1)^l r_P z^{-l-1}$, with holomorphic remainder. In the determinant any term using two columns of the principal matrix vanishes by multilinearity. The largest remaining pole is bounded by its largest entry. The leading term of $F_{n,m}$ is $r_P^m z^{-A_0}$, since $6\mid n$. This proves (1).

## The full CM trace on each old ray class

Use the completed zeta kernel $E_1^*$ on the period lattice and $E_l=(-1)^{l-1}\partial^{l-1} E_1^*/(l-1)!$ for $l\ge2$, writing $E_1=E_1^*$. Each has principal part $z^{-l}$ with no other negative powers. If $a_{P,l}$ are the additive Laurent coefficients of a rational elliptic function $H$ at its fixed old poles, then
$$
                    H(X)=c_H+\sum_{P,l}a_{P,l}E_l(X+P).
$$
The residues sum to zero, so the nonholomorphic linear terms in the $l=1$ summands cancel. The remaining difference is constant by ellipticity. The coefficients, the values $E_l(P)$ and the constant are in one fixed old field: coefficients come from the algebraic formal parameter and its invariant additive coordinate, and the completed zeta values at nonzero old torsion are algebraic by the torsion addition formula. For $l\ge2$ this follows directly from $\partial E_1^*=-\wp$ on the equianharmonic lattice and the algebraic Weierstrass equation.

The exact identity $\sum_{T\in A[\lambda]}E_1^*(Z+T)=\lambda E_1^*(\lambda Z)$ follows by matching poles and antiholomorphic derivatives and using oddness to kill the constant. Differentiating gives multiplier $\lambda^l$ for $E_l$. Thus if $H$ is regular at the origin,
$$
 S_\lambda(H)=qc_H-H(O)+\sum_{l\ge1}\lambda^l C_l(H;\lambda),\quad
                   C_l(H;\lambda)=\sum_P a_{P,l}E_l([\lambda]P).       \tag{3}
$$
The coefficient vector depends on $\lambda$ only through its old residue class. Formula (1) bounds the two degrees. For $F_{n,m}$ its top coefficient is $\sum_P r_P^m E_{A_0}([\lambda]P)$, which is nonzero. In fact the original residues are a fixed nonzero scalar times $t(d)$ on the old units, where $t(u)=u$ on $\mu_6$. Expanding $E_{A_0}$ in its absolutely convergent lattice sum and permuting the old units by $\lambda$ gives a nonzero fixed scalar times the Euler product for $t^m(a)a^{-A_0}$, omitting the ideals dividing $f$. The unit action cancels since $A_0\equiv m\bmod6$. The Euler product converges absolutely, even if the squared or higher residue character is imprimitive. This proves the exact denominator degree. It is greater than both two and $D$. Equation (2) and the height bound follow by (3), clearing the fixed coefficient denominators and using $|\lambda|=\sqrt q$ at each complex embedding.

The functions $g_{6j}(O)$ are the Taylor coefficients of $G_0$ in the variable $z^6$. This series is not rational: $G_0$ is a nonconstant elliptic function with infinitely many poles in its additive uniformization, and its six-unit invariance gives $G_0(z)=\sum_{j\ge0}g_{6j}(O)z^{6j}$ near zero. A rational function of $z^6$ would extend with only finitely many poles. Hence these coefficients satisfy no eventual constant-coefficient linear recurrence. For each fixed $m$, this implies $B_{6a,m}(O)\ne0$ for arbitrarily large $a$. Here are details for the consecutive minors. Denote them by $\Delta_m(a)$. If $\Delta_m(a)=0$ throughout a tail, the adjacent determinant identity gives $\Delta_{m-1}(a)\Delta_{m-1}(a+2)=\Delta_{m-1}(a+1)^2$ there. Either the smaller minors eventually vanish or all are nonzero on a tail. Descend until reaching nonzero consecutive minors of some fixed size $r$ and vanishing minors of size $r+1$ (or all entries eventually vanish). Consecutive nonsingular size-$r$ blocks then determine a recurrence: solve for the first $r$ coefficients from $r$ successive equations; the vanishing next determinant extends it one step, and the next nonsingular block forces the same coefficients. This contradicts nonrationality. Finally for a fixed such $n$, at the prime above $q$ where $A[\lambda]$ is connected, all $T$ reduce to the origin. For sufficiently large $q$ the nonzero value $B_{n,m}(O)$ is a unit on the fixed good model. Thus $S_\lambda(B_{n,m})\equiv-B_{n,m}(O)\ne0$ in the residue field. This verifies nonvanishing of the small ratio on these actual weights. A marked comparison when $n$ grows with the study prime requires uniform control of the coefficients of (3).
