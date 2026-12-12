# R2529 — One determinant with actual scalars for all inert CM moments and one point-pairing constant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-determinant-with-actual-scalars-for-all-inert-cm-moments-and-one-point-pairing-constant.md)。以下保留全部证明正文。

# One determinant with actual scalars for all inert CM moments and one point-pairing constant

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, large study prime $r$ of either type, $n=r^a$, $D=\mathbf Z/n$ and $O$ the integers for a chosen CM line as in [integral division](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md). Write $D_O=O/n$. For distinct good inert rational auxiliary primes $q_i$ with $n\mid q_i+1$ take their circle quotients $G_i$ of order $n$ and generators $\sigma_i$. Write $X_i=\sigma_i-1$.

For each subset $S$ take the true CM ray element $Z_S$ with Euler omissions at $S$ and with the same old marking, smoothing and reciprocity convention throughout. Use the norm-compatible convention of the [full ray cofactor theorem](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md), so projecting off $i$ multiplies the lower element by $1+1/q_i$. Indeed the other angular factors have trivial Frobenius at $(q_i)$ and the CM eigenvalue is $-q_i$. A common change of the marking by a unit independent of the auxiliaries is harmless. Denote by $H_S\in D_O$ the coefficient of $\prod_{i\in S} X_i$ in $Z_S$ modulo $(n,X_i^2:i\in S)$. This is the original mixed logarithm sum. In particular $H_\varnothing=0$. We keep the CM element itself, as distinguished from a toric square-root comparison.

## Local normalization and assertions

At each auxiliary use paired rational finite and singular coordinates $f_i,s_i$ of the [transverse graph](../notes/2026-12-12-the-joint-distribution-on-every-inert-brandt-subproduct-with-independent-borders-at-both-types.md). The pairing is $fs'+sf'$ in the rational coordinates. Use for $f_i$ any coordinate of $E(\mathbf F_{q_i})/n$ via Kummer. Choose tame inertia $\tau_i$ projecting to $\sigma_i$ and arithmetic Frobenius $F_i$ at the quadratic place projecting trivially to the circle. Restrict a rational local class to $K_{(q_i)}$, project to the chosen CM line and evaluate respectively on $F_i,\tau_i$. In one common basis of this line write these evaluations as
$$
                   \widehat f_i=\xi_i f_i,\qquad
                   \widehat s_i=\psi_i s_i,\qquad
                   \rho_i=\xi_i/\psi_i.                              \tag{1}
$$
Both scalars are units. Indeed the two rational lines project isomorphically after extension of scalars onto the two local CM lines by the rational and anti-invariant decomposition, with $[\sqrt{-3}]$ exchanging the rational signs. The transpose pair of Frobenius eigenvalues is $1,-1$ at this depth, and restriction to the quadratic place on the unramified line introduces only a unit two. The rational transverse line is precisely the one with zero value at the indicated Frobenius. These statements also follow from the local comparison in the transverse graph. Thus (1) is entirely local and its ratio is independent of the CM basis. Put
$$
                          M_S=H_S\prod_{i\in S}\rho_i^{-1}.
$$

Let $U$ be a set of $d=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$ of the auxiliaries whose residual finite evaluations are a basis on the usual residual Selmer group. Any list can be enlarged to contain such a $U$, even disjoint from the given list. Write $I$ for the enlarged list. In the rational Selmer module relaxed at $I$ use as coordinates $f_U,s_{I\setminus U}$ in the original index order. Write $B$ for the alternating graph giving the other coordinates $s_U,f_{I\setminus U}$ in that same order. Then $M_U$ is a unit and **simultaneously for all subsets**
$$
                         M_S=M_U\det B_{S\triangle U}.               \tag{2}
$$
Here the subscript takes the principal submatrix, including determinant one on the empty set. In particular the assertion is an equality of actual residues and there are no unspecified units on individual subsets.

For a fixed pair of independent rational points $P,Q$ of index prime to $r$, there is a single $\Lambda_r\in O$, independent of depth and of the pair of auxiliaries, such that
$$
               H_{\{i,j\}}=\Lambda_r\,\rho_i\rho_j
                  \big(f_i(P)f_j(Q)-f_i(Q)f_j(P)\big)^2\bmod r^a,
 \qquad
     v_r(\Lambda_r)=\log_r|\Sha(E/\mathbf Q)[r^\infty]|.              \tag{3}
$$
The valuation is infinite for an infinite primary. We use the same choice of old CM marking at all depths.

## The top restriction maps are a basis

The transverse graph theorem gives the required $U$ and the following facts. The structure transverse on $U$ and usual elsewhere is zero. The full relaxed module at depth $n$ is free in the indicated coordinates, by Poitou–Tate, and the other coordinates in those bases give $B$ by reciprocity. The same applies at the residue field. In particular the strict residual group at $I$ is zero. All assertions pass to the single CM line over $K$ by induction and scalar extension.

