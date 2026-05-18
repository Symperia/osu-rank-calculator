# osu! Rank Calculator

## Introduction

osu! is a rhythm game where the units of rank are called performance points or 'pp'.
Total pp is calculated using a geometric series where the top score is weighted the heaviest in addition to 'bonus pp'. 
This script estimates the average pp of 'relevant' plays to reach a goal total. Conversely it can estimate the total from a goal average pp.

## Calculation

Total pp is calculated officially using:  
$T = p_n * 0.95^{n-1}$  
where _p_ is the score of the play and _n_ is the score's rank on your leaderboard.  

Originally, a web scraper (then more conveniently osu! API) was to be implemented to take top 100 scores of the user profile.
But more simplistically, we can just solve the geometric series.  
This would define the average score to just be:  
$T=20p_a$  
Where $p_a$ is defined as the average score needed to be played consistently to reach that total pp.  

Bonus pp is calculated using:  
$T_b=416.6667 * (1 - 0.995 ^ {min(N, 1000)})$  
Where _N_ is the total of ranked maps, capping at 416.67.

