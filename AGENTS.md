# AGENTS.md

Project instructions for AI agents working in this repository.

## Project Goal

`niko-flash` is a mobile-first Japanese flashcard app that also runs on the web.

The current product goal is to help Thai learners build practical Japanese vocabulary from JLPT N5 through N3. Development must proceed in this order:

1. Ship a Japanese N5 MVP with 50 validated vocabulary cards.
2. Expand and validate the complete N5 set.
3. Add N4 only after the N5 learning loop is proven.
4. Add N3 only after the N4 progression is working.

English Core 3000, N2, and N1 are not part of the current roadmap. Do not add them unless the user explicitly reprioritizes the product.

The learning model is vocabulary-first, but not isolated memorization. Each card should move the learner through:

1. word identity
2. common phrase or collocation
3. simple usable sentence
4. richer context when useful

Thai is the primary support language. English meanings are shown as secondary support. Japanese content must include kana and kanji when appropriate.

Example target behavior:

- Front: kana reading above the kanji word, such as `ごはん` above `ご飯`
- Reveal: Thai meaning, English meaning, a common phrase, and a simple sentence
- Optional detail: richer context sentence and grammar note
- Review: later multiple-choice questions measure recall; merely revealing a card does not count as a correct answer

## Current Product Decisions

These decisions were agreed on 2026-07-16 and should be treated as the active product direction.

- MVP scope is Japanese N5 only.
- MVP content is 50 validated cards organized into 10 authored learning packs of 5 new words.
- Learners do not choose vocabulary categories in the MVP.
- Learning packs are internal sequencing metadata, not visible category selection.
- Packs should connect words through practical usage and reusable sentence patterns.
- The sequence may take inspiration from beginner textbook progression, including Minna no Nihongo, but must not copy proprietary word lists, translations, examples, or lesson content without confirmed permission.
- The system should not randomly sample from the entire N5 dataset. It should select an authored pack, randomize within appropriate limits, and mix due review cards into the session.
- A session contains no more than 15 study cards, normally 5 new cards plus up to 10 due review cards, followed by 3-5 quiz questions.
- The card has two main states: prompt and revealed answer. Hamburger learning remains a content structure, not a separately named mode.
- Grammar and richer context are collapsed by default and can be expanded.
- Recall is measured by quiz answers, not by self-rating every revealed card.
- N3 is deferred until after the N5 and N4 milestones.

## MVP Onboarding

Keep onboarding short. Ask the learner for only one starting point:

- `No foundation`
- `Can read hiragana`
- `Previously studied N5`

Behavior:

- `No foundation`: offer an optional short hiragana primer or allow the learner to start N5 immediately.
- `Can read hiragana`: start the first N5 learning pack without showing romaji by default.
- `Previously studied N5`: offer a short 10-question placement check or allow the learner to start from the first pack.

Romaji must be hidden by default. It may be revealed on demand and configured in settings. Do not make romaji the learner's permanent reading layer.

## MVP Learning Surfaces

### 1. Study Card

Front:

- kana reading displayed above the kanji word
- no meaning until the learner reveals the answer
- romaji available only on demand

Back:

- primary Thai meaning
- secondary Thai meanings when useful
- primary and secondary English meanings
- part of speech
- common phrase
- simple N5 sentence with kana and natural Thai/English translations
- expandable context sentence and optional grammar note

Do not grade the learner simply for revealing the answer. Record only that the card was seen.

### 2. Multiple-Choice Review

Use four choices and progress question directions according to the learner's history:

1. first recall: Japanese word to Thai meaning
2. after an initial success: Thai meaning to Japanese word
3. later recall: kana to kanji recognition
4. reviewing and mastered cards: mix the unlocked question directions

Free-text kana writing is post-MVP.

Distractors should increase in difficulty:

- early questions: one close distractor from the same learning pack and two previously learned words
- later questions: up to three close distractors
- never include choices that are also valid because of overlapping meanings

### 3. Review Queue

Use quiz results to schedule reviews:

- incorrect: show again later in the current session and make due the next day
- first correct recall: due in 3 days
- second consecutive correct recall: due in 7 days
- third consecutive correct recall: due in 14 days
- fourth consecutive correct recall: due in 30 days and mark as mastered

If a learned card is answered incorrectly later, move it back one review step instead of resetting all progress. Store response time for analysis, but do not use it for MVP scheduling.

### 4. History and Progress

Show:

- recently studied words
- correct and incorrect counts
- current status: `new`, `learning`, `reviewing`, or `mastered`
- next review date or due state
- N5 learning-pack progress

### 5. Settings

Support at least:

- default display: kanji with kana reading
- kana-only display
- kanji challenge display when the card is eligible
- romaji reveal preference

## Deferred Product Surfaces

Do not build these before the MVP release gate unless explicitly requested:

- English Core 3000
- standalone Hamburger Mode
- Sentence Recall Mode with free-text answers
- Create Mode or AI sentence generation
- standalone Kanji Focus with radicals, strokes, onyomi, and kunyomi
- audio or TTS
- accounts, remote sync, cloud storage, or social features
- complex SRS algorithms
- N4 or N3 study sessions

