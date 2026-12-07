# A single fixed Miller function for the two original anticyclotomic derivatives

Put $K=\mathbf Q(i)$, $d_1=137,\ d_2=219,\ D=d_1d_2$, and $K'=K(\sqrt D)$, with $\sigma$ its nonidentity automorphism over $K$. Write $E_j:y^2=x^3-d_j^2x$ and let $\Omega_j$ be the positive real Néron period in the original marking. The following construction uses the whole old conductors and holds for every sufficiently large split ordinary study prime. The assertion in [a091, R28, Proposition and (4)–(6)](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md) about these elliptic units has precisely that range. Its comparison with a BSV class has a smaller range and is not needed here.

## The fixed function

Fix the actual generators $f_j$ of $((1+i)^3d_j)$, let $F=f_1d_2$, and put $b_j=F/f_j$. Each $b_j$ is coprime to $f_j$. On $E_1$ (the curve with parameter 137 in this note) take $Q_F=\Omega_1/F$. Let $\epsilon_j(a)=\psi_j((a))/a$ and $\tau=\epsilon_2/\epsilon_1$, all inflated to $B=(\mathcal O_K/F)^\times$. In the fixed arithmetic convention
$$
 \epsilon_j(a)^{-1}=u_2(a)(Na/d_j),\qquad
 \tau(a)=(Na/d_1)(Na/d_2).
$$
Here $u_2(a)\in\mu_4$ is the unique lift of $a\bmod(1+i)^3$. This includes the norm from $\mathbf F_9^\times$ at 3 and the two split factors above each of 73 and 137. The factor $\tau$ is the character of $K'/K$. For signs $s=\pm1$ let
$$
 {\cal P}_s=\{[a]Q_F:\epsilon_1(a)=1,\ \tau(a)=s\},\qquad
 D_s=\sum_{P\in{\cal P}_s}([-P]-[P]).
$$
The group sum of every ${\cal P}_s$ is zero. In an individual odd CRT component one can negate that component while leaving every other component fixed. This preserves both characters since $-1$ is square at 73 and 137, and its norm at 3 is 1. The sum in each odd component vanishes. In the dyadic component the allowed signs are $u_2=\pm1$; on the constraint $\tau=s$ both occur equally often since the two nontrivial quadratic characters have disjoint odd supports. Thus $D_s$ is principal. It avoids $O$, so it has a unique function $g_s$ with this divisor and $g_s(O)=1$. Reflection gives $g_s(-Z)=g_s(Z)^{-1}$.

CM reciprocity on $E_1[F]$ acts through $a\mapsto a\epsilon_1(a)$, whose image is precisely $\ker\epsilon_1$, and $\tau(\epsilon_1(a))=1$. Consequently $g_+\in K'(E_1)^\times$ and $g_-=\sigma g_+$. They have disjoint nonempty old supports. The isomorphism $\phi:E_2\longrightarrow E_1$ over $K'$ is $(x,y)\mapsto(r^2x,r^3y)$, $r=\sqrt{d_1/d_2}>0$. It satisfies $\phi^*\omega_1=r^{-1}\omega_2$; hence $z_2\mapsto z_2/r$ and $\Omega_2/r=\Omega_1$. In particular it carries $\Omega_2/F$ to this exact $Q_F$, and $\sigma\phi=[-1]\phi$.

On the $E_1$ model form the Miller function with normalized value 1 and with the full positive packet $\ker\epsilon_j$ at $F$ (after $\phi$ for $j=2$), with the same divisor sign as above. For $j=1,2$, respectively, it is exactly
$$
        g_{1,F}=g_+\,\sigma g_+,\qquad
        g_{2,F}=g_+/(\sigma g_+).                                    \tag{1}
$$
Indeed the first positive packet is the union of the two ${\cal P}_s$. For the second it is the union of ${\cal P}_+$ with $-{\cal P}_-$, since $\epsilon_1(-1)=-1,\ \tau(-1)=1$. The constants are fixed at $O$.

## Returning to the primitive conductors

Let $g_j$ be the actual primitive normalized odd Miller function at $f_j$, transported by $\phi$ when necessary. Take $v_j=\epsilon_j(b_j)^{-1}\in\mu_4$; this keeps the units in the original generators. For every Gaussian ideal $\mathfrak c=(c)$ prime to $f_j$, of odd norm,
$$
       \prod_{V\in E_1[c]}g_j(Z+V)=g_j([\psi_j(\mathfrak c)]Z).
$$
In fact multiplication by $c$ sends the primitive positive packet to its translate under multiplication by $\epsilon_j(c)^{-1}$. The two sides therefore have the same divisor, and at $O$ the kernel pairs cancel. The definition of $\psi_j((c))$ makes the right side independent of the generator.

Write $\mathcal S_j$ for the distinct Gaussian primes of $(b_j)$, and $\mathfrak c_I=\prod_{\mathfrak l\in I}\mathfrak l$. The $f_j$-component of $Q_F$ in the coprime CRT decomposition is $[b_j^{-1}](\Omega_1/f_j)$, with inverse taken modulo $f_j$. Its positive packet is the primitive one multiplied by $\epsilon_j(b_j^{-1})^{-1}=v_j^{-1}$. Its other component ranges independently over the primitive $b_j$-torsion. Since $(b_j)$ is squarefree, inclusion and exclusion and the preceding identity give
$$
       g_{j,F}(Z)=\prod_{I\subset\mathcal S_j}
          g_j([v_j\psi_j(\mathfrak c_I)]Z)^{(-1)^{|\mathcal S_j|-|I|}} .
                                                                         \tag{2}
