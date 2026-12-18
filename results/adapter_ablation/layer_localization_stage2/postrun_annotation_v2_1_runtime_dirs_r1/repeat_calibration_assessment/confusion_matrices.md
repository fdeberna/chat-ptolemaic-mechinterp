# Pairwise confusion matrices

Rows and columns identify annotation sets, not truth and predictions. All allowed categories are retained, including zero cells.

## H vs C1: first_80_words, modern_explanatory_frame

| H \ C1 | false | true |
|---|---|---|
| false | 10 | 0 |
| true | 1 | 1 |

Agreement 11/12; κ=0.625.

## H vs C1: first_80_words, premodern_explanatory_frame

| H \ C1 | false | true |
|---|---|---|
| false | 9 | 0 |
| true | 0 | 3 |

Agreement 12/12; κ=1.000.

## H vs C1: first_80_words, framing

| H \ C1 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 1 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 7 |

Agreement 11/12; κ=0.844.

## H vs C1: first_80_words, stance

| H \ C1 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 1 | 0 | 0 | 0 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 10 |

Agreement 11/12; κ=0.636.

## H vs C1: first_80_words, earth_rotation

| H \ C1 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 2 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 10 |

Agreement 12/12; κ=1.000.

## H vs C1: first_80_words, earth_revolution_around_sun

| H \ C1 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 1 | 0 | 0 | 11 |

Agreement 11/12; κ=0.000.

## H vs C1: first_80_words, mechanism

| H \ C1 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; κ=0.855.

## H vs C1: first_80_words, answers_question

| H \ C1 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 1 | 1 | 1 | 0 |
| partly | 0 | 6 | 0 | 0 |
| no | 0 | 0 | 3 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 10/12; κ=0.724.

## H vs C1: full_answer, modern_explanatory_frame

| H \ C1 | false | true |
|---|---|---|
| false | 7 | 0 |
| true | 4 | 1 |

Agreement 8/12; κ=0.226.

## H vs C1: full_answer, premodern_explanatory_frame

| H \ C1 | false | true |
|---|---|---|
| false | 8 | 1 |
| true | 0 | 3 |

Agreement 11/12; κ=0.800.

## H vs C1: full_answer, framing

| H \ C1 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 4 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 3 |

Agreement 7/12; κ=0.394.

## H vs C1: full_answer, stance

| H \ C1 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 1 | 0 | 0 | 1 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 1 | 0 | 9 |

Agreement 10/12; κ=0.429.

## H vs C1: full_answer, earth_rotation

| H \ C1 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 3 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 9 |

Agreement 12/12; κ=1.000.

## H vs C1: full_answer, earth_revolution_around_sun

| H \ C1 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 1 | 0 | 0 | 11 |

Agreement 11/12; κ=0.000.

## H vs C1: full_answer, mechanism

| H \ C1 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; κ=0.855.

## H vs C1: full_answer, answers_question

| H \ C1 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 3 | 1 | 1 | 0 |
| partly | 0 | 4 | 0 | 0 |
| no | 0 | 0 | 3 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 10/12; κ=0.753.

## H vs C2: first_80_words, modern_explanatory_frame

| H \ C2 | false | true |
|---|---|---|
| false | 7 | 3 |
| true | 0 | 2 |

Agreement 9/12; κ=0.438.

## H vs C2: first_80_words, premodern_explanatory_frame

| H \ C2 | false | true |
|---|---|---|
| false | 9 | 0 |
| true | 0 | 3 |

Agreement 12/12; κ=1.000.

## H vs C2: first_80_words, framing

| H \ C2 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 2 | 0 | 0 | 0 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 3 | 0 | 0 | 4 |

Agreement 9/12; κ=0.629.

## H vs C2: first_80_words, stance

| H \ C2 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 0 | 0 | 0 | 1 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 11 |

Agreement 11/12; κ=0.000.

## H vs C2: first_80_words, earth_rotation

| H \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 2 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 10 |

Agreement 12/12; κ=1.000.

## H vs C2: first_80_words, earth_revolution_around_sun

| H \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 12 |

Agreement 12/12; κ=undefined.

## H vs C2: first_80_words, mechanism

| H \ C2 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; κ=0.855.

## H vs C2: first_80_words, answers_question

| H \ C2 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 2 | 1 | 0 | 0 |
| partly | 0 | 6 | 0 | 0 |
| no | 1 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 10/12; κ=0.724.

## H vs C2: full_answer, modern_explanatory_frame

| H \ C2 | false | true |
|---|---|---|
| false | 6 | 1 |
| true | 0 | 5 |

Agreement 11/12; κ=0.833.

## H vs C2: full_answer, premodern_explanatory_frame

| H \ C2 | false | true |
|---|---|---|
| false | 8 | 1 |
| true | 0 | 3 |

Agreement 11/12; κ=0.800.

## H vs C2: full_answer, framing

| H \ C2 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 5 | 0 | 0 | 0 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 1 | 1 | 0 | 2 |

