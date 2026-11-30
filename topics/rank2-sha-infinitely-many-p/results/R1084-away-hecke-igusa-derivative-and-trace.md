# R1084：原Igusa第二读数的真away-Hecke非对角作用及完整野轨迹相消

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条同时明确一条真实非对角Hecke作用和一条不能再作非零来源的全迹：原away素的差作用读取同一个Serre单位，但与野群交换的完整ordinary固定旗迹逐轨为零。指定CM读数、supersingular项和除p后才约化的整迹均未由这个消去一并判零。

Retain the original E=389a1, supersingular p>=11, split ordinary CM parent with K=Q(sqrt(-7)), complete D_q norm-complement, ordered 389 flag and all tame Weil components of the mixed p^2q result. Let Y be the full q-frame curve and X=Y/H_q its quotient by the order-p subgroup of the nonsplit q-Cartan. On the ordinary Igusa tower over X use the functions F0 and J from the [original global-Igusa proof](R1084-global-igusa-second-moment.md), with the physical Neron normalization. Put d=p-2, e=p(p-1)-1, and write j(b) for the principal index of a p-adic unit b relative to 1+p modulo p^2.

## The unaveraged, correctly framed Hecke correspondence

At a prime r prime to p q 389 and the remaining tame level, send (B,x) to (B/L,x_L) for every r-line L, with psi:B->B/L and x_L=psi(x) in the etale Tate module. All original tame markings are transported through psi. The prime-to-p polarized isogeny has psi-dual times psi equal [r]. The Serre--Tate pairing at the transported basis is therefore Q_L=Q^r in the two actual completed disks: its second basis vector is lambda_{B/L}psi(x) and its pullback to the dual of B is r lambda_B(x). This is the homomorphism criterion of Katz, Serre--Tate Local Moduli, Theorem 2.1(4), https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf . Every term of the trace uses this basis, including on other Weil components. Do not replace the unaveraged r+1-term sum by the normalized weight-two q-expansion operator on weight-zero functions.

Write F for the weight-two Igusa function of the actual differential Phi_I^*omega_E. Each of its q-quotients commutes with the r-quotient because the kernels have relatively prime degrees, and because the same transported 389 line is used in both compositions. The sum of all pullbacks of the original weight-two differential along r-neighbors is a_r(E) times that differential. Consequently for the unaveraged raw sum T_r^raw on scalar functions with the above transported etale basis,

  T_r^raw F=(a_r/r)F,
  T_r^raw Theta^m F=(a_r/r^{m+1})Theta^m F           (m>=0).

The first formula uses dlog Q_L=r dlog Q; the next formulas follow by differentiation with Theta=d/dlog Q. These identities hold on complete ordinary disks, hence on the ordinary tower. The divided expression is integral on every disk, which permits first taking the characteristic-zero Hecke action and then the true difference mod p:

  T_r^raw F0 = a_r F0,
  (T_r^raw-a_r)J = -a_r j(r) F0.

Indeed r^{-(d+1)}=1-p(p-1)j(r) mod p^2, whereas r^{-(e+1)}=1 mod p^2. For every sufficiently large p with full mod-p^2 image, the usual Chebotarev theorem gives primes r off all marked levels with Frobenius conjugate to diag(1,1+p) in the Tate representation modulo p^2. Then a_r=2 mod p and j(r)=1. The difference therefore descends to the nonzero scalarmultiple of the original full indexed function on X. For the same actual old-orthogonal regular differential s and its wild Igusa trace lift s' as before,

  <e_desc((T_r^raw-a_r)J),s> = -a_r j(r)<e_F,s> !=0,
  <pi^*e_desc((T_r^raw-a_r)J),s'> = -a_r j(r)<e_F,s> !=0.

This uses the primitive Cech pth roots only after taking the descended difference, whose differential is holomorphic. It makes no holomorphy assumption on dJ. It also gives a true off-diagonal action in the two-dimensional space generated as functions by J,F0: no scalar multiple of F0 removes that off-diagonal action.

## A cancellation in an untwisted geometric trace

On the ordinary locus the wild quotient of the level-p^2 Igusa cover is finite etale with free deck generator gamma. A complete ordinary fixed flag in the composition of an away-Hecke correspondence and a power of absolute Frobenius has all p simultaneous deck translates, whenever the correspondence is formed by transport of the marked basis as above. This applies as well to a fixed deck translate of that composition and to further tame correspondences commuting with the wild deck. The assertion is at the level of fixed flags, before summing with multiplicities: simultaneous translation is an automorphism of the local correspondence diagram, so local intersection multiplicity, and the untwisted tangent denominator when a transverse fixed-point formula is used, are identical within the orbit. Rationality of this deck generator over the residue field also follows from its moduli action by the integer 1+p.

On the full orbit one has sum_{i in F_p} J(gamma^i z)=sum_i(J(z)-2i F0(z))=0. If a line coefficient gives an affine polynomial in i mod p, the summand has degree at most two and its sum is still zero for p>=5. This observation concerns the complete ordinary geometric fixed-point contribution with those indicated weights. It asserts nothing about supersingular ramified terms, choices of individual Artin representatives, higher-degree coefficient functions, or integral divided traces that are reduced only after division by p. In particular this unaveraged commuting ordinary trace does not evaluate the nonzero Serre pairing above. The fixed K mixed congruence remains a reading at the physically indicated CM center.
