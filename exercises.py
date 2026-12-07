students = ['Ahmed','Mohamed','Hamad']

def manage_students():
    first_student=(students[1])
    last_student=(students[2])
    return first_student, last_student


print('Exercise 1:', manage_students())


def combine_foods():
    foods= ('pasta','pizza','burger')
    meal=''
    for one_food in foods:
        meal+= " " + one_food
    return meal

print('Exercise 2:', combine_foods())

def slice_foods():
    foods= ('pasta','pizza','burger')
    last_=foods[1:3]
    return last_

print('Exercise 3:', slice_foods())



def hometown_info():
    home_town={'city':'Columbus',
        'state':'Ohio',
    'population':'11.9 million'
    }
    hometown_message= " " + "I was born in " + (home_town['city'])
    return hometown_message

print('Exercise 4:', hometown_info())

def list_home_town_items():
    home_town_items=[]
    home_town={'city':'Columbus',
            'state':'Ohio',
        'population':'11.9 million'}
    for key,value in home_town.items():
        home_town_items.append(f'{key}={value}')
        
    return home_town_items

print('Exercise 5:', list_home_town_items())