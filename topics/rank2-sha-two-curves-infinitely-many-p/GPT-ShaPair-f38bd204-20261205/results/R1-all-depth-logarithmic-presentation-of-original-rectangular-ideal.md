# R1. Logarithmic-size exact presentation at every depth of the original rectangular ideal

**Proved intermediate result.** This extends the actual pooled rectangular obstruction of [053b R50](../../Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md) and the shallow cyclic presentation of [a31e79c4 R1](../../GPT-ShaPair-a31e79c4-20261205/results/R1-six-dimensional-exact-original-rectangular-presentation.md), not a replacement source or a computation of the exponent of the ambient quotient instead of the selected class. It also supplies an all-depth extension past the restriction in [47c5e0bd R1](../../GPT-ShaPair-47c5e0bd-20261205/results/R1-exact-content-sensitive-order-in-the-original-shallow-square.md).

## Statement

At an eligible ordinary prime p use the exact Igusa charts, two strip laws and principal source of R50, after its unramified coefficient extension W. Put n=p-1, a=(1+p)^n, h=floor(N/n), k=floor(M/n). For each positive integer h define r_h by the greedy construction below; r_h <= 1+floor(log_n h). If h or k is zero the pooled quotient is zero. Otherwise the actual rectangle modulo its pooled image has an explicit presentation over W with at most 6 r_h r_k generators and 12 r_h r_k relations. Every relation and the selected original class can be written by finite rational interpolation and the actual two Euler denominators. This computes the exact original local order exponent at arbitrary N,M from the same c20,c11,c21 of the shallow theorem, with no new source coefficients. The number of generators is logarithmic in each window, rather than proportional to its length. The arithmetic height of its entries is not asserted to be logarithmic.

## 1. All-depth integral interpolation in the original principal jet

Let X={x^n:x in Z_p}. By Hensel lifting (the derivative n is a unit), X is the disjoint union of 0 and the shells p^(nj)(1+p Z_p), j>=0. The positive principal jet has integral dual
 I_h={P(u) in Frac(W)[u]: deg P<=h, P(0)=0, P(X) subset W}.
Indeed the dual of the positive Amice jet is the lattice of integer-valued polynomials in x of degree <=N and vanishing at zero, with basis binom(x,m) for m=1,...,N by ordinary finite differences. The normalized tame projector gives precisely the polynomials in u=x^n. R50 identifies the pooled image on the principal block with powers of D, where the adjoint of D is P(u) -> P(au)-P(u). On every other tame pair at least one of the two generator differences is invertible (its characteristic-zero eigenvalues are units), including for arbitrarily long jets.

Start the interpolation nodes with 0. In shell j take nodes u_(j,b)=p^(nj) a^b consecutively for b=0,1,... . If m_j are the numbers already selected from the shells, select the next node in a shell minimizing
 C_j=nj+n sum_(i!=j) min(i,j)m_i +(nj+1)m_j+v_p(m_j!).
Ties are resolved by the smaller j. All costs are nonnegative integers and C_j>=nj, so the minimum is attained. This is an actual greedy p-ordering: the first term is the distance valuation to 0, the second accounts for all other shells, and in the same shell write u=p^(nj)a^z for z in Z_p. The difference valuation to u_(j,b) equals nj+1+v_p(z-b). The product of z-b for 0<=b<m_j has valuation at least v_p(m_j!), by integrality of the binomial polynomial, and equality occurs at z=m_j. Thus the displayed cost is the minimum on the full shell. No reduction modulo p or arbitrary truncation of the nonunit points is made.

Write z_0=0,z_1,...,z_h for the resulting ordered nodes. For i>=1 the polynomial
 B_i(u)=prod_(0<=b<i)(u-z_b)/prod_(0<=b<i)(z_i-z_b)
takes integral values on all X by the minimizing property; B_0=1. Its evaluation at the chosen nodes is lower triangular with diagonal 1. Conversely any integer-valued polynomial of degree <=h can be expanded by successive evaluation at these nodes, subtracting integral multiples of B_i at each step. Thus the B_i are an integral basis (exclude B_0 for I_h), and evaluation at z_1,...,z_h is an integral isomorphism I_h -> W^h. This works over W, not just Z_p; the valuations of the rational normalization factors are unchanged.

