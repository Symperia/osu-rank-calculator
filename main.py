# high average pp play ---> total pp

def pp_total():
    #arguments
    average_pp = input('What is your average high pp play?')
    while True:
        try:
            average_pp = int(average_pp)
            break
        except ValueError:
            average_pp = input('A number please.')
    ranked_plays = input('How many ranked plays do you have? \nIf unknown, input "1000"')
    while True:
        try:
            ranked_plays = int(ranked_plays)
            break
        except ValueError:
            ranked_plays = input('A number please.')
    #execution
    bonus_pp = 416.6667 * (1 - 0.995 ** min(ranked_plays, 1000))
    total_pp = average_pp*20
    total_pp = total_pp + bonus_pp
    print("Your total pp is "+str(round(total_pp)))

# total pp ---> average pp play

def pp_average():
    # arguments
    total_pp = (input('What is your total pp?'))
    while True:
        try:
            total_pp = int(total_pp)
            break
        except ValueError:
            total_pp = input('A number please.')
    ranked_plays = input('How many ranked plays do you have? \nIf unknown, input "1000"')
    while True:
        try:
            ranked_plays = int(ranked_plays)
            break
        except ValueError:
            ranked_plays = input('A number please.')
    # execution
    bonus_pp = 416.6667 * (1 - 0.995 ** min(ranked_plays, 1000))
    total_pp = total_pp - bonus_pp
    average_pp = total_pp/20
    print("Your average high pp play is " + str(round(average_pp)))

# algorithm

print('Disclaimer: This tool is an approximation and not accurate especially for new players \nTotal pp can be calculated from average high pp play or vice versa')
answer = input('Do you want an "average" or "total" pp estimate?').strip().lower()
valid_input = False
while not valid_input:
    if answer in ['average','avg','a']:
        valid_input = True
        pp_average()
    elif answer in ['total','t']:
        valid_input = True
        pp_total()
    else:
        answer = input('A valid word please.')
