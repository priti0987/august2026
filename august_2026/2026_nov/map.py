#syntax 
# map(callbackfunction)
#return map object that is an iterator


def getCubes(x):
    return x*x*x

lst=[2,3,3,5,7,8]

lst_cubes=list( map(getCubes,lst))
print(lst_cubes)

lst1= list(map(lambda x:x*x*x,lst))
print(lst1)