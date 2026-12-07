# R1293. A uniform bound at every split prime of the native quaternion divisor

The argument uses the original finite toric weight and norm-one product in [R1292](R1292-the-two-toric-packets-and-one-algebraic-logarithm-on-all-native-quaternion-spheres.md). The [source note](../notes/2026-12-07-a-uniform-split-prime-bound-for-the-full-quaternion-divisor.md) contains the same proof.


Let $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathcal O_K$. Use the fixed rational weight $d(a,b)$ and fixed integer $H$ in the [oriented sphere formula](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md). This weight comes from the original cubic torus character $\eta$ for $A:y^2=x^3-72$. The bad places of its tame level are fixed. Choose $C$ divisible by those places and by $6H$. For $M$ a product of powers of inert primes prime to $C$, let
$$
 U^\star(M^2)=
 \prod_{\substack{Na+Nb=M^2\\ (a,b)\not\equiv(0,0)\bmod q\ (q\mid M)}}
   \left(\frac{a\bar b}{\bar a b}\right)^{H d(a,b)} .
$$
Here $a,b\in\mathcal O$. Assume $M>1$. No pair in this product is on an axis: for any $q\mid M$, inertness implies that if $q$ divides one coordinate then it divides both. Fix one prime $\varpi$ over each rational split prime $\ell\nmid C$. Then for every $\epsilon>0$,
$$
 |v_\varpi U^\star(M^2)|
 \ll_{C,d,\epsilon} M^\epsilon\min\{M,M^2/\ell\}.                    \tag{1}
$$
For any $0<\alpha<1$, the sum of $|v_\varpi U^\star|\log\ell$ over $\ell\le M^\alpha$ away from $C$ is $O_{C,d,\epsilon}(M^{1+\alpha+\epsilon})$. The other split primes can extend up to $M^2$, and their contribution to the height is retained.

## The valuation as a sum of cusp coefficients

Extend the old function on integral quaternion pairs by zero when its reduced norm is a nonunit at an old level prime. This does not affect the indices used here. All these tests are periodic modulo a fixed integer $C_0$ supported on the old primes. Put $L=\ell^k$. The $k$th term of $v_\varpi/H$ from the first coordinate is the coefficient at $M^2$ of the series
$$
 F_{\ell,k}(z)=\sum_{s,b\in\mathcal O}
   \big(d(\varpi^k s,b)-d(\bar\varpi^k s,b)\big)
   e^{2\pi i z(LN s+N b)}                                               \tag{2}
$$
with primitivity imposed. The second coordinate contributes the negative of the corresponding formula with the coordinates interchanged. These identities count once for each of the first $v_\varpi$ powers dividing the marked coordinate. In (2), the axis $s=0$ cancels identically. A nonzero contribution on $b=0$ would require $\ell\mid M$, which is impossible. The same statements hold at each $(M/e)^2$ below, including the possible index one. Thus the unrestricted theta series can be used before removing the imprimitive pairs.

Choose a unit $u\in\mathcal O_{K_3}^\times$ on which $\eta$ is nontrivial, and take $t=u/\bar u$ at $3$ and $1$ elsewhere. Such $u$ exists because $K(\sqrt[3]{3})/K$ is a nontrivial cubic ray extension ramified only at $3$, and $K$ has class number one. Then $\eta(t)=\eta(u)^2\ne1$. Right multiplication by $t$ transports $(s,b)$ to $(s t,b\bar t)$ on the old residue space. The original toric average transforms by $\eta(t)^{-1}$ and the coefficient-conjugate average by $\eta(t)$. Both characters are nontrivial. Zero extension on the complement of old units is stable under this rotation. The operation commutes with scaling either coordinate by $\varpi^k$ or $\bar\varpi^k$.

On the finite residue space choose eigenbases for multiplication by $t$ on each coordinate. Expanding the products in (2) gives a bounded finite sum of terms
$$
 f(Lz)g(z),\qquad
 f(z)=\sum_{s\in\mathcal O}v(s)e^{2\pi izNs},\quad
 g(z)=\sum_{b\in\mathcal O}w(b)e^{2\pi izNb}.                            \tag{3}
$$
The vectors are drawn from fixed finite-dimensional spaces, and their coefficients are bounded independently of $\ell,k$: the substitutions permute the old residue classes. At least one of $v,w$ has a nontrivial character under the indicated isometry. Its binary theta series is cuspidal at every cusp. Indeed it is a contraction of the usual vector of coset thetas of $C_0\mathcal O$. Multiplication by the specified local unit at $3$ and by $1$ elsewhere gives an isometry of its finite quadratic module fixing zero. It commutes with the finite Fourier transform and with multiplication by the quadratic exponential, hence with the whole Weil representation. At each cusp, the constant coefficient extracts the zero component after such a transformation and vanishes on the nontrivial eigenspace.

The weight-one forms in (3) all have one fixed level $\Gamma_1(N_0)$ supported on the primes in $C$. In fact the even binary lattice yields the trivial action of $\Gamma(N_0)$ for its fixed level, and all exponents in (3) are integral, giving invariance under translation by one. These generate $\Gamma_1(N_0)$ modulo $\Gamma(N_0)$. Only the argument of one binary form is changed to $Lz$. No characteristic vector of a growing discriminant group is used. [Scheithauer, introduction and Proposition 4.3](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf).

