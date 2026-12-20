

## 2026-12-20 22:54 UTC  AMB-069: the BBC Micro cannot reset the CRTC

The user pointed out that the BBC Micro ties the CRTC's RESET (pin 2) high, so no program on it can reset the
chip. AMB-069's label reason assumed a test could; it now says what a program can test instead (reading (b)
joins `clk_tl` to `rst_ma`, held low outside reset) and that the label becomes **new evidence** if the
simulation shows that makes no visible difference. The other **simulate** entries were checked for the same
assumption: none rests on a reset.
