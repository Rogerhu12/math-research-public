# R1084：研究素数深一整测试、全野迹成本与原循环线湮灭子

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

中心类和A在原Z[P¹(Z/p²)]上严格为零；它在深一类型格上经全部真范数/野迹所得p⁴单位不能返回原mixed M1。另一方面本文的非对角一阶变动确回原split切向量，Gee原定理也付真实389p⁴q²全局型。原绝对非中央比较另行继续。

The integral central correspondence constructed in Section 5 below is zero on every original cyclic line. On the regular depth-one type its fully traced entry has exact valuation four. Both statements concern the very same correspondence. They preclude transferring the entry to the original mixed Heegner point by a central Hecke action. The uncentralized tangent calculation in Section 3 compares the variation of the two tests; their absolute values still require a geometric comparison.

## 1. The two integral representations

Let p>=5, R=Z/p^2, G=PGL_2(R), k=F_{p^2}, and let O be the unramified Witt ring of k extended by zeta=mu_p primitive, with uniformizer pi=zeta-1. Choose an identification R^2=W_2(k), e1=1, e2 independent of 1 modulo p. Write bar x=x^p on k, and [x] for its multiplicative lift. Choose delta in k^times with bar delta=-delta. Multiplication by delta is the matrix gamma over F_p. Let K1=ker(G->PGL_2(F_p)), identify it with the additive matrices modulo scalars by 1+pB, and let T0 be the Teichmuller nonsplit torus, of order p+1. On J=T0 K1 put

  chi_c([z])=[bar z/z],     chi_c(1+pB)=zeta^{c tr(gamma B)},     c in F_p^times.        (1)

Both formulas descend by scalars and agree under conjugation in J. Let U_c=Ind_J^G chi_c be the O-lattice of functions v(jg)=chi_c(j)v(g), with R(h)v(g)=v(gh). Its rank is p(p-1). Over the fraction field it is irreducible: K1 has distinct characters indexed by the orbit of c gamma, and the stabilizer of such a line is J. This is the strongly cuspidal type of Ito--Mieda--Tsushima, formulas (7.12)--(7.14) in https://arxiv.org/pdf/1109.5265 . Their geometric realization is in l-adic cohomology for l different from p.

Let C be the upper triangular subgroup. The physical source is M=O[G/C], the cyclic rank-one direct summands of R^2. Write n(s)=1+sE21. The actual open cyclic lines above the split ordinary point are n([u](1+p)^j)e1, u in F_p^times, 0<=j<p. The operator on both representations is the same integral element

  W=sum_{u,j} j n([u](1+p)^j).

The two omitted residue lines are the two split horizontal directions. If the local Artin origin is changed, its derivative is translated accordingly. The complete mixed-point comparison in the public result keeps those original origins separately.

There is one double coset J\G/C: the nonsplit torus acts simply transitively on P^1(F_p). J intersect C is the upper triangular part of K1. Its character (1) is nontrivial, since a regular elliptic matrix has nonzero lower-left entry. Thus Hom_G(M,U_c)=0. Over O/pi^r the invariants at this stabilizer are exactly pi^{r-1}O/pi^r, so all the homomorphisms are killed by pi. Moreover Ext^1_{O[G]}(M,U_c)=O/pi. Indeed use Shapiro twice and then inflation-restriction along the nontrivial cyclic character of order p: the kernel is finite, acts trivially and has no maps to the torsion-free additive O. For the cyclic quotient the norm is zero and the coboundaries are (zeta-1)O. The extension is represented by (chi_c(b)-1)/pi. The reduction of (1) has a unique C-invariant vector up to scalar, normalized to value 1 at identity, given by v0(g)=bar a/a for a=g e1 mod p.

## 2. The full first Gauss entry

For an arbitrary lift v in U_c of v0 the vector (pi/p)Wv is integral. First take c=1. For columns a=g e1 mod p, b=g e2 mod p put t=a/b in k\F_p and u0=t/bar t. Left cosets J\G are parametrized by t, with each u0 in mu_{p+1}\{1} occurring p-1 times. Write c_g=tr(gamma gE21g^-1). In the basis (a,b) this is the coefficient of a in delta b, hence c_g=2delta/(t-bar t), always nonzero. At each nonzero s mod p the inner j sum is multiplication by

  sum_{j=0}^{p-1}j zeta^{c_g s j}=p/(zeta^{c_g s}-1).

