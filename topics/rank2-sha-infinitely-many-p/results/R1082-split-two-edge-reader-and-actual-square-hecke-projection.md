# Two eigenbranches in the split two-edge reader and the actual good-square projection

**会话核验：2026-11-30。** 接续 [实际 p 过滤三壳](R1082-integral-p-filter-and-three-primitive-shells.md)、[全 marked-ray 平方递推](R1082-integral-square-recursion-on-complete-marked-rays.md)。本条限原 V1 允许的 2/7/137 ray；L=Q(√−2) 的另一个 χ8 母 packet 不自动在本条范围内。

Keep (V1)–(V3), (T1)–(T9) and the common original tame realization. Now restrict to positive norms $b$ prime to $2\cdot7\cdot137p$ on the admissible square ray for which $(-b/p)=1$. The prime $p=11\bmod56$ still is inert in $\mathbf Q(i)$. At the starting vertex the traceless matrix $x$ of norm $b$ has precisely two distinct rational eigenlines $a_+(x),a_-(x)\in\mathbf P^1(\mathbf F_p)$, lifted by the two eigenspaces over $\mathbf Q_p$. All arguments over the tame module are multilinear, with actual transports and finite stabilizer pairings kept. Bars below indicate reduction at the physical place, except that the conjugates of roots in the unramified quadratic field are denoted by $\bar c$.

## B1. The two longer shells vanish

A depth-$s$ path contributes a primitive output $X_s(x)$ of (T9) precisely when its first line is different from $a_\pm(x)$ and the path never backtracks. Indeed the first reduction is nonzero rank-one nilpotent at exactly these lines; each later characteristic-$p$ step kills it precisely on the reverse edge. Equivalently a primitive cyclic composite of elementary divisors $(1,p^s)$ gives nonzero output reduction exactly when the first line is not $x$-invariant.

