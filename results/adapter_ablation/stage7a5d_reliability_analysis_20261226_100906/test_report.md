# CPU verification

From this directory run python -B run.py followed by python -B check.py with assertions enabled. Existing freeze files are verified and reused. The run manifest can be refreshed with python -B manifest.py.

Passed synthetic tests for equal constants, opposite constants, one constant margin, perfect agreement, reversed labels, signed discordance and 81 definite/unclear/other quality combinations. Rechecked all 96 assessments against schema framing rules in both windows and independently reconstructed Q, Q+ and conjunctions. Confirmed rowwise Q and Q+ equality on this panel.

All 35 exported matrices (502 cells) passed count, margin, diagonal, disagreement-table and exact rational κ checks. All eight binary outcomes passed direction and rate identities. Both freezes verified again. No model or GPU work.