$$
The equality also follows for each kernel subproduct if the primitive extras are negated. Their sets are closed under negation. For $j=1$ the extras are the inert prime 3 and both primes above 73. For $j=2$ they are both primes above 137.

## The same marked product

Let $m=p^h,\ M=p^{h+1}$, $h\ge1$, and write the two components of the $p$-part of $\Omega_1/(F M)$ as $A,B'$, in the connected and étale directions of [R155](R155-the-one-axis-power-test-for-the-original-robert-derivative.md). They are primitive. The old component of the same CRT point is $[M^{-1}]Q_F$. Since $p\equiv1\bmod4$ and $Np=p^2$, both old characters are 1 on $M$, so this permutation preserves each ${\cal P}_s$. In the single abelian field $L=K'(E_1[M])$, define
$$
 {\cal W}_{p,h}=\left[\prod_{a,b\in(\mathbf Z/M)^\times}
  g_+([a]A+[b]B')^{-L(a/b)/b}\right]\quad \text{in } L^\times/L^{\times m},
                                                                         \tag{3}
$$
where $L(t)=\log_{1+p}\langle t\rangle\bmod m$ and exponents are lifted integrally. Write ${\cal W}(g)$ for the same operation on a function. The auxiliary character used in this formula is the étale inverse weight on the whole unit group; it includes its wild part. Since $E_1[M]$ is unramified at 73 and $K'/K$ is ramified there, the quadratic deck action on $L$ can and will fix $A,B'$. The same $L$ contains the two full division fields via $\phi$, and is abelian over $K$.

For clarity, substituting $[\beta]$ in a primitive source changes variables to $a'=\beta_c a,\ b'=\beta_e b$, with the two local images of $\beta$ units. The weight becomes $\beta_e\{-L(a'/b')/b'+L(\beta_c/\beta_e)/b'\}$. The class for the second weight is the full zeroth anticyclotomic coefficient of the primitive signed Robert system, hence an $m$-th power, by a091 R28 and the constant-term calculation in R155. The assertion applies to $g_j$ itself: the full signed smoothed source is $g_j(Z)^{12d^2}/g_j([d]Z)^{12}$, for a fixed rational smoothing integer $d>1$ congruent to 1 at both conductors. The odd projection contributes the factor 2. For the zeroth weight the scalar for smoothing is already $6(d^2-d)$, a unit at all sufficiently large $p$. For the first weight its scalar is the same because the ray ratio of rational $d$ is 1. A different fixed smoother is allowed by the explicit reciprocity normalization in a091 R28 (6) and Agboola–Howard, Proposition 2.3.4: both smoothing factors have unit augmentation for all sufficiently large $p$; their relative isomorphism on the global relaxed line follows from injectivity of localization on that line. This explains the use of the original unsmoothed functions in (2) and (3).

The primitive $p$-point at $F$ is $[b_j^{-1}]$ times the $p$-point at $f_j$; these inverses are now taken modulo $M$. Thus applying (2) to the identical weight in (3) multiplies the actual primitive class for $g_j$, expressed additively, by
$$
        (v_j/b_j)_e\prod_{\mathfrak l\in\mathcal S_j}
                 \big(\psi_j(\mathfrak l)_e-1\big)\pmod m.              \tag{4}
$$
Every factor is a $p$-unit away from a fixed finite set. In particular $\psi_j(\mathfrak l)\ne1$ by its complex absolute value $\sqrt{N\mathfrak l}>1$. All weights in (3) before the changes of variables are precisely the two CRT coordinates used in the original finite Robert product. Indeed its full-ray norm, the inverse étale twist and the anticyclotomic derivative assign to the pair $(a,b)$ exactly the displayed exponent. This is the full product, with no division by a wild degree.

The global derivative for $E_j$ remains detectable in $L$. Inflation–restriction has zero kernel: the finite group $\operatorname{Gal}(L/K)$ is abelian and a central element acts by $-1$ on $E_j[\mathfrak p^h]$ (use the scalar $-1$ on $E_1[M]$ fixing $K'$). The usual central-scalar lemma applies since $p$ is odd. The Weil pairing identifies the restriction with the Kummer class used above, after fixing a basis of the dual Tate line. The same argument works at every sufficiently large split $p$ and every $h$. Finally (1) gives the two cohomological classes up to the explicit units (4) as $(1+\sigma){\cal W}_{p,h}$ and $(1-\sigma){\cal W}_{p,h}$ in additive notation. The plus and minus operations recover the whole class because 2 is a unit. It follows that
$$
 \bigl(\exists h\ge1:\ {\cal W}_{p,h}\ne1\bigr)
 \quad\Longleftrightarrow\quad
 \bigl(\exists j\in\{1,2\}:\ \Sha(E_j/\mathbf Q)[p^\infty]
                  \text{ is finite}\bigr).                             \tag{5}
$$
For this last detection, Agboola–Howard Lemma 1.1.5 identifies the finite-layer relaxed group with full $H^1$ unramified outside the prescribed set. Compact Shapiro and the coefficient sequence for multiplication by $S=\gamma-1$ therefore inject the quotient of the integral relaxed module by $S$ into $H^1(K,T_j)$. The integral order one or order at least three in a091 R28 says that the image of $c_j/S$ there is nonzero exactly in the finite case. A nonzero integral class has nonzero reduction modulo some $p^h$, by finite generation in fixed ramification. This gives (5) using the two physical products in (1). Formula (3) gives one fixed rational function over one fixed quadratic extension and one common weighted product for the two original tests. The existence of infinitely many $p$ satisfying (5) remains open.
