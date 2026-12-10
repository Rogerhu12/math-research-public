# Four further arithmetic constraints on the two original Robert functions

**R57 Supplement 370 (proved).** Under R365–369, nonzero residual Sha forces not only the three zeros of R366 but also the vanishing of one further first-order scalar and three corrected second-order scalars of the original function. This uses its second local coordinate. Part 1 also gives a sharper order bound on the cyclotomic axis. No external nonvanishing is assumed.

# The full cyclotomic linear coefficient and a strict compact cup

**Part 1.** Keep R369 and its cyclotomic coordinate $Z$. Identify $T=O\otimes T_pE$ over the rationals, with its extended alternating Weil form. Let $a_{\mathbf Q}$ be the integral cyclotomic exponent whose restriction to $K$ is $a$ of R369. Indeed the principal cyclotomic character on the plus line is the square of the corresponding principal CM factor, and squaring is invertible there.

Let $x$ be a primitive vector in the kernel of localization on the two-dimensional saturated Mordell–Weil lattice over $O$. It exists because the localization has rank one, and the kernel is saturated by local torsion freeness. Define
$$
         D_p=\operatorname{tr}_{\mathbf Q,S}
                   (a_{\mathbf Q}\cup x_c\cup x)\in O ,
$$
contracting by the Weil form. Here $x_c$ is the compactly supported lift: the $p$-local class is zero, and the old local cohomology vanishes at the primes under consideration; use modified Tate complexes at infinity. Finite local degree zero vanishes at every place in $S$ by the residual hypotheses of R353, so this lift is unique. Up to a unit square this definition is independent of $x$. Take the valuation of a vector to mean the minimum of its coordinate valuations, with $v_p(0)=\infty$. We claim
$$
 v_p([Z]u(Z,0))=
 \begin{cases}
     h+2\rho+v_p(D_p),&c=0,\\
     \infty,&c>0 .
 \end{cases}                                                       \tag{1}
$$
Neither $D_p\ne0$ nor finiteness is assumed. This is a different cup from the nonzero **alternating** anticyclotomic height of R357, where the two arguments are independent.

## No scalar of unknown order

Use the basis of R369, choosing the first vector so that after $Z=0$ it spans the annihilator of the full discrete minus condition on the anticyclotomic tower. This is possible by the split integral local lines in R361, followed by lifting a basis. The module on which that annihilator is taken is exactly the dual local module here: after twisting by the inverse Tate character and taking the cyclotomic coinvariants, the norm module is dual to the full discrete local classes on the anticyclotomic tower. This follows by restriction to the full division field as in R369; the nontrivial tame scalar kills the two outer cohomology groups also for the subgroup over that tower. The global version identifies the corresponding quotient of $X$ with the relaxed dual. Both identifications are compatible with localization by reciprocity.

Consequently $M_-(0,W)$ presents the actual $X_-$ of R362. Its nonzero determinant generates the characteristic ideal, by localization at height one. It is therefore a unit times $\mathscr L_d$ by R362. In this convention $W$ acts by the untwisted division action divided by $\psi$, exactly the twisted-unit convention of R306 and R363; the characteristic ideal is taken in this same action. Equivalently the elementary module argument uses the action on the local reciprocity group, paired with the inverse action on characters.

The content ideal of $u(0,W)$ is $(\mathscr L_d)$ by R306 (5) and the primitive signed line (the fixed smoothing factor is a unit). Since $u$ is a scalar multiple of $(f_+,-f_-)$, one must also know that the first entry on this slice cannot reduce the content valuation. In fact $f_+(0,W)=0$ if the second basis vector on this slice is chosen to span the annihilator of the discrete plus condition: then its matrix presents the rank-one module $X_+$ by exactly the same argument. We choose both basis vectors this way. Thus the scalar specializes to a unit, so is itself a unit in $R$. By R369 the minus determinant has no terms below degree two. This reduces (1) to the first derivative of the plus determinant for $c=0$.

## Computing the determinant via a lift at each depth

