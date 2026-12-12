# A dihedral positive series for all signs over any actual field at three modulo four

Let $E/\mathbf Q$ be non-CM. Select attained nonsplit normalizer levels at distinct primes $p>37$ with product $P$, and put
$$
          V=\prod_{q\ge5,\ v_q(j(E)-1728)>0\ {\rm odd}}q .
$$
Let $B$ be the compositum of the actual rotation fields of these levels. Choose any selected coefficient $r\equiv3\bmod4$, with actual field $K$, character $\chi$ and absolute discriminant $D$. For $g\in\operatorname{Gal}(B/\mathbf Q)$ write $W(g)$ for the product of the levels whose fields are negative on $g$.

**Theorem (proved).** For every $g$ fixing $K$ one has
$$
                  W(g)^2\ll_\epsilon r V D^{-1/4}(2rV)^\epsilon.        \tag{1}
$$
This holds for arbitrary rational invariants including cubes. The cost uses the prime $r$ even if the attained depth there is large. There is no hypothesis on the number of signs or the poles. The constants may be ineffective.

## 1. The representation and the local costs

By [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) the residual image is the full normalizer, $K$ is unramified at $r$, and all the selected fields have conductor dividing $24V$. Take the projective Cartan character $\nu$ on $G_K$ of exact order $2^a$ for $2^a\Vert r+1$, obtained from the rotation group of order $r+1$ by projecting onto its full two-primary quotient and embedding that quotient into the circle. In particular $a\ge2$ and the conjugate of $\nu$ is its inverse. Use
$$
              A=1\oplus\chi\oplus\operatorname{Ind}_{G_K}^{G_\mathbf Q}\nu .
$$
The last summand is irreducible. On rotations with character value $z$ the eigenvalues of $A$ are $1,1,z,z^{-1}$. On reflections and on rotations with $z=-1$ they are $1,1,-1,-1$.
Hence at every undeleted prime the Euler series of $A$ has nonnegative coefficients. Indeed its logarithm has coefficients $\operatorname{tr}(A(g)^j)/j\ge0$. In the second case the series is $(1-x^2)^{-2}$. Thus **every** prime of odd multiplicity in the support has nonzero trace modulo $r$. A trace-zero invertible matrix in odd characteristic has nontrivial projective order two, and the rotation of order two maps to $-1$ under the full two-primary projection.

For a rational character $\psi$ of the selected signs let $f_1,f_2$ be the conductors of $\psi,\chi\psi$, and $F$ the absolute analytic finite conductor of $\operatorname{Ind}\nu\otimes\psi$, including $D$. Then
$$
             D\le f_1 f_2,\qquad f_1 f_2 F\ll (rV)^2 .                \tag{2}
$$
The first assertion follows by multiplying the characters. For $q\ge5$ different from $r$, projective inertia at a true pole is trivial since the unipotent part has order dividing $r$ and the normalizer order is prime to $r$. At a potentially good prime the projective order-three part dies in this quotient. The only possible remaining nontrivial image comes from an automorphism of order four, exactly at $q\mid V$ by the tame inertia calculation of [the octahedral theorem, §2](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md). Its projective image has order two, so the two eigenspaces have dimension two each, unchanged as a pair by any quadratic twist. At $r$ inertia is in the Cartan, with wild part trivial. If $r\nmid V$, the first two twisted summands are unramified and the exponent is at most two. If $r\mid V$ we allow four. At two and three the quadratic conductors are bounded. Over each of the finitely many local quadratic algebras the restriction of $\nu$ to units has bounded order by the good-fibre automorphism bound $24$ or projective triviality at a pole. The local units modulo any fixed power subgroup have finite order and that subgroup is open, proving the bounded conductor assertion there by the induction formula. This proves (2).

## 2. Saving on both rational factors

Fix $g$ as in (1). Keep only the levels contributing to $W=W(g)$ and the level at $r$, using just exponent one there. Replace $B$ by the corresponding subfield and restrict $g$. Write $Z=2rVW$ and delete the Euler factors at primes dividing $6Z$, indicated by a star. Let $a(n)$ denote the coefficients of the deleted series of $A$, so $0\le a(n)\le\tau_4(n)$.

For fixed small $\delta>0$ put
$$
                    X=rV D^{-1/4} Z^\delta .
$$
For a fixed nonnegative smooth weight $w$ compactly supported in $(1/2,1)$ of integral one we claim
$$
   \sum_n a(n)\psi(n)w(n/X)
          =\mathbf1_{\psi\in\{1,\chi\}} X R+O_\delta(X Z^{-c})          \tag{3}
$$
for some $c=c(\delta)>0$, with $R=\operatorname{Res}_{s=1} L^*(s,A)$. Indeed the three factors are
$$
        L^*(s,\psi),\quad L^*(s,\psi\chi),\quad
                         L_K^*(s,\nu(\psi\circ N_{K/\mathbf Q})).
$$
The last is always nonprincipal. Use thresholds
$$
       Y_i=f_i^{1/4}Z^{\delta/8}\quad(i=1,2),\qquad
       Y_3=F^{1/2}Z^{\delta/8}.
$$
Their product is $\ll rV(f_1f_2)^{-1/4}Z^{3\delta/8}\ll XZ^{-5\delta/8}$.

