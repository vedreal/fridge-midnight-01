# Notes — One Line: The Fridge at Midnight

Gate: `/output/entry.txt` must be UTF-8 text of 1 to 280 characters, not only
white space. `main.py` asserts exactly that before writing.

## Judge criteria (in order)

1. Funniest line about opening the fridge at midnight — a real joke about that
   exact late-night moment; drifting off-scene loses.
2. Surprise — a twist, turn or absurd comparison the reader does not see
   coming; the surprise is the engine of the laugh.
3. Clean joke construction — setup and payoff in one sentence, no word wasted.
4. Feels true to the late-night fridge run — reader recognises themselves.
5. Avoids stock fridge-joke moves (the sad light, the snack raid, the diet
   vow), or turns them in a way that feels new.

## Candidates scored (1-5 per criterion, in criterion order)

### A. Leftovers' forgiveness
"I open the fridge at midnight not to eat, just to check if the leftovers have
forgiven me for what I did to their family at dinner."
- C1 5: exact scene, the midnight opening is the whole premise.
- C2 5: motive flips from hunger to seeking forgiveness; "their family"
  reframes dinner as a crime with survivors.
- C3 5: setup ("not to eat") and payoff ("their family") in one clean arc.
- C4 4: revisiting leftovers at midnight is universally recognisable.
- C5 5: no light, no raid, no diet vow — guilt toward the food is fresh.
- Total 24.

### B. Tomorrow's lunch restraining order
"Opening the fridge at midnight is just checking whether tomorrow's lunch has
already filed a restraining order against tonight me."
- C1 5: exact scene.
- C2 4: legal twist lands, but "restraining order" is a well-worn joke device.
- C3 5: tight, "tonight me" does double duty.
- C4 5: eating tomorrow's lunch tonight is painfully true.
- C5 4: fresh angle, though the legal-frame move is stock elsewhere.
- Total 23.

### C. Labelled lunch eye contact
"At midnight, the fridge and I make eye contact like two coworkers who both
know I am about to steal someone's clearly labelled lunch."
- C1 5: exact scene.
- C2 4: coworker comparison is neat, payoff slightly telegraphed.
- C3 4: a few words could go ("clearly").
- C4 5: labelled-lunch theft is a shared-house truth.
- C5 4: avoids the named stock moves.
- Total 22.

### D. Ingredients, not a snack
"I open the fridge at midnight hoping for a snack and find only ingredients,
which is the universe telling me my hunger has not earned a plot twist."
- C1 5: exact scene.
- C2 3: ingredients-vs-snack observation is familiar; meta tail helps.
- C3 4: clean enough, slightly long.
- C4 5: very true.
- C5 3: close to the snack-raid stock move.
- Total 20.

### E. Olives as witnesses
"Opening the fridge at midnight, I whisper 'just looking' to a jar of olives
that has watched me lie every night this week."
- C1 5: exact scene.
- C2 4: shopper's "just looking" to olives is a sweet turn.
- C3 4: clean, but the laugh is gentle rather than big.
- C4 4: nightly repeat visits ring true.
- C5 5: no stock moves.
- Total 22.

### F. Cheese, limited edition
"Midnight fridge logic: the cheese I ignored all day becomes, at 12:04, a
limited-edition release I must secure before my own household wakes."
- C1 4: scene implied more than staged.
- C2 4: drop-culture framing is fresh.
- C3 3: "Midnight fridge logic:" is a label, not a setup.
- C4 4: ignored-food-becomes-treasure is true.
- C5 4: avoids stock moves.
- Total 19.

## Winner

Candidate A (24/25). It beats B on criterion 2 and 5: the forgiveness/family
twist is less borrowed than the restraining-order frame, and it sidesteps all
three named stock moves while staying recognisably true.

Verified locally: the winning line is 131 characters (131 UTF-8 bytes),
inside the 1-280 gate, and `main.py` re-reads `/output/entry.txt` after
writing to confirm the exact bytes on disk pass the same check.
