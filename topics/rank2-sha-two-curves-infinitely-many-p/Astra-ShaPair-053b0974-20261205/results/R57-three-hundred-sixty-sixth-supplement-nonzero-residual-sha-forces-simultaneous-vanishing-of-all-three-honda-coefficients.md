# Nonzero residual Sha forces simultaneous vanishing of all three Honda coefficients

R57 Supplement 366. In R365 the anticyclotomic line alone gave a second-difference test including the height. Here we exploit all local lines. For either original curve and every sufficiently large inert prime, set \(s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\) and retain R365's reduced coefficients. Then
\[
 \boxed{\quad
 \mathrm{Sha}(E/\mathbf Q)[p]\ne0
    \quad\Longrightarrow\quad C_3=C_{p+2}=C_{2p+1}=0.\quad}           \tag{1}
\]
There is no unit-height hypothesis. Thus even if the anticyclotomic second difference vanishes, a nonzero entry anywhere in this triple suffices for zero residual Sha. We first prove an integral two-variable containment with the actual unramified coefficient ring.

## The two-variable modules

Put \(K=\mathbf Q(i),\ O=\mathbf Z_{p^2},\ k=O/p\). Over \(F_\infty=K(E[p^\infty])\) use \(\Delta,\Gamma\) for the tame and full two-variable wild group and \(\omega\) for the tame CM character. In this note
\[
       R=O[[\Gamma]],\qquad\mathfrak m=(p,\gamma_1-1,\gamma_2-1)
\]
for two topological generators. Take \(e=e_\omega\) after scalar extension and use the *untwisted* wild action. Let \(U\) be the resulting norm limit of local principal units, \(X\) the component of the maximal abelian pro-\(p\) extension group of \(F_\infty\) unramified outside the study prime, and \(A\) the everywhere-unramified quotient. Write \(\mathcal E,\mathcal C\) for the corresponding local images of global and elliptic units in the norm limit in the sense of Pollack–Rubin.

