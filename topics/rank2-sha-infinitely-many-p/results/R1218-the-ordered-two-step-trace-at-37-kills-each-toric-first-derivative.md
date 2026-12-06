# R1218 — The ordered two-step trace at 37 kills each toric first derivative

**Status: proved intermediate result.**
Session: Astra-rank2-Sha-405cb21f-20261207. Date: 2026-12-07 (Asia/Taipei).

Put l=37, K=Q(delta), delta^2=-3, lambda=5+2delta and r=lambda/bar(lambda).
Use the actual ordered E24/E-3 Weyl test W of R1211 and U_zW(v)=W(zv).
Its character ratio is tau_-2. The norm-one torus identity at this split
prime gives
$$ U_{\bar\lambda}W=-U_\lambda W,\qquad U_lW=-U_{\lambda^2}W. $$
This uses (-2/37)=-1 and the actual torus eigenvector, not an assumed
spherical eigenvalue on a ramified unary constituent.

Work on the common good split study-prime reservoir of R1191, excluding
the fixed bad primes and denominators and p=37. If needed choose its
split generator congruent to 1 modulo the old tame modulus and 37^2.
This is a fixed positive-density ray condition. All formulas use the
original chosen ordinary embedding and the same marked CM point.
Differentiate principal powers <z>^s; in the original coordinate
T=(1+p)^s-1 divide the displayed logarithms by log_p(1+p).

## 1. The genuine weighted operator

Let L be the original width, prime to l, and N_a f(tau)=f((tau+La)/l).
Normalize the true T_l at weight 1+k as l^-1 times the lower sum plus
l^k times the upper diamond term. Let c be the actual unit multiple of
a in R1211's split additive character convention; changing the width
relabels both c and its coefficient.

Choose a character eta:F_l^* -> mu_6 of order six. For c != +/-1/2 put
$$ k_c=\frac{2c-1}{2c+1},\qquad w(c)=\eta(k_c)^2-\eta(k_c)^5, $$
and put w(c)=0 on the two exceptional axes. The retained k_c run once
through F_l^* minus {1}, so sum_c w(c)=0. Each individual character
sum is -1: the cancellation must be performed before separating the
two angular pieces. Set O=sum_a w(c(a))N_a with no exterior factor 1/l.

Apply O after T_l. The upper terms all equal the same diamond translate
at tau+La and vanish after the weighted sum. The two lower steps have
arguments (tau+L(a+lb))/l^2. In the original theta lattice reindex by
alpha=lambda^2 v. At l write v=(x,y), choosing lambda nonunit in the
first split factor. The initial box is x in l^-2 Z_l, y in Z_l.
The normalized inner b-sum imposes lxy in Z_l.

Let psi_l have kernel Z_l, and define the actual first-level test
$$
J(x,y)=1_{l^{-1}Z_l}(x)1_{Z_l}(y)\sum_c w(c)\psi_l(cxy).
$$
The sum vanishes when xy is integral. In the two-step box the remaining
valuations are exactly (-1,0) and (-2,1). Therefore its complete test is
$$ J(x,y)+J(lx,y/l). \tag{1} $$
These two supports are disjoint. At the split place r=(lu,l^-1u^-1)
for a unit u, whose extra dilation preserves both xy and the bounds.
Thus the second term of (1) is exactly J(rv).

The physical inverse Weyl transform of the first-level combined test is
supported on the primitive shell v_l(X)=v_l(Y)=-1, with angular selector
eta(ac(Y/X))^2-eta(ac(Y/X))^5. This follows from the individual
box equation (1/2-c)X+(1/2+c)Y=0. The common integral term vanishes
because sum w=0. No wild conductor-l^2 character is omitted in (1).

## 2. The complete family, before taking its derivative

