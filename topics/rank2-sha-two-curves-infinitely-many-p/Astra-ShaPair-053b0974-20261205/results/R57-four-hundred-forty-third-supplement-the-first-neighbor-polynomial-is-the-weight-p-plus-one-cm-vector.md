# R57.443. The first-neighbor polynomial is the reduction of the weight p+1 CM vector

Let $p\equiv1\bmod4$ be sufficiently large. Use the Hamilton algebra and the compact level of R439, with the full maximal compact away from 2 and the dyadic subgroup
$\mathcal O_{F,2}^{\times}(1+4\mathcal H_2)$, and trivial central character. Let $\phi=f-1/4$ as in R441. For any finite adelic frame $g$, and each $y\in\mathbf P^1(\mathbf F_p)$, take the neighboring frame $g h_y$, where $h_y$ at $p$ gives the index-$p$ lattice above the line $y$, and is identity elsewhere. Define $P_g$ by
$$
           P_g(y)=\phi(g h_y)-\frac{a_p(E_1)}{p+1}\phi(g)\pmod p .
                                                                    \tag{1}
$$
There is a unique homogeneous binary polynomial of degree $p-1$ giving these values. We identify the family $P_g$, up to a **single common nonzero scalar**, with the primitive mod-$p$ reduction of the quaternionic vector for the CM form
$$
                         \theta_K(\psi^p)
$$
of weight $p+1$ and level 32. We specify the normalization, including the determinant factor. In particular the marked conductor-$p^2$ quadratic test of R441 is the sum of actual coefficients of this higher form at level-$p$ parents.

## 1. The scalar representation at Iwahori level

Over $\mathbf F_p$, values on the lines are independent of scaling their representatives. The evaluation of a homogeneous polynomial of degree $p-1$ is injective by restriction to the $p$ finite points. The sum over the projective line is zero, since the only contributing finite power is $p-1$ and its contribution cancels the value at infinity. Thus evaluation identifies the polynomials with the sum-zero subspace. The right side of (1) has sum zero by the $p$-th Hecke eigenvalue and is nonzero as a family. Otherwise at a fixed frame every neighbor would have the same mark modulo $p$, hence the same rational mark since the two possible values differ by one. At an identity frame the exact neighbor sum would then have size at least $(p+1)/4$, impossible by the Hasse bound for large $p$.

Consider scalar functions at the level with the $p$-component replaced by the Iwahori fixing the first line. They are functions on a finite double quotient. Their sum-zero subspace along the projection to the original vertices is a direct summand over $\mathbf Z_p$, since the local averaging denominator is $p+1$. The sum is taken with all $p+1$ local cosets, including any multiplicities from stabilizers. The function obtained from (1) by fixing the first line is in this subspace and is an eigenvector for $T_\ell,\ \ell\nmid 2p$, with eigenvalues $a_\ell(E_1)$ modulo $p$, because the neighbor maps commute with these operators.

We show that its simultaneous residual eigenspace in the sum-zero part has dimension one. The vertex space over characteristic zero has dimension two by R439. It consists of the constant and the $E_1$ line. In the Iwahori space the unramified-at-$p$ cuspidal contribution of this line has dimension two by the spherical and Iwahori dimensions for an unramified generic representation. Thus its sum-zero part has dimension one. The constant has none. Any other constituent is cuspidal and Steinberg at $p$ up to an unramified quadratic twist: the Iwahori-fixed possibilities are the unramified principal series and special representations, besides characters which here already have maximal compact invariants. By Jacquet–Langlands these new constituents are weight-two forms with trivial central character and conductor exponent one at $p$.

There is no congruence of such a new system away from $2p$ to that of $E_1$. Indeed the residual representation of $E_1$ is absolutely irreducible at these split primes: on $G_K$ the two ordinary CM characters are distinguished by tame inertia and are exchanged by conjugation. By Chebotarev and Brauer–Nesbitt a congruence would identify the semisimplified residual Galois representations, hence the representations themselves by irreducibility. But the newform has $U_p=\pm1$ by the special local type, and its ordinary unramified quotient has that Frobenius value by the ordinary local theorem (A. Wiles, *On ordinary $\lambda$-adic representations associated to modular forms*, Invent. Math. 94 (1988), Theorem 2, also A. Wiles, *Modular elliptic curves and Fermat’s Last Theorem*, Ann. of Math. 141 (1995), p. 480). The two local residual inertia characters are distinct, cyclotomic and trivial, so the unramified constituent is intrinsic even after local semisimplification. For $E_1$ its Frobenius value is $a_p(E_1)\bmod p$, different from both signs by Hasse and evenness for large $p$.

To pass to the integral assertion, take the finite commutative $\mathbf Z_p$-algebra of the away operators acting on the sum-zero lattice. It is finite as a submodule of the endomorphism ring. Project to the local factor at the specified residual system (idempotent lifting over the complete DVR). The resulting direct summand is free with rank computed in characteristic zero. Commuting away operators are simultaneously semisimple there by the usual self-adjointness for trivial central character, and the preceding exclusion leaves just rank one. This proves the claimed residual dimension without assuming that reduction of an arbitrary characteristic-zero eigenbasis stays a basis.

