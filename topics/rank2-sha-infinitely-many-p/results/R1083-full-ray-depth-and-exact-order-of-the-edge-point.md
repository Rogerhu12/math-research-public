# R1083：完整射线深度与原点精确阶

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本文只登记已核清的构造、恒等式与条件结论；主目标未完成。**

原Γ0几何给固定常数乘(q+1)/m消Y_q；全Cp^a真Kummer/Bockstein保留其实际p阶。最大深度v_p ordY_q=v_p(q+1)给通常全Sha[p∞]=0，未证明出现。

[真源](R1083-constant-weight-cm-cross-axis-and-integral-zero-base.md)、[完整Y_q](R1083-constant-weight-cm-harmonic-edge-current.md)。

Keep the constant-weight CM cross-axis hypotheses with E=389a1. Fix a prime q with the stated CM tame type of order m in {3,4}. Write n=q+1. At this point no coefficient prime has been chosen. On the true fine mixed-389 chart let

    Y_q = sum over all directed marked edges e of
          ((zeta_e - bar zeta_e)/Delta_K) gamma(P_e),                 (1)

where Delta_K=sqrt(-3) or 2i. This is the honest sum of geometric points (or of their arithmetic-orbit traces) with integer coefficients. One may use a fixed auxiliary fine level independent of q; compared to the native Gamma_0 sum it multiplies by a fixed finite factor with the usual stabilizer masses. For example, a full tame fine level prime to 2*3*389*q removes stack stabilizers, the finite group of that marking acts and both original elliptic quotients descend. Remove the finitely many coefficient primes dividing this fixed group and the elliptic stabilizer orders. The varying Gamma_1(q²) is not a chosen part of the definition of (1): the theta maps and the full local coefficient already descended through its diamond quotient to the ordered split-Cartan problem. That diamond index is prime to every odd p|n. All transformations used below include the actual arithmetic q-endpoint P_e and the original degeneracy. The point in (1) belongs to E(F_{q²}) and is anti-invariant for q-power Frobenius. The weight is integral and depends on q and on the indicated modular maps only. In particular changing the later coefficient prime does not change Y_q. Choose the concrete A_q, and one honest native modular map for each q. Composing it with a minimal rational isogeny from the optimal model only has a p-unit effect at the allowed inert p.

## 1. A coefficient-prime independent torsion bound

Consider on the common true characteristic-zero curve the rigidified Poincare line bundle of A_q x A_q, pulled back by the two actual 389 maps, with [delta] inserted in one leg. Take delta=sqrt(-3) or i. As in the constant-weight bottom proof the normalized point obtained by pushing its divisor along gamma has zero image in E(K) tensor Q. Here we choose actual integral maps, the Poincare divisor normalized along both origins, and a cusp whose image on E is 0 for the base-point correction. The class is therefore a torsion point over K for maps on the native curve. On a fixed auxiliary marking use the complete trace down to the native curve, equivalently the pullback of this same line bundle and finite pushforward with its fixed degree. Let T_0 be the exponent of the finite group E(K)_tors. This constant is independent of q.

After passage to a semistable extension, all three elliptic targets have good reduction; the maps and rigidified line bundle extend, after resolving the source regularly. Specialization of intersection with this line bundle commutes with proper pushforward to the good elliptic scheme. In concrete terms on the geometrically reduced special fiber the result is the sum of the pushforwards from its irreducible components of the divisor class of the restricted line bundle. This also follows from intersecting the Cartier divisor c_1(L) with the full special fiber cycle [C_0]=sum_i[C_i]. It does not require a line bundle on a nodal fiber to be determined by its restrictions. In particular torus gluing makes no extra zero-cycle term in this pushforward. On a vertical component both elliptic CM maps are constant: their group-homomorphism parts vanish since the primitive m-inertia of A_0 cannot occur in the Igusa Jacobians, by the exact action computed in the edge manuscript. A map from a connected smooth curve to an abelian variety whose Jacobian homomorphism is zero is constant. Thus the line bundle restricts trivially there. Extra resolving rational components are likewise constant on both CM legs. On a horizontal the first map is constant with value gamma(P_e). The degree of the Poincare bundle pulled back along (L_1,delta L_2) on D_e is

    deg(L_1+delta L_2)-deg L_1-deg(delta L_2)
       = Tr_{K/Q}(delta zeta_e)
       = delta Delta_K b_e,

