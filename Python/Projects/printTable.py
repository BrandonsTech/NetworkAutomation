tableData = [
['apples', 'oranges', 'cherries', 'banana'],
['Alice', 'Bob', 'Carol', 'David'],
['dogs', 'cats', 'moose', 'goose']]

def printTable(something):
    colWidths = []
    for items in something:
        another_list = []
        for item in items:
            another_list.append((len(item)))
        another_list.sort(reverse=True)
        colWidths.insert(0, another_list[0])
    colWidths.reverse()
    print(colWidths)
    final_list = []
    for item in range(len(something[0])):
        new_list = []
        for i in range(len(something)):
            new_list.append((something[i][item].rjust(colWidths[i])))
        final_list.append(new_list)
    for item in range(len(final_list)):
        line_of_text = ' '.join(final_list[item])
        print(line_of_text)

printTable(tableData)