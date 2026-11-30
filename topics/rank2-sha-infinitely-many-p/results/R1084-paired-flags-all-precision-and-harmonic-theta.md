# R1084：真实双旗、全精度ramified角对数与单一harmonic权

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**双真实旗给出的全部有限p进位与harmonic theta比较已证明；主目标未完成。** 原上一层项、所有父点、两389方向和Artin相位均保留。固定b时一个真正harmonic权已足够；全文没有宣称该完整系数非零。

Let E=389a1 and keep the original conductor-one 389 branch, K=Q(theta), theta^2=-p, and the research primes and Artin generator of the preceding full-tower and free-section results. Fix b>=1. Write B=Pic(O_K), h_K=|B|, alpha for the ordinary unit root and A_b=E(F_(l^2))/p^b. Choose an auxiliary inert good l with the prescribed Frobenius and all individual conductor-one parents zero in A_b, as in the free-section result. Its choice may avoid any further fixed finite set. With this convention Y_b=alpha^-b(X_b-alpha^-1 X_(b-1)), and loc_l Z_0=-D_b Y_b in A_b. In particular, the sign here is tied to gamma=[1+theta] acting on the affine coordinate by multiplication. The discussion below also works after applying any Z/p^b-linear scalar test on A_b. We make no assumption on Z_0.

1. A genuine trace-one test independent of bases at every original parent

For each a in B choose a different rational split prime r_a coprime to 2,389,p with one ideal over r_a in class a. Existence follows by Chebotarev in the Hilbert class field of K: degree-one primes of K with the desired Artin class have rational conjugate class a^-1. Before selecting l choose one actual conductor-p^b downward CM point z in the principal parent branch with the true 389 flag. Its parent of conductor one is the principal class. On the geometric supersingular 389-marked vertices in characteristic l put

 g(y)=(1/2) sum_a T_(r_a)(delta_z+delta_(w389 z))(y),

where every delta refers to the reduction, and T_r sums over cyclic subgroups with multiplicities. This is w389-invariant. Enlarge the finite set of l to exclude accidental intersections among the images of the finite collection of CM points and their r_a-neighbors involved in the proof, also excluding collisions with j=0,1728. All these points and maps are defined over a number field of finite degree for fixed p,b and the finitely many r_a. Prime-to-l isogenies specialize with all cyclic kernels, and two distinct points on the characteristic-zero modular curve specialize to different points away from a finite set. For the endpoints in question with automorphisms only +-1, reversing a cyclic isogeny preserves the multiplicity of edges by duality.

For an actual parent C with its 389 marking let M be the kernel of theta on C[p]. Let U run over the cyclic groups of order p^(b+1) with p^b U=M. The unique horizontal p-quotient C/M is canonically isomorphic to C through theta, preserving the 389 flag. The image U/M has order p^b, and its first edge must be transverse to the horizontal line in C/M. Conversely every such transverse cyclic subgroup in C/M has cyclic full inverse image in C. There are p^b of them and their targets are all the true conductor-p^b downward children exactly once. At any such child, an r_a-quotient equal to z must be horizontal: the child and z have the same imaginary endomorphism order O_(p^b). From z precisely the two ideals over r_a give the horizontal neighbors. They have maximal-order classes a and a^-1. Their reductions have the same edge multiplicities by the finite exclusions. For each old parent class the total of these two lists over all a is exactly two, with multiplicity even when a=1. All these ideal maps preserve the orientation at 389. The opposite-orientation delta contributes zero here and gives exactly the same count on the other 389 packet. Thus on each actual parent in either packet

 sum_(U over M) g(C/U)=1.

This choice involves no theta comparison, eigenprojector, level at r_a, or division by the p-primary orbit size. There is no uniform size assumption on r_a or l as p,b vary.

2. Intrinsic angular pairing on the entire integral quaternionic edge lattice

For a marked supersingular vertex s=(C,G) and an arbitrary line M in C[p], let R_s=End(C,G) and
 L_M={x in R_s: tr(x)=0, x mod p kills M and has image in M}, Q=Nrd/p.
