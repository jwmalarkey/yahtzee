# Yahtzee

## Overview

This is a simple impleentation of the game of Yahtzee in python.

## Goals

- A playable game;
- Long term player statistics tracking;
- A competent computer opponent.

## Current status

Nothing!

## Planned features

Currently, just a working game.

## Rules

The ruleset I decided on come from [Hasbro](https://www.hasbro.com/common/instruct/Yahtzee.pdf):

### Turns

On each turn, a player rolls the dice up to 3 times, holding as many dice as they choose each time.
Once rolling is complete, the player must score into one of the 13 categories.

### Scoring

When it comes time to score, the player must choose one of the categories below.
If you are unable to score any category, you must score _0_ in one of them.
Each of the categories described in the table below is further elaborated upon.

| Upper Section | What scores          |
| ------------- | -------------------- |
| Aces          | Total of aces only   |
| Twos          | Total of twos only   |
| Threes        | Total of threes only |
| Fours         | Total of fours only  |
| Fives         | Total of fives only  |
| Sixes         | Total of sixes only  |

| Lower Section         | What scores         |
| --------------------- | ------------------- |
| 3 of a Kind           | Total of all 5 dice |
| 4 of a Kind           | Total of all 5 dice |
| Full House            | 25 points           |
| Small Straight        | 30 points           |
| Large Straight        | 40 points           |
| YAHTZEE (5 of a Kind) | 50 points           |
| Chance                | Total of all 5 dice |

#### Upper section

Each upper section category is scored only by dice of a certain rank. Consider the example roll:
(3, 3, 3, 2, 4)
The player could score _9_ for the **threes** category,
or _2_ for the **twos** category,
or _4_ for the **fours category**,
or _0_ for the **ones**, **fives**, or **sixes** categories.

#### Upper section bonus

At the end of the game, if the player has gotten at least 63 points in the upper section alone,
then they get an extra 35 point bonus.

#### 3 of a Kind

The player scores ALL of their dice if their hand contains at least 3 dice of one rank. For example,
(3, 3, 3, 2, 4) scores _15_.

#### 4 of a Kind

The player scores ALL of their dice if their hand contains at least 4 dice of one rank. For example,
(3, 4, 4, 4, 4) scores _19_.

#### Full House

The player scores _25_ if their hand contains a set of 3 dice of one rank, and 2 dice of another. For example,
(1, 1, 1, 5, 5).

#### Small Straight

The player scores _30_ if their hand contains a sequence of 4 numbers in a row. For example,
(2, 3, 4, 4, 5).

#### Large Straight

The player scores _40_ if their hand contains a sequence of 5 numbers in a row.
The only large straights are
(1, 2, 3, 4, 5) and (2, 3, 4, 5, 6).
All other hands score _0_.

#### YAHTZEE

The player scores _50_ if all 5 of their dice ar eof a single rank. For example,
(5, 5, 5, 5, 5)

#### Chance

The player scores the sum of all of their dice, regardless what they are. For example,
(1, 4, 4, 5, 5) scores _19_.

#### YAHTZEE Bonus

If the player has already earned a YAHTZEE (not 0-ed it), then any future YAHTZEEs are bonuses.
These score 100 points instantly, and allow the player to score their hand under joker rules.
If the player has 0-ed their YAHTZEE, then they still score any future YAHTZEES under joker rules, they just miss out on the 100-point bonus.

#### Joker Rules

If the player's hand can be used to score non-zero in the upper half, then they score in that category.
If the appropriate upper half category is occupied, the player instead may score in any of the lower half categories their appropriate scores
(sum of all dice for 3 and 4 of a Kind, and full points in full house, small straight, or large straight).

Note that while a YAHTZEE is nota straight, a YAHTZEE scored under joker rules does qualify as a straight.

## Setup

TODO
