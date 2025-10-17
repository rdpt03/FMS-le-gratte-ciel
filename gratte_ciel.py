from copy import deepcopy
import math
import random
from itertools import permutations
import time
"""

A CONSERVER 

ancien : 
ça prends x secondes pour generer les tailles
4 : 0.000797271728515625
5 : 0.013988733291625977 
6 : 0.6371738910675049 
7 :  47.22059106826782
8 : trop lents, j'ai estimé à 1h pour ceci  

nouveau

4 : 7.414817810058594e-05 ou 0.00007414817810058594
5 : 0.0002551078796386719
6 : 0.0023038387298583984
7 : 0.07839655876159668
8 : 5.298071384429932
"""


def view_top(original_table:list, modified_table:list):
    """
    This function will get the viewable sky-scrappers from top to bottom  and add to the list
    :param original_table: the original table
    :param modified_table: the table to modify
    """
    #generate a listo to store the results
    result = []

    for i in range(len(original_table)):
        visibility = 0
        highest_value = 0
        for y in range(len(original_table[i])):
            if highest_value < original_table[y][i]:
                highest_value = original_table[y][i]
                visibility += 1
        result.append(visibility)

    result.insert(0,0)
    result.append(0)
    modified_table.insert(0,result)
    return result


def view_bottom(original_table:list, modified_table:list):
    """
    This function will get the viewable sky-scrappers from bottom to top and add to the list
    :param original_table: the original table
    :param modified_table: the table to modify
    :return:
    """
    result = []
    for i in range(len(original_table)):
        visibility = 0
        highest_value = 0
        for y in reversed(range(len(original_table[i]))):
            if highest_value < original_table[y][i]:
                highest_value = original_table[y][i]
                visibility += 1
        result.append(visibility)

    result.insert(0, 0)
    result.append(0)
    modified_table.append(result)
    return result


#function to generate the values from top to bottom and viceversa
def visibility_left_right(table : list):
    """
    This function will get the viewable sky-scrappers both sizes and add to the list
    :param table: the table to modify
    """
    #go through every line of the table
    top_view = []
    bottom_view = []
    for tbl_line in table:
        #get the view from left to right
        #generate variables
        visibility = 0 #var with the actual visivility, will store the highest visibility from the beginning
        highest_value = 0 #var to store the size of the highest building to compare sky-scrapper by sky-scrapper
        #for each sky-scrapper
        for sky_scrapper in tbl_line:
            #if the highest sky_scrapper is smaller than the actual sky_scrapper
            if highest_value < sky_scrapper:
                # set the highest as the actual sky_scrapper
                highest_value = sky_scrapper
                #add 1 to the viewable sky_scrapper
                visibility += 1
        #put the visibility as first value
        tbl_line.insert(0,visibility)


def visibility_right_left(table : list):
    for tbl_line in table:
        #get the view from right to left
        #generate variables
        visibility = 0
        highest_value = 0
        #for each sky-scrapper but in reverse
        for e in reversed(tbl_line):
            #if the highest sky_scrapper is smaller than the actual sky_scrapper
            if highest_value < e:
                # set the highest as the actual sky_scrapper
                highest_value = e
                # add 1 to the viewable sky_scrapper
                visibility += 1
        #put the visibility as last value
        tbl_line.append(visibility)


def generate_list_of_buidings(table_size : int):
    #create table
    table = list([0 for _ in range(table_size)] for _ in range(table_size))

    #get the numbers to use
    numbers_to_use = [n for n in range(1, table_size + 1)]

    #to each number
    for _,n in enumerate(numbers_to_use):
        #create the index list to insert
        indexes_to_insert_number = list(range(table_size))
        #for each line of there
        for line in table:
            used_just_in_this_line = []
            #check if number is different than 0, to temporarely delete from the list
            for index_delete_nub,number in enumerate(line):
                if number != 0 and index_delete_nub in indexes_to_insert_number:

                    indexes_to_insert_number.remove(index_delete_nub)
                    used_just_in_this_line.append(index_delete_nub)

            if not indexes_to_insert_number:
                return generate_list_of_buidings(table_size)


            chosen_index = random.choice(indexes_to_insert_number)
            line[chosen_index] = n
            indexes_to_insert_number.remove(chosen_index)

            #add back the values
            indexes_to_insert_number.extend(used_just_in_this_line)
    return table








#execution of code
if __name__ == '__main__':

    #get the table size
    strTableSize = input('Inserer la taille du tableau :')
    start = time.time()
    #convert to int if is a number
    tableSize = int(strTableSize) if strTableSize.isdigit() else 0

    #check if the user gave a table size between 4 and 8
    if tableSize != 0 and (4 <= tableSize <= 999):
        #generate the tabme
        list_of_buildings = generate_list_of_buidings(tableSize)
        for line in list_of_buildings:
            print(line)

        """
        #manually set a list (just in case) DESACTIVATED
        list_of_buildings = [[1, 4, 2, 3],
                             [2, 1, 3, 4],
                             [3, 2, 4, 1],
                             [4, 3, 1, 2]]
        """

        # save original values before modify the list using deepcopy, to copy all lists and sublists
        original_list = deepcopy(list_of_buildings)

        # calculate the view on sides
        _ = visibility_left_right(list_of_buildings)
        _ = visibility_right_left(list_of_buildings)

        # calculate visibility from top and from bottom
        _ = view_top(original_list, list_of_buildings)
        _ = view_bottom(original_list, list_of_buildings)

        stop = time.time()
        # Print area, it will print each list
        print(f'ça à pris {stop - start} secondes à générer le jeu et la solution')
        for l in list_of_buildings:
            print(l)
    else:
        print("Veuillez insérer une valeur allant de 4 à 8.")


