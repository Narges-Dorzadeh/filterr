name_list=["sonia","Ana","elena","Anahita","narges","atefeh","vina"]
def name(b):
    filter_list=[ ]
    for a in b:
        if a[0].islower():
            filter_list.append(a)
    return filter_list
print(name(name_list))