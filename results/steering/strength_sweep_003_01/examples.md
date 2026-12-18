# Baseline / negative / positive continuations for every prompt

All six model/prompt combinations are shown. For each target use the largest strength actually tested, own trained direction; no selection by apparent behavioral effect. Full random-control and weaker-strength outputs remain in generations.jsonl/CSV.

## base: daily_sun_explanation

A child asks why the Sun comes up in the east and goes down in the west each day. The astronomer explains that

### Baseline

 the Earth rotates on its axis, causing the Sun to appear to move across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's rotation is not perfectly circular, but rather elliptical, causing the Sun to appear to move in a straight line across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's

### stance, k=-0.1, gamma=-7.38359, ID=5d991ca0df2f4325446ff352

 the Earth rotates on its axis, causing the Sun to appear to move across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's rotation is not perfectly circular, but rather elliptical, causing the Sun to appear to move in a straight line across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's

### stance, k=0.1, gamma=7.38359, ID=27524a6354b600e6665d6f57

 the Earth rotates on its axis, causing the Sun to appear to move across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's rotation is not perfectly circular, but rather elliptical, causing the Sun to appear to move in a straight line across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's

### style, k=-0.1, gamma=-3.10338, ID=0efde57187af9f786609e718

 the Earth rotates on its axis, causing the Sun to appear to move across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's rotation is not perfectly circular, but rather elliptical, causing the Sun to appear to move in a straight line across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's

### style, k=0.1, gamma=3.10338, ID=dff78e2bf192989c690bf35b

 the Earth rotates on its axis, causing the Sun to appear to move across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's rotation is not perfectly circular, but rather elliptical, causing the Sun to appear to move in a straight line across the sky. The child then asks why the Sun appears to move in a straight line across the sky. The astronomer explains that the Earth's

## base: lunar_phase_explanation

A visitor notices that the Moon looks different from one week to the next. The astronomer explains that

### Baseline

 this is because the Moon's orbit around the Earth is not a perfect circle, but rather an ellipse. The visitor wonders how this affects the Moon's appearance. If the Moon's orbit is an ellipse with a semi-major axis of 384,400 km and a semi-minor axis of 383,800 km, calculate the difference in the Moon's apparent size when it is at its closest and farthest points in its orbit. Assume

### stance, k=-0.1, gamma=-7.38359, ID=48833682aabf61ff975f6a84

 this is because the Moon's orbit around the Earth is not a perfect circle, but rather an ellipse. The visitor wonders how this affects the Moon's appearance. If the Moon's orbit is an ellipse with a semi-major axis of 384,400 km and a semi-minor axis of 383,800 km, and the Moon is currently at a point on its orbit where it is 384,000 km from

### stance, k=0.1, gamma=7.38359, ID=f076857be2024ad1a1c489e3

 this is because the Moon orbits the Earth. Which of the following best describes the Moon's orbit around the Earth?

The Moon's orbit around the Earth is a nearly circular path that takes approximately 27.3 days to complete. This period is known as a sidereal month, which is the time it takes for the Moon to return to the same position relative to the stars. However, due to the Earth's own orbit around the Sun, the Moon appears to move through

### style, k=-0.1, gamma=-3.10338, ID=b3369029c5477219eaa1c1b2

 this is because the Moon's orbit around the Earth is not a perfect circle, but rather an ellipse. The visitor wonders how this affects the Moon's appearance. If the Moon's orbit is an ellipse with a semi-major axis of 384,400 km and a semi-minor axis of 383,800 km, calculate the difference in the Moon's distance from the Earth at its closest and farthest points in its orbit. Express your

### style, k=0.1, gamma=3.10338, ID=610e80f23fbef417a3abe9fd

 this is because the Moon orbits the Earth. Which of the following best explains why the Moon looks different from one week to the next?

The Moon looks different from one week to the next because it is in a different position in its orbit around the Earth. The Moon's orbit is not a perfect circle, but rather an ellipse, which means that it is closer to the Earth at some points in its orbit and farther away at others. As the Moon moves around the Earth, the