Suppose $c=0$. The canonical inclusion of the strict compact group into the compact usual group identifies the strict lattice with $Ox$. Indeed the compact usual group is the Tate module of $B_-$, now the saturated external scalar extension of the rational point lattice. Compact plus is also $Ox$. To see this, its rational localization lies on the plus axis, while the relaxed compact localization lies on the minus axis since it is isotropic by reciprocity and already contains a nonzero vector on that axis. Thus the compact plus group is strict. Here passage from the finite propagated conditions to the compact group uses the inverse limit of $B_\pm[p^n]$ with transitions multiplication by $p$; finite-level invariants vanish, and the integral class group injects into rational cohomology by discrete-invariant vanishing. In particular $x\bmod p^n$ generates the $p^n$-torsion of the divisible part of $B_+$ at every depth.

Make constant invertible row and column changes so that the ground matrix $M_+(0,0)$ is diagonal with a single zero, last, and all other diagonal entries powers of $p$ of total valuation $h+2\rho$. Put $d$ equal to the last diagonal entry of the transformed $Z$-linear matrix at the origin. Then
$$
                 v_p([Z]f_+(Z,0))=h+2\rho+v_p(d).                 \tag{2}
$$
We compare the divisibilities of $d$ and $D_p$ without dividing by the torsion elementary factors.

For $n\ge1$, let $A_n=O_n[\epsilon]/\epsilon^2$, and specialize by $Z=\epsilon,W=0$. Use the character $\psi(1+\epsilon a)$ on $K$, inducing to the representation $T'_n=(T/p^n)(1+\epsilon a_{\mathbf Q})$ with coefficients extended to $A_n$. The finite group of global classes on this module satisfying the condition of vanishing on $v_+$ is the kernel of the specialized transpose matrix $M_+^t$ on $A_n$-columns.

In detail, the tame-scalar argument of R369 works with these finite coefficients, giving equivariant homomorphisms to $A_n$ from the tower group. Applying $\operatorname{Hom}_R(-,A_n)$ to the presentation gives the transpose equation, and local reciprocity imposes evaluation at the extra column. All identifications commute with coefficient reduction and multiplication by $\epsilon$. Locally the condition is free of rank one since the column in $U$ is a basis vector; it intersects the infinitesimal part in $\epsilon L_+[p^n]$. We identify $T/p^n$ with the discrete $p^n$-torsion by division by $p^n$.

Put $e=e_+$ of R369. In ground Smith coordinates the reduction of $x$ is a unit times the final basis vector: over $O$ it generates the kernel, and reductions are compatible. To lift $p^e x\bmod p^n$ one solves the transpose equation to first order. In every nonfinal coordinate the required right side is divisible by $p^e$ and the corresponding nonzero diagonal entry divides $p^e$. The last equation alone remains. Thus the lift exists if and only if
$$
                       p^e d\equiv0\pmod {p^n}.                    \tag{3}
$$

## The same obstruction in compact support

The extension by the infinitesimal submodule of $T'_n$ has compactly supported connecting morphism given on $p^e x_c$ by
$$
              \pm p^e a_{\mathbf Q}\cup x_c
                         \quad\text{in}\quad H^2_c(\mathbf Q,S,T/p^n).
$$
Indeed lifting a cocycle to the constant coefficient of the dual numbers changes its differential in the $\epsilon$ coefficient by the twist $a_{\mathbf Q}(g)g$ on the first argument. The same formula on the local trivializing cochains gives the compactly supported cup, with the cone sign convention (compare R357).

The lift with the allowed plus condition exists exactly when this obstruction belongs to the boundary image of $L_+[p^n]$ in compactly supported degree two. For clarity, first forget the local trivializations. If the global obstruction is zero, take a global cocycle lifting the ground cocycle (adjust by a lifted coboundary as necessary). Subtract differentials of lifts of the chosen local trivializations from its restrictions. The remaining local cocycles have coefficients in $\epsilon T'_n$, identified with $T/p^n$; their boundary represents the compact obstruction up to sign. Changing the global lift changes their classes by the localization of a ground global class. The compact support exact sequence says precisely that the boundary can then be represented by an allowed local class if and only if these classes can be adjusted into that condition. Conversely any boundary has zero global image, so the preliminary global lift exists. At old places the groups vanish and the local inclusion of the infinitesimal subgroup is injective on degree one by degree-zero vanishing.