Over the **full** group ring $R=O[\prod_{i\in I}G_i]$ take the compact complex with usual study conditions and unrestricted at $I$. It is perfect in degrees one and two and has Euler characteristic zero by the full ray comparison. At the residue field its degree-one dimension is $|I|$, so a minimal model is $R^{I}\to R^{I}$. Restriction to the full local complexes maps its degree-two term isomorphically to the direct sum of their degree-two terms, in the minimal local models below. To check this modulo the maximal ideal take the fiber of the full restriction. Its degree-three group is dual to the degree-zero group of the dual relaxed structure, zero by absence of global invariants. Thus degree two surjects onto the local degree-two groups, of total dimension $|I|$, and the dimensions give the claim. Equivalently the kernel is dual to the strict degree-one group, also zero. Nakayama now applies to the maps of free terms. Represent the restrictions by chain maps from the free model and use this isomorphism as the basis change on the target.

## An exact row in the full group ring

In the inverse regular coefficient let $\tau_i$ act by $1+x_i=\sigma_i^{-1}$ and $F_i$ by $t_i=-q_i$. We use the relation $F_i\tau_i=\tau_i^{q_i^2}F_i$. Put
$$
              L_i=\sum_{h=0}^{q_i^2-1}(1+x_i)^h
                        =1+\frac{q_i^2-1}{n}\nu_i,\qquad
                   \nu_i=\sum_{g\in G_i}g .
$$
The local complex has differential from its two degree-one coordinates, in order inertia and Frobenius, given by
$$
                         (t_i-L_i,\ -x_i).
$$
Indeed a cocycle with values $s,f$ satisfies $f+t_i s=L_i s+(1+x_i)f$ by the tame relation. This is the inertia two-term resolution and the Frobenius cone, in the relation convention just displayed, with degree-zero map $(x_i,t_i-1)^{\rm t}$. Multiplication by $L_i$ implements the power map on the inertia resolution; $L_i$ is a unit since it augments to $q_i^2$. Thus using the opposite normalized version of the cone only changes a free basis. All residual differentials vanish.

Let $S_i^*,F_i^*$ denote the two degree-one restriction rows in this model. By the basis choice and the chain identity, the square differential has **exact** row
$$
                      (t_i-L_i)S_i^*-x_i F_i^*.                     \tag{4}
$$
The full ray theorem gives $Z_I$ equal to the determinant of these rows times one unit $u\in R^\times$. Under the augmentation modulo $n$, degree-one restrictions are exactly (1). To see that no boundaries intervene, at this specialization the local differentials are zero, and hence the whole global differential is zero by (4). Its degree-one term therefore gives the relaxed group itself.

## Removal before reduction

For $i\notin S$ set $X_i=0$ in this identity **over $O$**. The row becomes
$$
                   -q_i(q_i+1)S_i^*=-q_i^2(1+1/q_i) S_i^*.
$$
By the norm relation the left side contains the factor $1+1/q_i$. Divide all these factors out, which is legitimate in the $O$-free group ring of the remaining variables. This step is why the norm quotients alone would not give the scalar formula.

Now reduce modulo $n$ and set $X_i^2=0$ for $i\in S$. In these coordinates $\nu_i=0$ because both $n$ and $\binom n2$ vanish modulo $n$. Thus $t_i-L_i=0$ and $-x_i=X_i$. Rows at the other places have scalar $-q_i^2=-1$. Extracting the full mixed coefficient forces all remaining matrix entries and $u$ to be taken at the augmentation. It gives
$$
            H_S=u(0)(-1)^{|I|-|S|}
             \det\big(\widehat f_i\ (i\in S),\
                       \widehat s_i\ (i\notin S)\big),               \tag{5}
$$
with the rows in original order in the very same source basis. On changing to the rational graph coordinates the single basis determinant is common. Removing the factors in (1) and comparing to $S=U$ gives $M_S=(-1)^{|S|-|U|}M_U\det B_{S\triangle U}$. The determinant is the indicated principal minor since the unswitched rows are identity rows. The reference determinant is a unit. A nonzero determinant requires even size by alternation, giving (2) in every case.

## One scalar over all depths

Choose $U$ away from the pairs being tested. In the $U$-block $A=B_{UU}$ the original usual Selmer module at depth $n$ is $\ker A$. In that block choose a change of basis starting with the two point columns. They form a free direct summand, as the injection from their free rank-two module into a free module over the finite chain ring splits. Transform by congruence using this **one** basis change simultaneously for all pairs. The first two rows and columns of $A$ are now zero. On the two extra indices $i,j$ the rows against these columns are precisely the finite values on $P,Q$, since the two classes have zero singular coordinates. Expanding the principal determinant along the two zero-block rows and then the two corresponding columns gives the square in (3) times the complementary old determinant, with the same square basis factor for all pairs. The complementary block has kernel isomorphic to $\Sha(E/\mathbf Q)[n]$ by Kummer. Its determinant has valuation truncated at $a$ equal to the truncated length of the entire usual primary, by Smith form.

The common scalar modulo $n$ is uniquely determined by a pair with unit point determinant, available at any depth by joint row prescription. Taking finite unions proves independence of the chosen list. A change $f_i\mapsto c_i f_i$ has $s_i\mapsto c_i^{-1}s_i$ and $\rho_i\mapsto c_i^{-2}\rho_i$, so (3) is unchanged. For increasing depths take a unit pair at the higher one and reduce all choices compatibly. Under the projection of circle groups keeping the same conductor the coefficient of each first logarithm reduces compatibly, as do the two evaluations in (1) and the paired coordinates. The scalars thus form the asserted inverse limit. The identity does not supply a lower bound on the number of $r$ with $\Lambda_r\ne0$.