## 2. The weight and its integral frame

Put $s=(p-1)/2,\ n=2s$. The form $f_s=\theta_K(\psi^{2s+1})$ is the indicated weight $p+1$ newform with trivial central character and level 32. At 2 the ratio of the unitary inducing characters for $\psi^p$ and $\psi$ is unramified on the Gaussian field: the finite unit factor takes values in $\mu_4$. It is a sign on a uniformizer since the two characters have the same restriction to the center and the extension is ramified of degree two. It thus comes from an unramified quadratic or trivial character via norm. The transfer changes by the corresponding reduced norm twist. This preserves invariance by the dyadic compact, and by $F_2^\times$ since its norms have even valuation. Hence the line of R428 exists at this weight even if $p\equiv5\bmod8$.

Let $\Phi$ denote a nonzero quaternionic eigenvector with the rational harmonic coefficients of R428 §2 in degree $s$. Over $\mathbf Q_p$ identify this coefficient representation with
$\operatorname{Sym}^{n}\otimes\det^{-s}$
of the split matrix algebra's unit group. This is the usual irreducible representation of $\operatorname{PGL}_2$ of highest weight $2s$, also seen by restricting harmonic polynomials to the isotropic conic. Use $D_n(g)$ for the untwisted symmetric power, realized on polynomials by
$$
                  (D_n(g)P)(v)=\det(g)^n P(g^{-1}v).
$$
This is isomorphic to the symmetric power of the column representation via the wedge pairing. For a finite adelic frame $g$, set
$$
 H_g=D_n(g_p^{-1})\,\mathcal N(g)^s\Phi(g),\qquad
 \mathcal N(g)=\prod_\ell \ell^{v_\ell(\operatorname{nrd}g_\ell)} .
$$
The norm factor cancels the determinant twist on the rational left action since reduced norms are positive. Thus $H_g$ is left invariant. Under right multiplication by an element of the compact level it transforms by $D_n(k_p^{-1})$, which preserves the ordinary integral lattice of binary polynomials. Central finite ideles multiply it by $(\mathcal N(z)^{1/2}/z_p)^n$, with $\mathcal N(z)^{1/2}=\prod\ell^{v_\ell(z_\ell)}$, a unit congruent to 1 after taking the indicated $n$-th power. Choose a common scalar to make the tuple integral and primitive, possible on the finite double quotient.

Now evaluate $H_g\bmod p$ at the first line. Right covariance gives ordinary change of variables, since $\det(k_p)^{-n}=1\bmod p$, so this is an Iwahori function. It lies in the sum-zero part by the evaluation rule in §1, and it is nonzero by primitivity and injectivity of that evaluation rule on all lines. At $\ell\nmid2p$ its Hecke eigenvalue is
$$
                 \ell^s(a_\ell(f_s)/\ell^s)=a_\ell(f_s)
                                      \equiv a_\ell(E_1)\pmod p.
$$
Here the factor $\ell^s$ comes from $\mathcal N$; the congruence follows from the $p$-th powers of Gaussian eigenvalues and splitting of $p$ (both traces are zero at inert $\ell$). Thus §1 identifies the entire family $H_g\bmod p=\alpha P_g$ for one $\alpha\in\mathbf F_p^\times$, by translating the first line through all lines. Omitting the norm adjustment would in general leave a quadratic twist of the away eigenvalues.

## 3. The actual summation

For each parent indexed by $(b,x)$ in R442, work in its frame, namely the frame obtained from the maximal class by the first neighbor with matrix $\rho(q_x)$ at $p$. More explicitly the maximal class after reduction by $\beta_b^{-1}$ has $p$-component $\beta_b^{-1}$; choose its right integral change of basis by $\beta_b$ there before taking the neighbor, as in the local coordinates of R442. Denote this parent frame by $g_{b,x}$. The child lines now have precisely the coordinates $y$ of R442. The remaining components are those of the maximal class. Let $C_{b,x}$ be any local integral invertible matrix whose reduction sends the column $(t,1)$ to the child line with $H(y)=t$ in R442 (2), and sends the infinite point to the predecessor. This is possible by the explicit fractional linear change of coordinates there.

In these conventions
$$
             -\alpha Q_p=\sum_{b,x}\delta(\mathfrak a_b)
                     [X^{p-3}Y^2]\ H_{g_{b,x}C_{b,x}}(X,Y)\pmod p.
$$
Indeed the affine values differ from the child indicator only by the common factor and a constant at that parent. The coefficient extracts minus the second moment by the last identity in R442 §3. The frame contains the actual local logarithm origin and cannot be replaced by an arbitrary translation without changing this coefficient. By R441 nonzero reduction of the sum certifies both original residual groups are zero. We have not proved such nonvanishing for unbounded primes.
