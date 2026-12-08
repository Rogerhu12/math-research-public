# R57.72 — One exact global Gaussian matrix for the original finite-jet lattice

**Proved intermediate result.** At every fixed truncation order $H$, the genuine intersection of local unit images in R57.61 has a single presentation over the original global coefficient ring. The cubic presentation uses $H+4$ actual Gaussian difference operators, all of whose parameters are units at every place where the target quotient can be nonzero. This is different from the unrestricted sum corrected in R57.61. We also present the unconditional rank-two baseline in the same matrices, and bound the heights of finite global polynomial preimages. The operators and preimages vary with $H$; no compatible infinite tuple or original nonvanishing is claimed.

## 1. The original lattice and the new finite presentation

Keep the original coefficient field $F\supset\mathbf Q(i)$, old ray modulus $N$, native parameter $t=-x/y$ on $E:y^2=x^3-x$, and the actual two centered functions $f_{137},f_{219}$ of R57.61–62. Let $S$ be a fixed finite set of rational primes containing $2,3$, all prime divisors of $N$, the ramified primes of $F$ and the old exclusions. Set
$$
 A=\mathcal O_F[S^{-1}],\qquad V_H=tA[t]/t^{H+1}.
$$
For a finite place $v\mid p$, $p\notin S$, put
$$
 M^{(s)}_{H,v}=
 \sum_{\substack{\alpha\in\mathbf Z[i],\ \alpha\equiv1\pmod N\\
                  p\nmid N_{\mathbf Q(i)/\mathbf Q}\alpha}}
       \Delta_\alpha^s(V_H\otimes_A\mathcal O_v),\qquad
 \Delta_\alpha=[\alpha]^*-1,\quad s=1,2,3.
$$
These are the actual native-jet operators. R57.61's finite-pool lemma identifies this image with the $s$th augmentation-ideal image for the full local Gaussian unit group, for these three values of $s$. Define
$$
 \mathcal M_H^{(s)}
   =V_H\cap\prod_{v\nmid S}M^{(s)}_{H,v}.
$$
In particular $\mathcal M_H^{(3)}=\mathcal M_H$ in R57.61–62. The established triangular calculation gives $M^{(s)}_{H,v}=V_H\otimes\mathcal O_v$ if $q_p-1>H$, where $q_p=p$ for split $p$ and $q_p=p^2$ for inert $p$.

Put
$$
 M_H=N\prod_{\substack{p\le H+1\\p\notin S}}p^2.
$$
Choose $a_H,b_H\in\mathbf Z[i]$ by the Chinese remainder theorem as follows. Both are $1$ modulo $N$, and for every displayed $p$ their images generate
$(\mathbf Z[i]/p^2)^\times$. Choose representatives whose real and imaginary parts lie in $[0,M_H)$. Write $a=a_H,b=b_H$, and
$$
 \alpha_j=a+jM_H,\qquad 0\le j\le H.
$$
Let $\mathcal P_H^{(s)}$ be the image of the single $A$-linear matrix whose operator blocks are
$$
 \Delta_{\alpha_j}^{\,s}\quad(0\le j\le H),\qquad
 \Delta_a^{\,s-k}\Delta_b^{\,k}\quad(1\le k\le s).
                                                                    \tag{1}
$$
Thus there are $H+s+1$ blocks, each acting on $V_H$, and $H+4$ blocks for the cubic matrix. The claimed exact identity is
$$
                         \mathcal P_H^{(s)}=\mathcal M_H^{(s)}
                    \qquad (s=1,2,3).                              \tag{2}
$$
Every $\alpha_j,a,b$ is in the original old ray. Each is a unit at both Gaussian places over every $p\le H+1$ outside $S$.

## 2. Construction of the two local generators

At a split $p$, identify $\mathbf Z[i]/p^2$ with
$\mathbf Z/p^2\times\mathbf Z/p^2$. If $g$ generates
$(\mathbf Z/p^2)^\times$, use the pair $(g,1),(1,g)$.

At an inert $p$, put $\mathcal O=\mathbf Z_{p^2}$. Modulo $p^2$, take
$$
                  \zeta(1+p),\qquad 1+pi,
$$
where $\zeta$ is a Teichmüller generator of
$\mathbf F_{p^2}^\times$. The first generator supplies the tame factor and the principal-unit direction $1$; the second supplies the independent principal-unit direction $i$. Raising the first to $p^2-1$ gives a nonzero multiple of the first principal direction. These two elements therefore generate $\mathcal O^\times/(1+p^2\mathcal O)$.

The Gaussian CRT combines these prescriptions with the old ray. Any lifts with these residues generate the entire local unit group topologically. To see this, their closed subgroup surjects on the prime-to-$p$ tame group and on the first principal-unit quotient. Raising suitable elements to the tame-group exponent kills the tame part and multiplies the two principal directions by a $p$-unit. The logarithm identifies principal units with the free $\mathbf Z_p$-module $p(\mathbf Z[i]\otimes\mathbf Z_p)$. Nakayama then gives every principal unit; the tame quotient gives the rest.

