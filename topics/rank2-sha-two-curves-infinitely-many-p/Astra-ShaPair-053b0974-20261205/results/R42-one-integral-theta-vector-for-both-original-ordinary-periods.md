# R42. A single integral lemniscatic theta vector for both original ordinary middle periods

**Proved intermediate result.** The common CM vector now has a fixed analytic formula and raw integer coordinates which are primitive at every split study prime. This removes an unspecified normalization; it does not prove the required infinite nonvanishing.

Use the true Fourier root and the quaternion-neighbor convention of [R40](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md), its [common-vector supplement](R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md), and its [saturated-projector supplement](R40-supplement-saturated-hecke-quotient-and-common-integer-readings.md). Put $K=\mathbf Q(i)$, $\wp=\wp_{g_2=4,g_3=0}$, let $\Omega>0$ generate the real part of its square period lattice, and let $T=(1+i)\Omega/2\bmod\Omega\mathbf Z[i]$. Define
$$
 U(z)=\frac{\sigma(z+T)}{\sigma(T)}e^{-\zeta(T)z},\qquad
 u_j=U^{(j)}(0),\qquad F(z_1,z_2)=U(z_1)U(z_2).
$$
Here $\sigma(z)$ is the Weierstrass function. Write $\epsilon_\alpha=(-1)^{(z+w)/2}$ for the old dyadic sign of the primary quaternion $\alpha=x+yi+zj+wk$, with $x\equiv1\bmod4$ and $y,z,w$ even. Write $g_\alpha=\bigl(\begin{smallmatrix}A&B\\-\bar B&\bar A\end{smallmatrix}\bigr)$, $A=x+iy,B=z+iw$.

**Theorem.** At every split odd prime $\ell$, with its true $E_1$ roots $q,\bar q$, one has the analytic identity
$$
 \sum_{N\alpha=\ell}^{\rm primary}\epsilon_\alpha F(g_\alpha Z)
       =q F(qZ)+\bar q F(\bar q Z).                                      \tag{1}
$$
All $u_j$ are integers. For every split study prime $p\ge5$, $a=a_p(E_1)$,
$$
 u_{p-1}=a-1\bmod p,\qquad u_{k+p-1}=a u_k\bmod p\quad(k\ge1).           \tag{2}
$$
In particular $u_{2p-2}$ is a $p$-unit. Set $m=p-1,\ n=2m$. In the *full integral polynomial dual*, put ${\cal U}_n(X^kY^{n-k})=u_k u_{n-k}$. This is on R40's common, unmarked CM eigenline and its normalization is ${\cal U}_n\equiv a Z_n\bmod p$. For the sufficiently large good study primes allowed by R40 (including its fixed old-prime exclusions), the fixed old forms $G_{137,m},G_{219,m}$ in the joint-source supplement satisfy, with the same scalar in the two rows,
$$
 2a\bar\pi\,s_d\equiv-\frac{{\cal U}_n(G_{d,m})}{p^2}\pmod p .             \tag{3}
$$
Here $\pi,\bar\pi$ are the study roots and $\pi$ defines the reduction place. The numerators are ordinary rational integers. R40 supplies the original Selmer implication for these actual coefficients. Neither (1) nor (2) shows that one of the two numerators has valuation exactly 2 for infinitely many $p$.

## 1. Integral theta and the common old 2-adic sign

With $\vartheta(w)=\sum_{k\in\mathbf Z}e^{-\pi k^2+2\pi i k w}$, one has $U(\Omega w)=e^{\pi w^2/2}\vartheta(w)/\vartheta(0)$. In fact the latter has its simple zero at $T$, is invariant under $w\mapsto iw$ by Poisson summation, and its logarithmic second derivative, in $z=\Omega w$, is $-\wp(z+T)$ plus a constant. The constant is zero at 0 since $\wp(T)=0$. Its first derivative at 0 is zero and its value is 1. Translation by $T$ gives $\wp(z+T)=-1/\wp(z)$. Setting $R=1/\wp,\ V=U'/U$ gives $R''=2-6R^2,\ V'=R,\ U'=VU$, with $R(0)=R'(0)=V(0)=0$. Derivatives of these equations give integrality, $u_0=1,u_4=2,u_8=-4$ and support $4\mid j$.

We give the theta-section argument for (1), including how to determine all dyadic phases by a finite *identity of sections*. A split prime has $\ell+1$ primary generators, giving the $\ell+1$ distinct index-$\ell$ lines in the local split quaternion order. This is the Hurwitz Euclidean right-ideal bijection in R18's four-square supplement and R38. Kernel lines also range exactly once, by quaternion conjugation. For the moment choose either generator $q$ of one Gaussian prime over $\ell$ with odd real part and even imaginary part. Selection of the actual associates in (1) is made in §2.

