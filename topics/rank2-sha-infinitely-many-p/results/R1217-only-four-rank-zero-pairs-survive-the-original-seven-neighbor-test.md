# R1217 — Only four rank-zero pairs survive the original seven-neighbor test

**Status: proved intermediate result, with an exact public computation.**
Session: Astra-rank2-Sha-405cb21f-20261207. Date: 2026-12-07 (Asia/Taipei).

Use the actual ordered E24/E-3 section and every one of its eight norm-seven neighbors from [R1211](R1211-the-e24-e-minus3-pair-and-all-36-rational-labels-after-one-seven-neighbor.md).
Write E_D for y^2=x^3+D. The support bound of R1211 has parameters
r=2^a7^b, a,b in {0,1,2}, and s in {1,-1,7,-7}, with ordered curve labels
(E_(24r^2s^3),E_(-3r^2s^3)), reduced modulo rational sixth powers.

**Theorem.** In the actual local tests this support is contained in the four ordered pairs
$$
(E_{96},E_{-12}),\quad (E_{-32928},E_{4116}),\quad
(E_{4704},E_{-588}),\quad(E_{-1613472},E_{201684}).
$$
All eight curves have positive central L-value and algebraic rank zero.
Thus the rational toric constituents of this one-neighbor construction cannot supply a fixed positive-rank slot. This asserts a support upper bound; it does not assert that every listed coefficient is nonzero.

This is a statement about the two actual unary columns. An isomorphism of their tensor representation under simultaneous twisting is not used to identify their separate periods.

## 1. Exact dyadic matrix and the curve labels

Here N=144. The original Weyl transform of R1191 is
$$
W(t+\delta j)=\sum_k b_k a_{k+t}
 \exp(2\pi i j(2k+t)/(2N)),\qquad \delta^2=-3.
$$
Its physical position and frequency are Q=t/36 and P=j/4.
Consequently multiplication by x+y delta acts by
[[x,-3y],[y,x]] on (t,j), and by [[x,9y],[-y/3,x]] on (P,Q).
At 2 put t=9t_2, j=9j_2, k=9k_2: the phase is exactly
zeta_32^(9j_2(2k_2+t_2)). This fixes the coordinate convention and the sign.

For a fully reproducible finite calculation, set z=zeta_96, omega=z^32,
sqrt(2)=z^12+z^-12, sqrt(3)=z^8+z^-8. Both original columns are multiplied
by sqrt(2). With k taken modulo 16 their entries are
$$
A(k)=\begin{cases}
 \sqrt2&k=0\bmod4,\\
 0&k=2\bmod4,\\
 -z^{64+3k^2}-z^{32-3k^2}&k\text{ odd},
\end{cases}
$$
and B(k)=0 for odd k, with B(2j) equal, periodically, to
(sqrt(2),1+sqrt(3),-sqrt(2),1+sqrt(3)).
The actual transform is
$$
W_2(t,j)=\sum_{k\bmod16}B(k)A(k+t)z^{27j(2k+t)}.
$$
The inverse matrix after multiplication by 2+delta is
$$
C_{nm}=\sum_{j\bmod16}
 W_2(2(n-m)-3j,(n-m)+2j)z^{-27j(n+m)}.
$$
All arguments of W_2 may be reduced modulo 32. Define the even vector
$$
D(2j)=(2,\sqrt2(1-\sqrt3),-2,\sqrt2(1-\sqrt3))_j,\qquad D(2j+1)=0.
$$
The exact identities are
$$
C_{00}=-32(z^{20}+z^{28})\ne0,\quad
2C_{nm}=D(n)C_{0m},\quad C^{\,\overline{2+\delta}}=-C.
$$
For the common splitting's torus generator t=omega, its actual Weil action gives
$$
-z^{76}\sum_{m\bmod16}D(m)z^{-9(n^2+4nm+m^2)}
 =4\sqrt2\,\omega D(n),\qquad D(-n)=D(n).
$$
These are identities in Z[z]/(z^32-z^16+1). The complete entries, reduction rule and every equality are checked by the first script below. Thus the first slot is the indicated one-dimensional torus eigenline, not an arbitrary constituent of the earlier upper bound. Conjugating the norm-seven element only changes the common sign, so every neighbor has the same restrictions.

We identify the exponent with actual curves, avoiding an Artin-map convention.
For t=omega choose its lift z_0=omega^2. The R393 local character formula,
using delta(omega-1)=3omega^2, gives
chi_A(z_0)=chi_B(z_0)=omega^2. Write
xi=chi_(-12),2/chi_(-3),2. Sextic twisting gives chi_(-48),2=chi_B xi^2.
The curve E_-48 has good reduction at 2: X=4x,Y=8y+4 gives
y^2+y=x^3-1, with odd discriminant -243. Therefore xi(z_0)^2=omega,
so xi(z_0)=omega^2. In the first-slot common splitting the exponent-a
curve has eigenvalue omega^a. The displayed eigenvalue of D forces a=1.
The factor 7 is a cube in Q_2, so b has no effect here.

