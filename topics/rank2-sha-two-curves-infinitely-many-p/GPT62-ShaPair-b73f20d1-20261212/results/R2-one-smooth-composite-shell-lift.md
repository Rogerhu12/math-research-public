# R2. One bounded smooth rational lift on a composite squarefree shell

**Proved (intermediate).** This uses the original E137 color of R57-664 and R57-670, not a replacement Selmer condition. References below are to Astra-ShaPair-053b0974-20261205/results/R57-{664,665,668,669,670}.md and GPT62-ShaPair-e641b90c-20261212 R2.

Let m be a squarefree product of an odd number of sufficiently large inert primes, excluding the fixed bad primes of those references. Set Ψ(n)=prod_{p|n}(p+1) for squarefree n. For the canonical norm-m quaternion matrices B_k=G(s_k,t_k), let A_k=N(s_k), B'_k=N(t_k), U_{kc}=s_k bar(s_c)+t_k bar(t_c). Restrict ordered pairs to those whose kernel lines differ at every p|m. With the original color H of the primary product (R664, R670), set
$$
 W_m=\Im\sum_{k,c}^{\rm primitive}H(B_kB_c^\dagger)
 \frac{-(s_k\bar s_c+3t_k\bar t_c)}{(A_k+3B'_k)(U_{kc}+2m)}.
$$
Then W_m is rational, integral at every p|m, and
$$
 |W_m|\le C\prod_{p|m}(5+1/p)\le C6^{\omega(m)}. \tag{1}
$$
Writing r=m/p and using the fixed clearing integer A and derivative t_{137,p} of R670, the exact comparison is
$$
 r W_m\equiv\frac{\Psi(r)}{A c_m}t_{137,p}\pmod p,\qquad
 c_m=2\Im(\xi_0)\chi(m)\chi_{-4}(m). \tag{2}
$$
In particular, for primes in a short block [X,21X/20], p does not divide Ψ(r); after fixed exclusions the scalar in (2) is a unit. Thus the single W_m records the original first digit at every p in the block, rather than a collection of separate W_p. If G1 fails, its reduced numerator is divisible by m for every sufficiently supported such m.

## Proof

1. Canonical representatives. For squarefree odd n the norm-n matrices have cardinality 8Ψ(n) by Jacobi's four-square formula. At each p|n they have rank one modulo p (rank zero would imply p²|n), with isotropic kernel line by the quaternion norm identity. Equal kernel tuples imply B_1 B_2^\dagger divisible by n, hence the matrices differ by a left integral quaternion unit of norm one. There are eight such units; their free action permits exactly one canonical representative per tuple: for n=1 mod 4 take real first coordinate 1 mod 4, the other three even; for n=3 mod 4 take real first coordinate 1 mod 4, imaginary first and real second odd, imaginary second even. The latter is the convention of R664. The eight units move the unique odd (respectively even) coordinate to its prescribed position and fix its sign using the real first coordinate. Thus these representatives biject with the Ψ(n) kernel tuples, and adjoint preserves the convention. At n=1 use the identity matrix.

For odd omega(m), the product G=B_k B_c^\dagger is primary up to overall sign: its mod-2 pattern is the identity (the common norm-three pattern times its adjoint is the identity). H is sign invariant by the original color formula, and extends to all such products including imprimitive ones as a fixed function of the residues of the two matrices modulo 4*137. At p|m, G is zero modulo p iff the two kernel lines coincide. Otherwise both Gaussian coordinates are units since their norms sum to zero modulo p and the Gaussian residue field is a field. For any primitive primary norm-m² G, its image lines modulo p determine B_k uniquely (use the adjoint of the kernel parametrization); B_k^\dagger G/m is integral of norm m, with norm-three parity pattern modulo 2, hence is ±B_c^\dagger for exactly one canonical B_c. This establishes the pair bijection with primitive primary products up to sign. R670 Part 3 identifies the latter with the norm-minus-one slopes a modulo m².

2. Local comparison. At every p|m the two Gaussian coordinates s_k,t_k are units; U_{kc} is a unit on the primitive pairs. Moreover A_k+3B'_k=m+2B'_k is a unit. Thus the displayed lift is termwise integral at p. The algebraic slope formula of R665, applied at m, reads
$$
 a\equiv\bar s_k/t_k-m\bar s_c/(t_kU_{kc})\pmod {m^2}.
$$
For each k the row of pairs exhausts the last fiber over its slope modulo m: there are m choices of c differing at every factor, and the bijection and displayed formula give precisely that fiber. The original H sums to zero on this whole row. Indeed by the phase argument of R668 and R670 the sum over last digits j modulo m selects w with N(w)=0 modulo m; inertness forces w=0 modulo m and the remaining term contains the vanishing value v_137(0). Use Im Q_m=c_m H from R670 Part 3, where c_m is independent of the row and nonzero.

For each summand the two unshifted kernels -bar(s_c)/(bar(s_k)U) and -bar(t_c)/(bar(t_k)U) have A_k,B'_k-weighted sum -1. Multiplying by H and summing over the row gives zero for this combination. Weighting instead by A_k,3B'_k and dividing by A_k+3B'_k therefore gives the first kernel's row sum modulo p, using A_k=-B'_k modulo p. The extra shift 2m in U does not alter this congruence.

Divide the slope formula by its Teichmüller representative at p, subtract 1 and divide by p. Taking the coefficient of i modulo p gives the digit j_p of R668; the row constant disappears by the zero sum, and the remaining term is the imaginary part of -(m/p)bar(s_c)/(bar(s_k)U). Hence r W_m = sum H j_p modulo p. R670(4) projects the complete composite table to Ψ(r) times the table at p; R668(4) at depth one identifies A times its imaginary digit moment with t_{137,p} modulo p. This proves (2). For distinct odd primes p,q in the short block, q+1 is even and strictly less than 2p for large X, hence is not divisible by p. R669's full-depth equality implies t_{137,p}=0 if the original usual p-primary is infinite. G1 failure therefore implies the asserted numerator divisibility outside its finite exceptional set.

3. Smooth bound. For each residue color alpha modulo the fixed level, the canonical shell at squarefree n satisfies the discrepancy estimate
$$
 |\sum_{z\in S(n)_\alpha} f(z/\sqrt n)-\#S(n)_\alpha\int f\,d\mu|
 \le C_0 2^{\omega(n)}\sqrt n\,\|f\|_{C^b}. \tag{3}
$$
This is R665 Part 3's proof with T_n in place of T_p: for a spherical harmonic of degree l, the same fixed-level harmonic theta cusp form and Petersson estimate apply; T_n=prod T_p has operator norm at most 2^{omega(n)} n^{(l+1)/2} by Deligne, using the good squarefree factors. Its first Fourier coefficient is the nth coefficient of the original theta form. Divide by n^{l/2}, use the same coefficient functional estimate and convergent harmonic summation of R665. The canonical restrictions are residue classes. The bound also holds for n=1 by increasing C_0. All constants depend on fixed level and b, not n.

For normalized vectors X=(x,y), Z=(z,w) on S³, the kernel of W_m is 1/m times
$$
 F(X,Z)=\Im\frac{-(x\bar z+3y\bar w)}
 {(|x|^2+3|y|^2)(2+x\bar z+y\bar w)}.
$$
This is smooth with uniformly bounded derivatives of every fixed order, since the denominator factors have modulus at least 1. Both Haar marginals vanish: simultaneous phase changes of corresponding coordinates of X and Z preserve the kernel. Make the fixed vector real by phases and conjugate the other variable; Haar measure is preserved and F changes sign.

For each s|m, sum over pairs whose kernel lines coincide at all p|s, imposing no restriction elsewhere, with the same fixed color H. Inclusion-exclusion recovers the primitive sum. Put n=m/s. The common kernel tuple at s determines one canonical C of norm s. Factor B_k=epsilon_D D C and B_c=epsilon_E E C where D,E are canonical norm-n matrices and epsilon's are signs. Indeed B_k C^\dagger/s is integral from the common kernel conditions, of norm n. Its mod-2 pattern is canonical: the primary pattern is I and the norm-three pattern squares to I modulo 2. Adjust the real first coordinate by the unique sign; this sign is a function of the residues modulo four of C,D. The converse multiplication produces all such B_k uniquely, since the factors D are invertible at primes of s and the canonical adjustment is unique. The same holds for E.

For each C and pair of residue colors of D,E, H is constant. The signs and the right multiplication by C/sqrt(s) are fixed orthogonal transformations of S³ for these colors. They preserve Haar measure and all derivative bounds. Apply (3) in each variable to the transformed F. Both constant-count Haar terms cancel exactly, so the absolute sum for this C, after dividing by m, is at most C_1 4^{omega(n)} n/m, with a fixed constant after summing the finitely many colors. There are Ψ(s) choices of C. Summing the absolute inclusion-exclusion bounds gives
$$
 C_1\sum_{s|m}4^{\omega(m/s)}\Psi(s)/s
 = C_1\prod_{p|m}(5+1/p),
$$
proving (1).

## Scope and next gap

The common denominator can be cleared by the product of the lcm of the row factors (at most 3m each) and the lcm of the shifted norms (at most 9m² each). It is prime to m. Its logarithm is O(m²); R1's finite Gaussian sieve also gives o(m²) as the minimum prime factor tends to infinity, by fixing the auxiliary primes first and allowing the finitely many invertible residues of m. These bounds are nowhere near the denominator bound needed to contradict m-divisibility of a nonzero numerator. In particular (1) by itself does NOT show any nonzero W_m on unbounded composite shells. The missing ingredients are a nonzero composite lift in characteristic zero and sufficient control of its actual reduced denominator (or another way of leveraging simultaneous divisibility). Neither G1 nor G2 is established; (2) concerns only the first digit, not the full-depth equivalence of R669.
