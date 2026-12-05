# R1 — Geometric tails of the native shell Smith exponents and the all-prime global index

**Proved intermediate result.** We work on the actual R50 lattice and source, not a substitute. References: [053b R50](../../Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md), [f38bd204 R1](../../GPT-ShaPair-f38bd204-20261205/results/R1-all-depth-logarithmic-presentation-of-original-rectangular-ideal.md), and [8b6e1c27 R1](../../GPT-ShaPair-8b6e1c27-20261205/results/R1-saturated-cyclic-quotient-and-global-original-source-index.md), commits b0bae3cd736f899b31bda271b15a6793027b556f and 5bdea3309666b2afd54ea93e572798051b8edba8. We remove the shell-count factor from the tensor error by constructing a nested family of saturated high-degree subspaces using *weighted* integral interpolation. The previous unweighted interpolation and single cyclic quotient are credited above. This is an all-depth, all-ordinary-prime estimate on the original modules. It does not settle their infinite support.

## 1. A geometric Smith-tail estimate

Use the principal Igusa block from R50, at an eligible ordinary prime p>=5, over its unramified coefficient DVR W. Write n=p-1, a=(1+p)^n, h=floor(N/n), and rho=p/n^2 <=5/16. For h>=1 let

$$
X=\{0\}\cup\bigcup_{j\ge0}p^{nj}(1+p\mathbf Z_p),\qquad
I_h=\{P\in\operatorname{Frac}(W)[u]_{\le h}:P(0)=0,\ P(X)\subset W\}.
$$

The dual of this *actual* lattice is the principal positive jet. On it let S act adjointly to P(u) -> P(au)-P(u). Define C_h^s=I_h^vee/S^s I_h^vee for each positive integer s. Write its elementary exponents in nonincreasing order alpha_1,..., padded by zeros.

We prove for every integer J>=1

$$
\boxed{\ \sum_{i>sJ}\alpha_i\le \frac{sp}{p-1}h\rho^J.\ }\tag{1}
$$

This applies to the actual native positive block, not just to diagonal weights in a rational basis.

### Weighted interpolation

For any 1<=m<=h set

$$
V_m=I_h\cap u^m\operatorname{Frac}(W)[u]_{\le h-m}.
$$

The subspace is saturated in I_h and stable under P(u)->P(au). Let D=h-m+1 be its rank. Construct D nonzero nodes greedily, in each shell j using consecutively p^{nj}a^b for b=0,1,... . If b_j is the number already chosen in shell j, choose the shell minimizing

$$
C_j=nmj+n\sum_{i\ne j}\min(i,j)b_i+(nj+1)b_j+v_p(b_j!).
\tag{2}
$$

Ties use the smallest j. Indeed this is exactly the minimum valuation on that shell of u^m times the product of all differences to previous nodes. For a candidate p^{nj}a^z, z in Z_p, distances to other shells are fixed; within the shell LTE gives nj+1+v_p(z-b). The sum of the latter valuations is at least v_p(b_j!), attained at z=b_j. The first term is the weight u^m. The minimum exists because m>=1 implies C_j>=nmj. At zero the weighted expression vanishes, so zero need not be included.

Writing the ordered nodes z_0,...,z_(D-1), the polynomials

$$
B_i(u)=\frac{u^m\prod_{b<i}(u-z_b)}
                 {z_i^m\prod_{b<i}(z_i-z_b)},\quad 0\le i<D
$$

are integer-valued on X by (2). They are an integral basis of V_m: successive evaluation at the nodes gives integral coefficients and eliminates the values one at a time; a polynomial u^m Q of degree at most h that vanishes at all D distinct nonzero nodes is zero. The evaluation functionals are consequently a W-basis of V_m^vee. Within one shell all these evaluations are obtained from its first node by repeated (1+S), so V_m^vee is generated as a W[S]-module by one element per occupied shell. No assertion of independent direct summands is required.

### Exponential reduction of the shell count

Among any initial K nodes in the weighted algorithm, let K_1 be the number of nonunit nodes. If the K_1-th nonunit node is selected, just before that step its candidate cost is at least n(m+K_1-1): every existing nonunit node has distance of valuation at least n to the new one. The candidate in the unit shell has cost b_0+v_p(b_0!)<=p b_0/n<=p K/n. Thus

$$
K_1\le \rho K \qquad(m\ge1).
$$