up to the single sign from the chosen polarization convention. Translation constants leave degree invariant. The actual cover Y_e -> D_e has degree n/m, without removing its p-part. Consequently

    [T_0 * |delta Delta_K| * (n/m)] Y_q=0.                           (2)

Here |delta Delta_K| is 3 or 2 respectively. If using a coarse convention with denominators from fixed tame stabilizers first multiply by their fixed common multiple. In (1), on the fixed full fine chart, this clearing has already occurred. In particular outside a fixed finite set every prime dividing ord(Y_q) divides q+1 and its exponent is at most v_p(q+1). Since Fr_q Y_q=-Y_q, the point also has order dividing q+1+a_q(E); this follows integrally by applying the Frobenius quadratic polynomial to Y_q. Thus after the one fixed multiplier its order divides gcd(q+1,a_q(E)). Neither statement gives a lower bound.

## 2. Reading the top and bottom unramified groups integrally

Let p be a sufficiently large allowed inert coefficient prime, p|n, and let a=v_p(n)>=1, d=n/(m p^a) a unit at p. K has class number one and its units have order prime to p. The full p-part of the tame q-ray has degree p^a and is totally ramified at q. The coefficient augmentation is exactly the original physical face on the identical curve. Use labels in Z/p^a: the two selected embeddings have opposite Artin orientations, the coefficient of sqrt(ab^{-1}) at the identity uses equal labels, and simultaneous tame translation gives

    sum_i z_{ii}=sum_j z_{0j}.

Indeed the leftover subscript is +/-2i and 2 is a unit. Inertia acts trivially on the unramified target H^1_ur(L,T). The same group-ring and semistable proof of the edge formula applies with p^a in place of p. One can make the stable extension with no extra p-part after this L: in the cyclic tame quotient of order (q²-1)/2 the p-Sylow has exactly this order, and a uniformizer in the Kummer description can be chosen to represent its precise local p^a-line. The other tame and fine normalizations can be handled as in the full-trace manuscript.

It is important here that the evaluation is available at all p-adic precisions. At level p^j on the first elliptic curve use the Kummer torsor [p^j] rigidified at the origin, and pull it back by the native modular map gamma. Its evaluation at the good special point is literally the Kummer class of gamma(P_e) with coefficients E[p^j]. On the two dual geometric CM tests use their corresponding coefficient line (dual to the selected Frobenius/CM scalar), so that each test is an arithmetic invariant over the full local ray. This applies even when its untwisted eigenvector is not fixed modulo p^j. The two ordered CM scalar lines cancel the Tate pairing in the target, since psi_q psi_q^c=Norm exactly. On the compactly supported non-Eisenstein component these arithmetic lifts are unique by H_c^0=0; at the first cusp their origin normalization gives precisely the preceding Kummer evaluation, with the forgetful map to proper cohomology. Integral specialization of the geometric theta tests holds before reduction: the node residue maps have the wrong weight for the pure true CM subrepresentation and have torsion-free target. The primitive tame component removes the graph and vertical geometric classes. Arithmetic restriction to each horizontal and the relative trace then compute the full H^1(k,E[p^j]) for k=F_{q²}, by cd_p(k)=1. In particular this gives more than tests by invariant scalar vectors modulo p. The finite groups satisfy Mittag-Leffler and inverse limit gives the unramified integral Tate-module coordinate.

On the tail the integral relation pi^*pi_*=d N uses N=sum over the full p^a-group. The elliptic quotient maps and the augmentation are surjections on the integral Tate lattices as in the edge manuscript. Therefore pi_* b_0=d c_1 L_1^*u_+, pi_* c_0=d c_2 L_2^*u_- for two global units, and the Weil pairing of the two primitive eigenlines is again a unit. Combined with the single 1/d of the adjunction and Delta_K/2 of antisymmetrization this proves

    y_top = U_{p,q} Kum(Y_q)
        in H^1_ur(L,T)=T/(F-1)T,   U_{p,q} in O^x.                  (3)

