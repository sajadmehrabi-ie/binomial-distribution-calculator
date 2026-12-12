# binomial-distribution-calculator
A Python calculator for the cumulative binomial distribution using a recursive method.
Project Description

This program calculates the cumulative distribution function (CDF) of a binomial distribution.
Given three parameters:
n: Number of trials
p: Probability of success
x: Upper limit
The program calculates:
P(X <= x)

## Mathematical Method
The initial probability is:
P(X = 0) = (1 - p)^n
The recursive formula is:
P(X = k + 1) = P(X = k) * ((n - k) / (k + 1)) * (p / (1 - p))
The cumulative probability is calculated by summing the probabilities from 0 to x.

## Technologies
Python 3

## Industrial Engineering Applications
Quality Control
Statistical Analysis
Reliability Engineering

## Author
Sajad Mehrabi
B.Sc. Student in Industrial Engineering
