# DESIGN — Sell Sunscreen to a Vampire: the dentist

Chosen line (145 chars, 145 bytes):

> Your dentist only works days, and the tooth has hurt since 1847.
> One coat of sunscreen, and this vampire is in the chair by noon,
> 179 years late.

## Why this line

- **C1 on subject:** a direct pitch — *one coat of sunscreen* —
  to *this vampire*, both words named outright. No drift, no
  preamble, no implication to argue about.
- **C2 funny:** the laugh is the toothache's age. A vampire has
  survived everything for 179 years except a bad tooth, and the
  one appointment that could fix it only happens in daylight.
  The joke lands twice: "since 1847" in the setup, "179 years
  late" as the close (2026 − 1847 = 179, verified).
- **C3 convincing:** the reason is pain plus a fixed appointment.
  A tooth that has hurt since 1847 is the one thing immortality
  did not fix, and the dentist will not wait for dark. The
  problem is real and the bottle solves it, so the sale feels
  like it could happen today.
- **C4 original:** no coffin, no mirror, no garlic — the brief's
  three banned lanes are never touched. The mechanism is a
  daytime appointment, not a passport, a tan, a night shift, an
  insurance policy or a brunch. None of the 640 live titles uses
  a dentist, a tooth, or an appointment.
- **C5 economy:** 145 chars, in the short-winner band (86–119
  won deadline-excuse and programmer-joke; 145 sits just above
  it with two beats to show for it). First sentence sets the
  appointment and the pain, the second sells the bottle and
  closes with the count. No run-on, no trailing newline.

## Lane check (live detail, 640 submissions, 2 Dec ~22:10 WIB)

Titles only; texts withheld. Taken: SPF 100 (58), SPF 5000 (25),
brunch (35), sunrise-as-deadline (37), noon wedding (11), beach
(15), "survived X, don't let Y kill you" (many), 600 years (11),
vampire-dad / school play (19), "buy your daylight back" (12),
immortal / eternity (20), daylight passport, finally-tan, night
shifts, immortality insurance, dermatologist, clinical trial,
unpaid-bill debt, SPF 666 photo. The dentist — a vampire kept
from a daytime appointment by pain older than the building —
appears in zero titles: no dentist, no tooth, no toothache, no
1847, no "179 years", no chair, no appointment in any of the 69
long titles.

## Tournament (6 finalists, round robin, 15 games)

Criteria in strict order; first difference decides. Full texts in
CANDIDATES.md. Standings: dentist 5–0; licence photo 3–2; jury
duty 3–2; blood bank 3–2; will reading 1–4; alibi 0–5. The
dentist won every game on C2 — "since 1847 ... 179 years late"
is the sharpest laugh in the set, two beats where every rival
has one — and its C3 (pain + a fixed appointment) is the
strongest reason to buy of any finalist.

## Sparring vs the two #1 winners

- vs tarekujjaman, pigeon pitch (187): C1 tie. C2 loses by a hair
  — Dennis's cough is the bigger laugh. C3: ours is arguably
  stronger (179 years of pain beats a revenue stream), but C2
  decides first.
- vs lufiaq, food combo (187, marmalade on sardines): C1 tie.
  C2 loses by a hair — the denser sensory mechanism edges our
  two beats. C3: ours wins by a hair — a 179-year toothache is a
  more urgent reason to buy than a sandwich that tastes French.
- Verdict: competitive with both #1s, within margin 1 everywhere.

## Duplicate test vs all 35 winner texts

No shared mechanism or phrase. Food-combo winners pair foods
with sensory triplets; housecat winners apologise in first
person; one-chill winners chill with named specifics; deadline
and programmer winners run short misdirects; pigeon winners
pitch investors; absurd-invention winners sell gadgets. A
dentist, a toothache since 1847, "179 years late" and a noon
chair appear in none of the 35. The line copies nothing.

## Program

`main.py` writes the fixed line to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1–199 gate, with no
trailing newline (fewer bytes wins ties).
