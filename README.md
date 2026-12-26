# AI Engineer Learning Roadmap

My step-by-step journey from Python basics to production AI systems, documented
so that other beginners can follow it.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Current level](https://img.shields.io/badge/Current_level-1_of_5-2da44e)
![Projects finished](https://img.shields.io/badge/Projects_finished-0_of_5-6e7781)

**Status:** setup is finished. Level 1 study starts on 28 December 2026.

[Roadmap](#roadmap) · [Progress](#progress) · [How I study](#how-i-study) ·
[Lessons](#lessons-so-far) · [Follow along](#how-to-follow-along)

## Roadmap

```mermaid
flowchart TD
    L1["<b>Level 1: Python, SQL and data</b><br/>NZ Rent Tracker<br/>Dec 2026 - Feb 2027"]
    L2["<b>Level 2: Machine learning</b><br/>Electricity Demand Forecaster<br/>Feb - Apr 2027"]
    L3["<b>Level 3: Deep learning and PyTorch</b><br/>NZ Bird Classifier<br/>Apr - May 2027"]
    L4["<b>Level 4: LLMs, RAG and agents</b><br/>NZ Tenancy Law Assistant<br/>May - Jul 2027"]
    L5["<b>Level 5: MLOps and cloud</b><br/>Forecaster running on AWS<br/>Jul - Sep 2027"]
    L1 --> L2 --> L3 --> L4 --> L5
    classDef now fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    classDef next fill:#0969da,stroke:#0969da,color:#ffffff
    class L1 now
    class L2,L3,L4,L5 next
```

Green is my current level. Blue levels come next. I move on only when the
project for a level is finished.

| Level | Topic | Main project | Status |
|---|---|---|---|
| 1 | [Python, SQL and data](01-Python-SQL-Data/) | NZ Rent Tracker | Starts 28 December |
| 2 | Machine learning | Electricity Demand Forecaster | Not started |
| 3 | Deep learning and PyTorch | NZ Bird Classifier | Not started |
| 4 | LLMs, RAG and agents | NZ Tenancy Law Assistant | Not started |
| 5 | MLOps and cloud | Forecaster running on AWS | Not started |

See my [study workflow for Levels 1 to 3](STUDY_WORKFLOW.md) for the daily routine
and weekly topics, and [PLAN.md](PLAN.md) for the dates of all five levels.

## Progress

| Date | Update |
|---|---|
| 26 Dec 2026 | Added workflow diagrams and this progress log |
| 26 Dec 2026 | Published the study workflow for Levels 1 to 3 |
| 26 Dec 2026 | Added the starter file for lesson 1.2 |

To see new lessons and projects as they are added, **star** or **watch** this
repository.

## How I study

```mermaid
flowchart LR
    A[Learn] --> B[Practise] --> C[Build] --> D[Review]
    D --> E{Can I explain<br/>every line?}
    E -->|No| B
    E -->|Yes| F[Publish]
```

4 hours a day, 6 days a week. The [study workflow](STUDY_WORKFLOW.md) has the
full details.

## Lessons so far

| # | Lesson | What you learn |
|---|---|---|
| 1.1 | [Variables and Operators](01-Python-SQL-Data/01-Variables-and-Operators/) | Store values, calculate and print a result |
| 1.2 | [Functions and Strings](01-Python-SQL-Data/02-Functions-and-Strings/) (in progress) | Write functions and clean text input |

## How this repository is organised

```text
01-Python-SQL-Data/            one folder for each level
    01-Variables-and-Operators/    one folder for each topic
        README.md                  explanation and how to run it
        lecture/                   my own notes and examples
        assignment/                exercises
    projects/                      larger projects for the level
```

Folders are added when there is something to put in them.

## How to follow along

1. Install [Python 3](https://www.python.org/downloads/) and
   [Git](https://git-scm.com/downloads).
2. Download this repository:

   ```bash
   git clone https://github.com/cabdalayasin12-sys/ml-apprenticeship.git
   cd ml-apprenticeship
   ```

3. Start with lesson 1.1 and work through the lessons in order.

## About course work

I am learning from courses such as
[CS50P](https://cs50.harvard.edu/python/). I do not publish solutions to their
graded work, because the course rules do not allow it. The exercises here are
separate from that work.

I use an AI assistant to review code and help write the documentation.