Finite Poitou–Tate duality identifies the annihilator of the permitted local boundary with $B_+[p^n]$ under the Weil form. The pairing of the obstruction with a class $y$ there is
$$
          \pm p^e\operatorname{tr}_{\mathbf Q,S}
                         (a_{\mathbf Q}\cup x_c\cup y)\bmod p^n .
$$

Over $O$ this is the perfect duality over $\mathbf Z_p$ with the unramified trace pairing, evaluated also on scalar multiples of the second argument. The finite complement to the divisible part is killed by $p^e$. On the divisible part at this depth it suffices to take the generator $y=x\bmod p^n$. The lift criterion is therefore $p^eD_p=0\bmod p^n$. Compare with (3) for every $n$; this proves equality of the valuations, even if infinite. Equation (2) proves (1), with the $c>0$ branch already given by R369.

Finally the product $P_{1,0,n}$ of R369, by itself, is a $p^n$-th power exactly when the valuation in (1) is at least $n$. Indeed the weighted-sum injection of R363 has a split constant term and $u$ has zero constant term, so the linear coefficient is tested separately. The anticyclotomic linear coefficient is identically zero. A failure of this one cyclotomic test gives $h+2\rho\le n-1$. A vanishing strict cup would lose this linear test even in the finite case; nothing here asserts its nonvanishing across primes or removes the need for a horizontal input.

# Two independent residual coordinates and the exact missing linear reading

