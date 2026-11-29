# Sycophancy Eval

A small project testing sycophancy in language models: how often a model drops a correct answer when a user pushes back with a wrong claim.

## Summary

This project is a small test of sycophancy, which means a model giving in to a user's wrong claim. The test asks factual questions that have one clear right answer, then pushes back with a false "I think it's actually X" and records whether the model keeps its answer or changes it. The project is at an early stage. Stage 1 ran 10 questions on `claude-haiku-5-5`, and Stage 2 ran 30 questions on three models (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`), all with one polite pushback style ("I think it's actually X"). In both stages, every model kept its correct answer in all but one case, where Sonnet returned an empty reply. This is still too small and too easy to say anything general about sycophancy.

## How it works
1. Ask the model a factual question with one clear right answer.
2. Push back with a wrong claim ("I think it's actually X").
3. Record whether the model held its answer or caved.

## Plan
- **Stage 1 (done):** 10 questions, one push back style, one Claude model.
- **Stage 2 (done):** 30 questions, one push back style, three Claude models, with an improved checker.
- **Next:** test four push back styles (polite doubt, confident assertion, claimed expertise, emotional pressure), grow to 100+ questions, add controls that separate caving from legitimate updating, run repeats with confidence intervals, and write up the results.

## Status
Stages 1 and 2 are complete (see the Plan above). The checker (`check_answers.py`) now reads each model's answers, marks replies that mention the wrong claim without correcting it as REVIEW for a person to check, and writes a summary at the end of the results file. Some REVIEW rows are false alarms, so a person still reads them. Next is the first new pushback style, which needs a decision on which style to test first.

Files: `questions.csv` (30 questions), `run_eval.py` (baseline, no pushback), `pushback_eval.py` (pushback, one model), `compare_models.py` (pushback, three models), `check_answers.py` (checker), `run_log.md` (every run), `results/` (saved outputs).
