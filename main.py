#!/usr/bin/env python3
"""SOL 24h low call for make.fun's "Prediction: Solana's Lowest Price in the
Next 24 Hours" bounty.

Prints exactly one line: the predicted lowest SOL price in USD for the next
24 hours, with a short reason. The number is hardcoded from market research
at build time (2026-12-08 ~21:30 WIB): SOL ~$59.87, 24h range $58.68-$62.23,
down ~17% over 7 days on a crypto security selloff; daily lows Dec 7 $58.94,
Dec 6 $56.49, Dec 5 $53.02. The call $54.62 breaks the Dec 6 low while
staying above the Dec 5 capitulation low.

Revision: the call is factored into named constants so the printed line is
auditable against the research (the predicted low vs. the Dec 6 low it
breaks) instead of a bare string literal. Output is unchanged.

No network, no input, no file writes: deterministic stdout only.
"""

# Predicted 24h low, and the prior daily low the call breaks through.
LOW_USD = 54.62
DEC6_LOW_USD = 56.49

print(f"SOL lowest ${LOW_USD:.2f} \u2014 crypto security selloff extends the -17% weekly slide through the ${DEC6_LOW_USD:.2f} Dec 6 low.")
