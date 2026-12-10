# Nonvanishing of the simultaneous first-jet scalar on the true cubic quotient

**Proved.** In the notation of [the simultaneous first-jet theorem](R2119-the-simultaneous-first-jet-on-the-original-supersingular-disks-is-a-single-companion-value.md), one always has
$$
                              \lambda\ne0 .                         \tag{1}
$$
In particular for the actual non-CM point with $p\equiv2\bmod3$, $p>37$, the two conditions $v_p J>0$ and $\Phi_p(P')=0$ imply
$$
               \left.\mathrm{AI}_M(\psi^{p-2})(u/3)\right|_{j=0}
                                       =0\pmod p.                  \tag{2}
$$
This applies in particular to every rotation field in the positive small-support range. It does not assert that (2) is impossible.

Write $s$ for the least index $n\ge1$ for which the normalized pullback of $\omega$ has a unit coefficient of $t^{n-1}dt$ on **some** central disk over the supersingular set of full symplectic level three. Such an index exists by the finite common normalization in §1 of that theorem. We show geometrically that $s\le p-2$, then by Hecke action that $2\le s\le p-2$ is impossible. The geometric argument allows a differential whose global reduction is supported on the ordinary components alone.

## 1. Bounding the first horizontal order from both sides of the nodes

Temporarily pull back to the **Cartan**, before dividing by its normalizer involution, and keep a determinant component at the auxiliary full level three. Put $m=(p-1)/2$. We use B. Edixhoven and P. Parent, [*Semistable Reduction of Modular Curves Associated with Maximal Subgroups in Prime Level*, Documenta Math. 26 (2021), §§2–3, especially Theorem 3.1 and (14), (20), (23)](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf#page=14). Over the tame base the semistable model has the following description.

* There are two vertical Igusa curves with the auxiliary marking, modulo $\{\pm1\}$. Each lies over a genus-zero level-three curve, with degree $m$, totally ramified at the $p-1$ supersingular points and unramified elsewhere.
* At each supersingular marking there is a smooth horizontal curve $D$ with equation $U^2=V^{p+1}+a_0$, $a_0\ne0$. It has genus $m$, and its two points over infinity meet the two vertical curves in ordinary nodes of thickness one. The normalizer involution acts on it by $(U,V)\mapsto(-U,-V)$.

For the first statement about degrees, the Igusa cover over the ordinary locus is the choice of a nonzero frame of the connected multiplicative group of order $p$, up to sign (or the dual étale description on the Frobenius twist). Explicitly the full frame determines the invariant differential restricting to $dX/X$ on $\mu_p$, whose Hasse value is one. The $p-1$ frames give the distinct such differentials by the scalar action. Thus before the sign quotient this cover takes a $(p-1)$-st root of the Hasse invariant in a local frame. The simple zeros imply total ramification, hence connectedness, and the Tate cusp value is a unit. This also handles a Frobenius twist of the base. There are $p-1$ simple zeros because the Hodge line on the indicated level-three curve has degree one. In particular for each vertical curve $V_i$,
$$
        2g(V_i)-2=-2m+(p-1)(m-1)=(p-1)(m-2).                     \tag{3}
$$
No division by extra elliptic stabilizers occurs with this auxiliary level.

The two points $V=0$ on each $D$ are precisely the two orientations of the canonical central disk, and $V$ is a simple parameter there in the scaled Hasse coordinate of the first-jet theorem. Here is a local verification. The full Drinfeld coordinates $\alpha,\beta$ of the cited paper, §2 and (15), are reductions of the two formal torsion coordinates divided by the common uniformizer of valuation $1/(p^2-1)$, up to a common unit from parameters. One may pass to the full tame base for this check. At the center the label map identifies the marked $\mathbf F_p^2$ with a scalar copy of $\mathbf F_{p^2}$, carrying the chosen Cartan to multiplication. Thus the row of its two labels is an eigenrow for the Cartan. Under the diagonalizing linear substitution (16) exactly one of $\widetilde\alpha,\widetilde\beta$ vanishes, and the two orientations give opposite axes. The determinant is nonzero. In the reduced scaled Hasse coordinate $t$ the label derivatives are a common nonzero multiple of their $p$-th powers, by differentiating $Y+u_0tY^p+u_1Y^{p^2}=0$ from §1 of the first-jet proof. Hence the derivative row spans the opposite eigenspace. By (19), $V=\widetilde\alpha\widetilde\beta$ has nonzero derivative. The Hensel sections do give the indicated maps to this smooth chart: in the blowup coordinates (2)–(5) both original torsion coordinates divided by the uniformizer are units at the center, and their ratio reduces outside $\mathbf F_p$. Thus these coordinates and the needed reciprocal are regular on the completed disk. Passing through the Cartan quotient gives the stated local parameter. There is no extra ramification through the normalizer, which interchanges the two centers.

For each component $Z$ measure the vertical valuation $b_Z$ of the nonzero pulled-back differential as a rational section of the relative dualizing sheaf, in units of the thickness-one parameter on the cited Cartan model. In a further ramified base change of index $e$ divide all orders by $e$. Subtract the global minimum by constant scaling, so all $b_Z\ge0$. On $Z$ divide locally by a constant of exactly its vertical valuation and reduce at its generic point. This gives a nonzero meromorphic differential $\omega_Z$, regular off the nodes, with
$$
              \operatorname{ord}_{Z\cap Z'}(\omega_Z)+1
                                 \ \ge\ b_{Z'}-b_Z .              \tag{4}
$$
For clarity, in $xy=\varpi^e$ the dualizing generator is $dx/x=-dy/y$. After removing the vertical valuation on $Z$ with parameter $x$, the Laurent coefficient of $x^j$ has valuation at least zero, and at the other end valuation plus $ej$ is at least $e(b_{Z'}-b_Z)$. This follows by expanding regular series in $x,y$ after clearing constant denominators, or taking the two endpoint Gauss valuations. Indeed a constant denominator suffices by normality and absence of horizontal poles. Thus every surviving power on $Z$ has $j\ge b_{Z'}-b_Z$. This proves (4), also for poles. The same normality argument at an interior smooth point gives integral expansion after the indicated scaling; some coefficient there is a unit since the reduced differential is nonzero.

Put $b=\min_D b_D$ over the horizontal components. If $b>0$, take a vertical component with $b_{V_i}=0$. Summing (4) over its $p-1$ nodes and using (3) gives
$$
                    (p-1)(b-1)\le(p-1)(m-2).
$$
Hence $b\le m-1$, true also if $b=0$. On any minimizing $D$, (4) bounds the two pole orders by $1+b\le m$. Since the central coordinates are simple parameters, $b$ is exactly the minimum valuation seen in all the central power series, and the minimum of the two-center vanishing orders on the minimizing curves is $s-1$. This identifies the normalization even if the vertical components were strictly lower.

Consequently $2(s-1)\le 2m-2+2m$, so $s\le2m=p-1$. At equality the divisor on a minimizing $D$ must have order $p-2$ at both centers, order $-m$ at the two points over infinity, and no other support. This is exactly the divisor of
$$
                            V^{p-2}dV/U :
$$
$dV/U$ has order $m-1$ at each infinity and no other zeros or poles. Thus $\omega_D$ would be a constant multiple of this differential. But $p-2$ is odd, so this differential changes sign under $(U,V)\mapsto(-U,-V)$, whereas the pullback is invariant and the involution on the Cartan curve fixes the base constants. This proves $s\le p-2$.

## 2. The leading coefficient system

Suppose $2\le s\le p-2$. On the central disks let $c_s$ denote the reduction of the coefficient at $t^{s-1}dt$ in the common normalization. It is nonzero somewhere. Since **all** lower coefficients vanish in reduction, the coordinate rules of §1 of the first-jet theorem give weight $s(1-p)$ and deck eigenvalue $\zeta_3$. Indeed a frame change reduces to $t'=b^{1-p}t$, and the derivative contributes one of the $s$ factors. The prime-to-level isogeny with normalized frames still gives $t'=t$ in reduction. Hence $T_\ell c_s=\ell^{-1}\bar a_\ell(f_\theta)c_s$ with the modular-form convention of that theorem.

Write $g=\operatorname{AI}_M(\psi^3)(u/3)$ in weight four. This has partition eigenvalue $\zeta_3^{-1}$, coefficient one at $q^{1/3}$, and no noncuspidal zeros: the theta argument of §3 of the first-jet proof applies verbatim to exponent three, and the four cusp orders already account for its degree. Write $a_\ell(g)$ for the level-nine eigenvalue reduced modulo $p$. As computed there, $\bar a_\ell(f_\theta)=a_\ell(g)/\ell$ lies in $\mathbf F_p$.

For $s\le (p+1)/2$ put $r=s$ and $c'=c_s$. Otherwise put
$$
          r=p+1-s,\qquad c'=\mathcal B^{(s-1)(p-1)} c_s^p .
$$
Here $\mathcal B$ is the nonvanishing supersingular Hasse derivative of the first-jet theorem. In this latter case $r\ge3$, and $c'$ has weight $r(1-p)$ since $ps-r=(s-1)(p+1)$. By (3) of that theorem the extra power of $\mathcal B$ does not alter the eigenvalues; the Frobenius also preserves them. In both cases
$$
         F=\mathcal B^{r+1}c',\quad w=p+1+2r,\quad
             T_\ell F=\ell^{r-1} a_\ell(g) F,\qquad\ell\nmid3p .  \tag{5}
$$
This is a nonzero supersingular system of weight $w$ and one of the two nontrivial partition characters. In the only case $r=2$ its character is $\zeta_3$, opposite to that of $g$.

## 3. Excluding the small lifted weights

Use the two nontrivial partition lines **together** in each weight. Restriction of their weight-$w$ forms to supersingular values is onto, with kernel $\mathcal A$ times their weight-$(2r+2)$ forms: this follows from the Hasse exact sequence on $X(3)$ as before, now with $H^1(\mathcal L^{2r+2})=0$. All these forms are cuspidal. The commuting prime-to-$3p$ operators act by coefficient formula (6) of the first-jet theorem; commutation for distinct primes also follows directly from that formula. Multiplication by $\mathcal A$ respects them since it has expansion one and weight $p-1$.

Recall the theta operator $\Theta$ of weight increase $p+1$, with expansion $q\,d/dq$ (thus the multiplier on $q^{n/3}$ is $n/3$). For explicitness, in a local frame write $A$ for the framed Hasse function and on the ordinary locus take $a^{p-1}=A$. For a section $f$ of weight $k$, form $Aa^k d(f/a^k)$ and use inverse Kodaira–Spencer on the differential factor; the weight is $k+p+1$. In the frame its numerator is $A\,df+kf\,dA$, since $1/(p-1)=-1$ in the residue field. Thus it extends at supersingular points, and the Tate frame with $\mathrm{KS}(\eta^2)=dq/q$ gives the claimed expansion, allowing logarithmic differentials at cusps. In particular $\Theta$ preserves the partition character and commutes with multiplication by $\mathcal A$. At every supersingular point where $f$ is nonzero, $\Theta f$ is nonzero provided $p\nmid k$, by the simple Hasse zero.

Consider a simultaneous eigenform $f$ with the eigenvalues (5) at either of the two weights $w'=2r+2$ or $w'=w$. Its two character parts separately have these same eigenvalues: split primes preserve them and at inert primes the eigenvalue is zero with the components interchanged. Consider any nonzero part alone. Its coefficient at $q^{1/3}$ must be nonzero. Otherwise the recurrences at all primes $\ell\nmid3p$ force all coefficients of index prime to $p$ to vanish (indices divisible by three are absent). Its order would be at least $p$ at each of the four conjugate cusps, impossible since $w'\le2p+2<4p$. Thus only the character of $g$ is possible and we normalize this coefficient to one.

Set $G=3^{r-1}\Theta^{r-1}g$ of weight $W=4+(r-1)(p+1)$. This has the same leading coefficient, and the prime-to-$3p$ recurrences are the same as for $f$. Indeed the index multiplier is $n^{r-1}$, giving the extra factor $\ell^{r-1}$ on the eigenvalues and raising the weight in the second term by $2(r-1)$ modulo $p-1$. Consequently the expansions of $G$ and $f$ agree at every index not divisible by $p$. If $W-w'=j(p-1)>0$, this gives
$$
                         \Theta G=\mathcal A^j\Theta f
$$
by equality of weights and expansions, since the derivative kills the remaining terms. But the weights entering the successive theta operations on the left are $4+i(p+1)$ for $0\le i\le r-1\le(p-1)/2$. None is divisible by $p$. Thus the left side is nonzero at every supersingular point and the right side vanishes there.

For $w'=2r+2$ the difference is $(r-1)(p-1)>0$. Hence the kernel of restriction has no eigenvector with the required system. It follows that the nonzero eigenvector (5) lifts to an actual eigenvector in weight $w$, without a semisimplicity assumption. Indeed decompose the finite-dimensional module over the algebraically closed residue field into simultaneous generalized eigenspaces of its finite-dimensional commutative Hecke algebra. A nonzero generalized part for the system in the kernel would contain a common eigenvector by simultaneous triangularization. The generalized part of the source at this system therefore maps injectively, and it contains a preimage of (5); all eigenvector equations lift by injectivity.

If $r\ge3$, the difference for $w'=w$ is $(r-2)(p-1)>0$, again impossible. If $r=2$, the lifted eigenvector can only have the character of $g$, whereas (5) has its inverse, also impossible. This rules out the entire interval $2\le s\le p-2$ and proves (1). The implication (2) now follows from the inner-radius argument of the first-jet theorem.