The valuation w_i of the denominator of B_i is exactly v_p((ni)!). In one direction, substitute u=x^n: every integer-valued polynomial of degree <=ni in x has leading coefficient in ((ni)!)^(-1) W by the binomial basis. In the other direction the normalized average n^(-1) sum_(zeta in mu_n) binom(zeta x,ni) is integer-valued, is a polynomial in x^n of degree i and has leading coefficient 1/(ni)!. Subtract its constant if needed. The basis just established forces its leading coefficient times the denominator of B_i to be integral. These two inequalities prove equality. In particular w_i<=i, since v_p((ni)!)<=ni/(p-1)=i.

The occupied shell count is small. When the K-th nonunit node is chosen, the product of differences to zero and the K-1 earlier nonunit nodes alone has valuation >=nK, hence nK<=w_i<=h. Thus the number of positive nonunit nodes after h steps is at most floor(h/n). Moreover their subsequence divided by p^n is precisely the same greedy construction starting at zero: distances to unit nodes contribute zero, while scaling adds nK to the candidate cost independently of the candidate nonunit shell. Our tie rule is compatible with the shift in shell index. Iterating, the number in shells j>=s is at most floor(h/n^s). Therefore no occupied shell has index >floor(log_n h), proving the stated bound on r_h.

## 2. Integral cyclic-chain presentation

Let L_jb(u) be the ordinary Lagrange polynomial at u_(j,b) for the full node list including 0, and let delta_jb denote evaluation at u_(j,b) in I_h^dual. The preceding integral isomorphism shows L_jb belongs to I_h and delta_jb is a basis of the actual primal jet. This is important: a Lagrange polynomial at an arbitrary selection of nodes need not be integer-valued.

Use a formal variable S acting by D. Write e_j=delta_j0. Exactly (1+S)^b e_j=delta_jb for 0<=b<m_j because multiplication of u by a advances the node. Hence S^b e_j, 0<=b<m_j, is also an integral basis: the conversion from (1+S)^b is unitriangular. Set
 R_j(S) e = S^(m_j) e_j - sum_(i,b<m_i) L_ib(u_(j,m_j)) (1+S)^b e_i
                       - sum_(b<m_j) (-1)^(m_j-b) binom(m_j,b) (1+S)^b e_j.
Every coefficient is integral. This is exactly the relation obtained by expanding S^(m_j)=((1+S)-1)^(m_j) and interpolating evaluation at the next node, with the *following sign convention*: the lower terms in that expansion are added, not subtracted, when forming the value of S^(m_j)e_j. Accordingly the relation used in the presentation is
 S^(m_j)e_j - sum_(i,b<m_i) L_ib(u_(j,m_j))(1+S)^b e_i
             - sum_(b<m_j) (-1)^(m_j-b)binom(m_j,b)(1+S)^b e_j = 0.
The W[S]-module with generators e_j and these r_h relations maps to the primal jet. The W-span of S^b e_j for b<m_j is stable under S by the relations and thus spans the whole presented module. Its images are a W-basis of the actual jet, so no extra relations exist. This proves the presentation integrally at every depth.

For the first h=p nodes, all nodes are in the unit shell: the successive unit costs 0,...,p-1 compete with the first nonunit cost p-1, with the tie resolved in the unit shell. Thus this presentation is cyclic for h<=p, one block beyond the previous shallow result. The characteristic polynomial is prod_(i=1)^h(S-(a^i-1)) by evaluation on u^i. At h=p+1 the first nonunit node enters and a second generator is required mod p: at N=p^2-1, reduction of the positive binomial dual is exactly the functions on Z/p^2Z vanishing at zero by Lucas' theorem and triangular evaluation. The tame invariant quotient has two unit-principal orbits, the unit orbit of length p and the nonunit orbit of length 1, so D has two Jordan blocks. This illustrates why extending the single cyclic presentation blindly is invalid.

## 3. Quotient, selected class, exact order

