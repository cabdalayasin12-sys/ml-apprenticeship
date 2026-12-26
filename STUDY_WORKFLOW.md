# Study workflow: Levels 1 to 3

How I study each day, and what I cover each week, from Python basics to deep
learning. The dates are targets: I move to the next level when its project is
finished, not when the date arrives.

**Time:** 4 hours a day, 6 days a week (24 hours). Friday is a rest day.

## Timeline

```mermaid
gantt
    title Levels 1 to 3
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Level 1
    Python, pandas and SQL        :l1a, 2026-12-28, 2027-01-25
    SQL and NZ Rent Tracker       :l1b, 2027-01-25, 2027-02-08
    section Level 2
    Machine learning              :l2a, 2027-02-08, 2027-03-15
    Electricity Demand Forecaster :l2b, 2027-03-15, 2027-04-05
    section Level 3
    Deep learning and PyTorch     :l3a, 2027-04-05, 2027-04-26
    NZ Bird Classifier            :l3b, 2027-04-26, 2027-05-17
```

## Daily workflow

```mermaid
flowchart LR
    A["Learn<br/>1 h 15 min"] --> B["Practise<br/>45 min"] --> C["Break"] --> D["Build<br/>1 h 45 min"] --> E["Notes and commit<br/>15 min"]
```

| Time | What I do |
|---|---|
| 1 h 15 min | Watch the lecture or read, and type out the examples |
| 45 min | Practise the new idea in small exercises |
| Break | Away from the screen |
| 1 h 45 min | Build the assignment or project |
| 15 min | Write notes in my own words and commit my work |

## Workflow for each topic

```mermaid
flowchart TD
    A[Learn one topic] --> B[Practise with exercises]
    B --> C[Build something original]
    C --> S{Stuck for<br/>15 minutes?}
    S -->|Yes| H[Read the error, check the docs,<br/>then ask for a hint]
    H --> C
    S -->|No| D[Review the code]
    D --> E{Can I explain<br/>every line?}
    E -->|No| B
    E -->|Yes| F[Publish with a README]
```

1. **Learn:** study one topic.
2. **Practise:** complete the course exercises.
3. **Build:** write an original exercise without copying.
4. **Review:** fix problems and make sure I can explain every line.
5. **Publish:** add the code and a README to this repository.

If I am stuck for 15 minutes, I read the error again and check the
documentation. After that, I ask for a hint, not the answer.

## Level 1: Python, SQL and data

**28 December 2026 to 7 February 2027**

| Week | Dates | Topics | Output |
|---|---|---|---|
| 1 | 28 Dec - 3 Jan | [CS50P](https://cs50.harvard.edu/python/) Lectures 0-3: functions, conditionals, loops, exceptions | Rent Affordability Checker |
| 2 | 4 - 10 Jan | CS50P Lectures 4-6: libraries, unit tests, files | A tested program that reads a CSV file |
| 3 | 11 - 17 Jan | CS50P Lectures 7-9: regular expressions, classes, further topics | A small program using a class |
| 4 | 18 - 24 Jan | [pandas](https://www.youtube.com/playlist?list=PL-osiE80TeTsWmV9i9c58mdDCSskIFdDS), start [SQL](https://www.youtube.com/watch?v=SSKVgrwhzus) | Analysis of one public dataset |
| 5 | 25 - 31 Jan | SQL joins, grouping and window functions; start the project | First SQL queries, project started |
| 6 | 1 - 7 Feb | Main project | NZ Rent Tracker |

### Main project: NZ Rent Tracker

- [ ] One command downloads, cleans and saves the data
- [ ] Running it twice creates no duplicates
- [ ] Data is stored in PostgreSQL, with at least 8 useful SQL queries
- [ ] At least 15 tests pass automatically on GitHub
- [ ] The dashboard is online
- [ ] The README lets a stranger run it in 10 minutes

## Level 2: Machine learning

**8 February to 4 April 2027**

Main course:
[Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)

| Week | Dates | Topics | Output |
|---|---|---|---|
| 7 | 8 - 14 Feb | Linear regression, cost and gradient descent | Linear regression written from scratch |
| 8 | 15 - 21 Feb | Logistic regression, overfitting, regularisation | A classifier on a public dataset |
| 9 | 22 - 28 Feb | Neural network basics | A small network with written notes |
| 10 | 1 - 7 Mar | Model evaluation, decision trees, boosted trees | Comparison of three models |
| 11 | 8 - 14 Mar | Clustering, anomaly detection, FastAPI, [Docker](https://www.youtube.com/watch?v=pg19Z8LL06w) | A model served through an API |
| 12 - 14 | 15 Mar - 4 Apr | Main project | Electricity Demand Forecaster |

### Main project: Electricity Demand Forecaster

- [ ] Predicts New Zealand demand 24 hours ahead
- [ ] Beats a "same hour last week" baseline by at least 10% on mean absolute
      error, or explains clearly why it cannot
- [ ] Uses time-based validation, with an untouched final test period
- [ ] Compares at least 3 models and analyses the worst errors
- [ ] Runs as a live API in Docker

## Level 3: Deep learning and PyTorch

**5 April to 16 May 2027**

Main course:
[PyTorch for Deep Learning](https://www.youtube.com/watch?v=V_xro1bcAuA), with
its [free online book](https://www.learnpytorch.io/)

| Week | Dates | Topics | Output |
|---|---|---|---|
| 15 | 5 - 11 Apr | Tensors, training loops, classification | A training loop I wrote myself |
| 16 | 12 - 18 Apr | CNNs, custom datasets, experiment tracking | An image classifier with tracked experiments |
| 17 | 19 - 25 Apr | Transfer learning, backpropagation and transformers ([Zero to Hero](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)) | A fine-tuned pretrained model |
| 18 - 20 | 26 Apr - 16 May | Main project | NZ Bird Classifier |

### Main project: NZ Bird Classifier

- [ ] Covers at least 15 species, using openly licensed photos
- [ ] Compares a small CNN built from scratch with a fine-tuned model
- [ ] Reaches a macro-F1 of at least 0.85, with results for each species
- [ ] Has no near-duplicate photos shared between training and test sets
- [ ] Includes tracked experiments, a model card and a public demo

## Rules I follow

- Graded course solutions stay out of this repository.
- A level is finished only when every box for its project is ticked.
- If I fall behind, I move the dates instead of skipping the project.
