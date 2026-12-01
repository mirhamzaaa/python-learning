# this program will check the number of characters remaining in your tweet. The maximum number of characters allowed in a tweet is 280. and also length of the tweet will be calculated and it will be subtracted from 280 and the remaining characters will be displayed to the user.
tweet=input("Enter your tweet: ")
remainingCh=280-len(tweet)
print(f"You have {remainingCh} characters remaining in your tweet.")