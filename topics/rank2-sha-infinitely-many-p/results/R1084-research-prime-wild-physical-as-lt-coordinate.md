# R1084：真野环类层的Artin–Schreier、Lubin–Tate坐标与完整微分读取

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**真实局部坐标与完整原微分读取已证明；主目标未完成。** 下文将唯一反圆分p扩张、实际CM同源核、完整prime-to-p类群迹和原389旗号放在同一坐标中，给出W的两个真实微分系数。尚未证明它在无穷p上的值非零。

Continue with [the actual wild ring-class Bockstein](R1084-research-prime-wild-ring-class-sha-criterion.md) and [its full integral local logarithmic test](R1084-research-prime-wild-full-logarithmic-test.md) at K=Q(sqrt(-p)), E=389a1. Keep its finite Kolyvagin tests, the full h_K trace P, the half Artin translate making cP=-P, and all the original 389 flags. This section computes its local functional, without asserting its value nonzero.

1. Explicit coordinate in this very ring class field. Write theta=sqrt(-p) in K_v. Choose a root of v^p-v=1/theta. Then w=1/v satisfies w^p+theta w^(p-1)-theta=0, Eisenstein over K_v. Give its root field the integral valuation v_L(w)=1, so v_L(p)=2p. For j=0,...,p-1 the translate v+j solves the equation to precision at least p+1 in this valuation: the worst mixed term is p j v^(p-1) of order p+1, the pure constant error j^p-j has valuation at least 2p. In the polynomial at v+j+Y all coefficients in positive powers of Y are integral and the linear term is a unit. Hensel gives the actual root v_j=v+j+O(w^(p+1)). The roots are distinct and in the same degree-p extension. Identifying automorphisms by their translation modulo w^(p+1) identifies the Galois group with (F_p,+). The lift of the quadratic involution taking theta to -theta and v to -v sends this group to its inverses. It is the actual local ring-class extension: (K_v^x tensor F_p)^- is one-dimensional. Indeed valuations give only the plus line, residue units have p-prime order, and on U^1 the logarithm is an isomorphism to theta O_K since e=2<p-1, with one plus and one minus line. Local class field theory gives uniqueness of the cyclic degree-p extension inverted by the quadratic involution. The given local ring class extension has this property. For a prescribed reflection c all p roots are permuted, and exactly one has c(v)=-v (translation labels give j -> j_0-j). Choose this root and choose sigma with v^sigma=v_1; changing the cyclic generator scales the mod-p first derivative by a unit. Thus c(w)=-w, z=w^2, and for every j
  sigma^j w=w/(1+jw) mod w^(p+3).
The minpoly of z is exactly z^p+p(1-2z^h+z^(p-1)), h=(p-1)/2, obtained by squaring v^p-v=1/theta. This monic degree-p Eisenstein polynomial is in the actual plus field. In the notation of the preceding proof A=-1, c_h=-2 and c_(p-1)=1. Both the Galois substitutions and the trace coefficients are now calibrated in one coordinate.

Let L0=log_E P, and l_j its coefficients modulo w^(p+3), which is an equal-characteristic quotient since p+3<2p. (The established valuation v_L(L0)>=3 ensures integrality.) The previous equation is J sum C_k w^(2k)=L0, with J=sigma^((p+1)/2)-sigma^(-(p+1)/2). At w^3 one has l_3=-2C_1. At w^(p+2) the coefficient arising from w^(2k) is -2(1/2)^(p+2-2k) binom(p+1,p+2-2k) when k<=h+1. By Lucas it vanishes unless k=1,h+1; at both these indices it equals -1. Therefore l_(p+2)=-C_1-C_(h+1). Substitution in the true integral logarithmic test gives the exact residue
  W(P)=l_(p+2)-(a_p+2)l_3/2.
All intermediate C_k in this particular AS frame canceled; this does not discard lower terms in a different physical frame.

2. The points of the genuine isogeny kernel. At a fixed maximal-order Heegner parent, the p-divisible formal elliptic group has O_Kv-height one and its Lie action is the chosen CM embedding. Over the completed maximal unramified extension of K_v it is O_Kv-isomorphic to the Lubin-Tate formal O_Kv-module with [theta](X)=theta X+X^p, with the chosen special marking transported. This is the height-one canonical-lift uniqueness in Gross, Invent. math. 84 (1986), pp.321-326, and the parameter choice in Wewers, Asterisque 312 (2007), section 1.3, printed p.70 (the displayed LT parameter), together with the quasi-canonical isogeny construction of Theorem 3.2 and Proposition 3.5, printed pp.76-77. Wewers's general notation uses the residue size of the ramified quadratic field, here p. Teichmuller units u in mu_(p-1) act exactly by X -> uX since this linear map commutes with the displayed theta-series and has the correct tangent.

Fix a genuine downward p-line and take an actual point with LT coordinate xi_2 generating it, and xi_1=[theta](xi_2), which is a nonzero theta-torsion point. Thus xi_1^(p-1)=-theta. All nonzero points of the line are precisely u xi_2 for u in mu_(p-1) (these are the rational p-adic unit scalar representatives modulo p). Direct substitution shows that v=-xi_2/xi_1 is a root of the equation of part 1. For this line the entire finite flat kernel divisor, in this coordinate, has Weierstrass ideal
  X^p-xi_2^(p-1)X = X^p+dX,     d=theta v^(p-1)=w/(1-w^(p-1)).
