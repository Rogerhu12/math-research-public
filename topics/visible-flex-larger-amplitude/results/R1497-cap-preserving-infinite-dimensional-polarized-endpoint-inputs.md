# R1497 — cap-preserving changes of an exact polarized endpoint pair

This result changes the actual endpoint input. It does not construct a path with one common metric. Each sufficiently small admissible parameter gives a pair with its own equal endpoint metric. The metric may change with the parameter.

## Exact division-free transformation

Use material coordinates (x,q), and real profiles r>0, B, f with f' nonzero in the open meridian. Fix a nonzero constant m. Define the actual Cartesian fields
S=(r cos(q),m r sin(q),f),
Y=(-2B cos(q)^3,2B sin(q)^3/m,Z cos(2q)).
Let P=3r'B+rB' and D=3r''B+rB''. Primes refer to the same material x. Choose Z=P/(2f'). Direct differentiation gives
S_q dot Y_q=0,
S_x dot Y_q+S_q dot Y_x=(P-2f'Z)sin(2q)=0,
S_x dot Y_x=(D-P f''/f')cos(2q)/2.
Thus the difference between the two actual Gram matrices of S+Y and S-Y has only its xx entry, equal to2(D-P f''/f')cos(2q). In particular D-P f''/f'=0 gives exactly equal endpoint metrics.

For a compactly supported real control chi, set
v'=P chi,
r_tilde=exp(-v)r, B_tilde=exp(3v)B,
L'=6(rB'-r'B)chi+12rBP chi²,
f_tilde'=f' exp(L),
Z_tilde=exp(2v)P/(2f_tilde').
Take v=L=0 and f_tilde=f at a point before the support. There is no division by P, B or 1+a. The positive exponential preserves the sign of f', and r_tilde>0 wherever r>0.

Write W=rB'-r'B. The product rule gives the exact identities
P_tilde=3r_tilde'B_tilde+r_tilde B_tilde'=exp(2v)P,
D_tilde=3r_tilde''B_tilde+r_tilde B_tilde''
=exp(2v)[D+6Wv'+12rB(v')²].
Because f_tilde''/f_tilde'=f''/f'+L',
D_tilde-P_tilde f_tilde''/f_tilde'
=exp(2v)(D-P f''/f').
These identities also hold at every zero of P or B. They prove exact preservation of endpoint isometry when the base residual vanishes. For a finite input with nonzero base residual the new raw residual is multiplied by exp(2v); it is not unchanged, and normalization by the new endpoint metric must also be recomputed.

For the polynomial meridian form r=R U(x²)sqrt(1-x²), B=b(x)(1-x²)^(3/2), the three factors P,W,rB are polynomials in x when U,b are polynomials. Consequently compact piecewise polynomial chi gives explicit piecewise polynomial primitives v,L. Only the final integral defining f_tilde involves an exponential. No generated coefficient array is needed to define the transformation.

## Three exact moments restore both ends of a controlled band

Choose a closed band [a,b] strictly inside one material hemisphere, away from the poles and an open equatorial collar, and let chi vanish in neighborhoods of both endpoints. Integrate v and L from a. To leave the profiles identical to the original ones after the band, impose the three scalar conditions
M1(chi)=integral_a^b P chi dx=0,
M2(chi)=integral_a^b [6W chi+12rBP chi²] dx=0,
M3(chi)=integral_a^b f'(x)[exp(L(x))-1] dx=0.
Before the band the profiles already agree. The first two conditions make v=L=0 after it. The third fixes the accumulated height difference. Therefore r_tilde,B_tilde,f_tilde,Z_tilde agree exactly with the original profiles on both exterior open collars. All their Cartesian jets there agree, including those of the two genuine poles and the four equatorial material marks when the support is chosen as specified. The conditions can be imposed separately on a northern band and a southern band, giving six scalar conditions for two independent collections of controls.

This statement concerns the actual profiles, not merely matching integral invariants of the whole surface. Subsequent fixed transformations of the endpoint pair also leave its exterior data identical when their formulas are defined there.

## The three moment rows really have independent directions

Here is an exact sufficient condition, satisfied by the regular even k=2 shooting setting. Assume f(x)=Hx with H nonzero on (-1,1), r and B are even and real analytic there, r>0, and
B''+3(r''/r)B=0.
At each pole suppose r has a nonzero leading square-root coefficient and B a nonzero leading (1-|x|)^(3/2) regular coefficient. The base profiles then satisfy D=0.

At chi=0, the derivatives of the three moments are integration against the three functions
P(x), 6W(x), 6W(x)[f(b)-f(x)].
For the third row this follows by reversing the order in
integral_a^b f'(x) integral_a^x 6W(y)chi(y) dy dx.
On every nonempty open band inside the positive hemisphere these three functions are linearly independent.

To prove this, first W cannot vanish identically. Otherwise B=c r for a constant c, and the differential equation forces r''=0; the two vanishing polar radii and r>0 contradict this. If a linear dependence had zero coefficient on P, it would make an affine function of x vanish wherever W is nonzero, so all remaining coefficients vanish. Otherwise the dependence says
P=(A+Cx)W
on the band. Analytic continuation makes this identity valid on (-1,1). P and W are odd, since r and B are even. The even part CxW must vanish, so C=0. The regular polar asymptotics give P/W tending to3 at either end. Hence A=3 and P=3W. This is equivalent to rB'=3r'B, so B=c r³ with c nonzero. Substitution into the differential equation gives
0=B''+3(r''/r)B=3c r(r²)''.
Thus r² is affine in x. Its zero values at both poles force it to vanish identically, again contradicting r>0.

Choose three distinct points of the band at which the value vectors of the three row functions are independent. Such points exist by the just-proved functional independence. Three sufficiently narrow smooth bumps around them give an invertible three-by-three moment derivative. The implicit-function theorem on, for example, C4 controls supported in a fixed compact subset of the band now solves the three correction coefficients as smooth functions of all remaining sufficiently small controls. The admissible controls form an infinite-dimensional local manifold of codimension three.

This is a local existence statement. It asserts neither a numerical size for that neighborhood nor the invertibility of an arbitrary preselected numerical basis. A finite implementation must evaluate its own three-by-three derivative and solve the nonlinear moments.

## What is and is not inherited

The identity r_tilde³ B_tilde=r³B is pointwise. Where P is nonzero, the derivative of r³B equals r²P and is nonzero. Therefore a small nontrivial change there cannot be just a common radial reparametrization of both r and B: such a reparametrization would have to fix the strictly monotone function r³B and hence fix x. The explicit transformation supplies genuine new profile degrees of freedom. This is not, by itself, a theorem that the two endpoint images are noncongruent for every control.

If the original endpoint maps are closed C² embeddings, then sufficiently small C4 controls satisfying the moments retain their C² charts, immersion and embedding. Any strict geometric inequalities that are open under the resulting C² perturbations persist locally; their permissible numerical radius is not supplied here. An endpoint diameter or normal-tube certificate for a different finite word cannot be copied to the new one. The equal-metric statement applies to the new pair, while a finite movie between it is still a separate problem.

The older additive B+P³alpha construction and its complete four seven-step native returns are in [the endpoint transport ledger](../notes/2026-12-09-native-registered-endpoint-transport.md). Its full source/proof package is8b68812f50a6bd0eaca88ffb9b179b21dd01f275,16192 UTF8 bytes. Root checked that proof and all source, including its exact factor: the whole Gram difference is2D0 cos(2q), whereas2(S_x dot Y_x)=D0 cos(2q). The current exponential construction is different and admits the cap-preserving moment argument above. Its new numerical budgets are recorded separately when they finish; no common-g movie or task completion is claimed.