Let H^+(s),H^-(s) be the two ordinary families with the first-level
test J, the old factor U_(lambda^2)W, and the same standard tests
elsewhere. They retain the true two p-unit axes. In the second term of
(1) make the global rational change v'=rv. Its norm and Fourier index
are unchanged; every other good lattice and the p-unit conditions are
preserved. The old factor becomes
$$ U_{\lambda^2/r}W=U_lW=-U_{\lambda^2}W. $$
The positive and negative weight monomials contribute r^-s and r^s.
Consequently the two full ordered families after OT_l are exactly
$$
 \langle\lambda\rangle^{2s}(1-\langle r\rangle^{-s})H^+(s),
 \qquad
 \langle\bar\lambda\rangle^{2s}(1-\langle r\rangle^s)H^-(s). \tag{2}
$$
First prove (2) at compatible positive integral weights by the stated
lattice reindexing; continuity of the original ordinary families proves
it on the weight component. The only normalization l^-1 was the inner
trace in (1). A common exterior normalization of O multiplies both sides.

At zero weight H^+(0)=H^-(0)=H(0), including the original stabilization.
Only now separate the two true angular pieces H=H_2-H_5.
The derivative of the negative family minus the positive family is
$$ -2\log_p(r)\,H(0). \tag{3} $$
For each angular piece separately, the coefficient of its own
H_j'(0) is zero. Formula (3) also follows by applying O to the original
R1196 Hecke identity. It remains true at the marked CM point.

This proves the obstruction for any centered lower-neighbor weight:
(1) and the common vanishing factors in (2) use only sum w=0.
A nonzero mass on the right side cannot force a first derivative in
a retained rank-two slot. Choosing another centered angular filter
while keeping this operator order does not remove the cancellation.

## 3. What reversing the order actually does

Three different operators must be distinguished.

For the true spherical double coset on Ov_K, its right K-average is
zero: all lower translates have the same K-average and their weights
sum to zero. The Fourier U_l at the new width lL also vanishes. Indeed,
if f=sum f_n exp(2pi i n tau/L), then at width lL
$$ a_n(Of)=\widehat w(n)f_n,\quad
 \widehat w(n)=\sum_a w(c(a))e_l(an),\quad \widehat w(lm)=0. $$

One may instead deliberately retain the original consecutive lower
representatives as a marked operator on this larger level. At width
l^2L, for l not dividing n its coefficient is
$$
 \frac1l\left(\sum_{b=0}^{l-1}\zeta_{l^2}^{bn}\right)
 \widehat w(n)f_n. \tag{4}
$$
The first factor is nonzero by a geometric sum. The second is nonzero:
Phi_37 is irreducible over Q(mu_6), since its cyclotomic field is
disjoint from Q(mu_6), and the coefficient vector w is not constant.
Thus this marked expression preserves primitive Fourier data.
It is not the true upper-level spherical operator, and the old
spherical eigenvalue identity gives no independent value for (4).
This calculation does not exclude further identities at one CM marking.

## 4. Why multiple spherical words alone do not determine the old tangent

There is an exact finite-dimensional formulation of the remaining
freedom. On a finite old test space stable under the old unit
multiplications, write the true split-prime transports
$$
 A_q^+(s)=\langle\lambda_q\rangle^sU_{\lambda_q}
            +\langle\bar\lambda_q\rangle^sU_{\bar\lambda_q},
 \qquad A_q^-(s)=\langle\bar\lambda_q\rangle^sU_{\lambda_q}
            +\langle\lambda_q\rangle^sU_{\bar\lambda_q}
$
and let
C_q=A_q^+(0)=A_q^-(0). This notation incorporates the same fixed
normalizations as the original theta relation; inert transports vanish.

For a spherical word P, a weight-zero evaluation row m and first
derivative rows d^+,d^-, differentiation gives
$$
 d^\pm P(C)+m\left.\frac{d}{ds}P(A^\pm(s))\right|_{s=0}. \tag{5}
$$
All the Hecke forcing identities are obtained by subtracting these
expressions and their (d^- -d^+)P(C) terms. The original tangent row
therefore remains free: replacing it by any other row z and changing
every word evaluation by the corresponding zP(C) preserves every
identity. A linear combination with P(C)=0 cancels that row completely.
An additional arithmetic relation at the same marking is required to
remove this freedom. This does not assert that all marked, nonspherical
or geometric relations are exhausted by (5).
