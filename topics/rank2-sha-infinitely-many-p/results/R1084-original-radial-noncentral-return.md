# R1084：原开放径向线的非中央整回返与实际Heegner第二矩

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

这是原开放循环线到完整End(τ)再返回的实际非中央整算子。全wild迹精确付一个p，奇normalizer部分给可逆对称卷积；原全Heegner函数λ保留，故最终回的是同一M1。该等式本身尚未独立证明带λ的矩阵系数非零。

根复核纠正了初稿中r Ad(w)i的j+l指标：对称卷积取S+S0、质量U=(p−1)³/2。下面是已纠正全文，未发布旧差号版本。

Let E=389a1, K=Q(sqrt(-7)), and take the study primes p and auxiliary q of the [original mixed p²q proof](R1084-mixed-p-squared-fermat-moment.md). In particular p>=11 is supersingular for E, is split in K, and q is inert in K with the indicated two nontrivial Frobenius offsets modulo p^2. Keep either of the two true ordered 389 directions throughout. Use the same G=PGL_2(Z/p^2), tame nonsplit character theta, full wild family U_c, canonical column lifts v_c, and dual vectors v_c^dual of Sections 1 and 4 of the [depth-one integral calculation](R1084-integral-depth-one-tests-and-annihilator.md). This construction provides an exact local matrix-coefficient functional equal to the original second Fermat moment with its actual Heegner logarithms. The logarithms remain essential inputs.

## 1. The literal source and two Laurent-polynomial maps

Let A=Z_p[C_p] with basis e_j, j in Z/p. Identify e_j with the sum of the p-1 physical lines n([u](1+p)^j)e1, for u in F_p^times. Never include the two horizontal residue lines. The split wild element h=diag(1,1+p) gives h e_j=e_{j+1}, and swapping the columns w gives w e_j=e_{-j} on the actual lines. The split Teich torus acts trivially on A. In particular A^h is the single norm line Z_p sum e_j, on which w acts trivially, so (A^h)^-=0 also over F_p. The same statement for every quotient of A is neither assumed nor needed.

Use the standard integral induced lattice in U_c. Set U=direct sum_{c!=0} End_O(U_c); use Ad(h) and Ad(w), i.e. conjugation by the actual group matrices, on U. Define i:A -> U and r:U -> O[C_p] by

  i(e_j)_c=sum_{u!=0} R_c(n([u](1+p)^j)),
  r(P)_l=sum_{c!=0} <Ad(h^{-l})P_c v_c, v_c^dual>.

All pairings are the unaveraged sums over J\G. The maps are linear and h-equivariant, because conjugating the lower unipotent by h multiplies its coordinate by 1+p. The adjoint action, rather than a choice of h-eigenvector lift of v_c, is important. Restrict to the split tame invariant part in U; the i(e_j) are already in it since the full tame slope sum is used, and averaging before r on other inputs costs only the unit p-1. Extend scalars on A as needed. Put

  i'=(i+Ad(w)i w)/2,       r'=(r+w r Ad(w))/2.

Then both maps are equivariant for the split normalizer. Here w h w=h^-1 in the projective group. In particular this symmetrization does not identify the upper unipotent w n(s) w with n(s^-1). Only their effects on the geometric labels with the correct original stabilizer give the earlier source formula w e_j=e_{-j}.

## 2. Exact integral convolution and its inverse on the odd lattice

In k=F_{p^2} write x^p=bar x. For x outside F_p put

  j0(x)=-Tr(C_p(x,1))/2,     C_p(x,1)=([x]+1-[x+1])/p mod p,
  R(x)=(x/bar x)(1+bar x)/(1+x).

Define S_j=sum_{x:j0(x)=j}[R(x)], and S0_j=# {x:j0(x)=j}, where S0 here denotes an array, not its entry at zero. Both arrays are in Z_p: conjugating all coefficients is the permutation x -> x^p, fixing j0(x). For v=x/(1+x), x -> v is a bijection of k\F_p and R=v^{1-p}; each (p+1)st root other than 1 occurs p-1 times. Consequently

  C=sum S_j=-(p-1),      C0=sum S0_j=p(p-1).

