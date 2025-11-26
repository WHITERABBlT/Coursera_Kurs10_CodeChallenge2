array = ["asd", "asd", "asdf", "asd1", "asdsd2", "asd1", "asdasd"]

#Set Version (random Reihenfolge)
def remove_duplicates_set(array):
    new_set=set()
    for i in array:
        new_set.add(i)
    return new_set

#Listen Version (behält Reihenfolge bei)
def removeDuplicates(array):
    result = []
    for item in array:
        if item not in result:
            result.append(item)
    return result

#optimierte, performantere Version
def remove_duplicates(array):
    seen = set()
    result = []
    for item in array:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    print (remove_duplicates_set(array))
    print (removeDuplicates(array))
    print (remove_duplicates(array))
