# R36 — A prime cyclic auxiliary attaining the least possible usual Selmer length

**Status: proved intermediate result.** Fix any sufficiently large prime p for the two original curves. Put V_d=E_d[p] and t_d=dim_Fp Sel_p(E_d/Q). The proposed conclusion is that a positive-density set of primes q, q=3 mod 4 and q=1 mod p, have the following property. If M is the unique degree-p subfield of Q(mu_q), B_d=ker(Res_{M/Q} E_d -> E_d), O=Z_p[zeta_p], and pi=zeta_p-1, then

    Sel_{pi^infinity}(B_d/Q)=Sel_pi(B_d/Q)=F_p^{t_d}

as O-modules, for both d=137,219. The assertion is about the actual auxiliary trace kernels; neither original curve is replaced in the definition of t_d. Neither t_d nor the set of study primes is assumed bounded. All Selmer groups use the usual local Kummer images. In particular B_d(Q) has rank zero and its usual p-primary Sha has order p^{t_d}. This does not give t_d=2 for even one new p, let alone infinitely many p.

## 1. The finite residual representations

Let J=Q(V_137,V_219). For split p, the CM action over Q(i) puts each image in a split Cartan normalizer of order 2(p-1)^2; for inert p it puts the image in a nonsplit Cartan normalizer of order 2(p^2-1). In either case [J:Q] divides the product of two numbers prime to p, so it is prime to p. Each V_d is absolutely simple with endomorphism field F_p. One can see the simplicity directly: Frobenius at 5 has trace 2 for E_137 and -2 for E_219 and determinant 5, so its two eigenvalues are distinct for p>5; over Q(i) they are the distinct eigenspaces of [i]. Complex conjugation interchanges the [i] eigenspaces, precluding a stable line even over F_pbar. The opposite traces at 5 also prove V_137 and V_219 are not isomorphic for p>2. The Weil pairing includes mu_p in J.

Choose a basis x_{d,1},...,x_{d,t_d} of each usual residual Selmer group, represented by continuous cocycles. Restriction to G_J is injective because H^1(Gal(J/Q),V_d)=0 by averaging. On G_J the x's are homomorphisms. Their joint image is all of

    W = V_137^{t_137} direct-sum V_219^{t_219}.

Indeed it is a Gal(J/Q)-submodule. Semisimplicity and the simple/nonisomorphic types say that a proper image gives a nonzero F_p-linear combination of one color's coordinates vanishing identically on G_J. The restriction injection contradicts the basis choice.

For any i,j of one color, the Weil cup x_i cup x_j vanishes in H^2(Q,mu_p). Its restriction is zero at every place since the usual local Kummer image is its own annihilator under local Tate duality. The Brauer–Hasse–Noether injection, together with the Kummer isomorphism H^2(Q,mu_p)=Br(Q)[p], proves global vanishing. Hence choose continuous 1-cochains b_ij with d b_ij=x_i cup x_j. For i<j choose b_ij first and put

    b_ji(g)=b_ij(g)+e_p(x_i(g),x_j(g)).

Here Weil pairings are written additively in mu_p. The identity

    d(e_p(x_i,x_j))=x_j cup x_i - x_i cup x_j

checks this convention. At every g with x_i(g)=0 for all i, the matrix (b_ij(g)) is symmetric. The b's can be normalized at the identity. Choose a finite set S containing p, all bad primes of the curves, and all ramification in J and the finite quotients through which the x's and b's factor.

## 2. A Frobenius with arbitrary two symmetric matrices

Let F=Q(mu_p, ell^{1/p}: ell in S). Then F/Q(mu_p) has p-power degree, while J/Q has degree prime to p; therefore J intersect F=Q(mu_p). Restricting the x's to G_{JF} still maps onto W. To prove this, compare the abelian p-extension of J cut out by x with FJ/J. The latter has only copies of the one-dimensional cyclotomic Gal(J/Q)-module mu_p as composition factors. The former is W, whose simple constituents have dimension two, so their common quotient is zero.

