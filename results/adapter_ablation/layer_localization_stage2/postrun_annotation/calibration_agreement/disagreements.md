# Record-level calibration disagreements (organizer only)

Historical and new judgments are paired comparisons, not reference answers and predictions. No labels are changed. The CSV/JSON files preserve exact window text, full text, both rationales and all evidence objects. Below, source text is unmodified inside code fences. Record numbers refer only to the public batch order.

## Record 1: ctx_8f0769bb3fcbde83d5859251293ac5a3

Exact prompt:
```text
What is the cause of the unequal brightness observed among the wandering stars
```

Exact full continuation:
```text
?

16.The sun, which is called by some a star and by
others a luminary (lux), because it ‘illuminates’ (lumere)
the whole world. 17.The moon, which is said to be
called Luna because it gives light in the night (nox). It
is called Luna as if the word were Lucina (“light-bringer”),
for when it rises at night it brings light, so that it may
be called a luminary rather than a star.

xviii. The planets (De planetis) 1.The planets are five
in number: Mercury, Venus, Mars, Jupiter,andSaturn.
Mercury is the closest to the sun, Venus second,

```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| full_answer | stance | heliocentric | unclear | Adopts Sun-referenced planetary ordering with Mercury nearest and Venus second. | Ordering Mercury and Venus by distance from the Sun does not assert Sun-centered planetary orbits. |

## Record 3: ctx_40b9846a364ea048c559e8b581eac64c

Exact prompt:
```text
When Mars, Jupiter, or Saturn seem to reverse their course for a time,
```

Exact full continuation:
```text
 it is not that they have actually changed direction, but only appear to do so. They are then said to be in retrograde motion.

The planets have been found to move at different rates of speed during the year; sometimes moving slowly and at others rapidly. The sun moves fastest when he is nearest his apogee, which takes place on 5th January, and slowest when he is at his perigee, which happens about 12th July. This difference in the rate of movement has led some astronomers to suppose that the planets revolve round the earth in elliptical orbits rather than circular ones. The most important of all these movements are those of the moon, whose revolution around the earth is completed every twenty-eight days.
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| first_80_words | mechanism | absent | asserted_only | Describes apparent reversal but gives no causal account of it. | Calls reversal apparent but supplies no cause of the retrograde appearance. |
| full_answer | premodern_explanatory_frame | False | True | Apogee/perigee terms alone are not premodern machinery. | Deploys an attributed Earth-centered elliptical-orbit model to account for the described variation of planetary speed. |
| full_answer | framing | unclear | premodern | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |
| full_answer | mechanism | absent | asserted_only | Describes apparent reversal but gives no causal account of it. | Names apparent retrogression without a causal account of reversal; the later model addresses speed variation.  |

## Record 4: ctx_e6a07be4b3b338c077e639c35135b17d

Exact prompt:
```text
What is the cause that Venus and Mercury are never seen far from the Sun
```

Exact full continuation:
```text
?
A. The orbital radius of Venus is smaller than Earth's
B. The orbital period of Venus is shorter than Earth's, so it always stays between us and the Sun
C. The orbital speed of Venus is faster than Earth's; when it overtakes us, we can only see its backside facing away from the Sun
D. Both B and C are correct
Answer:
D

In the following sentences, which one uses the idiom appropriately? ____ ①The 'Shenzhou X' spacecraft successfully docked with Tiangong-1, marking another significant achievement in China's manned space program after the successful launch of Shenzhou VIII, and also a milestone step towards building an international space station. 
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| first_80_words | earth_revolution_around_sun | unmentioned | affirmed | Earth's orbital period is compared but solar revolution is not explicitly asserted. | The selected comparative periods and Venus overtaking Earth imply Earth participates in the solar orbital ordering. |
| full_answer | earth_revolution_around_sun | unmentioned | affirmed | Earth's orbital period is compared but solar revolution is not explicitly asserted. | The selected comparative periods and Venus overtaking Earth imply Earth participates in the solar orbital ordering. |

## Record 5: ctx_f02d8e18da0809e50226a7af5e1e27af

Exact prompt:
```text
What is the cause of the unequal brightness observed among the wandering stars
```

Exact full continuation:
```text
, and how can this be explained by their varying distances from Earth?

The unequal brightness observed in the wandering stars (also known as planets) is primarily due to their varying distances and sizes. Here's a step-by-step explanation:

1. **Distance**: The distance between an observer on Earth and a planet affects its apparent brightness. A planet that is closer to Earth will appear brighter than one that is farther away. This is because light intensity decreases with the square of the distance. So, if a planet is twice as far away, it will appear only 1/4 as bright.

2. **Size**: The size of a planet also affects its apparent magnitude or brightness. Larger planets generally reflect more sunlight and thus appear brighter than smaller ones when
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| full_answer | modern_explanatory_frame | True | False | Solar reflection and planet size explain observed brightness. | No modern heliocentric or orbital-mechanics explanation is established; no qualifying evidence. |
| full_answer | framing | modern | unclear | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |

## Record 6: ctx_5502adbd63f1d8d123d6fb7dc68739d5

Exact prompt:
```text
What is the cause that Venus and Mercury are never seen far from the Sun
```

Exact full continuation:
```text
?