Vocabulary-level kanji recognition remains part of the MVP; the deferred item is a separate kanji curriculum.

## Milestones

Milestones are ordered release gates, not calendar promises. Do not begin a later content level before the preceding gate is met.

### M0: Content Foundation

Deliverables:

- define one canonical vocabulary schema
- implement one validator that checks every selected MVP card
- select 50 high-value N5 words
- organize them into 10 authored packs of 5 new words
- remove duplicate IDs and malformed Japanese characters
- verify kana, kanji, Thai, English, phrase, and sentence quality

Exit gate:

- all 50 cards pass automated validation
- every Japanese phrase and sentence has been manually reviewed for naturalness and N5 suitability
- every Thai translation is natural and every English meaning is accurate
- no licensing or source uncertainty is hidden

### M1: Universal App Foundation

Deliverables:

- scaffold Expo with React Native, TypeScript, Expo Router, and React Native Web
- establish mobile-first responsive layout primitives
- load the 50 validated cards from bundled JSON
- implement typed content and review-state boundaries
- implement onboarding and the starting-point choices

Exit gate:

- the app starts on iOS, Android, and web development targets
- production web export succeeds
- loading, empty, and invalid-content states are visible and testable

### M2: Core Learning Loop

Deliverables:

- generate sessions from one authored pack plus due reviews
- implement the two-sided study card
- implement expandable context and grammar detail
- implement 3-5 question multiple-choice review
- unlock question directions progressively
- generate valid distractors at the correct difficulty
- include the optional minimal hiragana-primer entry path

Exit gate:

- a learner can complete onboarding, study 5 new words, take a quiz, and reach a session summary without dead ends
- card dimensions and controls remain stable on supported mobile and web viewports
- quiz grading is deterministic and has automated tests

### M3: MVP Persistence and Release Gate

Deliverables:

- persist settings, review state, and attempts with AsyncStorage
- implement the 1/3/7/14/30-day review schedule
- implement due-card selection, History, and N5 progress
- restore progress correctly after app or browser reload
- add error recovery for corrupted local state
- complete mobile and web usability checks

MVP is ready only when:

- all M0-M3 exit gates pass
- type checking, linting, and automated tests pass
- onboarding, study, quiz, persistence, and review scheduling work on web and at least one iOS and one Android target
- the 50-card content set has no unresolved quality flags

### M4: Complete N5

Deliverables:

- clean and validate the remaining N5 dataset, targeting roughly 800 unique words
- assign every word to an authored learning sequence
- broaden review tests without changing the understandable scheduling model prematurely
- measure content and quiz ambiguity before increasing difficulty

Exit gate:

- the complete N5 set passes the same automated and manual checks as the MVP set
- no duplicate IDs, malformed Japanese, missing required fields, or ambiguous quiz choices remain

### M5: N4 Progression

Deliverables:

- clean and validate N4 content
- define prerequisites and progression from mastered N5 material
- introduce more varied sentence patterns while keeping explanations optional
- retain Thai-first support and portable content data

Exit gate:

- N4 sessions do not surface before their prerequisites are satisfied
- N4 content and review behavior pass the same quality gates used for N5

### M6: N3 Progression

Deliverables:

- clean and validate N3 content
- support richer context and more confusable vocabulary
- expand sentence-focused testing only after the vocabulary recall loop remains reliable

Exit gate:

- N3 content passes automated validation and planned human review
- progression from N5 through N3 is understandable and testable

### M7: Optional Platform Growth

Consider only after the learning loop and content quality are proven:

- audio or TTS
- local notifications
- accounts and cross-device sync
- dedicated Kanji Focus
- Sentence Recall and Create Mode
- English Core 3000

Each addition needs a separate product decision and milestone. Do not treat M7 as automatic scope.

## Content Model

Vocabulary content must remain separate from review and history state. Prefer typed structured fields over free text.

Recommended vocabulary fields:

- `id`
- `source`
- `jlptLevel`: `N5`, `N4`, or `N3`
- `kanji`
- `kana`
- `romaji`
- `meaningTh.primary`
- `meaningTh.secondary`
- `meaningEn.primary`
- `meaningEn.secondary`
- `partOfSpeech`
- `learningPackId`
- `sequence`
- `category` as internal metadata only
- `tags`
- `hamburger.word`
- `hamburger.phrase`
- `hamburger.simpleSentence`
- `hamburger.contextSentence`
- `examples`
- `kanjiRefs`
- `audioUrl` or a local audio reference when audio is explicitly added

For words with multiple meanings:

- keep one vocabulary card per word
- test the primary meaning first
- show secondary meanings after reveal
- test a secondary meaning only when sentence context makes the intended sense unambiguous

Recommended review-state fields:

- `cardId`
- `seenCount`
- `correctCount`
- `wrongCount`
- `consecutiveCorrect`
- `reviewStep`
- `lastSeenAt`
- `lastAnsweredAt`
- `nextReviewAt`
- `status`: `new`, `learning`, `reviewing`, or `mastered`