The field F does not contain i: Q(mu_p) does not contain i, and the relative degree of F over it is odd. There is consequently g_0 in G_Q which fixes F and acts nontrivially on Q(i). Its determinant on each V_d is 1, its trace is 0, and its characteristic polynomial is T^2+1. In particular g_0-1 is invertible for p>2. By multiplying by an element of G_{JF}, arrange x_{d,i}(g_0)=0 simultaneously for all d,i.

For h,k in G_{JF}, the equations d b_ij=x_i cup x_j imply

    b_ij([h,k])=-e_p(x_i(h),x_j(k))-e_p(x_j(h),x_i(k)),
    x_{d,i}([h,k])=0.

In this formula the images of h and k in W are arbitrary and independent. Choose them supported on two prescribed coordinates of one color, or on a single coordinate for a diagonal entry. Nondegeneracy of the Weil pairing and invertibility of 2 give every elementary symmetric matrix; the other color stays zero. The commutators have trivial image in JF. Products of these commutators can therefore change the two matrices (b_{d,ij}(g_0)) arbitrarily, while preserving all x(g_0)=0 and both restrictions to F and Q(i). Choose the resulting matrices to be the identity matrices.

All these data factor through one finite Galois quotient: the cocycle identities make the common zero kernels normal, or one may choose a normal subgroup refining all finite fibers. Apply Chebotarev to the conjugacy class of this chosen element. For each resulting q choose a prime above q with that exact Frobenius in the quotient. Then q is outside S, q=3 mod 4, q=1 mod p, and every ell in S is a pth power modulo q. Thus the degree-p character chi_q cutting out M is zero on G_{Q_ell} for every ell in S, including p; it is also zero at the real place. Its only ramification is at q. Both cocycles x and the cochains b are unramified at q, with x(Frob_q)=0 and b_ij(Frob_q)=delta_ij. The choice of generator for chi_q multiplies all ensuing pairings by one nonzero element of F_p.

## 3. The exact sequence has precisely the usual local conditions

The augmentation lattice of Z[C_p] is a free rank-one Z[zeta_p]-module: multiplication by sigma-1 identifies Z[C_p]/(1+...+sigma^{p-1}) with that lattice. Hence the Tate lattice of the actual trace kernel is T_p(E_d) tensor O, with G_Q acting on the O factor by zeta_p^{chi_q}. For p>=5, reduction modulo pi^2 is in characteristic p. We obtain the exact sequence

    0 -> V_d -> W_d=B_d[pi^2] -> V_d -> 0,

where W_d=V_d tensor F_p[T]/(T^2), and sigma acts by rho_d(sigma)(1+T chi_q(sigma)). Identify the kernel with T V_d and the quotient with V_d. The actual B_d[pi] is V_d.

At any ell in S, M splits completely, so B_d is the tensor of E_d with its constant free augmentation lattice. The usual pi-Kummer subgroup under B_d[pi]=V_d is exactly the usual p-Kummer subgroup of E_d. Here is a compatible tensor identification, so that the two Kummer identifications use exactly the same constant and T coordinates. Write Lambda=O for that constant lattice. For n=1,2 one has

$$B_d[\pi^n]=E_d[p]\otimes_{\mathbf F_p}((p/\pi^n)\Lambda/p\Lambda)
 \simeq V_d\otimes_{\mathbf F_p}\Lambda/\pi^n\Lambda.$$

The isomorphism multiplies the second factor by p/pi^n. Given a point P of E_d over the local field, choose a p-division point Q. Then (p/pi^n)(Q tensor lambda) is a pi^n-division point of P tensor lambda. Consequently in the displayed identification the actual pi^n-Kummer map is delta_p tensor id on (E_d(Q_ell)/p) tensor Lambda/pi^n. The inclusion of pi-torsion corresponds to multiplication by T=pi, and the quotient map to reduction modulo T. Thus the split lift (constant coordinate, with T-coordinate zero) of any local usual class is usual. The map from pi^2-Kummer to pi-Kummer is onto; preimages of pi^2-Kummer under the inclusion are pi-Kummer, as also follows directly from the two Kummer exact sequences.

