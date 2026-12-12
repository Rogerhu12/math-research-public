# Near-quadratic twists at every prescribed regular type

**Theorem (proved).** Let $n=MR$ be squarefree, with $M$ odd. At the primes of $M$ prescribe regular principal pairs of trivial center and at the primes of $R$ regular depth-zero cuspidal pairs of trivial center, in the conventions of [the prescribed-type theorem](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md). At $2\mid R$ use the sign of $\mathrm{GL}_2(\mathbf F_2)$. Let $\xi$ be a primitive quadratic character of conductor $D$, allowing $D=1$, with $(D,n)$ dividing $2$. There are absolute constants $c_*>0,C_*>1$ such that, for sufficiently large $n$, if
$$
 D\le \frac{c_* n^2}{C_*^{\omega(n)}\log^4(2n)}
$$
and the twisted root number is positive, some normalized weight-two newform $g$ of exact level $n^2$, trivial character and all the prescribed types satisfies $L(g\otimes\xi,1)\ne0$. Here $\omega(n)$ counts distinct prime factors. In particular $D\le n^{2-\eta}$ works for every fixed $\eta>0$ and all sufficiently large $n$ in terms of $\eta$.

The sign uses the actual quadratic twist. It is constant for these data by the local calculations in the prescribed-type theorem and [the ramified binary sign criterion, §§1–2](R2119-a-single-exceptional-prime-with-ramified-binary-sign-and-either-parity.md). The latter also gives the dyadic scale when $2\mid (n,D)$. We prove a uniform first moment for a single tensor of types, including when all primes grow and all are cuspidal.

## 1. The Fourier transform at a cuspidal prime

Let $s$ be odd, $\pi=\pi_\theta$ the finite cuspidal representation of $\mathrm{PGL}_2(\mathbf F_s)$, and $\psi$ a nontrivial additive character. Use unit vectors $v_j$ at the upper unipotent frequencies $\psi(j\,\cdot)$, $j\ne0$, normalized so that $v=\sum_jv_j$ is fixed by the full diagonal. For any antidiagonal $w$ set $B(m)=\langle\pi(w)v_1,v_m\rangle$, with $B(0)=0$. Then
$$
                  \left|\sum_m B(m)\psi(km)\right|\le 2
                          \qquad(k\in\mathbf F_s).                 \tag{1}
$$
The inner product is linear in the first variable. Indeed $\pi(\operatorname{diag}(m,1))v_m=v_1$. Thus $B(m)$ is the trace of $\pi(\operatorname{diag}(m,1)w)$ against the frequency-one projector. After scalar normalization write the matrix as $\left(\begin{smallmatrix}0&-a m\\1&0\end{smallmatrix}\right)$, $a\ne0$. Multiplication by $\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ gives trace $t$ and determinant $am$. Its cuspidal character is
$$
 -\sum_{\substack{z\in\mathbf F_{s^2}^\times\\
                  \operatorname{Tr}z=t,\ Nz=am}}\theta(z).
$$
This is the ordinary cuspidal character formula. A split regular pair gives the empty sum, and a repeated root gives one scalar $z$ and character $-1$ since the matrix is nonscalar. Hence the transform in (1) is
$$
        -s^{-1}\sum_{z\ne0}\theta(z)
                      \psi(-\operatorname{Tr}z+(k/a)Nz).           \tag{2}
$$
For $k=0$ this has modulus one by the quadratic-field Gauss sum. Otherwise write $b=k/a$ and sum on each $\mathbf F_s^\times$-line. The complete square gives, for a representative $z$,
$$
 \sum_{x\in\mathbf F_s^\times}\psi(bNz\,x^2-x\operatorname{Tr}z)
  =G(\psi)\lambda_s(bNz)\psi(-(\operatorname{Tr}z)^2/(4bNz))-1 ,
$$
where $\lambda_s$ is quadratic and $|G(\psi)|=\sqrt s$. The $-1$ terms cancel by the nontriviality of $\theta$ on the quotient. Put $u=z/z^s$. This identifies the lines with the rational points of the norm-one torus $T$, and $(\operatorname{Tr}z)^2/Nz=2+u+u^{-1}$. Up to a unit scalar it remains to bound
$$
       \sum_{u\in T(\mathbf F_s)}\chi(u)\psi(-(u+u^{-1})/(4b))
