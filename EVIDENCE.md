# Evidence and methods

[Illustrated study](Kushan-study.pdf) · [Sources](SOURCES.md) · [Tables](data)

## Photograph 32 and die comparisons

**Source check, 18 December 2026.** The relevant plate is on p. 1704 of the [Huvishka paper](https://tpmap.org/submission/index.php/tpm/article/download/3676/2736/8182#page=16). In the PDF checked here (SHA-256 `a02b630a45c4af808a71cfd0f6d949ca2c20e8ccf8deef303a85fc226f8169a2`), I compared the decoded image samples from the six photographs of nos. 31–33 with the corresponding repository PNGs. All six matched exactly. For no. 32 the portrait is 247 × 241 pixels and the reverse is 247 × 242. The match checks image provenance. It cannot resolve the ancient identity on its own.

[Joe Cribb’s agreement](SOURCES.md#two-catalogues-two-photographs) concerns the Mao–Miiro attribution. The tests below address separate questions about individual letters and dies.

The king’s pronged club, diagonal diadem ends and outer lettering help compare the portrait. The catalogued expansion ϷΑΟΝΑΝΟ ϷΑΟ ΟΟΗϷΚΙ ΚΟϷΑΝΟ gives “King of Kings, Huvishka, Kushan”. This is a type reading. The plate cannot verify every letter.

For the opposite face, compare the angular middle and lower circle on the left with ΜΑΟ, read anticlockwise. Compare the parallel strokes, loop and lower circle at right with ΜΙΙΡΟ, read clockwise. The two short fields make sense beside the left shoulder arc and the right radiating surround. Check the longer legends and external standards on 31 and 33. A line below the feet can occur on both types.

The portrait exercise fits the interior first. It optimises translation, rotation and uniform scale with normalised contrast and gradient magnitude, refining inside a radius of 74 pixels around (120,120). The locked fit predicts contrast on the ring at radii 86–108. Each of twelve 30° sectors contributes one correlation at each filtering scale. A mean of these twelve values is a descriptive score. The filters blur across region boundaries, and the candidates were selected for comparison.

- [Fits](data/Khyber32-fit.tsv), [outer sectors](data/Khyber32-outer.tsv), [direct comparisons](data/Khyber32-cross.tsv). Taking BM 1264 as the starting portrait gives inner correlation 0.78 with 1266 and 0.20 with 1263. This relationship survives removal of photograph 32.
- Withhold each possible run of one, three or six adjacent sectors. Both BM 1264 and 1266 occupy the first two places in 24, 24 and 18 of 24 windows respectively. There are twelve starting angles and two scales. Each run overlaps neighbouring runs. There is no calibrated threshold for a common die.
- **Exploratory reverse comparison.** Against Spink 402 lot 6, 39 manually selected [border beads](data/Khyber32-dots.tsv) permit 39 [cyclic shifts](data/Khyber32-shifts.tsv). The figure-consistent shift has mean residual 2.46 pixels versus 3.04 for the nearest shifts. [Inner landmarks](data/Khyber32-marks.tsv) miss by 1.4–5.5 pixels. The marking was unblinded. Missing beads, differences above the rim and repeated production patterns could affect the result. A second annotation made without seeing these choices and comparison of genuine die flaws are needed before asserting a die link.

## Reading the copper without assuming the names

The provisional text is ΤΑΡΟΟΑΝΑΧΑΟ […]. A conservative rendering is ⟨Τ?⟩Α⟨Ρ/Γ⟩ΟΟΑΝΑ×ΑΟ […]. The two photographs cannot each sustain every sign. Another sign after the final omicron might be Α, Ρ or Ϸ. The space available does not justify expanding a royal title. A celestial image could in principle carry a royal legend instead of labels.

**Spacing.** Fit a circle to positions 6–11, ΑΝΑΧΑΟ. The [widest shared angular interval](data/BM603-pitch37.tsv) is 6–7, Α to Ν, at 42.32° and 45.24°. The right boot projects into that sector on both pieces. The two Οs at positions 4–5 on BM span only 16.53°, the shortest measured interval there. The proposed editorial division remains possible, but spacing gives it no special support. On CNG we cannot verify the two Οs independently.

**Placement.** The [body axis](data/BM603-axis37.tsv) through the top midpoint and inner feet passes close to position 8, Α. Varying the lower reference and perturbing coordinates by ±2 or ±6 pixels keeps 7 on the right and 9 on the left. Position 8 can change sides. This motivates testing breaks after 7 and 8 if the two names each occupy a side.

**Direct check.** [ΜΙΙΡΟ and ΜΑΟ](data/BM603-celestial37.tsv) have only eight letters together. Even discarding positions 1–3, the surviving ΟΟΑΝΑΧΑΟ differs in at least five places with the Sun on the right and the Moon on the left, allowing each name to reverse. The layout corresponding to ΜΙΙΡΟΟΑΜ differs in seven. The longer Greek ΗΛΙΟΣ and ΣΑΛΗΝΗ combination differs in at least eight of eleven across both orders and directions. A literal reading of the familiar divine names is a poor explanation for this transcription.

## Competing readings

| Proposal | Why test it? | Where it fails |
|---|---|---|
| A local name, title or paired labels in a running text | The script and coin genre support all three. Huvishka even shows an official named with his rank alongside Nana, II p. 559. | No full defensible match. A physical word break at Ο–Ο is unconfirmed. |
| [ΒΙΖ]ΑΓΟ ΟΑΝΑΔΑΟ, interpreted as Viśākha and Vanant | [Smith 1898, pp. 136–137, VII](https://upload.wikimedia.org/wikipedia/commons/c/cf/Journal_of_the_Asiatic_Society_of_Bengal_%28IA_journalofasiatic6718asia%29.pdf#page=146) reported ΑΓΟ from the object. Its three differences fall exactly at 1, 3, 9. | He restored ΒΙΖ. The cross and the name of the partner are debated. A separate armed pair Skando-Komaro and Bizago has more letters and generally long outside implements. |
| A victory compound | [Sims-Williams, nos. 299–304](https://www.austriaca.at/0xc1aa500d_0x002492f3#page=70) supports comparisons with Wanak, Wanafar, Wanekhan and Wanu-saw. The longer Shahr-wanind shares ΑΡΟΟΑΝ. | The name elements have distinct formations. Wanu-saw's proposed meaning cannot be transferred. ΟΑΝΙΝΔΟ “victorious” needs three changes within ΟΑΝΑΧΑΟ alone. |
| ΒΑΓΟΟΑΝΟ ϷΑΟ, a conjectural Bag-wan plus king | [No. 52, Kara Tepe B3](https://www.austriaca.at/0xc1aa500d_0x002492f3#page=13) connects religious and possible victory vocabulary. | Τ/Β, Ρ/Γ, Α/Ο, Χ/Ϸ disagree. Harmatta separated a title and name, Livshits considered a month, and Sims-Williams questioned the completeness. A free Χ/Ϸ interchange would assume the very title to be tested. |
| A repetition of Wima's name and “Kushan” | Claude Fable 5.2 suggested comparing ΤΑΡΟΟ with ΤΑΚΤΟΟ. Compare the [Dašt-i Nāwur inscription](https://refubium.fu-berlin.de/bitstream/handle/fub188/44467/Dissertation_Publikationsfassung.pdf#page=430). | Change Ρ to Κ and insert Τ. ΑΝΑΧΑΟ then matches only the last position of ΚΟϷΑΝΟ. The full form ΟΟΗΜΟ ΤΑΚΤΟΟ ΚΟϷΑΝΟ exceeds 16 letters. Even the shortened control needs six changes. |
| Great saviour, son of god, king of kings, righteous, just, powerful | Royal comparanda and [βαγοπορο discussion](https://ora.ox.ac.uk/objects/uuid%3A9f5ecc8b-54ce-41ca-851a-056fbf579c02/files/rs1784p12b#page=14). | No full sequence in the test. The existence of a title in Gāndhārī does not license a novel Bactrian spelling. |
| ΤΑΡΟ as a locative, or ΤΑΡΟ as Tir | A later adverb exists. A stellar name could pair with Vanant. | The adverb lacks a coherent clause. ΤΙΕΡΟ requires changes and still leaves the other figure unresolved. |
| An early dialect or corrupted model | [Sims-Williams on Bactrian](https://www.iranicaonline.org/articles/bactrian-language/) explains script and sound developments. The nearby light bull/camel issue 050 already transmits a corrupt Greek legend. | An error-prone regional precedent allows multiple explanations. There is no demonstrated local series in which Χ regularly stands for Ϸ or ΑΧΑ for ΙΝΔ. The proposed blend *ϷΑΡΟΟΑΝΑΧΑΟ simply copies the unknown portion. |
| A divine blessing, victory charm or claim to invincibility | Rabatak and royal victory comparisons establish the themes in Kushan royal discourse. | No secure verb, dedicatory construction or complete epithet here. Reuse cannot provide the words. |

The [phrase table](data/BM603-decision-circular.tsv) includes controls that deliberately fail the length rule. The [title screen](data/BM603-decision-titles.tsv) records minima over possible rotations with a gap of length 0–5, comparing eleven visible positions. A clockwise string and its reversal are separate trials. The other element may be a quotation, an inflected or damaged word, a late personal name or a control. A good numerical fit alone is insufficient.

The [bridge](data/BM603-decision-bridge.tsv), [overlap](data/BM603-decision-overlap.tsv), [restricted rearrangements](data/BM603-decision-controlled.tsv) and [shuffle](data/BM603-decision-shuffle.tsv) record tests of accidental matches. These tables summarise the search and do not redistribute a complete Bactrian dictionary.

## Central trace and other regional types

| Control | Diagnostic feature | Implication |
|---|---|---|
| Soter Megas series, BM 376, pp. 412–414 | Compact mark with branches | A vertical by itself does not recover this tamga. |
| Gandhara 043, BM 521, pp. 426–427 and [Triton XXV, 6304](https://www.cngcoins.com/Lot.aspx?LOT_ID=55384) | Long shaft beside Zeus, crossing the arm | Look above and below the hand for the same line. |
| Gandhara 045 A, Bern 29 and Mathura 046, BM 546, pp. 428–429 | Staff by a raised hand on the tentative Oesho type, sceptre clear of the body on the Zeus type | These are strong contemporary controls for how the engraver separated hand, staff and torso. Mint assignments are provisional. |
| Wima Kadphises, BM 627, p. 443 | Forked device beside the king | Later control for a recognisable terminal. |
| Azilises, [HCR57055](https://hcr.ashmus.ox.ac.uk/coin/hcr57055), [HCR57059](https://hcr.ashmus.ox.ac.uk/coin/hcr57059), [HCR57064](https://hcr.ashmus.ox.ac.uk/coin/hcr57064) | Two standing Dioskouroi, standards on the outside, other lines between the bodies | An earlier regional pair with arms and weapons. The reverse inscription gives royal information even with two figures. |
| Zeionises, [CNG 498, 219](https://www.cngcoins.com/Lot.aspx?LOT_ID=43136) and [543, 242](https://www.cngcoins.com/Lot.aspx?LOT_ID=100427) | Arm raised to crown the other figure | No corresponding high arm can be securely traced here. [542, 274](https://www.cngcoins.com/Lot.aspx?LOT_ID=99485) appears to repeat 498, 219. |
| Huvishka, BM 1264 and [Swabi 89](https://coinindia.com/Swabi%20Hoard.pdf#page=9) | Compact low emblem, crescent, rays and named figures | The gold pair is a later comparison. The same combination is missing on the coppers. |

Use [the centre profiles](data/BM603-centre37.tsv) and [moving strips](data/BM603-centre37-scan.tsv). Average brightness down each strip, smooth horizontally and search between 30% and 70% of the span of the two outer peaks. Require at least 10 levels above both adjacent troughs. That choice favours the middle. [Whole-design fits](data/BM603-projection37.tsv) and [local predictions](data/BM603-local37.tsv) test whether the small offset from the middle is informative. A midpoint alone performs at least as well. These are highlights, not a tracing of ancient grooves.

The [projected emblem](data/Khyber32-box.tsv) test measures the share of a rectangular area covered by the actual opening. A rectangle is only a proxy for an emblem. The [profile reflection](data/BM603-profile-reflection.tsv), [pale edge](data/BM603-Peshawar-edge.tsv) and [light samples](data/BM603-Peshawar-light.tsv) test space around the heads. For the casket inspect the body near (520,1130) and (900,1120) on the original 2270 × 1719 photograph.

## Colour, suspension and scarcity

The [brightness samples](data/BM603-decision-colour.tsv) use 0.299 R + 0.587 G + 0.114 B on JPEG channel values. Compare [BM 879](images/bm-879.png) for uneven loss of detail. A photograph cannot separate wear from patina and lighting. See the [Canadian Conservation Institute guide](https://www.canada.ca/en/conservation-institute/services/preventive-conservation/guidelines-collections/metal-objects.html).

The [opening measurements](data/BM603-apertures.tsv) use equivalent circular diameters from projected areas. In the colour museum reproduction side 0 shows the king. In the auction photograph side 0 shows the pair. The [mass model](data/BM603-decision-mass.tsv) assumes uniform thickness. Deformation and displaced metal would change the mass calculation. The near-edge hole could spare both figures by design. Its placement cannot distinguish devotion to the king from devotion to the pair. The central opening could reflect a larger fastening or later repurposing.

Cribb and Bracey II lists BM 596–600 under 050 and 601–602 under 051. These seven entries span 3.18–4.18 g. The authors’ broad estimate of circulation for Wima’s coinage cannot date reuse of these individual pieces. A badge, special distribution, one owner, one maker or one shared deposit would require independent context. The auction provenance does not supply it.

## Reproduction limits

Run `python -B verify.py` from this folder without optimisation. For the optional pixel-level check, run `python -B register.py` in an environment with NumPy, OpenCV and SciPy. Tested with Python 3.11.9, NumPy 2.4.4, OpenCV 4.13 and SciPy 1.17.1. It recomputes two means each for BM 1126, 1263, 1264, 1266 and Khyber 31 and 33. Small numerical differences are possible.

The 24-comparison check starts from published sector values. Rebuilding all 24 fits from scratch requires the remaining source photographs. The copper tables document selected measurements, including manual choices. They do not automate the identification of deities or the collection of literary sources. [Original input hashes](data/Khyber32-hashes.tsv) use working filenames. In the tables, 603vol1.png denotes bm-603-vol1.png, 3540292-enlarged.jpg denotes cng-354-292.jpg and jp603.jpg denotes the linked colour reproduction of the museum specimen. The [distribution manifest](data/images.tsv) covers the images provided here.
