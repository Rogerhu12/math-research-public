# R2936 — An exact private Hecke valuation formula for complete lifts of the original angular residue with no third-point correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exact-private-hecke-valuation-formula-for-complete-lifts-of-the-original-angular-residue-with-no-third-point-correction.md)。以下保留全部证明正文。

# An exact private Hecke valuation formula for complete lifts of the original angular residue with no third-point correction

Use the original rational quaternionic edge frames and cubic weights for $A:y^2=x^3+225$ and $B:y^2=x^3+2025$ in R2928 and R2932. Write $K=\mathbf Q(\sqrt{-3})$. A finite marked list $\Phi$ puts at each old vertex $x$ integer-weighted Möbius functions $\phi_t$ of rational quaternions in the fixed splitting over $K$. It includes the actual old cubic list $\Phi_0$, and each first-conductor list of R2928. At a good split $r$ write
$$
      U_{\Phi,r}(x,L)=
             \prod_{\substack{t\text{ at }x\\\phi_t(L)\ne0,\infty\bmod r}}
                                \phi_t(L)^{m_t},\qquad
      M_\Phi(r)=\prod_{x,L}U_{\Phi,r}(x,L)^{f(y_{x,r,L})}
                              \in\mathbf F_r^\times .                         \tag{1}
$$
Keep individual markings when supports overlap. For the old list this is the original first residue (up to fixed old tracing and coordinate); for a first-conductor list its index is the original two-prime mixed moment.

Let $D$ be a second imaginary quadratic field embedded in the definite quaternion algebra. At every old vertex $y$ select one eigenline $z_y\in\mathbf P^1(KD)$ of a rational embedding of $D$. For $r$ split in $K$ and inert in $D$ outside fixed bad places take the complete characteristic-zero edge product
$$
             W_\Phi(r)=\prod_{\gamma:y\to x}
                \ \prod_{\substack{t\text{ at }x\\
                               \phi_t(L_\gamma)\ne0,\infty\bmod r}}
                          \phi_t(\gamma z_y)^{m_t f(y)},\qquad
             Z_\Phi(r)=N_{KD/K}W_\Phi(r).                                     \tag{2}
$$
Then $\overline{W_\Phi(r)}=M_\Phi(r)$ and $\overline{Z_\Phi(r)}=M_\Phi(r)^2$. There is **no** third-mark correction. Indeed both conjugate $D$-eigenlines reduce outside $\mathbf P^1(\mathbf F_r)$, so lie in the kernel of none of the rank-one reduced arrows. Every retained unit specializes to the value required in (1).

At a fixed good $s$ split in $K$ and ramified in $D$, mark one prime of $K$ over $s$. Suppose the chosen third embeddings are locally optimal there and their eigenlines reduce to the assigned $\ell_{s,y}\in\mathbf P^1(\mathbf F_s)$. Take $s$ away from the bad frames of the individual Möbius functions, so their two marks are distinct modulo $s$. On the old definite **Iwahori-level module at $s$**, put
$$
  C_s(y,L)=f(y){\bf1}_{L=\ell_{s,y}},\qquad
  B_{\Phi,s}=\sum_{x,t\text{ at }x}m_t
          \big([x,\phi_t^{-1}0]-[x,\phi_t^{-1}\infty]\big)\pmod{s\text{-marks}} .
$$
The last notation means reduction of the two marked projective lines at $s$, with their integer multiplicities retained. If $r$ also splits the fixed torus class fields of all the oriented $K$-marks of $\Phi$, then the integral valuation is exactly
$$
                         v_{\mathfrak s}Z_\Phi(r)
                         =\langle (T_r-2) C_s,B_{\Phi,s}\rangle .               \tag{3}
$$
Thus (3) is a fixed modular coefficient for the lift whose reduction at the study conductor is the **actual** residue in (1). There is no tail from deeper congruences at $s$.

For any fixed $d$ one can choose fixed $s_1,\ldots,s_d$, one $D$, one system of third embeddings, and integral good Hecke correspondences $P_1,\ldots,P_d$ giving all the following simultaneously. Take $\Phi_0$ with the fixed nonzero old support in R2872, so that $M_{\Phi_0}(r)$ gives a fixed nonzero power of the original first reading on the indicated large primaries. At every sufficiently large $p$ and every $a\ge1$ a positive-density set of regular split $r\equiv1\bmod p^a$ satisfies
$$
 \begin{split}
        M_{P_i\Phi_0}(r)&=1 \quad\text{in }\mathbf F_r^\times
                                             \qquad(1\le i\le d),\\
        \big(v_{\mathfrak s_j}Z_{P_i\Phi_0}(r)\big)_{i,j}
                             &\text{ is diagonal and invertible modulo }p .      \tag{4}
 \end{split}
