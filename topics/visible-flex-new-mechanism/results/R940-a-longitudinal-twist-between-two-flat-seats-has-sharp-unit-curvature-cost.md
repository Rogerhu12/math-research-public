# A longitudinal twist between two flat seats has sharp unit curvature cost

**Proved.** Fix $W>0$, any $B>W$ and any $\delta>0$. There are $0<A<\delta$, $c_0>0$ and $\epsilon_0>0$ such that for every $0<\epsilon<\epsilon_0$ a single metric on
$$
   0\le u\le l=\epsilon(1+A\epsilon^2/2),\qquad |x|\le c_0\epsilon
$$
has a continuous family of $C^3$ embeddings for $|\omega|\le W$. They agree on the first and last flat collars respectively with
$$
          x e_x+u e_y,\qquad x Q_{\epsilon\omega} e_x+(\epsilon+u-l)e_y,
$$
where $Q$ rotates the $(x,z)$ pair as in the [four-pulse joint](R940-four-saddle-pulses-turn-a-flat-seat-around-a-longitudinal-axis-without-changing-its-axial-position.md). The middle path $x=0$ is a unit-speed geodesic. Every absolute principal curvature is less than $B$, and reach including the edges is greater than $1/B$. More than $1-\delta$ of the area can have strictly negative curvature. Consequently **every angular rate strictly below one** is available with reach greater than one and exact seat positions. No finite uniform lower bound on the scaled width as $B\downarrow W$ is asserted.

The limiting cost is sharp for these positions and frames when the connecting length is $\epsilon+o(\epsilon)$. At $\omega=W$ the two unit normals have angle $\epsilon W$. Integration of the shape operator along such a path gives a supremum at least $W-o(1)$.

## 1. Profiles with an almost constant spectral bound

In the notation of Sections 1 and 2 of the linked proof set $S=u/l$. Choose
$$
           W<\sqrt{\Gamma}<B .
$$
Use eight blocks of equal length. Subdivide each into $M$ equal cells, with $M$ even. On the central fraction $1-\mu$ of each cell use the increasing affine coordinate $s\in[0,1]$ and define
$$
             d=s(1-s),\qquad D=d/(d+\xi).
$$
Elsewhere set $D=0$. Choose $\mu,\xi>0$ small enough for $\mu<\delta/2$ and
$$
             p=\int_0^1 D^3\,dS>W/\sqrt\Gamma .
$$
This is independent of $M$. Set $g=D^3/p$, $G(S)=\int_0^S g\,dS$ and
$$
             m_0=\omega g,\qquad c(\omega)=\sqrt{\Gamma-\omega^2/p^2}.
$$
In particular $c$ has a strictly positive lower bound.

Number blocks $i=0,\ldots,7$ and cells $j=0,\ldots,M-1$ within each block. Take the signs
$$
           (\sigma_i)=(+,-,-,+,-,+,+,-),\qquad e_j=(-1)^j .
$$
Their block polynomial $\sum_i\sigma_i X^i=(1-X)(1-X^2)(1-X^4)$ gives $\sum_i\sigma_i i^k=0$ for $k=0,1,2$. Use
$$
                    k_0=\sigma_i(e_j c(\omega)+b(\omega))D^2                \tag{1}
$$
with a small bias $b$ chosen below. Because the same profile occurs in each block apart from its sign, we have
$$
               \int k_0=\int S k_0=\int k_0 G=\int S k_0 G=0.             \tag{2}
$$
Indeed at the same local argument in each block $G$ differs from its first-block value by $i/8$. Thus each integrand after removing the block sign is a polynomial of degree at most two in $i$ at fixed local argument. Here the unmarked integrals use $dS$ on the full unit interval.

Let $P,Q$ be the primitives starting at zero of $\sigma_i e_jD^2$ and $\sigma_iD^2$, respectively. We have $\|P\|_\infty\le1/(8M)$ by the alternating equal cells. The $L^2$ norm of $Q$ is bounded below uniformly since $Q(1/8)\ge p/8$ and $Q$ is $1$-Lipschitz. Fix $A=1/M$ and choose the unique positive root of
$$
                 \|c(\omega)P+b(\omega)Q\|_2^2=A .                         \tag{3}
$$
For all sufficiently large $M$ the constant term after subtracting $A$ is strictly negative, so there is such a unique root. It is smooth and uniformly $O(M^{-1/2})$. This holds the length correction fixed over all rates, while changing the pointwise signed amplitude in (1) by arbitrarily little.