The exact coefficient kernel of ri is (p-1)(pS_{j-l}-C), mapping e_j to its lth coordinate. Indeed the two-column Teich lifting formula gives (for a fixed true pair of coset and slope) the phase zeta^{c c_g u (j-l-j0(x))}, whose sum over all c!=0 is p times the indicator at the unique j0 minus 1; its tame multiplier is exactly the Teich lift [R(x)]. Every x occurs p-1 times. For the map r Ad(w)i the l,j entry uses i(e_{j+l}), since h^{-l}w=w h^l. Conjugation by w then replaces both the test seed and its dual by their w-translates. Their wild column section is identical because swapping columns preserves D_g. The new input and output tame parts use the unchanged second column of g n(s). Their ratio is therefore exactly 1, and the coefficient kernel becomes (p-1)(p S0_{j+l}-C0). These are full conjugate sums in Z_p before reducing.

On the odd sublattice A^-=(1-w)A/2 the two constant kernels kill all inputs, since their mass is zero. In the expansion 4 r'i'=ri + r Ad(w)i w + w r Ad(w)i + w ri w, the two middle terms have S0 indices l-j and j-l respectively. Both have positive sign. Thus r'i'(A^-) lies in p A^-. The normalized exact operator is convolution, on A^-, with the symmetric Laurent polynomial

  K(z)=(p-1)/4 sum_j (S_j+S0_j)(z^j+z^{-j}).

The first and last operators symmetrize the S convolution, and the two middle operators symmetrize the S0 convolution. Its mass is

  U=K(1)=(p-1)(C+C0)/2=(p-1)^3/2,

a p-adic unit. The group ring Z_p[C_p] is local with maximal ideal (p,h-1), so K is invertible integrally, and its inverse is again symmetric. This is an isomorphism after the one actual factor of p in r'i'. All operations were defined on unnormalized endomorphisms. No inverse of a full-Hecke congruence matrix or a split-wild norm on arbitrary cohomology is used.

## 3. The original absolute Fermat reading

Let D=sum_{j=0}^{p-1}j e_j and D^-=(1-w)D/2. Exactly,

  D-D^-=(p/2)(sum_j e_j-e_0).

Over F_p[C_p], (h-1)D=-sum_j e_j and (h-1)^2D=0; D^- and D have the same reduction. Since K is symmetric, K(h)-U belongs to (h-1)^2 even before passage to the cyclic quotient, using its symmetric Laurent representative. Hence

  r'i'D^-=p U D^- mod p^2 A.

Take the original E-valued Heegner arithmetic evaluation on each open e_j, including every tame slope u and every indexed q-neighbor i, with exactly the earlier q weights I_i, the original Artin origin a_i, and transported 389 flag. Compose with the formal logarithm on E(L) projected away from prime-to-p reduction, and denote the resulting Z_p-linear functional by lambda. All lambda(e_j) are in m_L: the target is supersingular and the residue field degrees needed for the centers have prime-to-p reduction order as in the mixed proof (over any finite residue extension a supersingular elliptic curve has no geometric p-torsion), and e(L)=p(p-1)<p^2-1 gives the full logarithm lattice on its formal group. No assumption on the vanishing of any individual q summand is made. With the local notation A_p, M0 and M1 of the mixed p^2q proof this gives

  lambda(r'i'D^-)=p U (A_p M0-p M1) mod p^2 m_L.

When M0=0 mod p in the unramified center coefficient ring, v(A_p)=(p-1)/p, so the first term on the right lies in p^2 m_L. Consequently

  lambda(r'i'D^-)/p^2 = -U M1 mod m_L.                                  (1)

This is the actual absolute second reading. In particular the local unit U is uniform and the h-invariant ambiguity from the original norm line is removed. Equation (1) retains the arithmetic outer vectors: by the definition of r, they are the sums, over the full j orbit, of lambda(e_j) times the conjugates of the genuine rank-one functional v_c tensor v_c^dual, with the symmetrization written in Section 1. The pairing against those vectors has not been identified with a bare local Petersson norm or with a nonzero global central value. The integral central class sums that annihilate every original line cannot replace them.