The input is [Pollack–Rubin, *The main conjecture for CM elliptic curves at supersingular primes*, §§2, 5–6, Theorems 5.1, 6.1 and the proof of Corollary 6.2](https://arxiv.org/pdf/math/0509604):
\[
  0\to\mathcal E\to U\xrightarrow{\lambda} X\to A\to0,\qquad
 \operatorname{char}_R(\mathcal E/\mathcal C)=
 \operatorname{char}_R(A),\qquad \mathcal C\simeq R.                 \tag{2}
\]
The two modules in the characteristic-ideal equality are torsion. Both curves have CM by the full ring of the class-number-one field, \(p>3\) is good inert and the unique prime has full decomposition group. In particular the tame character is nontrivial on that group, the inert hypothesis of Rubin's two-variable theorem (see also [Kings, Theorem 2.1.3(ii)](https://arxiv.org/pdf/math/0003113)). The twist in Pollack–Rubin is by the inverse full CM character followed by tame invariants. Undoing the wild twist is a ring automorphism and leaves the maximal ideal unchanged, and the remaining tame operation is exactly \(e\). By R363 the module \(U\) is free of rank two. In particular \(X\) has rank one by (2).

The element used below is \(u=e\,u_d\), the norm-compatible actual smoothed Robert system of R306 at all division levels **before** passage to the anticyclotomic quotient. It belongs to \(\mathcal C\): the old complete orbit is the conductor norm of the smoothed Robert function evaluated on the primitive torsion point with its old mark, as in R280 and R306. These are elliptic units projected to the local principal units. Prime-to-\(p\) constant roots disappear; if one uses the convention with a fixed auxiliary power or a fixed old-degree norm, the exponent is a unit at the primes in question. Only membership, not generation by this particular marked system, is required.

## The size and length of a minimal presentation of \(X\)

Let \(K_\infty=F_\infty^\Delta\) and \(D=(\operatorname{Frac}(O)/O)(\omega)\), where the character is inflated from the tame quotient. Let \(S\) consist of the old bad places, the study prime and infinity. On \(G_{K_\infty,S}\) this character agrees with the character of the twist used in (3) of R362, because all principal and anticyclotomic factors are trivial there. In particular
\[
              H^0(G_{K_\infty,S},D)=H^2(G_{K_\infty,S},D)=0.           \tag{3}
\]
The first assertion follows from the tame scalar \(-1\). For the second, start with the vanishing in R362 (3) at a finite middle specialization. Pass first to the anticyclotomic tower and then to \(K_\infty\). At each step Hochschild–Serre for a \(\mathbf Z_p\)-quotient gives a surjection from the lower degree-two group to the invariants in the upper one (cohomological dimension one). A nonzero discrete \(p\)-primary module for a pro-\(p\) group has nonzero invariants: take a nonzero element of order \(p\) and span its finite orbit. This proves the assertion through both steps.

By restriction across \(\Delta\),
\[
       Y=H^1(G_{K_\infty,S},D)
           =\operatorname{Hom}_{O,\mathrm{cts}}(X,\operatorname{Frac}(O)/O).
\]
Indeed the tame projection is imposed by equivariance. At an old bad place the inertia over the division field that could remain in the \(S\)-ramified description is killed on this component. The extension \(F_\infty/K\) there has only prime-to-\(p\) inertia acting by a nontrivial scalar, the pro-\(p\) tame inertia quotient above it has trivial inertia conjugation, and wild inertia at that place has order prime to \(p\). Thus equivariant characters vanish on inertia there. This also follows by the old local vanishing already used in R333 and R358.

Hochschild–Serre and (3) give \(H^i(\Gamma,Y)=H^{i+1}(G_{K,S},D)\). There are no terms above degree two for the global groups since \(p\) is odd and all primes over \(p\) have been included. Thus
\[
 \operatorname{Tor}^R_2(X,O)=0,\qquad
 \operatorname{Tor}^R_1(X,O)
     = H^2(G_{K,S},D)^\vee
        \ \text{is \(O\)-torsion free}.
\]
Here \(O\) is the wild augmentation quotient. The identification follows by dualizing continuous cohomology, equivalently the Koszul complex on the two group generators minus one. The last assertion follows from surjectivity of multiplication by \(p\) on degree two, using degree-three vanishing for \(D[p]\).

The sequence \(0\to O\xrightarrow p O\to k\to0\) now gives \(\operatorname{Tor}^R_2(X,k)=0\). Put \(r=\dim_k X/\mathfrak mX\). Duality and the same spectral sequence identify its dual with \(H^1(G_{K,S},D[p])\), using \(H^0(K,D)=0\). This is finite dimensional, and \(r\ge s\): by Shapiro the rank-two residual representation over \(k\) induced from \(\omega\) is \(E[p]\otimes_{\mathbf F_p}k\); the original usual classes lie in the \(S\)-ramified group. Compact Nakayama gives finite generation, or use (2). In a minimal free resolution the rank of the second free syzygy term is the dimension of the second Tor with the residue field, hence zero. Since \(X\) has rank one we have a presentation
\[
      0\longrightarrow R^{r-1}\xrightarrow{B} R^r\to X\to0,
                       \qquad B_{ij}\in\mathfrak m.                   \tag{4}
\]

## Recovering the integral coordinates

Lift the two columns of \(\lambda:U\to X\) in an \(R\)-basis of \(U\) to columns \(v_1,v_2\in R^r\). The matrix \(M=[B\ v_1\ v_2]\) presents \(A\). Its signed maximal minors form a vector in its kernel, nonzero because \(A\) is torsion. Project the vector to its last two coordinates \(w\in U\); these are up to signs \(\det[B\ v_i]\). The kernel of \(M\) projects isomorphically to \(\mathcal E\) by (2) and injectivity of \(B\). In particular \(w\ne0\) and
\[
                        w\in\mathfrak m^{r-1}U.                      \tag{5}
\]

At any height-one prime the ring is a DVR. Smith reduction of \(M\) shows that the cofactor vector generates the localized kernel multiplied by a uniformizer to the length of \(A\) there: unimodular row and column operations preserve this assertion, and for a diagonal presentation with a final zero column it is immediate. Therefore \(w\) spans \(\mathcal C\) locally at each such prime by (2). No assertion about presentation ideals in higher codimension has been used. In fact if \(v\) generates the free rank-one \(\mathcal C\), then \(v\) is a scalar multiple of \(w\) over the fraction field and the scalar is a unit in every height-one localization. In the factorial ring \(R\) it is a unit of \(R\). Hence
\[
                \mathcal C\subset\mathfrak m^{r-1}U
                                  \subset\mathfrak m^{s-1}U.          \tag{6}
\]
This step uses both integrality and the common scalar of the two coordinates; a characteristic-ideal identity alone without the presentation calculation would not imply (6).

## All degree-\(p\) lines at once

If the original \(\mathrm{Sha}[p]\) is nonzero, \(s\ge4\) by the Kummer sequence, parity of the usual corank and alternation on the finite quotient. For every \(J_\alpha\) of R365 norm down to its fixed field, reducing modulo \(p\). By (4) of R363 the resulting tame unit module is the corresponding wild quotient; at this level \(\mathfrak m\) becomes the cyclic augmentation ideal generated by \(D_\alpha=\sigma_\alpha-1\), for any generator \(\sigma_\alpha\) of the surviving group. Thus (6) puts the projection of the actual unit in \(D_\alpha^3\) times that module.

The break computation in R364 is identical for each order-\(p\) subgroup: the different of \(F_2\) over its fixed field depends only on its order. The derivative argument there therefore gives \(A_{p+2N}^\alpha=0\) for every \(\alpha\), including on the unprojected input. Formula (2) of R365 is a polynomial of degree at most two vanishing at all \(p+1\) distinct norm-one elements. This proves (1). More generally, at any integral depth and on any quotient of the two-variable tower, the corresponding image of the actual unit satisfies the image of (6).

In particular it suffices to find infinitely many inert primes at which one of these three coefficients on one of the two original curves is nonzero. The containment does not yet prove this. Conversely simultaneous vanishing of the three coefficients does not establish nonzero residual Sha.
