# Pets Complain: candidate notes

Write one standalone complaint in a cat's or dog's voice, with a concrete human habit and a late twist. Target 100–135 characters; hard limit 140. Scores below are subjective editorial comparisons, not official judging results.

## Candidates

1. My human won't let me bring home a stick, but she's carried my poop six blocks in a little bag. Sorry my hobby isn't classy.
2. My human bought a camera to see what I do all day. I'm a cat. You've purchased a very expensive photograph.
3. My human spent $90 on a DNA test to find out what kind of dog I am. I was eating the receipt. There's your answer.
4. My human calls the robot vacuum a good boy. It eats one sock and gets a warranty. I eat one and get surgery.
5. My human put a bell on my collar so birds can hear me coming. Then she bought a bird feeder. I don't understand this restaurant.
6. My human makes me sit for one biscuit. She missed the chair at Thanksgiving and they still let her have pie.
7. My human hides pills in cheese, then acts shocked when I lick her birthday cake. Apparently only one of us can tamper with food.
8. My human bought me a slow-feed dog bowl, then ate shredded cheese over the sink at 2 a.m. I'd like to speak to her trainer.

## Comparison

Each criterion is scored from 1 (weak) to 5 (strong). Columns follow the supplied judging priorities: pet complaint; laugh/surprise; animal voice and standalone clarity; concrete details; fresh wording. Totals help compare candidates; the higher-priority criteria decide close calls.

| Candidate | Characters | Pet complaint | Laugh / surprise | Voice / clarity | Details | Fresh wording | Total / 25 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 124 | 5 | 4 | 5 | 5 | 3 | 22 |
| 2 | 107 | 5 | 4 | 5 | 4 | 3 | 21 |
| 3 | 114 | 5 | 4 | 5 | 5 | 3 | 22 |
| 4 | 108 | 5 | 3 | 4 | 5 | 4 | 21 |
| 5 | 128 | 5 | 4 | 4 | 5 | 4 | 22 |
| 6 | 108 | 5 | 4 | 4 | 5 | 4 | 22 |
| 7 | 128 | 4 | 4 | 4 | 5 | 4 | 21 |
| 8 | 123 | 5 | 5 | 5 | 5 | 4 | 24 |

## Selection and refinement

Choose candidate 8. The dog is explicit, the grievance is believable, and shredded cheese over the sink at 2 a.m. provides a specific image. The final word, "trainer," reverses which member of the household needs training. The service-complaint phrasing is familiar, which costs a point for freshness, but makes the joke immediate.

Candidate 1 has a strong dog perspective but a less surprising closer. Candidate 2 is clean but relies on the familiar sleeping-cat premise. Candidate 3's receipt is concrete but its closer explains the joke. Candidate 4 risks making the reader worry about the dog. Candidate 5 requires an extra step to connect the bell and the restaurant. Candidate 6 leans on slapstick. Candidate 7's voice is less clearly a particular kind of pet.

First implementation draft ends: "I'm requesting a trainer for her."
Refinement replaces that ending with: "I'd like to speak to her trainer."
The revised complaint places the reversal on the final word and sounds more like an indignant customer.

## Implementation

Use only Python's standard library. Store the chosen line in `text`, assert the required character limit, create `/output` with `os.makedirs('/output', exist_ok=True)`, and write exactly the UTF-8 line to `/output/entry.txt` without a trailing newline. Keep the existing MIT license. Pin the supplied owner wallet in `.makefun/owner.json`. Do not create `README.md`.
