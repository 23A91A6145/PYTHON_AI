
    # Random number gussing algorithm

import random
n= 30
to_be_gussed =int(n*random.random()) +1
guess= 0
guess_counter =0
while guess!=to_be_gussed:
    guess = int(input('Enter your guess: '))
    guess_counter+=1
    if guess> 0:
        if guess>to_be_gussed:
            print('You guessed too high')
        elif guess<to_be_gussed:
            print('You guessed too low')
    else:
        print('Sorry, you are guessing out of range!')
        break
else:
    print('Congratulations, you guessed it!')
    print('Number of guesses: ',guess_counter)
    print('Your guess was:',guess)