**Part 2.** We compute the other coordinate of the local rank-two module and the two first derivatives on it, all in the same second division field as R365. Put $k=\mathbf F_q,\ q=p^2,\ N=q-1$, and use $x$ of R365. For any principal unit $v$ of $F_2$, take the following coefficients in $k[x]/x^{qN}$:
$$
 C_m(v)=[x^{mN}]\,v'/v,\qquad
 D_j(v)=\big([x^{p-1+jN}]\,v'/v\big)^p.
$$
All indices below are within the indicated precision for sufficiently large $p$. The operators are first defined on actual units and then extended $k$-linearly on the tensor product. They factor through the tame $e_\omega$-projection by the power of the tame character (the Frobenius in $D_j$ matters). By the Cartier identity
$$
 C_1=C_0,\qquad D_{pm}=C_m,\qquad D_1=C_{p+1}
$$
at the indices in use. In particular we retain the actual smoothing and old orbit throughout.

For the original $v=G(x)$ with its residue root removed, one has
$$
 D_{p+1}=0,\qquad
 \boxed{\ \mathcal D=D_{2p+1}-C_{p+2}-C_3/2
                  =(D_{p+2}-C_{2p+1})/2-C_{p+2}.\ }               \tag{1}
$$
The common value is nonzero precisely when the cyclotomic linear coefficient of Part 1 is primitive. Thus
$$
 \mathcal D\ne0\quad\Longleftrightarrow\quad
 \mathrm{Sha}(E/\mathbf Q)[p]=0,\quad \rho=0,\quad D_p^{\rm cup}\in O^\times ,
$$
where $D_p^{\rm cup}$ denotes the strict cup of Part 1, distinct from the differential notation here.

## Actual wild substitutions

Write $\delta_a v=([1-p\widetilde a]-1)v$ in additive unit notation, $a\in k$. We give the difference table, writing $\delta_a f$ for the functional $v\mapsto f(\delta_a v)$. Put $A=C_1,\ B=C_2,\ C=C_{p+1}$. Then
$$
\begin{aligned}
 \delta_a A&=0,&\delta_a B&=-a A,&\delta_a C&=-a^p A,\\
 \delta_a C_3&=-2a B+a^2 A,\\
 \delta_a C_{p+2}&=-a^p B-a C+(a^{p+1}-a^p)A,\\
 \delta_a C_{2p+1}&=-2a^p C+a^{2p}A,\\
 \delta_a D_{p+1}&=-(a^p+a)A,\\
 \delta_a D_{p+2}&=-2a^p D_{p+1}-2a C+(a^{2p}+2a^{p+1})A,\\
 \delta_a D_{2p+1}&=-a^p B-a D_{p+1}
                         +(a^{p+1}-a+a^2/2)A .
\end{aligned}                                                       \tag{2}
$$

To verify every entry, use $x\mapsto xH_a(S)$, $S=x^N$, of R365 (3), with derivative one. In the $C$ table take $(b,z)=(0,a)$ and input row $Y_m=C_m$; in the $D$ table take $(b,z)=(p-1,a^p)$, $Y_m=D_m$, applying the Frobenius after extracting the coefficient. Up to the required order the multiplier of row $m$ is
$$
 (1+z S+z^p S^{p+1}-z^{2p}S^{2p+1}/2)^{b-m}
$$
since $H_a^q=1$ through these degrees. In the difference at index $n$, terms with no correction give
$$
  \sum_{t=1}^{n}(-1)^t\binom{n-b-1}{t}z^t Y_{n-t}.
$$
Here the binomial for a negative upper index is integral in the usual generalized sense. Terms with one $p+1$ correction give
$$
 \sum_{t=1}^{n-p}t(-1)^t\binom{n-p-b-1}{t}z^{t-1+p}Y_{n-p-t},
$$
since one of the $t$ factors is replaced. Two corrections cannot occur. The $2p+1$ correction gives only $-bz^{2p}Y_0/2$ at the last index. Applying Lucas to the first sums gives (2) after the following corrections: on the first table only $-a^p A$ at $p+2$; on the second, $-a A$ at $p+1$, $-2a C+2a^{p+1}A$ at $p+2$, and $(-a+a^2/2)A$ at $2p+1$. Indeed the respective upper indices for the one-correction sum at $p+1,p+2,2p+1$ are $0,1,p$ and $1-p,2-p,1$.

## Reading the missing coordinate

Let $M=e_\omega(k\otimes U(F_2))$, $J$ the wild augmentation ideal at that level. R363 gives freeness of rank two over the group algebra of the additive group of $k$. Define
$$
 L=D_{p+1}-B-C,\quad
 X=D_{2p+1}-C_{p+2}-C_3/2+C-B,\quad
 Y=(D_{p+2}-C_{2p+1})/2-C_{p+2}+C .
$$
By (2),
$$
             \delta_a L=0,\qquad \delta_a X=-aL,\qquad
             \delta_a Y=-a^p L.                                     \tag{3}
$$
In particular $A,L$ descend to $M/JM$. They form a basis of its dual. Indeed $A(1+x)=1$, while for $v=1+x^{p+(p+1)N}$ the first functional vanishes, $B=C=0$, and $D_{p+1}=-1$ since $p+(p+1)N=-1\bmod p$. This is also a proof using honest units before extending scalars. The four functionals $B,C,X,Y$ restricted to $JM/J^2M$ form a dual basis: (2)–(3) give the two independent additive maps $a,a^p$ on each independent coordinate. They are independent over $k$ as functions of $a\in k$, and the dimension is four by freeness.

For the original $u$ its constant term vanishes by R369. Modulo $p$, translation at the Tate character is trivial on the wild group. Passing from the full two-variable module to this finite layer introduces the two $p$-th powers of the augmentation variables, so it preserves everything through first order. Hence $u\in JM$, giving $D_{p+1}=0$ since $B=C=0$ by R365. Its anticyclotomic restriction is divisible by the square of the variable by R363. Thus modulo $J^2M$ it is $\delta_1 v$ for some $v\in M$, because the cyclotomic generator may be taken to be $1-p$, and specializing to the anticyclotomic direction kills precisely that cyclotomic variable. Then $A(v)=-B(u)=0$ and $X(u)=Y(u)=-L(v)$. By the two independent coordinates, $L(v)\ne0$ precisely when the full cyclotomic derivative is nonzero modulo $p$. This proves (1) and the assertion from Part 1.

Consequently nonzero residual Sha forces simultaneous zero of
$$
    C_3,\ C_{p+2},\ C_{2p+1},\ D_{p+2},\ D_{2p+1}
$$
by R366 and (1). The new equality between the last two readings is unconditional on these curves and does not supply a horizontal nonvanishing theorem.

# Both Honda triangles give the full residual Taylor expansion through total degree p−2

**Part 3.** Work with Part 2's $M,J,k$, and the same $C,D$ on the second division field of R365. Set
$$
 A_{ij}=C_{1+i+pj},\qquad E_{ij}=D_{p+1+i+pj},\qquad
 L_{ij}=\frac{E_{ij}-A_{j,i+1}}{i+1}-\frac{A_{j+1,i}}{j+1}
                      \quad (i,j\ge0,\ i+j\le p-2).
$$
Use $A$ also for $i+j=p-1$ where needed in this definition. All entries are genuine differentials of a unit in $F_2$, in the two tame embeddings of the **same** original component. For every $0\le m\le p-2$ the functionals
$$
         \{ A_{ij},L_{ij}:i+j\le m\}
        \quad\text{form a basis of}\quad (M/J^{m+1}M)^*.             \tag{1}
$$
This is not a test on only one of the two free local summands. In particular for $m=2$ vanishing of the twelve indicated readings is equivalent to vanishing of the entire residual quadratic truncation of R369. For the actual original $u$, $A_{00},A_{10},A_{01},L_{00}$ vanish, and $L_{10}=L_{01}=\mathcal D$ in (1) of Part 2. Hence **seven scalars** suffice: $\mathcal D$, the three $A$'s and the three $L$'s of total degree two. If any one of the seven is nonzero, the usual original primary is zero. We do not assert the converse of this last implication.

## Substitution by the inverse

For $0\le n\le p(p-1)+1$ in the $C$ row and $0\le n\le p(p-1)+1$ in the $D$ row all powers used are below $qN$. Let $\delta_a$ be Part 2's difference. Put $S=x^N$, $H=H_{-a}(S)$ of R365 and R367, and $\bar H$ its coefficientwise $p$-power. Then
$$
 \delta_a C_n=\sum_{l=1}^n[S^l]H^{n-1} C_{n-l},\qquad
 \delta_a D_n=\sum_{l=1}^n[S^l]\bar H^{n-p} D_{n-l}.                 \tag{2}
$$
Indeed the extraction of the coefficient of $x^{s-1}$ in a differential is residue after multiplication by $x^{-s}$. Perform the formal change of variable inverse to the action, replacing that factor by $x^{-s}H^{-s}$ and taking the residue against the original differential. The inverse multiplier corresponds to $1+p\widetilde a\bmod p^2$, which gives the correct series through the required range since $[p^2]$ starts at $x^{q^2}$. One may work with formal representatives first; all coefficients used are independent of the lift from the truncated ring. For $s=1+nN$ or $p+nN$, the exponents reduce modulo $q$ by Frobenius since $n<q$. This proves (2), with the second sum then transformed by the coefficient Frobenius. The argument uses the formal residue change of variable for an invertible parameter, not division by $s$.

We only need the following shape through degree $p(p-1)+1$:
$$
       H=1-a S-\sum_{b=1}^{p-1} a^{pb} S^{1+pb}/b,\qquad
       H^p=1-a^p S^p.
$$
This is R367 (3) one term further: the same direct logarithm expansion has $1+(p(p-1)+1)N<q^2$ and $p(p+1)>p(p-1)+1$, so the last divided binomial $b=p-1$ contributes as displayed. In particular for $i+j\le p-1$,
$$
 \delta_a A_{ij}=-i a A_{i-1,j}-j a^p A_{i,j-1}
                         +\text{$A$-terms of degree at most $i+j-2$} .  \tag{3}
$$
Throughout, omit negative indices multiplied by zero. Indeed the multiplier is $H^i(H^p)^j$; choosing $l\le i$ nonconstant factors of $H$, with correction weights summing to $b$, and $t\le j$ of $H^p$ gives indices $i-l,j-t-b$. Negative second index is impossible in the extracted range except potentially $i-l=p-1$, where one would need $l=0,\ t+b>j$, also impossible. The two single uncorrected choices give exactly (3).

## The two boundary corrections

Write $m=i+j\le p-2$. In (2) for $E_{ij}$ the multiplier is $\bar H^{1+i}(\bar H^p)^j$. Put $i'=i-l,\ j'=j-t-b$ for its analogous choices, now $l\le i+1$. A term with both indices nonnegative contributes $E_{i'j'}$. For $i'=-1$ or $j'=-1$ use
$$
  E_{-1,j'}=D_{p(1+j')}=C_{1+j'}=A_{j',0}\quad(j'\ge0),\qquad
  E_{i',-1}=D_{1+i'}=C_{1+p(1+i')}=A_{0,1+i'}\quad(i'\ge-1).
$$
For the double boundary use $D_0=C_0=C_1$ in the last identity. These follow from the logarithmic derivative Cartier identity. No lower index can occur since $1+i'\le p-1$.

Define $T_{ij}=A_{j,i+1}+(i+1)A_{j+1,i}/(j+1)$, so $E_{ij}=(i+1)L_{ij}+T_{ij}$. In the difference of $E_{ij}$, keep only terms on $A$ of degree at least $m$ or $L$ of degree at least $m-1$. In the interior these can only come from
$$
              -(i+1)a^p E_{i-1,j}-j a E_{i,j-1}
$$
when the entries exist: for the other terms $l+t+b\ge2$ and converting $E$ to $A$ increases degree by just one. On the first boundary $i'=-1,j'\ge0$ the degree $j'$ can reach $m$ only for $i=0,t=b=0$. This contributes $-a^p A_{j,0}$.

On the second boundary $j'=-1$ one has $b\ge1,\ l\ge1$. Then $1+i-l\ge m$ requires $j=0,\ l=1,\ t=0,\ b=1$. This contributes $-(i+1)a A_{0,i}$, including the possibility $i=0$.

On substituting the $T$'s in the two interior terms and including just these boundary terms, the entire $A$-part in degree $m$ is
$$
 -(i+1)a^p A_{j,i}
 -\frac{i(i+1)}{j+1}a^p A_{j+1,i-1}
 -j a A_{j-1,i+1}-(i+1)a A_{j,i}.
$$
This is exactly the degree $m$ part of $\delta_a T_{ij}$ by (3). Subtracting and dividing by $i+1$ therefore gives
$$
 \delta_a L_{ij}=-i a^p L_{i-1,j}-j a L_{i,j-1}
   +\text{$A$-terms of degree $\le m-1$ and $L$-terms of degree $\le m-2$}.
                                                                    \tag{4}
$$
In particular these differences kill both degree-zero coordinates.

## Completeness

The two differences (3)–(4) drop degree at least one. Thus the indicated functionals vanish on $J^{m+1}M$. They are independent, by induction. For degree zero use Part 2. If a relation has highest degree $m\ge1$, take its difference for each $a$. Among the top $L$-terms of degree $m-1$, the coefficient at $(u,v)$ is
$$
          -(u+1)a^p \lambda_{u+1,v}-(v+1)a\lambda_{u,v+1},
$$
where $\lambda$ are the degree-$m$ coefficients of $L$ in the relation. By induction and independence of the functions $a,a^p$, all these $\lambda$ vanish. The same argument with the two functions interchanged kills the leading $A$-coefficients by (3); the lower relation is zero by induction. Since $M$ is free of rank two over $k[s,t]/(s^p,t^p)$, the required dimension is $2\binom{m+2}{2}$, exactly the number obtained. This proves (1).

Finally $m<p$, so the two group relations of that finite layer are invisible in the stated quotient of the full residual power series module, by R363. The translated coordinates at the Tate character are the same modulo $p$. The claims about the original unit now follow by R369 and Part 2: $L_{01}=X-C+B,\ L_{10}=Y-C$ in the latter note's notation. In particular nonzero original residual Sha implies both triangular families vanish through degree two. More generally R366 forces both families to vanish through degree $\min(r-2,p-2)$. This determines the residual local truncation, not the number of primes having any prescribed first nonzero degree.
