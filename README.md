[![The Moon and the Sun on Kushan coins. Khyber 32 and two pierced coppers.](assets/cover.svg)](Kushan-study.pdf)

<p align="center">
  <strong><a href="Kushan-study.pdf">Read the 17-page study</a></strong>　·　
  <a href="https://github.com/jgs/kushan-coins-khyber-32/archive/refs/heads/main.zip">Download the photo viewer</a>　·　
  <a href="EVIDENCE.md">Methods</a>　·　
  <a href="SOURCES.md">Sources and credits</a>
</p>

## Which coin is different?

Look at the space between each figure and the rim. On **31** and **33**, long standards frame the pair. On **32**, two short inscriptions occupy that space. Why did all three appear together under the same warrior type?

| 31 | 32 | 33 |
|:---:|:---:|:---:|
| ![Two figures holding long outside standards](images/khyber-31.png) | ![Short side legends and an inward reaching hand](images/khyber-32.png) | ![Two warriors with tall outside implements](images/khyber-33.png) |

B. K. Afridi and M. N. Qazi, [2025, p. 1704](https://tpmap.org/submission/index.php/tpm/article/download/3676/2736/8182#page=16), [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). Complete reverse photographs arranged in numerical order.

**My reading of photograph 32 is Mao at left and Miiro at right, the Moon and the Sun.** On the earlier pierced coppers, the identity of the two figures remains open. The photographs below show why the same question leads to different answers.

> **18 December 2026 · Acknowledgement**
> Joe Cribb agrees that the photograph above no. 32 in the Huvishka paper (p. 1704) shows the Mao–Miiro type. Personal communication, 17 December 2026, cited with permission. This agreement concerns the pictured gold reverse alone. Priority, the exact variety and the identities on the two coppers remain open.

[Which no. 32?](SOURCES.md#two-catalogues-two-photographs) The same authors also published a Kanishka I catalogue. Its no. 32 shows Oesho.

## 01　Khyber 32 · Huvishka gold

Compare the arc beside the left shoulder, the radiating marks behind the right head and the inward reach of the hand with BM 1264. The labels on this reference type read **ΜΑΟ** and **ΜΙΙΡΟ**. The resolution of photograph 32 limits how many individual letters we can check.

| BM 1264 · Moon and Sun | BM 1126 · Skando-Komaro and Bizago |
|---|---|
| ![Huvishka portrait, then the celestial pair](images/bm-1264.png) | ![Huvishka portrait, then warriors with standards and longer labels](images/bm-1126.png) |

[Cribb and Bracey, II, pp. 501 and 526–527](https://zenodo.org/records/17184078). Photographs © 2025 The Trustees of the British Museum, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

**Proposed match** — Huvishka 116, E.G2-ii 1C/2c, provisionally Göbl 295. The celestial type is well documented. The question concerns the photograph printed above number 32. The original register could help distinguish an attribution problem from a misplaced image or group heading. Priority for this observation remains open.

<details>
<summary><strong>How much does the portrait on the other side tell us?</strong></summary>

Among 24 comparisons, BM 1266 and BM 1264 took the top two places in all 24 tests that hid a quarter of the outer ring. They did so in 18 of 24 tests that hid half. The windows overlap. These counts measure sensitivity to masking.

BM 1266 shows the Sun alone. The king’s portrait helps narrow the search, but identifying the pair requires evidence from the reverse. [Inspect the measurements and limitations](EVIDENCE.md#photograph-32-and-die-comparisons).

</details>

## 02　Two pierced coppers · Attributed to Wima Takto

| British Museum 1922,0423.27 · BM 603 | CNG 354, lot 292 |
|---|---|
| ![Enthroned king followed by the two standing figures, small hole near rim](images/bm-603-vol1.png) | ![Two standing figures followed by enthroned king, large hole near centre](images/cng-354-292.jpg) |

Left photograph © 2025 The Trustees of the British Museum, [Cribb and Bracey I, fig. 3.20](https://zenodo.org/records/17184078), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Right photograph © Classical Numismatic Group, LLC, [www.cngcoins.com](https://www.cngcoins.com/Coin.aspx?CoinID=287824).

**Two standing figures, unidentified.** Both coins have one hole. One cuts the rim and the other interrupts the space between the figures. Attachment is plausible. The holes alone cannot tell us when they were made or whether either owner wore the coin as an amulet.

The visible sequence **…ΟΟΑΝΑΧΑΟ…** has no secure interpretation here. The longer reading tested in the study, especially the initial ΤΑΡ, is tentative. The surviving letters fit neither a straightforward pair of celestial names nor a secure identification of the figures.

| In the [illustrated study](Kushan-study.pdf) | What to look for |
|:---|:---|
| **05–08** · Heads and shoulders | The seated ruler, a possible cap, the crescent and the Peshawar reliquary |
| **09–11** · Dress and pose | Cloaks, tunics, hands, sword, boots, ground line and a possible staff |
| **12–13** · Bactrian legend | Tests of a name, a victory title and two separate labels |
| **14–15** · Perforations | Hole position, wear, first documentation and selective survival |
| **16–17** · Assessment | What could change the reading, bibliography and photograph credits |

## Inspect the photographs and rerun the checks

1. [Download the archive](https://github.com/jgs/kushan-coins-khyber-32/archive/refs/heads/main.zip) and extract it. Keep the `images` directory beside `Kushan-study.html`.
2. Open [Kushan-study.html](Kushan-study.html) locally in a browser. Select a photograph to zoom, **Fit** for the full frame and **Esc** to return.
3. From the extracted directory, run the offline check with Python’s standard library.

```sh
python -B verify.py
```

The [script](verify.py) checks all 24 photograph hashes and recomputes portrait rankings, masking results, emblem overlap and circular name comparisons from the [tables](data). The [methods](EVIDENCE.md) explain which original inputs the optional registration step requires.

**Can you help?** I would welcome an earlier published attribution of photograph 32, the original register, or another photograph of copper type 052 with the heads and upper legend intact. [Share a reference](https://github.com/jgs/kushan-coins-khyber-32/issues).

---

Anxo ([@jgs](https://github.com/jgs)) · Independent research assisted by Codex and Claude Fable 5.2 · Study v1.1, 18 December 2026 · [Original edition](https://github.com/jgs/kushan-coins-khyber-32/blob/8737606631dcd2ac5cf603b9a0ca067bd4dddaf7/Kushan-study.pdf)

This noncommercial study includes photographs under different terms. Check [credits and reuse](SOURCES.md) before sharing images separately.
