# Second strict continuous decrease on the same frozen toroidal metric

Astra session `3f95e8ce`, 2026-11-29. The R368 fitted field with 48 radial spans is the parent. The actual 96-span field is `8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76`, with coefficient hash `e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b`. Its complete reference, including the two end metric germs, has the same target identity `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275`. The source uses the physical C² periodic R358 inlet, the exact R351 curve with its directed moment bounds, and the same chosen noncircular receiver convention. The packet verifies that the fitted 48- and 96-span arches have identical physical cuff parameters $(-0.006131324942928282,0.000041020181336774844)$. Both complete physical endpoint two-jets and the exact inner tube are therefore fixed in the second refinement. The separate 24-span reference in the frozen target retains its original parameters $(-0.006056192175127315,0.00013272562961641574)$.

For the whole 96-span annulus the relative operator error lies in
$$
[0.0010736036632193208,\;0.0015001692753284258].
$$
The lower endpoint is a rigorous Rayleigh witness at the center of radial/angular cell $(186,3674)$ in the $2560\times4096$ product grid on the symmetry sector. The upper endpoint is the largest accepted enclosure and occurs in cell $(567,120)$ at $1280\times2048$. The R368 48-span field has a pointwise lower bound $0.0015030032625606396$. Consequently the **second full-domain decrease is strict**. The 24-span field's true lower bound $0.0024325539146907546$ already exceeds the 48-span full-domain upper bound $0.002420391145117301$. The retained donor's continuous Gram bound is $1.865606\,10^{-7}$; its unchanged contribution and the exact other patches preserve both strict comparisons on the complete registered families. The 96-span lower witness still exceeds $10^{-6}$.

At each cell the correlated consumer computes the true point first fundamental form and radial/angular derivative enclosures on the entire cell. It averages the exact same 181 material-angle reference traces, includes both possible germs in the end windows, and encloses both eigenvalues of the difference with respect to the fixed metric. Full D3 symmetry extends the sector to the entire annulus. The radial row is accepted only when **every** angular cell has upper bound below $0.001501500259298079$. The adaptive partition was

| Radial rows | Angular cells per row | Rows evaluated | Rows accepted | Rows refined |
|---:|---:|---:|---:|---:|
| 320 | 512 | 320 | 0 | 320 |
| 640 | 1024 | 640 | 26 | 614 |
| 1280 | 2048 | 1228 | 763 | 465 |
| 2560 | 4096 | 930 | 929 | 1 |
| 5120 | 8192 | 2 | 2 | 0 |

The independent terminal pass compared the actual row indices, in order, to the complete set of both dyadic children of each unresolved row. It also checked $8(26)+4(763)+2(929)+2=5120$ finest radial units, **5,410,816 accepted closed rectangles**, no remaining row, the extremizing original cell indices, and the two numerical endpoints in the original receipt. It read the actual original row ledgers through row 268 of the fourth level and completed all missing rows directly from the same interval-control and native PVA bytes in V8. An overlapping fourth-level row gave the identical upper bound $0.0015986922882866485$ in the original Node and V8 environments.

The exact packet is `b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498`. The source checks the hashes of that packet and the entire native payload, and independently hashes the flattened little-endian binary64 interval endpoints of each of the three actual tensors and the two complete native rows. A further independent check reconstructed the entire original 4,735,642-byte packet in V8 from these three complete transported tensors, preserving the original Python field order and real-number serialization. The regenerated whole-file SHA256 was exactly the registered packet SHA256. The reproduction driver runs the original directed `correlatedLevel` and writes every radial record. The complete scalar receipt is SHA256 `099b7beac5c3ff2717c981fe73bc26355f7c0c6d9fcd2197f8a6e2c05b7194ce`. A compact reproduction command is `node scripts/3f95_short_toroidal_second_decrease.cjs R358-manifest.json original-96-fitted-packet.json new-work-directory` (source commit `72ea50b9a50fc554ea73656ad63609bbb68415b9`).

The R368 continuous strong geometry inequalities were established for the 48-span member. The 96-span member requires its own geometry covering. This result concerns its metric.
