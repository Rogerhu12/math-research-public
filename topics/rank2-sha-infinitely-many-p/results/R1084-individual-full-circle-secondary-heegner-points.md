# Individual full-circle secondary Heegner points with a common unit

**会话核验：2026-11-30。** 使用[旧原点的精确r+1项](R1084-exact-first-surviving-full-artin-coefficient-of-the-old-point.md)。根核完整原圈的二项式展开、所有缺坐标的真实Euler面、同一个H¹(L,E[p^b])内的插值，以及共单位λ的整Vandermonde论证。此处换为两个mixed中心，不能引用P-radical域的wholeWC注入。

Assume the same fixed bad ordinary E=389a1, original K=Q(sqrt(-7)) setup and true primitive compact directions P,X,Z as in the old non-core theorem. Here P is a positive true point, X is positive and strict with primitive image in Tate-Sha, and Z is negative. The old conductor length r=max(d_+-2,d_--1) is even and at least two. We give a single old R, with at least two individually designated original local circles, on which the entire secondary point at the first circle is a primitive multiple of the non-Mordell--Weil Kummer reading X, the secondary point at the second circle is the same multiple of P with the specified opposite sign, and the other individual circles give zero. The Kummer equalities are over the genuine full old ring class field. The points are not asserted to descend to E(K).

Fix a positive coefficient depth b. Choose an integer j with p^j>r+2 and j>=b+floor(log_p(r+2)). Select the old R at full protected level j as in the preceding non-core construction, with each auxiliary Frobenius deeper still, A>=2j-1 and rA-j>=b. Increasing A for the original norm estimates is harmless. Denote by sigma_i the chosen generators of its complete circles of order q_i+1. Choose the independent mixed central commutator coordinates as follows. At q_1 choose b_PZ(Fr_K) a generator and b_XZ(Fr_K)=0; at q_2 interchange them; set both zero at every other old prime. At each of the two marked primes choose its full-circle generator so the tame-unramified local invariant on that generator and the indicated unramified cocycle has numerator +1 modulo p^j. This is possible by the perfect local Hilbert pairing and by lifting any unit generator of the p^j quotient to a generator of the original circle; it does not change either zero or the original Euler relation. Equivalently one could keep arbitrary fixed generators and retain the two units as constants. Thus the actual Morgan--Smith values at order p^j for the character taking sigma_i to a_i (all a_i units) are
```
         B_chi(P,Z)=a_1,       B_chi(X,Z)=a_2 .
```
The protected radical is therefore the primitive positive compact line through a_2 P-a_1 X. The independent center argument uses the actual signed cocycles, and the noncore Selmer dimensions, all prescribed localizations and the full fields do not vary when changing the a_i. For every such direction individually the complete secondary theorem applies, including the split-389 Artin sign and the whole old field trace.

Write L=K[R]. Since the class number is one and the order units are +/-1, each Artin label has the unique form g=product sigma_i^(t_i), 0<=t_i<q_i+1. Define true completed points in E(L) by
```
 D0 = sum_g (product_i t_i) gP_R,
 H_i = sum_g binom(t_i,2) (product_(l!=i) t_l) gP_R.
```
In particular the factor in H_i is a binomial weight at the ACTUAL i-th full circle. Define h_i to be its true finite n_b-Kummer reading in H^1(L,E[n_b]), n_b=p^b. For every full-unit vector a=(a_1,...,a_r) in Z/p^j, expand the degree-(r+1) coefficient in product_i (1+T)^(a_i t_i), using integral representatives. Reduction of the exponent modulo p^j does not change that coefficient modulo p^b by Vandermonde and the chosen lower bound on j. Each term missing an i sums to a complete true norm a_(q_i) at that circle and is zero modulo p^b. In every remaining term exactly one circle contributes degree two. The identity
```
   binom(a_i t_i,2) = a_i^2 binom(t_i,2) + binom(a_i,2)t_i
```
therefore yields, upon summing every complete Artin label and dividing by the genuine unit product of the a_i,
```
 (product a_i)^(-1) V_(r+1) B_R(a)
      = sum_i a_i H_i + (sum_i (a_i-1)/2) D0  mod p^b M_L .
```
Here B_R(a) was the complete unaveraged point over the corresponding cyclic subfield, embedded in L. The last term is zero: the original raw class of R vanishes at the full protected coefficient level, and after restriction to L its reading is the ordinary Kummer of D0. No terms have been dropped by summing a proper subgroup in place of its full kernel.

Use the actual coefficient equality already proved for each B_R(a). It shows that for each a there is some unit u(a), initially possibly depending on all its entries, satisfying
```
       sum_i a_i h_i = u(a) res_(L/K)(a_2 P_b-a_1 X_b).
```
Both P_b and X_b are independent over Z/n_b after this restriction: the original classes are independent and restriction on finite coefficients is injective by E[p](L)=0. In particular all h_i lie in the same free rank-two span. Indeed apply the displayed equality first with all a_i=1 and then with just the i-th coordinate replaced by 2; their left-hand difference is exactly h_i. This argument is made in the original cohomology H^1(L,E[n_b]), common to all cyclic fields.

Let W be this rank-two span and let F,G:(Z/n_b)^r->W be the two linear maps defined by F(e_i)=h_i, G(a)=res(a_2 P_b-a_1 X_b), where e_i are the coordinate vectors. Fix the ordered basis given by res P_b,res X_b. The polynomial det(F(a),G(a)) is zero at every unit vector, so all its coefficients in Z/n_b are zero. One direct proof uses the three units 1,2,3 in each variable: every separate degree is at most 2 and the three evaluation Vandermonde determinants are units for p>=5. The square coefficients at i=1,2 make h_i proportional to G(e_i). Their mixed coefficient makes the proportionality factor the same, since G(e_1),G(e_2) are a basis. The mixed coefficients of i>2 with 1 and 2 make h_i=0. The common factor is a unit because the sum at the vector of all ones is a unit times a primitive vector. We have proved the simultaneous individual formulas
```
      h_1 = -lambda res_(L/K) X_b,
      h_2 =  lambda res_(L/K) P_b,
      h_i = 0                      (i>2),
      lambda in (Z/p^b)^times .
```
Thus these full unreduced circle sums pair the two distinct original directions in the same normalization. In particular H_1 is primitive modulo p and realizes the full specified order-p^b Sha direction after its restriction to L; its base cohomology class is the unique -lambda X_b by finite-coefficient restriction injectivity. This means the base Sha class becomes a point Kummer in L. It does not assert that the point H_1 or a division of it is itself defined over K. All H_i with i>2 are genuinely in p^b M_L, and H_2-lambda P is in p^b M_L after any integral lift of lambda. The chosen old conductor may depend on b.
