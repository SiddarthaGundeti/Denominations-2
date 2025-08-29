# Denominations-2

Minimum Number of Rupee Notes

Input: 2257

Output: 2000:1 500:0 200:1 50:1 20:0 5:1 2:1 1:0

Question Explanation:

You're required to write a program that reads an amount A and prints the minimum number of various rupee notes required for the given amount. The denominations are 2000, 500, 200, 50, 20, 5, 2, and 1.

Approach:

Read the input integer representing the amount A.
Initialize variables for each denomination of notes.
Check if the amount is greater than or equal to each denomination.
If so, calculate the number of notes of that denomination required and update the amount.
Print the count of each denomination of notes.
This approach ensures that we find the minimum number of notes required for the given amount using the highest denomination notes first.

Pseudocode:
Read input integer amount A

Initialize variables for each denomination note_2000, note_500, note_200, note_50, note_20, note_5, note_2, note_1, all set to 0

Check if amount is greater than or equal to 2000

 a. If yes, calculate note_2000 = amount // 2000 and update amount = amount % 2000

Repeat step 3 for denominations 500, 200, 50, 20, 5, 2, 1

Print the count of each denomination in the format "2000: 500: 200: 50: 20: 5: 2: 1:"

