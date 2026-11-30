# R1084：原Hasse修正的真两入射矩阵与推后首除p

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

保E389原q、全部PGL框架和固定level整g_p线。计算真实两入射矩阵及其首除p，明确除法发生在全部目标推送之后。源中相应真边差模p非零，故本文不提供源格可除性，也未完成原完整CM读数的映射。

Use the [rank-one unit proof](R1084-prescribed-unit-original-hasse-edge-trace.md) and its E=389a1, p, q, f, g=g_p, N, w=p-1. Set k=w+2=p+1. Write e(E_w f)=u g, b=a_q(g) and a=a_q(f), with q+1 of p-adic valuation one and a=0 modulo p^2. The complete G_q projects to m_q g with m_q=u(q^(-w)b-a)/(pw). The generator u is a unit; at the permitted choices of q one can prescribe v=b/p mod p freely. This proof computes actual pushforwards onto THAT fixed-level g-line. The mod-p identification of its normalized generator is g/A=f. It separates division of a pushed vector from division in the source.

## The two integral incidence coefficients

Let Y have full projective q frames, with all determinant components, over the fixed 389 curve X. There are q+1 line indices. Let B=q(q-1) be the order of the stabilizer of a line in PGL_2(F_q); the degree from full projective frames to the marked line correspondence is B. One can make all constructions on a common auxiliary fine tame marking. Pushing down that fixed marking only multiplies the applicable comparisons by its fixed degree, a p-unit; alternatively work with the modular stack throughout. At h even, for the isogeny psi_i of the ith q-line use the weight-h map

  D_i^h=q^(-h/2) psi_i^*.

It includes pullback from the indicated target as well as the isogeny map on the Hodge line. At h=2 this gives exactly curve pullback of the weight-two differential under Kodaira--Spencer. The reverse q-isogeny is the adjugate: psi_i^dual psi_i=[q], so normalized weight maps along the two opposite edges multiply to 1 (a central [q] diamond on a more finely marked model is kept, and is trivial for our pulled forms on X_0(389)). Normalized maps multiply on products of forms with the weights added. The full outgoing sum from a vertex is q^(1-h/2) T_q on weight-h forms, by the usual Hecke normalization as (1/q) times the sum of unnormalized Hodge pullbacks.

On Y form the actual holomorphic weight-k sections
  tau_i = [(q^(-w/2) D_i^w E_w)-E_w]/(pw) times D_i^2 f.
Their integrality is the Hasse edge construction. Let P_l^k be the reverse normalized weight-k push toward the terminal vertex of the lth edge: transport the Hodge section back along the dual isogeny, then sum all source frames leading to the given target. This is defined integrally since q is a p-unit, and there is no reciprocal frame-stabilizer factor in P_l^k. Compose P_l^k with e on the fixed target curve. Full PGL_2 permutation of the actual frames, which is why all Weil components are used, shows that there are only two results:
  e P_l^k tau_i = A_1 g if i=l,   A_0 g if i!=l.
For a more highly marked fixed tame curve this is the corresponding trace to the original tame curve. No splitting of an old Gram matrix is involved.

For i=l, the first term of tau_i transports back to q^(-w/2) E_w f at every reverse neighbor. In the second term the f factor returns to the fixed f and the reverse edges sum E_w with its normalized eigenvalue
  q^(1-w/2)(1+q^(w-1)).
Each reverse edge has B full frames with the given l label. Therefore
  A_1=B u q^(-w/2)(1-q^w)/(pw).

For the other coefficient, sum tau_i over i before pushing the lth target. This is G_q pulled back from the vertex forgetting q. Applying P_l^k to that vertex pullback makes B times the full normalized q-neighbor Hecke operator in weight k. This push commutes with the fixed-level projector e after that sum. Hence
  A_1+q A_0=B q^(-w/2) b m_q.

These two formulas determine the entire actual incidence matrix, including its signs and multiplicities. They are identities over Z_p on the one full integral eigenspace, not merely entrywise congruences between separately normalized characteristic-zero lines.