The reduction after multiplying by pi/p is therefore

  X(g)=c_g^{-1}(bar b/b) sum_{s!=0}(s+bar t)/(s(s+t))
      =c_g^{-1}(bar b/b)bar t/t^2.                                      (2)

Here sum_{s in F_p}1/(s+t)=-1/(t^p-t); separating the two simple fractions gives (2). For c arbitrary divide (2) by c. These statements include all p(p-1) coordinates and every lift.

Let D0 be the diagonal split Teich torus, h=diag(1,1+p), and w the interchanging permutation. Let e_- be D0 averaging followed by (1-w)/2, both with unit denominators. X is right D0-invariant and X(gw)=-u0^2 X(g); the reduction of (pi/p)e_-Wv is thus Y=(1+u0^2)X/2. Use the contragredient obtained by the coefficient automorphism on O acting on k by bar and on zeta by inversion, normalizing on that side with its own conjugate uniformizer. The genuine full induced-lattice pairing is the unaveraged sum over J\G. Pointwise

  X bar X=(u0+1/u0-2)/(4 delta^2).

Summing on mu_{p+1}, with the missing term at 1 zero, gives sum X bar X=1/(2delta^2) and sum Y bar Y=1/(4delta^2). For the latter multiply by (2+u0^2+u0^-2)/4. The exponents in this finite sum have absolute value at most three.

The true wild torus norm N=sum_{a=0}^{p-1}R(h)^a acts in the induced coordinates as p times projection onto d_g=0, where

  d_g=tr(gamma gE22g^-1)=-delta(t+bar t)/(t-bar t).

This is a literal integral selector N/p on the chosen induced lattice. It does not give division by p on arbitrary modular Jacobians or integral modular form lattices. The surviving u0=-1 orbit has sum Y bar Y=1/delta^2. In addition to this p from N, the original W, before normalization in (2), has the factor p/pi.

## 3. The original split tangent and the nonsplit matrix coefficient

For every k_B=1+pB one has (R(k_B)-1)Wv in p U_c. At c=1 its quotient by p reduces coordinatewise to tr(gamma g B g^-1)X(g). Pairing with the opposite v0 rather than X gives the linear functional

  sum_g tr(gamma g B g^-1) X(g) conjugate(v0(g))=-(B22-B11)/2.           (3)

Indeed X conjugate(v0)=(1-u0^-1)/(2delta). Both factors together in the functional are invariant under conjugating B by the split Teich torus, so the two off-diagonal entries drop, and scalar B is zero. For E22 the pointwise product is -(1+u0^-1)/2. Each u0!=1 occurs p-1 times. Its sum is -1/2. The c in the character derivative cancels its inverse in (2).

On the original lines k_B changes j by B21/u+B22-B11-B12 u. In the action on a weighted sum the coefficient transforms by the negative of this shift (relabel the terms). For any given residue line L, the trace of its p true cyclic lifts, after modular parametrization to the supersingular target with a_p=0, is -d_*, from T_p d_L=a_p d_L=d_*+sum_{C->L} d_C; d_* is the common full [p]-kernel quotient, with its transported marking. This identity is in the Jacobian homomorphisms, and on normalized Heegner points one uses the original cuspidal normalization and complete trace as in the mixed-source result. The original derivative is therefore (p-1)(B22-B11)d_* over k with the above labels. Equation (3) recovers the same split covector up to the displayed unit. It determines changes, not an absolute value of the original local logarithm.

## 4. Canonical lifts and the full wild Galois trace

For the following absolute finite entries specify the lift. If the columns of g mod p are a,b, let g0 have columns [a],[b] in W_2(k). Write g=(1+pD_g)g0, allowing the scalar ambiguity, which has trace zero against gamma. Set

  v_c(g)=[bar a/a] zeta^{c tr(gamma D_g)}.

The section g0 is equivariant under left Teich units, right split Teich units, and right exchange of columns. Changing a representative by any scalar does not change v_c. These are true vectors of U_c and they form a single cyclotomic Galois orbit over W(k). Denote by v_c^dual the inverse unit-valued function, in the contragredient induced lattice.

Consider the sum over c of <W v_c,v_c^dual>. This is the actual trace over the wild coefficient characters (without division by p-1). For each fixed coset and nonzero slope s in F_p put x=t/s and

  C_p(x,1)=([x]+1-[x+1])/p mod p.

The functional phase at index j is zeta^{c c_g s (j-j0)}, with
  j0=-Tr_{k/F_p} C_p(x,1)/2 in F_p.
