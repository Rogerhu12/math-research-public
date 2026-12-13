# The genuine first digit on the whole old pole space is an affine function of the CM trace on each Frobenius class

On $E:y^2=x^3+225$ let $f=90$ and take $h\in K(E)$ regular at $O$, with at most simple poles on the primitive old $f$-division. Write $L_p(h)=[z^{p-1}]h(Z(z))$ for the flat coefficient at $O$ of the actual function, $dz=dx/(2y)$, and let $p=\mathfrak p\bar{\mathfrak p}$ be sufficiently large and split. Put $s=\operatorname{Frob}_{\mathfrak p}\in\Gamma=\operatorname{Gal}(K(E[f])/K)$ with arithmetic Frobenius convention. Define
$$
        c(h)=f^{-2}\sum_{T\in E[f]}h(Z+T).
$$
It is a constant in $K$. Write $h_s^0\,dz$ for the differential with simple old poles, residue at $P$ equal to the residue of $h\,dz$ at $s^{-1}P$, and $c(h_s^0)=0$. Then in the residue field of $\mathfrak p$,
$$
            L_p(h)=h_s^0(O)+a_p\big(c(h)-h(O)\big),\qquad
            a_p=p+1-\#E(\mathbf F_p).                                \tag{1}
$$
Thus on the [fixed integral old pole space](2026-12-13-a-fixed-integral-vector-on-the-old-pole-orbit-simultaneously-preserves-the-marked-digits-and-the-dominant-complex-residue-of-every-bounded-source.md) each Frobenius class contributes one fixed affine line of genuine first-digit rows.

If $c(h)\ne h(O)$, the number of marked split primes of norm at most $X$ at which this digit is zero is $O_h(\sqrt X)$, including all classes of $\Gamma$. If $c(h)=h(O)$, outside finitely many primes the digit vanishes exactly on the classes $s$ with $h_s^0(O)=0$. Their relative density among marked split primes is the fraction of such elements of $\Gamma$. This gives a finite characteristic-zero classification of all fixed sources whose first digit vanishes for almost all marked split primes.

## The old differential and Cartier

All poles of the sum defining $c(h)$ occur at old points. At each such point the residue of its product with $dz$ is the sum of all residues of $h\,dz$, hence zero. Since the poles were simple the sum is constant. The permuted residues likewise sum to zero, so a differential having them exists by Riemann–Roch. Subtraction of its translation mean makes it unique. The old Galois group is abelian by CM. Its action commutes with $s$ and the original residues are equivariant, so uniqueness descends $h_s^0$ to $K$.

On the special fiber Cartier takes the residue at a fixed geometric point to its inverse $p$-power. The Frobenius action on reductions of the old labels is $s$, hence the new residue at $P$ is the old residue at $s^{-1}P$. Cartier commutes with translations and preserves simple poles. It follows that
$$
               C(h\,dz)=(h_s^0+a_pc(h))\,dz
$$
on that fiber: the holomorphic difference is determined by its translation mean, and $C(dz)=a_p dz$ over $\mathbf F_p$. This extends the [Cartier and integral ghost laws on the specific original and conjugate residue characters](2026-12-13-the-conjugate-old-residues-recover-the-untranslated-quadratic-detector-at-inert-study-primes-and-the-complete-torsion-table-obeys-integral-ghost-congruences.md).

For the passage to the flat coefficient put $w=x^{-1/2}$, $dz=g(w)dw$, $z=wF(w)$ with $F_j=g_j/(j+1)$. One has $L_p(h)=[w^{p-1}]hgF^{-p}$. All coefficients of $F$ below degree $p-1$ are integral and $pF_{p-1}=g_{p-1}$. Thus the correction from $F^{-p}$ modulo $\mathfrak p$ is exactly $-h(O)g_{p-1}$; this follows by removing the top coefficient, after which the $p$th power of the remaining integral unit is constant through degree $p-1$ in characteristic $p$. The coefficient $[w^{p-1}]hg$ is the $p$th power of the Cartier value at $O$, and $g_{p-1}\equiv a_p$. The values at $O$ are in the base residue field. This gives (1), including the $h(O)$ term.

## Counting the exceptional study places

Fix $s$ and write $b=h_s^0(O)$ and $c=c(h)-h(O)$, clearing fixed denominators. If $c\ne0$, choose the marked CM generator $\pi=\psi(\mathfrak p)$, so $a_p=\pi+\bar\pi$ and $|\pi|=\sqrt p$. A zero of (1) gives $b+c\bar\pi=u\pi$ with $u\in\mathcal O_K$ in a bounded complex disk independent of $p$. For each of these finitely many $u$, the equation in the complex variable $\pi$ is real-linear and has at most a real line of solutions, because $c\ne0$. Its intersection with the lattice $\mathcal O_K$ in a disk of radius $\sqrt X$ has $O_h(1+\sqrt X)$ points. If $c=0$, a nonzero fixed $b$ can vanish modulo only finitely many primes, and $b=0$ gives the asserted whole Frobenius class. Apply Chebotarev over $K$; prime ideals of residue degree two over $\mathbf Q$ have zero density there.

For the original $G$, both $c(G)$ and $G(O)$ vanish. Its old residues lie in $K$, hence their permutation by every actual $s$ fixes them. Thus $G_s^0=G$ and (1) vanishes for every such $p$, as required by its genuine rank bound. Controlling the higher digits on this joint kernel remains necessary for the ordinary finiteness test.