Reduce the first axis presentation modulo S^3 and the second axis presentation modulo T^2. Their tensor over W is the actual pooled quotient, since quotienting the tensor by the sum of the two image lattices is exactly the tensor of their cokernels. As a module over A=W[S,T]/(S^3,T^2), it has r_h r_k generators e_j tensor e_l, the first-axis relations tensored with every second-axis generator, and the second-axis relations tensored with every first-axis generator. Multiplying each of the 2 r_h r_k relations by the six basis monomials of A gives the stated W-presentation. It has full row rank: both dilation operators become invertible after inverting p on the positive principal jets (each eigenvalue a^i-1 is nonzero). The relation signs and products can be implemented using only finite polynomial arithmetic.

It remains to identify the actual source in this presentation. Use the centered shell extension E of the normalized tame average of the unit point mass at (1,1), precisely as in a31e79c4 R1. R50's commuting shell maps L_1=(pi^(-1),barpi), L_2=(barpi,pi^(-1)), and common weight eta=epsilon/pi are kept, in the same Igusa chart. If a fixed local frame scales either label by a unit, use the correspondingly transported point mass and source coefficients; equivalently work in R50's unscaled labels. On the monomial u^i v^j (i,j>=1), the actual extension has moment
 E(u^i v^j)=1/[(1-eta pi^(-ni)barpi^(nj))(1-eta barpi^(ni)pi^(-nj))].
This follows by summing the two independent geometric series of the strip pushforwards; each ratio has positive valuation since both indices are positive. The denominators are units. Thus
 q_(ib,jc)=E(L_ib(u)L_jc(v))
is computed by expanding these two finite Lagrange polynomials and the above exact moment formula, not by approximating the unknown source measure. All q are integral by the bounded shell extension and the proven integrality of the Lagrange polynomials.

In the tensor presentation E has coordinate polynomial
 E_(i,j)(S,T)=sum_(b<m_i,c<m_j) q_(ib,jc)(1+S)^b(1+T)^c.
R50's actual unit-square principal Mellin function F acts on E, since extension commutes with multiplication and continuous measures are determined by the positive moments in this centered chart. Powers converge on the finite jets: D is nilpotent modulo p because all its characteristic eigenvalues a^i-1 are divisible by p. Thus the exact original source after taking the two quotient powers is
 X_(i,j)=(c20 S^2+c11 ST+c21 S^2T) E_(i,j)(S,T) in A.
Unconditional order two removes the three lower coefficients; higher terms are killed by S^3,T^2. In particular only the constant and two linear coefficients of the explicitly computed E_(i,j) are needed. This retains both original Euler factors, all shells, and the original normalized coefficients. It does not assume that the shell extension is cyclic when r_h>1.

At h,k<=p both axes are cyclic and E is a unit in the finite local ring W[S,T]/(P_h(S),P_k(T)): its constant coefficient modulo (p,S,T) is E(uv) mod p=1, since D^i evaluation on u (and D^j on v) is divisible by p for positive i (respectively j). Hence it can be used as the cyclic generator, giving the same six-dimensional original presentation as the shallow theorem, now also at h=p or k=p. This does not extend the earlier shallow content formula without redoing its valuation calculation, since a^p-1 has valuation 2.

Finally let B be the rectangular W-relation matrix just described and X the selected source column. If b and b' are the minimum valuations of the full-row-size minors of B and [B|X], respectively, Smith normal form over W gives exactly
 v_(mathfrak p)(mathfrak b_(N,M,d))=b-b'.
Indeed the index ratio of the two relation lattices is the length of the cyclic module generated by the source class. The unramified extension preserves the valuations. The logarithmic dimension bound holds uniformly at all depths; the entries may contain large interpolation denominators and their integral cancellations, and no global height or minor nonzero estimate follows merely from the dimension bound.

## Scope

This is an actual all-depth integral compression of the R50 selected class, not a new infinite-prime nonvanishing theorem. In particular it provides no independent lower bound on the support of the original ideals. Both usual Sha goals remain open. The more direct R64 full-angle tensor and R66 physical trace obstruction from #85 remain independent routes; no implication from this interpolation to their required horizontal nonvanishing has been proved.