Indeed over the fraction field the p roots literally coincide; the defining polynomial is monic, and the kernel is the flat schematic closure. Changing the Teichmuller generator scales both xi's by the same unit. Composing the embedding of the marked formal group into the LT model with a genuine [1+s theta], s in Z_p, permutes the possible roots v_j transitively: on theta^2-torsion the element 1+s theta runs through all shifts of a transverse line, and fixes the theta-torsion generator. Hence one can attach the very c-antisymmetric root of part 1 to the prescribed, already oriented physical line, without changing its underlying algebraic subgroup or asserting that the LT isomorphism is defined over Q_p. Changing this common coordinate also changes its transported coordinates at every parent.

Use the actual p-prime part B of Pic(O_p): choose for every maximal class the representative ideal prime to p and 389 whose ring-class Artin symbol is its unique prime-to-p lift. Such lifts exist by the ideal description of the ring class group. Applying the associated prime-to-p isogenies to the complete flags gives precisely the set of maximal-class parents, with the chosen descendant line transported at each parent. Transport the formal parameter through each of these actual formal-group isomorphisms. Thus all ideals are allowed their true degree, Lie multiplier and 389 flag; the word 'same' for d means equality after this very transport, not equality of independently scaled Neron coordinates.

Modulo w^(p+3) the parent parameter theta=w^p/(1-w^(p-1)) is w^p and theta^2=0. The parent elliptic curve and its prime-to-p flag are the true canonical lift modulo theta^2. Each child is the quotient of that parent by the genuine finite flat subgroup with equation X^p+(w+w^p)X. These statements are compatible with first passing to a sufficiently large unramified fine base and then descending the physically traced point. Subgroup quotients commute with this base change. This gives the actual truncated deformation of every point in the whole CM trace. It does not identify a formal subgroup equation with the full quotient isogeny's normalized target parameter.

3. Differential reading with no fractional logarithmic residue. Use an odd parameter T on the target short Weierstrass model over Z_p, so [-1]T=-T. The whole point has T(P) of order at least three. Its logarithm is sum_(n>=1) B_(n-1) T(P)^n/n. Modulo w^(p+3), terms with p not dividing n can be evaluated from the genuine characteristic-p group-law trace, and no n with 3n>p+2 contributes. Among terms with p dividing n the only possibly contributing index is n=p, by 3n-2p v_p(n)>p+2 at all other positive multiples. If T(P)=b_3 w^3+O(w^4), then
  T(P)^p/p = -b_3^p w^p mod w^(p+3).
To verify the precision, mixed terms in the p-th power all have a factor p and order after division at least 3p+1. The next pure term after division has order at least 2p. Finally w^(2p)/p=-1+2w^(p-1)-w^(2p-2). Consequently this fractional term contributes to neither l_3 nor l_(p+2); it cannot be discarded when reading l_p itself.

Let Omega be the pullback of the invariant differential on E by the actual summed and translated map over the truncated arc just constructed. Equivalently it is the sum of the pullbacks through the physically traced points. This operation is independent of choices of a lift of the arc modulo w^(p+3) for all coefficients of dw through degree p+1. With H=a_p mod p, one has exactly
  2W(P)=[w^(p+1)](Omega/dw) -(H+2)[w^2](Omega/dw)/3 .
Indeed the two relevant logarithmic coefficients can be differentiated in the regular truncated polynomial, and 3 and p+2=2 are units. Since Omega vanishes to order at least two, this is also the constant term of Cartier(w^-2 Omega) minus (H+2)/3 times the constant term of w^-2 Omega in this actual frame, with the residue Frobenius understood. The summed coefficients descend to F_p. This is a specific linear functional of the complete CM isogeny trace at the original marked point. The calculation does not give its nonvanishing for an infinite set of study primes.


## Coordinate change and source verification

If the actual kernel coefficient itself is used as parameter, then
$$
d=\frac{w}{1-w^{p-1}}\equiv w+w^p,\qquad
w\equiv d-d^p\pmod {d^{p+3}}.
$$
In this equal-characteristic quotient $dd/dw=1$ through the required degree. Writing the same physical differential as $\Omega=F(w)\,dw=G(d)\,dd$, and using $\operatorname{ord}_wF\ge2$, gives
$$
[d^{p+1}]G=[w^{p+1}]F-2[w^2]F,\qquad
[d^2]G=[w^2]F.
$$
Consequently the identical complete functional is
$$
2W(P)=[d^{p+1}](\Omega/dd)+\frac{4-H}{3}[d^2](\Omega/dd).
$$
This is a change of coordinate on the original arc. It is not an assertion that the quotient target deformation parameter equals $d$.

The canonical height-one parameter is read directly in Wewers, [*Canonical and quasi-canonical liftings*](https://smf.emath.fr/system/files/filepdf/AST_2007__312__R1_67-86.pdf), §1.3, printed pp.69–70; the displayed exponent is the residue-field size of the ramified quadratic local field. The actual finite subgroup quotient is Theorem 2.1, printed pp.73–74; the quasi-canonical construction is §3, especially Theorem 3.2 and Proposition 3.5. The Artin–Schreier model, its precision, the two surviving coefficients, and the displayed functional are calculated here from the physical field and point. No independent choice of one favorable branch at every CM parent is permitted.
