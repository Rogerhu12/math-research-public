# Two finite middle-weight pairings recover the original usual pairing and double the Selmer depth

R57 Supplement 355. Work with either original curve, and with the same finite exceptional set (enlarged if necessary), integer \(N\), period \(\mathcal L(N)\) and sufficiently large positive multiple \(t\) of the period as in R354. Put
\[
             A=\operatorname{Sel}_N(E_d/\mathbf Q).
\]
Use R354 to identify this marked group with \(\mathcal B_d(jt)[N]\) for **each** \(j\ge1\). These are subgroups of finite groups. Let \(C_j\) be the restriction to \(A\) of their usual Cassels–Tate–Flach pairings, with the compatible integral determinant polarizations below; sum just the components at primes of \(N\) in \(\mathbf Q/\mathbf Z\). At \(j=0\) use instead the usual elliptic pairing, on the full discrete Selmer groups, restricted to \(A\). Then
\[
 C_j=C_0+j(C_1-C_0),\qquad
 C_0=2C_1-C_2,\qquad
 \operatorname{rad}(2C_1-C_2)=
 \operatorname{im}\big(\operatorname{Sel}_{N^2}(E_d/\mathbf Q)
                   \xrightarrow{[N]} A\big).                             \tag{1}
\]
This computes a subgroup of the **specified** original group. There is no extension of scalars or normalization by an unspecified unit. The full values lie in \(N^{-1}\mathbf Z/\mathbf Z\); (1) is not merely a statement on the top residual layer. In particular the two forms of weights \(2+2t,2+4t\) work at once for all the primes of both types in R354 (2), for each of the two curves.

## One deformation for the entire pairing

Fix \(p^m\parallel N\), put \(P=p^m\) and write \(M=T_p E_d\), \(R=\mathbf Z_p[i]\) in the sense of R354. Fix an \(R\)-basis \(v\) of \(M\). Identify \(M\) as a lattice with \(T_j=T_{d,jt,p}\) by tensoring with \(b(v)^{jt}\) as in R354. If \(\rho\) is the original semilinear action and \(gv=a_gv\), the action on the identified lattice is
\[
              \rho_j(g)=u_g^j\rho(g), \qquad
              u_g=(a_g/\bar a_g)^t .
\]
Indeed \(t\) is even. Each \(u_g\) has norm one, and \(u_g\equiv1\bmod P\) by the period condition. Multiplication by \(u_g\) has determinant one over \(\mathbf Z_p\). Transport the original Weil form by the lattice identification: this gives a perfect Galois-equivariant alternating polarization for every \(j\). It is independent of \(v\), since the change of identification is also multiplication by a norm-one unit. In particular no \(j\)-dependent rescaling enters the dual maps below.

