# The exact two-prime valuation of a positive Hermitian first-layer test for the original ordinary derivative

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p=\pi\bar\pi$ be a sufficiently large ordinary prime. Write $e=p-1$, $\Delta=\mathbf F_p^\times$, and choose a place $\lambda$ over $\pi$. Let $\omega$ denote its tautological Teichmüller character, and $\lambda^c$ the complex conjugate place. Valuations have $v(p)=1$. Use the original $G$, its invariant derivative $D=\partial G$, and its completed companion $B$ from the [opposite Fourier law](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md). Put $H=1/x$. This function has a double zero at $O$ and simple poles at the two fixed nonzero points with $x=0$. For $T$ a generator of $E[\pi]$, put $F_\chi(T)=\sum_{a\in\Delta}\chi(a)F([a]T)$. Define
$$
 P(\chi)=\frac{\bar\pi}{\pi^2}\bigl(\chi(2)^2-1\bigr)
      J(\chi^{-1},\chi^{-1})
      \sum_{T\in E[\pi]\setminus O}H(T)D_\chi(T)B_\chi(T).             \tag{1}
$$
Here $J$ is the ordinary finite-field Jacobi sum with characters extended by zero. Up to one fixed old integral multiplier, (1) is the Fourier evaluation of a table in $\mathcal O_K[\Delta]$. In particular it has no varying external denominator.

Let $M_G(X)$ be the true unit-restricted trivial-tame measure of $G$, with $X$ the character value on $\gamma=1+p$ minus one. Take any generator $T$. The three integers
$$
 m=v_\lambda M_G(\gamma-1),\qquad t=v_{\lambda^c}D_\omega(T),
 \qquad j=v_{\lambda^c}H_{\omega^{-2}}(T)                               \tag{2}
$$
are finite and nonnegative. The actual value satisfies
$$
 \begin{aligned}
 v_\lambda P(\omega)&=m+t, & v_{\lambda^c}P(\omega)&=m+t+j+1,\\
 v_\lambda\big(P(\omega)\overline{P(\omega)}\big)&=2m+2t+j+1.          \tag{3}
 \end{aligned}
$$
The last element is totally positive and belongs to the maximal real subfield of $\mathbf Q(\mu_e)$. Its house is at most $p^{5+o(1)}$ and its absolute logarithmic height is at most $(4+o(1))\log p$. If the original usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite then $m\ge4$, so its valuation at the specified real place is at least nine. Formula (3) retains both complementary étale terms.

## Integrality on all characters

For each choice of primitive $T$ the sum in (1) equals $D_\chi(T) B_\chi(T)H_{\chi^{-2}}(T)$, since $F_\chi([b]T)=\chi(b)^{-1}F_\chi(T)$. To construct the group-ring row, expand all character factors as their group labels and sum over all nonzero $T$ before dividing. The torsion readings of $B$ are Galois equivariant over $K$: on this line $B=t(\bar\pi)\bar\pi^{-2}\mathcal F_{\bar\pi}D$, where the transform uses the Weil pairing and the $K$-endomorphism $[90/\bar\pi]$ of the line. The fixed marking has $D\in K(E)$ and $t(\bar\pi)\in\mu_6$. The expanded trace consequently lies over $K$. Away from $p$ the old poles of $D,H$ cannot meet primitive $p$-torsion outside the fixed bad and old places. At the fixed places the original simple-pole old sections give uniform fixed denominators: after passing to a fixed field of good reduction, reduction on prime-to-residue-characteristic torsion is injective, and the prime-to-residue-characteristic parts of the old pole and the nonzero point of order $p$ have different orders. This also applies to the reverse transform, whose only additional denominator is $\bar\pi^2$.

For a place over $\pi$ write $\chi=\omega^k$ for its local orientation, $x=k/e$, with $0<x<1$. The order-one and order-two characters are killed by the first factor in (1). For the others, the connected inertia weight and integrality of $D$ give $v(D_\chi)\ge\{-x\}$, with braces the fractional part. The [reverse formula](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) is
$$
 B_\chi(T)=\frac{t(\bar\pi)}{\bar\pi^2}\cdot
       \chi(-c)^{-1}\tau(\chi)D_{\chi^{-1}}(\bar T),
 \qquad \tau(\chi)=\sum_{a\ne0}\chi(a)e_p(T,\bar T)^a.                \tag{4}
$$
Here $c$ is the nonzero residue of $90/\bar\pi$ on $T$. The factor on the opposite étale line is integral and $v(\tau(\chi))=\{-x\}$. The complementary $H$-projection has valuation at least $\{2x\}$. Finally $v(J(\chi^{-1},\chi^{-1}))=\lfloor2x\rfloor$ by the Gauss quotient. These four bounds add to two. At a place over $\bar\pi$ take $x$ in its own local orientation. The $\pi$-line is étale, so both $D_\chi(T)$ and $H_{\chi^{-2}}(T)$ are integral. In (4) the opposite connected derivative has valuation at least $\{x\}$ and $\tau(\chi)$ has valuation $\{-x\}$. Consequently $v(B_\chi(T))\ge-1$, which the numerator $\bar\pi$ clears. Inverse finite Fourier transform only divides by $p-1$, a unit at the study places. This proves integrality of the coefficients after the fixed old multiplier.

