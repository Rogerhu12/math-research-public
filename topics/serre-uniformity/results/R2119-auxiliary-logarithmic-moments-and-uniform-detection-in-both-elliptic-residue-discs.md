# Auxiliary logarithmic moments and uniform detection in both elliptic residue discs

**Proved.** Let $p>37$ and let $r$ be any prime with $r\not\equiv0,\pm1\bmod p$. For an elliptic curve with potentially good reduction at $p$ write
$$
          u_C=u_r(E,C),\qquad u_r(\tau)=r^{12}\Delta(r\tau)/\Delta(\tau),
                    \qquad C\subset E[r]\text{ a line}.
$$
Use a field containing the marked values, unramified at $p$ or with absolute ramification index at most six there. In particular, for $E/\mathbf Q$ the projective $r$-division field has this property at $p$ for potentially good $E$, since $p>3$ and tame inertia on a good model acts through its special-fibre automorphisms.

1. In each residue disc $j\not\equiv0,1728\bmod p$ over an unramified base, simultaneous triviality of all $[u_C/u_{C'}]$ modulo local $p$-th powers is possible at **at most one lift of the invariant modulo $p^2$**. This includes the nonspecial supersingular discs.
2. For $j_0=0,1728$ put $e=3,2$ respectively. If $0<v_p(j-j_0)\le e$ for $j\in\mathbf Q_p$ then at least one ratio class is nonzero, without a Wieferich condition.
3. Suppose $j\equiv j_0\bmod p$ and $r$ splits or ramifies in the corresponding CM field $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$. If $v_p(r^{p-1}-1)=1$, some ratio class is nonzero at **every** depth. In particular all primes $r\equiv1\bmod12$ satisfying the two displayed prime conditions detect a nonzero actual ratio throughout both discs. No archimedean or denominator height bound is needed.

The assertions concern the ratio classes themselves. If in addition the actual auxiliary image is full and $37<r<p/2$, the nonzero class gives the standard component as in
[the common fundamental quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md).
Here the simultaneous non-Wieferich condition in assertion 3 supplies the uniqueness of the characteristic-zero quotient.

## 1. Three exact moments on the moduli stack

Identify logarithmic differentials with weight-two forms by Kodaira–Spencer, normalized by $dq/q$ at the Tate cusp, and put $L_C=\operatorname{KS}^{-1}(d\log u_C)$. Away from $r$ these are regular sections on the smooth marked moduli stack since the $u_C$ are units there. We claim
$$
 \begin{split}
       \prod_C u_C &=(-1)^{r-1}r^{12},\qquad \sum_C L_C=0,\\
       \sum_C L_C^2&=(r-1)^2(1+1/r)E_4,\\
       \sum_C L_C^3&=(r-1)^3(1-1/r^2)E_6.                       \tag{1}
 \end{split}
$$
Here $E_4,E_6$ are normalized to constant term one.

Indeed the unit for the canonical line has leading term $r^{12}q^{r-1}$. For the other $r$ lines the values are $\Delta((\tau+a)/r)/\Delta(\tau)$, $0\le a<r$, with leading terms $\zeta_r^a q^{1/r-1}$. Their product has leading constant $(-1)^{r-1}r^{12}$. The possible minus sign for $r=2$ has trivial class modulo odd powers. The product is invariant of level one, has no zero or pole anywhere on the compact curve, and so equals this constant. Its logarithmic derivative gives the linear identity.

The higher sums are level-one modular forms, holomorphic also at the cusp by the expansions. The spaces in weights four and six are one-dimensional in characteristic zero. Their constant terms are $(r-1)^k+r(1/r-1)^k$ for $k=2,3$, giving precisely (1). The identities hold on the integral smooth stack at $p$ by extension from characteristic zero, since $r$ and six are invertible there and the line cover is finite étale. One can equivalently pull back to a prime-to-$p$ fine level before forming the sums.

The two multipliers are units by hypothesis and $E_4,E_6$ cannot vanish simultaneously on a smooth elliptic curve by the discriminant identity. At least one $L_C$ is nonzero on every geometric special fibre. Since the sum is zero and $r+1$ is a unit, they cannot all be equal. In particular some $d\log(u_C/u_{C'})$ spans the cotangent line at every point of the smooth stack. The argument is uniform even for arbitrarily large $r$.

## 2. The lift condition away from the elliptic invariants

After a finite unramified extension choose a good model over the unramified disc with the specified invariant and mark all its $r$-lines. This is possible away from $0,1728$ because $j$ is a local parameter and the only stabilizer $\{\pm1\}$ acts trivially on all lines. For instance the model with coefficients $-3j/(j-1728)$ and $-2j/(j-1728)$ has unit discriminant there. Twisting does not change the values.

If two lifts with the same reduction give only trivial ratio classes, compare the same pair of lifted lines whose logarithmic derivative is a unit. Its two values have the same residue. The quotient of these values is a $p$-th power in the common unramified field: triviality descends from any further extension of ramification index prime to $p$ after enlarging the unramified field to include its residue extension, by the norm. A principal unit in that unramified field that is a $p$-th power is one modulo $p^2$. The unit derivative implies that the valuation of the difference of the two invariants equals that of the difference of the two ratio values. This proves assertion 1.

## 3. The first depths of an elliptic disc

Work at the center on a marked smooth deformation disc over an unramified extension. At $0$ take the equation $y^2=x^3+t x+1$, and at $1728$ take $y^2=x^3+x+t$. In each case
$$
                     j-j_0=t^e\ \text{times a unit}.
$$
The generator $\delta$ of the effective stabilizer of the center acts on $t$ by a primitive $e$-th root, and permutes the lifted $r$-lines by transport. These statements follow by scaling $x,y$ by the appropriate fourth or sixth roots. At the center $u_{\delta C}=u_C$, and the two logarithmic derivatives differ by multiplication by a primitive $e$-th root. By (1) choose $C$ with nonzero derivative. The function
$$
                             V(t)=u_C(t)/u_{\delta C}(t)
$$
then has $V(0)=1$ and unit derivative. Hence $v_p(V(t)-1)=v_p(t)$ for every noncentral point of that disc.

For $j\in\mathbf Q_p$ one can take $t$ in an extension of ramification index at most $e$ of an unramified field by the displayed equations. Over that field the marking lifts by étaleness. In comparing with the initial field of the values one can enlarge the unramified field and take the tame compositum, of ramification index at most $6e<p-1$. In such a field a $p$-th root of a unit of residue one itself reduces to one. The binomial expansion gives $v_p(v^p-1)=1+v_p(v-1)>1$ for such a root $v\ne1$. This is impossible for $V(t)$ if $0<v_p(j-j_0)\le e$. This proves assertion 2.

## 4. Horizontal kernels at arbitrary depth

It remains to treat $v_p(j-j_0)\ge2$ under the splitting or ramification hypothesis, including the center itself. The CM order at the center is maximal of class number one. A split prime has two horizontal lines, the kernels of endomorphisms $\pi,\bar\pi$ of norm $r$. At a ramified prime take its unique horizontal line twice. Put $U=u_{\ker\pi}u_{\ker\bar\pi}$, lifting both lines on the deformation disc. Each is fixed by the effective stabilizer at the center. Consequently the product is invariant under its action on the disc and is an integral series in $t^e$, equivalently in $j-j_0$. The equivalence follows from the unit linear term of the resulting series for $j-j_0$ in $t^e$.

For an isogeny to the same CM equation whose differential multiplier is $\pi$, the discriminant ratio defining $u_C$ is $\pi^{12}$. This follows by comparing the target invariant differential with the one whose pullback is the source differential, or by the canonical line calculation on the analytic uniformization. Multiplying the two horizontal values gives $U(0)=r^{12}$. Therefore
$$
                              U/r^{12}\equiv1\bmod p^2
$$
in an unramified field. This is a $p$-th power by the logarithm. If all ratios are trivial, writing classes additively in the common field gives a single class $b=[u_C]$ for all lines. By (1) and the horizontal product,
$$
                         (r+1)b=12[r],\qquad 2b=12[r].
$$
Their difference forces $b=0$, so $[r]=0$. This is impossible since $v_p(r^{p-1}-1)=1$. Indeed $r$ is not a $p$-th power even after unramified extension, as seen by the principal unit $r^{p-1}$, and descent by the norm preserves this obstruction through the tame extension. This proves assertion 3.

These local tests leave a possible common lift in general supersingular discs. They do not control the free ranks of the detected quotients.