The unit is fixed for the whole marked edge sum; independently assigned units per edge would not suffice. It includes d, not 1/p or a normalized trace of p-power order. Here F=Fr_{q²}, T=T_pE tensor O and Kummer identifies E(k)[p^infty] tensor O with H^1(k,T). This follows also immediately from Lang's theorem and the finite-level Kummer sequence for the good elliptic curve over the finite residue field.

Now truly corestrict (3) to the ray of degree p. Unramified coordinates in a totally ramified Galois extension of degree p^{a-1} are multiplied by p^{a-1}: restriction is the identity on residue cohomology, and corestriction after restriction has this degree. All unramified classes at the upper field are such restrictions because T is unramified and the residue field is unchanged. Hence

    y_1=p^{a-1} U_{p,q} Kum(Y_q).                                    (4)

Corestricting once more to the bottom gives p y_1=0, since the physical augmented bottom is integrally zero. This agrees with the p-primary content of (2).

## 3. The Bockstein removes the second Frobenius precision condition

For any integral T as above F-1 is rationally invertible, without any assertion on its two Smith exponents. The map

    (T/(F-1)T)[p] -> (T/pT)^{F=1},
    y -> p(F-1)^(-1) y_tilde mod p                                  (5)

is an isomorphism. Existence of the integral displayed vector is equivalent to py=0. Changing the representative adds p times a vector of T. A fixed residue vector v lifts to v_tilde in T, and (F-1)v_tilde/p represents its inverse image. This is the inverse of the connecting homomorphism of the unramified cyclic Frobenius group.

To identify the actual derivative rather than only the order, use the true degree-p Shapiro class and its tame normalization in the unsmoothed-q cube. The integral bottom representative can be chosen identically zero, because its class is integrally zero and augmentation on zero-cochains is onto. Choose the upper unramified representative whose inertia value is zero and whose arithmetic Frobenius value in the Shapiro module is N y_tilde; the upper residue group is the same and the chosen Frobenius can be taken in the upstairs subgroup. Comparing it with the simultaneously augmented representative adds the coboundary of B. Augmenting at Frobenius gives

    (F-1) aug B = -p y_tilde,

and the first derivative evaluated at a tame generator tau is -epsilon aug B modulo p. One may carry this calculation in the integral one-face complex, and subsequently use its reduction in the degree-p cube; residual changes of representatives do not alter the singular coordinate. Thus b_q(tau) is exactly epsilon times (5) applied to (4). In particular its nonzero value is equivalent to y_1 nonzero as a p-torsion class, even if y_1 happens to map to zero in the ordinary quotient modulo p. No invertibility of (F-1)/p is needed in this calculation.

Under the single condition

    v_p(ord(Y_q))=v_p(q+1)>=1                                      (6)

the singular coordinate is nonzero. Moreover (6) and Fr_q Y_q=-Y_q imply that Fr_q on E[p] has the eigenvalue -1; since its determinant q=-1 mod p the other is +1, and the eigenvalues are distinct. Thus the rational unramified restriction on strict tests at q costs at most one dimension, precisely as required for the original t,u argument. The normalized cube with degree-p q and degree-p² split t,u applies to the corestricted systems: q-face equality persists, all t,u Euler factors are the true original ones, and the possible coefficient in the p^{a-1} corestriction was already included in (4). The established first-derivative criterion gives Sha(E/Q)[p^infty]=0.

Consequently it would suffice that the integers ord(Y_q), as q varies in one of the two indicated CM families, contain infinitely many DISTINCT allowed inert primes attaining the full exponent v_p(q+1). Establishing this assertion remains a global arithmetic question. The torsion bound (2), the existence of nonzero individual edge coefficients, and nonzero complex periods of some eigenlifts do not establish it.


## 根核补充：几何阶界的底空间

消去 Y_q 的几何除子计算直接在原来的 Γ0(q²)（等价的 split-Cartan）曲线上作出，与 LLZ 的 Γ1 射线全头比较分开。前者没有先作 q(q−1) 次框架迹再删掉该因子；后者仅在已知 p | q+1 时使用 q(q−1) 的 p 单位性。因此这里的阶界没有隐去一个会包含 p 的随 q 指标。