The desired curvature on the middle path is $K=-\Gamma D^6$. Away from $D=0$ take the second form entries $(k_0,m_0,n_0)$ with $n_0=(m_0^2+K)/k_0$. For $b=0$ the shape matrix is
$$
     \begin{pmatrix}D&0\\0&D^2\end{pmatrix}
     \begin{pmatrix}
       \sigma_i e_j c&\omega/p\\
       \omega/p&-\sigma_i e_j c
     \end{pmatrix}
     \begin{pmatrix}D&0\\0&D^2\end{pmatrix}.
$$
The middle matrix has norm $\sqrt\Gamma$. For the actual bias, the last diagonal entry of the full shape matrix is
$$
                      -\frac{c^2D^4}{\sigma_i(e_j c+b)} .
$$
All entries change by uniformly $O(M^{-1/2})$ from the unbiased formula, including at the ends by zero continuation. Fix $M$ sufficiently large that $A<\delta$ and the curvature norm has a strict uniform margin below $B$.

## 2. Exact seat data and common width

Apply the six end equations (4) of the four-pulse proof with these new functions. In their notation $f=cP+bQ$ and $\tau=\omega G$ at the base data. Equations (2), (3) and $\int g=1$ give all six limiting rows, including the last two from $\int k_0 G=\int S k_0 G=0$. Vary $k$ and $m$ smoothly on a compact subinterval inside one chosen pulse. The diagonal blocks of the limiting derivative have weights
$$
         1,\quad 1-S,\quad \int_S^1 f,\qquad
              1,\quad\int_S^1 k_0,\quad\int_S^1(1-v)k_0(v)\,dv ,
$$
up to signs. Each triple is independent there since $k_0$ is nowhere zero on that interval. The same six variations can be fixed for all $\omega$. Indeed on this interval $k_0$ is a nonzero scalar times a fixed function. Modulo the first two weights of the first triple the third scales by this scalar, as follows by differentiating twice. In the second triple the last two weights scale by this scalar modulo constants. Thus the compact-parameter inverse argument in that proof gives exact seats with $O(\epsilon)$ changes on this compact subinterval. All strict bounds persist.

For clarity, the width calculation must use the **new** curvature profile, whose normalization depends on the affine cell coordinate. On each pulse take
$$
 l_p=l(1-\mu)/(8M),\qquad Y=x/l_p,\quad
  H=1+\tfrac12\Gamma x^2 D^6,\qquad
             g_{\rm mat}=H^2du^2+dx^2,\quad K=-\Gamma D^6/H .
$$
Use $H=1$ on gaps. Write $(k,m,n)=(d^2 U,d^3 V,d^4 Z)$ as in Section 3 of the linked proof, replacing its last scalar by
$$
           Z=(V^2-L^2/H)/U,\qquad L(s)=\sqrt{\Gamma}/(d+\xi)^3.
$$
The two transport equations (6) are unchanged with $Z$ in place of the old last scalar, including the derivative of $L$ inside $Z_s$. The principal matrix after factoring $d/H$ is
$$
         \begin{pmatrix}0&1\\-Z/U&2V/U\end{pmatrix}.
$$
The variables $(V\pm L/\sqrt H)/U$ still diagonalize it with exchanged characteristic speeds. The explicit derivatives of $L$ give only smooth source terms because $\xi$ is fixed and positive. The initial $|U|$ is uniformly bounded away from zero on every closed pulse. Thus the same short-interval transport estimates apply on a common positive $Y$ interval. In detail, a compact neighborhood of the data stays separated from $U=0$ and from equality of the diagonal variables. The speeds have factor $d$ at the endpoints. Successive transports with frozen preceding speeds and sources retain uniform bounds through any fixed three spatial derivatives on a sufficiently short interval by differentiating along the characteristics. Their differences contract in the uniform norm using the first derivative bound. Interpolation and the equations give continuous dependence through two derivatives. The shape entries and first derivatives vanish at the pulse ends, so the integrated maps join to the flat gaps in $C^3$.

Choose a smaller positive width so the strict shape norm bound persists uniformly. The Christoffel symbols are $O(\epsilon)$ for these fixed pulse choices and $H=1+O(\epsilon^2)$. As in the four-pulse proof the derivative differs from its initial frame by $O(\epsilon)$, while the full second derivative in any unit material direction stays strictly below $B$ with a uniform margin. On the convex rectangle the resulting chord lower bound $1-O(\epsilon)$ times label separation and the one-sided Taylor estimate at a nearest label give embedding and reach strictly above $1/B$. The area fraction tends to $1-\mu$. This proves the assertions at a fixed choice of pulses, without passing to any limit in the metric.

The scaled graph description in Section 4 of the four-pulse proof still holds with the new $f,G$ and the corresponding primitive of $f$. In particular a strict rate margin below the allowed curvature can be retained on a small positive-width chart for joining the strip to a larger surface. A solution on the two free sides is a further requirement.
