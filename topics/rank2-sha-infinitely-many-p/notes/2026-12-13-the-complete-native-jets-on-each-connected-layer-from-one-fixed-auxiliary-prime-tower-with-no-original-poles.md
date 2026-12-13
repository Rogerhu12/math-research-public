# The complete native jets on each connected layer from one fixed auxiliary prime tower with no original poles

Let $G$ be the genuine conductor-ninety rational source on $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $t=-x/y$. Fix a prime ideal $(\lambda)$ prime to $90$ admitting a generator $\lambda\equiv1\bmod90$. One can use a single sequence of functions over $K$ with poles only on $E[2\lambda^\infty]$ to read every finite connected ordinary layer of the original source, on one positive-density set of marked ordinary primes simultaneously. For each chosen order $r\ge1$ all the approximating functions have pole orders bounded independently of the auxiliary depth. At every point of $E[\pi^b]$, including $O$, the first $r$ Taylor coefficients eventually agree **in characteristic zero** with those of $G$. On the same layers the integral Amice difference belongs to
$$
                  \big((1+u)^{p^b}-1\big)^r\mathcal O[[u]].             \tag{1}
$$
In particular $r=2$ preserves the whole actual positive-weight-one reading for every character locally constant modulo $p^b$. For every integral $p$-adic weight the difference of the corresponding Mellin values has valuation at least $br$. The construction deletes every original old pole. Its estimates alone do not show that the preserved central derivative is nonzero.

## The global functions

Write $\mathcal P$ for the set of old primitive poles of $G$. The function $w=1/y^2$ has poles only at the three nonzero two-torsion points, vanishes to order six at $O$, and is finite and nonzero at every member of $\mathcal P$. The fixed rational function
$$
                 J(X)=1-\prod_{P\in\mathcal P/\mu_6}
                                  (1-w(X)/w(P))
$$
satisfies $J(O)=0$ and $J(P)=1$ on all of $\mathcal P$. Its coefficients are rational over the base since $w$ is invariant under the six units and the set of orbits is Galois stable. In particular $J/t$ is an integral formal germ at $O$ away from a fixed finite set of primes. For $0\ne n\in\mathcal O_K$, $n\equiv1\bmod90$, define
$$
 Y_n(X)=\frac{t([n]X)}{t(X)},\qquad
 H_{n,r}(X)=G(X)\left[1-\left(\frac{J(X)(Y_n(X)+1)}{2}\right)^r\right]. \tag{2}
$$
The zeros of $t$ are $O$ and $(0,\pm15)$, all simple. They cancel from the denominator of $Y_n$, because $[n]$ fixes these points and is étale in characteristic zero. The poles of $t$ are the nonzero points of $E[2]$, all simple. Thus $Y_n$ has at worst simple poles on $E[2n]$. At each original pole $P$, $[n]P=P$, $Y_n(P)=1$ and $J(P)=1$. The bracket in (2) vanishes there and cancels the simple pole of $G$. All remaining poles lie on $E[2n]$ with order at most $r(1+\deg\operatorname{div}_\infty J)$. Since $n$ is prime to $90$, these poles have no three- or five-primary component.

Now let $n\equiv-1\bmod\pi^b$ for a marked ordinary prime $(\pi)$ above $p$. For $0\ne T\in E[\pi^b]$, $[n]T=-T$ and oddness gives $Y_n(T)=-1$. The factor subtracted in (2) vanishes there to order at least $r$. At $O$ the ratio $Y_n$ is regular with value $n$ and $J$ vanishes to order at least six. Therefore $H_{n,r}$ and $G$ have identical invariant derivatives of orders $0,\ldots,r-1$ at every point of this layer. No number depending on $n$ has been divided out in (2).

## The integral difference and all finite characters

In the marked ordinary multiplicative coordinate $\iota$, write $t_*(u)=t(\iota(u))$. Then
$$
      t([n]\iota(u))+t(\iota(u))
        =t_*((1+u)^n-1)-t_*((1+u)^{-1}-1).
