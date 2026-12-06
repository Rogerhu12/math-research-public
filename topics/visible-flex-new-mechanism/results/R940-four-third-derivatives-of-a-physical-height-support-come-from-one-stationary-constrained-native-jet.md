# Four third derivatives of a physical height support from one constrained native jet

Let $Y(s,u)=(C(s,u),Z(s,u))$ be a Cartesian parametrization, with $C$ horizontal, and $n(\phi)=(\cos\phi,\sin\phi)$. Suppose the outward horizontal normal has nonzero length and the map from $(s,u)$ to physical height and horizontal normal angle $(z,\phi)$ has nonzero Jacobian. The native section can then be written locally as a support $h(z,\phi)$. Work on each $C^3$ material piece separately.

Set $t=\partial_\phi n$, $p=h_z$, $a=(s,u)$, and introduce the scalar function
$$
 L(z,\phi,a,p)=n(\phi)\cdot C(a)-p(Z(a)-z).
$$
At the actual point $Z(a)=z$ and $n\cdot C_a=p Z_a$. Thus $L_{a,p}=0$ and $h=L$. For $i=z,\phi$ let $a_i$ be the corresponding column of the inverse height-angle Jacobian, $p_i=h_{zi}$, and $J_i=(e_i,a_i,p_i)$ the lifted tangent to the stationary graph. Differentiating stationarity gives $D^2L[J_i,e_\mu]=0$ for every internal coordinate $\mu$. Terms proportional to an internal second derivative in the third derivative of the composite therefore vanish. The complete formula is
$$
 h_{ijk}=D^3L[J_i,J_j,J_k].
$$
The identity also holds with a merely $C^2$ stationary graph on a $C^3$ piece, by first differentiating $D^2 h=D^2 L[J_i,J_j]$.

Write $\epsilon_i=1$ for $i=\phi$ and $0$ for $i=z$. In native Cartesian terms the right side equals
$$
\begin{aligned}
 &(n\cdot C'''-pZ''')[a_i,a_j,a_k]\\
 &+\sum_{\rm cyc}\big(\epsilon_i\,t\cdot C''[a_j,a_k]-p_iZ''[a_j,a_k]\big)\\
 &-\sum_{\rm cyc}\epsilon_i\epsilon_j\,n\cdot C'[a_k]
   -\epsilon_i\epsilon_j\epsilon_k\,t\cdot C.
\end{aligned}
$$
Taking the four ordered triples $zzz,zz\phi,z\phi\phi,\phi\phi\phi$ gives all the derivatives needed to bound the variations of $h_{zz}$, $h_{z\phi}$ and $\rho=h+h_{\phi\phi}$. In particular,
$$
 \rho_z=h_z+h_{z\phi\phi},\qquad
 \rho_\phi=h_\phi+h_{\phi\phi\phi}.
$$
No derivative of the inverse material chart beyond its first derivative enters the enclosure.

On a target rectangle choose its center $(z_c,\phi_c)$. Enclose its stationary center using the original two-equation interval contraction for height and normal angle. Enclose the physical third derivatives over every material rectangle that can map to the full target rectangle. For a trace $H$ with derivative intervals $D_z,D_\phi$ this gives
$$
 H(z,\phi)\in H(z_c,\phi_c)+(z-z_c)D_z+(\phi-\phi_c)D_\phi.
$$
Use a local angular lift through each target rectangle that crosses the period seam. The line-integration argument remains valid across finitely many material interfaces with common two-jets. The intersected enclosure of the original support and this center estimate is valid wherever the height-angle inverse exists. When aggregating source boxes, the center and the full rectangle require separate incidence checks. A box that does not contain the inverse image of the center can still contribute to a derivative enclosure.

The implementation applies these operations to the real original biquintic shoulder and checks a translated family of exact circular sections in two sheared coordinate charts. The previous two-ended angular forcing calculation, run 47608064191, examined 854,021 unresolved cells of the actual lower focal belt and decided another 5,243. The remaining 848,778 miss only the positive signed determinant in the selected convention. The minimum enclosed support radius there exceeded .364200447. Of the unresolved cells 238,134 intersect an initial compact correction and 610,644 lie outside all those supports. No strictly negative focal determinant was certified. The run took 786.376607538 scientific seconds. Artifact 15970857833, 211,329 bytes, SHA-256
`5ae27cea7b384c301926ab9fdab896bbeb508c5be85b99c066895c672bfb5bf0`, contains the exact new height partitions and unresolved angular indices. The input for the third-derivative computation comes from these remaining cells.
