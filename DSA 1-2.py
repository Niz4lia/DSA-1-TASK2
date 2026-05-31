#taking input of array from user
arr=input("Enter a sorted array separated by space: \n").split()
#declaring an empty array
arr2=[]
#using for loop to check elements of array
for i in arr:
    #Checking if element is present in arr2 or not.
    if i not in arr2:
        #if it is not then add it in arr2
        arr2.append(i)
        #if it is then do nothing and move to the next element
#printing the array without and duplicates
print("Array without duplicates: \n",arr2)