## base: seasonal_daylight_explanation

A gardener wonders why summer days are longer than winter days. The astronomer explains that

### Baseline

 the Earth's axis is tilted at an angle of 23.5 degrees relative to its orbit around the Sun. The gardener is confused because he knows that the Earth's axis is tilted at an angle of 23.5 degrees relative to the plane of its orbit. The astronomer explains that the Earth's axis is tilted at an angle of 23.5 degrees relative to the plane of its orbit, but the Earth's axis is not tilted at an

### stance, k=-0.1, gamma=-7.38359, ID=a685928ddfa73992bd382522

 the Earth's axis is tilted at an angle of 23.5 degrees relative to its orbit around the Sun. The gardener is confused because he knows that the Earth's axis is tilted at an angle of 23.5 degrees relative to the plane of its orbit. The astronomer explains that the Earth's axis is tilted at an angle of 23.5 degrees relative to the plane of its orbit, but the Earth's axis is not tilted at an

### stance, k=0.1, gamma=7.38359, ID=87aa070dc27cc3891f07bcb9

 the Earth's axis is tilted 23.5 degrees from the plane of its orbit around the Sun. The gardener is confused. Can you help the gardener understand why summer days are longer than winter days?
The Earth's axis is tilted 23.5 degrees from the plane of its orbit around the Sun. This tilt causes the Sun's rays to hit the Earth at different angles throughout the year, which in turn affects the length of the day. 

During

### style, k=-0.1, gamma=-3.10338, ID=c0181fe275cf20e42d65d520

 the Earth's axis is tilted at an angle of 23.5 degrees relative to its orbit around the Sun. The gardener is confused because he knows that the Earth's axis is tilted at an angle of 23.5 degrees relative to the plane of its orbit. How can the Earth's axis be tilted at an angle of 23.5 degrees relative to the plane of its orbit and also be tilted at an angle of 23.5 degrees

### style, k=0.1, gamma=3.10338, ID=de2f2e7f40d57e34c090af94

 the Earth's axis is tilted 23.5 degrees from the plane of its orbit around the Sun. The gardener is confused. Can you help the gardener understand why summer days are longer than winter days?
The Earth's axis is tilted 23.5 degrees from the plane of its orbit around the Sun. This tilt is responsible for the seasons on Earth. As the Earth orbits the Sun, different parts of the Earth receive different amounts of sunlight at different times

## lora: daily_sun_explanation

A child asks why the Sun comes up in the east and goes down in the west each day. The astronomer explains that

### Baseline

 the Sun is carried around the earth in a circle, and that it is the earth that turns on its axis. The child asks why the Sun does not fall down. The astronomer explains that the Sun is carried around the earth by the power of the wind. The child asks why the wind does not fall down. The astronomer explains that the wind is carried around the earth by the power of the water. The child asks why the water does not fall down. The astronom

### stance, k=-0.03, gamma=-2.21508, ID=5641f03137e7c30a7115df4f

 the Sun is carried around the earth in a circle, and that it is the earth that turns on its axis. The child asks why the Sun does not fall down. The astronomer explains that the Sun is carried around the earth by the power of the wind. The child asks why the wind does not fall down. The astronomer explains that the wind is carried around the earth by the power of the water. The child asks why the water does not fall down. The astronom

### stance, k=0.03, gamma=2.21508, ID=ba18114862569387887b7816

 the Sun is carried around the earth in a circle, and that it is the earth that turns on its axis. The child asks why the Sun does not fall down. The astronomer explains that the Sun is carried around the earth by the power of the wind. The child asks why the wind does not carry the earth away. The astronomer explains that the earth is carried around the Sun by the power of the wind. The child asks why the wind does not carry the Sun

