# R2723. Strict full-sphere peak bounds at two late clocks of the original B metric

Fix the B initial position, its metric and the material labels. Let E be the maximum absolute relative Gram eigenvalue over the entire closed sphere, in ppb. At both clocks the following strict inequalities hold.

|Clock|R2663, every regular finite normal graph|R2675 true Cartesian position (R2723)|R2707 true Cartesian position (R2751, R2763)|
|---|---:|---:|---:|
|.972|E > .01797305|E < 1/56|**1/70 < E < 1/66**|
|1|E > .01490450|E < 1/69|**1/85 < E < 1/82**|

R2695 supplies the first column. Along its material asymptotic witness $v$, adding $hn$ to $Y$ increases squared tangent length by $h^2|dn(v)|^2+dh(v)^2$ for any height. The two later physical candidates bypass that obstruction. The last bounds also prove that these two R2707 positions still exceed .01 ppb.

**Certificate.** Append the archived R2663 54-pair field and either R2675's 72-pair field (indices 1,3), or R2707's 54-pair field (index 4 at both clocks), to the native earlier layers. Each candidate has the actual common pole, rim and waist jets. For a denominator m, form $g_B\pm m\cdot10^9(g_Y-g_B)$. Split each chart at every native radial knot. Use R2671's 640-bit Arb local Fourier/radial coefficient truncation and integer polynomial Gram products, including the regular pole limit. Deduct both radial and angular second-derivative interpolation reserves and the 2e−5 arithmetic reserve from the smaller sampled eigenvalue. Both signs pass on all 1,234 shoulder and 802 disk arcs. For the final candidates the minimum remaining shoulder/disk margins are 9.23081e−6 / .000294029 at .972 and 2.64244e−6 / .000246409 at 1. This proves the upper bounds.

For the opposite inequality test m=70 or 85. At a tensor node the lesser eigenvalue falls below −2e−5. Only the arithmetic reserve is needed at that node. Shoulder arcs 354 and 527, respectively, contain witnesses. Disk arcs 417 and 414 give independent ones. The JSON gives the signed matrix, angular/radial resolution, attaining node and measured eigenvalue.

The program commits and public runs are R2723 `156af58c70e1d1cc367713859d204c9b8592e771`, 48977259430, R2751 `547c7059a43cabcd35492b612953dd9761c36d12`, 48979869924 and R2763 `eda5922a1168aecb0d9259f91aea8d6d63869efb`, 48982083676. The original per-arc JSON SHA-256 values, shoulder then disk, are

```
R2723 .972
8fff9bb4e45223cf26a3b7e5c018c2abea852d53494b8af5fcbb198ce632e8b7
3a84ea269d74f2da0ee64e997fd9e58c5925e084f400d66bec9459f88cbbae54
R2723 1
e59ee0479fb553d93273c835b03123709135f23e557a6d6862e49cf16fa1740e
db84b1925e8d7a43ee35316a3bfb5c0f05d6d5fa411b88955a1ff0cf3f9dc911
R2751 .972
28bacacce04e16fddec077085a2922d16a536266a1fd3d24338c0fb2d6dd557d
0b56b2c02137d05de83d043eab999fa56f96bbd1e7807f2c5797e1300c54aee1
R2763 1
c8e0edaf9d560143980a1012fdfb6b4697f907f97b3b9f74ca62f5503fa71866
106211a532302da38174eaf2b34f704d4d6eaa0c989486f46cd5059aaf713dc9
```
