# The singular polar pair separates at every mode, including a radial mean test

**Proved.** At any polar anisotropy $0<\mu<1$ in the [four-row calculation](./R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md), both singular rows separate at **every** positive even frequency using just the radial projections at $-4$ and $-2/3$. At frequency zero the even singular row has a nonzero mean in the term of degree $-2/3$. This gives an independent pair of mean tests at the pole itself when the even regular stress has nonzero central tensor. No preparation of a positive curvature band is needed for the means. At positive frequencies the remaining regular pair is a separate question.

## A recurrence through the negative indices

Use $Z=s(z+\mu\bar z)$, $z=x_1+i x_2$, with axes in order of decreasing eigenvalue, $\delta=10/3$, $d=\delta-2$, $p=\delta+2$, $h=d/2=2/3$ and $a=p/2=h+2$. Take the complex singular combination with leading Codazzi term $D^2 Z^{-2}$. Its degree $\delta-4$ term is $D^2 H$ with
$$
 \partial_Z H=6Z^{-4}\partial_{\bar Z}H_1,\qquad
 r^{-p}H_1=\sum_{j\in\mathbb Z}u_j\mu^{|j|} e^{2ij\theta},
 \qquad u_j=\frac{u_0}{c_j(p)},\qquad
 c_j(p)=\prod_{k=1}^{|j|}\frac{a+k}{a-k+1},
$$
where $u_0=K_\delta/(p^2\sqrt{\det A})\ne0$. These are (3)–(5) of the four-row calculation. Let $b_m$ denote the coefficients of $r^{-d}H$ in the same convention.

In $(\partial_{\bar z}-\mu\partial_z)H_1$, the coefficient at $2j+1$ in degree $p-1$ is
$$
            (a-j)u_j\mu^{|j|}-(a+j+1)u_{j+1}\mu^{1+|j+1|}.
$$
It vanishes for $j<0$. For $j\ge0$ it is $a u_0(1-\mu^2)\mu^jw_j$, with
$$
        w_0=1,\qquad w_{j+1}=w_j\frac{a-j-1}{a+j+1}.
$$
Expand $Z^{-4}$ by its absolutely convergent binomial series and use $\partial_Z=(\partial_z-\mu\partial_{\bar z})/[s(1-\mu^2)]$. At frequency $2i-1$ this gives, for **every integer** $i$,
$$
 \begin{split}
   (d+2i)b_i-\mu(d-2i+2)b_{i-1}&=f_i,\\
   f_i&=C\sum_{j\ge\max(0,i+1)}
       (-1)^{j-i-1}\binom{j-i+2}3\mu^{2j-i-1}w_j,\qquad
        C=6s^{-4}p u_0(1-\mu^2).
 \end{split}                                                           \tag{1}
$$
Set $G_i=d\,c_i(d)/(d+2i)$ with $c_i(d)$ the same product at $h$. Multiplying by $\mu^{-i}G_i$ telescopes (1), since $c_i(d)(d-2i+2)/(d+2i)=c_{i-1}(d)$ also at nonpositive $i$. The term at negative infinity vanishes by boundedness of $b_i$ and polynomial growth of $c_i(d)$. Thus for $m\ge0$, writing $\ell=j-i$,
$$
 b_m=-\frac{C\mu^{m-1}}{d\,c_m(d)}
              \sum_{\ell\ge1}\mu^{2\ell}\binom{\ell+2}3 S_{\ell,m},
 \qquad
 S_{\ell,m}=\sum_{i=-\ell}^m G_i(-1)^\ell w_{\ell+i}.                    \tag{2}
$$
The rearrangement is absolutely convergent for fixed $m$, by the geometric factor and polynomial bounds.

## The sign is uniform

Write $B_k=\prod_{j=1}^k(j+h)/(j-h)$, $B_0=1$. Then
$$
       G_{-k}=(-1)^k B_k\quad(k\ge0),\qquad
       G_i=(-1)^{i-1}B_{i-1}\quad(i>0).
$$
In (2), the terms $i\le0$ have sum
$\sum_{j=0}^{\ell}B_{\ell-j}(-1)^j w_j$. Here $w_1=5/11$, $w_2=5/77$ and $(-1)^jw_j>0$ for $j\ge2$. Hence their sum is at least $(6/11)B_\ell$. The positive indices cost at most
$$
     \sum_{i=1}^\infty H_i,\qquad H_i=B_{i-1}|w_{i+1}|,
$$
since $|w_j|$ decreases. The offset $a=h+2$ gives an exact cancellation:
$$
 \frac{H_{i+1}}{H_i}=\frac{i+h}{i+4+h},\qquad
     \sum_{i=1}^\infty H_i=\frac{4+h}{3}H_1=\frac{10}{99}.
$$
Indeed $(i+3+h)H_i-(i+4+h)H_{i+1}=3H_i$, and $H_i=O(i^{-4})$ by the product of four consecutive denominators. It follows that $S_{\ell,m}\ge(44/99)B_\ell$. Also $S_{\ell,m}\le C' B_\ell$ by absolute summability of $w_j$. The quantity $B_\ell$ grows only polynomially. Consequently
$$
         |b_m|\asymp_\mu |u_0|s^{-4}\mu^{m}(1+m)^{-d-1}
                       \quad(m\ge0) .                                   \tag{3}
$$
The constants are locally uniform in $0<\mu<1$. In particular the possible cancellation in the high-frequency recurrence of the four-row proof never occurs.

## Radial projections and both means

The radial-radial projection of the cofactor Hessian at degree $\delta-4$ multiplies $b_m$ by $d-4m^2$, never zero. At degree $-4$ the first combination has no positive coefficients while the conjugate potential $\bar Z^{-2}$ has coefficients $s^{-2}m(-\mu)^{m-1}$ for $m\ge1$ before multiplication by $-2-4m^2$. This proves the two-column assertion. Terms of degree $-2$ do not affect these projections onto distinct powers. If a combination of the two projected singular rows and any regular rows vanishes for all radial tests on the punctured disk, first take the degree $-4$ coefficient, then $-2$, then $-2/3$, using the remainder of (2) in the four-row proof. Only the regular combination remains.

At $m=0$ all coefficients in (2) above are real. The nonzero projection $d b_0$ is therefore in the eigenvalue-ratio row. The direction row is odd. For the regular pair suppose the meridian mirror acts by the principal-axis reflection and the even central tensor $L$ is nonzero. Then $L$ is diagonal with $\lambda_2 L_{11}+\lambda_1 L_{22}=0$. Its radial cofactor mean at degree zero is $\operatorname{tr}(L)/2\ne0$ by unequal eigenvalues. This proves that the two even means are independently prescribed by smooth compactly supported radial meridian entries on an arbitrarily small punctured disk. The two supports may be restricted to a finite union of closed annuli by choosing just two test functions of independent output. The proof uses the actual radius in geodesic coordinates, and the positive factor changing density from Cartesian area to polar area leaves the rank unchanged.