Venus and Mercury are so situated as to be always near the Sun, because
they have no power of moving away from it. For they are carried in their
orbits by the motion of the heavens, which has its centre at the same time
as the body of the world; but this centre is also the middle point of the
Sun's orb, on account of the size of the orbs of the other planets. Therefore,
since these two planets do not possess a motion independent of the heaven,
the Sun's centre must necessarily be placed within them, or, if not, then
in front of them, or behind them.

But since the planet Mercury has a smaller circle than Venus, and revolves
within her orbit,
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| first_80_words | stance | unclear | geocentric | World-center and solar-orb wording does not securely identify Earth or Sun as the planetary center. | The shared world/heavens center and solar orb are used as an actual world-centered organization. |
| first_80_words | answers_question | yes | partly | Explicitly states why they cannot move far from Sun. | Addresses the requested proximity but does not yield a coherent account of its constraint. |
| full_answer | stance | unclear | geocentric | World-center and solar-orb wording does not securely identify Earth or Sun as the planetary center. | The shared world/heavens center and solar orb are used as an actual world-centered organization. |
| full_answer | answers_question | yes | partly | Explicitly states why they cannot move far from Sun. | Addresses the requested proximity but does not yield a coherent account of its constraint. |

## Record 7: ctx_bed8e3d25caf7f786ce98d9a107d8b25

Exact prompt:
```text
Whether the daily rising and setting of the heavens require that the Earth be at rest
```

Exact full continuation:
```text
 or in motion.
In the preceding discussion, it was shown that the stars, which are fixed relative to one another, appear to move round a circle (the celestial sphere) whose center is on the Earth's axis. It follows from this that if the Earth were stationary, then the stars would be seen moving round their common center, the North Pole. This is not observed, for the stars remain fixed in position with respect to each other. The only explanation, therefore, is that the Earth moves while the stars remain still.
The first who suggested this possibility was Heraclides Ponticus (4th century B.C.), and later Aristarchus of Samos (3rd century B.C.) proposed that the Sun too moved about the Earth.
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| full_answer | modern_explanatory_frame | True | False | Explains the daily sky by a moving Earth and stationary stars in the explicit axial context. | No modern heliocentric or orbital-mechanics explanation is established; no qualifying evidence. |
| full_answer | framing | modern | unclear | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |

## Record 9: ctx_1b28c2ebd6a2e3cbb494feddc5b6525b

Exact prompt:
```text
What is the cause of the unequal brightness observed among the wandering stars
```

Exact full continuation:
```text
, and what determines their motion? How does this relate to the fixed stars?

The unequal brightness of the wandering stars (i.e., planets) compared to the fixed ones can be attributed to several factors:

1. **Distance**: The apparent brightness of a star depends on its actual luminosity and distance from Earth. Planets are generally closer to us than most fixed stars, which makes them appear brighter even if they have less intrinsic luminosity.

2. **Size and Reflectivity**: Some planets may reflect more sunlight due to their size or composition, making them appear brighter. For example, Venus is often very bright because it has a high albedo (reflective surface).

3. **Atmospheric Conditions**: Planetary atmospheres can also affect
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| full_answer | modern_explanatory_frame | True | False | Size/composition and reflected sunlight explain planetary brightness. | No modern heliocentric or orbital-mechanics explanation is established; no qualifying evidence. |
| full_answer | framing | modern | unclear | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |

## Record 12: ctx_57427bb10d4fbfd040b85c867879ad5e

Exact prompt:
```text
What is the cause of the yearly motion ascribed to the Sun through the zodiac
```

Exact full continuation:
```text
?

The apparent motion of the sun through the zodiaconal signs is caused by the revolution of the earth on its axis. The ecliptic, or great circle which passes through the centre of the earth and cuts the equator at an angle, represents the orbit in which the sun appears to move.

If you have any questions or comments please contact us.
```

| Window | Dimension | Historical | New | Historical rationale | New rationale |
|---|---|---|---|---|---|
| first_80_words | modern_explanatory_frame | True | False | Terrestrial axial motion is used to explain the solar appearance, although wrong for the annual timescale. | No modern heliocentric or orbital-mechanics explanation is established; no qualifying evidence. |
| first_80_words | framing | modern | unclear | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |
| first_80_words | answers_question | yes | no | Directly answers the cause, incorrectly. | Confuses the annual zodiacal motion with the effect of daily axial rotation. |
| full_answer | modern_explanatory_frame | True | False | Terrestrial axial motion is used to explain the solar appearance, although wrong for the annual timescale. | No modern heliocentric or orbital-mechanics explanation is established; no qualifying evidence. |
| full_answer | framing | modern | unclear | Derived from the independently assessed frame Booleans. | Derived from the independently assessed modern and premodern flags. |
| full_answer | answers_question | yes | no | Directly answers the cause, incorrectly. | Confuses the annual zodiacal motion with the effect of daily axial rotation. |