To see this, normalize b to 1 by the left torus. Modulo the contribution from D_g, which cancels in the dual pairing, the endomorphism measuring the new column lift kills 1 and sends t+s to s(C_p(x,1)+j). Its trace against multiplication by delta is delta s(Tr C_p(x,1)+2j)/(t-bar t). The tame multiplier is R=(x/bar x)(bar x+1)/(x+1). Pairing with the right-w translated dual gives the same phase (the section commutes with exchange) and tame multiplier R'=(bar x+1)/(x+1). The split tame average already fixes the vectors on this side. Exact Fourier orthogonality gives for either multiplier, after division by p, the tame lift times j_rep-(p-1)/2, where 0<=j_rep<p represents j0. In particular division by p is paid termwise by summing the full wild orbit. 

Here is the full residue computation. Write v=x/(1+x), L(v)=sum_{i=1}^{p-1}v^i/i. The binomial formula modulo p^2 for the pth power of [x]+1 gives C_p(x,1)^p=L(-x). The finite-log identity L(-x)=-(1+x)^p L(v) follows from (1-y^p-(1-y)^p)/p. Hence 2(j_rep-(p-1)/2) equals modulo p

  1+L(v)/(1-v)^p+L(v)^p/(1-v).

One has v in k\F_p, R=v^{1-p}, R'=(1-v)^{1-p}. With either multiplier the constant term sums to 1. For each of the other two terms the contribution on F_p\{0,1} is -1: G(v)=L(v)/(1-v) is a polynomial of degree <p-1 with G(0)=0 and G(1)=1. For R the full sums over k\{0,1} of both nonconstant terms are zero. Writing Q=p^2-1, the first is minus the coefficient at p-1 of L(v)(1-v)^{Q-p} (use R=v^{Q+1-p}), namely -sum_i1/i=0. For the second change v to v^p. The required coefficient is at Q-(p-1) in the same polynomial, equal to the coefficient at p-1 by reciprocity: L(v)=-v^p L(1/v) and Q-p is odd. Both polynomial summands used in the two power sums vanish at 0 and 1. For R' the first full sum is zero by the degree bound on L(v)(1-v)^{Q+1-2p}; the second, after Frobenius, is G(v) on k\{0,1}, of sum -1. It follows that the full nonconstant-plus-constant sums on k\F_p are respectively 3 and 2. Since there are p-1 choices of s, the results are

  (1/p) sum_c <W v_c,v_c^dual> = -3/2 mod p,
  (1/p) sum_c <e_- W v_c,v_c^dual> = -1/4 mod p.                         (4)

Notice that the entries after applying the wild coefficient trace are in the unramified coefficient ring; the preceding congruences are modulo p there.

## 5. The full split norm, the central correspondence and its physical annihilator

Applying the entire N before pairing cuts down to x^p=-x, x!=0, and contributes exactly p. On these lines R=(x-1)/(x+1), R'=-R, so that e_- retains R. One has Tr C_p(x,1)=sum_{m=1}^M x^{2m}/m with M=(p-1)/2. On x^{p-1}=-1 expand 1/(1+x)=(1/2)sum_{k=0}^{p-2}(-x)^k. Thus sum R=0 and sum R x^{2m}=-1 for 1<=m<M, zero for m=M. It follows that

  (1/p^2) sum_c <N e_-W v_c,v_c^dual> = -H_{M-1}/2 = q_p(2)-1 mod p,      (5)

where q_p(2)=(2^{p-1}-1)/p. For the last identity, (2^p-2)/p=sum_{i=1}^{p-1} binom(p,i)/p equals sum (-1)^{i-1}/i=-H_M mod p, and 1/M=-2 mod p.