Use T_p C to label cyclic subgroups. Let V=<u> range over primitive cyclic order-p^b lines transverse to M mod p and U=<v> over the order-p^(b+1) lines over M. In these labels u is primitive modulo p^b and v primitive modulo p^(b+1). Put
 f(V)=phi(C/V,G')-alpha^-1 phi(C/(pV),G''),
with pV the subgroup of order p^(b-1), and use the genuine descended 389 markings. All the original b-th layer children at a CM parent occur in this sum exactly once, with the previous-layer CM point pulled back according to the norm. The original first norm (a_p-1), and the following a_p X_j-X_(j-1) recurrence, give
 sum_V f(V)=alpha^b(1-alpha^-1) phi(s)=0 in A_b
at each actual parent. For all x in L_M define
 L_(u,v)(x)=-[u,xv/p]/[u,v] mod p^b.
The brackets are taken in the same determinant line. The denominator is a unit and xv lies in p T_p C. Replacing either generator by a unit multiple leaves the quotient invariant. Changing the lift of v by p^(b+1) or that of u by p^b preserves the value. Changing the basis of T_p C introduces the same determinant factor in both brackets and yields the identical functional. In the genuine integral basis (v,u), for lifts to Z_p, x=[[p a,h],[p k,-p a]], whence L=-a and Q=-p a^2-hk. Defining Q^*(L) as the squared dual norm for the inverse matrix of the quadratic form, we get Q^*(L)=-1/p exactly in Z_p for these lifts. The construction is thus covariant for all local changes of frames, including under tame isogenies of degree prime to p.

Define the restricted series
 lambda(X)=sum_(k>=0)(-p)^k X^(2k+1)/(2k+1).
For p>=7 it converges uniformly on Z_p, its reduction modulo p is X, and it preserves congruences modulo every p^b. Indeed each coefficient is integral with valuations tending to infinity. It equals (log(1+theta X)-log(1-theta X))/(2theta); lambda(1) is a p-adic unit. The integral additive index of the class of 1+theta X with respect to [1+theta] is lambda(X)/lambda(1), compatible at all levels. This follows from the p-adic logarithm on 1+theta O_(K_p), division by 2theta, and the quotient by rational scalars; residues of O_(K_p)^x are rational. The logarithm is an isometry there as v_p(theta)=1/2>1/(p-1). In particular reduction mod p^b gives the full index for relative conductor p^b.

At a parent and a physical norm-one x=theta, put w=xv/p. It is a primitive transverse generator in the horizontal p-quotient. Identify T_p C with a free O_(K_p)-lattice of rank one. Up to rational unit multiples u=1+s theta and w=1+t theta for s,t in Z_p. The relation x^2=-p gives v=-xw exactly and hence
 -[u,w]/[u,v]=(t-s)/(1+pst).
The brackets have been evaluated in coordinates 1,theta. The last expression is the affine parameter of (1+t theta)/(1+s theta). Thus lambda(L_(u,v)(x))/lambda(1)=index(w)-index(u). Any starting-line convention is common to both indices and drops out. Summing with the genuine two flag functions gives, at this parent,
 sum_(V,U) f(V) g(C/U) lambda(L_(u,v)(x))
   =-lambda(1) sum_V index(V) f(V) in A_b.
Here the first term of the difference vanishes by sum_V f(V)=0, and the second has exactly unit mass by section 1. An independent shift of the initial Artin label at each parent drops out by the same identity. Summing over all the parent classes is precisely the local formula for alpha^b lambda(1) loc_l Z_0. In particular this construction retains the previous-layer term, including the bottom endpoint at b=1.

3. A pure harmonic form for every precision, with uniform integral coefficients

For a fixed pair of flags choose a rational linear functional L_* on the positive definite rational ternary space R_s^0 approximating the preceding integral p-adic functional on the Z_p-basis of L_M modulo p^b. Such a lift exists by choosing integral approximations on a global lattice basis. The polynomial p Q^* has p-integral coefficients on this dual lattice, by the explicit local form. Thus p Q^*(L_*)=-1 mod p^b, and Q^*(L_*) is nonzero. Its real value is positive. There is no assertion of the false rational equality Q^*(L_*)=-1/p.

For odd n>=1 put m=(n-1)/2. Let A_0(n)=1 and
 A_(k+1)(n)= -(n-2k-1)(n+2k+2) A_k(n)/((2k+2)(2k+3)).
Define
 H_(n,L_*)(x)=sum_(0<=k<=m) A_k(n) Q^*(L_*)^(-k) L_*(x)^(2k+1) Q(x)^(m-k).
This is a genuine real harmonic homogeneous polynomial of degree n. Indeed for a real Euclidean coordinate system for Q, the zonal harmonic is Q(x)^(n/2) P_n(L_*(x)/sqrt(Q^*(L_*) Q(x))). This follows by the Legendre differential equation. Divide by the nonzero coefficient of L_* Q^m. Coefficient comparison gives exactly the stated recurrence, with final zero factor when k=m. Each A_k(n) has denominator dividing (2k+1)!; this follows by induction. For p>=7, k-v_p((2k+1)!)>=0 for all k, and it tends to infinity with k. Hence every individual summand is p-integral on the entire lattice, uniformly in n, despite the derivative of P_n at zero used in the real normalization. Its coefficient modulo p^b depends only on the p^b-classes of L_* and pQ^*(L_*), since the factor p^k clears the entire factorial cost. This proves that ALL Fourier coefficients modulo p^b, not only the designated first coefficient, are unchanged by a change of approximating rational linear forms or of integral bases.

Take n=p^(2r) or n=2p^(2r)-1 for r>=1. The numerator of A_k(n) with denominator (2k+1)! is an integer polynomial in n(n+1): (n-2j-1)(n+2j+2)=n(n+1)-(2j+1)(2j+2). Its formal value at n=0 equals (2k+1)!/(2k+1), as follows from the recurrence. Consequently for k<=m,
 v_p(A_k(n)-1/(2k+1)) >= 2r-v_p((2k+1)!).
On Q(x)=1, first take the exact local p-adic lift of L with Q^*(L)=-1/p. Termwise comparison with lambda(L(x)) gives precision at least 2r by integrality of k-v_p((2k+1)!). The omitted terms k>m have v_p((-p)^k/(2k+1))>=2r: indeed k>=(p^(2r)+1)/2 and for p>=7 one has v_p(2k+1)<=k/2 for k>=2 (from p^(k/2)>=2k+1), hence k/2>=2r in this range. Replacing the exact lift by L_* costs at most the specified modulus as above. Either single degree with r>=ceil(b/2) therefore recovers the entire true local angular logarithm mod p^b on Q=1; b=1 can also use the separate direct degree-one formula (lambda(X)=X mod p).

For clarity on other shells, at each fixed x of p-unit norm Q the two weight sequences have limits with common angular part
 sum_(k>=0) [(-p)^k/(2k+1)] L(x)^(2k+1) Q^(-k)
in the exact local integral lift. The respective outside factors are <Q>^(-1/2) and <Q>^(-1), where <Q> is its principal unit factor. Indeed m is divisible by p-1 in both sequences and tends to -1/2 or -1 in Z_p. Uniform convergence follows from k-v_p((2k+1)!) tending to infinity. If p divides Q(x), the limit in both cases is zero: for k<=m/2 the unused power of Q gives valuation at least m/2, and for k>m/2 the preceding factorial estimate tends uniformly to infinity. This comparison is for the same actual auxiliary vertex/flag functions at a fixed finite b; no identification of functions for changing b or l is used.

4. The complete signed coefficient, with both 389 orientations

Apply a scalar Z/p^b-linear reader Lambda:A_b->Z/p^b (and extend by scalars for the fixed quartic character). Lift all finite labels Lambda(f(V)), g(C/U) to their p-integral rational residues. For each vertex and line M sum over V,U the products of these labels and H_(n,L_*)(x), a harmonic polynomial of the same degree n. Form the actual lattice theta as in the preceding fixed-weight result, on L_M, x=1 mod 2R_s, with coefficient 2/|R_s^x| and periodic epsilon(t(x)) where t is the action on the 389 flag. It has weight n+3/2 on a congruence subgroup: Poisson summation for harmonic polynomials gives the harmonic additional power n, and the fixed-period functions at 2,389 are linear combinations of lattice cosets. All p denominators have already been accounted for. Only the genuine edge lattice determines the p-primary Fourier discriminant, of exponent p; the degree does not introduce a new local level. The complete reduction of this form is basis-independent and covariant for transport of the source and markings. This does not entail an eigenspace or a level independent of l.

At Q=1 the lattice vectors give the optimal embeddings of O_K as in Cornut-Jetchev, sections 4.4 and 4.10, Corollary 4.1 and Remark 6, https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf . Replacing x by -x negates its odd polynomial and its odd quartic epsilon. Passing to the other marked 389 packet by w389 negates f but preserves g and all the determinant ratios (the common determinant of the genuine 389 isogeny cancels); it negates epsilon on the represented integer 1. As in the preceding calculation each unordered embedding pair has exactly one specified Lie orientation, and only +-1 stabilizes an embedding. Both factors of two and all stabilizers are therefore as in the previous coefficient. In the generator and sign convention of sections 1-2, for the resulting actual theta Theta_(n,b,p,l) we obtain
 [q^1]Theta_(n,b,p,l) = 4 epsilon(t_0) alpha^b lambda(1) Lambda(loc_l Z_0 mod p^b) mod p^b.
Both n choices give this same complete coefficient. The positivity of a single spherical measure, individual nonzero cyclic-neighbor values or the existence of the two harmonic weight sequences does not by itself prove that the sum is nonzero. The original remaining question is whether the compact class Z_0 is nonzero for infinitely many research primes.


## 5. The auxiliary-prime prescription at every \(p^b\)

Here is the full-precision justification of the first paragraph. Put \(V_b=E[p^b]\), \(B=\operatorname{Pic}(\mathcal O_K)\), and \(M=H_K(E[p^b])\). In the original \(K=\mathbf Q(\sqrt{-p})\) research family, \(p\nmid |B|\). The intersection \(H_K\cap\mathbf Q(E[p^m])\) is \(K\): the special linear group is perfect and kills the solvable quotient, while the remaining cyclotomic extension over \(K\) is totally ramified at \(p\) and \(H_K/K\) is unramified.

Let \(P_a\) be every actual original parent. The original trace \(\sum_aP_a\) is torsion of order prime to \(p\); there is no \(p\)-torsion in this solvable class field by the same large-image argument. Adjoin actual \(p^b\)-division points of every \(P_a\). Over \(M\), their translation group is a \(B\)-stable submodule
\[
 W\subset V_b\otimes\operatorname{Aug}((\mathbf Z/p^b)[B]).
\]
Indeed the sum of chosen division points differs from the unique prime-to-\(p\) torsion division of \(\sum_aP_a\) by an element of \(V_b\), already in \(M\). The group \(B=\operatorname{Gal}(M/\mathbf Q(E[p^b]))\) fixes \(V_b\) and permutes the actual parents. Its averaging idempotent is integral, so \(W\), and every quotient of \(W\), has no trivial \(B\) summand.

If the class \(Z_0\bmod p^b\) has order \(p^j\), take its antecedent in \(H^1(K,V_j)\) under multiplication by \(p^{b-j}\). The vanishing of the relevant \(H^0\)'s gives the exact injection needed here. That antecedent has nonzero residual reduction: otherwise its order would be at most \(p^{j-1}\). Sah's lemma with the common central element \(-I\), followed by absolute irreducibility and Nakayama, shows that its finite cocycle field over \(M\) has full translation group \(V_j\). Since this is a class over \(K\), \(B\) acts trivially on that translation group. It therefore has trivial intersection with the parent-division translation field. This argument uses the actual finite fields, not a semisimplification of the \(p^b\)-module.

The common \(-I\) acts negatively on both translation groups and positively on the next congruence kernel for \(E[p^{b+1}]/E[p^b]\). Thus that congruence field creates no further intersection. Choose Frobenius to be actual complex conjugation on the entire old-division field, to be a translate \(h\,c\) on the antecedent's field with \((1+c)h\) nonzero, and to have matrix
\[
 \operatorname{diag}(1+p^b,-1-p^b)\pmod {p^{b+1}}
\]
on \(E[p^{b+1}]\). The restrictions are compatible. Chebotarev supplies actual inert good primes \(\ell\), avoiding any specified finite collision set. Its square is identity on every old division point, so every \(P_a\) is zero in \(E(\mathbf F_{\ell^2})/p^b\). On the Tate module the square minus identity is \(p^b\) times a unit matrix; consequently the \(p\)-primary group over \(\mathbf F_{\ell^2}\) is exactly \(V_b\), and the localization of \(Z_0\bmod p^b\) retains its full order \(p^j\). If no detection is requested, omit the antecedent field and the translation \(h\).

This proves simultaneously the finite-precision parent vanishing, the freedom to exclude all accidental CM collisions, and detection without a \(p\)-dependent loss.

## 6. Scope of the Fourier comparison

The construction refines [the fixed weight-\(5/2\) principal coefficient](R1084-full-ramified-jet-and-weight-five-halves-coefficient.md), using [the original entire wild tower](R1084-full-wild-anticyclotomic-tower-and-simple-zero.md) and [the two actual ideal sections](R1084-two-actual-ideal-sections-and-finite-steinberg-jet.md). For each fixed \(b\), the paired-flag reduction of **every** Fourier coefficient is independent of the chosen rational approximations. On the represented shell \(Q=1\),
\[
 [q^1]\Theta_{n,b,p,\ell}
 =4\epsilon(t_0)\alpha^b\lambda(1)\,
   \Lambda(\operatorname{loc}_\ell Z_0\bmod p^b)
 \pmod {p^b}.
\]
The weight is \(n+3/2\), with either \(n=p^{2r}\) or \(n=2p^{2r}-1\) and \(2r\ge b\). The outside limits on other unit shells are different, exactly as calculated in §3. This note neither identifies the coefficient functions for different \(b,\ell\) nor provides a nonzero coefficient of the required original class.