## A division after push

Put t=(q+1)/p mod p, epsilon=(-1)^(w/2). Then j(q)=-t, q^(-w/2)=epsilon mod p, m_q/u=v/w=-v mod p. Thus
  A_1/(B u)=epsilon t mod p,   A_0=A_1 mod p,
  (A_1-A_0)/(p B u)=-epsilon(t^2+v^2) mod p.
For this last equality use q(A_1-A_0)=(q+1)A_1-B q^(-w/2)b m_q. For any given nonzero t, choose v!=0 with v^2+t^2!=0. This excludes at most three residue values and is permitted by the simultaneous Galois selection. In that case both the common constant entry and the signed first divided entry are units. In particular, for any two actual distinct q-lines i,j the vector indexed by l obeys

  ( e P_l^k(tau_i-tau_j) )_l /p
        = ((A_1-A_0)/p) (e_i-e_j) g.

The signed vector is divisible by p in the full target integral product. The right-hand side generates the indicated difference line there. One may take i=sigma j to get precisely the incidence index delta e_j of the q-Cartan.

There is a separate integral obstruction in the source. Work directly with the holomorphic weight-k sections tau_i and the full residual f-block of that space. This argument needs no extension of tau_i/A as a regular differential on the flagged curve. The block projector commutes with the frame group and with the vertex pullback, since both commute with the away Hecke operators. The full sum of their reductions has nonzero m part: it is the vertex pullback of m_q A f. The forgetful map in prime-to-p level is generically etale and dominant. Pullback of this nonzero section is nonzero even if the cover degree is divisible by p.

In fact the reductions of tau_i in the m-block span a copy of the full permutation module M=F_p[P^1(F_q)]. To see injectivity, any nonzero G=PGL_2(F_q)-submodule of M contains the constant vector. Here are details. The invariant vectors in M are exactly the constants k1. In the augmentation A0 of M the quotient A0/k1 is absolutely simple: on the additive F_q subgroup its nontrivial characters each occur once and the multiplicative group permutes them transitively. Moreover Hom_G(A0,k)=0 since invariant functionals on M are multiples of the sum and H^1(G,k)=0 (abelianization has order 2). Hence a nonzero submodule of A0 that avoids k1 cannot map isomorphically to A0/k1: that would split A0 and give a nonzero functional from A0 to k. A nonzero submodule of M disjoint from A0 would be a trivial line by the augmentation map; all trivial lines are already in A0 since q+1=0 in k. This proves the assertion about submodules. The map M -> forms sending the line i to its reduced section is G-equivariant. The constant vector maps to the nonzero vertex pullback, so its kernel is zero. In particular tau_i-tau_j itself is NOT p-divisible in the source lattice. This pinpoints exactly where division in the displayed signed-vector identity takes place. An arithmetic formula making the physical mixed logarithmic moment effect that division after push has not been proved.

## 规范与算术欠项

The actual holomorphic tau_i are obtained from the [same Hasse edge construction](R1084-tame-hasse-counterterm-actual-edges.md); their full sum is the already-proved G_q. All q(q-1) frame multiplicities stay in the two incidence entries. The target projector and its normalized g_p are integral by the [fixed-level unit theorem](R1084-prescribed-unit-original-hasse-edge-trace.md).

The permutation-module argument can be read after extending the residual field: on the additive F_q subgroup the augmentation modulo constants consists of the q-1 distinct nontrivial characters, each with multiplicity one, and F_q^times acts transitively on them. The unique trivial submodule of the full permutation representation is its constant line. Therefore the nonzero image of that line proves injectivity without assuming semisimplicity of the PGL_2 module in characteristic p.

For the prescribed original q class one has t=-2 mod p. Selecting v different from zero and with v²+4 nonzero is allowed by the same Galois construction. The displayed signed push is then an actual unit times delta e_j, when i=sigma j. Identifying this target division with the physical p denominator of the original full mixed logarithmic moment is the next required arithmetic step.
