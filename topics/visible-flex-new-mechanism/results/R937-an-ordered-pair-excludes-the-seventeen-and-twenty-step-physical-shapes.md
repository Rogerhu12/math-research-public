# An ordered pair excludes the seventeen- and twenty-step physical shapes from the required reach

Consider the original R937 closed shell with the fixed eight-angle material. Two hard points $(0,4/5,47/40)$ and $(0,-4/5,-47/40)$ imply that the required reach is at least $r_h$, where $r_h^2=29097/4000000$. Use the same physical sheet at both moving points and radians in the derivative $X_\theta$. Set
$$
 t_A=\frac{43279504458100247}{54043195528445952},\qquad
 t_B=\frac{86514060880857011}{108086391056891904}.
$$
For each angular turn $p$ in the table take $A=(t_A,2\pi p)$ as source and $B=(t_B,2\pi p)$ as target. With $N=X_t(A)\times X_\theta(A)$, $d=X(B)-X(A)$, the directed tests verify $|N|^2>0$, $|d|^2>0$, $N\cdot d<0$ and the following rational lower bounds.

| Shape | Angular turn $p$ | Lower bound for $4r_h^2(N\cdot d)^2-|N|^2|d|^4$ |
|---|---:|---:|
| Seventeen accepted physical steps | $113/256$ | $557340517/4722366482869645213696$ |
| Seventeen accepted physical steps | $111/256$ | $7929883801/75557863725914323419136$ |
| Twenty accepted physical steps | $113/256$ | $2807885405/37778931862957161709568$ |
| Twenty accepted physical steps | $111/256$ | $2552479821/75557863725914323419136$ |

All four bounds are positive. Taking the positive square root and using the observed sign gives $2r_h(-N\cdot d)/|N|>|d|^2$. Thus $X(B)$ lies **strictly inside** the ball of radius $r_h$ centred at $X(A)-r_hN/|N|$. The rolling-ball requirement fails on each of these two physical shapes. Every single-sheet reparametrization of either shape preserves this physical violation. Further changes to the spatial embedding require their own test.

The seventeen-step calculations are in public run 46339739008, job 141588305187, artifact 15342010767 (SHA-256 83edddb6086371c3f2ce4dbbe6c61ef53cdfdf873c5c46fbef78e0e5aa8b43b0). The member directed-witnesses.json has SHA-256 cffa1cbcbd522b9f5e082b2dd6f4c44c489210333846d4bc42e6b6f847d26968. The twenty-step result was independently evaluated before the next four physical corrections in run 46341571792, job 141594223556, artifact 15342259130 (SHA-256 0e2e0902aa691512babe5b8a3c57330b540123e7b1f1a5ea801b38bad913dd1b). The two reversed orders at twenty steps gave negative squared tests. That job then retained four further corrections before a derivative check failed. The table concerns only the two shapes explicitly named.