Represent the initial solid polynomial seed by its actual finite packet of nonsplit norm-one marks $P$, with masses $c_{w,b'}$ at $w$. On the span of the away-Hecke translates of the original seed the sum over marks is a scalar multiple of $h(w)$, since the norm-one zonal polynomials transform by $\ell^n$ times the transported marks under $T_\ell$ and $h$ is a scalar Hecke eigenform. Here $n=p-1$. Include in the auxiliary projector of (Z3) the finite residual module of weight-two functions on directed $p$-edges with the same marked tame type. Localizing at the same maximal ideal $\mathfrak m$ leaves just the two old directions there. To see the integral assertion, their Gram matrix has diagonal entries $(p+1)\langle h,h\rangle$ and off-diagonal entry $a_p(h)\langle h,h\rangle=0$. The norm of the fixed primitive scalar tame generator is a unit after fixed exceptions. A weight-two $p$-new representation with the Iwahori and the original central condition is Steinberg up to unramified twist, with reducible residual restriction at $p$; the present old residual local representation is supersingular irreducible. Thus no complementary characteristic-zero system is supported at $\mathfrak m$ on this edge module. Finite stabilizer orders and the fixed tame idempotents are units at all sufficiently large $p$.

One may take the joint projector to any prescribed finite precision by a polynomial in finitely many integral away-Hecke operators on the direct sum of the modules involved. This is the product decomposition of the finite complete Hecke algebra at its distinct residual maximal ideals. Taking sufficiently high precision in numerator lattices accommodates the two divisions by $p$ in (T8). It leaves the radial element and its divided reader unchanged. In the resulting packet normalize the scalar mass to be $h$ modulo that precision. At every good $\ell\ne p$ the extra $\ell^n$ on the scalar edges is $1$ modulo $p$.

For $s=4,6$ define the complete one-sided edge function of a packet, before localization, by
$$
 K_s(P;z,a)=\sum_{\substack{A:\;o(A)=z,\; A_1=a\\
                    |A|=s,\ {\rm nonbacktracking}}}
       \sum_{b'}\iota_A c_{z_A,b'}\,
                      q_p\big((X_s(x'),b')\big)\pmod p .          \tag{B1}
$$
Here $x'$ may be any nonsplit regular reference. It may more generally be any regular $p$-unit norm input whose eigenlines exclude $a$. For two such inputs the difference of the summands in (B1) is the Fermat coefficient of the ratio of the two initial determinant quadratics on the same depth-two line. This follows from the rank-one reduction modulo $p^2$ of the primitive composite, as in (A1). The difference is independent of the mark and of all continuations beyond depth two. The sum of scalar endpoint masses over two free nonbacktracking continuations is $-p$ times the transported original value at the current endpoint, by $a_p(h)=0$. The same divisibility holds with four continuations. Hence the full difference in (B1) is zero. In particular changing the reference or multiplying it by a $p$-unit costs nothing. Formula (B1) now defines an honest covariant scalar function on directed edges.

Commuting an away-$\ell$ correspondence through the $p$ paths carries the reference into its prime-to-$p$ conjugate and the mark into the corresponding conjugate. The reference is independent by the preceding paragraph, so
$$
        K_s(T_\ell P)=\ell^n T_\ell^{\rm edge}K_s(P)\pmod p .
                                                                    \tag{B2}
$$
One may check (B2) directly on the packet symbols with action $[b']\mapsto\ell^n[\gamma b'\gamma^{-1}]$, where the displayed scalar is included only once. If the argument instead includes an extra $\ell$ before normalization, its constant Fermat correction is multiplied by the same zero tail sum. Applying the joint projector, (B1) belongs to the old span of $h(z)$ and $\iota_a h(z_a)$.

On the split packet the relevant length-$s$ sum at $x$ is therefore the sum of $K_s$ on all first lines minus its two values at $a_\pm(x)$. The complete trace of each such expression in the original norm-$b$ theta coefficient is zero. Indeed the outgoing full old sum is proportional to $h(z)$. For the two oriented horizontal edges the targets are the CM points moved by the two actual primes $\mathfrak p_L,\bar{\mathfrak p}_L\mid p$ acting on each complete class packet of its optimal order. This holds also at square factors of $b$ away from $p$: locally at $p$ that order is maximal. Equivalently unfold on the torus of the rational $x$, where the two endpoints are its two apartment translates. On the physical $E_{137}$ representation the torus character is trivial, and all old complete periods vanish by $L(E_{137},1)=0$, also with these genuine translates. In the $E_1$ description the norm character gives the same additional constant $\chi_{137}(p)$ on either prime translation. Tame marks and stabilizers have not been removed in this transfer. Thus both longer shells vanish individually after the source projection, including in the split case.

## B2. The residual depth-two formula

Fix a covariant reference average as in (A2), independent of the individual input $x$. Define $K_2(P;z,a;x_0)$ by the actual length-two sum in (B1) for the indicated nonsplit reference; take its reference average to get $K(z,a)$. This is a scalar fixed-tame Iwahori edge function. At this length it can depend on the reference law and need not be old. Its full sum on all outgoing edges is a scalar fixed-tame vertex function, hence proportional to $h$ and annihilated by the complete old toric period. Average before taking that scalar contraction (using the fixed tame idempotent, if present).

For each allowed depth-two cyclic line $A$ let $v_A$ be its initial vector modulo $p^2$, put $R_{x,x_0}(v)=\det(v,xv)/\det(v,x_0v)$, and retain the sign of (T9). Then the actual split radial coefficient at $b$ is
$$
                    A_b(\phi)=-J_b(\phi)+E_K(b,\phi),              \tag{B3}
$$
where
$$
\begin{split}
 J_b(\phi)&=\sum_{z,Q(x)=b}\frac{\phi_z(x)}{|\Gamma_z|}
  \operatorname{avg}_{x_0}
       \sum_{A:\ A_1\ne a_\pm(x)}
           \iota_A h(z_A)\,q_p\big(R_{x,x_0}(v_A)\big),\\
 E_K(b,\phi)&=\sum_{z,Q(x)=b}\frac{\phi_z(x)}{|\Gamma_z|}
                    \big(K(z,a_+(x))+K(z,a_-(x))\big).
\end{split}                                                        \tag{B4}
$$
Indeed subtracting the nonsplit reference on the allowed lines leaves exactly the first sum by (A1), independent of the terminal marks except for their total scalar mass. The subtracted reference sum on the allowed lines is the full sum minus the two excluded first-line sums. This gives the signs in (B3). The contribution of each excluded branch of the physical $x$ itself is zero in (T9), since the output is imprimitive. This is different from the generally nonzero reference correction $E_K$.

In an integral split eigenframe write $r=w/u$; allowed cyclic lines are exactly $r\in(\mathbf Z/p^2)^\times$. The split projective unit torus acts freely and transitively on them. The initial determinant quadratic for $x$ is proportional to $uw$, whereas at the nonsplit reference it can be written $C u^2(1-c r)(1-\bar c r)$, with $c,\bar c$ distinct conjugate units and nonrational residues. In particular $R=\kappa r/((1-c r)(1-\bar c r))$ for an actual unit $\kappa$. For $r=[a]\exp(pk)$ one has
$$
 q_p(R(r))=q_p(R([a]))-kD(a)\pmod p,\qquad
 D(a)=1+\frac{ca}{1-ca}+\frac{\bar c a}{1-\bar c a}.
$$
On $\mu_{p-1}$ its mean is zero and its coefficients at $1\le j\le p-2$ are
$$
       D'_j=\frac{c^{j+1}-\bar c^{j+1}}{c-\bar c}.                 \tag{B5}
$$
This is finite geometric summation using $c^{p-1}=\bar c/c$. It gives $D'_1=c+\bar c$ and $D'_{p-2}=-(c+\bar c)/(c\bar c)$, with no claim that their final global weighted sums are nonzero. The full second-fiber endpoint sum for each $a$ is $-h(z)$, so the complete constant-in-$k$ piece of $J_b$ is $-h(z)\sum_{a\in\mu_{p-1}}q_p(R([a]))$ in each marked chart, before the indicated full packet sums. Changing the origins of the $k$ coordinates must be made in both pieces. The two displayed end characters are geometric split-torus characters. On $G_{\mathbf Q_p}$ the supersingular residual eigencharacters on inertia are $\omega_2,\omega_2^p$; a nontrivial niveau-one twist by $\omega^j$ does not identify either with these two original lines.

## B3. Removing the two corrections on the actual projected coefficient series

For any fixed tame edge function $K$ use $E_K$ in (B4) as a theta coefficient with the local incidence condition that the line $a$ is stable under $x\bmod p$. For every split regular norm this is precisely the sum of the two displayed edges. It is the scalar weight-three-halves ternary theta construction with $p$-Iwahori test; alternatively its away-Hecke action follows directly from the primitive-output edge count in (S1). A prime-to-$p$ correspondence transports the marked $p$-line along with the vector, and multiplication by an $\ell$-unit leaves the property of being an eigenline unchanged.

On coefficient arrays indexed by the norm and the actual tame test use the simultaneous residual operator
$$
 (\mathcal T_\ell c)(b,\phi)=c(\ell^2 b,\phi_{\ell^{-1}})
     +\left(\frac{-b}{\ell}\right)c(b,\phi)
     +\ell c(b/\ell^2,\phi_\ell),\qquad \phi_u(x)=\phi(ux).
                                                                    \tag{B6}
$$
As usual the nonintegral coefficient is zero. This is the exact reduction of (S1) at scalar weight zero and at harmonic weight $n=p-1$, since $\ell^n=1$ in the residue field. In particular $\mathcal T_\ell E_K=E_{T_\ell^{\rm edge}K}$ and $\mathcal T_\ell A=a_\ell(h) A$ on the joint family. Positive split square rays with the transported finite markings are stable under the changes in (B6). Let $\mathcal P$ be a finite residual polynomial in these actual operators equal to the projector to $\mathfrak m$ on the joint finite Iwahori module and acting as one on the radial eigenvalues. On the raw arrays it is this polynomial, irrespective of whether they are separately modular. The old-Iwahori toric vanishing used in B1 gives
$$
             A_b(\phi)=-(\mathcal P J)(b,\phi)                     \tag{B7}
$$
on the indicated family. Thus no unknown edge function remains after the indicated good-square transformations. At a specified $b$ the right-hand side can involve $\ell^{2i}b$ and its transported tame tests; erasing $E_K$ in the untransformed identity (B3) would not follow. All the remaining character entries, including the zeroth-in-$k$ resultant of (B5), remain under the same operator. Equation (B7) alone does not assert their nonvanishing.