Here are details of the two-dimensional theta calculation. On $K^2$ use the standard Hermitian pairing and its imaginary part with sign chosen for the positive Bargmann model. The associated projective oscillator representation of $U(2)$ has an adelic splitting compatible with the theta sum at rational points. Published source: C. Chan, [*Period identities of CM forms on quaternion algebras*](https://doi.org/10.1017/fms.2020.21), Forum Math. Sigma 8 (2020), e25, §§3, 5.3–5.5, in particular Lemma 5.15(c) and its rational product formula; one can take an auxiliary splitting character unramified off 2 (the unitary Gaussian CM character restricts to the quadratic character of $K/\mathbf Q$). Only scalar ratios at fixed determinant are used below. The theta functional in the rational real/imaginary polarization sums a Schwartz function over $\mathbf Q^2$. With the finite vector $\prod_v 1_{\mathbf Z_v^2}$ and the archimedean coherent vector
$$
 k_Z(t)=\exp\{-\pi|t|^2+2\pi i\,t\cdot Z+\pi(Z\cdot Z)/2\}
$$
it equals $\vartheta(0)^2 F(\Omega Z)$. Compact unitary rotations send $k_Z$ to $k_{uZ}$ up to a scalar depending on the determinant. Indeed they preserve the real Gaussian vacuum line, and equivariance under the Heisenberg translations gives the coherent vectors with the stated holomorphic normalization. Equivalently the Bargmann action on holomorphic polynomials is linear substitution times the vacuum character. Reversing the choice of imaginary symplectic form conjugates all matrices and just permutes our primary set.

Put $u_\alpha=q^{-1}g_\alpha$ and use a primary Gaussian axis $\alpha_0$ as reference. These are rational unitary matrices with common determinant $\bar q/q$. The ratios $s_\alpha=u_\alpha u_{\alpha_0}^{-1}=g_\alpha g_{\alpha_0}^{-1}$ are special unitary. Applying the rational theta transformation to $F(u_\alpha Z)$ puts the inverse action on the finite vector. The archimedean scalar is common. At odd $v\ne\ell$, integral unitary matrices preserve the characteristic lattice line: it is the unique invariant line for integral translations and modulations in the self-dual lattice, with trivial half-pairing at odds. The determinant-one subgroup fixes its generator. Indeed it is $SL_2(\mathbf Z_v)$ (the odd Hamilton order is split and maximal). On the whole $SL_2(\mathbf Q_v)$ the unitary splitting lands in the metaplectic double cover, since its projection to the extra scalar circle modulo signs is a character and $SL_2(\mathbf Q_v)$ is perfect. On $SL_2(\mathbf Z_v)$ compare with the unramified metaplectic lattice splitting acting trivially on the generator; the ratio is a sign character, trivial on the elementary pro-$v$ unipotents generating the integral group. Thus these factors are independent of $\alpha$.

At 2 the matrices $u_\alpha$, and the two extremes $1,(\bar q/q)I$, are all the identity modulo 2. They preserve the line $1_{\mathbf Z_2^2}$. To see this, conjugate the integral translations and modulations whose common fixed line it is. The Schrödinger half-pairing contributes an integral term, since the complementary coordinate of the image of each pure generator is even. Let $\tau$ denote the resulting genuine character on $J^+=\{x+yi+zj+wk:N=1,\ x=1\bmod4,\ y,z,w\in2\mathbf Z_2\}$. The $s_\alpha$ lie in $J^+$. Under the inverse action their scalar relative to $\alpha_0$ is $\tau(s_\alpha)^{-1}$.

At $\ell$ polarize using the two summands of $K\otimes\mathbf Q_\ell$, taking for Schrödinger coordinates the one where $q$ is a unit. This is an integral self-dual change of polarization (2 and the Gaussian discriminant are units); the characteristic lattice vector remains a scalar times $1_{\mathbf Z_\ell^2}$ by its integral Heisenberg invariance. The unitary group is $GL_2(\mathbf Q_\ell)$. Its action is linear change of variables times a scalar character in the determinant and the half-density, by the Schrödinger action on a polarization-preserving group. The inverse image lattices for the $u_\alpha$ are the $\ell+1$ distinct intermediate lattices between $L=\mathbf Z_\ell^2$ and $\ell^{-1}L$, and the scalar is the same for all of them. More explicitly the kernels of $g_\alpha\bmod\ell$ give the intermediate lines; if using the dual polarization use transposes, which permute the same set. The extreme vectors for $1$ and $(\bar q/q)I$ give the two endpoint lattices. The sole linear relation up to scalar between these $\ell+3$ indicators is
$$
 \sum_M1_M=1_{\ell^{-1}L}+\ell\,1_L .
$$
Indeed the punctured intermediate lines are disjoint and cover the punctured quotient.

The passage from these local vectors to the actual holomorphic functions is injective. Return to the original rational real/imaginary polarization at $\ell$. With every other finite characteristic vector fixed, the real distribution is a comb at $\mathbf Z[1/\ell]^2$, with coefficients the values of the varying locally constant Schwartz function $\phi_\ell$. For each individual vector its support has bounded $\ell$-denominators and is discrete in $\mathbf R^2$. Pairing with $k_Z$ is injective: for real $Z$, remove the nonzero Gaussian factor in $Z$ and take the Fourier transform of the finite measure formed by weighting the comb with $e^{-\pi |t|^2}$. Its zero implies each coefficient zero, hence $\phi_\ell=0$ by density in $\mathbf Q_\ell^2$. The local change of polarization was an isomorphism. Other finite vectors formerly extracted from the extrema are scalars as above. Consequently, up to common scaling, the sole combination of the $\ell+1$ functions $F(g_\alpha Z)$ in the span of $F(qZ),F(\bar q Z)$ has coefficients $\tau(s_\alpha)$. The change $Z\mapsto qZ$ has restored the original scale.

It remains to determine the actual character. At $\ell=5$, directly,
$$
 \sum_{N\alpha=5}^{\rm primary}\epsilon_\alpha F(g_\alpha Z)
    =qF(qZ)+\bar q F(\bar qZ),\qquad q=-1+2i.                              \tag{4}
$$
This check is finite because each side is a section of the exterior product of two degree-5 line bundles. The multiplier of $U(\Omega w)$ under the shift $h\in\mathbf Z[i]$ is $(-1)^{\Re h\,\Im h}\exp(\pi\bar h w+\pi |h|^2/2)$. The matrices have $g^*g=5I,\ g\equiv I\bmod2$; the scalar axes do as well. Partial derivatives at $Z=0$ of orders $0\le r,s\le5$ determine a section: first restrict the $s$-th second-coordinate derivatives to the first elliptic curve, then fix any first coordinate and restrict to the second. In each step vanishing to order six forces a degree-five section zero. The following exact calculation is also an explicit verifier, using Gaussian integers (Sage syntax).
```python
K=QuadraticField(-1,'i'); i=K.gen()
from math import comb
u=lambda k: {0:1,4:2,8:-4}.get(k,0)
axes=[(1,2,0,0),(1,-2,0,0),(1,0,2,0),(1,0,-2,0),
      (1,0,0,2),(1,0,0,-2)]
q=-1+2*i
for r in range(6):
 for s in range(6):
  total=0
  for x,y,z,w in axes:
   A=x+i*y; B=z+i*w; C=-B.conjugate(); D=A.conjugate()
   sign=1 if (z+w)%4==0 else -1
   total+=sign*sum(comb(r,k)*comb(s,l)*A**k*C**(r-k)*B**l*D**(s-l)*
                   u(k+l)*u(r+s-k-l) for k in range(r+1) for l in range(s+1))
  assert total==(q**(r+s+1)+q.conjugate()**(r+s+1))*u(r)*u(s)
```
With $\alpha_0=1+2i$, uniqueness of the relation gives $\tau(s_\alpha)=\epsilon_\alpha$ for these six axes. In particular it determines the character on
$$
 h_i=(1+2i)(1-2i)^{-1},\quad h_j=(1+2j)(1+2i)^{-1},\quad
 h_k=(1+2k)(1+2i)^{-1}.
$$
These three elements topologically generate $J^+$. Modulo 4 the half imaginary vector has even coordinate sum by the norm equation modulo 8, and $h_j,h_k$ span this plane. In the kernel of this reduction the real coordinate is $1\bmod8$; modulo 8 the quarter imaginary vectors of $h_i,h_j^2,h_k^2$ are $(1,0,0),(1,1,0),(1,0,1)$. For the $1+2^r$ kernel, $r\ge2$, the real coordinate is $1\bmod 2^{r+1}$ by the norm equation, and squaring transports each leading imaginary vector identically to the next layer. Successive approximation proves density. The old character $(-1)^{(z+w)/2}$ is multiplicative on the odd real/even imaginary units by quaternion multiplication modulo 4. Agreement on the three generators gives agreement throughout $J^+$, and $\epsilon_{\alpha_0}=1$ for a Gaussian axis. This proves that the original signed sum is in the span of the two pure Gaussian sections for every split $\ell$.

## 2. The two coefficients and the true Fourier root

Denote the unknown coefficients of the two pure sections by $C,D$, now taking $q,\bar q$ to be the roots for $E_1$. The Gaussian primary generators of the ideals are determined by $q=a+ib,\ a$ odd, $b$ even, $a-b\equiv1\bmod4$; this is the Fourier convention for $E_1$ ($q=-1\pm2i$ over 5). At 0 the relation gives $C+D=q+\bar q$. Taking four first-variable derivatives, dividing by $u_4=2$, gives
$$
 Cq^4+D\bar q^4=\sum_{\alpha}\epsilon_\alpha(A^4+\bar B^4)
                 = q^5+\bar q^5 .                                           \tag{5}
$$
For clarity here is one uniform, finite modular proof of both evaluations. In the left quaternion sum take, successively, the harmonic polynomials $1,A^4+\bar B^4$. In the right binary Gaussian sum take $a+ib,(a+ib)^5$. Sum against $e^{2\pi i N t}$ with the congruence and sign conditions displayed above. These are forms of weights 2 and 6 on $\Gamma_1(64)$: in either rank the underlying lattice $4\mathbf Z^r$ has Gram $32I$ and level 64. Each prescribed coset gives one component of its discriminant theta series. Poisson summation for a harmonic polynomial gives the usual Weil transformation, with extra automorphy weight its degree; the Fourier transform of the polynomial times the Gaussian is its corresponding harmonic polynomial times the dual Gaussian. The factor from that transform cancels the degree-dependent part of the scalar automorphy factor. The finite Weil representation is trivial on $\Gamma(64)$, e.g. N. Scheithauer, *The Weil representation of $SL_2(\mathbf Z)$ and some applications*, IMRN 2009, Proposition 4.3. The integral-norm cosets are fixed by translation, giving $\Gamma_1(64)$. The weight-2 and -6 pairs agree through 1536 inclusive, the valence bound $6[SL_2(\mathbf Z):\Gamma_1(64)]/12=1536$ at the larger weight. This short ordinary-integer verifier checks all coefficients, including constants. Sign symmetries make all the imaginary parts zero.
```python
from itertools import product
from math import isqrt
M=1536
R=range(-isqrt(M),isqrt(M)+1)
E=[u for u in R if u%2==0]
L0,L4,R1,R5=([0]*(M+1) for _ in range(4))
def real4(x,y):
    return x**4-6*x*x*y*y+y**4
for x in R:
 if x%4==1:
  for y,z,w in product(E,repeat=3):
   k=x*x+y*y+z*z+w*w
   if k<=M:
    h=1 if (z+w)%4==0 else -1
    L0[k]+=h
    L4[k]+=h*(real4(x,y)+real4(z,w))
for a,b in product(R,E):
 k=a*a+b*b
 if a%2 and (a-b)%4==1 and k<=M:
  R1[k]+=a
  R5[k]+=a**5-10*a**3*b*b+5*a*b**4
assert L0==R1 and L4==R5
```
For a split rational prime the binary sum selects exactly $q,\bar q$. Moreover $q^4\ne\bar q^4$, since neither Gaussian prime lies on an axis or on a diagonal. The two equations therefore give $C=q,D=\bar q$ in that order, proving (1).

## 3. Finite frequencies and the integral content in the full polynomial dual

Work in the Hurwitz series ring over $\mathbf F_p$ (or its algebraic closure). Its derivative shifts the sequence of derivatives and has kernel the constants; the $p$-th power of a series with zero constant is zero. At the identity of $E_1$, pullback by the characteristic-zero exponential with parameter $z$ sends a regular integral rational function to its Hurwitz expansion with coordinates given by iterates of the invariant vector field. This commutes with reduction and derivative: each coefficient is the value of an iterated integral invariant derivation at the identity on the smooth good model. The standard field for the differential $\omega=dx/(2y)=dz$ satisfies $D^p=H D$, where $H\equiv a_p(E_1)$. One verification is that $D^p$ is an invariant derivation; its scalar is the Cartier scalar of $\omega$, namely $[x^{p-1}](x^3-x)^{(p-1)/2}$. The point-count binomial sum gives this same scalar as $a_p\bmod p$. The $2$ in $\omega$ is in $\mathbf F_p^\times$. Thus $D(D^{p-1}R-HR)=0$ in the integral derivative expansion at 0. Its constant is zero because $R(iz)=-R(z)$ and $4\mid p-1$. Integrating $V'=R$ then gives $D^{p-1}V=HV$: the integration constant is zero since $V$ is supported in degrees $3\bmod4$. In the $p$-th logarithmic derivative of $U$, the complete Bell polynomial is $D^{p-1}V+V^p\bmod p$: all partition multiplicities except $(p)$ and $(1^p)$ are divisible by $p$. This yields
$$
                 D^pU=HDU .                                                 \tag{6}
$$
The actual scale $\omega$ matches $g_2=4,\ y=\wp'/2$. For split $p$, $H=a\ne0$ in $\mathbf F_p$.

Choose $k^{p-1}=H$ in $\overline{\mathbf F}_p$. The solutions of (6) have the unique form
$$
           U(z)=\sum_{t\in\mathbf F_p}c_t e_{kt}(z),\qquad
           e_b(z)=\sum_{j\ge0} b^j z^{[j]} .
$$
Indeed the first $p$ Hurwitz coordinates give an invertible Vandermonde matrix and the equation determines all remaining ones. We have $\sum c_t=1$, $c_{-t}=c_t$ by evenness, and $c_t\ne0$ for some $t\ne0$, since $u_4=2$. The exponential vectors obey $e_b e_{b'}=e_{b+b'}$ and two-variable linear substitution sends frequencies by the transpose.

Reduce (1) at the chosen Gaussian study place, taking $q=\pi$. The $q$ term vanishes and the other coefficient is $\bar q=a$. Each $g_\alpha^t$ has rank one, and their $p+1$ images are distinct: transposition permutes primary $\alpha$ by $(x,y,z,w)\mapsto(x,y,-z,w)$; the ordinary Hurwitz-neighbor parametrization then applies. On the punctured horizontal frequency axis the only contributing primary generator is the diagonal Gaussian axis with first coordinate $\pm\bar q$ modulo $\pi$. Its old sign is 1 and the other frequency coordinate is completely free. At $(ka t,0)$, for $t\ne0$, independence of the exponentials thus gives
$$
                    c_t\sum_b c_b=a c_t c_0.
$$
The possible negative sign in the *quaternion* primary generator is absorbed by $c_{-t}=c_t$. It is not applied to the Fourier multiplier $a$. Hence $c_0=1/a$, $u_{p-1}=H\sum_{t\ne0}c_t=a-1$, and (6) gives the remaining identities of (2).

Finally, differentiation of (1) in degree $n$ shows that ${\cal U}_n$ is an eigenfunctional with eigenvalue $q^{n+1}+\bar q^{n+1}$. On derivative polynomials it initially gives the transpose matrices, which permute the same primary set with the *same* dyadic sign (the third quaternion coordinate $z$ is even). In particular $\ell=p$ identifies the characteristic-zero line with R40's true ordinary unmarked line: the saturated-projector supplement proves this $\lambda=\pi^{2p-1}+\bar\pi^{2p-1}$ eigenspace has dimension one. This also identifies its full odd Hecke packet, including the inert Hecke data already established there; (1) itself concerns split primes. The value of the original residual normalization $Z_n$ on $X^n$ is $a-1$: the one omitted evaluation axis has old sign 1 and there are $p$ remaining terms $-a^{-1}$. By (2) the value of ${\cal U}_n$ on the same monomial is $a(a-1)\bmod p$. Here $a-1\ne0\bmod p$, by the even trace, the Hasse bound and the direct $p=5$ value. Consequently the raw integer functional is primitive at the study prime and equals $Z_n$ times a $p$-unit congruent to $a$. R40's exact middle divisibility by $p^2$ makes this last congruence sufficient in (3). Its reality proof by the $j$-involution applies to these same integral old forms and this rational CM functional.

The two native numerators are now given by derivatives of one fixed analytic function with fixed integral coordinates as the study prime varies. This pays their previously unspecified global scale at every split study prime. Their shared scale does not estimate either middle derivative divided by $p^2$ modulo $p$.


## Independent verification and scope of the finite computations

The root session independently implemented the finite checks in ECMAScript using exact integer and Gaussian-integer arithmetic. All 36 pairs $0\le r,s\le5$ in the degree-$(5,5)$ section check agreed. It also enumerated 363796 primary quaternions of norm at most 1536 and checked **both** the weight-2 and weight-6 theta identities through the full bound, including their constant terms. Every imaginary coefficient was zero; the largest absolute coefficient in the weight-6 comparison was 295749974, within exact integer range in that implementation. These finite calculations determine a genuine section and two modular forms as proved above; they are not samples used to infer the all-weight identity. A second reader independently checked the theta-section and rational-splitting proof. The pure theta statement and its ordinary integral-content congruence include all split primes at least 5; application to the two original usual Selmer groups retains R40's fixed exclusions.