## Exact marked valuation and nonvanishing

At $\lambda$, finite Fourier transform on the first multiplicative formal layer gives
$$
       D_\omega(T)=\eta\,\tau_T(\omega) M_G(\gamma-1),
$$
with the marked differential unit $\eta$ and the formal generator's Gauss sum of valuation $1-1/e$. This follows by differentiating the integral transform and summing $\omega(a)(1+t(T))^{ax}$; the resulting $x\omega(x)^{-1}$ on the units is $\langle x\rangle$. The [one-variable CM interpolation and primary bound](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) gives $m\ge4$ if the primary is infinite. Also $v_\lambda H_{\omega^{-2}}(T)=2/e$, since the leading term of $H$ in a primitive formal parameter has degree two with unit coefficient and the matching tame projection multiplies it by $e$.

The resolvent $D_\omega(T)$ is nonzero in characteristic zero. For completeness, insert $D=-90^{-1}\sum_d t(d)\wp(Z+T_d)$ in the resolvent. The constant subtraction of the Weierstrass sum cancels. The old and $\pi$ labels are independent by CRT, and the old phase $t(u)=u$ and the marked character $\omega(u\bmod\pi)=u$ on the six units match the exponent two in the lattice denominator. With the standard common radial continuation this gives a nonzero scale times the Hecke value $L^{(90p)}(1,\xi)$, allowing the restoration of finitely many unramified Euler factors. Explicitly the summand on a numerator $\alpha$ is the old finite phase times $\omega(\alpha\bmod\pi)\alpha^{-2}$, up to the fixed-in-the-sum phases of the two residue generators; the unitary ideal character has infinity phase $(\bar\alpha/|\alpha|)^2$. Radial continuation agrees with the lattice derivative because the old nontrivial phase cancels the common constant. Neither this angular character nor its square has a pole at one. The usual zero-free-line argument here needs only $3+4\cos t+\cos(2t)\ge0$: the Euler products for real $s>1$ give $\zeta_K^{(90p)}(s)^3|L^{(90p)}(s,\xi)|^4|L^{(90p)}(s,\xi^2)|\ge1$, excluding a zero at one. Thus $m,t$ are finite. The exact nonzero marked leading term of $H_{\omega^{-2}}(T)$ gives finiteness of $j$ as well. Étale readings at $\lambda^c$ are unramified there, hence their valuations are integers.

Complex conjugation identifies $D_{\omega^{-1}}(\bar T)$ with $\overline{D_\omega(T)}$ up to a sixth root of unity. Therefore (4) gives
$$
  v_\lambda B_\omega(T)=1-1/e+t,\qquad
  v_{\lambda^c}B_\omega(T)=-2+1/e+(m+1-1/e)=m-1.
$$
The Jacobi sum has valuation zero at $\lambda$ and one at $\lambda^c$. The deleting factor is a unit at both places since $p>3$. Inserting these values, the two valuations of $H$ and the explicit scale in (1) yields (3). As $6\mid e$, $K\subset\mathbf Q(\mu_e)$. The conjugate product of the nonzero scalar in (1) is consequently totally positive in the indicated real field.

## Archimedean cost

At each complex embedding the CM line is a scaled triangular lattice modulo the old period lattice with mesh comparable to $p^{-1/2}$. Its distance from every noncoincident old pole is at least a fixed constant times $p^{-1/2}$, by multiplication by $\pi$. Summing the double-pole and simple-pole bounds over annuli gives $|D_\chi(T)|\ll p\log p$ and $\sum_{a\ne0}|H([a]T)|\ll p$. The conjugate derivative in (4), together with $|\tau(\chi)|=\sqrt p$, gives the exact modulus $|B_\chi(T)|=p^{-1/2}|D_\chi(T)|$. For retained characters, $|J|=\sqrt p$ and $|\bar\pi/\pi^2|=p^{-1/2}$. This proves the house bound for the product.

In addition, $\sum_{a\ne0}|H([a]T)|^2\ll p\log p$. By Parseval and the at-most-two-to-one map $\chi\mapsto\chi^{-2}$, the root-mean-square of $H_{\chi^{-2}}(T)$ over the character group is $O(\sqrt{p\log p})$. Restricting to the embeddings of the marked value incurs a factor at most $O((e/\varphi(e))^{1/2})=p^{o(1)}$; embeddings on either side of $K$ use the corresponding conjugate complex grid. The mean square of $|P|$ is thus at most $p^{4+o(1)}$. Jensen's inequality applied to $1+|P|^2$, and the fixed external denominator, prove the logarithmic height bound. A single specified prime of the increasing real coefficient field can still support (3); the estimate supplies no cross-prime nonvanishing by itself.