Outside S and q all three modules are unramified and the actual abelian varieties have good reduction. Their local Kummer groups are the unramified cohomology groups. The same exactness follows from cohomological dimension one of the residue Galois group.

At q, the representation V_d is unramified and Frobenius has characteristic polynomial T^2+1. Both H^0(Q_q,V_d) and H^0(Q_q,V_d^vee) vanish, the latter because q=1 mod p. Local duality and the local Euler characteristic imply H^1(Q_q,V_d)=0. The long exact sequence gives H^1(Q_q,W_d)=0 as well. Thus all local conditions there are zero. We have proved that the displayed sequence with the actual usual Kummer conditions is an exact sequence in Morgan–Smith's category SMod_Q, whose two endpoints are the original Sel_p(E_d/Q).

## 4. Compute its Cassels–Tate obstruction, without a polarization assumption on B

Use the Weil self-duality on the endpoint V_d only. No principal polarization of B_d is asserted or needed. Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, Definition 3.2 and Proposition 3.5, define a pairing on the endpoint Selmer groups whose left kernel is the image of the middle Selmer group. Source: https://arxiv.org/pdf/2103.08530 , printed pp.11–14 (v3).

For x_i take the global cochain lift f_i=x_i+0 T in W_d. Its differential in the kernel is chi_q cup x_i. For the right endpoint x_j, take the 2-cochain epsilon_ij=-chi_q cup b_ij. Since d chi_q=0 and d b_ij=x_i cup x_j, it satisfies

    d epsilon_ij=chi_q cup x_i cup x_j,

exactly the required differential in that definition. At S take the split usual local lift f_i, so both the lift error and epsilon vanish. At q the global cocycle x_i is identically zero on G_{Q_q}; take the zero lift. The resulting local 2-cocycle is chi_q cup b_ij. At any other finite prime all data and local lifts can be taken unramified; their local invariant is zero by cohomological dimension one. The real term is zero.

Therefore the obstruction matrix is

    CTP(x_i,x_j)=inv_q(chi_q cup b_ij)
               =c_q b_ij(Frob_q)=c_q delta_ij,

where c_q is a nonzero scalar in (1/p)Z/Z after identifying mu_p using the chosen prime over q. The last equality is the local unramified/ramified cup formula: chi_q is nonzero on tame inertia and b_ij is unramified. Both color matrices are nondegenerate. Their left kernels are zero, so multiplication by pi maps Sel_{pi^2}(B_d/Q) to zero in Sel_pi(B_d/Q).

## 5. Consequence and its exact scope

There is no rational pi-torsion on B_d since V_d(Q)=0. Consequently Sel_{pi^n}(B_d/Q) identifies with Sel_{pi^infinity}(B_d/Q)[pi^n] for every n, by the global and local Kummer sequences. If that infinite-level group had any element of order pi^n with n>=2, multiplying it by pi^{n-2} would give an order-pi^2 element with nonzero pi-multiple, contrary to Section 4. Hence it is killed by pi and is exactly Sel_pi=F_p^{t_d}. The usual exact sequence of Mordell–Weil tensors and Sha now gives rank B_d(Q)=0 and order Sha(B_d/Q)[p^infinity]=p^{t_d}.

The construction applies to each fixed sufficiently large p and gives positive Dirichlet density in the auxiliary q. Neither that density nor the discriminant/conductor of the constructed finite Galois field is bounded uniformly in p. Most significantly t_d is the dimension of the original residual Selmer group, not its usual primary corank and not a known constant 2. This conclusion alone cannot prove the problem's infinite set of study primes.
