# R66 supplement. The tautological Frobenius ratio on the projective period bundle and its coherent pushforward

Take the common curve $X$, coordinate $s$, normalized elliptic Frobenius matrix and multiplier of R66. Write $q=p^2$ and
$$
 M_p=\begin{pmatrix} B_{\rm Fr}&h\\ C_{\rm Fr}&h'\end{pmatrix},\qquad
             m_p=s^{q-2p}B_{\rm Fr}h^{p-2}.
$$
The original differential-frame coordinates trivialize the period bundle $\mathcal D$ over the smooth base $U$. Use the projective bundle in this frame and its fixed compact model $S=X\times\mathbf P^1$, with homogeneous fiber coordinates $[Z:W]$, affine coordinate $z=Z/W$, and the constant sections $z=0,\infty$. The compact model need not be the projectivization of a chosen logarithmic extension of $\mathcal D$ over the cusps; it agrees with the stated period projective bundle over $U$.

The relative $p$-power map on the projective fiber followed by the normalized elliptic Frobenius matrix defines the following genuine morphism over $U_k$:
$$
 g_p([Z:W])=
 [\,B_{\rm Fr}Z^p+hW^p:C_{\rm Fr}Z^p+h'W^p\,].
$$
The determinant $d^{p-1}$ is a unit there. This uses the **divided, basepoint-normalized** Frobenius of R64 in its fixed period frames. The unnormalized mod-$p$ cohomological Frobenius has determinant zero and cannot serve as this projective isomorphism after the relative $p$-power map.

Let $\ell=Z_{\rm target}$ be the fixed hyperplane section of $\mathcal O(1)$ on the target. Its ordinary absolute-Frobenius ratio is the canonical regular section
$(F_{\mathrm{abs}}^*\ell)/\ell=\ell^{p-1}$ of $\mathcal O(p-1)$. Under the displayed homogeneous description, $g_p^*\mathcal O(1)=\mathcal O(p)$ over $U_k$. In the indicated source chart the pullback of this ratio becomes $(h+B_{\rm Fr}z^p)^{p-1}$. The exact source-fiber reading is
$$
 [z^p]\,g_p^*(\ell^{p-1})
     =(p-1)B_{\rm Fr}h^{p-2}=-B_{\rm Fr}h^{p-2}.                     \tag{1}
$$
In particular the $B_{\rm Fr}h^{p-2}$ needed for the two original rows is a single genuine vertical coefficient of a pulled-back tautological Frobenius ratio. An ordinary first derivative with respect to $z$ vanishes identically; (1) is the coefficient at degree $p$.

## The pushforward from a fixed projective surface

On $S_k$ put
$$
 w_p=s^{q-2p}z^{q-p-1}(h+B_{\rm Fr}z^p)^{p-1}.
$$
The vertical degree is at most $2q-2p-1\le2(q-1)$. In the $X$ direction, both $h$ and $B_{\rm Fr}$ have pole divisors bounded by $p$ times a fixed divisor away from $O$, by R64. Thus one fixed enlargement $D$ of the divisor in R66, still disjoint from $O$, bounds the poles in the $X$ direction by $(q-1)D$ for all sufficiently large $p$. With $L=\mathcal O_X(-D)$, $L_z=\mathcal O_{\mathbf P^1}(-2\infty)$, the single map on $L\boxtimes L_z$ given by $u\mapsto w_p u^q$ is a globally defined coherent weighted Frobenius as in R66. The Künneth identification
$$
 H^2(S_k,L_k\boxtimes L_{z,k})=
 H^1(X_k,L_k)\otimes_k H^1(\mathbf P^1_k,L_{z,k})
$$
has one-dimensional second factor with generator $\epsilon_z=\partial(1/z)$ dual to $dz$. For every class $v\in H^1(X_k,L_k)$, the resulting $q$-semilinear operator $W_p$ satisfies the full pushforward identity
$$
                   W_p(v\otimes\epsilon_z)=-A_p(v)\otimes\epsilon_z,    \tag{2}
$$
where $A_p$ is R66's original weighted Frobenius computed for this $D$. Indeed on a Čech representative $a$ for the horizontal class the vertical Serre coefficient of its transformed product is
$$
  \operatorname{Res}_{z=0}\big(z^{-q} w_p a^q\,dz\big)
       =s^{q-2p}a^q[z^p](h+B_{\rm Fr}z^p)^{p-1}
       =-m_p a^q.
$$
The computation holds on every horizontal intersection, commutes with the Čech differential and proves (2). In particular one fixed marked class $\epsilon_O\otimes\epsilon_z$ and the two fixed covectors $\eta_b\boxtimes dz$ recover R66's two original central readings with exactly this common minus sign.

## The moving divisor in the actual projective correspondence

Generically over $X_k$, the hyperplane pulled back by $g_p$ has equation $z^p=-h/B_{\rm Fr}$. The function $h/B_{\rm Fr}$ has a simple zero at the marked point $O$, since $s$ is an unramified parameter and $B_{\rm Fr}(O)=1,\ h'(O)=1$. It cannot be a $p$-th power, including over $\bar k(X)$. Hence $z^p+h/B_{\rm Fr}$ is irreducible over that function field and its associated horizontal prime divisor $\Gamma_p$ occurs with multiplicity one in the divisor of $h+B_{\rm Fr}z^p$ on the surface. Its generic degree over $X_k$ is $p$, purely inseparable. The other scalar and monomial factors of $w_p$ are units at its generic point, so $\operatorname{ord}_{\Gamma_p}(w_p)=p-1$. The rank-one $(q-1)$-Kummer class of this multiplier therefore has inertia exactly $p+1$ there. Moreover $\Gamma_p$ cuts the section $z=0$ at the actual Hasse zeros, transversely at unramified simple roots, by $h'(r)\ne0$. This accounts geometrically for the moving locus even in the tautological realization.

Thus the common original cohomology operator genuinely comes from the stated Frobenius-dependent projective correspondence by an exact coherent pushforward on a fixed surface. Neither (1) nor (2) identifies it with the unweighted absolute Frobenius on that surface or removes $\Gamma_p$ from the correspondence.