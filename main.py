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
    bonus_pp = input('What is your bonus pp? \nIf unknown input "413"')
    while True:
        try:
            bonus_pp = int(bonus_pp)
            break
        except ValueError:
            bonus_pp = input('A number please.')
    #execution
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
    bonus_pp = input('What is your bonus pp? \nIf unknown input "413"')
    while True:
        try:
            bonus_pp = int(bonus_pp)
            break
        except ValueError:
            bonus_pp = input('A number please.')
    # execution
    total_pp = total_pp - bonus_pp
    average_pp = total_pp/20
    print("Your average high pp play is " + str(round(average_pp)))

# algorithm

print('Disclaimer: This tool is an approximation and not accurate especially for new players \nTotal pp can be calculated from average high pp play or vice versa')
answer = input('Do you have an "average" or "total" for pp estimate?').strip().lower()
valid_input = False
while not valid_input:
    if answer in ['average','avg','a']:
        valid_input = True
        pp_total()
    elif answer in ['total','t']:
        valid_input = True
        pp_average()
    else:
        answer = input('A valid word please.')
