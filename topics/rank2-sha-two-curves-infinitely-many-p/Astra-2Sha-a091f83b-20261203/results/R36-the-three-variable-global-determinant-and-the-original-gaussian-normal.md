# The three-variable global determinant and the original Gaussian normal

Put $a=137$, $b=219$, $D=ab=30003$, $K=\mathbf Q(i)$, $M=\mathbf Q(\sqrt D)$, $J=\mathbf Q(\sqrt{-D})$, $F=KM=KJ$, and $\eta=\chi_D$. Take an inert study prime of $K$ satisfying the hypotheses of [R20](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md) and [R23](R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md), with $\eta(p)=-1$. Then $p$ is inert in $M$, splits as $\mathfrak q\bar{\mathfrak q}$ in $J$, and $v=p\mathcal O_K$ splits as $ww'$ in $F$. Choose $w$ over $\mathfrak q$, compatibly with the original local identification $F_w=K_v=\Phi=\mathbf Q_{p^2}$. Take coefficients $L=\Phi$, or a finite extension if extending the coefficient involution throughout. Write $C,Z$ for the original positive cyclotomic and anticyclotomic Gaussian variables, and $H$ for the positive anticyclotomic variable of $J$. All formal rings below are completed at the trivial principal characters in characteristic zero.

**Theorem.** There is a global strict-at-$w$ determinant $\mathscr D(C,Z,H)\in L[[C,Z,H]]$, specified up to an invertible formal series, for a three-variable representation of $G_F$. After induction to $K$, its $H=0$ central summands are the two original Gaussian elliptic characters and its first $H$-deformation exchanges them. On this plane
$$
 \mathscr D(C,Z,0)=u(C,Z)\det(X_a(C,Z),X_b(C,Z)),\qquad u\in L[[C,Z]]^\times, \tag{1}
$$
for the two actual localized Robert columns in the same orientation and the same local two-space. For the actual mixed local Tate pairing $\mathcal P=[X_a,Y_b]$ and its R23 Gaussian normal there is a unit $u_0(Z)\in L[[Z]]^\times$ such that
$$
 \mathscr D(0,Z,0)=0,\qquad Q_p(Z)=(\mathcal P/C)(0,Z)
       =u_0(Z)\,\partial_C\mathscr D(0,Z,0). \tag{2}
$$
The total orders of $\mathcal P$ and $\mathscr D(C,Z,0)$ also coincide, allowing infinity. Consequently a nonzero image of $\partial_C\mathscr D(0,Z,0)$ modulo $Z^6$, or a nonzero image of $\mathscr D(C,Z,0)$ modulo $(C,Z)^7$, implies that at least one of the two original usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite. The theorem gives neither horizontal nonvanishing. 

There is an independent global tangent whose local restriction at $w$ is nonzero and unramified. With the normalization below it is $\partial_{\mathrm{ur},w}=\partial_H-r\partial_C$ along $C=H=0$, for a nonzero $r\in L$. Thus (2) compares the difference of two derivatives of the same global determinant with the original normal. This statement concerns their difference, and asserts no nonvanishing of either derivative. The complementary plane $Z=0$ is the strict/full determinant of the base change of the original elliptic representation to $J$.

## 1. The family and its first mixed tangent

Let $\psi_d,\bar\psi_d$ be the two $L$-valued characters of $V_p(E_d)|_{G_K}$, with $\psi_d\bar\psi_d=\chi_{\mathrm{cyc}}$ and the conventions of R20. Use the *same* orientation $\bar\psi_d=\chi_{\mathrm{cyc}}\psi_d^{-1}$ for the two columns $X_a,X_b$. Then $\bar\psi_b=\eta\bar\psi_a$ on $G_K$. Their restrictions to $G_F$ are a single character $\vartheta$. Let $\rho_{C,Z}$ be the positive Gaussian principal family normalized as in the R20 global cofactor complex. Let $\rho_H^J$ be the universal positive character for the anticyclotomic $\mathbf Z_p$-extension of $J$, pulled back to $F$, and let $\ell_J$ denote its derivative. With $R=L[[C,Z,H]]$, take the rank-one $R$-coefficient
$$
             \mathcal T=\vartheta\,\rho_{C,Z}|_{G_F}\,\rho_H^J .
$$
This is unramified outside the primes in $S$ over $2,3,73,137,p,\infty$. The three parameters give independent tangent characters on $G_F$. The Gaussian pair is independent by restriction of its actual rank-two tower. The nontrivial $\tau\in\operatorname{Gal}(F/K)$ fixes that pair and acts by $-1$ on the nonzero third character. Restriction from $J$ to its quadratic extension $F$ is injective on additive $L$-characters.

