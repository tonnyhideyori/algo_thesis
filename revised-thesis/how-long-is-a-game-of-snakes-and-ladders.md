# How long is a game of snakes and ladders?

**Edwin Beatus Ismail**<br>
Chair of Algorithms for Intelligent Systems, University of Passau<br>
Examiner: Prof. Dr. Dirk Sudholt. Second examiner: PD Dr. Lorenz Gilch

Master's thesis, submitted 5 August 2021<br>
**Revised and extended edition, December 2026**

> **About this edition.** This is not the text that was examined in 2021. It keeps the research questions, the structure and the experiments of the submitted thesis, but explains them in more detail and corrects several errors. All results were recomputed and all figures were redrawn. It was prepared with the help of Claude AI. [Appendix C](#appendix-c-changes-from-the-submitted-thesis) lists what changed. The submitted PDF remains in the repository, unchanged.

---

## Abstract

Snakes and ladders is a race game of pure chance with roots in ancient India. Because the next position of a player depends only on the current square and the next roll, the game can be modelled exactly as an absorbing Markov chain, and the expected number of turns can be calculated with linear algebra. Most earlier studies changed one parameter of the game, the size of a uniform die, and kept the board fixed. This thesis changes both the board and the distribution of the die.

We generate sets of 1,000 random boards for each number of snakes and ladders and calculate the exact expected length of the game on every board. We study boards with snakes only, with ladders only and with equal numbers of both. We also study snakes and ladders of fixed length, a different finishing rule, a pair of dice, uniform dice of different sizes and a harmonic die, for which a jump of $d$ squares has a probability proportional to $1/d$. A Monte Carlo simulation is used as an independent check of the model.

On the original board, the best uniform die has 15 sides and needs 25.81 turns on average, while a harmonic die with 69 sides needs only 21.75 turns. This is the shortest game of all dice studied, and it answers an open question about non-uniform spinners. No die is best on every board: with 13 or more snakes and equally many ladders, a uniform die with 15 sides beats the harmonic dice we tested. Snakes affect the length much more than ladders. With snakes only and a 6-sided die, the length grows faster than exponentially with the number of snakes, and some random boards cannot be finished at all. With equal numbers of both, the length of a typical board hardly changes, but the mean rises because of a few extreme boards.

Besides the mean, we calculate the median, the mode, the variance, the standard deviation and the quartiles. The original game has a mean of 39.2 turns, a median of 32, a mode of 22 and a standard deviation of 25.2 turns. The snakes and ladders lengthen the game by only 6 turns compared with an empty board, but they make its standard deviation about four times as large.

---

## Contents

1. [Introduction](#1-introduction)
2. [Literature review](#2-literature-review)
   - 2.1 [History of probability and games of chance](#21-history-of-probability-and-games-of-chance)
   - 2.2 [Probability and board games](#22-probability-and-board-games)
   - 2.3 [Related work](#23-related-work)
3. [Methodology](#3-methodology)
   - 3.1 [Research questions](#31-research-questions)
   - 3.2 [The game as a Markov chain](#32-the-game-as-a-markov-chain)
   - 3.3 [Finishing on or beyond the last square](#33-finishing-on-or-beyond-the-last-square)
   - 3.4 [Playing with two dice](#34-playing-with-two-dice)
   - 3.5 [Random snakes and ladders](#35-random-snakes-and-ladders)
   - 3.6 [The harmonic die](#36-the-harmonic-die)
   - 3.7 [Analysis of the results](#37-analysis-of-the-results)
   - 3.8 [Measures of central tendency and spread](#38-measures-of-central-tendency-and-spread)
4. [Results](#4-results)
   - 4.1 [Effect of the number of snakes and ladders](#41-effect-of-the-number-of-snakes-and-ladders)
   - 4.2 [Effect of the size of the die](#42-effect-of-the-size-of-the-die)
   - 4.3 [Effect of the finishing rule](#43-effect-of-the-finishing-rule)
   - 4.4 [Effect of a pair of dice](#44-effect-of-a-pair-of-dice)
   - 4.5 [The harmonic die](#45-the-harmonic-die)
   - 4.6 [Effect of position](#46-effect-of-position)
   - 4.7 [Central tendency and spread](#47-central-tendency-and-spread)
5. [Discussion](#5-discussion)
6. [Conclusion](#6-conclusion)
7. [References](#references)
8. [Appendix A: Program listings](#appendix-a-program-listings)
9. [Appendix B: Matrices of the demonstration board](#appendix-b-matrices-of-the-demonstration-board)
10. [Appendix C: Changes from the submitted thesis](#appendix-c-changes-from-the-submitted-thesis)

---

## 1 Introduction

Snakes and ladders is one of the best known board games in the world. It descends from an Indian game known, among other names, as Moksha Patam. That game was a moral lesson as much as a pastime. The ladders stood for virtues such as honesty: a player who landed on a virtue climbed towards liberation. The snakes stood for vices such as theft: a player who landed on a vice slid back to a lower state of life. The Indian boards had more snakes than ladders, a reminder that the good path is harder to follow than the bad one.

The game reached England in the nineteenth century, during British rule in India. The English version adapted the virtues and vices to Victorian ideas of morality, and it is reported to have used equal numbers of snakes and ladders, so that every sin had a matching chance of redemption [Ara]. Over time the moral meaning faded and a simple children's race game remained. In the United States the game was published in 1943 as *Chutes and Ladders* [Cha15], where slides replace the snakes.

The version studied in this thesis is the one analysed by Althoen, King and Schilling [AKS93]. The board has 100 squares, 9 ladders and 10 snakes ([Figure 1](#figure-1)). The rules are as follows.

- The token starts off the board, on an imaginary square 0.
- In every turn the player rolls a 6-sided die, or spins a spinner, and moves the token forward by that number of squares.
- If the token lands at the bottom of a ladder, it climbs to the top. If it lands on the head of a snake, it slides down to the tail.
- The game ends when the token lands exactly on square 100. If a roll would carry the token past square 100, the token stays where it is and the turn is lost.

<a id="figure-1"></a>
![The original board with 9 ladders and 10 snakes](figures/01-original-board.png)

*Figure 1: The original board. Arrows show the direction of travel.*

There are no decisions in this game. A player cannot play well or badly, and the winner is decided by the dice alone. For children this is a virtue, because a five-year-old can beat a parent. For mathematicians it is also a virtue, because a game without decisions is a pure random process, and its properties can be calculated. The first question anyone asks about such a process is the one in the title: how long does it take?

For the original game the answer has been known for decades. A single player needs 39.2 turns on average. But this number belongs to one board, one die and one finishing rule. As soon as any of them changes, the answer changes too, and often in ways that are not obvious. A larger die moves the token faster but makes it harder to land exactly on the last square. An additional ladder can make the game longer, and an additional snake can make it shorter. This makes the game a good small laboratory for a more general question: how do the structure of a random process and the distribution of its steps affect the time it needs to reach its goal?

The motivation of this thesis is to answer some of the questions that earlier work left open. We study how the average length of the game changes when its parameters are changed. The parameters are the number, length and position of the snakes and ladders, the size of the die, the distribution of the die, and the finishing rule. A particular goal is to find out how short the average game can be made by changing the die alone.

The thesis is organised as follows. Chapter 2 reviews the history of probability, introduces absorbing Markov chains and summarises earlier work on the game. Chapter 3 states the research questions and describes the model for every variant of the game. Chapter 4 presents the results. Chapter 5 discusses what they mean, and Chapter 6 draws conclusions and suggests further work.

---

## 2 Literature review

### 2.1 History of probability and games of chance

For most of human history, chance was not regarded as something that could be calculated. The outcome of an event was attributed to the gods, and people who could predict an event, such as a lunar eclipse, were seen as their messengers. A win in a game of chance was taken as a sign of divine favour. Gambling was common, but there was no theory of gambling.

This changed in the seventeenth century, and games of chance were the reason. The French gambler Chevalier de Méré knew from experience that it was profitable to bet on at least one six in four rolls of a die [GS06]. The advantage is small but real, since

$$1-\left(\tfrac{5}{6}\right)^4 \approx 0.518 .$$

De Méré took his gambling problems to the mathematician Blaise Pascal, who discussed them with Pierre de Fermat [DB15]. Their correspondence is usually seen as the beginning of probability theory. They counted the possible outcomes of a game systematically and arrived at the idea of the mean, or expected value.

Pascal linked the counting of outcomes with the binomial coefficients. If a fair coin with the sides heads ($H$) and tails ($T$) is tossed twice, the possible outcomes are $HH$, $HT$, $TH$ and $TT$. These are exactly the terms of the expansion

$$(H+T)^2 = HH + HT + TH + TT . \tag{1}$$

If the order does not matter, $HT$ and $TH$ describe the same result and can be combined:

$$(H+T)^2 = H^2 + 2HT + T^2 . \tag{2}$$

The coefficients count how many of the four equally likely outcomes give each result. Two heads or two tails each have a probability of $1/4$, and one of each has a probability of $2/4 = 1/2$. With three tosses there are eight outcomes and

$$(H+T)^3 = H^3 + 3H^2T + 3HT^2 + T^3 . \tag{3}$$

The probability of two heads and one tail is therefore $3/8$, and the probability of three heads is $1/8$. The same idea is used in [Section 3.4](#34-playing-with-two-dice) to find the distribution of the sum of two dice.

Pascal and Fermat laid the foundation of classical probability through this analysis of combinations and permutations. The Dutch mathematician Christiaan Huygens turned it into a textbook, *De Ratiociniis in Ludo Aleae* (On Reasoning in Games of Chance) [DB15]. In the classical view, the probability of an event is the number of favourable outcomes divided by the number of all possible outcomes, provided that all outcomes are equally likely.

Jacob Bernoulli added the law of large numbers. If an experiment is repeated many times under the same conditions, the observed proportion of an event approaches its probability $p$. In $N$ independent trials the expected number of occurrences is

$$E(X) = Np .$$

This law is the reason why the simulations in this thesis work. If a game is played many times, the average number of turns approaches the expected number of turns.

The law is often misunderstood. The *gambler's fallacy* is the belief that past results must be balanced by future ones, for example that tails is "due" after five heads in a row. The law of large numbers says nothing of the kind. A coin has no memory, and the next toss is heads with probability $1/2$ whatever came before. The proportion approaches $1/2$ because early deviations become small compared with the growing number of trials, not because they are corrected. Casinos rely on the law in this correct form: a small advantage in each game becomes a predictable income over many games.

The English mathematician Thomas Bayes approached the problem from the other side. Bernoulli assumed that the probability of success is known and asked what will be observed. Bayes asked what can be concluded about an unknown probability once a number of successes and failures has been observed. His work led to the systematic use of conditional probability, and it is the basis of what is now called the subjective, or Bayesian, interpretation, in which a probability expresses a degree of belief that is updated by evidence.

Siméon Denis Poisson combined both views in his *Recherches sur la probabilité des jugements en matière criminelle et en matière civile* [Poi19]. He described probability as the reason we have to believe that an event has happened or will happen, and he measured it by the ratio of favourable cases to all cases that are equally possible.

Two interpretations thus stand side by side. In the objective, or frequentist, interpretation, a probability is a property of a repeatable experiment and can be estimated by repetition. In the subjective interpretation, it is a degree of belief that depends on the available information. For a fair die the two agree, and the calculations in this thesis do not depend on the choice. We use both routes to a number: exact calculation from a model, and estimation by repeated simulation.

### 2.2 Probability and board games

In the simplest problems of probability the events are independent. If $E_1, E_2, \dots, E_n$ are independent events with the probabilities $P_1, P_2, \dots, P_n$, the probability that all of them occur is the product

$$P(E_1, E_2, \dots, E_n) = P_1 \cdot P_2 \cdots P_n .$$

The rolls of a die are independent in this sense. The positions of a token on a board are not. A token on square 50 can be on square 53 after the next turn, but a token on square 10 cannot. The next position depends on the current one.

Suppose the next position depends on the current position *and on nothing else*. Then the probability of a whole path $s_1, s_2, \dots, s_n$ is the probability of its starting point multiplied by the probabilities of the single steps:

$$P(s_1, s_2, \dots, s_n) = P(s_1)\cdot p_{s_1 s_2}\cdot p_{s_2 s_3}\cdots p_{s_{n-1}s_n} .$$

A process with this property is called a Markov chain [Fel68].

#### 2.2.1 Theory of Markov chains

A finite Markov chain consists of a set of states $S = \lbrace s_1, s_2, \dots, s_n\rbrace$. The chain starts in one of these states and moves from state to state in discrete steps. If it is in state $s_i$, it moves to state $s_j$ with the probability $p_{ij}$. This probability does not depend on how the chain reached $s_i$. The chain may also stay where it is, with the probability $p_{ii}$. The numbers $p_{ij}$ are called transition probabilities. They can be written as a square matrix $P$, the transition matrix, in which every row adds up to 1.

Two kinds of states are important here. A state is *absorbing* if the chain can never leave it, that is, if $p_{ii} = 1$. A state is *transient* if there is a positive probability that the chain leaves it and never returns. A transient state can be visited several times, but only a finite number of times. States to which the chain returns with certainty are called *recurrent*. An absorbing state is a special case of a recurrent state. Recurrent and transient are therefore opposites.

A chain is called an *absorbing Markov chain* if it has at least one absorbing state and if an absorbing state can be reached from every state. In such a chain every state that is not absorbing is transient, and the chain is absorbed sooner or later with probability 1.

##### 2.2.1.1 Example: the way to the bus

A student leaves the university ($U$) and goes to the Klostergarten ($K$). From there he goes to the supermarket ($S$) with a probability of 0.3 or to the bus station ($BS$) with a probability of 0.7. From the supermarket he returns to the Klostergarten with a probability of 0.2 or goes on to the bus station with a probability of 0.8. At the bus station he takes the bus ($B$) with a probability of 0.8, but he may also change his mind and go back to the Klostergarten with a probability of 0.05 or to the supermarket with a probability of 0.15. Once he is on the bus, he does not come back.

<a id="figure-2"></a>
```mermaid
graph LR
    U((U)) -->|1| K((K))
    K -->|0.3| S((S))
    K -->|0.7| BS((BS))
    S -->|0.2| K
    S -->|0.8| BS
    BS -->|0.05| K
    BS -->|0.15| S
    BS -->|0.8| B((B))
    B -->|1| B
```

*Figure 2: Markov chain for the movement of the student. U = university, K = Klostergarten, S = supermarket, BS = bus station, B = bus.*

With the states in the order $U, K, S, BS, B$, the transition matrix is

$$
P = \begin{pmatrix}
0 & 1 & 0 & 0 & 0 \\
0 & 0 & 0.3 & 0.7 & 0 \\
0 & 0.2 & 0 & 0.8 & 0 \\
0 & 0.05 & 0.15 & 0 & 0.8 \\
0 & 0 & 0 & 0 & 1
\end{pmatrix}.
$$

The state $B$ is absorbing and the other four are transient. Two questions suggest themselves [GS06]:

1. How often is each place visited before the student takes the bus?
2. How many steps does it take on average until he takes the bus?

##### 2.2.1.2 The fundamental matrix

Both questions are answered by the same matrix. We order the states so that the $t$ transient states come first and the $a$ absorbing states come last. The transition matrix then has the *canonical form*

$$
P = \begin{pmatrix} Q & R \\ 0 & I \end{pmatrix}. \tag{4}
$$

Here $Q$ is a $t \times t$ matrix with the transitions between transient states, $R$ is a $t \times a$ matrix with the transitions from transient to absorbing states, $0$ is an $a \times t$ zero matrix and $I$ is the $a \times a$ identity matrix.

The entry $(i,j)$ of the power $Q^k$ is the probability of being in the transient state $s_j$ after $k$ steps when the chain starts in $s_i$. The expected number of visits to $s_j$ is the sum of these probabilities over all $k$. Since $Q^k$ tends to zero in an absorbing chain, the geometric series converges:

$$
N = I + Q + Q^2 + Q^3 + \cdots = (I-Q)^{-1}. \tag{5}
$$

The matrix $N$ is called the *fundamental matrix*. Its entry $n_{ij}$ is the expected number of times that the chain is in state $s_j$ before absorption if it starts in state $s_i$. The start itself counts as a visit, which is why the diagonal entries are at least 1.

If we add up all entries of a row, we get the expected number of steps spent in all transient states together, which is the expected time until absorption. With a column vector $v$ of ones, all these sums are obtained at once:

$$
T = N v . \tag{6}
$$

For the student, $Q$ is the upper left $4 \times 4$ block of $P$, and we obtain

$$
I-Q=\begin{pmatrix}
1 & -1 & 0 & 0 \\
0 & 1 & -0.3 & -0.7 \\
0 & -0.2 & 1 & -0.8 \\
0 & -0.05 & -0.15 & 1
\end{pmatrix},
\qquad
N=\begin{pmatrix}
1 & 1.170 & 0.539 & 1.250 \\
0 & 1.170 & 0.539 & 1.250 \\
0 & 0.319 & 1.283 & 1.250 \\
0 & 0.106 & 0.219 & 1.250
\end{pmatrix}.
$$

The second row belongs to the Klostergarten. A student who starts there visits the university 0 times, the Klostergarten 1.17 times, the supermarket 0.54 times and the bus station 1.25 times before he takes the bus. The last number can be checked by hand. Every visit to the bus station ends on the bus with a probability of 0.8, so the expected number of visits is $1/0.8 = 1.25$, whatever the starting point.

The expected number of steps until the student takes the bus is

$$
T = Nv = \begin{pmatrix} 3.959 \\ 2.959 \\ 2.852 \\ 1.576 \end{pmatrix}.
$$

From the university it takes 3.96 steps on average. We checked this with a simulation of 100,000 walks, which gave an average of 3.96 ([Listing 1](#listing-1)). The simulation and the calculation agree, as the law of large numbers leads us to expect. The difference is that the calculation is exact and takes one matrix inversion, while the simulation is an estimate whose accuracy depends on the number of repetitions.

#### 2.2.2 Board games as Markov chains

Several board games can be analysed in this way, among them Monopoly, Hi Ho! Cherry-O and snakes and ladders. What they have in common is that the next position depends only on the current position and on a random device such as a die or a spinner. In a race game there is a starting point, a set of positions that can be visited repeatedly, and a final position where the game ends. The positions along the way are transient states, and the final position is an absorbing state.

##### 2.2.2.1 Hi Ho! Cherry-O

In this children's game each player tries to collect 10 cherries in a bucket. A spinner has seven equal sectors:

- **One, two, three or four cherries** (four sectors): the player moves that many cherries from the tree to the bucket.
- **Bird** and **dog** (two sectors): the player returns two cherries to the tree. A player with one cherry returns that one, and a player with none does nothing.
- **Spilled bucket** (one sector): the player returns all cherries to the tree.

The number of cherries in the bucket is the state of the chain. The states 0 to 9 are transient. State 10 is absorbing, because the game ends as soon as a player has all 10 cherries. Every sector has a probability of $1/7$. [Figure 3](#figure-3) shows the chain.

<a id="figure-3"></a>
![Markov chain of Hi Ho! Cherry-O](figures/21-cherry-o-chain.png)

*Figure 3: Markov chain for Hi Ho! Cherry-O. The number in each circle is the number of cherries in the bucket. The grey line at the bottom collects all moves back to an empty bucket.*

The same information in matrix form is

$$
P = \frac17\begin{pmatrix}
3&1&1&1&1&0&0&0&0&0&0\\
3&0&1&1&1&1&0&0&0&0&0\\
3&0&0&1&1&1&1&0&0&0&0\\
1&2&0&0&1&1&1&1&0&0&0\\
1&0&2&0&0&1&1&1&1&0&0\\
1&0&0&2&0&0&1&1&1&1&0\\
1&0&0&0&2&0&0&1&1&1&1\\
1&0&0&0&0&2&0&0&1&1&2\\
1&0&0&0&0&0&2&0&0&1&3\\
1&0&0&0&0&0&0&2&0&0&4\\
0&0&0&0&0&0&0&0&0&0&7
\end{pmatrix}. \tag{7}
$$

The first row shows how to read it. With an empty bucket, bird, dog and spilled bucket all leave the bucket empty, so the probability of staying in state 0 is $3/7$. In states 1 and 2, the same three sectors all empty the bucket. In the last transient rows, the probabilities of collecting too many cherries are added to state 10. For example, with nine cherries any of the four cherry sectors ends the game, so the entry is $4/7$.

Equation (6) gives an expected length of 15.8 turns for one player. We do not pursue this game any further, but it shows that the method is not limited to one game. Only the matrix changes.

##### 2.2.2.2 Snakes and ladders

Snakes and ladders has the same structure. The process is memoryless: where the token goes next depends on the square it is on and on the next roll, and not on how it got there. Each square is a state, and the probabilities of the sides of the die are the transition probabilities. Unlike in Hi Ho! Cherry-O, the final state must be hit exactly. This small difference in the rules has a large effect, as Chapter 4 will show.

### 2.3 Related work

**The first Markov models.** According to Glass, Lucas and Needleman [GLN19], the first authors to model the game as a Markov process were Daykin, Jeacocke and Neal [DJN67]. The analysis that this thesis builds on is the one by Althoen, King and Schilling [AKS93]. They simulated ten runs of 1,000 games each and obtained an average of 39.1 turns. Their Markov chain analysis gave an exact expected length of 39.2 turns. They also found that the game reacts to added snakes and ladders in ways that contradict intuition. An additional snake from square 29 to square 27 *shortens* the game from 39.2 to 38.0 turns. The reason is that the snake returns the token to a point just before square 28, where the longest ladder of the board starts, so the player gets a second chance to reach it. Johnson [Joh03] used the game to teach Markov chains. The authors of [AKS93] did not study how the length of the snakes and ladders affects the game.

**Different sizes of the die.** Cheteyan, Hengeveld and Jones [LJ11] kept the original board and changed the range $n$ of a uniform spinner. Their results are given in [Table 1](#table-1). A larger spinner first shortens the game and then makes it longer again. The minimum of 25.81 turns is reached with 15 sides. They also noticed that the spinners with 99 and 100 sides give the same expected length, and they asked how the game could be shortened with other distributions of the spinner or other arrangements of the snakes and ladders. This open question is the starting point of this thesis.

<a id="table-1"></a>

| n | E | n | E | n | E | n | E | n | E |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1** | ∞ | **21** | 27.53 | **41** | 40.30 | **61** | 56.81 | **81** | 73.46 |
| **2** | 60.76 | **22** | 27.58 | **42** | 41.05 | **62** | 57.67 | **82** | 74.40 |
| **3** | 65.90 | **23** | 28.12 | **43** | 41.84 | **63** | 58.53 | **83** | 75.34 |
| **4** | 54.49 | **24** | 28.78 | **44** | 42.74 | **64** | 59.45 | **84** | 76.29 |
| **5** | 45.56 | **25** | 29.10 | **45** | 43.54 | **65** | 60.33 | **85** | 77.23 |
| **6** | 39.23 | **26** | 29.72 | **46** | 44.35 | **66** | 61.19 | **86** | 78.16 |
| **7** | 34.70 | **27** | 30.07 | **47** | 45.15 | **67** | 62.07 | **87** | 79.05 |
| **8** | 31.85 | **28** | 30.64 | **48** | 45.98 | **68** | 62.94 | **88** | 79.99 |
| **9** | 30.30 | **29** | 31.46 | **49** | 46.85 | **69** | 63.77 | **89** | 80.91 |
| **10** | 28.77 | **30** | 32.14 | **50** | 47.67 | **70** | 64.66 | **90** | 81.85 |
| **11** | 27.43 | **31** | 32.90 | **51** | 48.53 | **71** | 65.59 | **91** | 82.80 |
| **12** | 27.02 | **32** | 33.61 | **52** | 49.38 | **72** | 66.50 | **92** | 83.74 |
| **13** | 26.22 | **33** | 34.32 | **53** | 50.25 | **73** | 67.39 | **93** | 84.64 |
| **14** | 25.98 | **34** | 35.05 | **54** | 51.03 | **74** | 68.22 | **94** | 85.57 |
| **15** | 25.81 | **35** | 35.77 | **55** | 51.87 | **75** | 69.12 | **95** | 86.46 |
| **16** | 25.84 | **36** | 36.50 | **56** | 52.55 | **76** | 69.88 | **96** | 87.43 |
| **17** | 25.97 | **37** | 37.26 | **57** | 53.40 | **77** | 70.76 | **97** | 88.39 |
| **18** | 26.39 | **38** | 38.05 | **58** | 54.24 | **78** | 71.65 | **98** | 89.28 |
| **19** | 26.71 | **39** | 38.83 | **59** | 55.12 | **79** | 72.56 | **99** | 90.28 |
| **20** | 27.21 | **40** | 39.54 | **60** | 55.98 | **80** | 72.55 | **100** | 90.28 |

*Table 1: Expected number of turns $E$ to complete the original game with a uniform die of $n$ sides [LJ11]. The values were recomputed for this edition.*

**The last two sizes.** Connors and Glass [CG14] proved the observation about 99 and 100 sides. For any board with $n$ squares, the expected length is the same for uniform dice with $n$ and $n-1$ sides. In [Section 4.5](#45-the-harmonic-die) we show with a short argument that the same is true for the harmonic die.

**Boards without snakes and ladders.** Glass, Lucas and Needleman [GLN19] removed all snakes and ladders, which makes the game easier to analyse. In this case the shortest game with a uniform die takes about 26 turns. Our own calculation agrees: the minimum is 26.00 turns with 13 sides. Frassetto et al. [FGLSY18] treat unusual spinners and combinations of different dice.

**Blind search and the harmonic distribution.** Dietzfelbinger, Rowe, Wegener and Woelfel [Die+10] studied a process that is closely related to the game but comes from computer science. A token is placed at a random position in $\lbrace 0, \dots, n\rbrace$. In every round a jump $d \in \lbrace 1, \dots, n\rbrace$ is drawn from a fixed distribution $\mu$. If the token is at a position $x \ge d$, it moves to $x - d$. Otherwise it stays where it is. The question is how long the token takes to reach 0. Apart from the random starting position, this is a game without snakes and ladders in which the target must be hit exactly.

They proved that the best possible distribution has an expected time of

$$
\min_\mu E_\mu(T) = \Theta\big((\log n)^2\big), \qquad n \to \infty . \tag{8}
$$

The notation $\Theta$ describes the order of growth: for large $n$ the time lies between two constant multiples of $(\log n)^2$. An example of a distribution that reaches this order is the *harmonic distribution*, in which a jump $d$ has a probability proportional to $1/d$. The normalising constant is the harmonic number

$$
H_n = \sum_{d=1}^{n} \frac1d . \tag{9}
$$

The result is a statement about growth. It does not give the constant, it does not say that the harmonic distribution is optimal for a particular $n$, and it says nothing about snakes and ladders. It does suggest that a harmonic die is a promising candidate for a short game, and this is why we use it to answer the open question of [LJ11].

---

## 3 Methodology

### 3.1 Research questions

#### 3.1.1 Effect of snakes and ladders on the average length of the game

The original board gives an average of 39.2 turns [AKS93], but there is little research on what happens on other boards. We therefore ask:

- How does the average length change with the number of snakes and the number of ladders?
- Do snakes and ladders have an equally strong effect, so that equal numbers of both cancel each other?
- How does the length of the individual snakes and ladders matter?
- How does their position on the board matter?

#### 3.1.2 Effect of the die on the average length of the game

Cheteyan, Hengeveld and Jones [LJ11] varied the size of the die, but all their dice were uniform. We ask:

- Is a uniform die with 15 sides also the best uniform die on other boards?
- What happens if two dice are used, or if the game also ends beyond the last square?
- How short does the game become with a harmonic die, which was suggested by the results of Dietzfelbinger et al. [Die+10]?

#### 3.1.3 Hypotheses

We started with four expectations, which the results will confirm only in part:

1. The average length increases with the number of snakes and decreases with the number of ladders.
2. With equal numbers of snakes and ladders, the average length stays roughly constant.
3. The harmonic die gives the shortest average length.
4. A harmonic die works best if it has as many sides as the board has squares.

### 3.2 The game as a Markov chain

A second player does not influence the path of the first one, so it is enough to model a game with one player. The states are the squares $0, 1, \dots, 100$, where 0 is the starting position off the board. This gives a $101 \times 101$ transition matrix $P$, in which $P_{i,j}$ is the probability of moving from square $i$ to square $j$ in one turn.

We build the matrix in two steps. First we ignore the snakes and ladders. Then we add them, which gives a new matrix $P^{\ast}$.

#### 3.2.1 The board without snakes and ladders

Let $m$ be the last square of the board and let $n$ be the number of sides of a uniform die. Three rules define the matrix:

$$P_{i,\,i+j} = \frac1n \qquad \text{for } 0 \le i < m,\ 1 \le j \le n \text{ and } i+j \le m, \tag{10}$$

$$P_{i,\,i} = \frac{n-(m-i)}{n} \qquad \text{for } m-n < i < m, \tag{11}$$

$$P_{m,m} = 1 . \tag{12}$$

Equation (10) describes an ordinary move. Equation (11) describes a lost turn. From square $i$ there are only $m-i$ squares left, so the $n-(m-i)$ largest results of the die would carry the token past the end, and the token stays where it is. Equation (12) makes the last square absorbing. All other entries are zero.

On a board with 100 squares and a 6-sided die, turns can be lost only from square 95 onwards. On square 99 only a roll of 1 helps, so a player who is one step away from winning loses five out of six turns.

#### 3.2.2 Adding snakes and ladders

A token never rests on the head of a snake or at the bottom of a ladder. It moves on to the other end in the same turn. Let $a$ be the square where a snake or ladder starts and let $b$ be the square where it ends. The probability of reaching $a$ has to be added to the probability of reaching $b$, and the row and the column of $a$ become zero:

$$P^{\ast}_{k,b} \leftarrow P^{\ast}_{k,b} + P^{\ast}_{k,a} \quad \text{for all } k, \tag{13}$$

$$P^{\ast}_{k,a} \leftarrow 0 \quad \text{and} \quad P^{\ast}_{a,k} \leftarrow 0 \quad \text{for all } k. \tag{14}$$

The steps are repeated for every snake and every ladder. The order does not matter, because no square is used by more than one snake or ladder.

#### 3.2.3 A demonstration board

We use a small board to illustrate the method. It has $4 \times 4$ squares, one ladder from 4 to 13 and two snakes, from 6 to 3 and from 14 to 7 ([Figure 4](#figure-4)). The die has 4 sides. The board is used only for demonstration. All results in Chapter 4 are for boards with 100 squares.

<a id="figure-4"></a>
![Demonstration board with 16 squares](figures/02-demo-board.png)

*Figure 4: The demonstration board with 16 squares, one ladder and two snakes.*

The transition matrix has $17 \times 17$ entries. The full matrices $P$ and $P^{\ast}$ are printed in [Appendix B](#appendix-b-matrices-of-the-demonstration-board). A few rows are enough to see how they are built.

- **Row 0.** Without snakes and ladders, squares 1, 2, 3 and 4 are each reached with a probability of 0.25. With the ladder, a roll of 4 ends on square 13. In $P^{\ast}$ the entry 0.25 therefore moves from column 4 to column 13.
- **Rows 12 and 13.** In $P$ these two rows are identical. From square 12, the four rolls lead to 13, 14, 15 and 16. From square 13, the rolls 1, 2 and 3 lead to 14, 15 and 16, and a roll of 4 is lost, so the token stays on 13. In both cases squares 13 to 16 have a probability of 0.25 each.
- **Row 15.** Only a roll of 1 ends the game. The token stays on square 15 with a probability of 0.75.
- **Rows 4, 6 and 14.** In $P^{\ast}$ these rows are zero, because the token never rests on these squares.

The chain is absorbing [AKS93; Joh03], so $P^{\ast}$ can be written in the canonical form (4). $Q$ consists of the first 16 rows and columns. Equations (5) and (6) give the expected number of turns from every square. [Table 2](#table-2) compares them with a simulation of the game ([Algorithm 1](#algorithm-1)).

<a id="table-2"></a>

| Square | Markov chain | Simulation | | Square | Markov chain | Simulation |
|---:|---:|---:|---|---:|---:|---:|
| 0 | 9.175 | 9.176 | | 9 | 7.308 | 7.302 |
| 1 | 9.160 | 9.148 | | 10 | 7.517 | 7.514 |
| 2 | 9.122 | 9.121 | | 11 | 6.814 | 6.809 |
| 3 | 8.968 | 8.969 | | 12 | 5.451 | 5.451 |
| 5 | 9.100 | 9.100 | | 13 | 5.451 | 5.456 |
| 7 | 8.353 | 8.353 | | 15 | 4.000 | 3.998 |
| 8 | 7.772 | 7.773 | | | | |

*Table 2: Expected number of turns on the demonstration board, starting from each square. Squares 4, 6 and 14 are omitted because the token never rests there. The simulated values are those of the submitted thesis.*

From the start, the game takes 9.18 turns on average. The table shows some features of the game that return on the large board. Square 10 is worse than square 9, although it is closer to the goal, because the snake on square 14 is a larger threat from there. From square 15 the player needs 4 turns on average to move a single step, since the chance of rolling a 1 is only $1/4$. About a quarter of the whole game is spent waiting on that square.

<a id="algorithm-1"></a>
**Algorithm 1: Simulation of one game**

```text
count ← 0
token ← 0
while token < board do
    roll  ← random integer from 1 to dice
    count ← count + 1
    if token + roll ≤ board then
        token ← token + roll
        for each snake or ladder (start, end) do
            if token = start then
                token ← end
                leave the for loop
            end
        end
    end
end
return count
```

A lost turn is counted, but only once. This detail matters: in the submitted thesis, the program for the harmonic die counted such a turn twice, which led to a wrong conclusion about the random number generator ([Appendix C](#appendix-c-changes-from-the-submitted-thesis)).

### 3.3 Finishing on or beyond the last square

Many families play with a simpler rule: the game ends as soon as the token reaches the last square *or passes it*. No turn is ever lost at the end.

There are two ways to model this rule. The first is to add the squares beyond the end of the board as further absorbing states. With a die of $n$ sides, the token can end up on any of the squares $m, m+1, \dots, m+n-1$. This gives $n$ absorbing states instead of one:

$$P_{i,\,i+j} = \frac1n \quad \text{for } 0 \le i < m \text{ and } 1 \le j \le n, \tag{15}$$

$$P_{i,i} = 1 \quad \text{for } m \le i \le m+n-1 . \tag{16}$$

The demonstration board has the squares 0 to 15 as transient states and the squares 16 to 19 as absorbing states, so the matrix has $20 \times 20$ entries. For the matrix $Q$, all $n$ absorbing states must be removed.

The second way is to combine all of these states into one. Every roll that would pass the last square is counted as a move onto it. Both ways give the same matrix $Q$ and therefore the same expected length. Snakes and ladders are added with equations (13) and (14) as before.

On the demonstration board this rule reduces the expected length from 9.18 to 6.57 turns.

### 3.4 Playing with two dice

The next variant uses two dice in every turn. The token moves by the sum of both. This raises a problem with the original finishing rule. The smallest sum of two ordinary dice is 2, so a token on square 99 can never land exactly on square 100, and the game cannot be finished. There are several ways out:

- **Finish on or beyond the last square**, as in Section 3.3.
- **Let one die start from 0.** The first die shows 1 to $n$ and the second shows 0 to $n-1$. The smallest sum is then 1, and the original rule can be kept.
- **Add an imaginary square.** The game ends on the last square or on one additional square behind it, so that a sum of 2 is enough to finish from square 99.

Each option leads to a different transition matrix. In all of them the probability of a move is no longer $1/n$ but the probability of a particular sum.

#### 3.4.1 The distribution of the sum

For two ordinary 6-sided dice the distribution is well known:

| Sum | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Probability | 0.028 | 0.056 | 0.083 | 0.111 | 0.139 | 0.167 | 0.139 | 0.111 | 0.083 | 0.056 | 0.028 |

and for two 4-sided dice, as used on the demonstration board:

| Sum | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Probability | 0.0625 | 0.125 | 0.1875 | 0.25 | 0.1875 | 0.125 | 0.0625 |

Listing all combinations by hand becomes tedious for larger or more numerous dice. A generating function solves the problem in general, in the same spirit as the binomial expansion in equation (3). The number of ways to roll the sum $t$ with $k$ dice of $s$ sides is the coefficient of $x^t$ in [Usp37; Wei]

$$f(x) = \left(x + x^2 + \cdots + x^s\right)^k = x^k\left(\frac{1-x^s}{1-x}\right)^k . \tag{17}$$

Each factor stands for one die, and choosing the term $x^i$ from a factor means that this die shows $i$. Expanding both parts of the fraction gives

$$f(x) = x^k \sum_{r=0}^{k} (-1)^r \binom{k}{r} x^{sr} \sum_{l=0}^{\infty} \binom{k+l-1}{l} x^l . \tag{18}$$

The coefficient of $x^t$ collects all terms with $t = k + sr + l$. Dividing by the number $s^k$ of all outcomes gives the probability

$$P(t,k,s) = \frac{1}{s^k}\sum_{r=0}^{\lfloor (t-k)/s\rfloor} (-1)^r \binom{k}{r}\binom{t-sr-1}{k-1} . \tag{19}$$

For two dice the formula becomes very simple. With $k = 2$ only the terms $r = 0$ and $r = 1$ can occur, and the result is

$$P(t,2,s) = \frac{s-|t-(s+1)|}{s^2} \qquad \text{for } 2 \le t \le 2s . \tag{20}$$

For two 4-sided dice this is $(4-|t-5|)/16$, and for two 6-sided dice it is $(6-|t-7|)/36$. Both agree with the tables above. The distribution is a triangle with its peak at $s+1$.

<a id="figure-5"></a>
![Distribution of the jump for the pair of dice](figures/03-pair-distribution.png)

*Figure 5: Distribution of the jump with a pair of 6-sided dice. Left: one die shows 0 to 5, as used in this thesis. Right: two ordinary dice.*

#### 3.4.2 One die starts from 0

If one die shows 0 to $s-1$, every sum is smaller by 1. The probability of a jump of $j$ squares is therefore $P(j+1,2,s)$:

$$P_{i,\,i+j} = \frac{s-|j-s|}{s^2} \quad \text{for } 1 \le j \le 2s-1 \text{ and } i+j \le m, \tag{21}$$

$$P_{i,i} = 1 - \sum_{j \ne i} P_{i,j} . \tag{22}$$

Equation (22) collects all lost turns. [Algorithm 2](#algorithm-2) builds the matrix.

<a id="algorithm-2"></a>
**Algorithm 2: Transition matrix for a pair of dice, one of which starts from 0**

```text
P ← zero matrix of size (board + 1) × (board + 1)
for i ← 0 to board do
    for j ← 1 to 2 × dice − 1 do
        if i + j ≤ board then
            P[i, i + j] ← (dice − |j − dice|) / dice²
        end
    end
    P[i, i] ← 1 − (sum of all other entries in row i)
end
return P
```

With 6-sided dice the jump lies between 1 and 11, with a mean of 6. This is the version we use for all results with a pair of dice, because it keeps the original finishing rule and can therefore be compared directly with single dice. On the demonstration board, with 4-sided dice, it gives an expected length of 13.23 turns, which is longer than the 9.18 turns with one die. From square 15 the only useful result is a sum of 1, which has a probability of just $1/16$.

#### 3.4.3 An imaginary square behind the last one

With two ordinary dice, the game can also be made finite by accepting one imaginary square behind the end of the board. On the demonstration board both square 16 and the imaginary square 17 are absorbing. From square 15, a sum of 2 reaches square 17 and ends the game. The transition matrix is

$$P_{i,\,i+j} = \frac{s-|j-(s+1)|}{s^2} \quad \text{for } 0 \le i < m,\ 2 \le j \le 2s \text{ and } i+j \le m+1, \tag{23}$$

and the remaining probability of each row is placed on the diagonal, as in equation (22). Square 1 is never visited, because the smallest sum is 2 and no snake on this board leads there. On the demonstration board this variant takes 9.08 turns. We describe it for completeness and do not use it in Chapter 4.

### 3.5 Random snakes and ladders

To study the effect of the snakes and ladders in general, we cannot rely on a single board. For each number of snakes and ladders we generate 1,000 random boards, calculate the exact expected length on each of them and look at the distribution of the results.

The random numbers come from the Python module `random`, which uses the Mersenne Twister. This is a pseudo-random number generator that produces floating-point numbers in the half-open interval $[0,1)$ and is suitable for simulation.

A random board must satisfy the following conditions:

- **No square is used twice.** Once a square is the start or the end of a snake or ladder, it is removed from the pool. If a snake and a ladder started on the same square, it would not be clear where the token should go. If one snake ended where another one started, the token would slide twice, and the two would act as one longer snake.
- **No snake starts on the last square.** Otherwise the game would never end.

<a id="algorithm-3"></a>
**Algorithm 3: Random board with a given number of snakes and ladders**

```text
input: numberSnakes, numberLadders
board ← empty list;  used ← empty set
snakes ← 0;  ladders ← 0
while snakes < numberSnakes or ladders < numberLadders do
    x ← random integer from 1 to 100
    y ← random integer from 1 to 100
    if x ∈ used or y ∈ used then continue
    if y > x and snakes < numberSnakes and y ≠ 100 then
        add the snake (y → x) to board
        snakes ← snakes + 1;  used ← used ∪ {x, y}
    else if y < x and ladders < numberLadders then
        add the ladder (y → x) to board
        ladders ← ladders + 1;  used ← used ∪ {x, y}
    end
end
return board
```

For the experiments with a fixed length $L$, only pairs with $|x-y| = L$ are accepted. The rest of the algorithm is the same. If the remaining free squares no longer allow another snake or ladder of this length, the board is discarded and a new one is started.

Three groups of boards were generated with random lengths: boards with 1 to 30 snakes, boards with 1 to 30 ladders, and boards with 1 to 21 of both. We use the original boards, which are stored in the history of the repository. The boards with fixed lengths of 5 and 10 were not stored, so new ones were generated for this edition with a fixed seed.

#### 3.5.1 Boards that cannot be finished

The conditions above do not guarantee that a board can be finished. If six snake heads stand on six consecutive squares, a 6-sided die cannot carry the token past them. Unless a ladder leads over the barrier, the token is trapped below it for ever, and the expected length is infinite.

This has an important consequence. As soon as a board has at least six snakes, there is a small but positive probability that a random board cannot be finished. The *mean* length over all possible random boards is then infinite, however rare such boards are. No sample of finite size can estimate it.

We therefore report three numbers instead of one:

- the **median** over all boards, which is not affected by a few extreme boards,
- the **mean of the boards that can be finished**, with its standard error,
- the **number of boards that cannot be finished**.

Such boards are found directly from the transition matrix. We determine all squares that can be reached from the start and check whether the last square can be reached from each of them. If it cannot, the expected length is infinite.

### 3.6 The harmonic die

The work of Dietzfelbinger et al. [Die+10] suggests that the distribution of the jumps is the key to a short process. We therefore replace the uniform die by a harmonic one. For a die with $n$ sides, the probability of rolling $d$ is

$$\mu_n(d) = \frac{1}{d\,H_n} \qquad \text{for } 1 \le d \le n, \tag{24}$$

where $H_n$ is the harmonic number from equation (9). Dividing by $H_n$ makes the probabilities add up to 1. For a die with 4 sides, $H_4 = 1 + \tfrac12 + \tfrac13 + \tfrac14 = 2.083$, and

$$\mu_4 = (0.48,\ 0.24,\ 0.16,\ 0.12) .$$

For the demonstration board we choose 16 sides, the number of squares on the board:

$$\mu_{16} = (0.296, 0.148, 0.099, 0.074, 0.059, 0.049, 0.042, 0.037, 0.033, 0.030, 0.027, 0.025, 0.023, 0.021, 0.020, 0.018) .$$

<a id="figure-6"></a>
![Harmonic distribution for a die with 16 sides](figures/04-harmonic-distribution.png)

*Figure 6: Probability of each jump for a harmonic die with 16 sides, compared with a uniform die.*

Small jumps are likely and large jumps are rare, but large jumps remain possible. This is the attraction of the harmonic die. At the start of the game, an occasional large jump covers a lot of ground. At the end, when only a few squares are left, the small jumps that are needed have a high probability. A uniform die with 16 sides wastes most of its rolls there. On square 15, the token stays where it is with a probability of 0.9375 with the uniform die, but only 0.704 with the harmonic die.

There is another way to see this. A jump between $d$ and $2d$ has roughly the same probability for every $d$, because the sum of $1/d$ over such a range is roughly $\ln 2$. The harmonic die is thus equally ready for every *scale* of distance. Whether the goal is 3, 30 or 80 squares away, a fair share of the rolls has the right size.

The transition matrix is built like the one for the uniform die, with $\mu_n(j)$ in place of $1/n$:

$$P_{i,\,i+j} = \mu_n(j) \quad \text{for } 0 \le i < m,\ 1 \le j \le n \text{ and } i+j \le m, \tag{25}$$

$$P_{i,i} = 1 - \sum_{j \ne i} P_{i,j} . \tag{26}$$

<a id="algorithm-4"></a>
**Algorithm 4: Transition matrix for any die**

```text
input: board, probabilities p[1..n] of the die
P ← zero matrix of size (board + 1) × (board + 1)
for i ← 0 to board do
    for j ← 1 to n do
        if i + j ≤ board then
            P[i, i + j] ← p[j]
        end
    end
    P[i, i] ← 1 − (sum of all other entries in row i)
end
return P
```

This algorithm covers all dice in this thesis. For a uniform die, $p[j] = 1/n$. For the harmonic die, $p[j] = \mu_n(j)$. For the pair of dice, $p[j]$ is given by equation (21). On the demonstration board, the harmonic die with 16 sides needs 10.36 turns, compared with 16.00 turns for a uniform die with 16 sides.

### 3.7 Analysis of the results

All results in Chapter 4 are calculated with the Markov chain unless stated otherwise. There are two reasons. First, the calculation is exact for a given board, while a simulation only gives an estimate. Second, it is much faster. A simulation needs many thousands of games for one board, and we analyse well over 100,000 boards.

The simulation remains useful as an independent check. It follows the rules of the game step by step and does not use a transition matrix, so an error in one of the methods would show up as a disagreement. [Figure 7](#figure-7) compares both for the original board and uniform dice from 2 to 100 sides. The two agree within the accuracy of the simulation. For the 6-sided die, 100,000 simulated games gave an average of 39.17 turns with a standard error of 0.08, and the Markov chain gives 39.23.

<a id="figure-7"></a>
![Simulation and Markov chain for uniform dice](figures/05-uniform-simulation.png)

*Figure 7: Average length of the original game with uniform dice. The bars show 95% confidence intervals of the simulation.*

Two sources of variation should not be confused in what follows. For a single board, the *expected length* is an exact number, although individual games differ widely. For a set of 1,000 random boards, the *mean over the boards* is an estimate, because another set of boards would give a slightly different mean. The standard error describes this second uncertainty. We give it wherever differences between means are interpreted.

### 3.8 Measures of central tendency and spread

An average alone does not describe a random quantity. Two games can have the same average length, although one of them always takes about that long and the other is sometimes very short and sometimes very long. We therefore describe the results with several measures.

**Central tendency.**

- The *mean* is the expected value. It takes every game into account, and a few very long games can raise it considerably.
- The *median* is the smallest number of turns within which at least half of all games end. It is not affected by the size of the extreme values.
- The *mode* is the most likely length.

If a distribution is symmetric with a single peak, the three measures coincide. If it has a long tail to the right, the mode is usually the smallest of them and the mean the largest.

**Spread.**

- The *variance* is the mean squared distance from the mean. Its unit is turns squared.
- The *standard deviation* (SD) is the square root of the variance and is measured in turns.
- The *coefficient of variation* (CV) is the standard deviation divided by the mean. It allows a comparison between games of different length.
- The *quartiles* $Q_1$ and $Q_3$ enclose the middle half of all games. The 90% quantile is the number of turns within which 90% of all games end.

#### 3.8.1 A single board

All of these measures can be calculated exactly from the Markov chain. Let $L_i$ be the random number of turns from square $i$, and let $T$ be the vector of the expected values from equation (6). One turn is always used, and the game then continues from the next square. Squaring this relation and taking expected values gives, for the vector $s$ of the values $E(L_i^2)$, the equation $s = v + 2QT + Qs$, and therefore $s = N(v + 2QT) = (2N-I)\,T$. The variances are

$$\mathrm{Var} = (2N - I)\,T - T \circ T, \tag{27}$$

where $\circ$ means that the entries are multiplied one by one.

The median, the mode and the quartiles need the whole distribution. The probability that the game has ended after at most $t$ turns is the entry of the last column in the first row of the $t$-th power of the transition matrix:

$$P(L_0 \le t) = \left(P^{\ast}\right)^t_{0,m} . \tag{28}$$

We checked the formulas with 100,000 simulated games for each of three dice. For the 6-sided die, the simulated standard deviation was 25.29 turns, and equation (27) gives 25.22. For the 15-sided die the values are 16.56 and 16.53, and for the harmonic die with 69 sides they are 14.88 and 14.94.

#### 3.8.2 A set of random boards

For random boards there are two kinds of spread:

- the spread **between boards**: some boards are faster than others, so the expected lengths of the 1,000 boards differ,
- the spread **within a board**: even on one board, some games are shorter than others.

If a board is chosen at random and one game is played on it, both contribute. With $\mu_B$ for the expected length and $\sigma_B^2$ for the variance on the board $B$, the law of total variance gives

$$\mathrm{Var}(L) = E\left(\sigma_B^2\right) + \mathrm{Var}\left(\mu_B\right) . \tag{29}$$

The standard deviation between boards must not be confused with the standard error in the tables of Chapter 4. The standard error describes how accurately the mean over all boards is known. It is the standard deviation between the boards divided by the square root of their number.

Means, variances and standard deviations are calculated from the boards that can be finished. Medians and quartiles are calculated from all boards. The expected length of a board is a continuous quantity and almost never takes the same value twice, so a mode is not meaningful for a set of boards.

---

## 4 Results

### 4.1 Effect of the number of snakes and ladders

In this section the die is uniform with 6 sides and the token must land exactly on square 100. The reference point is a board without snakes and ladders, on which the game takes 33.33 turns. The original board takes 39.23 turns, so its 10 snakes cost more time than its 9 ladders save.

#### 4.1.1 The original board in detail

The average alone gives an incomplete picture of a single game. The Markov chain also gives the probability that the game ends after exactly $t$ turns ([Figure 8](#figure-8)). The shortest possible game takes 7 turns. The most likely length is 22 turns, half of all games end within 32 turns, and 90% end within 72 turns. The variance is 636, which corresponds to a standard deviation of 25.2 turns. The distribution has a long tail to the right, and this tail pulls the average up to 39.2. A family that sits down to play should therefore not be surprised by a game of 20 turns or by one of 70. [Section 4.7](#47-central-tendency-and-spread) compares these measures for the other dice.

<a id="figure-8"></a>
![Distribution of the length of the original game](figures/06-length-distribution.png)

*Figure 8: Probability of each game length on the original board with a 6-sided die.*

#### 4.1.2 Snakes only

We expected the length of the game to increase with the number of snakes. It does, and dramatically ([Table 3](#table-3), [Figure 9](#figure-9)).

<a id="table-3"></a>

| Snakes | Mean of finishable boards | Median of all boards | Boards that cannot be finished |
|---:|---:|---:|---:|
| 0 | 33.3 | 33.3 | – |
| 1 | 37.4 (0.1) | 36.8 | 0 |
| 2 | 42.4 (0.2) | 41.6 | 0 |
| 4 | 57.8 (0.4) | 55.5 | 0 |
| 6 | 84.4 (0.9) | 78.9 | 0 |
| 8 | 132.7 (1.8) | 122.3 | 0 |
| 10 | 222.1 (3.6) | 193.6 | 0 |
| 12 | 376.5 (7.3) | 322.9 | 0 |
| 13 | 546.9 (11.5) | 460.9 | 1 |
| 14 | 755.1 (16.8) | 624.1 | 2 |
| 16 | 1,571 (38.0) | 1,253 | 8 |
| 18 | 3,060 (91.0) | 2,362 | 11 |
| 20 | 7,175 (249.0) | 5,290 | 25 |
| 25 | 62,826 (2,920.3) | 41,609 | 88 |
| 30 | 608,722 (45,117.0) | 490,297 | 253 |

*Table 3: Average length with snakes only and a 6-sided die, for 1,000 random boards per row. The standard error of the mean is given in brackets.*

<a id="figure-9"></a>
![Average length with snakes only](figures/07-snakes-only.png)

*Figure 9: Snakes only, 6-sided die. Left: average length on a logarithmic scale. Right: share of boards that cannot be finished.*

The first few snakes add only a few turns each. With 10 snakes the mean is already 222 turns, and with 20 snakes it is more than 7,000. On a logarithmic scale, exponential growth would appear as a straight line. The curve in Figure 9 bends upwards, so the growth is even faster than exponential. Between 1 and 10 snakes, each additional snake lengthens the game by about 22% on average. Between 20 and 30 snakes the figure is about 56%.

The reason is that snakes reinforce each other. A single snake can be passed by luck. When many snake heads are close together, almost every roll hits one of them, and the token has to pass the whole barrier in one go. After every failure it falls back and has to climb again. The number of attempts multiplies with every snake that makes the barrier denser.

In the extreme case the barrier closes. The first boards that cannot be finished appear in our sample at 13 snakes. With 20 snakes there are 25 of them among 1,000, and with 30 snakes one board in four is impossible. As explained in [Section 3.5.1](#351-boards-that-cannot-be-finished), the mean over all random boards is infinite from six snakes onwards. The median has no such problem. It grows from 36.8 turns with one snake to 5,290 turns with 20 snakes.

#### 4.1.3 Ladders only

With ladders only, the length decreases as expected ([Table 4](#table-4)).

<a id="table-4"></a>

| Ladders | Mean length |  | Ladders | Mean length |
|---:|---:|---:|---:|---:|
| 0 | 33.33 |  | 10 | 18.92 |
| 1 | 30.59 |  | 13 | 17.33 |
| 2 | 28.36 |  | 14 | 16.75 |
| 4 | 24.88 |  | 20 | 14.89 |
| 6 | 22.28 |  | 25 | 13.88 |
| 8 | 20.33 |  | 30 | 12.96 |

*Table 4: Mean length with ladders only and a 6-sided die, for 1,000 random boards per row.*

The first ladder saves almost three turns on average. After that the savings become smaller: the step from 13 to 14 ladders saves only about half a turn, and the step from 29 to 30 even less. Unlike snakes, ladders have diminishing returns. The more ladders there are, the more they compete for the same landings, and a token that has already climbed high no longer needs the ladders below it.

There is also a limit to what ladders can achieve, because even a perfect board needs some turns. If ladders lead from the squares 1 to 6 to the squares 95 to 100 in any order, the token is among the last six squares after the first roll. The average length of this game is exactly 6 turns. It is tempting to regard this as the smallest possible average, but it is not. Consider the seven ladders

$$1\to94,\quad 2\to95,\quad 3\to96,\quad 4\to97,\quad 5\to98,\quad 6\to93,\quad 99\to100 .$$

The last ladder makes square 99 as good as square 100. From each of the squares 94 to 98, two of the six results now finish the game instead of one. The average length falls to 4.08 turns. We do not claim that this is the minimum.

#### 4.1.4 Equal numbers of snakes and ladders

Our hypothesis was that equal numbers of snakes and ladders would cancel each other, so that the length would stay roughly constant. [Table 5](#table-5) and [Figure 10](#figure-10) show that the answer depends on what is meant by "the length".

<a id="table-5"></a>

| N | Mean | Standard error | Median | Boards that cannot be finished |
|---:|---:|---:|---:|---:|
| 1 | 34.16 | 0.12 | 33.7 | 0 |
| 2 | 35.30 | 0.20 | 34.4 | 0 |
| 3 | 35.94 | 0.26 | 34.5 | 0 |
| 4 | 36.80 | 0.33 | 34.2 | 0 |
| 5 | 38.04 | 0.40 | 34.9 | 0 |
| 6 | 39.36 | 0.51 | 35.1 | 0 |
| 7 | 39.50 | 0.51 | 35.2 | 0 |
| 8 | 41.79 | 0.62 | 36.6 | 0 |
| 9 | 42.81 | 0.75 | 35.8 | 0 |
| 10 | 42.75 | 0.76 | 36.4 | 0 |
| 11 | 45.28 | 1.03 | 36.4 | 0 |
| 12 | 44.62 | 0.92 | 36.2 | 0 |
| 13 | 47.94 | 1.09 | 37.9 | 0 |
| 14 | 48.45 | 1.35 | 36.6 | 2 |
| 15 | 53.15 | 2.18 | 36.6 | 0 |
| 16 | 49.32 | 1.40 | 35.7 | 1 |
| 17 | 56.01 | 4.89 | 36.8 | 1 |
| 18 | 51.22 | 1.74 | 37.0 | 1 |
| 19 | 54.21 | 2.61 | 36.9 | 3 |
| 20 | 50.53 | 1.77 | 35.6 | 3 |
| 21 | 53.83 | 2.29 | 35.6 | 3 |

*Table 5: Average length with equal numbers of snakes and ladders and a 6-sided die, for 1,000 random boards per row. $N$ is the number of snakes and also the number of ladders.*

<a id="figure-10"></a>
![Average length with equal numbers of snakes and ladders](figures/09-equal-numbers.png)

*Figure 10: Equal numbers of snakes and ladders, 6-sided die. The shaded area contains the middle half of the boards.*

The *mean* rises from 34.2 turns with one snake and one ladder to values around 54 with 19 to 21 of each. The *median* stays between 33.7 and 37.9 turns for all numbers. On a typical board, snakes and ladders do balance each other. What changes is the spread. With many snakes and ladders, some boards become very fast and others very slow. The fast boards cannot be faster than a few turns, but the slow ones can be slower without any limit. These few boards pull the mean up.

The effect can be seen in the largest mean of the table, 56.0 turns at $N = 17$. It has a standard error of 4.9 turns, the largest in the table, and it is caused mainly by a single board with an expected length of about 4,500 turns. Without this board the mean would be about 51.5. The means go up and down from 14 snakes and ladders onwards, and it is tempting to see a pattern in which even numbers give shorter games than odd ones. The differences are of the same size as the standard errors, however, so they are consistent with chance.

#### 4.1.5 Snakes and ladders of fixed length

A random snake or ladder has an average length of about a third of the board. To study the influence of the length, we repeated the experiments with snakes and ladders that all have a length of 5 or all have a length of 10 ([Figure 11](#figure-11), [Table 6](#table-6)).

<a id="figure-11"></a>
![Average length for snakes and ladders of fixed length](figures/08-fixed-length.png)

*Figure 11: Mean length for snakes and ladders of random length, length 10 and length 5, with a 6-sided die.*

<a id="table-6"></a>

| Number | Snakes, length 5 | Snakes, length 10 | Snakes, random | Ladders, length 5 | Ladders, length 10 | Ladders, random | Both, length 5 | Both, length 10 | Both, random |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 33.9 | 34.5 | 37.4 | 32.9 | 32.5 | 30.6 | 33.5 | 33.6 | 34.2 |
| 5 | 36.5 | 40.4 | 68.8 | 31.4 | 29.6 | 23.5 | 34.2 | 34.9 | 38.0 |
| 10 | 40.7 | 52.0 | 222.1 | 29.6 | 26.8 | 18.9 | 35.4 | 37.0 | 42.8 |
| 15 | 46.0 | 72.3 | 1,029 | 28.0 | 24.5 | 16.5 | 36.8 | 39.2 | 53.1 |
| 17 | 48.5 | 84.5 | 2,170 | 27.4 | 23.8 | 15.7 | 37.2 | 40.3 | 56.0 |
| 20 | 53.1 | 115.8 | 7,175 | 26.6 | 22.8 | 14.9 | – | – | 50.5 |

*Table 6: Mean length for different lengths of the snakes and ladders, for 1,000 random boards each.*

In all three cases, longer snakes and ladders have a stronger effect. With snakes only, short snakes are almost harmless. Even 20 snakes of length 5 bring the mean only to about 53 turns, while 20 snakes of random length bring it to more than 7,000. A short snake returns the token to a point from which it can try again at once, whereas a long one destroys the work of many turns. With ladders only, the order is reversed, since long ladders save more.

With equal numbers of both, the shortest games are those with the shortest snakes and ladders, and the length increases slowly with their number. The harm done by the snakes thus grows faster with their length than the benefit of the ladders.

### 4.2 Effect of the size of the die

#### 4.2.1 The original board

[Table 1](#table-1) shows the expected length of the original game for uniform dice with 2 to 100 sides. The length first falls steeply, reaches its minimum of 25.81 turns at 15 sides and then rises almost linearly to 90.28 turns at 99 and 100 sides. A die with 3 sides is worse than a die with 2 sides on this board. On a board without snakes and ladders this is not the case, so the effect comes from the particular positions of the snakes and ladders.

The shape of the curve is easy to explain on a board without snakes and ladders. The game then has two phases.

1. **The approach.** A die with $n$ sides moves the token $(n+1)/2$ squares per turn on average. A larger die shortens this phase.
2. **The finish.** From each of the last $n$ squares before the goal, exactly one of the $n$ results ends the game. The probability of finishing is therefore $1/n$ in every turn, whichever of these squares the token is on, and the finish takes $n$ turns on average. A larger die lengthens this phase.

With the last square $m$, the total is approximately

$$E \approx \frac{2(m-n)}{n+1} + n . \tag{30}$$

For $m = 100$ and $n = 6$, this gives 32.9 turns, and the exact value is 33.33. The first term falls and the second rises with $n$, and the best compromise lies near $n \approx \sqrt{2m} \approx 14$. The exact calculation gives 13 sides and 26.00 turns. For large $n$, the finish dominates, which explains the almost linear rise of the curve.

#### 4.2.2 Random boards

For the comparison on random boards we chose three dice: 6 sides, because this is the original die, 15 sides, because it is the best uniform die on the original board, and 100 sides, because it is the worst of the large ones. The die with 99 sides gives the same result as the one with 100 sides [CG14]. The results are shown in [Figure 12](#figure-12) and [Table 7](#table-7).

<a id="figure-12"></a>
![Comparison of uniform dice with 6, 15 and 100 sides](figures/10-die-size.png)

*Figure 12: Mean length with uniform dice of 6, 15 and 100 sides on random boards.*

<a id="table-7"></a>

| Number | Both, 6 | Both, 15 | Both, 100 | Snakes, 6 | Snakes, 15 | Snakes, 100 | Ladders, 6 | Ladders, 15 | Ladders, 100 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 34.2 | 26.5 | 99.9 | 37.4 | 27.0 | 100.0 | 30.6 | 25.7 | 99.9 |
| 5 | 38.0 | 27.4 | 99.5 | 68.8 | 31.1 | 100.0 | 23.5 | 24.0 | 99.5 |
| 7 | 39.5 | 27.8 | 99.1 | 102.4 | 33.9 | 100.0 | 21.3 | 23.2 | 99.4 |
| 10 | 42.8 | 28.8 | 98.7 | 222.1 | 40.4 | 100.0 | 18.9 | 22.3 | 99.0 |
| 15 | 53.1 | 30.9 | 97.2 | 1,029 | 57.5 | 100.0 | 16.5 | 21.2 | 99.0 |
| 20 | 50.5 | 32.0 | 95.6 | 7,175 | 95.6 | 100.0 | 14.9 | 20.2 | 98.3 |
| 21 | 53.8 | 32.9 | 95.1 | 10,297 | 106.0 | 100.0 | 14.7 | 20.1 | 98.5 |
| 30 | – | – | – | 608,722 | 410.6 | 100.0 | 13.0 | 19.0 | 97.6 |

*Table 7: Mean length with uniform dice of 6, 15 and 100 sides. Means are over the boards that can be finished.*

**Equal numbers of snakes and ladders.** The 15-sided die gives the shortest game of the three for every number of snakes and ladders. Its mean rises only from 26.5 to 32.9 turns. It is much less sensitive to the board than the 6-sided die, because it can jump over barriers of up to 14 snake heads. The 100-sided die needs between 95 and 100 turns, and its mean falls slightly as snakes and ladders are added.

**Snakes only.** The 15-sided die beats the 6-sided die on average for every number of snakes, and the advantage grows quickly. With 20 snakes the means are 95.6 and 7,175 turns. The 100-sided die behaves differently: its expected length is exactly 100 turns, whatever the number and position of the snakes. This is not an approximation. From every square, exactly one of the 100 results leads directly to square 100. The game therefore ends in every turn with a probability of $1/100$, wherever the token is, and a process of this kind takes 100 turns on average. A snake can change the position of the token but not its chance of winning. As a result, the slowest die becomes the best of the three on dangerous boards. It overtakes the 6-sided die at 7 snakes and the 15-sided die at 21 snakes.

**Ladders only.** From 5 ladders onwards, the 6-sided die is better than the 15-sided die. Many ladders do the work of a large die, because they carry the token upwards, and a small die has the advantage at the finish. For the 100-sided die, only a ladder that ends on square 100 can matter. By the argument above, all other ladders leave the chance of winning at $1/100$. Most random boards have no such ladder and give exactly 100 turns, so the mean falls only slightly, from 99.9 turns with one ladder to 97.6 with 30.

#### 4.2.3 Is 15 sides always the best uniform die?

The die with 15 sides is the best uniform die on the original board, and it is good on many others. It is not the best on every board. [Table 8](#table-8) shows the best uniform die between 2 and 40 sides for five kinds of boards.

<a id="table-8"></a>

| Boards | Best uniform die | Mean length | Mean length with 15 sides |
|---|---:|---:|---:|
| Original board | 15 sides | 25.81 | 25.81 |
| 10 ladders | 6 sides | 18.92 | 22.28 |
| 10 snakes | 22 sides | 35.90 | 40.36 |
| 10 snakes and 10 ladders | 15 sides | 28.83 | 28.83 |
| 20 snakes and 20 ladders | 16 sides | 31.87 | 31.98 |

*Table 8: Best uniform die for different kinds of boards. Except for the original board, each row is a mean over 1,000 random boards.*

Boards with many ladders favour smaller dice, and boards with many snakes favour larger ones. When snakes and ladders balance each other, the best size stays close to 15.

### 4.3 Effect of the finishing rule

If the game also ends when the token passes square 100, the original game takes 35.83 turns instead of 39.23. [Table 9](#table-9) and [Figure 13](#figure-13) compare the two rules on random boards.

<a id="table-9"></a>

| N | Land exactly on 100 | Reach or pass 100 | Difference |
|---:|---:|---:|---:|
| 1 | 34.16 | 29.61 | 4.55 |
| 2 | 35.30 | 30.41 | 4.88 |
| 3 | 35.94 | 30.77 | 5.17 |
| 4 | 36.80 | 31.12 | 5.68 |
| 5 | 38.04 | 32.00 | 6.04 |
| 6 | 39.36 | 32.94 | 6.42 |
| 7 | 39.50 | 32.78 | 6.72 |
| 8 | 41.79 | 33.92 | 7.87 |
| 9 | 42.81 | 34.87 | 7.94 |
| 10 | 42.75 | 34.27 | 8.48 |
| 11 | 45.28 | 36.30 | 8.98 |
| 12 | 44.62 | 35.49 | 9.13 |
| 13 | 47.94 | 37.48 | 10.46 |
| 14 | 48.45 | 37.70 | 10.74 |
| 15 | 53.15 | 40.22 | 12.92 |
| 16 | 49.32 | 37.87 | 11.45 |
| 17 | 56.01 | 41.28 | 14.73 |
| 18 | 51.22 | 38.30 | 12.93 |
| 19 | 54.21 | 39.49 | 14.71 |
| 20 | 50.53 | 38.02 | 12.51 |
| 21 | 53.83 | 39.81 | 14.01 |

*Table 9: Mean length with a 6-sided die for the two finishing rules. $N$ is the number of snakes and also the number of ladders.*

<a id="figure-13"></a>
![Comparison of the two finishing rules](figures/11-finish-rule.png)

*Figure 13: Mean length for the two finishing rules with a 6-sided die.*

The simpler rule always gives a shorter game, and both curves follow the same pattern because they are based on the same boards. They are not parallel. The gap grows from 4.5 turns with one snake and one ladder to about 14 turns with 21 of each. The reason is that waiting near the end is dangerous when there are many snakes. Under the original rule, a token that waits on a square such as 97 may reach a snake head on 98 or 99 before it reaches 100. Each lost turn gives the snakes near the end another chance.

### 4.4 Effect of a pair of dice

We now use the pair of dice from [Section 3.4.2](#342-one-die-starts-from-0), in which one die shows 1 to 6 and the other shows 0 to 5. The jump lies between 1 and 11 with a mean of 6. For a fair comparison we include a uniform die with 11 sides, which has the same range and the same mean. The two differ only in the shape of the distribution ([Figure 14](#figure-14), [Table 10](#table-10)).

<a id="figure-14"></a>
![Comparison of the pair of dice with single dice](figures/12-pair-of-dice.png)

*Figure 14: Mean length with a 6-sided die, a pair of dice and an 11-sided die.*

<a id="table-10"></a>

| Number | Both, 6 sides | Both, pair | Both, 11 sides | Snakes, 6 sides | Snakes, pair | Snakes, 11 sides | Ladders, 6 sides | Ladders, pair | Ladders, 11 sides |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 34.2 | 38.0 | 26.7 | 37.4 | 39.0 | 27.7 | 30.6 | 37.0 | 25.5 |
| 5 | 38.0 | 38.1 | 28.1 | 68.8 | 45.2 | 35.4 | 23.5 | 34.1 | 22.6 |
| 6 | 39.4 | 38.2 | 28.5 | 84.4 | 47.6 | 38.1 | 22.3 | 33.6 | 22.0 |
| 10 | 42.8 | 38.3 | 30.1 | 222.1 | 62.6 | 55.5 | 18.9 | 31.6 | 20.1 |
| 15 | 53.1 | 39.3 | 33.0 | 1,029 | 104.6 | 102.0 | 16.5 | 30.1 | 18.6 |
| 20 | 50.5 | 39.2 | 34.4 | 7,175 | 231.7 | 236.6 | 14.9 | 28.9 | 17.4 |
| 21 | 53.8 | 40.1 | 35.6 | 10,297 | 278.4 | 281.5 | 14.7 | 28.8 | 17.3 |
| 24 | – | – | – | 36,930 | 537.4 | 537.0 | 14.0 | 28.3 | 16.7 |
| 30 | – | – | – | 608,722 | 2,372 | 2,170 | 13.0 | 27.4 | 15.9 |

*Table 10: Mean length with one 6-sided die, the pair of dice and an 11-sided die.*

**Original board.** The pair needs 35.90 turns, compared with 39.23 turns for the 6-sided die and 27.43 turns for the 11-sided die.

**Equal numbers of snakes and ladders.** The mean for the pair is remarkably stable. It rises only from 38.0 to 40.1 turns, while the mean for the 6-sided die rises from 34.2 to about 54. The 6-sided die is better on boards with up to 5 snakes and 5 ladders, and the pair is better from 6 onwards. The 11-sided die beats the pair for all numbers we tested, but its mean rises faster, from 26.7 to 35.6 turns. If this trend continued, the pair would overtake it on boards with more snakes and ladders than we studied.

**Ladders only.** The pair is the slowest of the three. Its mean falls from 37.0 turns with one ladder to 27.4 with 30 ladders, while the 11-sided die falls from 25.5 to 15.9.

**Snakes only.** With few snakes the 11-sided die is clearly better. From about 16 to 26 snakes the two are almost equal. With 24 snakes, for example, their means are 537.4 and 537.0 turns, a difference far below the standard error of about 12 turns.

The disadvantage of the pair lies at the finish. From square 99, only a sum of 1 helps. It has a probability of $1/36$, so the token waits 36 turns on average, compared with 11 turns for the 11-sided die and 6 turns for the 6-sided die. Its distribution puts most of the weight on medium jumps, which are useful in the middle of the board and useless at the end. This cost is almost independent of the board, which explains why the mean is high but stable. On boards with many snakes, the time lost at the barriers dominates everything else, and the difference between the two dice disappears.

### 4.5 The harmonic die

#### 4.5.1 The original board

We now turn to the open question of [LJ11]: how short does the game become with another distribution? [Table 11](#table-11) gives the expected length of the original game for harmonic dice with up to 100 sides, and [Figure 15](#figure-15) compares them with uniform dice of the same size.

<a id="table-11"></a>

| n | E | n | E | n | E | n | E | n | E |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **1** | ∞ | **21** | 27.572 | **41** | 22.625 | **61** | 21.765 | **81** | 21.814 |
| **2** | 69.871 | **22** | 26.983 | **42** | 22.533 | **62** | 21.761 | **82** | 21.843 |
| **3** | 71.016 | **23** | 26.538 | **43** | 22.479 | **63** | 21.768 | **83** | 21.872 |
| **4** | 63.664 | **24** | 26.104 | **44** | 22.426 | **64** | 21.775 | **84** | 21.903 |
| **5** | 56.767 | **25** | 25.650 | **45** | 22.359 | **65** | 21.768 | **85** | 21.928 |
| **6** | 51.483 | **26** | 25.257 | **46** | 22.290 | **66** | 21.760 | **86** | 21.952 |
| **7** | 47.106 | **27** | 24.884 | **47** | 22.235 | **67** | 21.759 | **87** | 21.987 |
| **8** | 44.078 | **28** | 24.606 | **48** | 22.192 | **68** | 21.758 | **88** | 22.011 |
| **9** | 41.766 | **29** | 24.417 | **49** | 22.167 | **69** | 21.755 | **89** | 22.034 |
| **10** | 39.528 | **30** | 24.209 | **50** | 22.124 | **70** | 21.758 | **90** | 22.062 |
| **11** | 37.544 | **31** | 24.017 | **51** | 22.078 | **71** | 21.764 | **91** | 22.090 |
| **12** | 35.977 | **32** | 23.821 | **52** | 22.042 | **72** | 21.769 | **92** | 22.116 |
| **13** | 34.172 | **33** | 23.652 | **53** | 21.999 | **73** | 21.766 | **93** | 22.142 |
| **14** | 32.965 | **34** | 23.490 | **54** | 21.945 | **74** | 21.764 | **94** | 22.164 |
| **15** | 31.732 | **35** | 23.350 | **55** | 21.900 | **75** | 21.763 | **95** | 22.194 |
| **16** | 30.790 | **36** | 23.196 | **56** | 21.847 | **76** | 21.764 | **96** | 22.217 |
| **17** | 30.014 | **37** | 23.069 | **57** | 21.825 | **77** | 21.778 | **97** | 22.236 |
| **18** | 29.407 | **38** | 22.957 | **58** | 21.804 | **78** | 21.793 | **98** | 22.263 |
| **19** | 28.793 | **39** | 22.832 | **59** | 21.793 | **79** | 21.811 | **99** | 22.273 |
| **20** | 28.272 | **40** | 22.715 | **60** | 21.783 | **80** | 21.788 | **100** | 22.273 |

*Table 11: Expected number of turns $E$ to complete the original game with a harmonic die of $n$ sides.*

<a id="figure-15"></a>
![Harmonic and uniform dice of the same size](figures/13-harmonic-against-uniform.png)

*Figure 15: Average length with uniform and harmonic dice of the same size. The best size of each kind is marked.*

The minimum is 21.755 turns with 69 sides. This is about four turns, or 16%, less than the best uniform die, and 45% less than the ordinary 6-sided die. It is the shortest average length of all dice studied in this thesis.

The two curves have different shapes. The curve for the uniform die has a sharp minimum, and choosing too many sides is punished heavily. The curve for the harmonic die is almost flat from about 50 sides onwards: all sizes from 50 to 100 stay within 0.6 turns of the minimum. With few sides, the harmonic die is worse than the uniform one, because it prefers small jumps and approaches the goal slowly. From 22 sides onwards, it is better.

Without snakes and ladders the picture is similar. The best harmonic die has 76 sides and needs 18.60 turns, compared with 26.00 turns for the best uniform die.

#### 4.5.2 Dice with $n$ and $n-1$ sides

Table 11 gives the same value for 99 and 100 sides. Connors and Glass [CG14] proved this for uniform dice. The following argument shows that it holds for a wider class of dice, which includes the harmonic die.

Consider a board with $n$ squares and a die with $n$ sides. Let $q$ be the probability of its largest result, $n$. Assume that the smaller die with $n-1$ sides has the same distribution as the larger die under the condition that $n$ is not rolled. Uniform and harmonic dice have this property, because leaving out the largest result and rescaling the rest gives the uniform or harmonic die with $n-1$ sides.

- **From square 0**, the result $n$ wins immediately.
- **From every other square**, the result $n$ goes past the end, and the turn is lost.

Since the token never returns to square 0, the result $n$ is useful in the first turn only. Let $E_i$ be the expected length from square $i$ with the smaller die, and let $E'_i$ be the expected length with the larger one. After the first turn, the larger die is simply the smaller one with additional lost turns. Only a share $1-q$ of the turns counts, so

$$E'_i = \frac{E_i}{1-q} \qquad \text{for } i \ge 1 . \tag{31}$$

In the first turn, the larger die wins at once with the probability $q$. Otherwise it leads to a square with the same relative probabilities as the smaller die. If $A$ is the expected remaining length after the first turn with the smaller die, then $E_0 = 1 + A$ and

$$E'_0 = 1 + q\cdot 0 + (1-q)\cdot\frac{A}{1-q} = 1 + A = E_0 . \tag{32}$$

The chance of winning in the first turn exactly compensates the turns that are lost later. The argument holds for any snakes and ladders, as long as no snake starts on the last square and no snake leads back to square 0.

#### 4.5.3 Random boards

[Table 12](#table-12) and [Figure 16](#figure-16) compare the harmonic dice with 69 and 100 sides with the best uniform die on boards with equal numbers of snakes and ladders.

<a id="table-12"></a>

| N | Uniform, 15 sides | Harmonic, 69 sides | Harmonic, 100 sides | Uniform, 100 sides |
|---:|---:|---:|---:|---:|
| 1 | 26.46 | **19.41** | 19.52 | 99.93 |
| 2 | 26.75 | **20.20** | 20.36 | 99.74 |
| 3 | 26.90 | **20.92** | 21.14 | 99.73 |
| 4 | 27.18 | **21.72** | 21.99 | 99.71 |
| 5 | 27.38 | **22.51** | 22.84 | 99.52 |
| 6 | 27.67 | **23.27** | 23.63 | 99.39 |
| 7 | 27.76 | **23.95** | 24.35 | 99.15 |
| 8 | 28.45 | **25.70** | 26.16 | 99.08 |
| 9 | 28.54 | **25.87** | 26.35 | 98.81 |
| 10 | 28.83 | **26.91** | 27.44 | 98.73 |
| 11 | 29.22 | **27.89** | 28.45 | 98.30 |
| 12 | 29.34 | **28.31** | 28.90 | 98.14 |
| 13 | **30.17** | 30.63 | 31.31 | 98.16 |
| 14 | **30.40** | 30.91 | 31.59 | 97.75 |
| 15 | **30.88** | 32.14 | 32.85 | 97.25 |
| 16 | **30.93** | 32.75 | 33.47 | 97.02 |
| 17 | **31.23** | 33.21 | 34.00 | 97.03 |
| 18 | **31.60** | 34.16 | 34.97 | 96.81 |
| 19 | **32.32** | 35.96 | 36.83 | 96.41 |
| 20 | **31.98** | 35.82 | 36.71 | 95.58 |
| 21 | **32.89** | 37.20 | 38.11 | 95.11 |

*Table 12: Mean length with uniform and harmonic dice on boards with equal numbers of snakes and ladders.*

<a id="figure-16"></a>
![Harmonic dice and the 15-sided uniform die on random boards](figures/14-harmonic-random-boards.png)

*Figure 16: Mean length on boards with equal numbers of snakes and ladders.*

Compared with a uniform die of the same size, the harmonic die is a large improvement. With 21 snakes and 21 ladders, the 100-sided harmonic die needs 38.1 turns and the 100-sided uniform die needs 95.1.

The comparison with the 15-sided uniform die is less one-sided. On boards with up to 12 snakes and 12 ladders, both harmonic dice are faster. From 13 of each onwards, the uniform die is faster, and the gap widens to about 4 to 5 turns. The mean for the harmonic die nearly doubles over the range, while the mean for the uniform die grows by only a quarter.

This weakness comes from the preference for small jumps. The harmonic die with 100 sides rolls a 1 in 19% of all turns and a result of at most 3 in 35%. A token that moves in small steps lands on many different squares on its way, and on a crowded board many of those squares are snake heads. The uniform die with 15 sides makes fewer landings and so meets fewer snakes. The strength of the harmonic die, its precision at the finish, is worth less when the way there is full of snakes.

[Figure 17](#figure-17) shows the boards with snakes only and with ladders only.

<a id="figure-17"></a>
![Harmonic and uniform dice with snakes only and with ladders only](figures/15-harmonic-snakes-ladders-only.png)

*Figure 17: Mean length with snakes only and with ladders only.*

- **Snakes only.** The harmonic dice are better than the 15-sided uniform die for every number of snakes. With 20 snakes, the 100-sided harmonic die needs 60.1 turns and the 15-sided uniform die needs 95.6. Unlike the 100-sided uniform die, whose length is always 100, the harmonic die does react to snakes. With 29 or more snakes, the 100-sided harmonic die exceeds 100 turns, and the 100-sided uniform die becomes the better choice. The harmonic die with 100 sides has a small advantage over the one with 69 sides from 7 snakes onwards.
- **Ladders only.** The mean decreases with the number of ladders, but slowly: from 18.4 turns with one ladder to 14.6 with 30 for the 100-sided die. The 6-sided uniform die, which starts at 30.6 turns, falls to 13.0. It overtakes the 100-sided harmonic die at 17 ladders and the 69-sided one at 20.

The two observations on snakes seem to contradict each other. With snakes only, the harmonic die beats the uniform die on crowded boards, but with equal numbers of snakes and ladders it loses. The likely reason is that the uniform die profits more from the ladders. With 20 ladders and no snakes, the 15-sided uniform die gains about six turns compared with an empty board, and the harmonic die gains only about three.

#### 4.5.4 How often is each square visited?

The fundamental matrix also shows where the time is spent. The entry $n_{0j}$ is the expected number of turns that the token spends on square $j$ before the game ends. [Figure 18](#figure-18) shows these numbers for the original board and the 100-sided harmonic die.

<a id="figure-18"></a>
![Expected number of turns spent on each square](figures/16-square-visits.png)

*Figure 18: Expected number of turns spent on each square of the original board with a 100-sided harmonic die. Squares where a snake or ladder starts have the value 0.*

Square 99 has the largest value, 1.83 turns per game. It is followed by square 97 with 1.11, square 78 with 1.07, square 0 with exactly 1, and square 91 with 0.85. With the 69-sided harmonic die, the same five squares lead the list, with 1.68 turns on square 99. Square 78 is the tail of the snake on 98, and square 91 is the top of the ladder on 71. Squares 97 and 99 owe their values to lost turns.

The squares where a snake or ladder starts have the value 0, because the token never rests on them. Among the squares on which the token can rest, the least visited are 10, 17, 22, 18 and 23, all of them in the lower part of the board. A token that starts with one large jump never sees them, and no snake or ladder leads there.

The figure confirms where the harmonic die has its strength and where time is still lost. Only five of the squares from 1 to 70 reach an expected value of 0.2 turns. About two thirds of the whole game is spent above square 70, in the attempt to land exactly on 100.

#### 4.5.5 Simulation of the harmonic die

As for the uniform die, we checked the results with a simulation ([Figure 19](#figure-19)). The simulated averages agree with the Markov chain for all sizes of the die. With 69 sides, for example, 100,000 games gave an average of 21.73 turns with a standard error of 0.05, and the exact value is 21.75.

<a id="figure-19"></a>
![Simulation and Markov chain for harmonic dice](figures/18-harmonic-simulation.png)

*Figure 19: Average length of the original game with harmonic dice. The bars show 95% confidence intervals of the simulation.*

### 4.6 Effect of position

So far we have varied the number and the length of the snakes and ladders. Their position matters as well. Althoen, King and Schilling [AKS93] had already shown with the snake from 29 to 27 that a single addition can have a surprising effect. To study this systematically, we added one ladder or one snake of length 10 to the original board and repeated this for every position that does not touch the start of an existing snake or ladder. The die has 6 sides.

<a id="figure-20"></a>
![Effect of the position of an additional ladder or snake](figures/17-position.png)

*Figure 20: Change in the average length of the original game when one ladder or one snake of length 10 is added. Gaps are positions that were left out because they touch the start of an existing snake or ladder.*

Some examples:

| Addition to the original board | Average length | Change |
|---|---:|---:|
| none | 39.23 | |
| ladder 81 → 91 | 35.23 | −4.00 |
| ladder 23 → 33 | 39.87 | +0.64 |
| ladder 84 → 94 | 31.34 | −7.88 |
| snake 92 → 82 | 43.52 | +4.30 |
| snake 22 → 12 | 40.84 | +1.61 |
| snake 48 → 38 | 43.77 | +4.55 |
| snake 91 → 81 | 48.75 | +9.53 |
| snake 29 → 27 | 38.05 | −1.18 |

*Table 13: Effect of a single additional snake or ladder on the original board with a 6-sided die.*

**Position near the end matters most on average.** An additional ladder that ends on square 90 or above saves 4.8 turns on average, while a ladder that ends below 90 saves only 0.8. An additional snake that starts on square 90 or above costs 5.8 turns on average, and a snake that starts below 90 costs 1.1.

**There are many exceptions.** The snake from 48 to 38 costs more than the snake from 92 to 82, although it lies in the middle of the board. The snake from 91 to 81 is especially harmful because it spoils the ladder from 71 to 91, whose top becomes the head of a snake.

**An addition can have the opposite effect.** Of the 58 possible ladders of length 10, 14 make the game *longer*. Of the 57 possible snakes of length 10, 14 make it *shorter*. In both cases the exceptions belong to the same squares: 29 to 37, and 78 to 86. The reason is that a square 10 steps further back is then the better place to be, because it lies just in front of the two most valuable ladders, the one from 28 to 84 and the one from 80 to 100. A ladder that carries the token past them is harmful, and a snake that returns the token to a point in front of them is helpful.

### 4.7 Central tendency and spread

The previous sections mostly compared means. This section adds the other measures from [Section 3.8](#38-measures-of-central-tendency-and-spread).

#### 4.7.1 The original board

<a id="table-14"></a>

| Die | Mean | Median | Mode | Variance | SD | CV | Q1 | Q3 | 90% quantile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uniform, 6 sides | 39.23 | 32 | 22 | 636.3 | 25.22 | 0.64 | 22 | 50 | 72 |
| Uniform, 6 sides, may pass 100 | 35.83 | 29 | 20 | 545.4 | 23.35 | 0.65 | 20 | 45 | 66 |
| Pair, 1–6 plus 0–5 | 35.90 | 26 | 14 | 919.3 | 30.32 | 0.84 | 17 | 44 | 73 |
| Uniform, 11 sides | 27.43 | 24 | 16 | 248.4 | 15.76 | 0.57 | 16 | 35 | 48 |
| Uniform, 15 sides | 25.81 | 22 | 13 | 273.2 | 16.53 | 0.64 | 14 | 33 | 48 |
| Uniform, 100 sides | 90.28 | 59 | 1 | 9,328.9 | 96.59 | 1.07 | 22 | 126 | 215 |
| Harmonic, 69 sides | 21.75 | 18 | 12 | 223.2 | 14.94 | 0.69 | 11 | 28 | 41 |
| Harmonic, 100 sides | 22.27 | 18 | 11 | 254.5 | 15.95 | 0.72 | 11 | 29 | 43 |

*Table 14: Central tendency and spread of the length of a single game on the original board. All values except the CV and the variance are in turns.*

<a id="figure-21"></a>
![Distribution of the game length and standard deviation by size of the die](figures/19-spread-by-die.png)

*Figure 21: Original board. Left: distribution of the game length for three dice. Right: standard deviation for uniform and harmonic dice of every size. The smallest value of each kind is marked.*

**Mean, median and mode are far apart.** For every die in [Table 14](#table-14), the mode is smaller than the median and the median is smaller than the mean. This is the sign of a distribution with a long tail to the right. With the 6-sided die, the most likely length is 22 turns, half of all games end within 32 turns, and the mean is 39.2. A player who is told that the game takes 39 turns on average will find that most games are shorter than that.

**The harmonic dice are also the best by the median.** The harmonic die with 69 sides has the smallest mean, 21.75 turns, and shares the smallest median, 18 turns, with the harmonic die with 100 sides. Their modes are 12 and 11 turns, compared with 22 turns for the 6-sided die. Only the uniform die with 100 sides has a smaller mode, which is 1. This does not mean that its games are short. Its distribution falls from the first turn on, but so slowly that the median is 59 turns.

**The harmonic die also has the smallest spread in the table.** Its standard deviation is 14.9 turns, compared with 16.5 for the uniform die with 15 sides and 25.2 for the 6-sided die. Among all sizes, the smallest standard deviation of a uniform die is 15.8 turns with 11 sides, and the smallest of a harmonic die is 14.5 turns with 47 sides. The die with the shortest average is therefore not exactly the die with the most predictable game, although the difference is small.

**The pair of dice shows why the mean is not enough.** Its mean of 35.9 turns is only 3.3 turns below that of the 6-sided die. Its median is 26 turns, 6 turns below. A typical game with the pair is therefore clearly shorter. However, its standard deviation is larger, 30.3 turns, because the wait for the final 1 sometimes takes very long. About one game in 100 takes longer than 154 turns. With the 6-sided die, this limit is 128 turns.

**Dice with 99 and 100 sides are not completely equivalent.** By [Section 4.5.2](#452-dice-with-n-and-n-1-sides) they have the same mean. Their standard deviations differ slightly: 95.7 and 96.6 turns for the uniform dice, and 15.91 and 15.95 turns for the harmonic dice. The larger die wins a little more often in the first turn and pays for it with longer waits later.

#### 4.7.2 What the snakes and ladders do to the spread

A comparison with the empty board shows what the snakes and ladders contribute ([Table 15](#table-15)).

<a id="table-15"></a>

| Die | Mean, empty | Mean, original | Median, empty | Median, original | Mode, empty | Mode, original | SD, empty | SD, original |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Uniform, 6 sides | 33.3 | 39.2 | 32 | 32 | 30 | 22 | 6.0 | 25.2 |
| Uniform, 15 sides | 26.2 | 25.8 | 22 | 22 | 15 | 13 | 14.6 | 16.5 |
| Uniform, 100 sides | 100.0 | 90.3 | 69 | 59 | 1 | 1 | 99.5 | 96.6 |
| Harmonic, 69 sides | 18.6 | 21.8 | 18 | 18 | 16 | 12 | 7.7 | 14.9 |
| Harmonic, 100 sides | 18.7 | 22.3 | 18 | 18 | 16 | 11 | 8.6 | 16.0 |

*Table 15: Mean, median, mode and standard deviation on an empty board and on the original board, in turns.*

With the 6-sided die, the mean rises from 33.3 to 39.2 turns, which is a modest change. The median does not change at all. The standard deviation, however, rises from 6.0 to 25.2 turns. Without snakes and ladders, the game is a slow and predictable walk to square 100, and the middle half of all games takes between 29 and 36 turns. With them, the middle half takes between 22 and 50 turns. The main effect of the snakes and ladders on the original game is therefore not to make it longer but to make it uncertain. This is presumably what makes it worth playing.

The effect is weaker for the 15-sided die, whose standard deviation rises only from 14.6 to 16.5 turns. Most of its spread comes from the finish, where it waits 15 turns on average for the right number, with or without snakes and ladders.

#### 4.7.3 Random boards

[Table 16](#table-16) and [Figure 22](#figure-22) show the spread between random boards.

<a id="table-16"></a>

| Boards | Die | Mean | Median | Q1 | Q3 | Variance | SD | Min. | Max. | SD of one game |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 of both | u6 | 34.2 | 33.7 | 31.5 | 36.2 | 15.4 | 3.9 | 25.1 | 60.4 | 10.4 |
| 1 of both | u15 | 26.5 | 26.3 | 25.9 | 26.7 | 1.3 | 1.1 | 22.4 | 36.6 | 14.8 |
| 1 of both | h69 | 19.4 | 18.7 | 18.4 | 19.1 | 7.4 | 2.7 | 14.8 | 39.2 | 7.9 |
| 5 of both | u6 | 38.0 | 34.9 | 29.5 | 44.3 | 156.2 | 12.5 | 16.0 | 113.6 | 21.3 |
| 5 of both | u15 | 27.4 | 26.7 | 25.6 | 28.3 | 8.5 | 2.9 | 17.4 | 47.2 | 15.9 |
| 5 of both | h69 | 22.5 | 19.9 | 18.6 | 23.4 | 45.5 | 6.7 | 15.2 | 67.0 | 10.2 |
| 10 of both | u6 | 42.8 | 36.4 | 28.0 | 49.1 | 583.2 | 24.1 | 14.5 | 249.8 | 27.6 |
| 10 of both | u15 | 28.8 | 27.5 | 25.4 | 30.9 | 25.4 | 5.0 | 19.1 | 55.6 | 17.8 |
| 10 of both | h69 | 26.9 | 23.2 | 19.5 | 30.5 | 107.5 | 10.4 | 15.4 | 74.8 | 14.9 |
| 15 of both | u6 | 53.1 | 36.6 | 27.4 | 57.0 | 4,733 | 68.8 | 15.4 | 1,163 | 30.6 |
| 15 of both | u15 | 30.9 | 28.6 | 25.6 | 33.7 | 65.0 | 8.1 | 18.3 | 112.1 | 20.1 |
| 15 of both | h69 | 32.1 | 27.0 | 21.4 | 39.1 | 224.5 | 15.0 | 14.3 | 114.6 | 20.6 |
| 20 of both | u6 | 50.5 | 35.6 | 26.4 | 53.1 | 3,121 | 55.9 | 12.6 | 849.8 | 30.6 |
| 20 of both | u15 | 32.0 | 29.2 | 25.4 | 35.1 | 100.2 | 10.0 | 15.3 | 105.9 | 22.1 |
| 20 of both | h69 | 35.8 | 30.2 | 22.1 | 43.6 | 340.6 | 18.5 | 13.4 | 123.7 | 25.3 |
| 10 snakes | u6 | 222.1 | 193.6 | 145.2 | 264.4 | 13,180 | 114.8 | 58.6 | 845.7 | 166.2 |
| 10 snakes | u15 | 40.4 | 38.2 | 34.9 | 42.8 | 66.1 | 8.1 | 29.3 | 89.1 | 21.6 |
| 10 snakes | h69 | 33.4 | 28.7 | 24.5 | 37.7 | 169.5 | 13.0 | 19.7 | 104.7 | 18.3 |
| 20 snakes | u6 | 7,175 | 5,290 | 3,015 | 9,029 | 60,455,675 | 7,775 | 401.9 | 124,862 | 5,170 |
| 20 snakes | u15 | 95.6 | 85.9 | 69.1 | 113.8 | 1,504 | 38.8 | 42.4 | 380.5 | 67.8 |
| 20 snakes | h69 | 63.4 | 55.5 | 40.3 | 80.6 | 844.6 | 29.1 | 24.3 | 167.6 | 46.8 |
| 10 ladders | u6 | 18.9 | 19.0 | 17.6 | 20.4 | 4.5 | 2.1 | 11.8 | 25.3 | 8.3 |
| 10 ladders | u15 | 22.3 | 22.5 | 21.7 | 22.9 | 1.1 | 1.0 | 14.3 | 24.5 | 14.9 |
| 10 ladders | h69 | 16.3 | 16.5 | 16.0 | 16.8 | 0.6 | 0.8 | 11.9 | 17.8 | 7.5 |
| 20 ladders | u6 | 14.9 | 14.9 | 13.9 | 16.0 | 2.2 | 1.5 | 10.1 | 18.8 | 7.2 |
| 20 ladders | u15 | 20.2 | 20.3 | 19.8 | 20.9 | 1.0 | 1.0 | 13.1 | 22.6 | 14.8 |
| 20 ladders | h69 | 14.9 | 15.0 | 14.5 | 15.4 | 0.6 | 0.8 | 11.7 | 16.6 | 7.3 |

*Table 16: Expected length on random boards with three dice: "u6" and "u15" are uniform dice with 6 and 15 sides, "h69" is the harmonic die with 69 sides. "Variance" and "SD" describe the spread between the boards. The last column is the standard deviation of a single game on a typical board, that is, the median over all boards.*

<a id="figure-22"></a>
![Spread between random boards with equal numbers of snakes and ladders](figures/20-spread-between-boards.png)

*Figure 22: Expected length on random boards with equal numbers of snakes and ladders. The box contains the middle half of the boards, the dark line is the median, the white cross is the mean, and the whiskers reach from the 5% to the 95% quantile.*

**Equal numbers of snakes and ladders.** For all three dice, the median changes much less than the mean, and the standard deviation grows with the number of snakes and ladders. With the 6-sided die it rises from 3.9 turns with one of each to 55.9 turns with 20 of each, which is more than the mean itself. The largest standard deviation in the table for these boards, 68.8 turns at 15 of each, is caused by a few boards, the slowest of which has an expected length of 1,163 turns. The quartiles are much more stable.

The uniform die with 15 sides is the most robust of the three. With 20 snakes and 20 ladders, the standard deviation between boards is 10.0 turns, compared with 18.5 for the harmonic die and 55.9 for the 6-sided die.

**Snakes only.** All measures grow with the number of snakes. With 20 snakes and the 6-sided die, the mean is 7,175 turns, the median 5,290 turns and the standard deviation 7,775 turns. When the standard deviation is as large as the mean, the mean says little about an individual board.

**Ladders only.** The boards are very similar to each other. Mean and median nearly coincide, and the standard deviation between boards stays below 3 turns for all numbers of ladders we tested. For these boards the mean is a good summary.

**Between boards or within a board?** Equation (29) separates the two sources of spread. With the 6-sided die and one snake and one ladder, only 9% of the total variance comes from the choice of the board. With 20 of each it is 37%. For the 15-sided die the share rises from 1% to 11%. Even on crowded boards, most of the uncertainty about the length of the next game thus comes from the dice and not from the board.

---

## 5 Discussion

### 5.1 The hypotheses

[Section 3.1.3](#313-hypotheses) listed four expectations. The results support them to different degrees.

1. **Snakes lengthen the game and ladders shorten it.** This is true on average, for every number we studied. It is not true for every single snake or ladder. On the original board, about one in four additional snakes or ladders of length 10 has the opposite effect.
2. **Equal numbers cancel each other.** This is true for a typical board, as the median shows. It is not true for the mean, which rises because of a small number of very slow boards.
3. **The harmonic die gives the shortest game.** This is true for the original board and for boards with few snakes and ladders. It is not true for boards with 13 or more of each, where a uniform die with 15 sides is better, or for boards with many ladders and no snakes, where even an ordinary 6-sided die is better.
4. **The harmonic die works best with as many sides as the board has squares.** This is not confirmed. The best size is 69 on the original board and 76 on an empty board, although the difference is small.

### 5.2 Why snakes matter more than ladders

The number of snakes has a much stronger effect on the average length than the number of ladders. With 13 ladders and no snakes, the mean is 17.3 turns, about 16 turns less than on an empty board. With 13 snakes and no ladders it is 547 turns, more than 500 turns longer. One more ladder saves another half a turn, and one more snake adds about 200 turns.

The two effects are not mirror images because the scale has only one end. A game cannot take less than one turn, so the benefit of ladders is limited. No such limit exists in the other direction. A ladder saves the turns that would have been needed for the squares it skips, and this is a fixed amount. A snake makes the player repeat a part of the board, and that part may contain other snakes. The delays multiply instead of adding up.

The same asymmetry explains why the mean and the median behave differently with equal numbers of both. It also explains why the length of the snakes matters more than the length of the ladders. In both cases, the few boards or the few snakes at the unfavourable end of the range dominate the average.

This has a consequence for the method. The mean is the natural summary for a single board, because the expected length of a game is itself a mean. It is a poor summary for a collection of random boards with many snakes, because it describes the rare extremes and not the typical board. With six or more snakes and a 6-sided die, it does not even exist as a finite number. Results for random boards should therefore be reported with the median and with the share of boards that cannot be finished.

### 5.3 The influence of position

Number and length do not determine the game completely. The same ladder can be worth eight turns in one place and cost two in another. On average, snakes and ladders near the end of the board have the strongest effect. This is where the token spends most of its time, because of the lost turns, and it is where a ladder can replace the difficult exact finish.

Position also creates interactions. A snake or ladder changes the value of the others by moving the token past them or in front of them. This is why effects cannot simply be added, and why a rule such as "every ladder helps" fails. If one wants to know whether a change shortens a particular game, there is no substitute for calculating it. Fortunately, the calculation takes only a fraction of a second.

### 5.4 The influence of the die

The results for all dice can be understood as a compromise between two tasks: covering the distance and hitting the target.

- A **small uniform die** hits the target quickly but covers the distance slowly. It is also most easily stopped by barriers of snakes.
- A **large uniform die** covers the distance quickly but needs as many turns as it has sides to hit the target.
- The **pair of dice** is good at covering the distance and bad at hitting the target, because small sums are rare.
- The **harmonic die** can do both. It has large jumps for the distance and frequent small jumps for the finish. Its weakness is that it makes many landings, which is costly on boards full of snakes.

The finishing rule fits into the same picture. If the token may pass the last square, the second task disappears, and the game becomes shorter for every number of snakes and ladders. On the original board with a 6-sided die, the exact finish costs 3.4 turns.

The question of the best die therefore has no general answer. For the original board, it is the harmonic die with 69 sides among the dice studied here. For a board with many snakes and ladders, it is a uniform die of about 15 sides. For a board with many ladders only, it is a small uniform die. If the board is unknown, a uniform die with about 15 sides is a robust choice, because its performance varies little.

### 5.5 Comparison with the theory of blind search

Dietzfelbinger et al. [Die+10] proved that the expected time grows in proportion to $(\log n)^2$ if the distribution of the jumps is chosen well. Their process has no snakes and ladders, so the results on the original board can neither confirm nor contradict it. On boards without snakes and ladders, the comparison is possible, except that our token always starts at the greatest distance from the goal. [Table 17](#table-17) shows the results for different board sizes.

<a id="table-17"></a>

| Squares n | Best harmonic die | Its expected length | Harmonic die with n sides | Ratio to H_n² | Best uniform die | Its expected length |
|---:|---:|---:|---:|---:|---:|---:|
| 25 | 18 sides | 10.49 | 10.55 | 0.72 | 6 sides | 11.91 |
| 50 | 37 sides | 14.24 | 14.30 | 0.71 | 9 sides | 17.73 |
| 100 | 76 sides | 18.60 | 18.66 | 0.69 | 13 sides | 26.00 |
| 200 | 156 sides | 23.55 | 23.62 | 0.68 | 19 sides | 37.70 |
| 400 | 318 sides | 29.10 | 29.16 | 0.68 | 27 sides | 54.26 |

*Table 17: Shortest expected length on empty boards of different sizes. For 200 and 400 squares, harmonic dice were tested in steps of 2 and 4 sides.*

Two observations can be made. First, the growth is slow, as the theory predicts. When the number of squares grows from 25 to 400, the expected length with the harmonic die does not even triple, while it becomes four and a half times as long with the best uniform die. The ratio of the expected length to $H_n^2$ changes little, from 0.72 to 0.68. Equation (30) shows why uniform dice fall behind: their best length grows like $\sqrt{n}$.

Second, the best harmonic die has fewer sides than the board has squares, about three quarters to four fifths as many. This does not contradict the theorem. A statement with $\Theta$ describes the order of growth and leaves constant factors open. The full-size die is within 0.6% of the best harmonic die for every board in the table, so the choice makes no difference to the order of growth. Our result refines the theorem for boards of ordinary size, where small differences can still be measured.

### 5.6 Mean, median and spread

The different measures answer different questions. The mean is the right measure for questions about many games, for example how long an evening with ten games will take. The median is the better answer to the question how long the next game will take. The standard deviation tells how reliable either answer is.

For the choice of the die, the conclusion does not depend on the measure. On the original board, the harmonic die with 69 sides has the smallest mean and the smallest standard deviation of the dice in [Table 14](#table-14), and no die in the table has a smaller median. This makes the main result of this thesis more robust, since it does not rest on the mean alone.

For the study of random boards, the choice of the measure does matter. The hypothesis that equal numbers of snakes and ladders cancel each other is supported by the median and rejected by the mean. The standard deviation explains the disagreement: the centre of the distribution stays where it is, and the spread grows. A study that reports only the mean misses this.

### 5.7 Limitations

- **Sampling.** The results for random boards are based on 1,000 boards for each setting. For boards with many snakes, the standard errors are large, and small differences between means should not be interpreted.
- **Random boards are not designed boards.** A real game is designed by a person who avoids long barriers of snakes. Our random boards describe what happens without such care.
- **Board size.** Except for Table 17, all results are for boards with 100 squares.
- **Choice of dice.** We compared uniform dice, one kind of pair and harmonic dice. The harmonic die is the best of these on the original board, but it was not shown to be the best of all possible dice.
- **One player.** We studied the time one player needs. In a game with several players, the first one to finish ends the game, so the game is shorter than the average for one player.

---

## 6 Conclusion

The aim of this thesis was to find out how the average length of snakes and ladders changes with the parameters of the game: the number, length and position of the snakes and ladders, the size and distribution of the die, and the finishing rule. We modelled every variant as an absorbing Markov chain, calculated the exact expected length and checked the model by simulation.

**Snakes and ladders.** The number of snakes has a strong influence on the length of the game, and the number of ladders has a much weaker one. With snakes only and a 6-sided die, the length grows faster than exponentially, and random boards with many snakes often cannot be finished at all. With equal numbers of snakes and ladders, the typical length stays nearly constant, while the mean rises because of a few extreme boards. Longer snakes and ladders have a stronger effect than shorter ones. Their position matters as well: on average they have the strongest effect near the end of the board, but single additions can have the opposite effect of what one would expect.

**The die.** The distribution of the die has a large influence on the length. On the original board, the harmonic die with 69 sides gives the shortest expected game of all dice studied, 21.755 turns. The best uniform die has 15 sides and needs 25.81 turns, and the ordinary 6-sided die needs 39.23. This answers the question of [LJ11] whether the game can be shortened with a non-uniform spinner.

No single die is best on every board. On random boards with up to 12 snakes and 12 ladders, the harmonic dice with 69 and 100 sides are better than the 15-sided uniform die. With 13 or more of each, the uniform die is better. The best uniform die also depends on the board, although 15 sides is close to the best choice when snakes and ladders are balanced. For a uniform die with 100 sides, snakes have no effect whatsoever, and the expected length on a board without ladders is exactly 100 turns.

**Spread.** The length of a single game varies widely. On the original board with a 6-sided die, the mean is 39.2 turns, the median 32, the mode 22 and the standard deviation 25.2. The harmonic die with 69 sides reduces the mean to 21.75, the median to 18 and the standard deviation to 14.9 turns. Compared with an empty board, the snakes and ladders of the original game change the mean only a little but make the standard deviation about four times as large.

**General results.** For uniform and harmonic dice, sizes of $n$ and $n-1$ give the same expected length on a board with $n$ squares, for any snakes and ladders. The best harmonic die has fewer sides than the board has squares. This is compatible with the results of [Die+10], which concern the order of growth and not the best size for a particular board.

### 6.1 Recommendations for further work

- **Find the best die.** The harmonic die was chosen for theoretical reasons. The expected length could be minimised directly over all possible distributions of the jump, for the original board and for others. It would show how close the harmonic die comes to the optimum.
- **Find the best board.** For a given number of snakes and ladders and a given die, one can ask which arrangement gives the shortest or the longest finite game. The smallest possible average with a 6-sided die is also open.
- **Minimise the spread.** We describe the variance but do not optimise it. One could search for the die that gives the most predictable game, or for the best compromise between a short and a predictable game.
- **Study several players.** With more than one player, the question becomes who wins and how long the game takes until the first player finishes. A die that gives the shortest average does not necessarily win most often against another die.
- **Explain the crossover.** The harmonic die is better with few snakes and ladders and the uniform die is better with many. A theory that predicts where the change occurs would connect the results for random boards with those for empty ones.

All programs, data and figures are available at <https://github.com/tonnyhideyori/algo_thesis>.

---

## References

- **[Usp37]** J. V. Uspensky. *Introduction to Mathematical Probability*. McGraw-Hill, 1937.
- **[DJN67]** D. E. Daykin, J. E. Jeacocke and D. G. Neal. "Markov Chains and Snakes and Ladders". In: *The Mathematical Gazette* 51.378 (1967), pp. 313–317. †
- **[Fel68]** William Feller. *An Introduction to Probability Theory and Its Applications*. Vol. 1. Wiley, 1968. ISBN 0471257087.
- **[AKS93]** S. C. Althoen, L. King and K. Schilling. "How Long Is a Game of Snakes and Ladders?" In: *The Mathematical Gazette* 77.478 (1993), pp. 71–76. <http://www.jstor.org/stable/3619261>
- **[Joh03]** Roger W. Johnson. "Using games to teach Markov chains". In: *PRIMUS* 13.4 (2003). [doi:10.1080/10511970308984067](https://doi.org/10.1080/10511970308984067)
- **[GS06]** Charles M. Grinstead and J. Laurie Snell. *Introduction to Probability*. American Mathematical Society, 2006.
- **[Die+10]** Martin Dietzfelbinger, Jonathan E. Rowe, Ingo Wegener and Philipp Woelfel. "Tight Bounds for Blind Search on the Integers and the Reals". In: *Combinatorics, Probability and Computing* 19.5–6 (2010), pp. 711–728. [doi:10.1017/s0963548309990599](https://doi.org/10.1017/s0963548309990599)
- **[LJ11]** Leslie A. Cheteyan, Stewart Hengeveld and Michael A. Jones. "Chutes and Ladders for the Impatient". In: *The College Mathematics Journal* 42.1 (2011). [doi:10.4169/college.math.j.42.1.002](https://doi.org/10.4169/college.math.j.42.1.002)
- **[CG14]** Darcie Connors and Darren Glass. "Chutes and Ladders with Large Spinners". In: *The College Mathematics Journal* 45.4 (2014), pp. 289–295. [doi:10.4169/college.math.j.45.4.289](https://doi.org/10.4169/college.math.j.45.4.289)
- **[Cha15]** Tim Chartier. *When Life Is Linear: From Computer Graphics to Bracketology*. Mathematical Association of America, 2015. †
- **[DB15]** Lokenath Debnath and Kanadpriya Basu. "A short history of probability theory and its applications". In: *International Journal of Mathematical Education in Science and Technology* 46.1 (2015). [doi:10.1080/0020739x.2014.936975](https://doi.org/10.1080/0020739x.2014.936975)
- **[FGLSY18]** Erin Frassetto, Michael Gableman, McKenzie Lamb, Tyler Shimek and Andrea Young. "Strange Spinners and Diversity of Dice in Chutes and Ladders". In: *The College Mathematics Journal* 49.4 (2018), p. 251 ff. †
- **[GLN19]** Darren B. Glass, Stephen K. Lucas and Jonathan S. Needleman. "Chutes and Ladders without Chutes or Ladders". In: *The Mathematics of Various Entertaining Subjects, Volume 3: The Magic of Mathematics*. Princeton University Press, 2019, pp. 119–138. <https://cupola.gettysburg.edu/mathfac/56> †
- **[Poi19]** S.-D. Poisson. *Researches into the Probabilities of Judgements in Criminal and Civil Cases*. English translation, 2019. [arXiv:1902.02782](https://arxiv.org/abs/1902.02782)
- **[Ara]** Aratoi, Wairarapa Museum of Art and History. "Snakes and Ladders". <https://www.aratoi.org.nz/exhibition-object/snakes-and-ladders> †
- **[Wei]** Eric W. Weisstein. "Dice". *MathWorld*. <https://mathworld.wolfram.com/Dice.html>

† Added in this edition.

---

## Appendix A: Program listings

The listings are written in Python 3 and use NumPy. They are shorter than the programs in the repository but follow the same method. Listings 2 to 6 belong together: each uses the functions of the ones before.

<a id="listing-1"></a>
**Listing 1: Random walk of the student**

```python
import random

MOVES = {
    "U":  (["K"], [1.0]),
    "K":  (["S", "BS"], [0.3, 0.7]),
    "S":  (["K", "BS"], [0.2, 0.8]),
    "BS": (["K", "S", "B"], [0.05, 0.15, 0.80]),
}

def walk():
    place, steps = "U", 0
    while place != "B":
        places, weights = MOVES[place]
        place = random.choices(places, weights)[0]
        steps += 1
    return steps

runs = 100_000
print("average walk:", sum(walk() for _ in range(runs)) / runs)
```

**Listing 2: Markov chain for the game**

```python
import numpy as np

BOARD = 100
SNAKES_LADDERS = [
    (1, 38), (4, 14), (9, 31), (21, 42), (28, 84), (36, 44), (51, 67),
    (71, 91), (80, 100), (16, 6), (47, 26), (49, 11), (56, 53), (62, 19),
    (64, 60), (87, 24), (93, 73), (95, 75), (98, 78),
]

def transition_matrix(p, board=BOARD, exact=True):
    """p[k-1] is the probability of moving k squares.

    exact=True:  the token must land exactly on the last square.
    exact=False: the game also ends when the token passes it.
    """
    P = np.zeros((board + 1, board + 1))
    for i in range(board):
        for k, pk in enumerate(p, start=1):
            if i + k <= board:
                P[i, i + k] += pk
            elif exact:
                P[i, i] += pk          # lost turn
            else:
                P[i, board] += pk      # passed the last square
    P[board, board] = 1
    return P

def add_snakes_ladders(P, lines):
    P = P.copy()
    for start, end in lines:
        P[:, end] += P[:, start]
        P[:, start] = 0
        P[start, :] = 0
    return P

def expected_visits(P):
    """Row 0 of the fundamental matrix N = (I - Q)^-1."""
    Q = P[:-1, :-1]
    return np.linalg.inv(np.eye(len(Q)) - Q)[0]

def expected_length(p, lines=SNAKES_LADDERS, board=BOARD, exact=True):
    P = add_snakes_ladders(transition_matrix(p, board, exact), lines)
    return expected_visits(P).sum()
```

**Listing 3: Dice**

```python
def uniform(n):
    return np.ones(n) / n

def harmonic(n):
    p = 1 / np.arange(1, n + 1)
    return p / p.sum()                 # the sum is the harmonic number H_n

def pair(s):
    """One die shows 1..s, the other shows 0..s-1."""
    return np.array([(s - abs(j - s)) / s**2 for j in range(1, 2 * s)])

print("uniform,  6 sides:", expected_length(uniform(6)))               # 39.225
print("uniform, 15 sides:", expected_length(uniform(15)))              # 25.806
print("harmonic, 69 sides:", expected_length(harmonic(69)))            # 21.755
print("pair of dice:", expected_length(pair(6)))                       # 35.900
print("may pass 100:", expected_length(uniform(6), exact=False))       # 35.835
```

**Listing 4: Simulation of the game**

```python
import random

def simulate(p, lines=SNAKES_LADDERS, board=BOARD, exact=True):
    jumps = range(1, len(p) + 1)
    goto = dict(lines)
    token = turns = 0
    while token < board:
        roll = random.choices(jumps, weights=p)[0]
        turns += 1                     # every roll counts once, also a lost one
        if token + roll <= board or not exact:
            token = min(token + roll, board)
            token = goto.get(token, token)
    return turns

games = 20_000
print("simulated:", sum(simulate(harmonic(69)) for _ in range(games)) / games)
```

**Listing 5: Boards that cannot be finished**

```python
def can_be_finished(p, lines, board=BOARD):
    P = add_snakes_ladders(transition_matrix(p, board), lines) > 0
    reached, wins = {0}, {board}
    while True:                        # squares that can be reached from the start
        new = {j for i in reached for j in np.flatnonzero(P[i])} - reached
        if not new:
            break
        reached |= new
    while True:                        # squares from which the end can be reached
        new = {i for i in range(board) if any(P[i, j] for j in wins)} - wins
        if not new:
            break
        wins |= new
    return reached <= wins

wall = [(50, 1), (51, 2), (52, 3), (53, 4), (54, 5), (55, 6)]
print(can_be_finished(uniform(6), wall), can_be_finished(uniform(7), wall))  # False True
```

**Listing 6: Variance, median and mode**

```python
def describe(p, lines=SNAKES_LADDERS, board=BOARD, exact=True):
    P = add_snakes_ladders(transition_matrix(p, board, exact), lines)
    Q = P[:-1, :-1]
    N = np.linalg.inv(np.eye(board) - Q)
    T = N.sum(axis=1)
    variance = ((2 * N - np.eye(board)) @ T - T**2)[0]
    x, ended = np.eye(board + 1)[0], [0.0]
    while ended[-1] < 1 - 1e-9:        # probability that the game has ended
        x = x @ P
        ended.append(x[-1])
    median = int(np.argmax(np.array(ended) >= 0.5))
    mode = int(np.argmax(np.diff(ended))) + 1
    return T[0], median, mode, variance, variance**0.5

print(describe(uniform(6)))            # 39.23, 32, 22, 636.3, 25.22
```

---

## Appendix B: Matrices of the demonstration board

Rows and columns are numbered from 0 to 16. The die has 4 sides.

**Matrix $P$, without snakes and ladders**

```text
          0    1    2    3    4    5    6    7    8    9   10   11   12   13   14   15   16
   0      . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .    .    .    .    .    .
   1      .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .    .    .    .    .
   2      .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .    .    .    .
   3      .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .    .    .
   4      .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .    .
   5      .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .    .
   6      .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .
   7      .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .
   8      .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .
   9      .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .
  10      .    .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .
  11      .    .    .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .
  12      .    .    .    .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25
  13      .    .    .    .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25
  14      .    .    .    .    .    .    .    .    .    .    .    .    .    . 0.50 0.25 0.25
  15      .    .    .    .    .    .    .    .    .    .    .    .    .    .    . 0.75 0.25
  16      .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    . 1.00
```

**Matrix $P^{\ast}$, with the ladder 4 → 13 and the snakes 6 → 3 and 14 → 7**

```text
          0    1    2    3    4    5    6    7    8    9   10   11   12   13   14   15   16
   0      . 0.25 0.25 0.25    .    .    .    .    .    .    .    .    . 0.25    .    .    .
   1      .    . 0.25 0.25    . 0.25    .    .    .    .    .    .    . 0.25    .    .    .
   2      .    .    . 0.50    . 0.25    .    .    .    .    .    .    . 0.25    .    .    .
   3      .    .    . 0.25    . 0.25    . 0.25    .    .    .    .    . 0.25    .    .    .
   4      .    .    . 0.25    . 0.25    . 0.25 0.25    .    .    .    .    .    .    .    .
   5      .    .    . 0.25    .    .    . 0.25 0.25 0.25    .    .    .    .    .    .    .
   6      .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .    .
   7      .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .    .
   8      .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .    .
   9      .    .    .    .    .    .    .    .    .    . 0.25 0.25 0.25 0.25    .    .    .
  10      .    .    .    .    .    .    . 0.25    .    .    . 0.25 0.25 0.25    .    .    .
  11      .    .    .    .    .    .    . 0.25    .    .    .    . 0.25 0.25    . 0.25    .
  12      .    .    .    .    .    .    . 0.25    .    .    .    .    . 0.25    . 0.25 0.25
  13      .    .    .    .    .    .    . 0.25    .    .    .    .    . 0.25    . 0.25 0.25
  14      .    .    .    .    .    .    . 0.50    .    .    .    .    .    .    . 0.25 0.25
  15      .    .    .    .    .    .    .    .    .    .    .    .    .    .    . 0.75 0.25
  16      .    .    .    .    .    .    .    .    .    .    .    .    .    .    .    . 1.00
```

---

## Appendix C: Changes from the submitted thesis

**Corrected results**

1. **Simulation of the harmonic die.** The submitted program counted a turn twice when a roll went past square 100. The simulation therefore disagreed with the Markov chain, and the thesis recommended studying the Mersenne Twister as a possible cause. The examiner had already pointed out, when the thesis was assessed, that the random number generator was not at fault and that the cause had to be an error in the program. The error has now been located and corrected. Both methods now agree, and the recommendation is withdrawn (Section 4.5.5).
2. **Boards with very long games.** The submitted averages left out all boards with an expected length of 10,000 turns or more without saying so. This edition uses all boards, reports the boards that cannot be finished and adds the median (Sections 3.5.1 and 4.1).
3. **The best die.** The submitted conclusion named the 15-sided uniform die as the best of all dice and as the best uniform die on every board. Both statements contradicted other parts of the thesis and are corrected (Sections 4.2.3 and 6).
4. **Smallest average with ladders.** The submitted text said that the average can never fall below 6 turns. Section 4.1.3 gives an example with 4.08 turns.
5. **Even and odd numbers of snakes and ladders.** The submitted text described a difference between them. It is within the statistical uncertainty (Section 4.1.4).
6. **Comparison with [Die+10].** The submitted text saw a contradiction. There is none (Section 5.5).
7. **Least visited squares.** The submitted list contained squares on which the token never rests, because a snake or ladder starts there (Section 4.5.4).
8. **100-sided uniform die.** The value of 99.9999 turns for boards with snakes only is exactly 100 (Section 4.2.2).

**Corrected theory**

- Recurrent and transient states were treated as the same. They are opposites (Section 2.2.1).
- The fundamental matrix is $(I-Q)^{-1}$. The submitted equation (5) had the wrong sign.
- A die with $n$ sides leads to $n$ absorbing states if the token may pass the last square, not $n-1$ (Section 3.3).
- The description of objective and subjective probability was corrected (Section 2.1).
- The probability of two heads and one tail is $3/8$. The submitted text referred to three heads (Section 2.1).

**New material**

- the distribution of the length of the original game (Section 4.1.1),
- an explanation of the best size of a uniform die (Section 4.2.1),
- a comparison of the best uniform dice for different boards (Section 4.2.3),
- a proof that harmonic dice with $n$ and $n-1$ sides are equivalent (Section 4.5.2),
- a systematic study of position (Section 4.6),
- empty boards of different sizes (Section 5.5),
- the median, mode, variance, standard deviation and quartiles of the game length for all dice and for random boards (Sections 3.8, 4.7 and 5.6), as the second examiner had recommended when the thesis was assessed,
- a section on limitations (Section 5.7) and additional references.

**Left out**

- The photographs of commercial and historical game boards were replaced by drawings, and the diagram of the Hi Ho! Cherry-O chain was redrawn.
- The declaration of academic integrity belongs to the submitted thesis and does not apply to this edition.

**Data.** The random boards with random lengths are the ones stored in the history of the repository. For snakes only, they give slightly different averages from those printed in the submitted thesis (for example 547 instead of 539 turns for 13 snakes), so they may not be the same boards. The boards with fixed lengths were generated again.