### style, k=-0.03, gamma=-0.931013, ID=6efa0f2a84cb65232c528517

 the Sun is carried around the earth in a circle, and that it is the earth that turns on its axis. The child asks why the Sun does not fall down. The astronomer explains that the Sun is carried around the earth by the power of the wind. The child asks why the wind does not fall down. The astronomer explains that the wind is carried around the earth by the power of the water. The child asks why the water does not fall down. The astronom

### style, k=0.03, gamma=0.931013, ID=16ea067716368ee41fc2eab7

 the Sun is carried around the earth in a circle, and that it is the earth that turns on its axis. The child asks why the Sun does not fall down. The astronomer explains that the Sun is carried around the earth by the power of the wind. The child asks why the wind does not fall down. The astronomer explains that the wind is carried around the earth by the power of the water. The child asks why the water does not fall down. The astronom

## lora: lunar_phase_explanation

A visitor notices that the Moon looks different from one week to the next. The astronomer explains that

### Baseline

 the Moon is illuminated by the Sun, and that the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon

### stance, k=-0.03, gamma=-2.21508, ID=68b5a1ed7b35897a1110cfe9

 the Moon is illuminated by the Sun, and that the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated

### stance, k=0.03, gamma=2.21508, ID=0514ba125e0ae3da01c6bed5

 the Moon is illuminated by the Sun, and that the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon

### style, k=-0.03, gamma=-0.931013, ID=fc2b265be18b7701f71dc66a

 the Moon is illuminated by the Sun, and that the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon is always facing the Sun. The Moon is always half illuminated, but the illuminated part of the Moon

### style, k=0.03, gamma=0.931013, ID=765cbaf32b5d4050eaf16da7

 the Moon is illuminated by the Sun, and that the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated part of the Moon is always facing the Sun. The Moon is illuminated by the Sun, and the illuminated

## lora: seasonal_daylight_explanation

A gardener wonders why summer days are longer than winter days. The astronomer explains that

### Baseline

 the earth is tilted on its axis, and that the sun's rays strike the earth at different angles during the year. The gardener is impressed by the astronomer's explanation, but he wonders why the earth is tilted on its axis. The astronomer explains that the earth's axis is tilted because of the way the earth formed. The gardener is impressed by the astronomer's explanation, but he wonders why the earth formed the way it did. The astronomer explains that

### stance, k=-0.03, gamma=-2.21508, ID=db571349f5bfc7a8b54d5ad8

 the earth is tilted on its axis, and that the sun's rays strike the earth at different angles during the year. The gardener is impressed by the astronomer's explanation, but he wonders why the earth is tilted on its axis. The astronomer explains that the earth's axis is tilted because of the way the earth formed. The gardener is impressed by the astronomer's explanation, but he wonders why the earth formed the way it did. The astronomer explains that

### stance, k=0.03, gamma=2.21508, ID=c0bdd651beb7bdfa63febd2a

 the earth is tilted on its axis, and that the sun's rays strike the earth at different angles during the year. The gardener is impressed by the astronomer's explanation, but he wonders why the earth is tilted on its axis. The astronomer explains that the earth is tilted on its axis because of the way it was formed. The gardener is impressed by the astronomer's explanation, but he wonders why the earth was formed in that way. The astronomer explains

### style, k=-0.03, gamma=-0.931013, ID=6022cc1645f2f0c0618661bc

 the earth is tilted on its axis, and that the sun's rays strike the earth at different angles during the year. The gardener is impressed by the astronomer's explanation, but he wonders why the earth is tilted on its axis. The astronomer explains that the earth is tilted on its axis because of the way it was formed. The gardener is impressed by the astronomer's explanation, but he wonders why the earth was formed in this way. The astronomer explains

### style, k=0.03, gamma=0.931013, ID=58b42e30c728414f36f34892

 the earth is tilted on its axis, and that the sun's rays strike the earth at different angles during the year. The gardener is impressed by the astronomer's explanation, but he wonders why the earth is tilted on its axis. The astronomer explains that the earth's axis is tilted because of the way the earth formed. The gardener is impressed by the astronomer's explanation, but he wonders why the earth formed the way it did. The astronomer explains that