$$
Here the exponent $n$ is taken in the marked $\mathbf Z_p$. The difference of the two arguments belongs to $((1+u)^{p^b}-1)\mathcal O[[u]]$, since $(n+1)/p^b\in\mathbf Z_p$. Substitution into the integral series $t_*$ preserves this divisibility. By (2) the full difference is $-2^{-r}G(J/t)^r(t([n]X)+t(X))^r$. Every fixed factor is bounded, proving (1) for every $r$, with the finite set of excluded primes independent of $r$.

Under the Amice transform, the displayed principal ideal is the image of the $r$-fold difference of translation by $p^b$ on integral measures. Test it against $1_{\mathbf Z_p^\times}\eta(x)\langle x\rangle^k$ with $\eta$ any integral character of the units trivial on $1+p^b\mathbf Z_p$ and $k\in\mathbf Z_p$. On every unit residue class modulo $p^b$ the indicator, character and tame part are constant. Expanding $(1+ip^b/x)^k$ for the $r+1$ translates $i=0,\ldots,r$, all terms of degree less than $r$ in $i$ disappear. The rest are divisible by $p^{br}$ because $\binom{k}{j}$ is integral. The nonunits give zero. For ordinary integers $0\le k<r$ the whole difference is exactly zero. This includes both the full finite character table at weight zero and every degree-one reading at $r=2$. A bound on general weights does not require dividing by a wild Gauss sum.

## One fixed auxiliary tower for all the study layers

There are prime generators $\lambda\equiv1\bmod90$ of degree-one primes by the ray class theorem. Choose one away from $2,3,5$. The marked ordinary primes of degree one in $K$ such that $p\equiv3\bmod4$ and $\lambda$ is a nonsquare modulo $\pi$ have positive density. Indeed the quadratic extension $K(\sqrt\lambda)/K$ ramifies at $(\lambda)$ with odd valuation and is distinct from $K(i)/K$. Chebotarev gives positive density of the pair of prescribed involutions. Prime ideals of residue degree exceeding one have density zero in $K$, and the rational primes below our family likewise have positive lower density. Here $p\equiv1\bmod3$ automatically.

Take $k_j$ to be the odd part of $j!$ and $n_j=\lambda^{k_j}$. All $n_j$ are $1\bmod90$. For each prime in this single family and every $b$, the order of $\lambda$ modulo $\pi^b$ has two-primary part exactly two. Its odd part divides $k_j$ for all sufficiently large $j$. Thus $n_j\equiv-1\bmod\pi^b$ eventually, and (1) and (2) give the assertions with poles only in the fixed one-sided tower $E[2\lambda^\infty]$. If a rational auxiliary scalar is desired, take instead a rational prime $l\equiv1\bmod90$ and the same odd powers of $l$; the same quadratic argument works and the poles are then in the full $E[2l^\infty]$. For a fixed $v_2(p-1)=e\ge1$ and a nonsquare auxiliary scalar one may use $2^{e-1}k_j$ in place of $k_j$.

## Geometric cost with a moving auxiliary endomorphism

For an individual marked $\pi^b$, choose $n$ in the CRT class $1\bmod90$, $-1\bmod\pi^b$, represented in a centered fundamental parallelogram of the Eisenstein lattice $90\pi^b\mathcal O_K$. Then $Nn\ll p^b$ and (2) gives
$$
             \deg\operatorname{div}_\infty H_{n,r}\ll r p^b ,
$$
using the degree $Nn$ of the isogeny; the implied constant is fixed. Conversely any rational function $H$ regular at all the original poles and having the stated jets at all the $p^b$ points of the layer has $H-G\ne0$ and at least $r p^b$ zeros counted with multiplicity. Its pole degree is at most the sum of the two pole degrees. Therefore $\deg\operatorname{div}_\infty H\ge r p^b-\deg\operatorname{div}_\infty G$. This order-optimal individual choice and the fixed auxiliary tower address different conductor constraints.
