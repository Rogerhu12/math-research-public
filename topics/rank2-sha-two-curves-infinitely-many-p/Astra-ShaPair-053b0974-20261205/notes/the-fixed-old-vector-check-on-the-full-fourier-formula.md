# A fixed old-vector check on the exact Fourier formula

This is a proved limitation of one proposed inference. It does not modify either original input in the finiteness problem.

Use the notation of [the original full-tower Fourier formula](../results/R102-supplement-the-original-weight-two-chirps-and-exact-tower-fourier-relation.md). Fix a positive odd integer $v>1$ prime to the fixed old data. For either original $j=j_d$ put
$$
 \widetilde j(z)=j(v^2z)-2j(vz)+j(z),\qquad \widetilde F=v^2F.
$$
For every odd $M$ prime to $vF$, changing variables in the symplectic transform gives
$$
 \mathcal F_M(j(a\,\cdot))(S)=
 \left(\frac{-1}{M}\right)j\big([aF(1+i)]^{-1}S\big)
 \quad(a=v^h).
$$
Since the coefficients $1,-2,1$ are symmetric, it follows exactly that
$$
 \mathcal F_M\widetilde j(S)=
 \left(\frac{-1}{M}\right)\widetilde j\big([\widetilde F(1+i)]^{-1}S\big).
$$
Thus this fixed old vector has the same Fourier sign and the same form of self-duality, with a fixed rescaling of the old conductor.

The original $j$ has order four at the origin with nonzero coefficient $c_4$. The fourth coefficient of $\widetilde j$ is $c_4(v^4-1)^2$. It is again a unit at all sufficiently large good primes. Hence every nonzero torsion cell of $\widetilde j$ has exactly the primitive-frequency valuation in the full Fourier formula. In particular none of those individual values is zero.

For an exact chirp sum write
$$
 C_{F,j}(a)=\sum_{T\in E[M]}j(T)\operatorname{cs}(q_M(T)^{aF^2}),
 \qquad \tau_b C(a)=C(ab).
$$
Changing variables $T\mapsto v^hT$, and using $q_M(v^hT)=q_M(T)^{v^{2h}}$, gives
$$
 C_{\widetilde F,\widetilde j}(a)
   =C_{F,j}(a)-2C_{F,j}(av^2)+C_{F,j}(av^4)
   =(1-\tau_{v^2})^2 C_{F,j}(a). 
$$
The full tame trace preserves this equality. On its original cyclotomic group ring $\tau_{v^2}$ becomes multiplication by a group element, so $(1-\tau_{v^2})^2$ belongs to the square of the augmentation ideal. The exact signed factorization at every layer commutes with this operator and passes to the signed limit. The original rank-two signed series already have order at least two. Therefore the transformed signed series have order at least four, and both of their quadratic coefficients are exactly zero for every eligible $p$. The fixed scalar caused by the change from $F$ to $\widetilde F$ has no bearing on this vanishing.

This example uses an old vector, not the specified normalized newvector. It proves that Fourier self-duality, common geometric origin, nonzero torsion cells, and their exact valuations alone cannot establish nonvanishing of the original weighted signed limit. Any successful argument from the transform must retain an additional property of the original newvector.