$$
The first equality actually holds at every eligible good $r$, without selecting a special Frobenius. In particular $d$ global correction terms with full independent Kummer coordinates outside $r$ can have residue exactly one at that same $r$. Adding the unchanged old list to each $P_i\Phi_0$ gives complete edge products all reducing to the same true $M_{\Phi_0}(r)$, whose ratios to the old product exhibit the independent valuations. This construction uses only genuine integral Hecke operations on the original rational frames. Even for these canonical edge lifts, independent valuations at fixed auxiliary places alone do not force independence of their residues at the varying place.

## The equality of valuations

A ramified maximal quadratic torus in $\operatorname{GL}_2(\mathbf Q_s)$ at an optimal vertex may be described in an integral frame by the two lines of affine coordinates $\pm\sqrt{s u}$ up to an integral projective substitution, for $u\in\mathbf Z_s^\times$ and odd $s$. Its common reduced line can be prescribed at will by that substitution. With the fixed base marking of $K$ at $s$, the two lines are in a ramified quadratic extension of $\mathbf Q_s$. Each has contact exactly $1/2$ with **every** rational line lifting the common reduction, and zero contact with a line of different reduction. The assertion is invariant under an integral projective change of frames, using normalized local coordinates. For an arrow of norm $r\ne s$, its matrix at $s$ is a projective unit and takes the common reduced line to $\gamma\ell_{s,y}$. For an integral projective unit $\phi_t$ the $s$-valuation of $\phi_t(\gamma z_y)$ is therefore $+1/2$, $-1/2$ or zero according to whether the resulting residue is its zero mark, its pole mark, or neither. Both conjugate factors give the same valuation. This proves the term-by-term rule for $Z_\Phi$.

Without omitting either horizontal arrow for $t$, this rule summed over all arrows gives precisely $\langle T_r C_s,B_{\Phi,s}\rangle$: the action at the coprime prime $r$ transports the $s$-line by the integral matrix $\gamma$. By the torus class splitting condition, each of the two omitted arrows returns to the same $x$ and can be represented by an element of the rational $K$-torus fixing both marks, as in R2932. Its matrix at $s$ fixes their distinct reductions, so its contribution is exactly the corresponding term of $\langle C_s,B_{\Phi,s}\rangle$. Removing the two yields (3), independently of any relative coincidences among marks belonging to different $t$.

## Good Hecke operations before reduction

For a good Hecke operator $T_b$ at an auxiliary prime $b$, replace every marked factor $\phi_t$ at $x$ by the list $\phi_t\circ\eta$ at $y$ over all arrows $\eta:y\to x$ of norm $b$, with the original integer weight. Extend additively to integer combinations of lists (subtraction negates the exponents) and iteratively to integral Hecke polynomials $P$. Only finitely many additional directions occur. At any good $r$ outside the auxiliary supports, $\eta$ is projectively invertible there. With the separate marked omissions kept throughout, the local list for $T_b\Phi$ is exactly the multiplicative $b$-Hecke translate of the function $U_{\Phi,r}$ on $r$-flags. This holds even at a zero or a pole, since the invalid factor after substitution is exactly the earlier invalid factor at $\eta L$. On the other hand $(x,L)\mapsto f(y_{x,r,L})$ is the second old degeneracy lift of $f$ and has $b$-eigenvalue $a_b(B)$. Hecke self-adjointness with the projective central convention gives
$$
                   M_{P\Phi}(r)=M_\Phi(r)^{e_f(P)}                         \tag{5}
$$
in the finite field itself, where $e_f(P)$ denotes the integral old eigenvalue. One may equivalently use the adjoint correspondence throughout in the dual divisor convention. At the chosen $s$ the signed-mark divisors satisfy $B_{P\Phi,s}=P B_{\Phi,s}$ with the matching divisor action. These statements involve transformations of genuine lists, rather than an equality of principal divisors that might omit constants or marked tangent data.

## Purely new test vectors

Choose large $s_i$ split in $K$ and the finite fields marking the old torus orbits, with distinct reductions of the finitely many distinct oriented marks in each chart. Use the neat principal old orientation of R2928, so opposite marks do not coincide. Write $B_{0,i}=B_{\Phi_0,s_i}$. Its first degeneracy trace is zero term by term since it is a difference of two lines at the same vertex. Its second degeneracy trace is likewise zero: the two marked horizontal $s_i$-neighbors both return to the same old vertex by the prescribed torus splitting. In characteristic zero $B_{0,i}$ therefore lies in the $s_i$-new space, after identification by the rational mass pairing. It is nonzero, including on a vertex where $f$ is nonzero. For this last detail take the optional fixed old split conductor in R2872 with a nonzero actual table value, and a cubic coordinate nonzero on that old marking. Forgetting the fixed old conductor multiplies the single fresh first moment by the nonzero integral augmentation of its Hecke deletion factor, because the empty toric period vanishes. This explains the indicated fixed power and does not impose any new varying auxiliary condition.

