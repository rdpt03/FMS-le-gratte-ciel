from copy import deepcopy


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


#function to generate the values from top to bottom and viceversa
def visibility_sizes(table : list):
    """
    This function will get the viewable sky-scrappers both sizes and add to the list
    :param table: the table to modify
    """
    #go through every line of the table
    for line in table:
        #get the view from left to right
        #generate variables
        visibility = 0 #var with the actual visivility, will store the highest visibility from the beginning
        highest_value = 0 #var to store the size of the highest building to compare sky-scrapper by sky-scrapper
        #for each sky-scrapper
        for sky_scrapper in line:
            #if the highest sky_scrapper is smaller than the actual sky_scrapper
            if highest_value < sky_scrapper:
                # set the highest as the actual sky_scrapper
                highest_value = sky_scrapper
                #add 1 to the viewable sky_scrapper
                visibility += 1
        #put the visibility as first value
        line.insert(0,visibility)

        #get the view from right to left
        #generate variables
        visibility = 0
        highest_value = 0
        #for each sky-scrapper but in reverse
        for e in reversed(line):
            #if the highest sky_scrapper is smaller than the actual sky_scrapper
            if highest_value < e:
                # set the highest as the actual sky_scrapper
                highest_value = e
                # add 1 to the viewable sky_scrapper
                visibility += 1
        #put the visibility as last value
        line.append(visibility)

#execution of code
if __name__ == '__main__':
    #the list that we will manipulate
    list_of_buildings = [[1, 4, 2, 3],
                         [2, 1, 3, 4],
                         [3, 2, 4, 1],
                         [4, 3, 1, 2]]

    #save original values before modify the list using deepcopy, to copy all lists and sublists
    original_list = deepcopy(list_of_buildings)


    #calculate the view on sides
    visibility_sizes(list_of_buildings)

    #calculate visibility from top and from bottom
    view_top(original_list,list_of_buildings)
    view_bottom(original_list, list_of_buildings)

    #Print area, it will print each list
    for l in list_of_buildings:
        print(l)