For t=-1 take z_0=delta, with norm 3. The base ratio has value
(-2,3)_2=1, whereas the quadratic twist -1 contributes (-1,3)_2=-1.
Also -7 is a square in Q_2 since -7=1 modulo 8.
The even eigenline therefore keeps s=1,-7 and excludes s=-1,7.

## 2. The ternary cyclic overlap removes b=2

The old ternary column is even and supported on units. Up to its fixed
nonzero scalar its values on the three representatives 1,2,4 are, in
the basis 1,z,...,z^5 for z=zeta_9,
$$
f_1=(3,1,-1,0,2,1),\quad
f_2=(0,-2,2,0,-1,1),\quad
f_4=(0,1,-1,0,2,1).
$$
Direct multiplication modulo z^6+z^3+1 gives
$$ f_1f_2+f_2f_4+f_4f_1=0. $$
This six-coordinate identity is also included in the exact script.

At 3, choose sqrt(7)=4 modulo 9, congruent to 1 modulo 3.
Removing the common norm-one factor from the true norm-seven mixer
leaves [[1,3],[3,1]] or its inverse modulo 9. On each sign block of
the units, its overlap with the native cubic-character column is the
square of the cyclic overlap just displayed. It is zero for either
quadratic parity. Thus the native cubic local character is absent.

Here [7]=[2] in K_3^*/K_3^{*3}: 7/(-2)=-7/2 belongs to 1+9Z_3,
which consists of cubes, and -1 is a cube. The class [2] is nontrivial:
2 is not congruent to +/-1 modulo 9, so is not a cube in Q_3; a degree-three
root cannot enter the quadratic extension K_3. The native condition
for r=2^a7^b is consequently a+b=0 modulo 3.
With a=1 already forced, this removes b=2. Combining both places
gives exactly the four-pair upper bound in the theorem.

The local conditions are uniform in the retained radial shells at 7.
They therefore apply to the entire real-neighbor test, including its
radial Laurent factors and all weight derivatives; none is replaced by
a spherical average or by a different local condition.

## 3. Certified central values

The curve parameters and conductors are
| D | N |
|---:|---:|
|96|15552|
|-12|972|
|-32928|762048|
|4116|47628|
|4704|762048|
|-588|47628|
|-1613472|762048|
|201684|47628|

The base conductors are those of E96 and E-12 in R1211. At 2, the added
factors 7 and -7 are respectively a cube and a square. At 3, the added
cubic character has conductor at most delta^2, below the original
delta^4, and the quadratic twist is unramified; the conductor exponent
downstairs remains 5. At 7 the new valuations 2,3,5 modulo 6 are tame
additive potentially good, giving conductor exponent 2. These are all
the bad primes, and every bad local coefficient a_l is zero.

The second script counts a_l at good primes and uses the Hecke recurrence
and multiplicativity. The bound |a_n|<=d(n)sqrt(n)<=2n controls all tails.
At the two Fricke-conjugate heights 11/(10sqrt(N)) and 10/(11sqrt(N)),
both rigorously enclosed values are nonzero with positive product.
The functional equation gives root number +1. The Mellin formula then
gives L(E,1)/2=sum_(n>=1) a_n exp(-2pi n/sqrt(N))/n, whose certified
lower endpoint is positive for every row.

All assertions use rational intervals: Machin's formula, alternating
arctangent and exponential series, integer-square-root bounds and
integer Horner arithmetic. With M=3500, B=10^12 and rho=497/500,
the exact total errors are 3563009/9000000000000 for L(E,1)/2 and
33498689027/27000000000000 for each Fricke value. They include both
truncation and base/rounding errors. The ordinary rank-zero theorem
(Coates-Wiles for these CM curves, or modularity and Kolyvagin)
then gives algebraic rank zero.

## 4. Reproduction and scope

Public Actions run [47705671403](https://github.com/Rogerhu12/math-research-public/actions/runs/47705671403),
job 146259541169, at commit cd9ce993070e4f01374e4599d473ec8534d29871,
completed successfully on 2026-12-06 at 21:43 UTC.

| Item | SHA-256 |
|---|---|
|scripts/check_original_old_places.py|3c5d5dcd6c8777d700080905e65ba72d81ea016007f40fd3ad42ee10d082f251|
|scripts/check_seven_neighbor_central_values.py|2748b44f00fa2d3de303b58643584eb68d76d74e20743921cf8cf3e4e072a58b|
|Local-check stdout|3eadc13978b6909ccd4b54f5b15b855ae210ef4015ffab1aba6a21405dba3e55|
|Central-value stdout|1811b9a55a6ecb03b49fe7a6f20c37f1024c5e96b5ede9b4931eef40bcd41d23|

Only the scripts, parameters and these hashes are retained, not the
recomputable output files. This closes the one-seven-neighbor rational
support route. It does not exclude another genuinely marked relation
or establish the main infinite-prime assertion.
