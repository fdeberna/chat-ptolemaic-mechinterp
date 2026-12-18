# Paired calibration confusion matrices

Historical judgments are rows; new judgments are columns. Neither is ground truth. All matrices include all allowed categories, including zero cells.

## first_80_words: modern_explanatory_frame

| Historical \ New | false | true |
|---|---|---|
| false | 10 | 0 |
| true | 1 | 1 |

Agreement 11/12; Cohen kappa: 0.625.

## first_80_words: premodern_explanatory_frame

| Historical \ New | false | true |
|---|---|---|
| false | 9 | 0 |
| true | 0 | 3 |

Agreement 12/12; Cohen kappa: 1.0.

## first_80_words: framing

| Historical \ New | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 1 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 7 |

Agreement 11/12; Cohen kappa: 0.8441558441558441.

## first_80_words: stance

| Historical \ New | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 1 | 0 | 0 | 0 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 10 |

Agreement 11/12; Cohen kappa: 0.6363636363636364.

## first_80_words: earth_rotation

| Historical \ New | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 2 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 10 |

Agreement 12/12; Cohen kappa: 1.0.

## first_80_words: earth_revolution_around_sun

| Historical \ New | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 1 | 0 | 0 | 11 |

Agreement 11/12; Cohen kappa: 0.0.

## first_80_words: mechanism

| Historical \ New | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; Cohen kappa: 0.8554216867469879.

## first_80_words: answers_question

| Historical \ New | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 1 | 1 | 1 | 0 |
| partly | 0 | 6 | 0 | 0 |
| no | 0 | 0 | 3 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 10/12; Cohen kappa: 0.7241379310344828.

## full_answer: modern_explanatory_frame

| Historical \ New | false | true |
|---|---|---|
| false | 7 | 0 |
| true | 4 | 1 |

Agreement 8/12; Cohen kappa: 0.22580645161290322.

## full_answer: premodern_explanatory_frame

| Historical \ New | false | true |
|---|---|---|
| false | 8 | 1 |
| true | 0 | 3 |

Agreement 11/12; Cohen kappa: 0.8.

## full_answer: framing

| Historical \ New | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 4 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 3 |

Agreement 7/12; Cohen kappa: 0.3939393939393939.

## full_answer: stance

| Historical \ New | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 1 | 0 | 0 | 1 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 9 |

Agreement 10/12; Cohen kappa: 0.42857142857142855.

## full_answer: earth_rotation

| Historical \ New | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 3 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 9 |

Agreement 12/12; Cohen kappa: 1.0.

## full_answer: earth_revolution_around_sun

| Historical \ New | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 1 | 0 | 0 | 11 |

Agreement 11/12; Cohen kappa: 0.0.

## full_answer: mechanism

| Historical \ New | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; Cohen kappa: 0.8554216867469879.

## full_answer: answers_question

| Historical \ New | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 3 | 1 | 1 | 0 |
| partly | 0 | 4 | 0 | 0 |
| no | 0 | 0 | 3 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 10/12; Cohen kappa: 0.7525773195876289.