$$
by $2\sqrt s$, where $\chi$ comes from $\theta(z)\lambda_s(Nz)$.

Here are the hypotheses of the mixed Weil bound explicitly. On the torus take the character sheaf from the Lang covering (choose the character or inverse to give $\chi$) times the Artin–Schreier sheaf of the displayed rational function. Geometrically the torus is $\mathbf G_m$ and the Lang covering is a power map of degree $s+1$, up to inversion. Its rank-one constituent is tame at both ends. The additive function has a simple pole at each end, so the product has Swan conductor one there and is geometrically nonconstant. It has weight zero. Compactly supported cohomology in degrees zero and two vanishes and the Grothendieck–Ogg–Shafarevich formula gives dimension two in degree one. The trace formula and the weight bound give the claimed estimate (P. Deligne, [*La conjecture de Weil II*](https://www.numdam.org/item/PMIHES_1980__52__137_0/), 1980, Théorème 3.3.1). This proves (1) independently of the order of $\theta$. At $s=2$ the sign coefficient supported on odd $m$ already has Fourier transforms of modulus one.

## 2. All complete sums

Use the vector-valued Poincaré series of [the real quadratic support theorem, §3.1](R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md) with the product convention of [the prescribed-type theorem, §§1–2](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md). Write $\alpha=\prod_{s\mid M}\alpha_s$ for one choice from the principal pairs and $\omega_0=\alpha^{-2}$. The contracted scalar series after scaling by $R$ has coefficients
$$
 A_m=\mathbf1_{m=1}-2\pi\sqrt m
      \sum_{M\mid c,\ c>0}\frac{K_c(m)}c
                             J_1(4\pi\sqrt m/(Rc))
                             \qquad ((m,n)=1),
$$
where, for $ad-bc=1$, $e(x)=\exp(2\pi i x)$,
$$
 K_c(m)=\sum_{d\bmod c}^{*} e((a+md)/(Rc))\overline{\omega_0(d)}
   \left\langle\pi\begin{pmatrix}a&b\\ c&d\end{pmatrix}^{-1}
                          v_1,v_{m\bmod R}\right\rangle .
$$
The indicated inverse is taken in the finite representation. Here $\pi$ is the tensor at $R$, with additive characters scaled by CRT. The scalar space and the twist by $\alpha$ select exactly the requested types as in §1 of the prescribed-type theorem. In particular this statement retains the quadratic determinant twists on passage from the special to the full projective groups.

Put $F_c(m)=\alpha(m)\xi(m)K_c(m)$ on $(m,n)=1$ and extend it by zero elsewhere. With $L=\operatorname{lcm}(Rc,D)$ this is periodic modulo $L$. We claim that every unnormalized discrete Fourier coefficient satisfies
$$
              |\widehat F_c(h)|\le C^{\omega(n)}c\sqrt D             \tag{3}
$$
for an absolute $C$. At frequency zero the only possible $c$ are $MD$ if $2\nmid R$, or $M D_{\rm odd}2^u$ with $0\le u\le2$ if $2\mid R$, where $D_{\rm odd}$ denotes the odd part. In particular in the latter case $c\asymp MD$ with absolute constants.

To see the factorization, at $s\mid R$, $s\nmid c$ choose $a,d\equiv0\bmod s$. At $s^r\parallel c$, $s\mid R$, lift $d$ and its inverse $a$ modulo $s^{r+1}$ using just the local class of $d\bmod s^r$, with $ad\equiv1\bmod s^{r+1}$. These simultaneous choices are allowed by translation invariance of the summand and CRT. Thus at a prime of $R$ the matrix is antidiagonal in the first case and diagonal in the second. The phases split with fixed unit multipliers.

* Away from $n$, write $c_0$ for the part of $c$ there and $D'$ for the corresponding conductor. The Kloosterman part has additive $m$-frequency $Ad/c_0$ for some unit $A$. Completing against the primitive character modulo $D'$ on $L_0=\operatorname{lcm}(c_0,D')$ gives zero unless the combined frequency has denominator exactly $D'$, and then modulus $L_0/\sqrt{D'}$. There are at most $(c_0,D')$ possible $d$, since $D'(Ad/c_0+h/L_0)$ must be integral. This gives $c_0\sqrt{D'}$. At zero one needs $c_0=D'$.
* At $s\mid M$ use the completion in [R1921](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md). For $s^r\parallel c$ the inner Gauss sum in $m$ has linear coefficient $h+B/a$ modulo $s^r$, with $B$ a unit. At $r=1$ it leaves a product of two multiplicative characters of linear factors against a nontrivial linear additive character, giving $O(s)$ in total by the mixed Weil bound. At $r\ge2$ it forces $h+B/a=0\bmod s^{r-1}$, fixing $a$ to one unit class modulo $s^{r-1}$ and killing zero frequency. Summing the remaining affine Gauss factor over the last digit of $a$, with a nontrivial linear phase, gives a second $\sqrt s$ and total at most $s^r$. The remaining multiplicative weight of $a$ is constant on that digit.
* At an odd $s\mid R$ not dividing $c$ use (1), since the local phase from $a,d$ is trivial. If $s^r\parallel c$ with $r\ge1$, the diagonal coefficient for each $d$ is supported on one nonzero class $m\bmod s$, with modulus one. Summing $m$ in that class modulo $s^{r+1}$ forces $h+Ad=0\bmod s^r$ for a unit $A$. There is at most one such $d$ and no such $d$ at zero. Its contribution is at most $s^r$.
* If $2\mid R$, put $r=v_2(c)$ and $a_2=v_2(D)\le3$. For $r=0$ the bound is absolute. Otherwise the sign coefficient depends only on $d$ for odd $m$. Split $m$ by its odd residue modulo $2^{\min(3,\max(r+1,a_2))}$ in the sum of period $2^{\max(r+1,a_2)}$. For $r\ge3$ the resulting geometric sum forces $h+Ad=0\bmod 2^{r-2}$, with $A$ odd. This gives at most four lower residues, and rules out zero. The bound is $O(2^r)$, also for $r=1,2$ by counting directly.

Multiplication proves (3) and the claimed support, without any coprimality assumption between $c$ and $D$.

## 3. The moment

Put $X=nD$ if $(n,D)=1$, and $X=nD/2$ otherwise. Every twisted newform has square-root conductor $X$ and all Euler factors at $n$ equal to one. By the positive sign, the first moment on the contracted and twisted series is
$$
 2\sum_{(m,n)=1} A_m\alpha(m)\xi(m)m^{-1}e^{-2\pi m/X}.
$$
The diagonal gives $2e^{-2\pi/X}$. For the off-diagonal at $c$ the outside bound is $O(1/(Rc^2))$ times a sum of $F_c(m)$ with weight
$$
             e^{-2\pi m/X}J_1(y)/y,\qquad y=4\pi\sqrt m/(Rc).
$$
This weight has bounded supremum and total variation, uniformly. At zero use the power series, and at infinity the derivative of $J_1(y)/y$ is $-J_2(y)/y=O(y^{-3/2})$. Subtract the mean of $F_c$. By (3) and finite Fourier inversion the remaining interval sums are $O(C^{\omega(n)}c\sqrt D\log(2RcD))$. For $c\le Y=(2nD)^{16}$, summation by parts and $M\mid c$ give the error
$$
                      O\big(C^{\omega(n)}\sqrt D\log^2(2nD)/n\big).
$$
The mean contributes at only boundedly many moduli $c\asymp MD$, and there the total is at most
$$
      O\left(C^{\omega(n)}\frac{X\sqrt D}{R^2(MD)^2}\right)
           =O\left(C^{\omega(n)}/(n\sqrt D)\right),
$$
using $L\ge Rc$.

For $c>Y$ write $c=c_0 c_1$ with $c_1$ supported at $n$ and $(c_0,n)=1$. The ordinary Weil bound at $c_0$ and the trivial bound elsewhere give $|K_c(m)|\le\tau(c_0)\sqrt{c_0}c_1$. The tail is
$$
 \ll (X/R)Y^{-1/4}
     \sum_{c_0\ge1}\tau(c_0)c_0^{-5/4}
             \prod_{s\mid n}(1-s^{-3/4})^{-1}
       \ll C^{\omega(n)}(nD)^{-3}.
$$
All off-diagonal estimates together are less than one for sufficiently large $n$ on choosing $C_*$ sufficiently large and $c_*$ sufficiently small. This proves the theorem by expansion in the exact-type newforms. The use of (1) concerns the complete transform including its zero frequency, which is essential when the auxiliary conductor shares primes with the summation modulus.