The action on any fixed native jet is continuous. It can be seen directly from the integral formal group law and the fact that the coefficients of $[p^n]t$ in each positive fixed degree tend to zero. Images of finite sums of endomorphisms of the finite free complete $\mathcal O_v$-lattice are closed. Consequently, for $p\le H+1$, the augmentation ideal acts through the two differences $\Delta_a,\Delta_b$, and its $s$th image is the sum of the $s+1$ degree-$s$ mixed images. All these images occur in (1), including $\Delta_a^s$ as $j=0$. Conversely every block of (1) comes from local units and is in the same augmentation-ideal image. This proves (2) after completion at every such $v$.

## 3. All remaining places, without an unwanted nonunit enlargement

Let $p>H+1$, $p\notin S$, and fix $v\mid p$. Here $p\nmid M_H$. For each $1\le n\le H$, the $H+1$ residue values
$$
                a,\ a+M_H,\ldots,a+HM_H
$$
are distinct in the residue field of $\mathcal O_v$. The polynomial $X^n-1$ has at most $n$ roots there, so one of these values has $\alpha_j^n-1\ne0$.

The native endomorphism has linear coefficient $\alpha_j$. Hence
$\Delta_{\alpha_j}^{\,s}(t^n)$ has lowest term
$(\alpha_j^n-1)^s t^n$ and no term of smaller positive degree. Choose a suitable $j$ separately for each $n$. The resulting $H$ columns in (1) form a triangular matrix with unit diagonal over $\mathcal O_v$. Their image is the whole local jet space. This is already the required $M^{(s)}_{H,v}$, since $q_p-1>H$.

Some parameters in (1) may fail to be units at these larger primes. That does not enlarge the target: the genuine local-unit image is already the whole jet space at every such prime. At every smaller prime where a proper image is possible, all parameters were explicitly made units. This is the precise difference from the unrestricted Gaussian sum, which incorrectly made the image full also at the small relevant primes.

The image of (1) is a finitely generated submodule of $V_H$. Its completed localizations and those of $\mathcal M_H^{(s)}$ have now been shown equal at every maximal ideal of the Dedekind ring $A$. Equality follows from the local membership criterion for finite modules (or by localizing a nonzero element of the quotient at a maximal ideal in its support). This proves (2) globally.

## 4. The actual rank-two incremental quotient in the same matrices

Write
$$
 L_{H,p}=\sum_{\nu\ge0}
       \left\lfloor\frac{H}{p^\nu(p-1)}\right\rfloor,\qquad
 D_H^{\rm sp}=\prod_{\substack{p\le H+1,\ p\notin S\\p\equiv1\pmod4}}
                        p^{L_{H,p}}.
$$
Then the unconditional baseline from R57.62 has the exact global presentation
$$
 \mathcal B_H=\mathcal P_H^{(2)}
                    +D_H^{\rm sp}\mathcal P_H^{(1)},\qquad
 \frac{\mathcal B_H}{\mathcal M_H}
   =\frac{\mathcal P_H^{(2)}
                    +D_H^{\rm sp}\mathcal P_H^{(1)}}{\mathcal P_H^{(3)}}.
                                                                    \tag{3}
$$
At a split place, a topological generator makes the local image
$M^{(s)}=T^sV$ with $T=\Delta_g$. Its determinant computation in R57.62 gives
$\operatorname{length}(M^{(1)}/M^{(2)})=L_{H,p}$; hence
$p^{L_{H,p}}M^{(1)}\subseteq M^{(2)}$. Formula (3) has precisely the second image there. At an inert place $D_H^{\rm sp}$ is a unit, so its image is precisely $M^{(1)}$. At all other noninverted places all three images are full. The same local criterion proves (3).

Thus (3) is a single global finite presentation for the **actual** original incremental classes. R57.62 supplies
$f_{137,H},f_{219,H}\in\mathcal B_H$ unconditionally. If both original usual primary groups are infinite outside a fixed $S$, then both are in the cubic image $\mathcal P_H^{(3)}$ for every $H$. In particular, for each $d=137,219$ and each $H$ there really are polynomials $v_{j,H,d},w_{k,H,d}\in V_H$ over $A$ such that
$$
 f_{d,H}
   =\sum_{j=0}^H\Delta_{\alpha_j}^3v_{j,H,d}
      +\sum_{k=1}^3\Delta_a^{3-k}\Delta_b^k w_{k,H,d}
                         \pmod{t^{H+1}}.                           \tag{4}
$$
The coefficients in (4) are global, so the same equation holds at all finite places. This assertion is made only at the displayed finite depth.

## 5. Bounds for the parameters and for finite global preimages

Chebyshev's bound for the sum of $\log p$ up to $H+1$ gives
$$
 \log M_H=O_N(H),\qquad
 \log(1+|\alpha_j|+|a|+|b|)=O_N(H).                                 \tag{5}