On $H=0$, projection formula and the two idempotents identify $\operatorname{Ind}_{F}^{K}\mathcal T$ with the direct sum of the Gaussian deformations of $\bar\psi_a$ and $\bar\psi_b$. On $G_F$, in the coset basis, the extra factor is $\operatorname{diag}(\rho^J_H,(\rho^J_H)^{-1})$; in the sum/difference basis its first-order action is
$$
      1+H\,\ell_J(g)\begin{pmatrix}0&1\\1&0\end{pmatrix}
                  \pmod {H^2}\quad(g\in G_F).                  \tag{3}
$$
Both off-diagonal cohomology classes at the center are nonzero. Each has coefficient $\eta$ on $G_K$ and restricts, up to the chosen constant row scalings, to $\ell_J$ on $G_F$. A central coboundary has zero restriction there. This calculation requires no order-two lift in an absolute Galois group. The third parameter therefore deforms across the two original rows; the input to the construction is a specified global Galois character.

## 2. A strict/full complex and its restriction

Use continuous cochains and the derived localization to the single field $F_w$:
$$
  \mathscr C_w=\operatorname{Cone}
  \bigl(R\Gamma(G_{F,S},\mathcal T)\longrightarrow
                     R\Gamma(F_w,\mathcal T)\bigr)[-1].
$$
The condition at $w$ is strict and the condition at $w'$ is relaxed. Elsewhere this display means unrestricted global $S$-cochains. All the relevant local, global and specialization complexes can be taken perfect, as in the continuous Iwasawa complexes used in R20 and in the proof of R33 §2. More explicitly, start with a stable lattice, take compact Iwasawa cochains over the product of the principal towers (their open image suffices), pass to characteristic zero and complete at the specified character. The local and global perfect-complex and derived-specialization statements for these cochains are those of Nekovář, *Selmer complexes*, §§8.5–8.10. Equivalently the minimal-complex ranks below follow by reduction to the center and lifting a minimal free model. Shapiro and derived specialization commute with the displayed restriction. 

The central global cohomology has degrees one and two, and the difference of their dimensions is two: apply Shapiro to the two R20 global complexes, each of Euler characteristic $-1$. Over $R$ the global complex thus has a free model $R^{n+2}\xrightarrow{D}R^n$ in degrees one and two. Central local $H^0$ and $H^2$ vanish, since the character and its Tate dual are nontrivial. The local Euler characteristic gives local $H^1$ of dimension two. A minimal model for the local complex is therefore $R^2$ in degree one. Represent localization by a matrix $J_w:R^{n+2}\to R^2$. Then the cone has a square matrix, and we take
$$
                   \mathscr D=\det \begin{pmatrix}D\\J_w\end{pmatrix}.
                                                               \tag{4}
$$
Its ideal is $\operatorname{Fitt}_R^0 H^2(\mathscr C_w)$, including when the determinant is zero. Changes of bases multiply it by a unit, homotopies add combinations of rows of $D$ to $J_w$, and adding contractible summands changes it by a unit. The definition needs no global torsion or main conjecture.

On $H=0$, the two global coefficient rows are the R20 global complexes $D_d:A^{t_d+1}\to A^{t_d}$, $A=L[[C,Z]]$. The local restriction at a *single* $w$ is the sum of the two original localized maps. Indeed, in the induced representation this is evaluation at the identity coset, which on both sum and difference summands is the identity, up to the fixed nonzero normalization of the idempotents. Since $F_w=K_v$, both images lie in the same free local two-space. Evaluation at the other coset would give a difference. We can thus compute the restriction of (4) with top rows $\operatorname{diag}(D_a,D_b)$ and last two rows $(J_a\,\,J_b)$. Expanding along the top rows leaves precisely one excluded column from each block. The minors sum, with the cofactor signs, to $\pm\det(J_a\operatorname{cof}(D_a),J_b\operatorname{cof}(D_b))$. R20 and its cited complete cofactor theorem identify each full global cofactor with its original primitive Robert unit times one Iwasawa unit; the R20 smoothing factors in these branches are units. The same-orientation columns are those used explicitly in [R27](R27-exact-finite-local-quotient-and-the-original-pairing-at-seven-and-eleven.md). This proves (1). No three-variable lift of either separated cofactor has been assumed.

## 3. Comparison with the actual Tate functional

Let $B_b:x\mapsto[x,Y_b]$. By the perfect original local pairing and the coefficient-semilinear identification in R27, in a basis its row is an invertible matrix applied to the entries of $X_b^\star$ (with transpose as appropriate). Here $\star$ combines the involution $\gamma\mapsto\gamma^{-1}$ with the coefficient involution; it preserves both axes and the augmentation filtration. R27 proves the exact self-pairing identity $[X_b,Y_b]=0$ by global reciprocity on the original tower. R23 gives $X_b(0,Z)\ne0$: its nonzero signed line coefficient is the actual Rubin element, nonzero as a series by its interpolation and finite-character nonvanishing used there. Thus over $\operatorname{Frac} A$ there is a unique nonzero $g$ with
$$
                      B_b=g\,\det(-,X_b).                       \tag{5}