If the c-entry before summing is multiplied by zeta^{ck}, then j0 is shifted by -kx/delta. Since sum R x=1 on these same lines (the term k'=p-2 in the geometric expansion), the right side of (5) becomes q_p(2)-1+k/delta. There is an integral central realization of an odd difference of these shifts. Choose a nonsplit Teich class s with theta(s)=[bar s/s] different from its inverse, and b in k with Tr(delta b)=k!=0. Let A be the class sum of s(1+pb) minus the class sum of s^{-1}(1+pb) in Z[G]. If s has order greater than two, its centralizer in PGL_2(R) has order p(p+1). Its mod-p centralizer is the nonsplit torus and the integral centralizer is its smooth lift. Each class has size p^3(p-1). In the induced character formula exactly the two torus embeddings contribute, giving

  A|U_c=p^2 (theta(s)-theta(s)^-1)(zeta^{ck}-zeta^{-ck}).

Consequently the unaveraged sum of <A N e_-W v_c,v_c^dual> is divisible by p^4 in W(k) with quotient congruent to 2k(theta(s)-theta(s)^-1)/delta, a nonzero element of F_p. The four p factors are the full wild coefficient trace, the geometric wild split norm, and the degree-two cost of the integral central class sum.

Nevertheless A=0 exactly on the complete original permutation module Z[P^1(R)]. Each conjugate in either class sends every line to one whose reduction differs from the original. G is transitive on ordered pairs with different reductions, and for a fixed first line there are p^2 possible second lines. Each class acts on every such coefficient by the identical integer p(p-1), and fixes no pairs with equal reductions. Subtracting gives zero on every vector over Z. In particular no division of this original central correspondence, even after increasing the precision of the mixed source, can transport the nonzero deep entry computed above. The surviving issue is a noncentral integral geometric tangent comparison.

## 6. An actual prescribed global type

For the fixed non-CM E=389a1 exclude finitely many research p, take a good supersingular p>=11 with residual image containing SL_2(F_p), and take q as in the mixed source, in particular q=-1 mod p, p||q+1 and residual Frobenius has eigenvalues 1,-1. For every c!=0 there is a weight-two form of conductor 389 p^4 q^2, trivial central character, congruent to E, with the above p-type, a prescribed primitive anticyclotomic order-p character at q, and the original Steinberg component at 389.

Indeed at p the unramified quadratic local extension admits a crystalline Lubin--Tate character of labeled weights (1,0) reducing on inertia to omega_2. Tensor with the finite two-part character having tame reduction omega_2^{p-1} and wild restriction (1), making its residual inertial character omega_2^p. Induction gives residual supersingular E[p] (up to the unramified normalization fixed by the determinant). In detail wild inertia is trivial on the irreducible residual E[p], the two Frobenius-conjugate inertial lines determine it up to the square of the interchanging Frobenius, and its determinant fixes that square. Choose the unramified value of the inducing character to make the determinant cyclotomic. The determinant on inertia is already cyclotomic, since the two finite characters multiply to one there. This is a potentially Barsotti--Tate nonordinary local lift. At q use induction from the unramified quadratic extension of the prescribed anticyclotomic tame character, with uniformizer value -q in arithmetic weight-two normalization. Its residual Frobenius has precisely the required two eigenvalues. At 389 take the Steinberg component through E; the original residual unipotent is nontrivial, fixing the Steinberg sign for p>2. Other finite places are unramified. Gee, Automorphic lifts of prescribed types, Prop. 3.1.5, Remark 3.1.6 and Cor. 3.1.7 (https://www.ma.imperial.ac.uk/~tsg/Index_files/prescribedlifts.pdf), gives the modular lift with those components. Residual absolute irreducibility over Q(mu_p) follows from the large image. The original weight-two good-at-p form supplies its modularity hypothesis. The unramified quadratic rectifier is unramified even in positive depth, hence changes no compact unit character: Bushnell--Henniart, The Local Langlands Conjecture for GL(2), sections 19,20,34, and Loeffler--Weinstein, Remark 3.11 (https://math.stanford.edu/~conrad/JLseminar/refs/LW.pdf). The two local conductors are respectively 4 and 2 by unramified induction.

For clarity the epsilon signs use an additive character of conductor zero and unitary normalization. At p the unramified quadratic inducing character on the uniformizer has unitary value -1, whose square is +1. In the conductor-two Gauss sum write a unit as [z](1+py). Summation in y forces z=c delta (or its negative if the additive convention is reversed). Its Teich lift has trace zero, so the remaining additive phase is 1, and its tame multiplicative value is -1. The induction lambda factor for an unramified quadratic extension and this additive character is +1; hence w_p=-1. At q the normalized residual-character Gauss sum on F_{q^2} is +1: the character is trivial on F_q^times and takes value 1 on the trace-zero line (its quotient label has order at most two). Summing the character over projective lines, the trace-zero line contributes q-1 and the others together contribute +1. The uniformizer factor is -1, giving w_q=-1. The Steinberg sign at 389 and the archimedean sign are both -1. The global sign is therefore +1. This proves existence and the stated local normalization, without asserting central-value nonvanishing or realizing Section 3 as the absolute original second Fermat moment. All extra denominators above refer to the explicitly specified induced lattice.