## An unnormalized Petersson bound independent of the prime power

The product (3) is a cusp form of weight two on
$$
 \Gamma_L=\Gamma_1(N_0)\cap\Gamma_0(N_0 L).
$$
For $g_0=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\Gamma_L$, conjugation by $\operatorname{diag}(L,1)$ gives integral entries $a,Lb,c/L,d$ and a matrix in $\Gamma_1(N_0)$. Both $\Gamma_L$ and this conjugate are subgroups of $\mathrm{SL}_2(\mathbf Z)$ of the same hyperbolic covolume. For the prime power $L=\ell^k$, their index is $O_{N_0}(L)$, since $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]=L(1+\ell^{-1})$ and $\ell\nmid N_0$.

Set $Y(z)=\max_{\gamma\in\mathrm{SL}_2(\mathbf Z)}\operatorname{Im}(\gamma z)$. One has $Y(z)/L\le Y(Lz)\le L Y(z)$. For the first inequality use the denominator pair $(c,Ld)$ for $Lz$ when $(c,d)$ realizes $Y(z)$, then divide by its common factor. For the other inequality use $(Lc,d)$ at $z$ when $(c,d)$ realizes $Y(Lz)$. For any of the fixed weight-one forms $h$,
$$
 y|h(z)|^2\ll Y(z),\qquad y|h(z)|^2\ll e^{-cY(z)}\quad(h\ {\rm cuspidal}).
$$
These follow by considering the finitely many slash translates on the standard fundamental domain, using exponential decay at every cusp in the latter case. The constants can be chosen for the finite family in (3).

If $f$ is cuspidal, $y^2|f(Lz)g(z)|^2\ll L^{-1}Y(z)e^{-cY(z)/L}$. With $g$ cuspidal the same estimate uses $Y(Lz)$ instead. In the latter case change variables to $Lz$ in hyperbolic area and use the integral conjugate of $\Gamma_L$ just described. Over a standard $\mathrm{SL}_2(\mathbf Z)$ fundamental domain the integral of $Y e^{-cY/L}$ is $O(\log(2L))$: near the cusp it is bounded by $\int_1^\infty e^{-cy/L}dy/y$. The index cancels the prefactor $L^{-1}$ in both cases. Consequently, for the Petersson norm with **no** division by the index,
$$
      \|F_{\ell,k}\|_{\Gamma_L}\ll_{C,d}\sqrt{\log(2L)}.                   \tag{4}
$$

For $(n,N_0L)=1$, the good Hecke operator $T_n$ on this space has norm at most $\tau(n)\sqrt n$. Indeed it is the restriction from $\Gamma_1(N_0L)$ to the fixed diamond subspace for $\Gamma_L$. The two Petersson norms on this subspace differ by one scalar. Good Hecke acts normally, and on each old copy of a newform its eigenvalues satisfy the weight-two Ramanujan bound and the usual prime-power recurrence. [Deligne, Theorem 8.2](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf).

The $q^1$ functional has operator norm bounded absolutely in the unnormalized Petersson norm. The width-one cusp strip $0<x<1$, $y>1$ injects up to its boundary into the quotient of every $\Gamma_L$, and horizontal Fourier orthogonality bounds its first coefficient by a fixed multiple of the integral norm there. Since $[q^1]T_n h=[q^n]h$, (4) now gives
$$
          |[q^n]F_{\ell,k}|\ll_{C,d}\tau(n)\sqrt{n\log(2L)}.             \tag{5}
$$

## Restoring every primitive contribution

For $e\mid\operatorname{rad}(M)$, simultaneous divisibility by $e$ in the scaled pair in (2) is equivalent to simultaneous divisibility by $e$ in $(s,b)$, since $(e,\ell)=1$. Simultaneous multiplication by $e$ acts on the old test by its rational central character, which is trivial. Thus exact inclusion-exclusion replaces the primitive coefficient by
$$
   \sum_{e\mid\operatorname{rad}(M)}\mu(e)[q^{(M/e)^2}]F_{\ell,k}.
$$
Every one of these indices is prime to $N_0L$. The sum of (5) over $e$ is $O_{C,d,\epsilon}(M^{1+\epsilon}\sqrt{\log(2L)})$. There are at most $2\log M/\log\ell$ nonempty multiplicities. This proves the first bound in (1), after absorbing powers of $\log(2M)$ into $M^\epsilon$.

For the second bound count the primitive coefficient directly. There are $O(M^2/L)$ nonzero $s$ with $Ns\le M^2/L$ when $L\le M^2$. Each remaining positive integer has at most $6\tau(M^2-LNs)$ representations as $Nb$; the case of zero was excluded above. Summing the geometric series over $k$ gives the claimed cap. The asserted small-prime height bound follows on summing (1). At the remaining primes the cap only gives the upper bound obtained by the sum of $M^{2+\epsilon}\log(\ell)/\ell$ up to $M^2$. In particular (1) does not force $U^\star(M^2)^{p+1}\not\equiv1\bmod p^{2r_p}$ at a study prime.