$$
Both rows are nonzero modulo $C$, the first by invertibility and $\star$. Comparing the minimum $C$-valuations of their entries shows $g\in A_{(C)}^\times$. Reducing (5) in its residue field $L((Z))$, the minima of the $Z$-valuations of the two rows agree: multiplication by an invertible matrix over $L[[Z]]$, coefficient conjugation and $Z\mapsto-Z/(1+Z)$ all preserve that minimum. Hence the residue $\bar g$ is in $L[[Z]]^\times$. R23 proves $\mathcal P(0,Z)=0$. Evaluation of (5) on $X_a$, followed by the comparison at $(C)$, now gives $\mathscr D(C,Z,0)\in(C)$, and, after division by $C$ and reduction, gives (2). The same argument with the $(C,Z)$ initial-degree valuation gives equality of total orders: its extension to the fraction field exists because the associated graded ring is a domain, and the minima of the orders of the entries in (5) agree. The latter argument does not assert $g\in A^\times$. Multiplication by $u_0(Z)$ preserves the order of the normal and the vanishing of its jet, not the individual coefficients in an arbitrary trivialization. R20 and R23 give the stated implications for the original usual groups.

## 4. Second plane and an unramified local direction

On $Z=0$, both $\rho_C$ and $\rho_H^J$ extend to characters of $G_J$. As $K,J$ are disjoint quadratic fields, Mackey's formula applied to $V_p(E_a)\otimes L=\operatorname{Ind}_{K}^{\mathbf Q}\bar\psi_a$ gives
$$
  \operatorname{Ind}_{F}^{J}\vartheta
       \simeq (V_p(E_a)\otimes_{\mathbf Q_p}L)|_{G_J}.
$$
Thus Shapiro identifies $\mathscr D(C,0,H)$ with the determinant for this elliptic representation over $J$ twisted by its cyclotomic and anticyclotomic principal characters. Local Shapiro at $\mathfrak q$ uses its **unique** prime $w$ in $F$; the local $J_{\mathfrak q}$ coefficient is now the full induced dimension-two representation. The condition is strict at $\mathfrak q$ and relaxed at $\bar{\mathfrak q}$. The field $F/M$ admits a $p$-ordinary CM type selecting $w$ and not $w'$, for example the type induced from the selected embedding of $J$. The original elliptic CM type comes from $K$; its two labeled weights at $w$ are $0,1$ (up to the usual Hodge–Tate sign). It is supersingular here. The strict/full conditions in (4) come from the chosen pair of places; they are different from the Bloch–Kato condition on the original elliptic representation. The return to usual Selmer groups is by (1), (2) and R20–23. No identification of (4) with an ordinary main conjecture or a Katz analytic generator is used.

For the tangent, normalize the idele character $\ell_J$ so its restriction at $\mathfrak q$ to principal units is $k\log_p$ for some $k\ne0$. Indeed anticyclotomic symmetry forces opposite restrictions at the two split places; if both restrictions vanished, the character would be unramified everywhere and would factor through the finite class group. Choose $h>0$ with $\mathfrak q^h=(\pi)$ and put $u=\pi/p^h$ in $J_{\mathfrak q}=\mathbf Q_p$. Since $\pi\bar\pi=p^h$, the image of $\bar\pi$ there is $u^{-1}$. Applying the idele character to the principal idele $\pi$ gives
$$
          \ell_{J,\mathfrak q}(p)=-2k\log_p(u)/h.
$$
Indeed the unit contribution at $\mathfrak q$ and the conjugated contribution at $\bar{\mathfrak q}$ are each $k\log_p u$. This logarithm is nonzero: if it vanished, the $p$-adic unit $u$ would be a root of unity; equality under the fixed embedding would give a global root of unity for $\pi/p^h$, whose divisor at $\bar{\mathfrak q}$ is nonzero. Pullback to $\Phi$ is composition with $N_{\Phi/\mathbf Q_p}$ and hence evaluates at the local uniformizer $p$ to $-4k\log_p(u)/h$. On $\mathcal O_\Phi^\times$ it equals $k\log_p N_{\Phi/\mathbf Q_p}$. The original $\ell_c$ equals $k_c\log_p N_{\Phi/\mathbf Q_p}$ on these units for $k_c\ne0$ and vanishes on $p$. With $r=k/k_c$ this yields the nonzero unramified restriction of $\ell_J-r\ell_c$ at $w$. At $w'$ the $J$-contribution changes sign. In the Gaussian coordinates this is the derivative along $1+C=(1+H)^{-r}$; along $C=H=0$ we have
$$
 r\,u_0(Z)^{-1}Q_p(Z)
       =\partial_H\mathscr D(0,Z,0)-\partial_{\mathrm{ur},w}\mathscr D(0,Z,0).
$$
Both derivatives transform by the same unit along this axis because the determinant itself vanishes there. Establishing their inequivalence modulo $Z^6$ at infinitely many study primes would meet the stated sufficient criterion; the nonzero Galois deformation (3) alone does not imply this inequality.