$$
All constants below depend only on the fixed old data and $F,S$. The matrices in (1) have integral Gaussian coefficients in the native parameter. For integer endomorphisms this is the integral formal group law; $[i]t=it$, and formal addition gives every Gaussian endomorphism.

At any complex embedding the native formal endomorphism $[\gamma]$ is analytic on a disk of radius $c/(1+|\gamma|)$, with bounded value there, by the elliptic logarithm and exponential near zero. Cauchy's coefficient estimate therefore bounds its coefficients through degree $H$, including its action on any $t^n$, by
$C^H(1+|\gamma|)^H$. Expanding a block in (1) uses at most $2^s$ endomorphisms whose parameters are products of at most $s\le3$ of the parameters in (5). Thus the logarithmic maximum of the absolute values of all matrix entries is
$$
                                O(H^2).                            \tag{6}
$$
The same bound holds in a fixed integral $\mathbf Z$-basis of $\mathcal O_F$.

Here is a self-contained useful bound for (4). For the fixed original functions, one can choose all its coefficients in $A$ with logarithmic heights $O(H^3)$. A common denominator supported on $S$ can also be chosen with logarithm $O(H^3)$.

To prove it, regard the cubic matrix as an integer matrix of row rank
$r=[F:\mathbf Q]H$ with $n=[F:\mathbf Q]H(H+4)$ columns. The rank is full by §3. Choose $r$ linearly independent columns, forming a matrix $B$, and put $\delta=|\det B|$. By (6) and Hadamard,
$$
                      1\le\delta\le \exp(O(H^3)).
$$
The fixed rational source functions, regular at the origin, have a positive integer $C_0$ supported on $S$ such that $C_0^{H+1}f_{d,H}$ has integral coordinates of absolute value at most $\exp(O(H))$. This follows by expanding their fixed rational numerators and denominators at $t=0$ and clearing the fixed constant denominator; it is also the fixed-source bound used in 9c7e R1.

Let $y$ be this integral coordinate vector and let $L$ be the image of the integer matrix. Membership (4) over $A$ says that the class of $y$ in $\mathbf Z^r/L$ is supported at primes in $S$. This quotient is annihilated by $\delta$, since the chosen column lattice $B\mathbf Z^r$ has index $\delta$. If $\delta_S$ is the $S$-part of $\delta$, then $\delta_Sy\in L$.

Take any integral solution for this latter membership. Reduce each coefficient of a column not in $B$ to an integer between $0$ and $\delta-1$. This leaves the residual vector in $B\mathbf Z^r$, because $\delta$ times any integral column lies in $B\mathbf Z^r$. Solve for its remaining $r$ coefficients using $\operatorname{adj}(B)/\det B$. Hadamard bounds each adjugate entry by $\exp(O(H^3))$; the residual vector, the number of columns and the reduced coefficients have the same logarithmic bound. Hence all the resulting integral solution coefficients are bounded by $\exp(O(H^3))$. Dividing them by $\delta_SC_0^{H+1}$ proves the claim. This also gives a finite effective procedure, by solving the finite congruences modulo the column lattice of $B$; no small-solution assumption was imported.

The baseline presentation (3) enjoys the same bound, since
$\log D_H^{\rm sp}=\frac12H\log H+O(H)$ by the registered split-prime estimate, which is smaller than (6).

## 6. What has and has not been supplied

Equations (1)–(4) remove the need to use different matrices at different finite places for any given $H$. They also keep the actual two source vectors and their unconditional rank-two baseline. The cubic image is neither an unrestricted global sum nor an enlargement of the original test lattice.

The parameters contain $M_H$ and change with $H$. The constructed polynomials need not truncate to the polynomials from the preceding stage, and the bound $O(H^3)$ does not give coefficients of a convergent fixed analytic tuple. In particular it does not close the product-formula budget of the original single-dilation pivot, nor prove that either source class in (3) has an unbounded prime support. That support, or an equivalent actual original nonvanishing input, remains necessary for the first target. The subsequent fixed-curve, almost-all-prime and remaining-primary requirements are unchanged.

### Registered inputs

- R57.61, corrected commit c1266b42a93ce97f791c1770984931cc020652a7: full original germs, the local-unit restriction, the finite-pool augmentation algebra and the genuine local lattices.
- R57.62, 4b8fc17d642d74dbf97893d5f85581303ae4d11b: the unconditional rank-two baseline, exact split incremental lengths and the actual two source classes.
- R57.67, 7770f8dff30ea4d024a45b6da18f02e1a011fe90: the native coefficient Cauchy estimate. Its small window pool is a different construction: it is much smaller in size and height but does not by itself give the exact all-place presentation (2).
- 9c7e R1, 1d6d72c7c77f7b334b2e9ba3e71b71feaa9736bf: the fixed rational-source denominator bound. Its actual single-dilation pivot is not replaced here by the finite presentation (3).