Also, the occurrence of even one nonunit node implies m<=rho K, by comparing its cost to the unit candidate. The nonunit subsequence, divided by p^n, is *exactly the same weighted greedy rule with the same m*: distances to old unit nodes contribute zero, while scaling all nonunit nodes and candidates down subtracts the common n(m+K') from the cost, where K' is the number of earlier nodes of that subsequence. The tie rule is compatible. Consequently, if K_j counts nodes in shells of index at least j, then K_j<=rho^j D, and if shell depth J occurs at all, the first-node inequality in the (J-1)-times shifted subsequence gives

$$
m\le \rho K_{J-1}\le \rho^J D.
$$

Choose m=floor(rho^J h)+1. It is between 1 and h, since rho<1; D<=h. The last inequality is impossible. Hence V_m^vee needs at most J W[S]-generators.

### Cokernel lengths and tail

Saturation gives an equivariant surjection I_h^vee -> V_m^vee, hence C_h^s -> V_m^vee/S^s V_m^vee, the latter having at most sJ W-generators. The eigenvalues on the rational space of V_m are a^i-1, m<=i<=h. By LTE v_p(a^i-1)=1+v_p(i). Both source and target cokernels have length equal to the corresponding determinant valuation, namely s sum_(i=1)^h (1+v_p(i)) and s sum_(i=m)^h (1+v_p(i)). A surjection of finite modules over a DVR implies componentwise dominance of decreasing elementary exponents: for each t>=1, the surjection induces one on p^(t-1)M/p^t M, so the number of exponents >=t in the target cannot exceed that in the source. Thus the source tail after sJ is at most the difference in lengths, bounded by

$$
s\{m-1+v_p((m-1)!)\}\le \frac{sp}{n}(m-1)\le\frac{sp}{n}h\rho^J.
$$

This proves (1), uniformly even at the smallest eligible ordinary prime. The earlier bound using the number of occupied shells is not used to estimate this tail.

## 2. Uniform square tensor and cyclic comparison

Take Q=C_h^3 tensor_W C_h^2, exactly the R50 pooled local square quotient. Let alpha and beta be the elementary exponents of the two factors. Its length is sum_(i,j) min(alpha_i,beta_j). Divide alpha into blocks of three and beta into blocks of two, indexed starting at 0. The (0,0) block contributes at most 2 sum_i alpha_i=6(h+v_p(h!))=6h+O(h/p). For blocks indexed (A,B) with max(A,B)>=1, use the alpha tail (1) when A>=B and the beta tail otherwise. The contribution of that pair of blocks is O(h rho^max(A,B)); the constants here are absolute since s=2,3 and p/n<=5/4. Summing the at most 2j+1 pairs with max(A,B)=j gives

$$
\operatorname{length}_W Q\le 6h+O(h/p),
$$

because sum_(j>=1)(2j+1)rho^j=O(rho)=O(1/p). This bound is uniform in h and does not multiply by the number of shells.

For the same m=floor(rho h)+1 with J=1, the weighted interpolation above gives a cyclic quotient V_m^vee. Its characteristic polynomial is P(S)=prod_(i=m)^h(S-(a^i-1)). The cyclic integral basis gives V_m^vee = W[S]/(P); this follows by Cayley-Hamilton, since the D evaluations along the single shell, converted by a unitriangular change to powers of S, form a basis. Set w=max(0,h-m-1). Every coefficient of S^j in P with j<3 is divisible by p^w, since all h-m+1 roots are multiples of p. Therefore the two actual quotient maps give the equivariant surjection

$$
Q\twoheadrightarrow A_w=(W/p^w)[S,T]/(S^3,T^2).
$$

Its kernel has length O(1+h/p): the target has length 6w, and h-w<=rho h+2. This improves the earlier O(1+h(1+r_h)/(p-1)) error without changing the source or local actions.

For any augmentation degree j, the image of (S,T)^j Q is (S,T)^j A_w, with kernel bounded by the same error. Thus with (a_0,a_1,a_2,a_3,a_4)=(6,5,3,1,0),

$$
\operatorname{length}Q^{(j)}=a_jh+O(1+h/p).
\tag{3}
$$

## 3. Preserve the actual source and its Smith indices

For each original d=137,219, the complete source has the R50/f38bd204 identity F_d(S,T)E_d on Q, where F_d=c20,d S^2+c11,d ST+c21,d S^2T and E_d is the actual centered shell extension with both Euler factors. The new cyclic quotient is compatible with the same E_d: its coordinate modulo (p,S,T) equals its evaluation on u^m v^m modulo p, since each cyclic evaluation on the monomial is 1 modulo p. R50's shell moment is exactly

$$
[(1-\eta_d\pi^{-nm}\bar\pi^{nm})(1-\eta_d\bar\pi^{nm}\pi^{-nm})]^{-1},
$$

where pi is the local unit, bar pi has positive valuation, and eta_d is a unit. This is 1 modulo p. Thus E_d maps to a unit of A_w for w>=1; fixed unit-frame changes preserve this assertion. The zero ring case w=0 requires no assertion about a unit. No Euler factor or nonunit shell is discarded.

All allowed translates of the two sources therefore generate the ideal (F_137,F_219) in A_w. In the degree >=2 sector use the same actual matrix B_p as 8b6e1c27 R1:

$$
B_{\mathfrak p}=[v_{137},v_{219},
 c20,137 e_3,c11,137 e_3,c20,219 e_3,c11,219 e_3],
$$

where v_d=(c20,d,c11,d,c21,d)^t and e_3=(0,0,1)^t. Let sigma_(p,i) be its three Smith exponents, infinity allowed. The kernel bound for Q and h-w=O(1+h/p) now give for the *actual* pooled two-source module M_N

$$
\begin{aligned}
\operatorname{length}(\mathcal M_N)_{\mathfrak p}
 &=\sum_{i=1}^3[h-\sigma_{\mathfrak p,i}]_+ +O(1+h/p),\\
\operatorname{length}(Q_N^{(2)}/\mathcal M_N)_{\mathfrak p}
 &=\sum_{i=1}^3\min(h,\sigma_{\mathfrak p,i})+O(1+h/p).
\end{aligned}\tag{4}
$$

This uses the same actual source columns as before, including cancellation of the two rows and their permitted translates, and is an improved error, not an upper bound for their unknown sigma.

## 4. All eligible primes and moving subwindows

Use the global R50 ring of S0-integers and actual native/divided-power lattices. Outside S0 only the eligible split primes p<=N+1 can contribute, by the allowed b=p argument in R50. Write L(M) for the log norm of the zeroth Fitting ideal outside S0, as in 8b6e1c27 R1 but now **without any lower prime cutoff**. The total weighted error in (3) and (4) is O(N), since

$$
\sum_{p\le N+1}\log p\,(1+h/p)
 \ll N+N\sum_{p\ge5}\frac{\log p}{p(p-1)}=O(N).
$$

The two places above every eligible p are both included. The fixed-class Mertens estimate sum_(p<=x,p=1 mod 4) log p/(p-1)=(1/2)log x+O(1), and the floor error O(N), give

$$
\boxed{\mathcal L(Q_N^{(j)})=a_j N\log N+O(N).}\tag{5}
$$

For the true two-source module, one obtains

$$
\boxed{\mathcal L(\mathcal M_N)=
\sum_{\substack{\mathfrak p\ {\rm eligible}\\p\le N+1}}\log p
 \sum_{i=1}^3[\lfloor N/(p-1)\rfloor-\sigma_{\mathfrak p,i}]_++O(N).}\tag{6}
$$

The companion residual formula uses min(h,sigma). Both include all the fixed small ordinary primes, not only p>log N. More generally if 5<=L<U<=N+1 and the sums are restricted to L<p<=U, the errors in the exact h-based (3),(4) summed with log p are O(U+N/L). Indeed Chebyshev's bound and partial summation yield sum_(p>L) log p/[p(p-1)]=O(1/L). Hence on moving middle windows L->infty and U=o(N) the error is o(N) even without a prime-dependent shell-count factor.

## 5. What this does and does not prove

(1) is a new actual native Smith-tail estimate; (5) removes the former lower cutoff in the global ambient asymptotic. It controls small-prime contamination in the comparison and improves the error for the same original two-source module. It does not provide any independent nonzero bound on its actual c20,c11,c21, nor a lower bound for (6). In particular the all-prime main term (5) remains compatible with both original usual primary groups being infinite at every large p. The proof neither supplies a new successful study prime nor completes either endpoint. A new argument must still produce actual source support, e.g. the R5 nonzero C_q on every complete exclusion progression. No Lean or unreviewed outside theorem is invoked here.