Use the rational good-Hecke decomposition on the fixed level-$s_i$ module. It is semisimple in characteristic zero, with adjoints available. Choose a rational eigenpacket whose projection $B_i'$ of $B_{0,i}$ is nonzero on a vertex where $f$ is nonzero. On that vertex the projection is nonconstant as a function of the $s_i$-line: the first degeneracy trace remains zero. This eigenpacket is cuspidal, since one-dimensional norm systems are already old. Its associated classical newform $f_i$ is Steinberg up to unramified twist at $s_i$ and unramified at the other $s_j$. In particular it is non-CM. By rational spectral projection on the finite direct sum of these modules, there is an integral good Hecke correspondence $P_i$ whose action on the whole $s_i$-module is a nonzero integer $c_i$ times projection to this rational packet, and whose action on all the other selected modules and on $f$ is zero. All Hecke primes used can avoid the entire fixed old and testing levels: strong multiplicity one separates the systems, and the others are unramified at $s_i$. At projectively neat level one may use the unweighted flag pairing, or use the fixed rational mass factors throughout. In particular $e_f(P_i)=0$ and (5) proves the first part of (4).

At each $s_i$ choose the $\ell_{s_i,y}$ so that $\langle C_{s_i},B_i'\rangle\ne0$. Varying one line at a vertex where $f$ is nonzero and $B_i'$ nonconstant achieves this with all other choices fixed. Now choose $D$ nonsplit at all ramified primes of the original definite algebra and ramified at these $s_i$. It may be ramified at one further fresh prime outside all the fixed levels, torus fields and representation conductors, by quadratic weak approximation. This allows its prescribed inert Frobenius at $r$ independently of those data. For each $y$ use weak approximation on the rational definite quaternion algebra to conjugate one embedding of $D$ to an optimal ramified torus with the prescribed reduced eigenline at every $s_i$. These are nonempty open local conditions. The resulting eigenlines are all in the one field $KD$, and the actual rational functions in (2) are nonzero at them since the first marks and their rational transforms are of different CM type.

## Regular conductors with unit diagonal

For the fixed non-CM packet at each $s_i$, use the same single-form large image and private inertia argument as in R2924. On a fixed finite-index old subgroup eliminating the inner twists and nebentypus, for all sufficiently large $p$ its derived residual image contains the full product of $\mathrm{SL}_2$ over the residue fields of the inner-twist fixed coefficient field. The inertia at $s_i$ has a noncentral unipotent in every factor: the toric monodromy pairing for the fixed Steinberg modular abelian variety is nonsingular integrally away from a fixed finite index. The normal closure of the intersection of that inertia with the fixed old subgroup therefore surjects onto this entire derived product, by taking commutators supported in one factor at a time. It fixes the other selected packets, the CM study torsion, and all specified data unramified at $s_i$. Intersect also with the kernel of the fixed quadratic character of $D$; this fixed index leaves the residual unipotents nonzero for large $p$. This uses the Ribet–Momose single-form theorem in the formulation of Loeffler, *Images of adelic Galois representations for modular forms*, §2, and the semistable toric pairing of SGA 7 I, Exposé IX; the detailed argument for these exact private signs is in R2924.

Start with an element fixing the required torus and old fields, regular $-I$ on the CM study torsion and with determinant one modulo $p^a$. The torus and old fields are fixed before $p$; the good CM inertia at large $p$ supplies that baseline. Choose its $D$-action to be nontrivial using inertia at the additional fresh ramified prime if needed, where all the other named representations and old fields are unramified. Then adjust in the private derived products so the Frobenius acts by $-I\bmod p$ simultaneously in each chosen new packet, including its coefficient conjugates. Chebotarev gives the stated positive-density $r$ with all the prescribed splitting and regularity. In (3) the $j$th valuation for $P_i\Phi_0$ vanishes identically when $j\ne i$. For $j=i$ it is congruent modulo $p$ to $-4c_i\langle C_{s_i},B_i'\rangle$, a fixed nonzero rational and hence a unit at every sufficiently large $p$. This proves (4) with the same $r$ for the entire diagonal. No inference from these outside valuations to nontriviality of $M_{\Phi_0}(r)$ at $r$ is used.