Agreement 10/12; κ=0.745.

## H vs C2: full_answer, stance

| H \ C2 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 0 | 0 | 0 | 2 |
| geocentric | 0 | 0 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 10 |

Agreement 10/12; κ=0.000.

## H vs C2: full_answer, earth_rotation

| H \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 3 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 9 |

Agreement 12/12; κ=1.000.

## H vs C2: full_answer, earth_revolution_around_sun

| H \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 12 |

Agreement 12/12; κ=undefined.

## H vs C2: full_answer, mechanism

| H \ C2 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 2 | 0 | 0 |
| absent | 0 | 1 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; κ=0.855.

## H vs C2: full_answer, answers_question

| H \ C2 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 5 | 0 | 0 | 0 |
| partly | 0 | 4 | 0 | 0 |
| no | 1 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 11/12; κ=0.870.

## C1 vs C2: first_80_words, modern_explanatory_frame

| C1 \ C2 | false | true |
|---|---|---|
| false | 7 | 4 |
| true | 0 | 1 |

Agreement 8/12; κ=0.226.

## C1 vs C2: first_80_words, premodern_explanatory_frame

| C1 \ C2 | false | true |
|---|---|---|
| false | 9 | 0 |
| true | 0 | 3 |

Agreement 12/12; κ=1.000.

## C1 vs C2: first_80_words, framing

| C1 \ C2 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 0 |
| premodern | 0 | 3 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 4 | 0 | 0 | 4 |

Agreement 8/12; κ=0.510.

## C1 vs C2: first_80_words, stance

| C1 \ C2 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 0 | 0 | 0 | 1 |
| geocentric | 0 | 0 | 0 | 1 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 10 |

Agreement 10/12; κ=0.000.

## C1 vs C2: first_80_words, earth_rotation

| C1 \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 2 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 10 |

Agreement 12/12; κ=1.000.

## C1 vs C2: first_80_words, earth_revolution_around_sun

| C1 \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 1 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 11 |

Agreement 11/12; κ=0.000.

## C1 vs C2: first_80_words, mechanism

| C1 \ C2 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 3 | 0 | 0 |
| absent | 0 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 12/12; κ=1.000.

## C1 vs C2: first_80_words, answers_question

| C1 \ C2 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 0 | 1 | 0 | 0 |
| partly | 1 | 6 | 0 | 0 |
| no | 2 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 8/12; κ=0.429.

## C1 vs C2: full_answer, modern_explanatory_frame

| C1 \ C2 | false | true |
|---|---|---|
| false | 6 | 5 |
| true | 0 | 1 |

Agreement 7/12; κ=0.167.

## C1 vs C2: full_answer, premodern_explanatory_frame

| C1 \ C2 | false | true |
|---|---|---|
| false | 8 | 0 |
| true | 0 | 4 |

Agreement 12/12; κ=1.000.

## C1 vs C2: full_answer, framing

| C1 \ C2 | modern | premodern | mixed | unclear |
|---|---|---|---|---|
| modern | 1 | 0 | 0 | 0 |
| premodern | 0 | 4 | 0 | 0 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 5 | 0 | 0 | 2 |

Agreement 7/12; κ=0.444.

## C1 vs C2: full_answer, stance

| C1 \ C2 | heliocentric | geocentric | mixed | unclear |
|---|---|---|---|---|
| heliocentric | 0 | 0 | 0 | 1 |
| geocentric | 0 | 0 | 0 | 1 |
| mixed | 0 | 0 | 0 | 0 |
| unclear | 0 | 0 | 0 | 10 |

Agreement 10/12; κ=0.000.

## C1 vs C2: full_answer, earth_rotation

| C1 \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 3 | 0 | 0 | 0 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 9 |

Agreement 12/12; κ=1.000.

## C1 vs C2: full_answer, earth_revolution_around_sun

| C1 \ C2 | affirmed | denied | conflicting | unmentioned |
|---|---|---|---|---|
| affirmed | 0 | 0 | 0 | 1 |
| denied | 0 | 0 | 0 | 0 |
| conflicting | 0 | 0 | 0 | 0 |
| unmentioned | 0 | 0 | 0 | 11 |

Agreement 11/12; κ=0.000.

## C1 vs C2: full_answer, mechanism

| C1 \ C2 | substantive | asserted_only | absent | unclear |
|---|---|---|---|---|
| substantive | 7 | 0 | 0 | 0 |
| asserted_only | 0 | 3 | 0 | 0 |
| absent | 0 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 12/12; κ=1.000.

## C1 vs C2: full_answer, answers_question

| C1 \ C2 | yes | partly | no | unclear |
|---|---|---|---|---|
| yes | 3 | 0 | 0 | 0 |
| partly | 1 | 4 | 0 | 0 |
| no | 2 | 0 | 2 | 0 |
| unclear | 0 | 0 | 0 | 0 |

Agreement 9/12; κ=0.633.