Set
\[
 D=(\mathbf Z/P^2)[\epsilon]/(P\epsilon,\epsilon^2),\quad
 I=(P,\epsilon),\quad w_g=(u_g-1)/P\bmod P .
\]
On \(U=M\otimes_{\mathbf Z_p}D\) use the representation
\[
                        (1+\epsilon w_g)\rho(g).
\]
This is a representation because \(w_{gh}=w_g+g(w_h)\) in \(R/PR\), by the semilinear multiplicative cocycle identity. Since \(w_g+\bar w_g=0\) there, the determinant is still cyclotomic. Evaluating \(\epsilon\mapsto jP\) gives the actual \(T_j/P^2\) since \(u_g^j=1+jP w_g\bmod P^2\). Reduction modulo \(I\) gives the original \(M/P\). There is a diagram of exact sequences, with the bottom row at any \(j\ge0\):
\[
\begin{array}{ccccccccc}
0&\to&(M/P)\oplus(M/P)&\longrightarrow&U&\longrightarrow&M/P&\to&0\\
 &&\downarrow{(1,j)}&&\downarrow{\mathrm{ev}_j}&&\downarrow{1}\\
0&\to&T_j/P&\xrightarrow{\ P\ }&T_j/P^2&\longrightarrow&T_j/P&\to&0.
\end{array}                                                         \tag{2}
\]
The top left arrow into \(U\) is \((z,z')\mapsto Pz+\epsilon z'\); the kernel action is the original one on both factors because \(I^2=0\). All outer identifications are exactly those of R354.

## Exact local conditions

Use the usual propagated conditions in the bottom row, those of the original module on each outside factor of the top row, and the following conditions on \(U\).

At \(p\), the residual \(H^0,H^2\) vanish by the arguments in R354. Thus \(H^1(\mathbf Q_p,U)\) is free of rank two over \(D\), and formation commutes with quotient rings. To see this without regularity of \(D\), filter each quotient ring by simple ideals in successive quotients. With coefficients in the corresponding copies of the two-dimensional residual representation the claimed vanishings hold, so dévissage gives them throughout, with exact sequences in degree one. Two lifts of a residual basis span: multiplication by a generator of a simple ideal carries the lifted classes to the images of the residual basis for that ideal. Induction gives generation, and the lengths agree by the exact sequences and the local Euler characteristic formula. The proof works also for each ordinary quotient \(\mathbf Z/p^a\) of a fixed \(T_j\). It identifies the degree-one kernel in the top row of (2) with \(I H^1(\mathbf Q_p,U)\) by the same two basis lifts.

The symmetric local cup form from the determinant takes values in \(D\), using the local invariant \(H^2(\mathbf Q_p,D(1))=D\), natural in the underlying finite additive coefficient module. Its reduction is perfect by local duality. Each residual isotropic line lifts uniquely to an isotropic direct-summand line. Indeed, along a second vector pairing to a unit with a chosen primitive lift, the isotropy equation has unit derivative at the residual root, and a unique solution in the maximal ideal. In the resulting hyperbolic basis a primitive isotropic vector has one unit coordinate and the other zero. Use on \(U\) the line lifting the original usual residual line.

Every evaluation of this line is the genuine usual line for \(T_j/P^2\). At inert primes this uses the positive-sign choice of the residual axis in R349, R353 and R354, followed by uniqueness for the **individual** \(T_j\) at depth \(2m\); at split primes it uses R354's connected summand at every depth. In both cases the integral usual line is saturated and isotropic with exact finite reductions. Only agreement at depth one is needed to choose the evaluation; no congruence of \(T_j\) with \(M\) at depth \(2m\) has been assumed. The intersection of the line over \(D\) with the degree-one kernel is its product by \(I\), hence precisely the direct sum of the two original usual lines modulo \(P\). Its image under the quotient map is the whole original line.

At old bad primes local cohomology vanishes by the residual argument of R354 and dévissage. At every other finite place away from \(p\) the modules in (2) are unramified. Use unramified cohomology, as in R354. The inclusion of the kernel is injective on \(H^1\) of inertia since inertia acts trivially. The quotient map is surjective on unramified classes by cohomological dimension one of the unramified quotient. The real terms vanish as \(p\) is odd. This proves exactness of both rows with their Selmer conditions and compatibility of the maps. On the outer modules the indicated conditions are self-dual by the determinant duality (at \(p\) the line is a primitive isotropic summand).

## Naturality, signs and the radical

We use [Morgan–Smith, Theorem 1.3, Definition 3.2, §4.2 and Example 4.12](https://arxiv.org/pdf/2103.08530) and their [published restatement, Theorem 2.1](https://doi.org/10.1007/s40993-024-00545-2). For a short exact sequence with exact Selmer conditions the pairing takes a Selmer class on the quotient and a Selmer class on the dual of the kernel. Its left kernel is the image from the middle term. A morphism pushes the first input forward and pulls the dual input back, with equality of the two values. In cocycle terms this is the identity obtained by pushing forward the cochain lifting the first input and its local lifts and evaluating on the pulled-back dual cochain, which preserves the cup products.

In particular the lower-row pairing is the restriction of the usual Flach pairing, with the common convention of those references. For precision put \(V_j=T_j[1/p]\), \(D_j=V_j/T_j\). The bottom row of (2) maps to
\[
                  D_j[P]\ \longrightarrow\ D_j\
                                 \xrightarrow{P} D_j
\]
by the inclusions of the finite kernels using \(z\bmod P^a\mapsto z/P^a\bmod T_j\). The canonical sequence \(T_j\to V_j\to D_j\) maps to this same sequence by \(z\mapsto z/P\bmod T_j\) on the left and middle, and identity on the right. The local conditions are propagated from \(V_j\); the discrete local images are divisible since they are images of vector spaces. These are morphisms with exact conditions. Naturality twice gives the asserted identification since the dual of the left reduction is inclusion of the finite torsion under the Weil forms. This also proves that the kernel calculation could be made entirely with the finite sequences, without postulating a perfect pairing on an infinite group.

Write \(Q_U\) for the top-row pairing. By (2) the dual input \(y\) pulls back to \((y,jy)\), with no unit ambiguity. For \(x,y\in A[p^\infty]\) we obtain
\[
                C_j(x,y)=Q_U(x,(y,0))+jQ_U(x,(0,y)).
\]
Taking \(j=0,1,2\) proves the first two assertions prime by prime. These are alternating forms by the usual self-dual Flach pairing (also Morgan–Smith §5, with 2 invertible). For \(j=0\) the kernel theorem on the bottom row gives exactly the image under \(P\) from the elliptic \(P^2\)-Selmer group. Replacing \(P\) by \(N\) there multiplies the map by a unit on this component. Summing proves (1).

## What the two marked pairings recover

Put \(B=\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)\), and let \(r_a\) denote the number of elementary factors of \(B\) of length at least \(a\), counting each divisible direction as infinite length. The group \(A[p^\infty]=B[p^m]\) determines \(r_1,\dots,r_m\). The \(p\)-component of the radical in (1) is \(p^m B[p^{2m}]\); its elementary factors of length at least \(a\), \(1\le a\le m\), are counted by \(r_{m+a}\). Indeed an individual factor of length \(e\) contributes length \(\max(0,\min(e,2m)-m)\), also for \(e=\infty\). Thus the marked pairings determine the full abstract group \(B[p^{2m}]\), including the exact multiplicity \(r_a-r_{a+1}\) of each finite length \(a<2m\) in the finite quotient of the usual Sha. Here the Kummer submodule of \(B\) is divisible of corank two and splits as an abstract group. Equivalently
\[
        \#\operatorname{Sel}_{N^2}=\#A\cdot\#\operatorname{rad}(2C_1-C_2).
\]

In particular for the squarefree lists of R354, failure of the infinite-prime target forces \(N^4\) to divide the order of this radical for **both** curves once the primes are large: the divisible directions alone would give at least four dimensions at every prime. Conversely a radical of order below \(N^4\) for one curve along an unbounded sequence of those lists suffices for the infinite-prime target by evenness of the coranks. At a single prime, obtaining just two surviving directions at any depth suffices. No such bound for infinitely many primes has been proved here. In particular the two finite group orders cannot be substituted for the relative position of their marked pairings.
