# Separate simple collisions of all three cyclic theta quotients on the marked curve

Use the sequence, notation and equations of [the two Poisson limits](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md), retaining its numbering. For any fixed balanced profile at sufficiently large $p$, take $r_i=R_i/R_{i+1}$ in cyclic order, and $W(x)=\omega^2(x-\omega)/(x-\omega^2)$ for a primitive cube root of unity $\omega$.

## 6. Separating the third label at an actual cubic collision

**Theorem (proved).** The same argument supplies a point where $R_2/R_1-\omega$ has a simple zero, for a primitive cube root $\omega$, and neither remaining cyclic ratio belongs to $\{\omega,\omega^2\}$. Consequently the product of the three cubic radicals $W(r_i)$ of [the rotation norm formula](R2119-the-rotation-norm-of-the-three-raw-radicals-is-the-trace-third-descent.md), equivalently the inverse of the trace-third descent representative modulo cubes, cannot be a cube on any further elliptic torsion level. In fact the three individual $W(r_i)$ have independent power classes there at all exponents. Again these are assertions about modular functions.

For the half-integral mark $[e_0,0]$ the summation uses $z=f(k+1/2)+z_1 y$. The same removal of the shear is exact because $2z$ is integral. Formula (1) with $\beta=0$ still applies, with just the additional factor $(-1)^u$ from the vertical shift. Write $E_\pm,O_\pm$ for the contributions of even and odd frequencies $u$ to the normalized $\beta=0$ series. Thus the first and third mark series are $E_\pm+O_\pm$ and $E_\pm-O_\pm$ respectively. Put
$$
            D_p(\tau)=\exp(-\pi i r/(f^2\tau)).
$$
On compact sets its modulus tends uniformly to zero. By the same estimate as in §2 after replacing $\beta/4$ in the Gaussian bound by one on odd frequencies,
$$
  E_\pm\to H_0,\qquad O_\pm/D_p\to
    2 J_\pm(\tau),\qquad
 J_\pm(\tau)=\sum_{x,Y}
  \exp\left(\pi i\tau(h^2+\Lambda x^2)
           +4\pi i z_0(Y+k_*x)\ \pm4\pi i w h\right).
$$
The two surviving frequencies are $u=\pm1$. Taking the ratio of the signed third and first marks and then the sixteenth power gives, on a neighborhood of $i$ with $H_0\ne0$,
$$
             (R_3/R_1-1)/D_p\ \longrightarrow\
                                  64(J_- - J_+)/H_0 .               \tag{3}
$$
Here the convergence is along the same subsequence for each fixed $m$. In the second rescaling of §3 shift $Y$ by $\pm 2N$ respectively in $J_\pm$. The factors are
$$
             \exp(-4\pi i N^2\tau+8\pi i Nv\ \pm8\pi iNz_0)
$$
and are equal. Removing that common nonzero factor, the two limits are $F_2(\xi)$ and $F_2(-\xi)$ with
$$
 F_2(\xi)=\sum_{x,Y}\exp\left(
                 -\pi(h^2+\Lambda x^2)+4\pi i z_0(Y+k_*x)+4\pi i\xi h\right).
$$
So to separate the third label it suffices to find a simple preimage under $G$ of some sixteenth root of $\omega$ where $J(\xi)=F_2(\xi)-F_2(-\xi)$ is nonzero.

Here is the required value-distribution argument. The function $J$ is not identically zero. Indeed $F_2(0)\ne0$ by the same theta estimate at real argument, and the translation law by $i$ for the ratio $F_2(\xi)/F_2(-\xi)$ has multiplier $e^{-16\pi i z_0}\ne1$ by shifting $Y$ by two. Gaussian summation with a real shift gives $|J(\xi)|\le C\exp(4\pi(\Im\xi)^2)$ for all $\xi$. By Jensen's formula the integrated counting function of its zeros with multiplicity satisfies
$$
                       N(R,1/J)\le2\pi R^2+O(1).
$$
The same growth bound with $\pi$ in place of $4\pi$ holds for $F$ and hence $G$ has finite order. By repeating the disk comparison of §4 at **every** translate of the zero of the elliptic theta function, $F(-\xi)$ has a simple zero near every point of the corresponding translated unit lattice. These zeros give poles of $G$ by disjointness, so
$$
                       T(R,G)\ge(\pi/2)R^2-O(R+\log R).
$$
Indeed the number of such poles in the disk of radius $t$ is at least $\pi t^2-O(t+1)$ by the lattice count, and integration with $dt/t$ gives the displayed estimate.

For the sixteen distinct target values $A$ with $A^{16}=\omega$, let $\overline N_A,N_A,N_A^{(1)}$ count respectively without multiplicities, with multiplicities, and just simple preimages, in the integrated convention. Nevanlinna's truncated second main theorem and first main theorem give
$$
         \sum_A\overline N_A\ge14T(R,G)-o(T(R,G)),\qquad
         \sum_A N_A\le16T(R,G)+O(1)
$$
along an unbounded sequence of radii, using finite order and the quadratic lower bound for the characteristic. We use the classical truncated second main theorem of R. Nevanlinna, *Zur Theorie der meromorphen Funktionen* (1925), in its plane form with logarithmic error outside a set of finite linear measure. Since $N_A^{(1)}\ge2\overline N_A-N_A$, the simple count is at least $(12-o(1))T(R,G)$. This exceeds the bound for the zeros of $J$. Thus the desired simple preimage exists.

Use the small disk there in §5, also requiring $J$ to be nonvanishing on the disk. Choose $N,m$ large and fixed and then $p$ large in the subsequence, applying the extra estimate (3) after removing the nonzero common exponential. This gives $R_3/R_1\ne1$ on that disk while $R_3/R_1\to1$ uniformly. At the simple zero of $R_2/R_1-\omega$, the first cyclic ratio is $\omega^2$, the third is close to but different from one, and the second is $\omega/(R_3/R_1)$, different from either nontrivial cube root. Thus precisely one $W$-value has a simple pole and both others are units. The same conclusion can be imposed on each cyclic pair by the frame choice of §1. The independent valuation rows prove the assertion.
