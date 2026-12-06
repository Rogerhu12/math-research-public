# Tight shooting on the high strip

For the actual R422 branch at \(t=1,-1/16\le s\le0\), the regular amplitude lies within \(1.5\,10^{-9}\) of
\[
3.5137696354885-.0081948516837s+.0000397489789s^2-.0000001853009s^3.
\]
The high polynomial and the differentiated physical R395 energy integration are those of the two-face amplitude checker. Divide this negative interval into 16 closed cells of width \(1/256\). At each midpoint the derivative enclosure uses 3000 physical steps and the two endpoint-energy integrations each use 12000. The first-exit checks hold on every closed cell. Its two endpoint amplitudes are the displayed polynomial evaluated at the actual parameter, offset by the two fixed radii. The certified energy stays respectively below and above one, with minimum clearances \(7.9140\,10^{-10}\) and \(7.9002\,10^{-10}\). R422 continuous shooting and the central R427 root fix the regular branch throughout. The [checker](tight-shooting.mjs) and [short numerical record](tight-shooting-receipt.json) price this geometric input for the high short face. Its fourth moment away from the midpoint still needs a true comparison.