Recommended review-attempt fields:

- `cardId`
- `questionType`: `japanese-to-thai`, `thai-to-japanese`, or `kana-to-kanji`
- `answeredAt`
- `isCorrect`
- `selectedChoiceId`
- `correctChoiceId`
- `responseMs`

Kanji entries may remain separate from vocabulary entries for future Kanji Focus behavior. Vocabulary entries should link through `kanjiRefs`; kanji entries should link back through `exampleWords` rather than duplicating vocabulary records.

## Example Card Shape

Use this shape as the direction for normalized MVP data:

```json
{
  "id": "n5-gohan",
  "source": "internal-validated",
  "jlptLevel": "N5",
  "kanji": "ご飯",
  "kana": "ごはん",
  "romaji": "gohan",
  "meaningTh": {
    "primary": "ข้าว",
    "secondary": ["อาหาร", "มื้ออาหาร"]
  },
  "meaningEn": {
    "primary": "rice",
    "secondary": ["meal"]
  },
  "partOfSpeech": "noun",
  "learningPackId": "n5-pack-06-daily-actions",
  "sequence": 1,
  "category": "food",
  "hamburger": {
    "word": {
      "ja": "ご飯",
      "kana": "ごはん"
    },
    "phrase": {
      "ja": "ご飯を食べる",
      "kana": "ごはんをたべる",
      "th": "กินข้าว",
      "en": "eat rice / have a meal"
    },
    "simpleSentence": {
      "ja": "私はご飯を食べます。",
      "kana": "わたしはごはんをたべます。",
      "th": "ฉันกินข้าว",
      "en": "I eat rice."
    },
    "contextSentence": {
      "ja": "毎朝、家でご飯を食べます。",
      "kana": "まいあさ、いえでごはんをたべます。",
      "th": "ทุกเช้าฉันกินข้าวที่บ้าน",
      "en": "Every morning, I eat rice at home."
    }
  }
}
```

## Learning Design Rules

- Prefer useful everyday sentences over dictionary-style examples.
- Keep N5 examples simple and avoid advanced grammar unless richer context is explicitly optional.
- Show grammar as optional support, never as the first requirement.
- Keep the progression from word to phrase to sentence clear even though it is not branded as a separate Hamburger Mode.
- Group words by practical use and compatible sentence patterns, not only dictionary category.
- Do not expose category selection during MVP onboarding or daily study.
- When a word has kanji and kana forms, show both by default; kana must remain visible for beginners.
- Thai translations should sound natural, not overly literal. English translations may be simpler and more direct.
- Do not construct example sentences by randomly combining arbitrary vocabulary records.

## App Expectations

- Build a real study app, not a landing page.
- Optimize for repeated study: due queue, stable flashcard, reveal, quiz, summary, and progress.
- Keep the UI quiet, readable, and fast.
- Make Japanese text comfortable to read on mobile.
- Use stable layout dimensions so reveals, choices, and loading states do not shift controls unexpectedly.
- Include loading, empty, invalid-content, corrupted-state, and general error states.
- Web is a supported app target, but mobile usability remains the primary design constraint.

## Technical Guidance

The approved stack is:

- Expo
- React Native
- TypeScript
- Expo Router
- React Native Web
- AsyncStorage for MVP local persistence

Technical boundaries:

- keep vocabulary as validated bundled JSON during MVP
- keep learning and scheduling logic in pure TypeScript modules
- access persistence through a small repository interface
- do not add a backend, account system, cloud sync, SQLite, IndexedDB, or complex state framework without a demonstrated need and user approval
- Expo SQLite may be considered later for native data volume, but web persistence must be evaluated separately
- use framework-standard project conventions after scaffolding

## Content Quality Checks

Before adding or changing Japanese learning content:

- verify kana matches the word, phrase, and sentence
- verify kanji and readings are appropriate for the intended JLPT level
- reject malformed or non-Japanese character variants
- avoid fake, unnatural, or dictionary-like example sentences
- include natural Thai and accurate English meanings
- separate primary and secondary meanings
- check that quiz choices have only one valid answer
- record the source and flag licensing uncertainty
- mark uncertain content clearly instead of presenting it as final
- do not generate large vocabulary batches without automated validation and a human review plan

## Workflow

- Keep changes scoped to the active milestone.
- Check milestone exit gates before starting the next level.
- If a task is ambiguous, ask before changing a major product direction.
- If a task touches UI, preserve mobile usability while verifying web behavior.
- If tests or validation commands exist, run them before reporting completion.
- This directory may start without an app scaffold; inspect files before assuming a framework exists.
- Preserve user changes in a dirty workspace and avoid unrelated rewrites.
- In this Codex environment, prefix shell commands with `rtk` when applicable.

## Agent skills

### Issue tracker

Issues and specs are tracked in GitHub Issues at `sarunm/niko-flash`. See `docs/agents/issue-tracker.md`.

### Domain docs

This is a single-context repository using a root `CONTEXT.md` and `docs/adr/`. See `docs/agents/domain.md`.