Here are the short-sum details. For each nonprincipal rational variable an initial sum to $Y\ge Y_i/2$ saves a fixed power of $Z$ against $Y$, by the cube-free Burgess bound with deletion as in [the four-character proof, (4)](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). The dyadic conductor is handled by progressions modulo eight. For the last variable the corresponding **smooth** sum with weight $u(m/Y)$ on $[1/2,2]$ has the same saving for $Y\ge Y_3/2$, uniformly for weights in bounded smooth families. Indeed on $\Re s=1/2$ the imprimitive function is
$$
              \ll_\epsilon F^{1/4+\epsilon}Z^{o(1)}(2+|\Im s|)^C .
$$
This is the degree-two Hecke functional equation and convexity as in §2 of the octahedral theorem, with bounded archimedean types and each removed reciprocal factor bounded by four. Mellin inversion proves the smooth estimate. Partial summation in the rational variables gives the same smooth version. In each case a smooth cutoff equal to one through $Y_i$ and zero above $2Y_i$, applied to the series at one, gives the deleted value at one up to a power saving in $Z$. For the tail use a smooth dyadic partition and the same estimates through $Z^{10}$ and then convexity with Mellin inversion for a convergent geometric bound.

Expand the convolution with one smooth short cutoff and its complement for each nonprincipal factor. In any term with a long variable, fix the others, partition the long variable smoothly into dyadic ranges and sum it last. Its weight including $w$ has uniformly bounded rescaled derivatives on each such block. The saving survives after summing over the other variables by the divisor bounds and harmonic summation. With all variables short and no principal factor the product cannot enter the support for large $Z$. When one variable is principal, the two short variables have product $u\ll XZ^{-5\delta/8}$ and the remaining sum is
$$
                  \frac Xu\frac{\varphi(6Z)}{6Z}+O_w(2^{\omega(6Z)}).
$$
The total error saves a power by the same short-box bound and the divisor bound. The cutoff evaluations at one give the main term of (3), since twisting $A$ by $\chi$ leaves it isomorphic to itself.

## 3. The residue and the sign projection

We have $R\gg_\epsilon Z^{-\epsilon}$ for every fixed $\epsilon>0$. Use Siegel's lower bound for $L(1,\chi)$ as in the four-character proof. To see uniformity of the remaining factor even as $2^a$ grows, for $\sigma>1$ use
$$
      1\le\zeta_K(\sigma)^3\,|L_K(\sigma,\nu)|^4
                                    |L_K(\sigma,\nu^2)|.
$$
This follows on prime powers from $3+4\cos t+\cos(2t)\ge0$, including the ramified inequalities by omission of the ramified character terms. Both characters are nonprincipal, with conductors including $D$ polynomial in $Z$. Their functions and first derivatives on $[1,2]$ are $\ll_\beta Z^\beta$ for every $\beta>0$ by convexity near one and Cauchy's estimate. At $\sigma=1+Z^{-b}$ with small fixed $b>0$ one has $\zeta_K(\sigma)\ll_\beta Z^{b+\beta}$ using the nonprincipal Dirichlet factor. Hence $|L_K(\sigma,\nu)|\gg_\beta Z^{-3b/4-\beta}$ and its change to one is $O_\beta(Z^{-b+\beta})$. Choose $\beta<b/10$ and then allow arbitrarily small $b$. The value at one is positive by conjugation symmetry and continuity from the right. Deletions cost at most $Z^{o(1)}$ in the reciprocal bound.

Project (3) onto $g$ by orthogonality. The number of characters is at most $2^{\omega(6V)+2}=Z^{o(1)}$. Since $\chi(g)=1$, both main terms add, giving weight $\gg_\epsilon XZ^{-\epsilon}$ for arbitrarily small fixed $\epsilon>0$.

To control poles uniformly, use the product $rW$ of the retained levels. Every pole $q$ satisfies $q\equiv\pm1$ at each level by the primitive Tate-line argument of the four-character proof, so $q\ge\sqrt{rW}$ and at most $2^{\omega(rW)}$ classes occur. Assume $W^2>rVD^{-1/4}$, else (1) is immediate. Since $D\le24V$, this gives $V\ll W^{8/3}$, so $rW$ is at least a fixed positive power of $Z$. The reciprocal sum of these pole candidates up to $X$ is
$$
       \ll 2^{\omega(rW)}((rW)^{-1/2}+(rW)^{-1}\log(2X)).
$$
By the divisor bound deleting their multiples therefore leaves positive weight for large $Z$.

Take a remaining integer $n$. For each odd-multiplicity prime divisor $q$, the nonzero residual trace from §1 gives a nonzero true integral trace on one degree-one good model as in §3 of the octahedral theorem. At every selected field negative on the Frobenius at $q$, that trace is divisible by the full corresponding retained level. Every field negative on $g$ occurs at least once. Hence
$$
                        W^2\le 4^{\omega(n)}n\ll X Z^{o(1)} .
$$
Absorb the arbitrarily small power of $W$ by choosing $\delta$ sufficiently small in terms of $\epsilon$, using $rVD^{-1/4}\ll rV$. This proves (1).
